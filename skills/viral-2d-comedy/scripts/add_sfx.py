"""Add CC0 sound effects to a rendered viral-2d-comedy episode.

Usage: python add_sfx.py <episode_dir> [<episode_dir> ...]

Cues come from storyboard/episode_plan.json:
  act change        -> whoosh_cut       (soft cut whoosh)
  sticker pop       -> swish_soft       (short, quiet)
  speedlines act    -> swish_soft       (louder arm-move swish)
  shake + slap      -> chop + thud_soft (slap / hit)
  shake (no slap)   -> hit_low          (shock hit, trimmed)
  outro act         -> badum + laugh    (punchline; the act starting with it adds no whoosh/boing,
                                         and story sounds are cut off before it)
Optional storyboard/sfx_extra.json: [{"kind": "dhol"|"ghungroo"|"tabla"|<sfx name>, "t0": s, "t1": s, "gain": dB}]
for beds such as a wedding dhol.

The voice track is kept at its own level; effects sit under it and a limiter stops clipping.
Originals are kept in verify/nosfx/ the first time, and every run mixes from those clean copies,
so running it twice never stacks effects.
"""
import json, os, re, shutil, subprocess, sys, glob

import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths
SFX = paths.SFX
IND = paths.SFX_INDIAN
COM = paths.SFX_COMEDY
FILES = {
    "whoosh": os.path.join(SFX, "whoosh_cut.ogg"),
    "swish": os.path.join(SFX, "swish_soft.ogg"),
    "chop": os.path.join(SFX, "chop.ogg"),
    "thud": os.path.join(SFX, "thud_soft.ogg"),
    "hit": os.path.join(SFX, "hit_low.ogg"),
    "boom": os.path.join(SFX, "boom_deep.ogg"),
    "gong": os.path.join(SFX, "gong.ogg"),
    "riser": os.path.join(SFX, "riser_soft.ogg"),
    "clack": os.path.join(SFX, "clack_ceramic.ogg"),
    "dhol": os.path.join(IND, "dhol_beat.ogg"),
    "ghungroo": os.path.join(IND, "ghungroo_steps.ogg"),
    "tabla": os.path.join(IND, "tabla_loop.ogg"),
    # real CC0 comedy recordings (assets/sfx/CREDITS.txt): never synthesised
    "boing": os.path.join(COM, "boing.ogg"),
    "slap": os.path.join(COM, "slap.ogg"),
    "laugh": os.path.join(COM, "laugh_crowd.ogg"),
    "laugh2": os.path.join(COM, "laugh_crowd2.ogg"),  # second real audience, used on even episodes
    "phone": os.path.join(COM, "phone_ring.ogg"),
    "pop": os.path.join(COM, "pop.ogg"),
    "slide_down": os.path.join(COM, "slide_down.ogg"),
    "slide_up": os.path.join(COM, "slide_up.ogg"),
    "badum": os.path.join(COM, "badum_tss.ogg"),
    "scratch": os.path.join(COM, "record_scratch.ogg"),
    "trombone": os.path.join(COM, "sad_trombone.ogg"),
    "gasp": os.path.join(COM, "gasp_crowd.ogg"),
    "cracker": os.path.join(COM, "cracker_bang.ogg"),
    "fireworks": os.path.join(COM, "fireworks_bed.ogg"),
    "steps": os.path.join(COM, "footsteps.ogg"),
    "amb_outdoor": os.path.join(COM, "amb_outdoor.ogg"),
    "amb_indoor": os.path.join(COM, "amb_indoor.ogg"),
    "amb_crowd": os.path.join(COM, "amb_crowd.ogg"),
}
# scene file names that mean "indoors" (quiet room tone); everything else gets the outdoor birds bed
INDOOR = ("room", "office", "cabin", "thana", "clinic", "hospital", "shop", "class", "kitchen")
# gains put each bed's mean ~26 dB under the dialogue (VOICE_TARGET -16): there, not noticed
# busy public places get a soft crowd murmur instead of the quiet village bed
CROWD = ("bus stand", "tea stall", "chowk", "shaadi", "pandal", "thana", "market", "bazaar", "station")
# beds sit about 42-44 dB mean below full scale (~26 dB under the levelled voice); the crowd is speech-like, so 1.5 dB lower
AMB_GAIN = {"amb_outdoor": -19, "amb_indoor": -24, "amb_crowd": -24}
LOOPED = ("amb_outdoor", "amb_indoor", "amb_crowd", "fireworks")  # 30 s beds, looped under longer episodes


