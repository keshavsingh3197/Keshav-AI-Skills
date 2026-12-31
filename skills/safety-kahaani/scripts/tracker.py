"""
Writes the channel tracker (TRACKER.md + tracker.json): what is made, what still needs voices, a render, a check or a
schedule, and what is already scheduled on YouTube. Run from the studio folder after every render or upload:

    python tracker.py --out D:/GITHUB/Keshav-AI-Skills/projects/keshav-anim-ff

Reads: series_manifest.json (POV shorts), longform_manifest.json + stories.py (Raat Ki Kahaani), out/<slug>/ (renders,
schedule_result.txt), storyboards/, tts/ (voice cache) and sfx/ (which sound folders have files).
"""
import argparse
import datetime as dt
import glob
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)


def vid_from_result(slug):
    f = os.path.join("out", slug, "schedule_result.txt")
    if not os.path.exists(f):
        return None, None
    txt = open(f, encoding="utf-8", errors="replace").read()
    m = re.search(r'"?videoId"?\s*[:=]\s*"?([A-Za-z0-9_-]{11})', txt)
    if m:
        return m.group(1), None
    err = next((l.strip() for l in txt.splitlines() if re.search(r"error|fail|quota", l, re.I)), "failed")
    return None, err[:120]


def long_rows():
    import stories
    man = {s["slug"]: s for s in json.load(open("longform_manifest.json", encoding="utf-8"))["stories"]}
    rows = []
    for i, st in enumerate(stories.STORIES, 1):
        slug = st["slug"]
        m = man.get(slug, {})
        lines = sum(len(sc.get("lines", [])) for sc in st["scenes"])
        out = os.path.join("out", slug)
        rendered = os.path.exists(os.path.join(out, "video.mp4"))
        vid, err = (m.get("youtube_video_id"), None) if m.get("youtube_video_id") else vid_from_result(slug)
        log = os.path.join("out", f"{slug.split('_')[0]}_render.log")
        failed = 0
        if os.path.exists(log):
            failed = len(re.findall(r"gemini: FAIL", open(log, encoding="utf-8", errors="replace").read()))
        if vid:
            status, nxt = "scheduled", "nothing (owner can watch it in YouTube Studio)"
        elif rendered:
            if err and re.search(r"quota|used its YouTube API", err, re.I):
                err = "YouTube daily upload limit; retry after 13:30 IST"
            status, nxt = "rendered", "frames check + schedule" + (f" (last try: {err[:120]})" if err else "")
        elif failed:
            status, nxt = "needs voices", f"{failed} voice lines failed (quota); re-run render after 13:30 IST"
        elif os.path.exists(os.path.join("storyboards", slug + ".md")):
            status, nxt = "storyboard + scenes", "voices + render"
        else:
            status, nxt = "idea", "storyboard"
        rows.append(dict(n=f"RK-{i:02d}", slug=slug, title=st["seo"]["title"].split(" |")[0], lines=lines,
                         planned=m.get("planned_ist", ""), voice_model=m.get("voice_model", ""), status=status,
                         video_id=vid, next=nxt))
    return rows


def short_rows():
    m = json.load(open("series_manifest.json", encoding="utf-8"))
    nxt = {"scheduled": "nothing", "rendered": "owner watches it, then schedule at 12:30 IST", "to make": "write + render"}
    rows = []
    for e in m["episodes"]:
        st = "scheduled" if e.get("youtube_video_id") else "rendered" if os.path.exists(f"out/{e['slug']}/short.mp4") else "to make"
        rows.append(dict(n=e["slug"].split("_")[0].upper().replace("EP", "EP-"), slug=e["slug"], video_id=e.get("youtube_video_id"),
                         planned=e.get("scheduled_ist", ""), status=st, next=nxt[st]))
    return rows


