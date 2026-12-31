r"""Gemini TTS voice, one part per script line: the same files as voice_edge.py, so every later step is unchanged.

    python -I -X utf8 voice_gemini.py script.txt --out voice\ --lang ur [--voice Orus] [--style "..."] [--via auto]

Two routes to Gemini (--via):
  animstudio  through a local AnimStudio install (`AnimStudio.YouTubeCli tts-batch`): the API key, quota tracking and
              model fallback stay inside that app; this script never sees the key.
  api         straight to the Gemini API with the key in the environment variable GEMINI_API_KEY (or
              GOOGLE_API_KEY). The key is sent only in the x-goog-api-key header; it is never printed or written.
  auto        (default) animstudio when voice.json names an AnimStudio install that exists, else api when a key is
              set, else stop and say what is missing.

Per-computer defaults live OUTSIDE the skill, so the skill can be shared without anyone's settings in it:
  %LOCALAPPDATA%\rangmanch\voice.json   (macOS/Linux: ~/.config/rangmanch/voice.json; RANGMANCH_VOICE_CONFIG overrides)
  {"engine": "gemini", "via": "animstudio", "voice": "Orus", "model": "gemini-3.8-flash-tts",
   "animstudio_cli": "D:/path/AnimStudio.YouTubeCli.csproj", "animstudio_user": "<AnimStudio user id>"}
`--show-config` prints the defaults in force (never a key). Flags always win over voice.json.

script.txt: one spoken line per text line; blank lines and # lines skipped; {pause 0.7} adds silence there.
Names the voice says wrongly: --say "Jhelum=Jay-lum" / --say-file say.json (voice only; captions keep the script).

Writes into --out (same as voice_edge.py):
    parts/NN.txt, parts/NN.wav   exact text and audio of each line (parts/NN.say.txt when a respelling changed it)
    voice.wav, voice.mp3         all lines joined with --gap seconds between them
    words.json                   {"lines", "words"} on the voice.wav clock. Gemini returns no word times, so words
                                 inside a line are ESTIMATED from letter counts ("timing": "estimated"); line starts
                                 and ends are exact. Good enough for the storyboard; for the final film run
                                 transcribe.py voice.wav --script script.txt --out voice\words.json for real word times.
    .gemini_cache/               one WAV per spoken piece, keyed by model+voice+style+language+text, so a re-run only
                                 asks Gemini for lines that changed (free-tier keys have a small daily request limit).
"""
import argparse
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import wave

SR = 48000
PAUSE_RE = re.compile(r"\{pause\s+([0-9.]+)\}", re.I)
API_BASE = "https://generativelanguage.googleapis.com/v1beta"
DEFAULT_MODEL = "gemini-3.8-flash-tts"
DEFAULT_VOICE = "Orus"
STYLES = {
    "ur": "warm, unhurried Urdu storyteller (dastango), clear diction, expressive but never theatrical",
    "hi": "warm, unhurried Hindi storyteller, clear diction, expressive but never theatrical",
    "en": "warm, unhurried storyteller, clear diction, expressive but never theatrical",
}
MAX_STYLE = 300
MAX_TEXT = 2000


def config_path():
    if os.environ.get("RANGMANCH_VOICE_CONFIG"):
        return os.environ["RANGMANCH_VOICE_CONFIG"]
    base = os.environ.get("LOCALAPPDATA") or os.path.join(os.path.expanduser("~"), ".config")
    return os.path.join(base, "rangmanch", "voice.json")


def load_config():
    p = config_path()
    if not os.path.isfile(p):
        return {}, p
    try:
        with open(p, encoding="utf-8") as f:
            cfg = json.load(f)
    except (OSError, ValueError) as e:
        sys.exit(f"{p} is not valid JSON ({e}); fix or delete it")
    if not isinstance(cfg, dict):
        sys.exit(f"{p} must hold a JSON object")
    for k in ("api_key", "key", "gemini_api_key"):
        if k in cfg:
            sys.exit(f"{p} holds a key field '{k}'. Keys never go in voice.json: set the GEMINI_API_KEY environment "
                     "variable (or use the AnimStudio route) and remove that field.")
    return cfg, p


def api_key():
    return os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")


def run(cmd, **kw):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)
    if p.returncode != 0:
        sys.exit("command failed: " + " ".join(cmd[:3]) + " ...\n" + (p.stderr or p.stdout)[-2000:])
    return p


def respell(piece, say):
    out = []
    for tok in piece.split():
        lead, core, trail = re.match(r"^(\W*)(.*?)(\W*)$", tok).groups()
        out.append(lead + say.get(core.lower(), core) + trail)
    return " ".join(out)


