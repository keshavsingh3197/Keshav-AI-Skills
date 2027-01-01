"""Copies the shareable part of the films folder into a Keshav-AI-Skills checkout, so nothing is lost on sign-out.

    python -I -X utf8 _tools/export_repo.py <Keshav-AI-Skills checkout>

Writes <repo>/projects/omkar-shiv-bhakti/films/ (tools, series, brief, catalog, handover, tracker, and per film
script.txt, granth_check.md, make_plan.py), then rebuilds the project tracker there. Media and per-computer files
(voice, mp4, music, paths.local.json, PENDING_UPLOADS.md, logs) are never copied. Stops without writing if any file
holds a computer path, the AnimStudio user id or something that looks like a key.
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import FILMS  # noqa: E402

if len(sys.argv) != 2 or not os.path.isdir(os.path.join(sys.argv[1], "skills", "rangmanch")):
    raise SystemExit("usage: export_repo.py <Keshav-AI-Skills checkout>")
REPO = os.path.abspath(sys.argv[1])
PROJ = os.path.join(REPO, "projects", "omkar-shiv-bhakti")
OUT = os.path.join(PROJ, "films")

TOP = ["series.json", "schedule_katha.ps1", "_BRIEF.md", "_catalog.txt", "HANDOVER.md", "TRACKER.md", "_next_batch7.txt"]
PER_FILM = ["script.txt", "granth_check.md", "shots.md", "make_plan.py"]
files = [(os.path.join(FILMS, n), n) for n in TOP]
files += [(p, "_tools/" + os.path.basename(p)) for p in sorted(glob.glob(os.path.join(FILMS, "_tools", "*.py")))]
slugs = [j["slug"] for j in json.load(open(os.path.join(FILMS, "series.json"), encoding="utf-8"))["films"]]
for s in slugs:
    for n in PER_FILM:
        p = os.path.join(FILMS, s, n)
        if os.path.exists(p):
            files.append((p, f"{s}/{n}"))

cfg_path = os.path.join(FILMS, "paths.local.json")
cfg = json.load(open(cfg_path, encoding="utf-8")) if os.path.exists(cfg_path) else {}
bad = [re.compile(r"\b[A-Za-z]:[\\/]{1,2}[\w .-]+[\\/]"), re.compile(r"AIza[0-9A-Za-z_\-]{20,}"), re.compile(r"\bAppData\b"),
       re.compile(r"(?i)\b(api[_-]?key|secret|token)\s*[:=]\s*['\"][^'\"]{12,}")]
bad += [re.compile(re.escape(str(v))) for k, v in cfg.items() if k == "animstudio_user" and v]
problems = []
for src, rel in files:
    text = open(src, encoding="utf-8", errors="replace").read()
    for rx in bad:
        m = rx.search(text)
        if m:
            line = text.count("\n", 0, m.start()) + 1
            problems.append(f"{rel}:{line} holds something private ({rx.pattern[:20]}...)")
if problems:
    print("\n".join(problems))
    raise SystemExit("Nothing copied: fix the lines above first.")

for src, rel in files:
    dst = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)
with open(os.path.join(OUT, ".gitignore"), "w", encoding="utf-8", newline="\n") as f:
    f.write("# per-computer settings, media and run state stay on the computer\npaths.local.json\nPENDING_UPLOADS.md\n"
            "*.mp4\n*.wav\n*.mp3\n*.jpg\n*.png\n*.log\n*.out\n*/voice/\n*/out/\n*/drafts/\n*/sound/\n*/music/\n"
            "*/youtube_pack/\n*/plan.json\n*/captions.json\n_scheduled.json\n_auto_stopped.json\n_voice_queue.txt\n")
shutil.copyfile(os.path.join(FILMS, "TRACKER.md"), os.path.join(PROJ, "TRACKER.md"))
subprocess.run([sys.executable, "-I", "-X", "utf8", os.path.join(REPO, "skills", "project-tracker", "scripts", "import_films_tracker.py"),
                os.path.join(PROJ, "TRACKER.md"), "--out", PROJ], check=True)
print(f"RESULT: copied {len(files)} files for {len(slugs)} films to projects/omkar-shiv-bhakti/films")
