"""Rebuild projects/viral-2d-comedy/{tracker.json,TRACKER.md} from what is actually on disk.

    python -I -X utf8 skills/viral-2d-comedy/scripts/comedy_tracker.py

Reads (never writes) the AnimStudio channel pack:
  channel_manifest.json      episodes already on YouTube (youtube_video_id + scheduled_ist)
  tools/PENDING_UPLOADS.md   rendered locally, waiting for upload: publish time + which schedule script
  episodes/<dir>/            render/*_UploadReady.mp4, verify/nosfx (sound effects mixed), youtube_pack/schedule_meta.json
and source_pool/ in this skill for how many source Shorts are still unused.
Run it after every render, schedule script or upload. Statuses are never hand-edited.
"""
import datetime as dt
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))


def iso(s):
    """'2027-03-11 19:00 IST' / '2027-03-11 19:00' -> '2027-03-11T19:00:00+05:30'."""
    m = re.match(r"(\d{4}-\d{2}-\d{2})[ T](\d{2}):(\d{2})", s or "")
    return f"{m[1]}T{m[2]}:{m[3]}:00+05:30" if m else ""


def load_pending():
    rows = {}
    f = os.path.join(paths.TOOLS, "PENDING_UPLOADS.md")
    if os.path.exists(f):
        for line in open(f, encoding="utf-8"):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) == 4 and c[0].startswith("EP-"):
                rows[c[2]] = {"planned": iso(c[1]), "script": c[3]}
    return rows


def pool_stats(used_dirs):
    """Source Shorts on the original channel vs ones already used (made, or looked at and skipped)."""
    def ids(name):
        p = os.path.join(paths.POOL, name)
        if not os.path.exists(p):
            return []
        return [l.split("|")[0].split()[0].lstrip("\ufeff") for l in open(p, encoding="utf-8") if l.strip()]
    all_ids = ids("all_shorts.txt")
    used = set(ids("used_ids.txt"))
    used |= {d[-11:] for d in used_dirs}
    dur = {}
    p = os.path.join(paths.POOL, "rem_dur.txt")
    if os.path.exists(p):
        for l in open(p, encoding="utf-8"):
            a = l.split()
            if len(a) == 2 and a[1].isdigit():
                dur[a[0]] = int(a[1])
    left = [i for i in all_ids if i not in used]
    return {"source_shorts": len(all_ids), "used_or_skipped": len(set(all_ids) & used), "left": len(left),
            "left_27s_or_more": sum(1 for i in left if dur.get(i, 0) >= 27),
            "left_unknown_length": sum(1 for i in left if i not in dur)}


