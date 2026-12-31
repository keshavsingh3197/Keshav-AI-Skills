"""Summarise the production trackers in projects/*/tracker.json: what is scheduled, what is still to finish, and the
next step for each item. Standard library only; reads files, changes nothing.

    python -I -X utf8 skills/project-tracker/scripts/tracker_status.py                     # every project
    python -I -X utf8 skills/project-tracker/scripts/tracker_status.py --project keshav-anim-ff
    python -I -X utf8 skills/project-tracker/scripts/tracker_status.py --json              # for another tool
    python -I -X utf8 skills/project-tracker/scripts/tracker_status.py --check             # exit 1 if a tracker is malformed
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
ORDER = ["idea", "to make", "storyboard + scenes", "needs voices", "rendered", "scheduled"]


def series_keys(data):
    return [k for k, v in data.items() if isinstance(v, list) and v and isinstance(v[0], dict) and "status" in v[0]]


def problems(data):
    out = []
    if not str(data.get("schema", "")).startswith("keshav-tracker/"):
        out.append("missing schema 'keshav-tracker/1'")
    if not series_keys(data):
        out.append("no series (a top-level list of objects with 'status')")
    for k in series_keys(data):
        for i, r in enumerate(data[k]):
            if not r.get("slug"):
                out.append(f"{k}[{i}] has no slug")
    return out


def summary(name, data):
    rows, counts = [], {}
    for k in series_keys(data):
        for r in data[k]:
            counts[r["status"]] = counts.get(r["status"], 0) + 1
            if r["status"] != "scheduled":
                rows.append(dict(series=k, n=r.get("n", ""), slug=r["slug"], title=r.get("title", ""),
                                 status=r["status"], planned=r.get("planned", ""), next=r.get("next", "")))
    rows.sort(key=lambda r: r["planned"] or "~")
    missing_sound = sorted(k for k, v in (data.get("sound_kinds") or {}).items() if not v)
    ch = (data.get("project") or {}).get("channel") or {}
    return dict(project=name, name=(data.get("project") or {}).get("name", name), updated=data.get("updated", ""),
                channel=dict(name=ch.get("name", ""), handle=ch.get("handle", ""), id=ch.get("id", "")),
                handoff=(data.get("project") or {}).get("handoff", ""), counts=counts, todo=rows,
                missing_sound=missing_sound)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=DEFAULT_ROOT, help="the Keshav-AI-Skills checkout (default: this skill's repo)")
    ap.add_argument("--project", help="one project folder name under projects/")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    ap.add_argument("--check", action="store_true", help="only validate; exit 1 on problems")
    a = ap.parse_args()
    pdir = os.path.join(os.path.abspath(a.root), "projects")
    if not os.path.isdir(pdir):
        print(f"no projects/ folder under {a.root}", file=sys.stderr)
        return 2
    names = [a.project] if a.project else sorted(n for n in os.listdir(pdir) if os.path.isdir(os.path.join(pdir, n)))
    results, bad = [], 0
    for name in names:
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name or ""):
            print(f"skipping odd project name: {name!r}", file=sys.stderr)
            continue
        path = os.path.join(pdir, name, "tracker.json")
        if not os.path.isfile(path):
            if a.project:
                print(f"{path} not found", file=sys.stderr)
                return 2
            continue
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            print(f"{name}: cannot read tracker.json ({e.__class__.__name__})", file=sys.stderr)
            bad += 1
            continue
        p = problems(data)
        if p:
            bad += 1
            print(f"{name}: " + "; ".join(p), file=sys.stderr)
        if not a.check:
            results.append(summary(name, data))
    if a.check:
        print("trackers ok" if not bad else f"{bad} tracker(s) with problems")
        return 1 if bad else 0
    if a.json:
        print(json.dumps(results, ensure_ascii=False, indent=1))
        return 1 if bad else 0
    for s in results:
        total = sum(s["counts"].values())
        ch = s["channel"]
        print(f"== {ch['name'] or '?'} {ch['handle']} · {s['name']} ({s['project']}) · updated {s['updated']}")
        print("   " + " · ".join(f"{st}: {s['counts'][st]}" for st in ORDER if st in s["counts"]) + f" · total {total}")
        if s["handoff"]:
            print(f"   hand-off: {s['handoff']}")
        for r in s["todo"]:
            print(f"   - {r['n'] or r['slug']:<8} {r['status']:<20} {r['planned'][:16].replace('T', ' '):<17} next: {r['next']}")
        if not s["todo"]:
            print("   everything is scheduled")
        if s["missing_sound"]:
            print("   sound kinds with no recording yet: " + ", ".join(s["missing_sound"]))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
