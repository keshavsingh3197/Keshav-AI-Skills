"""Check that the characters in a plan.json look and act as the granths describe them (references/granth_canon.json).

    python -I -X utf8 check_canon.py plan.json [plan.json ...]

FAIL = a character drawn with the wrong figure while the true one exists in this engine, or a deity or sage given an
action or a face (never_mood: the gods never show fear) the canon forbids.
WARN = a stand-in figure because the engine has no true one yet (name it in shots.md), or a role missing its
defining item (Yama without noose or buffalo...). Exit code 1 when anything FAILs.
A role is found from the cast id (whole id, or the part before the first "_") or, for deities, the true figure type.
A namesake who is not the deity (Ajamil's son Narayan) sets opts {"canon": false}.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_plan  # noqa: E402  (engine names: PEOPLE, ANIMALS)

CANON = os.path.join(os.path.dirname(HERE), "references", "granth_canon.json")


def find_role(roles, cid, ctype, opts=None):
    if (opts or {}).get("canon") is False:  # a namesake, not the deity (Ajamil's son Narayan)
        return None, None
    base = cid.split("_")[0]
    for name, r in roles.items():
        if cid in r["ids"] or base in r["ids"]:
            return name, r
    for name, r in roles.items():
        if name != "sage" and ctype == r["types"][0]:  # by figure only for the true figure
            return name, r
    return None, None


def check(path, roles, known):
    with open(path, encoding="utf-8") as f:
        plan = json.load(f)
    fails, warns = [], []
    for s in plan.get("shots", []):
        sid = s.get("id", "?")
        for c in s.get("cast", []):
            cid, ctype, opts = c.get("id", ""), c.get("type", ""), c.get("opts", {}) or {}
            name, r = find_role(roles, cid, ctype, opts)
            if not r:
                continue
            if ctype not in r["types"]:
                true = [t for t in r["types"] if t in known]
                if true:
                    fails.append(f"{sid}/{cid}: {name} drawn as '{ctype}'; use '{true[0]}' ({r['look']}; {r['basis']})")
                else:
                    warns.append(f"{sid}/{cid}: {name} drawn as stand-in '{ctype}': engine has no {r['types'][0]} yet ({r['look']})")
            if opts.get("mood") in r.get("never_mood", []):
                fails.append(f"{sid}/{cid}: {name} never shows mood '{opts.get('mood')}'")
            for a in c.get("actions", []):
                d = a.get("do")
                if d in r.get("never", []):
                    fails.append(f"{sid}/{cid}: {name} must never '{d}'")
                if d == "mood" and a.get("to") in r.get("never_mood", []):
                    fails.append(f"{sid}/{cid}: {name} never shows mood '{a.get('to')}' (t={a.get('t')})")
                if d == "bless" and r.get("bless_only_in") and opts.get("pose") not in r["bless_only_in"]:
                    fails.append(f"{sid}/{cid}: {name} blesses only in pose {r['bless_only_in']} (t={a.get('t')})")
            need = r.get("needs_any")
            if need and not any(opts.get(k) or c.get(k) for k in need):
                warns.append(f"{sid}/{cid}: {name} without any of {need} ({r['look']})")
    return fails, warns


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    check_plan.load_engine_names()
    known = set(check_plan.PEOPLE) | set(check_plan.ANIMALS)
    with open(CANON, encoding="utf-8") as f:
        roles = json.load(f)["roles"]
    bad = False
    for p in sys.argv[1:]:
        fails, warns = check(p, roles, known)
        for w in sorted(set(warns)):
            print(f"WARN {w}")
        for x in sorted(set(fails)):
            print(f"FAIL {x}")
        print(f"CANON {'FAIL' if fails else 'OK'}: {p} ({len(fails)} fail, {len(set(warns))} warn)")
        bad |= bool(fails)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
