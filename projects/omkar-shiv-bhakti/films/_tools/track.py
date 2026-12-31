"""Writes <films>/TRACKER.md: where every Bhakti Katha film stands, read from its folder.

    python -I -X utf8 track.py            # from the folders only
    python -I -X utf8 track.py --channel  # also asks the channel which films are scheduled (needs the YouTube connection)

Scheduled ids are remembered in <films>/_scheduled.json, so later runs show them without the channel.
"""
import glob
import json
import os
import re
import subprocess
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import FILMS, CLI
SERIES = json.load(open(f"{FILMS}/series.json", encoding="utf-8"))["films"]
SCHED = f"{FILMS}/_scheduled.json"
CHANNEL = "UChEkPFnexqQTL0aPqcmwlMw"

sched = json.load(open(SCHED, encoding="utf-8")) if os.path.exists(SCHED) else {}
if "--channel" in sys.argv:
    p = subprocess.run(["dotnet", "run", "--no-build", "--project", CLI, "--", "list-publications", "--channel", CHANNEL],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode == 0:
        try:
            data = json.loads(p.stdout[p.stdout.find("["):] if "[" in p.stdout else "[]")
        except ValueError:
            data = []
        for it in data if isinstance(data, list) else []:
            m = re.search(r"Bhakti Katha (\d+)", json.dumps(it, ensure_ascii=False))
            if m:
                sched[m.group(1)] = it.get("videoId") or it.get("youtubeVideoId") or sched.get(m.group(1)) or "yes"
        for tag in re.findall(r"Bhakti Katha (\d+)", p.stdout):  # plain-text output fallback
            sched.setdefault(tag, "yes")
        json.dump(sched, open(SCHED, "w", encoding="utf-8"), indent=1)
    else:
        print("channel not readable (reconnect?); showing remembered schedule")


def stage(j):
    s, d = j["slug"], f"{FILMS}/{j['slug']}"
    tag = j["tag"].split()[-1]
    voice = "real" if os.path.exists(f"{d}/voice/words.json") else ("estimate" if os.path.exists(f"{d}/voice/est_words.json") else "-")
    plan = json.load(open(f"{d}/plan.json", encoding="utf-8")) if os.path.exists(f"{d}/plan.json") else None
    board = "yes" if os.path.exists(f"{d}/out/storyboard.jpg") else "-"
    if plan and plan.get("estimated_timing"):
        board += " (estimated)"
    mp4 = [p for p in glob.glob(f"{d}/{s}_*.mp4")]
    length = qa = "-"
    if mp4:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4[0]],
                           capture_output=True, text=True)
        length = f"{float(r.stdout.strip() or 0):.1f} s"
        q = glob.glob(f"{d}/out/qa*.json") + glob.glob(f"{d}/qa*.json")
        for qp in q:
            try:
                qa = str(json.load(open(qp, encoding="utf-8")).get("score", "-"))
            except (ValueError, OSError):
                pass
        if qa == "-" and os.path.exists(f"{d}/log.txt"):
            m = re.findall(r"QA[^\n]*?(\d{2,3})\s*/\s*100", open(f"{d}/log.txt", encoding="utf-8", errors="replace").read())
            qa = m[-1] if m else "-"
    meta = "yes" if os.path.exists(f"{d}/youtube_pack/schedule_meta.json") else "-"
    yt = sched.get(tag, "-")
    if yt not in ("-", "yes"):
        yt = f"scheduled {yt}"
    elif yt == "yes":
        yt = "scheduled"
    if yt == "-":
        nxt = ("voice" if voice != "real" else "board" if not plan or plan.get("estimated_timing") else
               "render" if not mp4 else "meta" if meta == "-" else "schedule")
    else:
        nxt = "done"
    dj = f"{d}/drafts/draft.json"
    if mp4:
        video, audio = "final", "voice + music + sfx"
    elif os.path.exists(dj):
        video, audio = "draft (picture only)", "PENDING: voice, music, sfx"
    else:
        video, audio = "-", "PENDING"
    if yt == "-" and video.startswith("draft") and voice != "real":
        nxt = "voice (then final render + schedule, automatic)"
    return [tag, j["slug"], j["publishAt"][:10], video, audio, voice, board, os.path.basename(mp4[0]) if mp4 else "-", length, qa, meta, yt, nxt]


rows = [stage(j) for j in SERIES]
head = ["#", "Film", "Publish (07:00 IST)", "Video", "Audio", "Voice timing", "Board", "File", "Length", "QA", "Meta", "YouTube", "Next"]
out = [f"# Bhakti Katha tracker — OMKAR SHIV Bhakti (@omkarshivbhakti)", "",
       f"Updated {datetime.now():%Y-%m-%d %H:%M} IST by _tools/track.py. Voice 'estimate' = planned on estimated",
       "timing; the film is re-boarded on the real voice before rendering.", "",
       "| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
out += ["| " + " | ".join(r) + " |" for r in rows]
done = sum(r[-1] == "done" for r in rows)
out += ["", f"{done} of {len(rows)} scheduled."]
stp = json.load(open(f"{FILMS}/_auto_stopped.json", encoding="utf-8")) if os.path.exists(f"{FILMS}/_auto_stopped.json") else {}
if stp:
    out += ["", "## Needs a person"] + [f"- {k}: {v}" for k, v in stp.items()]
out += ["", "## How it runs",
        "- Voices: `_tools/voice_queue.py` (Gemini lite, Orus), log `_voice_queue.log`; retries every 10 min while Google limits.",
        "- Autopilot: `_tools/auto.py`, log `_auto.log`: cards, board on the real voice, render, QA (remaster once),",
        "  metadata, schedule on OMKAR SHIV Bhakti, this tracker. A film that fails is listed under 'Needs a person'.",
        "- If YouTube says access expired: reconnect (PENDING_UPLOADS.md step 1), then run `schedule_katha.ps1`."]
open(f"{FILMS}/TRACKER.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
