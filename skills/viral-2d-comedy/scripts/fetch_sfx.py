"""Re-download missing CC0 sound effects listed in CREDITS.txt.

Usage: python fetch_sfx.py [--check]

Reads CREDITS.txt in the sound folders from paths.py (SFX, SFX_INDIAN). For every listed .ogg that is missing or
empty, it opens the Freesound page given as its source, confirms the page shows a Creative Commons 0 licence, downloads
Freesound's HQ preview (https://cdn.freesound.org only), and converts it to a peak-normalised OGG with ffmpeg.
Files from other sites (e.g. Kenney zips) are reported for a manual download. --check only lists what is missing.
Exit code 1 if anything is still missing afterwards.
"""
import os, re, subprocess, sys, tempfile, urllib.request
from urllib.parse import urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths

UA = {"User-Agent": "Mozilla/5.0 (compatible; sfx-fetch/1.0)"}
MAX_BYTES = 20 * 1024 * 1024
PAGE_RE = re.compile(r"^https://freesound\.org/people/[A-Za-z0-9_.\-]+/sounds/\d+/?$")
NAME_RE = re.compile(r"^[a-z0-9_]+\.ogg$")


def credits(folder):
    """(file, url) pairs from the table in CREDITS.txt."""
    out = []
    p = os.path.join(folder, "CREDITS.txt")
    if not os.path.isfile(p):
        return out
    for line in open(p, encoding="utf-8"):
        parts = line.split()
        if len(parts) >= 2 and NAME_RE.match(parts[0]) and parts[-1].startswith("https://"):
            out.append((parts[0], parts[-1]))
    return out


def get(url, limit=MAX_BYTES):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        data = r.read(limit + 1)
    if len(data) > limit:
        raise ValueError("download too large")
    return data


def fetch(name, page, dest):
    if not PAGE_RE.match(page):
        return f"manual download needed (not a Freesound sound page): {page}"
    html = get(page, 3 * 1024 * 1024).decode("utf-8", "replace")
    if not re.search(r"creativecommons\.org/publicdomain/zero/1\.0|Creative Commons 0", html):
        return "page no longer shows a CC0 licence: not downloaded"
    m = re.search(r'https://cdn\.freesound\.org/previews/\d+/\d+_\d+-hq\.(?:mp3|ogg)', html)
    if not m or urlparse(m.group(0)).hostname != "cdn.freesound.org":
        return "no HQ preview link found on the page"
    with tempfile.TemporaryDirectory() as td:
        raw = os.path.join(td, "raw" + os.path.splitext(m.group(0))[1])
        open(raw, "wb").write(get(m.group(0)))
        # Convert next to the destination (same drive), then rename into place, so a failure never leaves a half file.
        tmp = dest + ".part.ogg"
        try:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                            "silenceremove=start_periods=1:start_threshold=-50dB,atrim=0:30,loudnorm=I=-16:TP=-1",
                            "-ac", "2", "-ar", "44100", "-c:a", "libvorbis", "-q:a", "5", tmp], check=True)
            os.replace(tmp, dest)
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)
    return "downloaded (CC0 confirmed)"


def main():
    only_check = "--check" in sys.argv
    still = 0
    for folder in (paths.SFX, paths.SFX_INDIAN, paths.SFX_COMEDY):
        for name, url in credits(folder):
            dest = os.path.join(folder, name)
            if os.path.isfile(dest) and os.path.getsize(dest) > 0:
                continue
            if only_check:
                print(f"MISSING {name}  ({url})")
                still += 1
                continue
            try:
                msg = fetch(name, url, dest)
            except Exception as e:  # report and carry on with the next file
                msg = f"failed: {type(e).__name__}: {e}"
            ok = os.path.isfile(dest) and os.path.getsize(dest) > 0
            still += 0 if ok else 1
            print(f"{'OK  ' if ok else 'FAIL'} {name}: {msg}")
    print("all sound effects present" if not still else f"{still} still missing")
    sys.exit(1 if still else 0)


if __name__ == "__main__":
    main()
