"""Add CC0 sound effects to a rendered viral-2d-comedy episode.

Usage: python add_sfx.py <episode_dir> [<episode_dir> ...]

Cues come from storyboard/episode_plan.json:
  act change        -> whoosh_cut       (soft cut whoosh)
  sticker pop       -> swish_soft       (short, quiet)
  speedlines act    -> swish_soft       (louder arm-move swish)
  shake + slap      -> chop + thud_soft (slap / hit)
  shake (no slap)   -> hit_low          (shock hit, trimmed)
  outro act         -> gong             (punchline)
Optional storyboard/sfx_extra.json: [{"kind": "dhol"|"ghungroo"|"tabla"|<sfx name>, "t0": s, "t1": s, "gain": dB}]
for beds such as a wedding dhol.

The voice track is kept at its own level; effects sit under it and a limiter stops clipping.
Originals are kept in verify/nosfx/ the first time, and every run mixes from those clean copies,
so running it twice never stacks effects.
"""
import json, os, shutil, subprocess, sys, glob

import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths
SFX = paths.SFX
IND = paths.SFX_INDIAN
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
}


def cues_for(plan, ep):
    cues = []  # (kind, start, trim_seconds, gain_db)
    acts = plan["acts"]
    for i, a in enumerate(acts):
        s = float(a["start"])
        if i > 0 and a.get("bg") != "outro":
            cues.append(("whoosh", max(0.0, s - 0.07), 0.36, -13))
        if a.get("bg") == "outro":
            cues.append(("gong", s, 2.4, -7))
            continue
        if a.get("speedlines"):
            cues.append(("swish", max(0.0, s - 0.3), 1.0, -9))
        sh = a.get("shake")
        if sh:
            slap = any("slap" in (x.get("gesture", "") + x.get("speakGesture", "")) for x in a.get("actors", []))
            t = float(sh[0])
            if slap:
                cues.append(("chop", t, 0.45, -8))
                cues.append(("thud", t + 0.04, 0.5, -10))
            else:
                cues.append(("hit", t, 1.3, -14))
        for st in a.get("stickers", []):
            cues.append(("swish", max(0.0, float(st["t0"]) - 0.3), 0.8, -12))
    extra = os.path.join(ep, "storyboard", "sfx_extra.json")
    if os.path.exists(extra):
        for e in json.load(open(extra, encoding="utf-8")):
            cues.append((e["kind"], float(e["t0"]), float(e["t1"]) - float(e["t0"]), float(e.get("gain", -24))))
    return sorted(cues, key=lambda c: c[1])


def mix(src, dst, cues):
    args = ["ffmpeg", "-v", "error", "-y", "-i", src]
    for k, *_ in cues:
        args += ["-i", FILES[k]]
    parts, labels = [], ["[0:a]"]
    for n, (k, t, trim, g) in enumerate(cues, start=1):
        ms = int(round(t * 1000))
        fade = min(0.15, trim / 3)
        parts.append(
            f"[{n}:a]aformat=sample_rates=44100:channel_layouts=stereo,atrim=0:{trim:.3f},"
            f"afade=t=out:st={max(0.0, trim - fade):.3f}:d={fade:.3f},volume={g}dB,adelay={ms}|{ms}[s{n}]")
        labels.append(f"[s{n}]")
    parts.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=first,alimiter=limit=0.95[aout]")
    args += ["-filter_complex", ";".join(parts), "-map", "0:v", "-map", "[aout]",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst]
    subprocess.run(args, check=True)


def main():
    for ep in sys.argv[1:]:
        plan = json.load(open(os.path.join(ep, "storyboard", "episode_plan.json"), encoding="utf-8"))
        cues = cues_for(plan, ep)
        keep = os.path.join(ep, "verify", "nosfx")
        os.makedirs(keep, exist_ok=True)
        for f in glob.glob(os.path.join(ep, "render", "*.mp4")):
            clean = os.path.join(keep, os.path.basename(f))
            if not os.path.exists(clean):
                shutil.copy2(f, clean)
            tmp = f + ".sfx.mp4"
            mix(clean, tmp, cues)
            os.replace(tmp, f)
        kinds = {}
        for c in cues:
            kinds[c[0]] = kinds.get(c[0], 0) + 1
        json.dump({"cues": [list(c) for c in cues]}, open(os.path.join(ep, "verify", "sfx_cues.json"), "w"), indent=1)
        name = os.path.basename(os.path.normpath(ep))
        print(f"SFX {name}: {len(cues)} cues {kinds}")


if __name__ == "__main__":
    main()
