"""Join rendered Bodo episodes into one long 16:9 video with YouTube chapters (no re-encode).

    python compile.py                       # every rendered episode, in order
    python compile.py s001_birthday_cake s002_the_fence ...  --name bodo_vol1

Writes out/compilations/<name>/video.mp4, chapters.txt ("0:00 Title" lines for the description) and meta.json.
All episodes come from silent.py with the same encoder settings, so the concat demuxer can copy the streams.
Standard library + ffmpeg. Never uploads anything.
"""
import argparse
import glob
import json
import os
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
OUT = os.path.join(SKILL, "out")


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", path],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def stamp(sec):
    sec = int(sec)
    h, m, s = sec // 3600, sec % 3600 // 60, sec % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--name", default=None)
    a = ap.parse_args()
    slugs = a.slugs or sorted(os.path.basename(os.path.dirname(p))
                              for p in glob.glob(os.path.join(OUT, "s0*", "episode.mp4")))
    if len(slugs) < 2:
        raise SystemExit("need at least two rendered episodes")
    name = a.name or f"bodo_{slugs[0].split('_')[0]}_{slugs[-1].split('_')[0]}"
    dst = os.path.join(OUT, "compilations", name)
    os.makedirs(dst, exist_ok=True)
    lst, chapters, t = os.path.join(dst, "list.txt"), [], 0.0
    with open(lst, "w", encoding="utf-8") as f:
        for s in slugs:
            mp4 = os.path.join(OUT, s, "episode.mp4")
            if not os.path.exists(mp4):
                raise SystemExit(f"not rendered yet: {s}")
            with open(os.path.join(SKILL, "episodes", s + ".json"), encoding="utf-8") as ef:
                title = json.load(ef)["title"]
            chapters.append((t, title))
            t += duration(mp4)
            f.write(f"file '{mp4.replace(os.sep, '/')}'\n")
    video = os.path.join(dst, "video.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
                    "-movflags", "+faststart", video], check=True)
    text = "\n".join(f"{stamp(s)} {ti}" for s, ti in chapters)
    with open(os.path.join(dst, "chapters.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    meta = dict(title=f"Bodo: {len(slugs)} Funny Episodes With No Words | {stamp(t)} of Silent Comedy",
                description="Bodo's misadventures, back to back. No words, just comedy: for everyone, everywhere.\n\n"
                            + text,
                episodes=slugs, length_s=round(t, 1))
    with open(os.path.join(dst, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2, ensure_ascii=False)
    print(f"{name}: {len(slugs)} episodes, {stamp(t)} -> {video}")
    print(text)


if __name__ == "__main__":
    main()
