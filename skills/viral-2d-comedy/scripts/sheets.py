"""Contact sheets for checking a batch by eye.

Usage:
  python sheets.py <tag> --n 193-199            episodes ep193..ep199 in the pack (simplest)
  python sheets.py <tag> <episode_dir> ...      explicit folders
  python sheets.py "<glob>" <tag>               old form, e.g. ".../episodes/ep16[0-4]_*" (no brace globs)
Writes _sheets/thumbs<tag>.jpg (thumbnails, 3 across) and _sheets/qa<tag>.jpg (QA frames, 4 across).
"""
import glob, os, sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths


def episode_dirs(argv):
    if len(argv) == 2 and any(c in argv[0] for c in "*?["):
        return argv[1], sorted(d for d in glob.glob(argv[0]) if os.path.isdir(d))
    tag, rest = argv[0], argv[1:]
    if rest[:1] == ["--n"]:
        a, _, b = rest[1].partition("-")
        dirs = []
        for n in range(int(a), int(b or a) + 1):
            dirs += sorted(glob.glob(os.path.join(paths.EPISODES, f"ep{n}_*")))
        return tag, dirs
    return tag, rest


def sheet(files, out, w, cols):
    if not files:
        print(f"FAIL {out}: no images found")
        return False
    ims = [Image.open(f) for f in files]
    ims = [i.resize((w, int(i.height * w / i.width))) for i in ims]
    h = max(i.height for i in ims)
    rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (w * cols, h * rows), "white")
    for k, i in enumerate(ims):
        S.paste(i, ((k % cols) * w, (k // cols) * h))
    S.save(os.path.join(paths.SHEETS, out), quality=85)
    print(out, len(ims), "->", os.path.join(paths.SHEETS, out))
    return True


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    tag, dirs = episode_dirs(sys.argv[1:])
    os.makedirs(paths.SHEETS, exist_ok=True)
    thumbs, qa = [], []
    for d in dirs:
        thumbs += sorted(glob.glob(os.path.join(d, "youtube_pack", "thumbnail_*.jpg")))
        qa += sorted(glob.glob(os.path.join(d, "verify", "qa_*.jpg")))
    ok = sheet(thumbs, f"thumbs{tag}.jpg", 480, 3) & sheet(qa, f"qa{tag}.jpg", 600, 4)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
