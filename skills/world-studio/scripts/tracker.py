"""Regenerate projects/keshavsinghworld/tracker.json and TRACKER.md from the real state.

    python tracker.py                # default output: <repo>/projects/keshavsinghworld
    python tracker.py --out <dir>

State comes from: episodes/*.json (silent-comedy episodes, out/<slug>/episode.mp4 when rendered), races/*.json
(written races), out/<slug>/short.mp4 (rendered on this computer),
projects/keshavsinghworld/status.json (planned time + video id once scheduled; edit only that file by hand) and
projects/keshavsinghworld/ideas.json (battle and explainer ideas not yet written). Standard library only.
"""
import argparse
import datetime as dt
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(SKILL))
CHANNEL = {"name": "KeshavSinghWorld", "handle": "@keshavsinghworld", "id": "UCVP_DbP7xIOc_LFQTqaLbyg"}
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))


def jload(p, default):
    if not os.path.exists(p):
        return default
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=os.path.join(REPO, "projects", "keshavsinghworld"))
    a = ap.parse_args()
    status = jload(os.path.join(a.out, "status.json"), {})
    ideas = jload(os.path.join(a.out, "ideas.json"), {})
    eps = []
    for f in sorted(os.listdir(os.path.join(SKILL, "episodes"))):
        if not f.endswith(".json"):
            continue
        slug = f[:-5]
        e = jload(os.path.join(SKILL, "episodes", f), {})
        st = status.get(slug, {})
        rendered = os.path.exists(os.path.join(SKILL, "out", slug, "episode.mp4")) or st.get("rendered")
        s = "scheduled" if st.get("video_id") else "rendered" if rendered else "written"
        nxt = {"scheduled": "nothing", "rendered": "owner watches, then says 'schedule'",
               "written": f"python silent.py {slug} --stills, then full render"}[s]
        eps.append(dict(n=e.get("n", slug), slug=slug, title=e.get("title"), set=e.get("set"),
                        gags=len(e.get("gags", [])), planned=st.get("planned") or "", status=s,
                        video_id=st.get("video_id"), next=nxt))
    done = {(e["title"] or "").lower() for e in eps}
    todo = [t for t in ideas.get("silent_comedy", []) if t.split(" (")[0].lower() not in done]
    eps += [dict(n=f"S-{len(eps) + i + 1:03d} (plan)", slug=f"silent_idea_{i + 1}", title=t, set="", gags=0, planned="",
                 status="idea", video_id=None, next="build set if new, write episodes/<slug>.json (season_plan.md)")
            for i, t in enumerate(todo)]
    rows = []
    for f in sorted(os.listdir(os.path.join(SKILL, "races"))):
        if not f.endswith(".json"):
            continue
        slug = f[:-5]
        r = jload(os.path.join(SKILL, "races", f), {})
        st = status.get(slug, {})
        rendered = os.path.exists(os.path.join(SKILL, "out", slug, "short.mp4")) or st.get("rendered")
        s = "scheduled" if st.get("video_id") else "rendered" if rendered else "written"
        nxt = {"scheduled": "nothing", "rendered": "owner watches, then says 'schedule'",
               "written": f"python race.py {slug} --stills, then full render"}[s]
        rows.append(dict(n=r.get("n", slug), slug=slug, title=r.get("title"), theme=r.get("theme"),
                         racers=len(r.get("racers", [])), distance_m=r.get("distance_m"),
                         planned=st.get("planned") or "", status=s, video_id=st.get("video_id"), next=nxt))
    rows += [dict(n=f"R-idea-{i + 1}", slug=f"race_idea_{i + 1}", title=t, theme="", racers=0, distance_m=None,
                  planned="", status="idea", video_id=None, next="check_unique.py, sources, then write races/<slug>.json")
             for i, t in enumerate(ideas.get("race_shorts", []))]
    data = {
        "schema": "keshav-tracker/1",
        "updated": dt.datetime.now(IST).strftime("%Y-%m-%d %H:%M IST"),
        "project": {
            "name": "KeshavSinghWorld (international)",
            "channel": CHANNEL,
            "skill": "world-studio",
            "handoff": "projects/keshavsinghworld/HANDOFF.md",
            "series": {
                "silent_comedy": {"name": "Bodo: silent comedy (no words)", "slot": "Saturday 19:30 IST",
                                  "format": "16:9 long video, 3-8 min"},
                "race_shorts": {"name": "Race Shorts (no voice)", "slot": "22:30 IST", "format": "9:16 short, 30-45 s"},
                "battle_shorts": {"name": "Animal Battle Shorts (no voice)", "slot": "22:30 IST (alternate days)",
                                  "format": "9:16 short"},
                "explainers": {"name": "How Does It Work? (English voice)", "slot": "weekly", "format": "16:9, 4-6 min"},
            },
            "statuses": ["idea", "written", "rendered", "scheduled"],
        },
        "silent_comedy": eps,
        "race_shorts": rows,
        "battle_shorts": [dict(n=f"B-{i + 1:03d}", slug=f"b{i + 1:03d}", title=t, status="idea", next="build the battle format (formats.md)")
                          for i, t in enumerate(ideas.get("battle_shorts", []))],
        "explainers": [dict(n=f"E-{i + 1:03d}", slug=f"e{i + 1:03d}", title=t, status="idea", next="build the explainer format (formats.md)")
                       for i, t in enumerate(ideas.get("explainers", []))],
    }
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "tracker.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    md = [f"# KeshavSinghWorld tracker\n\nUpdated {data['updated']} by `skills/world-studio/scripts/tracker.py` "
          "(do not edit by hand; edit `status.json` / `ideas.json` and regenerate).\n",
          "## Bodo: silent comedy (Saturday 19:30 IST, 16:9 long)\n", "| # | title | set | gags | status | planned | next |",
          "|---|---|---|---|---|---|---|"]
    md += [f"| {r['n']} | {r['title']} | {r['set']} | {r['gags']} | {r['status']} | {r['planned'] or ''} | {r['next']} |"
           for r in eps]
    md += ["", "## Race Shorts (22:30 IST)\n", "| # | title | theme | racers | status | planned | next |", "|---|---|---|---|---|---|---|"]
    md += [f"| {r['n']} | {r['title']} | {r['theme']} | {r['racers']} | {r['status']} | {r['planned'] or ''} | {r['next']} |"
           for r in rows]
    for key, name in (("battle_shorts", "Animal Battle Shorts"), ("explainers", "How Does It Work? explainers")):
        md += ["", f"## {name} (ideas)\n", "| # | idea | status |", "|---|---|---|"]
        md += [f"| {r['n']} | {r['title']} | {r['status']} |" for r in data[key]]
    with open(os.path.join(a.out, "TRACKER.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print("tracker ->", a.out)


if __name__ == "__main__":
    main()
