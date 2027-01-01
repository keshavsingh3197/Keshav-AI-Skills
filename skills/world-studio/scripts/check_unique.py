"""Refuse a new race that repeats an old one. Run before writing a race JSON, and again before rendering.

    python check_unique.py                       # check every races/*.json against each other
    python check_unique.py r014_birds_dive       # check one race against all the others
    python check_unique.py --idea "fastest birds" --racers falcon,eagle,swift --distance 1000

A race repeats another when it has the same title, or the same distance AND 60 %+ of the same racers (Jaccard), or the
same concept line. The visual theme must also differ from the previous race (by number), so two races in a row never
look the same. Exit 1 on any clash. Standard library only.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RACES = os.path.join(os.path.dirname(HERE), "races")


def races():
    out = []
    for f in sorted(os.listdir(RACES)):
        if f.endswith(".json"):
            with open(os.path.join(RACES, f), encoding="utf-8") as fh:
                r = json.load(fh)
            r["slug"] = f[:-5]
            out.append(r)
    return out


def key(r):
    return dict(slug=r.get("slug", "(new)"), title=r.get("title", "").strip().lower(),
                concept=r.get("concept", "").strip().lower(), distance=float(r.get("distance_m", 0)),
                racers={x["rig"] if isinstance(x, dict) else x for x in r.get("racers", [])}, theme=r.get("theme"))


def clash(a, b):
    why = []
    if a["title"] and a["title"] == b["title"]:
        why.append("same title")
    if a["concept"] and a["concept"] == b["concept"]:
        why.append("same concept line")
    if a["racers"] and b["racers"]:
        j = len(a["racers"] & b["racers"]) / len(a["racers"] | b["racers"])
        if j >= 0.6 and a["distance"] == b["distance"]:
            why.append(f"same distance and {j:.0%} the same racers")
    return why


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug", nargs="?")
    ap.add_argument("--idea")
    ap.add_argument("--racers", default="")
    ap.add_argument("--distance", type=float, default=0)
    a = ap.parse_args()
    all_r = [key(r) for r in races()]
    bad = 0
    if a.idea:
        new = key(dict(title=a.idea, concept=a.idea, distance_m=a.distance, racers=[x.strip() for x in a.racers.split(",") if x]))
        targets = [(new, all_r)]
    elif a.slug:
        me = [r for r in all_r if r["slug"] == a.slug]
        if not me:
            print(f"no races/{a.slug}.json")
            return 1
        targets = [(me[0], [r for r in all_r if r["slug"] != a.slug])]
    else:
        targets = [(r, all_r[:i]) for i, r in enumerate(all_r)]
    for new, others in targets:
        for o in others:
            why = clash(new, o)
            if why:
                bad += 1
                print(f"CLASH {new['slug']} vs {o['slug']}: {', '.join(why)}")
    # theme rotation: neighbours in number order must differ
    for p, q in zip(all_r, all_r[1:]):
        if p["theme"] and p["theme"] == q["theme"]:
            bad += 1
            print(f"THEME {q['slug']} uses '{q['theme']}' like the race before it ({p['slug']}); pick another theme")
    print("unique: ok" if not bad else f"{bad} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
