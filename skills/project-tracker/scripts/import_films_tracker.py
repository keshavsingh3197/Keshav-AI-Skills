"""Turn the Rangmanch films tracker (a TRACKER.md table written by the films folder's _tools/track.py) into a
projects/<name>/tracker.json in the keshav-tracker/1 schema, so the dashboard and other tools see the Bhakti channel
next to the others. Standard library only; reads the markdown, writes one JSON file.

    python -I -X utf8 skills/project-tracker/scripts/import_films_tracker.py D:/Films/TRACKER.md \\
        --out projects/omkar-shiv-bhakti

Columns it reads by header name: #, Film, Publish (...), Video, Audio, YouTube, Next.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys

VIDEO_ID = re.compile(r"\b([A-Za-z0-9_-]{11})\b")


def parse_table(text):
    rows, head = [], None
    for line in text.splitlines():
        if not line.startswith("|"):
            if head and rows:
                break
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if head is None:
            head = cells
        elif set("".join(cells)) <= set("-: "):
            continue
        else:
            rows.append(dict(zip(head, cells)))
    return head or [], rows


def col(row, prefix):
    for k, v in row.items():
        if k.lower().startswith(prefix.lower()):
            return v
    return ""


def status_of(row):
    yt, video, audio = col(row, "YouTube").lower(), col(row, "Video").lower(), col(row, "Audio").lower()
    if yt.startswith("scheduled"):
        return "scheduled"
    if video.startswith("final"):
        return "rendered"
    if "pending" in audio and "voice" in audio:
        return "needs voices"
    if video.startswith("draft"):
        return "storyboard + scenes"
    return "idea"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tracker_md")
    ap.add_argument("--out", required=True, help="projects/<name> folder to write tracker.json into")
    a = ap.parse_args()
    with open(a.tracker_md, encoding="utf-8") as f:
        text = f.read()
    head, rows = parse_table(text)
    if not rows or not any(h.lower().startswith("film") for h in head):
        print("no films table found", file=sys.stderr)
        return 1
    slot = "07:00"
    m = re.search(r"Publish \((\d\d:\d\d) IST\)", " ".join(head))
    if m:
        slot = m.group(1)
    films = []
    for r in rows:
        day = col(r, "Publish")
        yt = col(r, "YouTube")
        vid = VIDEO_ID.search(yt.replace("scheduled", "")) if yt.lower().startswith("scheduled") else None
        st = status_of(r)
        nxt = col(r, "Next")
        films.append(dict(n="BK-" + col(r, "#"), slug=col(r, "Film"), title=col(r, "Film").replace("_", " ").title(),
                          planned=f"{day}T{slot}:00+05:30" if re.fullmatch(r"\d{4}-\d\d-\d\d", day) else "",
                          status=st, video_id=vid.group(1) if vid else None,
                          next="nothing" if nxt in ("done", "") and st == "scheduled" else nxt,
                          length=col(r, "Length"), qa=col(r, "QA")))
    m = re.search(r"Updated (\d{4}-\d\d-\d\d \d\d:\d\d IST)", text)
    updated = m.group(1) if m else dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).strftime("%Y-%m-%d %H:%M IST")
    data = dict(schema="keshav-tracker/1", updated=updated,
                project=dict(name="Bhakti Katha films", skill="rangmanch", handoff="projects/omkar-shiv-bhakti/HANDOFF.md",
                             channel=dict(name="OMKAR SHIV Bhakti", handle="@omkarshivbhakti", id="UChEkPFnexqQTL0aPqcmwlMw"),
                             series=dict(bhakti_katha=dict(name="Bhakti Katha", slot=f"{slot} IST", format="Rangmanch katha film")),
                             statuses=["idea", "storyboard + scenes", "needs voices", "rendered", "scheduled"]),
                bhakti_katha=films)
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "tracker.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    done = sum(x["status"] == "scheduled" for x in films)
    print(f"{len(films)} films, {done} scheduled -> {os.path.join(a.out, 'tracker.json')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