def sfx_rows():
    import sfx
    rows = []
    for d in sorted(glob.glob(os.path.join("sfx", "*", ""))):
        kind = os.path.basename(os.path.dirname(d))
        rows.append((kind, len(sfx.files_for(kind))))
    for kind in sfx.BUILTIN:
        if kind not in [r[0] for r in rows]:
            rows.append((kind, len(sfx.files_for(kind))))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).strftime("%Y-%m-%d %H:%M IST")
    L, S, X = long_rows(), short_rows(), sfx_rows()
    project = dict(name="Safety stories", skill="safety-kahaani", handoff="projects/keshav-anim-ff/HANDOFF.md",
                   channel=dict(name="KESHAV ANIM FF", handle="@keshav-anim-ff", id="UC9k7WYGuPndYSpmdTUWr7eA"),
                   series=dict(raat_ki_kahaani=dict(name="Raat Ki Kahaani", slot="21:00 IST", format="16:9 long story, 2-5 min"),
                               pov_shorts=dict(name="POV Safety shorts", slot="12:30 IST", format="9:16 short, 60-80 s")),
                   statuses=["idea", "storyboard + scenes", "needs voices", "rendered", "scheduled"])
    json.dump(dict(schema="keshav-tracker/1", updated=now, project=project, raat_ki_kahaani=L, pov_shorts=S, sound_kinds=dict(X)), open(os.path.join(a.out, "tracker.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    todo = [r for r in L if r["status"] != "scheduled"]
    last_long = max((r["planned"] for r in L if r["status"] == "scheduled"), default="none")
    last_short = max((r["planned"] for r in S if r["status"] == "scheduled"), default="none")
    md = [f"# KESHAV ANIM FF — production tracker", "",
          f"_Updated {now} by `tracker.py`. Source of truth for what is made, what is left and what is scheduled._", "",
          "## At a glance", "",
          f"- **21:00 Raat Ki Kahaani:** {sum(r['status']=='scheduled' for r in L)} scheduled (up to {last_long[:10]}), {len(todo)} still to finish.",
          f"- **12:30 POV Safety shorts:** {sum(r['status']=='scheduled' for r in S)} scheduled (up to {last_short[:10]}).",
          "- **19:00 Viral 2D Comedy:** made in AnimStudio, scheduled up to 2027-02-20 (EP-53).",
          f"- **Sound folders still empty:** {', '.join(k for k, n in X if n == 0) or 'none'} (see `sfx/NEEDED.md`).", "",
          "## What still needs doing (in order)", "",
          "| # | Story | Status | Next step | Planned slot |", "|---|---|---|---|---|"]
    md += [f"| {r['n']} | {r['title']} | {r['status']} | {r['next']} | {r['planned'][:16].replace('T', ' ')} |" for r in todo] or ["| — | all done | | | |"]
    md += ["", "## Raat Ki Kahaani (long, 16:9, 21:00 IST)", "",
           "| # | Slug | Title | Voice lines | Voice model | Status | YouTube id | Publishes |", "|---|---|---|---|---|---|---|---|"]
    md += [f"| {r['n']} | `{r['slug']}` | {r['title']} | {r['lines']} | {r['voice_model']} | {r['status']} | {r['video_id'] or ''} | {r['planned'][:16].replace('T', ' ')} |" for r in L]
    md += ["", "## POV Safety (shorts, 9:16, 12:30 IST)", "", "| Slug | Status | YouTube id | Publishes |", "|---|---|---|---|"]
    md += [f"| `{r['slug']}` | {r['status']} | {r['video_id'] or ''} | {r['planned'][:16].replace('T', ' ')} |" for r in S]
    md += ["", "## Sound library (real recordings only)", "", "| Kind | Files |", "|---|---|"] + [f"| {k} | {n} |" for k, n in X]
    md += ["", "## How to continue on any computer / account", "",
           "1. Clone `keshavsingh3197/Keshav-AI-Skills`; the studio code is `skills/safety-kahaani/scripts/`.",
           "2. Copy `kahaani.local.example.json` to `kahaani.local.json` and fill this computer's paths (no secrets).",
           "3. Voices come from AnimStudio's key pool (`tts-batch`); quotas reset at 13:30 IST (Gemini lite ~60–70 lines/day,",
           "   YouTube ~6 uploads/day).",
           "4. Pick the next row above, render (`python -u longform.py <slug>`), check `out/<slug>/qa_sheet.png`, get the owner's",
           "   OK, schedule with the YouTube CLI, then run `python tracker.py --out <repo>/projects/keshav-anim-ff` and commit.", ""]
    open(os.path.join(a.out, "TRACKER.md"), "w", encoding="utf-8").write("\n".join(md))
    print("tracker ->", a.out, f"({len(todo)} to do)")


if __name__ == "__main__":
    main()
