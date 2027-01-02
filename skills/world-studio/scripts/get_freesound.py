"""Download CC0 recordings from Freesound into assets/sfx/<kind>/ and credit them.

    python get_freesound.py <kind> <freesound sound page URL> [<kind> <url> ...]
    python get_freesound.py --restore        # re-download every file listed in assets/sfx/CREDITS.md that is missing

For each page it confirms the page shows Creative Commons 0, downloads Freesound's HQ preview (cdn.freesound.org only),
removes leading silence, trims to 40 s (beds: 90 s), normalises loudness, writes OGG, and adds a CREDITS.md row.
Real recordings only. Never add Pixabay / Mixkit / "free but no redistribution" files, never synthesise a sound.
Standard library + ffmpeg.
"""
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
SFX = os.path.join(os.path.dirname(HERE), "assets", "sfx")
CREDITS = os.path.join(SFX, "CREDITS.md")
UA = {"User-Agent": "Mozilla/5.0 (compatible; world-studio-sfx/1.0)"}
PAGE_RE = re.compile(r"^https://freesound\.org/people/([^/]+)/sounds/(\d+)/?$")
KIND_RE = re.compile(r"^[a-z0-9_]+$")
BEDS = {"music", "cheer", "crowd"}


def get(url, limit):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        data = r.read(limit + 1)
    if len(data) > limit:
        raise ValueError("download too large")
    return data


def header():
    if not os.path.exists(CREDITS):
        os.makedirs(SFX, exist_ok=True)
        with open(CREDITS, "w", encoding="utf-8") as f:
            f.write("# Sound credits (world-studio)\n\nEvery file is a real recording. CC0 / public domain needs no credit; "
                    "we credit the makers anyway.\nCC BY files (if any) must be credited in the video description: "
                    "race.py does that automatically from this table.\n\n| kind | file | author | licence | source |\n"
                    "|---|---|---|---|---|\n")


def fetch(kind, page):
    m = PAGE_RE.match(page.strip())
    if not m or not KIND_RE.match(kind):
        return f"skipped: need a kind like 'cheer' and a freesound.org/people/<user>/sounds/<id>/ page ({page})"
    user, sid = urllib.request.unquote(m.group(1)), m.group(2)
    html = get(page, 3 * 1024 * 1024).decode("utf-8", "replace")
    if not re.search(r"creativecommons\.org/publicdomain/zero/1\.0|Creative Commons 0", html):
        return f"{page}: page does not show CC0, not downloaded"
    t = re.search(r'<meta property="og:title" content="([^"]+)"', html)
    title = t.group(1) if t else sid
    pv = re.search(r'https://cdn\.freesound\.org/previews/\d+/\d+_\d+-hq\.(?:mp3|ogg)', html)
    if not pv or urlparse(pv.group(0)).hostname != "cdn.freesound.org":
        return f"{page}: no HQ preview link"
    folder = os.path.join(SFX, kind)
    os.makedirs(folder, exist_ok=True)
    name = f"{kind}_{re.sub(r'[^a-z0-9]+', '_', user.lower()).strip('_')[:20]}_{sid}.ogg"
    dest = os.path.join(folder, name)
    if os.path.exists(dest):
        return f"{name}: already here"
    with tempfile.TemporaryDirectory() as td:
        raw = os.path.join(td, "raw" + os.path.splitext(pv.group(0))[1])
        with open(raw, "wb") as f:
            f.write(get(pv.group(0), 25 * 1024 * 1024))
        tmp = dest + ".part.ogg"
        cut = 90 if kind in BEDS else 40
        try:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                            f"silenceremove=start_periods=1:start_threshold=-50dB,atrim=0:{cut},loudnorm=I=-16:TP=-1",
                            "-ac", "2", "-ar", "48000", "-c:a", "libvorbis", "-q:a", "5", tmp], check=True)
            os.replace(tmp, dest)
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)
    header()
    with open(CREDITS, "a", encoding="utf-8") as f:
        f.write(f"| {kind} | {name} | {user} (\"{title}\") | CC0 | {page.strip()} |\n")
    return f"{name}: downloaded (CC0 confirmed)"


def restore():
    if not os.path.exists(CREDITS):
        print("no CREDITS.md yet")
        return
    for line in open(CREDITS, encoding="utf-8"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) >= 5 and PAGE_RE.match(c[4]) and not os.path.exists(os.path.join(SFX, c[0], c[1])):
            # re-fetch; the file name is rebuilt the same way, so the row is not duplicated
            lines_before = open(CREDITS, encoding="utf-8").read()
            print(fetch(c[0], c[4]))
            with open(CREDITS, "w", encoding="utf-8") as f:
                f.write(lines_before)


def main():
    a = sys.argv[1:]
    if a == ["--restore"]:
        return restore()
    if not a or len(a) % 2:
        print(__doc__)
        return 1
    for kind, page in zip(a[::2], a[1::2]):
        try:
            print(fetch(kind, page))
        except Exception as e:  # report and carry on with the rest
            print(f"{kind} {page}: failed ({e})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