def cache_key(model, voice, style, lang, text):
    return hashlib.sha256("|".join([model, voice, style, lang, text]).encode("utf-8")).hexdigest()[:20]


# ---------- route 1: AnimStudio tts-batch (key stays in the app) ----------
def speak_animstudio(jobs, cache, cfg, model, lang):
    cli, user = cfg.get("animstudio_cli"), cfg.get("animstudio_user")
    if not cli or not os.path.isfile(cli):
        sys.exit(f"AnimStudio CLI project not found: {cli!r}. Set animstudio_cli in {config_path()}, or use --via api.")
    if not user or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", str(user)):
        sys.exit(f"animstudio_user is missing or malformed in {config_path()}")
    if not shutil.which("dotnet"):
        sys.exit("dotnet not found (needed for the AnimStudio route); use --via api instead")
    job = [{"id": k, "text": t, "voice": v, "style": s, "lang": lang} for k, t, v, s in jobs]
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
        json.dump(job, f, ensure_ascii=False)
        job_path = f.name
    try:
        cmd = ["dotnet", "run", "--no-build", "--project", cli, "--", "tts-batch",
               "--user", str(user), "--in", job_path, "--out-dir", cache]
        if model:
            cmd += ["--model", model]
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    finally:
        os.remove(job_path)
    for line in (p.stdout + p.stderr).splitlines():
        if line.startswith(("OK", "FAIL", "SKIP", "ERROR")):
            print("  animstudio: " + line)
    missing = [k for k, *_ in jobs if not os.path.isfile(os.path.join(cache, k + ".wav"))]
    if missing:
        sys.exit(f"AnimStudio produced no audio for {len(missing)} piece(s) (exit {p.returncode}). If it says no key, "
                 "add the Gemini key in AnimStudio (setting Ai:Secrets:gemini-tts); or use --via api / voice_edge.py.")


# ---------- route 2: the Gemini API directly (key from the environment) ----------
def _post(model, body, key):
    req = urllib.request.Request(f"{API_BASE}/models/{model}:generateContent",
                                 data=json.dumps(body).encode("utf-8"), method="POST",
                                 headers={"Content-Type": "application/json", "x-goog-api-key": key})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.load(r)


def _api_error(e):
    try:
        msg = json.load(e).get("error", {}).get("message", "")
    except Exception:  # noqa: BLE001  the body is only used for the message
        msg = ""
    return f"HTTP {e.code}: {msg[:300]}"


def speak_api(jobs, cache, model):
    key = api_key()
    if not key:
        sys.exit("No Gemini key: set the GEMINI_API_KEY environment variable (get one at aistudio.google.com), "
                 "or use the AnimStudio route, or the free test voice voice_edge.py.")
    for k, text, voice, style in jobs:
        speech = {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}
        rich = {"contents": [{"parts": [{"text": text, "speechMetadata": {"style": style}}]}],
                "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": speech}}
        try:
            doc = _post(model, rich, key)
        except urllib.error.HTTPError as e:
            if e.code != 400:
                sys.exit(f"Gemini TTS failed for piece {k}: {_api_error(e)}")
            # older TTS models reject speechMetadata: send the text alone
            plain = {"contents": [{"parts": [{"text": text}]}],
                     "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": speech}}
            try:
                doc = _post(model, plain, key)
            except urllib.error.HTTPError as e2:
                sys.exit(f"Gemini TTS failed for piece {k}: {_api_error(e2)}")
        except urllib.error.URLError as e:
            sys.exit(f"Gemini TTS could not be reached: {e.reason}")
        pcm = b""
        for cand in doc.get("candidates", [])[:1]:
            for part in cand.get("content", {}).get("parts", []):
                data = part.get("inlineData", {}).get("data")
                if data:
                    pcm += base64.b64decode(data)
        if not pcm:
            reason = (doc.get("candidates") or [{}])[0].get("finishReason", "no audio")
            sys.exit(f"Gemini returned no audio for piece {k} ({reason})")
        with wave.open(os.path.join(cache, k + ".wav"), "wb") as w:  # Gemini TTS: 24 kHz mono 16-bit PCM
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
        print(f"  api: OK {k}")


# ---------- audio helpers ----------
def load_trimmed(wav_in, margin_in, margin_out):
    """Decode to 48 kHz mono, cut the silence Gemini leaves before and after the speech, keep small margins."""
    trim = ("silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.02,areverse,"
            "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.02,areverse")
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", wav_in, "-af", trim, "-ac", "1", "-ar", str(SR),
                        "-f", "s16le", "-"], capture_output=True)
    if p.returncode != 0 or not p.stdout:
        sys.exit(f"ffmpeg could not read {wav_in}: " + p.stderr.decode("utf-8", "replace")[-800:])
    return silence(margin_in) + p.stdout + silence(margin_out)


