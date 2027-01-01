"""Refuse a silent-comedy episode that repeats an old one. Run before writing an episode, and again before rendering.

    python check_episode.py                         # check every episodes/*.json against each other
    python check_episode.py s004_car_wash           # check one episode against all the others
    python check_episode.py --idea "Bodo washes the car" --set street --gags hose_snake,foam_monster

Every episode lists its `gags` (short snake_case names of the jokes). An episode repeats another when it has the same
title or concept line, or shares 2+ gags with any earlier episode (one running gag, like Bodo's sneeze, is fine). Two
episodes in a row must also use different sets, so the look changes every time. Exit 1 on any clash. Stdlib only.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EPS = os.path.join(os.path.dirname(HERE), "episodes")
RUNNING_GAGS = 1   # how many gags two episodes may share


def episodes():
    out = []
    if not os.path.isdir(EPS):
        return out
    for f in sorted(os.listdir(EPS)):
        if f.endswith(".json"):
            with open(os.path.join(EPS, f), encoding="utf-8") as fh:
                e = json.load(fh)
            e["slug"] = f[:-5]
            out.append(e)
    return out


def key(e):
    return dict(slug=e.get("slug", "(new)"), title=e.get("title", "").strip().lower(),
                concept=e.get("concept", "").strip().lower(), set=e.get("set", ""),
                gags={g.strip().lower() for g in e.get("gags", []) if g.strip()})


def clash(a, b):
    why = []
    if a["title"] and a["title"] == b["title"]:
        why.append("same title")
    if a["concept"] and a["concept"] == b["concept"]:
        why.append("same concept line")
    same = a["gags"] & b["gags"]
    if len(same) > RUNNING_GAGS:
        why.append("same gags: " + ", ".join(sorted(same)))
    return why


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug", nargs="?")
    ap.add_argument("--idea")
    ap.add_argument("--set", default="")
    ap.add_argument("--gags", default="")
    a = ap.parse_args()
    all_e = [key(e) for e in episodes()]
    bad = 0
    if a.idea:
        new = key(dict(title=a.idea, concept=a.idea, set=a.set, gags=a.gags.split(",")))
        targets = [(new, all_e)]
        if all_e and a.set and all_e[-1]["set"] == a.set:
            bad += 1
            print(f"SET '{a.set}' was used by the last episode ({all_e[-1]['slug']}); pick another set")
    elif a.slug:
        me = [e for e in all_e if e["slug"] == a.slug]
        if not me:
            print(f"no episodes/{a.slug}.json")
            return 1
        targets = [(me[0], [e for e in all_e if e["slug"] != a.slug])]
    else:
        targets = [(e, all_e[:i]) for i, e in enumerate(all_e)]
    for new, others in targets:
        if not new["gags"]:
            bad += 1
            print(f"NO GAGS {new['slug']}: list the episode's jokes in \"gags\"")
        for o in others:
            why = clash(new, o)
            if why:
                bad += 1
                print(f"CLASH {new['slug']} vs {o['slug']}: {'; '.join(why)}")
    for p, q in zip(all_e, all_e[1:]):
        if p["set"] and p["set"] == q["set"]:
            bad += 1
            print(f"SET {q['slug']} uses '{q['set']}' like the episode before it ({p['slug']}); pick another set")
    print("unique: ok" if not bad else f"{bad} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