def main():
    manifest = json.load(open(os.path.join(paths.PACK, "channel_manifest.json"), encoding="utf-8"))
    on_yt = {e["id"]: e for e in manifest.get("episodes", [])}
    pending = load_pending()
    rows = []
    dirs = sorted((os.path.basename(d) for d in glob.glob(os.path.join(paths.EPISODES, "ep*_*")) if os.path.isdir(d)),
                  key=lambda d: int(re.match(r"ep(\d+)", d)[1]))
    for d in dirs:
        n = int(re.match(r"ep(\d+)", d)[1])
        ep = os.path.join(paths.EPISODES, d)
        meta_f = os.path.join(ep, "youtube_pack", "schedule_meta.json")
        meta = json.load(open(meta_f, encoding="utf-8")) if os.path.exists(meta_f) else {}
        y = on_yt.get(d, {})
        rendered = bool(glob.glob(os.path.join(ep, "render", "*_UploadReady.mp4")) or glob.glob(os.path.join(ep, "render", "*_HD.mp4")))
        row = {"n": f"EP-{n:02d}" if n < 100 else f"EP-{n}", "slug": d, "title": meta.get("title") or y.get("title") or "",
               "source": "https://www.youtube.com/shorts/" + d[-11:],
               "length": f"{round(meta.get('durationSeconds') or y.get('duration_sec') or 0)} s",
               "sfx": os.path.isdir(os.path.join(ep, "verify", "nosfx")),
               "planned": "", "status": "to make", "video_id": None, "next": ""}
        if y.get("youtube_video_id"):
            row.update(status="scheduled", video_id=y["youtube_video_id"], planned=iso(y.get("scheduled_ist")), next="nothing")
        elif d in pending:
            p = pending[d]
            row.update(planned=p["planned"], status="rendered" if rendered else "to make",
                       next=f"upload: run tools/{p['script']} after the 13:30 IST quota reset, then add to channel_manifest.json"
                       if rendered else "render (render_checked.ps1), add_sfx.py, check sheets")
        elif rendered:
            row.update(status="rendered", next="write the schedule script (sched.py)")
        else:
            row.update(next="spec, build_plan.py, render")
        rows.append(row)

    last = max((r["planned"] for r in rows if r["planned"]), default="")
    next_n = (int(re.match(r"ep(\d+)", dirs[-1])[1]) + 1) if dirs else 1
    next_day = (dt.date.fromisoformat(last[:10]) + dt.timedelta(days=1)).isoformat() if last else ""
    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    data = {
        "schema": "keshav-tracker/1",
        "updated": dt.datetime.now(IST).strftime("%Y-%m-%d %H:%M IST"),
        "project": {
            "name": "Viral 2D comedy shorts",
            "channel": {"name": "KESHAV ANIM FF", "handle": "@keshav-anim-ff", "id": "UC9k7WYGuPndYSpmdTUWr7eA"},
            "skill": "viral-2d-comedy",
            "handoff": "projects/viral-2d-comedy/HANDOFF.md",
            "series": {"comedy_shorts": {"name": "Viral 2D comedy (EP-xx)", "slot": "19:00 IST",
                                         "format": "9:16 short, 20-90 s, one per day"}},
            "statuses": ["to make", "rendered", "scheduled"],
        },
        "summary": {"episodes": len(rows), **counts,
                    "with_sound_effects": sum(r["sfx"] for r in rows),
                    "last_planned": last[:16].replace("T", " "),
                    "next_batch": {"first_episode": f"EP-{next_n}", "first_publish": f"{next_day} 19:00 IST" if next_day else ""},
                    "source_pool": pool_stats(dirs)},
        "comedy_shorts": rows,
    }
    os.makedirs(paths.PROJECT, exist_ok=True)
    with open(os.path.join(paths.PROJECT, "tracker.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    write_md(data)
    s = data["summary"]
    print(f"{s['episodes']} episodes: {counts}; next {s['next_batch']['first_episode']} on {s['next_batch']['first_publish']}")


def write_md(data):
    s = data["summary"]
    rows = data["comedy_shorts"]
    pool = s["source_pool"]
    L = ["# Tracker: Viral 2D comedy shorts (KESHAV ANIM FF, 19:00 IST)", "",
         f"Generated {data['updated']} by `skills/viral-2d-comedy/scripts/comedy_tracker.py`. Don't edit by hand.", "",
         "| | |", "|---|---|",
         f"| Episodes made | {s['episodes']} |",
         f"| On YouTube (scheduled/published) | {s.get('scheduled', 0)} |",
         f"| Rendered, waiting for upload | {s.get('rendered', 0)} |",
         f"| Not rendered yet | {s.get('to make', 0)} |",
         f"| With sound effects | {s['with_sound_effects']} |",
         f"| Last planned publish | {s['last_planned']} IST |",
         f"| Next batch starts | {s['next_batch']['first_episode']} on {s['next_batch']['first_publish']} |",
         f"| Source Shorts left unused | {pool['left']} of {pool['source_shorts']} ({pool['left_27s_or_more']} are 27 s or longer, "
         f"{pool['left_unknown_length']} not measured) |", ""]
    waiting = [r for r in rows if r["status"] != "scheduled"]
    scripts = {}
    for r in waiting:
        m = re.search(r"tools/(\S+\.ps1)", r["next"])
        if m:
            scripts.setdefault(m[1], []).append(r)
    L += ["## Upload queue (run in this order, one script per day after the quota reset)", "",
          "| Script | Episodes | Publish dates |", "|---|---|---|"]
    for sc, rs in sorted(scripts.items(), key=lambda kv: kv[1][0]["planned"]):
        L.append(f"| `{sc}` | {rs[0]['n']} – {rs[-1]['n']} | {rs[0]['planned'][:10]} → {rs[-1]['planned'][:10]} |")
    L += ["", "## Still to finish", "", "| Ep | Publish (IST) | Status | Title | Next |", "|---|---|---|---|---|"]
    for r in waiting:
        L.append(f"| {r['n']} | {r['planned'][:16].replace('T', ' ')} | {r['status']} | {r['title'].replace('|', '/')} | {r['next']} |")
    L += ["", "## On YouTube", "", "| Ep | Publish (IST) | Title | Video |", "|---|---|---|---|"]
    for r in rows:
        if r["status"] == "scheduled":
            L.append(f"| {r['n']} | {r['planned'][:16].replace('T', ' ')} | {r['title'].replace('|', '/')} | https://youtu.be/{r['video_id']} |")
    open(os.path.join(paths.PROJECT, "TRACKER.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