def silence(sec):
    return b"\x00\x00" * int(round(sec * SR))


def estimate_words(piece, t0, t1):
    """Spread a piece's words over [t0, t1] by letter count (plus a little per word for the gap between them)."""
    words = piece.split()
    weights = [len(re.sub(r"[\W_]+", "", w)) + 1.5 for w in words]
    total, t, out = sum(weights), t0, []
    for w, wt in zip(words, weights):
        d = (t1 - t0) * wt / total
        out.append({"w": w, "start": round(t, 3), "end": round(t + d * 0.92, 3)})
        t += d
    return out


def main():
    cfg, cfg_path = load_config()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("script", nargs="?")
    ap.add_argument("--out")
    ap.add_argument("--lang", choices=["ur", "hi", "en"], default=cfg.get("lang", "ur"), help="language spoken")
    ap.add_argument("--voice", default=cfg.get("voice", DEFAULT_VOICE), help="Gemini prebuilt voice, e.g. Orus, Charon, Kore, Puck, Leda")
    ap.add_argument("--style", help="delivery note for the voice (default: a calm storyteller in --lang)")
    ap.add_argument("--model", help=f"Gemini TTS model (default {DEFAULT_MODEL}, or voice.json's model)")
    ap.add_argument("--via", choices=["auto", "animstudio", "api"], default=cfg.get("via", "auto"))
    ap.add_argument("--gap", type=float, default=0.55, help="silence between lines, seconds")
    ap.add_argument("--margin-in", type=float, default=0.04)
    ap.add_argument("--margin-out", type=float, default=0.15)
    ap.add_argument("--lead", type=float, default=0.30)
    ap.add_argument("--tail", type=float, default=1.20)
    ap.add_argument("--say", action="append", default=[], help='respelling for the voice only, e.g. "Jhelum=Jay-lum"')
    ap.add_argument("--say-file")
    ap.add_argument("--count", action="store_true", help="only print how many Gemini requests this script needs")
    ap.add_argument("--show-config", action="store_true", help="print the defaults in force (never a key) and exit")
    a = ap.parse_args()
    model_asked = a.model or cfg.get("model")  # an explicit choice; AnimStudio otherwise uses its own setting
    a.model = model_asked or DEFAULT_MODEL

    cfg_style = cfg.get("style")
    if isinstance(cfg_style, dict):  # voice.json may hold one style per language
        cfg_style = cfg_style.get(a.lang)
    style = a.style or cfg_style or STYLES[a.lang]
    style = re.sub(r"[\x00-\x1f]", " ", style).strip()[:MAX_STYLE]
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,40}", a.voice):
        sys.exit(f"--voice {a.voice!r} is not a Gemini voice name")
    if not re.fullmatch(r"[a-z0-9.-]{1,60}", a.model):
        sys.exit(f"--model {a.model!r} is not a model id")
    via = a.via
    if via == "auto":
        via = "animstudio" if cfg.get("animstudio_cli") and os.path.isfile(cfg["animstudio_cli"]) else "api"

    if a.show_config:
        print(f"config file : {cfg_path} ({'found' if cfg else 'none'})")
        print(f"route       : {via}  (asked: {a.via})")
        print(f"model/voice : {a.model} / {a.voice}   language {a.lang}")
        print(f"style       : {style}")
        print(f"GEMINI_API_KEY set: {'yes' if api_key() else 'no'}")
        if via == "animstudio":
            print(f"AnimStudio  : {cfg.get('animstudio_cli')} (exists: {os.path.isfile(cfg.get('animstudio_cli') or '')})")
        return
    if not a.script or not a.out:
        ap.error("script and --out are required")

    say = {}
    if a.say_file:
        with open(a.say_file, encoding="utf-8") as f:
            say.update({k.lower(): v for k, v in json.load(f).items()})
    for pair in a.say:
        k, _, v = pair.partition("=")
        if not v:
            sys.exit(f"--say needs word=respelling, got {pair!r}")
        say[k.strip().lower()] = v.strip()

    with open(a.script, encoding="utf-8") as f:
        lines = [l.strip() for l in f if l.strip() and not l.strip().startswith("#")]
    if not lines:
        sys.exit("script is empty")

    # every spoken piece (a line split at its {pause} tokens), with its cache key
    plan = []
    for i, line in enumerate(lines, 1):
        pieces = PAUSE_RE.split(line)
        items = []
        for k, piece in enumerate(pieces):
            if k % 2 == 1:
                items.append(("pause", float(piece)))
                continue
            piece = piece.strip()
            if not piece:
                continue
            spoken = respell(piece, say)
            if len(spoken) > MAX_TEXT:
                sys.exit(f"line {i} is {len(spoken)} characters; split it (one spoken line per text line)")
            items.append(("speak", piece, spoken, cache_key(a.model, a.voice, style, a.lang, spoken)))
        plan.append((i, line, items))

    cache = os.path.join(a.out, ".gemini_cache")
    os.makedirs(cache, exist_ok=True)
    todo, seen = [], set()
    for _, _, items in plan:
        for it in items:
            if it[0] == "speak" and it[3] not in seen and not os.path.isfile(os.path.join(cache, it[3] + ".wav")):
                seen.add(it[3])
                todo.append((it[3], it[2], a.voice, style))
    pieces_total = sum(1 for _, _, its in plan for it in its if it[0] == "speak")
    chars = sum(len(t) for _, t, _, _ in todo)
    print(f"Gemini TTS via {via}: {a.model}, voice {a.voice}, {a.lang}. {pieces_total} pieces, "
          f"{len(todo)} new request(s) ({chars} characters), {pieces_total - len(todo)} from cache.")
    if a.count:
        return
    if todo:
        if via == "animstudio":
            speak_animstudio(todo, cache, cfg, model_asked, a.lang)
        else:
            speak_api(todo, cache, a.model)

    os.makedirs(os.path.join(a.out, "parts"), exist_ok=True)
    pcm, clock, out_lines, flat = [silence(a.lead)], a.lead, [], []
    for i, line, items in plan:
        part_pcm, part_words, part_clock, said = [], [], 0.0, []
        for it in items:
            if it[0] == "pause":
                part_pcm.append(silence(it[1])); part_clock += it[1]
                continue
            _, piece, spoken, key = it
            said.append(spoken)
            frames = load_trimmed(os.path.join(cache, key + ".wav"), a.margin_in, a.margin_out)
            dur = len(frames) / 2 / SR
            part_words += estimate_words(piece, part_clock + a.margin_in, part_clock + dur - a.margin_out)
            part_pcm.append(frames); part_clock += dur
        if not part_words:
            sys.exit(f"line {i} has no spoken words")
        text = re.sub(r"\s+", " ", PAUSE_RE.sub(" ", line)).strip()
        with wave.open(os.path.join(a.out, "parts", f"{i:02d}.wav"), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(b"".join(part_pcm))
        with open(os.path.join(a.out, "parts", f"{i:02d}.txt"), "w", encoding="utf-8") as f:
            f.write(text + "\n")
        if " ".join(said) != text:
            with open(os.path.join(a.out, "parts", f"{i:02d}.say.txt"), "w", encoding="utf-8") as f:
                f.write(" ".join(said) + "\n")
        lw = [{"w": w["w"], "start": round(clock + w["start"], 3), "end": round(clock + w["end"], 3), "line": i} for w in part_words]
        out_lines.append({"i": i, "text": text, "start": lw[0]["start"], "end": lw[-1]["end"], "part": f"parts/{i:02d}.wav", "words": lw})
        flat.extend(lw)
        pcm.extend(part_pcm); clock += part_clock
        if i < len(plan):
            pcm.append(silence(a.gap)); clock += a.gap
        print(f"line {i:02d}  {lw[0]['start']:6.2f}-{lw[-1]['end']:6.2f}  {text}")

    pcm.append(silence(a.tail)); clock += a.tail
    vw = os.path.join(a.out, "voice.wav")
    with wave.open(vw, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(b"".join(pcm))
    run(["ffmpeg", "-y", "-v", "error", "-i", vw, "-c:a", "libmp3lame", "-b:a", "192k", os.path.join(a.out, "voice.mp3")])
    meta = {"source": f"Gemini TTS ({a.model}, via {via})", "voice": a.voice, "style": style, "lang": a.lang, "say": say,
            "timing": "estimated", "duration": round(clock, 3), "clock": "voice.wav", "lines": out_lines, "words": flat}
    with open(os.path.join(a.out, "words.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    speech = flat[-1]["end"] - flat[0]["start"]
    print(f"\n{len(plan)} lines, {len(flat)} words, voice.wav {clock:.2f} s, speech {speech:.2f} s, "
          f"{len(flat) / speech:.2f} words/s. Word times inside lines are estimated: run transcribe.py for the final film.")


if __name__ == "__main__":
    main()