def cues_for(plan, ep):
    cues = []  # (kind, start, trim_seconds, gain_db)
    acts = plan["acts"]
    # The last story act starts with the outro, so its cut whoosh and speedline boing landed on top of the
    # ba-dum-tss + laugh (4 sounds in 0.5 s). Keep the punchline clean: only the sting and the laugh there.
    outro_t = min((float(a["start"]) for a in acts if a.get("bg") == "outro"), default=1e9)
    for i, a in enumerate(acts):
        s = float(a["start"])
        if a.get("bg") != "outro" and abs(s - outro_t) < 0.35:
            for st in a.get("stickers", []):
                cues.append(("pop", float(st["t0"]), 0.15, -8))
            continue
        if i > 0 and a.get("bg") != "outro":
            cues.append(("whoosh", max(0.0, s - 0.07), 0.3, -17))
        if a.get("bg") == "outro":
            # punchline sting, then a short real audience laugh under the last line
            cues.append(("badum", s, 2.4, -9))
            # alternate two real audiences by episode number so back-to-back Shorts don't end on the same laugh
            m = re.match(r"ep(\d+)_", os.path.basename(os.path.normpath(ep)))
            laugh = "laugh2" if m and int(m.group(1)) % 2 == 0 and os.path.isfile(FILES["laugh2"]) else "laugh"
            cues.append((laugh, s + 0.5, 4.0, -15))
            continue
        if a.get("speedlines"):
            cues.append(("boing", max(0.0, s + 0.1), 1.2, -13))
        sh = a.get("shake")
        if sh:
            slap = any("slap" in (x.get("gesture", "") + x.get("speakGesture", "")) for x in a.get("actors", []))
            t = float(sh[0])
            if slap:
                cues.append(("slap", t, 0.4, -6))
            else:
                cues.append(("scratch", t, 0.9, -13))
        for st in a.get("stickers", []):
            cues.append(("pop", float(st["t0"]), 0.15, -8))
    # footsteps where the renderer walks someone on, off or across at an act change (same rules as the renderer:
    # only between acts on the same background, never into the outro)
    for i in range(1, len(acts)):
        p, c = acts[i - 1], acts[i]
        if p.get("bg") != c.get("bg") or "outro" in (p.get("bg"), c.get("bg")):
            continue
        px = {a["id"]: a.get("x1", a.get("x", 540)) for a in p.get("actors", [])}
        cx = {a["id"]: a.get("x0", a.get("x", 540)) for a in c.get("actors", [])}
        enter_exit = set(px) ^ set(cx)
        crossing = any(abs(px[k] - cx[k]) > 60 for k in set(px) & set(cx))
        if (enter_exit or crossing) and abs(float(c["start"]) - outro_t) >= 0.35:  # punchline stays clean
            cues.append(("steps", float(c["start"]) + 0.05, 0.8 if enter_exit else 0.5, -21))
    extra = os.path.join(ep, "storyboard", "sfx_extra.json")
    if os.path.exists(extra):
        for e in json.load(open(extra, encoding="utf-8")):
            t0, t1 = float(e["t0"]), float(e["t1"])
            if t0 < outro_t:
                t1 = min(t1, outro_t - 0.05)  # story sounds stop before the punchline sting
            if t1 - t0 >= 0.2:
                cues.append((e["kind"], t0, round(t1 - t0, 3), float(e.get("gain", -24))))
    # Quiet place ambience under each run of acts on one background, so scenes don't sit in dead silence between
    # lines. Skipped when the story already has a bed (fireworks).
    if not any(c[0] == "fireworks" for c in cues) and all(os.path.isfile(FILES[k]) for k in ("amb_outdoor", "amb_indoor")):
        runs = []
        for a in acts:
            if a.get("bg") == "outro":
                continue
            s0, s1 = float(a["start"]), float(a["end"])
            if runs and runs[-1][0] == a.get("bg") and s0 - runs[-1][2] < 0.05:
                runs[-1][2] = max(runs[-1][2], s1)
            else:
                runs.append([a.get("bg"), s0, s1])
        for bg, s0, s1 in runs:
            scene = str(plan.get("scenes", {}).get(bg, "")).lower()
            kind = ("amb_crowd" if any(w in scene for w in CROWD) and os.path.isfile(FILES["amb_crowd"])
                    else "amb_indoor" if any(w in scene for w in INDOOR) else "amb_outdoor")
            cues.append((kind, s0, round(s1 - s0, 3), AMB_GAIN[kind]))
    return sorted(cues, key=lambda c: c[1])


