"""Render the Rangmanch showcase media (clips, stage stills, film frames) into site/media/rangmanch/.

    python -I -X utf8 tools/make_previews.py            # render with the skill's engine, then compress
    python -I -X utf8 tools/make_previews.py --reuse    # skip rendering, compress what _tmp/ already holds

Needs what the skill needs to render (Node 18+, `npm ci` in skills/rangmanch/engine, Chrome, ffmpeg).
Writes small web copies only (540x960 clips without audio, 360/720 px JPEG stills) and site/data/rangmanch.gallery.json.
Run it again after changing the engine or the example plans, then commit site/media and site/data.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SKILL = os.path.join(ROOT, "skills", "rangmanch")
ENGINE = os.path.join(SKILL, "engine")
EX = os.path.join(ENGINE, "examples")
TMP = os.path.join(ROOT, "_tmp")
MEDIA = os.path.join(ROOT, "site", "media", "rangmanch")
DATA = os.path.join(ROOT, "site", "data")
FFMPEG = os.environ.get("FFMPEG", "ffmpeg")

CLIPS = [  # (name, plan, from, to)
    ("preview-hanuman", "hanuman_ring.plan.json", 0, 22),
    ("preview-alexander", "alexander.plan.json", 0, 18),
]
SHEETS = [  # (folder in _tmp, plan)
    ("premium", "premium.plan.json"),
    ("hanstills", "hanuman_ring.plan.json"),
    ("alex", "alexander.plan.json"),
    ("nara", "narasimha.plan.json"),
]
# film frames worth showing: (folder, still, caption)
FILM = [
    ("hanstills", "s01", "Ram's ring · the palace gate"),
    ("hanstills", "s03", "Ram's ring · Ayodhya"),
    ("hanstills", "s05", "Ram's ring · Ram's court"),
    ("hanstills", "s07", "Ram's ring · down to Patal"),
    ("hanstills", "s08", "Ram's ring · Vasuki's court"),
    ("hanstills", "s10", "Ram's ring · the wheel of yugas"),
    ("alex", "s02", "Porus · Jhelum title plate"),
    ("alex", "s05", "Porus · night crossing in rain"),
    ("alex", "s06", "Porus · the battle"),
    ("alex", "s12", "Porus · a king's treatment"),
    ("nara", "s01", "Narasimha · the asura hall"),
    ("nara", "s04", "Narasimha · the pillar"),
]
CAST = [
    ("myth_pack1_sheet.jpg", "Cast sheet · the Ramayana"),
    ("myth_pack2_sheet.jpg", "Cast sheet · Kshir Sagar, Kailash and more"),
    ("myth_pack3_sheet.jpg", "Cast sheet · Mahabharata, Durga Maa, Narasimha"),
    ("kshir_sagar_9x16.jpg", "Hindi captions with a gold accent word"),
]


def run(cmd, cwd=None):
    print("  $", " ".join(str(c) for c in cmd))
    subprocess.run(cmd, cwd=cwd, check=True)


def render():
    os.makedirs(TMP, exist_ok=True)
    node = shutil.which("node")
    if not node:
        raise SystemExit("node not found")
    for name, plan, t0, t1 in CLIPS:
        run([node, "render.mjs", os.path.join("examples", plan), "--from", str(t0), "--to", str(t1),
             "--out", os.path.join(TMP, name + ".mp4"), "--size", "9x16"], cwd=ENGINE)
    for folder, plan in SHEETS:
        run([node, "render.mjs", os.path.join("examples", plan), "--stills", "1", "--no-video",
             "--out", os.path.join(TMP, folder, "x.mp4"), "--size", "9x16"], cwd=ENGINE)


def jpg(src, dst, width, q=4):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    run([FFMPEG, "-y", "-v", "error", "-i", src, "-vf", f"scale={width}:-2:flags=lanczos", "-q:v", str(q), dst])


def clip(src, dst_base):
    run([FFMPEG, "-y", "-v", "error", "-i", src, "-an", "-vf", "scale=540:960:flags=lanczos", "-c:v", "libx264",
         "-preset", "slow", "-crf", "27", "-maxrate", "900k", "-bufsize", "1800k", "-pix_fmt", "yuv420p",
         "-movflags", "+faststart", dst_base + ".mp4"])
    run([FFMPEG, "-y", "-v", "error", "-ss", "2.5", "-i", src, "-frames:v", "1", "-vf", "scale=540:960:flags=lanczos",
         "-q:v", "4", dst_base + ".jpg"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--reuse", action="store_true", help="do not render; use the files already in _tmp/")
    a = ap.parse_args()
    if not a.reuse:
        render()
    if os.path.isdir(MEDIA):
        shutil.rmtree(MEDIA)
    os.makedirs(MEDIA)
    items = []

    for name, plan, _, _ in CLIPS:
        clip(os.path.join(TMP, name + ".mp4"), os.path.join(MEDIA, name))

    # the premium stages, in the order of examples/premium.plan.json
    with open(os.path.join(EX, "premium.plan.json"), encoding="utf-8") as f:
        premium = json.load(f)
    for i, shot in enumerate(premium["shots"], 1):
        stage = shot["set"][0]["piece"]
        src = os.path.join(TMP, "premium", "storyboard", f"p{i:02d}.png")
        jpg(src, os.path.join(MEDIA, "stages", f"{stage}.jpg"), 360)
        jpg(src, os.path.join(MEDIA, "stages", f"{stage}@2x.jpg"), 720)
        items.append({"kind": "stage", "thumb": f"media/rangmanch/stages/{stage}.jpg",
                      "full": f"media/rangmanch/stages/{stage}@2x.jpg", "caption": stage.replace("_", " ")})

    for folder, still, caption in FILM:
        src = os.path.join(TMP, folder, "storyboard", f"{still}.png")
        base = f"{folder}-{still}"
        jpg(src, os.path.join(MEDIA, "film", f"{base}.jpg"), 360)
        jpg(src, os.path.join(MEDIA, "film", f"{base}@2x.jpg"), 720)
        items.append({"kind": "film", "thumb": f"media/rangmanch/film/{base}.jpg",
                      "full": f"media/rangmanch/film/{base}@2x.jpg", "caption": caption})

    for fn, caption in CAST:
        src = os.path.join(EX, "stills", fn)
        dst = os.path.join(MEDIA, "cast", fn)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        items.append({"kind": "cast", "thumb": f"media/rangmanch/cast/{fn}", "full": f"media/rangmanch/cast/{fn}",
                      "caption": caption, "wide": fn.endswith("sheet.jpg")})

    jpg(os.path.join(TMP, "alex", "storyboard.jpg"), os.path.join(MEDIA, "storyboard-alexander.jpg"), 1600, q=3)
    shutil.copy2(os.path.join(EX, "stills", "darshan_16x9.jpg"), os.path.join(MEDIA, "darshan_16x9.jpg"))

    os.makedirs(DATA, exist_ok=True)
    with open(os.path.join(DATA, "rangmanch.gallery.json"), "w", encoding="utf-8") as f:
        json.dump({"items": items}, f, ensure_ascii=False, indent=1)
    total = sum(os.path.getsize(os.path.join(dp, fn)) for dp, _, fns in os.walk(MEDIA) for fn in fns)
    print(f"{len(items)} gallery items, media {total / 1e6:.1f} MB -> {MEDIA}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
