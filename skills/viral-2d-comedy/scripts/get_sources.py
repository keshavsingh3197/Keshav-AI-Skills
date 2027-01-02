"""Fetch captions and audio for new episodes (steps 2 and 3 of SKILL.md) without hand-written shell loops.

    python -X utf8 scripts/get_sources.py captions <out_dir> <id> [<id> ...]
    python -X utf8 scripts/get_sources.py audio <vtt_dir> <n>:<slug>:<id> [<n>:<slug>:<id> ...]

captions: downloads hi-orig auto captions to <out_dir>/<id>.hi-orig.vtt, skips ids already there (rerun = resume),
          waits between ids so YouTube does not answer HTTP 429, and lists the ids that have no Hindi captions.
audio:    creates episodes/ep<n>_<slug>_<id>/source/, downloads the audio, copies the vtt as subs.hi-orig.vtt, runs
          the factory's prep_episode_audio.py and prints the duration. Refuses an episode number that already has a
          folder for another source, and an id already in used_ids.txt unless it is that same folder.
Every child process gets stdin closed: yt-dlp otherwise reads the rest of a shell loop's input (this garbled two
folder names in the EP-207 batch).
"""
import glob
import json
import os
import re
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
SLUG_RE = re.compile(r"^[a-z0-9_]+$")


def run(cmd, cwd=None):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    return subprocess.run(cmd, cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", env=env)


def captions(out_dir, ids):
    os.makedirs(out_dir, exist_ok=True)
    missing = []
    for k, vid in enumerate(ids):
        if not ID_RE.match(vid):
            print(f"FAIL bad id {vid!r}")
            continue
        dest = os.path.join(out_dir, f"{vid}.hi-orig.vtt")
        if os.path.exists(dest):
            print(f"have {vid}")
            continue
        if k:
            time.sleep(8)
        run(["yt-dlp", "-q", "--no-warnings", "--write-auto-sub", "--sub-lang", "hi-orig", "--skip-download",
             "--sub-format", "vtt", "-o", os.path.join(out_dir, "%(id)s"), "--", vid])
        if os.path.exists(dest):
            print(f"got  {vid}", flush=True)
        else:
            missing.append(vid)
            print(f"none {vid} (no Hindi captions)", flush=True)
    if missing:
        print("no captions: " + " ".join(missing))


def audio(vtt_dir, rows):
    used = set(open(os.path.join(paths.POOL, "used_ids.txt"), encoding="utf-8-sig").read().split())
    bad = 0
    for row in rows:
        try:
            n, slug, vid = row.split(":", 2)
            n = int(n)
        except ValueError:
            print(f"FAIL {row!r}: want <n>:<slug>:<id>")
            bad += 1
            continue
        if not (SLUG_RE.match(slug) and ID_RE.match(vid)):
            print(f"FAIL {row!r}: bad slug or id")
            bad += 1
            continue
        name = f"ep{n}_{slug}_{vid}"
        d = os.path.join(paths.EPISODES, name)
        others = [p for p in glob.glob(os.path.join(paths.EPISODES, f"ep{n}_*")) if os.path.basename(p) != name]
        if others:
            print(f"FAIL {name}: EP-{n} already has {os.path.basename(others[0])}")
            bad += 1
            continue
        if vid in used and not os.path.isdir(d):
            print(f"FAIL {name}: {vid} is in used_ids.txt (never recreate an episode)")
            bad += 1
            continue
        vtt = os.path.join(vtt_dir, f"{vid}.hi-orig.vtt")
        if not os.path.isfile(vtt):
            print(f"FAIL {name}: no captions at {vtt}")
            bad += 1
            continue
        src = os.path.join(d, "source")
        os.makedirs(src, exist_ok=True)
        if not glob.glob(os.path.join(src, "original_audio.*")):
            run(["yt-dlp", "-q", "--no-warnings", "-f", "bestaudio[ext=m4a]/bestaudio", "-o",
                 "original_audio.%(ext)s", "--", vid], cwd=src)
        if not glob.glob(os.path.join(src, "original_audio.*")):
            print(f"FAIL {name}: audio download failed")
            bad += 1
            continue
        with open(vtt, encoding="utf-8") as f_in, open(os.path.join(src, "subs.hi-orig.vtt"), "w", encoding="utf-8") as f_out:
            f_out.write(f_in.read())
        r = run([sys.executable, os.path.join(paths.FACTORY, "prep_episode_audio.py"), d])
        env_json = os.path.join(d, "audio", "audio_env.json")
        if r.returncode or not os.path.isfile(env_json):
            print(f"FAIL {name}: audio prep failed\n{r.stderr[-500:]}")
            bad += 1
            continue
        print(f"OK   {name}  {json.load(open(env_json))['duration']} s", flush=True)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if len(sys.argv) < 4 or sys.argv[1] not in ("captions", "audio"):
        print(__doc__)
        sys.exit(2)
    # strip stray "\r" (an id list saved with Windows line endings once failed every id as "bad id")
    args = [a.strip() for a in sys.argv[3:] if a.strip()]
    (captions if sys.argv[1] == "captions" else audio)(sys.argv[2], args)