VOICE_TARGET = -16.0  # mean dB the dialogue is moved to before mixing


def voice_gain(src):
    """Gain (dB) that moves the dialogue's mean level to VOICE_TARGET, without pushing peaks past -1 dB.
    Sources differ by ~10 dB: loud ones were squashed by the limiter, quiet ones made the stickers' pops too loud."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-vn", "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = re.search(r"mean_volume: (-?[\d.]+) dB", r.stderr); x = re.search(r"max_volume: (-?[\d.]+) dB", r.stderr)
    if not m or not x:
        return 0.0
    g = VOICE_TARGET - float(m.group(1))
    g = min(g, -1.0 - float(x.group(1)), 6.0)
    g = max(g, -8.0)
    return round(g, 1) if abs(g) >= 1.0 else 0.0


def mix(src, dst, cues):
    vg = voice_gain(src)
    args = ["ffmpeg", "-v", "error", "-y", "-i", src]
    for k, *_ in cues:
        args += ["-i", FILES[k]]
    parts, labels = [f"[0:a]volume={vg}dB[v0]"], ["[v0]"]
    for n, (k, t, trim, g) in enumerate(cues, start=1):
        ms = int(round(t * 1000))
        fade = min(0.15, trim / 3)
        parts.append(
            f"[{n}:a]aformat=sample_rates=44100:channel_layouts=stereo,"
            + ("aloop=loop=-1:size=1323000," if k in LOOPED else "") + f"atrim=0:{trim:.3f},"
            + ("afade=t=in:d=0.4," if k.startswith("amb") else "") +
            f"afade=t=out:st={max(0.0, trim - fade):.3f}:d={fade:.3f},volume={g}dB,adelay={ms}|{ms}[s{n}]")
        labels.append(f"[s{n}]")
    parts.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=first,alimiter=limit=0.95[aout]")
    args += ["-filter_complex", ";".join(parts), "-map", "0:v", "-map", "[aout]",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst]
    subprocess.run(args, check=True)
    return vg


def main():
    def absent():
        return [p for p in FILES.values() if not os.path.isfile(p) or os.path.getsize(p) == 0]
    if absent():
        print("Some sound effects are missing: downloading them from their CC0 source pages...")
        subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "fetch_sfx.py")])
    missing = absent()
    if missing:
        print("FAIL missing sound effects (nothing mixed):")
        for p in missing:
            print("  " + p)
        print("Re-download each from the CC0 source page listed in CREDITS.txt next to it "
              "(check the page still says Creative Commons 0), convert to OGG with ffmpeg, then run again.")
        sys.exit(1)
    failed = 0
    for ep in sys.argv[1:]:
        vg = None
        name = os.path.basename(os.path.normpath(ep))
        videos = glob.glob(os.path.join(ep, "render", "*.mp4"))
        if not videos:
            print(f"FAIL {name}: no rendered video in render/ (render first)")
            failed += 1
            continue
        plan = json.load(open(os.path.join(ep, "storyboard", "episode_plan.json"), encoding="utf-8"))
        cues = cues_for(plan, ep)
        keep = os.path.join(ep, "verify", "nosfx")
        os.makedirs(keep, exist_ok=True)
        marker = os.path.join(ep, "verify", "sfx_cues.json")  # written after every mix
        last_mix = os.path.getmtime(marker) if os.path.exists(marker) else 0
        for f in videos:
            clean = os.path.join(keep, os.path.basename(f))
            # A video newer than the last mix is a fresh render: it becomes the clean copy. (Before, a re-render was
            # silently replaced by the old clean copy on the next mix.)
            if not os.path.exists(clean) or os.path.getmtime(f) > last_mix + 1:
                shutil.copy2(f, clean)
            tmp = f + ".sfx.mp4"
            vg = mix(clean, tmp, cues)
            os.replace(tmp, f)
        kinds = {}
        for c in cues:
            kinds[c[0]] = kinds.get(c[0], 0) + 1
        json.dump({"cues": [list(c) for c in cues]}, open(os.path.join(ep, "verify", "sfx_cues.json"), "w"), indent=1)
        print(f"SFX {name}: {len(cues)} cues {kinds}" + (f" voice {vg:+.1f} dB" if vg is not None else ""))
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
