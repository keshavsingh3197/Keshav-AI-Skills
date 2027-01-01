"""Rangmanch katha production steps for one film folder <films>/<slug>.

    python -I -X utf8 katha.py voice <slug>          # Gemini lite, Orus; waits out quota limits and retries
    python -I -X utf8 katha.py cards <slug> "<accent words>"
    python -I -X utf8 katha.py board <slug>          # make_plan.py -> plan.json, check_plan + check_granth + check_canon, storyboard
    python -I -X utf8 katha.py film <slug>           # render, sound, master, QA, thumbnail
    python -I -X utf8 katha.py draft <slug>          # picture only, no voice yet: drafts/<slug>_<fmt>_novoice.mp4
    python -I -X utf8 katha.py remaster <slug>       # master + QA again from out/<slug>_<fmt>_premaster.mp4
Prints one RESULT line at the end of each step.
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import FILMS, SKILL
MODEL = "gemini-3.8-flash-lite-tts"
MUSIC = f"{FILMS}/govardhan/music/mixkit-indian-meditations-21.mp3"
MUSIC_SRC = "Indian Meditations, Ahjay Stelino, https://mixkit.co/free-stock-music/tag/indian/"
MUSIC_LIC = "Mixkit Stock Music Free License (YouTube allowed)"
PY = [sys.executable, "-I", "-X", "utf8"]


def run(cmd, cwd=None, log=None, check=True):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (p.stdout or "") + (p.stderr or "")
    if log:
        with open(log, "a", encoding="utf-8") as f:
            f.write("$ " + " ".join(map(str, cmd)) + "\n" + out + "\n")
    if check and p.returncode != 0:
        print(out[-3000:])
        raise SystemExit(f"RESULT: FAIL ({os.path.basename(str(cmd[1]))} exit {p.returncode})")
    return p.returncode, out


def quota_wait():
    """Seconds to wait: per-day limit -> its retryDelay (capped 10 min), else a minute."""
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        return 60
    body = {"contents": [{"parts": [{"text": "ॐ"}]}], "generationConfig": {"responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Orus"}}}}}
    r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                               data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": key})
    try:
        urllib.request.urlopen(r, timeout=60)
        return 5
    except urllib.error.HTTPError as e:
        try:
            d = json.loads(e.read())
        except ValueError:
            return 60
        perday, delay = False, 60
        for det in d.get("error", {}).get("details", []):
            for v in det.get("violations", []):
                if "PerDay" in (v.get("quotaId") or ""):
                    perday = True
            if "retryDelay" in det:
                delay = int(float(det["retryDelay"].rstrip("s")))
        return min(max(delay, 60), 600) if perday else max(delay, 60)
    except Exception:
        return 120


def voice(slug):
    d = f"{FILMS}/{slug}"
    log = f"{d}/voice_log.txt"
    for attempt in range(200):
        code, out = run(PY + [f"{SKILL}/scripts/voice_gemini.py", f"{d}/script.txt", "--out", f"{d}/voice", "--lang", "hi",
                              "--via", "api", "--model", MODEL], log=log, check=False)
        if code == 0:
            print(out.strip().splitlines()[-1])
            print("RESULT: OK voice")
            return
        w = quota_wait()
        print(f"  voice attempt {attempt + 1}: not finished; waiting {w} s", flush=True)
        time.sleep(w)
    raise SystemExit("RESULT: FAIL voice (gave up)")


def cards(slug, accent):
    d = f"{FILMS}/{slug}"
    run(PY + [f"{SKILL}/scripts/make_cards.py", "--words", f"{d}/voice/words.json", "--script", f"{d}/script.txt",
              "--mode", "hindi", "--accent", accent, "--out", f"{d}/captions.json"], log=f"{d}/log.txt")
    print("RESULT: OK cards")


def fmt(d):
    return json.load(open(f"{d}/plan.json", encoding="utf-8"))["format"]


def board(slug):
    d = f"{FILMS}/{slug}"
    run(PY + [f"{d}/make_plan.py"], cwd=d, log=f"{d}/log.txt")
    _, out = run(PY + [f"{SKILL}/scripts/check_plan.py", f"{d}/plan.json"], log=f"{d}/log.txt", check=False)
    for l in out.splitlines():
        if l.startswith(("FAIL", "WARN", "RESULT")):
            print(" ", l)
    # granth: every line sourced; canon: every character drawn and acting as the granth describes
    _, go = run(PY + [f"{SKILL}/scripts/check_granth.py", d], log=f"{d}/log.txt", check=False)
    _, co = run(PY + [f"{SKILL}/scripts/check_canon.py", f"{d}/plan.json"], log=f"{d}/log.txt", check=False)
    _, sc = run(PY + [f"{SKILL}/scripts/check_scenes.py", d], log=f"{d}/log.txt", check=False)
    for l in sc.splitlines():  # scene plan: unique places, nobody cut off (warnings only)
        if l.startswith(("FAIL", "WARN", "SCENES")):
            print(" ", l)
    for l in (go + co).splitlines():
        if l.startswith(("FAIL", "GRANTH", "CANON")):
            print(" ", l)
    if "GRANTH FAIL" in go or "CANON FAIL" in co:
        out = out.replace("RESULT: PASS", "RESULT: FAIL (granth/canon)")
    _, so = run(PY + [f"{SKILL}/scripts/sfx_cues.py", f"{d}/plan.json", "--work", f"{d}/sound", "--plan-only"], log=f"{d}/log.txt", check=False)
    print(" ", [l for l in so.splitlines() if "SILENT" in l][:1])
    f = fmt(d)
    _, ro = run(["node", "render.mjs", f"{d}/plan.json", "--stills", "1", "--no-video", "--out", f"{d}/out/film_silent_{f}.mp4",
                 "--size", f], cwd=f"{SKILL}/engine", log=f"{d}/log.txt")
    for l in ro.splitlines():
        if "warn" in l.lower():
            print(" ", l.strip())
    print(f"RESULT: {'OK' if 'RESULT: PASS' in out else 'CHECK-FAIL'} board -> {d}/out/storyboard.jpg")



def measure(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    p = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", r.stderr)
    return (float(i[-1]) if i else -99.0), (float(p[-1]) if p and p[-1] != "-inf" else -99.0)


def master(pre, final, log):
    """30 Hz-12 kHz band-limit (AAC overshoots 4-7 dB on bright sfx), make-up gain, 4x oversampled limiter, AAC 192k.
    Measured after encoding and adjusted until -14.8 >= I >= -13.4 LUFS and true peak <= -1.2 dBTP."""
    def enc(gain, lim):
        run(["ffmpeg", "-y", "-v", "error", "-i", pre, "-map", "0:v", "-map", "0:a", "-c:v", "copy", "-af",
             f"highpass=f=30,lowpass=f=12000,volume={gain:.2f}dB,aresample=192000,"
             f"alimiter=limit={lim:.3f}:attack=1:release=60:level=false,aresample=48000",
             "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", final], log=log)
        lufs, tp = measure(final)
        print(f"  master: gain {gain:+.2f} dB, limit {lim:.3f} -> {lufs:.1f} LUFS, {tp:.1f} dBTP")
        tried.append((gain, lim, lufs, tp))
        return lufs, tp

    # A dense mix overshoots the limiter when driven hard, so a gain step that brings the peak back over the
    # ceiling is undone (smaller step) rather than answered by squeezing the limiter again.
    tried, gain, lim, raised = [], 1.0, 0.6, 0.0
    for _ in range(8):
        lufs, tp = enc(gain, lim)
        if tp <= -1.2 and -14.8 <= lufs <= -13.4:
            return
        if tp > -1.2:
            if raised > 0:
                gain -= raised / 2
                raised = 0.0
            else:
                lim *= 10 ** ((-1.6 - tp) / 20)
        elif lufs < -14.8:
            raised = min(2.0, max(0.4, -14.0 - lufs))
            gain += raised
        else:
            gain -= 0.5
            raised = 0.0
    # No try met the tight target: keep the one closest to -14 LUFS that still meets QA (-15..-13 LUFS, <= -1.0 dBTP).
    ok = [t for t in tried if t[3] <= -1.0 and -15.0 <= t[2] <= -13.0]
    if ok:
        g, l, *_ = min(ok, key=lambda t: abs(t[2] + 14.0))
        if (g, l) != tried[-1][:2]:
            enc(g, l)

def film(slug, remaster_only=False):
    d = f"{FILMS}/{slug}"
    if json.load(open(f"{d}/plan.json", encoding="utf-8")).get("estimated_timing"):
        raise SystemExit("RESULT: FAIL film (plan is on estimated timing: voice it, then run board again)")
    f = fmt(d)
    log = f"{d}/log.txt"
    if remaster_only:
        final = f"{d}/{slug}_{f}.mp4"
        master(f"{d}/out/{slug}_{f}_premaster.mp4", final, log)
        _, qa = run(PY + [f"{SKILL}/scripts/qa_score.py", final, "--plan", f"{d}/plan.json", "--sound", f"{d}/sound/loudness.json"],
                    log=log, check=False)
        score = re.search(r"QA SCORE (\d+)/100, (\d+) FAIL", qa)
        for l in qa.splitlines():
            if l.startswith(("FAIL", "QA SCORE")):
                print(" ", l)
        print(f"RESULT: {'OK' if score and score.group(2) == '0' else 'QA-FAIL'} remaster -> {final} ({score.group(0) if score else 'no score'})")
        return
    run(["node", "render.mjs", f"{d}/plan.json", "--out", f"{d}/out/film_silent_{f}.mp4", "--size", f], cwd=f"{SKILL}/engine", log=log)
    os.makedirs(f"{d}/out", exist_ok=True)
    pre = f"{d}/out/{slug}_{f}_premaster.mp4"
    run(PY + [f"{SKILL}/scripts/sfx_cues.py", f"{d}/plan.json", "--video", f"{d}/out/film_silent_{f}.mp4",
              "--voice", f"{d}/voice/voice.wav", "--words", f"{d}/voice/words.json", "--music", MUSIC, "--music-start", "0",
              "--music-source", MUSIC_SRC, "--music-license", MUSIC_LIC, "--out", pre, "--work", f"{d}/sound", "--duck", "3"], log=log)
    final = f"{d}/{slug}_{f}.mp4"
    master(pre, final, log)
    _, qa = run(PY + [f"{SKILL}/scripts/qa_score.py", final, "--plan", f"{d}/plan.json", "--sound", f"{d}/sound/loudness.json"],
                log=log, check=False)
    for l in qa.splitlines():
        if l.startswith(("FAIL", "WARN", "QA SCORE")):
            print(" ", l)
    with open(f"{d}/sound/SOUND.md", "a", encoding="utf-8") as fh:
        fh.write("\n## After the sound pass\n- Final file: 30 Hz-12 kHz band-limit, 4x oversampled peak limiter (tightened until true peak <= -1.2 dBTP after AAC), AAC 192k, video copied.\n"
                 f"- Voice: Gemini {MODEL}, voice Orus. Word times inside lines are estimated; line times exact.\n")
    thumbnail(d, f, log)
    score = re.search(r"QA SCORE (\d+)/100, (\d+) FAIL", qa)
    print(f"RESULT: {'OK' if score and score.group(2) == '0' else 'QA-FAIL'} film -> {final} ({score.group(0) if score else 'no score'})")


def thumbnail(d, f, log):
    """Renders youtube_pack/thumb.plan.json at 1.2 s and writes youtube_pack/thumbnail.jpg (1280 or 720 wide)."""
    tp = f"{d}/youtube_pack/thumb.plan.json"
    if os.path.exists(tp):
        import shutil
        shutil.rmtree(f"{d}/youtube_pack/storyboard", ignore_errors=True)
        run(["node", "render.mjs", tp, "--at", "1.2", "--no-video", "--out", f"{d}/youtube_pack/thumb.mp4", "--size", f],
            cwd=f"{SKILL}/engine", log=log)
        pngs = sorted(os.listdir(f"{d}/youtube_pack/storyboard"))
        w = 1280 if f == "16x9" else 720
        run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/youtube_pack/storyboard/{pngs[0]}", "-vf", f"scale={w}:-2:flags=lanczos",
             "-q:v", "3", f"{d}/youtube_pack/thumbnail.jpg"], log=log)


def draft(slug):
    """Picture only, before the voice exists: renders the current plan (estimated timing is fine) with captions and no
    audio to drafts/<slug>_<fmt>_novoice.mp4, plus the thumbnail. Never scheduled: the final film is rendered again on
    the real voice (film step), with voice, music and sound effects."""
    d = f"{FILMS}/{slug}"
    f = fmt(d)
    log = f"{d}/log.txt"
    os.makedirs(f"{d}/drafts", exist_ok=True)
    out = f"{d}/drafts/{slug}_{f}_novoice.mp4"
    run(["node", "render.mjs", f"{d}/plan.json", "--out", out, "--size", f], cwd=f"{SKILL}/engine", log=log)
    thumbnail(d, f, log)
    est = json.load(open(f"{d}/plan.json", encoding="utf-8")).get("estimated_timing")
    json.dump({"video": out, "format": f, "timing": "estimated" if est else "real voice", "audio": "none (voice pending)"},
              open(f"{d}/drafts/draft.json", "w", encoding="utf-8"), indent=1)
    print(f"RESULT: OK draft -> {out}")


if __name__ == "__main__":
    step, slug = sys.argv[1], sys.argv[2]
    {"voice": lambda: voice(slug), "cards": lambda: cards(slug, sys.argv[3]), "board": lambda: board(slug),
     "film": lambda: film(slug), "draft": lambda: draft(slug), "remaster": lambda: film(slug, True)}[step]()
