"""Print every name this copy of the engine knows, in one place: the menu to plan a film from.

    python -I -X utf8 catalog.py                 # grouped, readable list
    python -I -X utf8 catalog.py --only stages   # one group: skies, people, animals, pieces, actions, camera,
                                                 #   transitions, captions, stages, respect, sfx
    python -I -X utf8 catalog.py --json          # the same, machine-readable (for tools or the showcase page)

The names come from the same place check_plan.py reads them (engine/plan.schema.json, library/props.js, every
engine/lib/*.manifest.json and assets/sfx/sfx_map.json), so a name listed here is a name check_plan.py accepts.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_plan as cp  # noqa: E402  (same folder; reuses its loader so the two can never disagree)


def collect():
    cp.load_engine_names()
    stages = {}
    for key, sd in cp.STAGES.items():
        if key == sd.get("name"):
            stages[key] = {"sky": sd.get("sky"), "formats": sd.get("formats", []), "piece": sd.get("piece")}
    return {
        "skies": sorted(cp.SKIES),
        "people": sorted(cp.PEOPLE - cp.ANIMALS),
        "animals": sorted(cp.ANIMALS),
        "rideable": sorted(cp.RIDEABLE),
        "pieces": sorted(cp.PIECES),
        "actions": sorted(cp.ACTIONS),
        "camera": sorted(cp.CAMERA),
        "transitions": sorted(cp.TRANSITIONS),
        "captions": sorted(cp.MODES),
        "formats": sorted(cp.FORMATS),
        "stages": dict(sorted(stages.items())),
        "respect": {"types": sorted(cp.RESPECT), "blocked_actions": sorted(cp.BLOCKED)},
        "sfx": sorted(cp.SFX_KINDS),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", help="print one group only")
    ap.add_argument("--json", action="store_true", help="print JSON")
    a = ap.parse_args()
    data = collect()
    if a.only:
        if a.only not in data:
            print(f"unknown group '{a.only}'; groups: {', '.join(data)}", file=sys.stderr)
            return 2
        data = {a.only: data[a.only]}
    if a.json:
        print(json.dumps(data, ensure_ascii=False, indent=1))
        return 0
    for group, vals in data.items():
        if group == "stages":
            print(f"\n{group.upper()} ({len(vals)}): premium full backgrounds, alone in their shot")
            for name, sd in vals.items():
                sky = sd["sky"] if isinstance(sd["sky"], str) else "/".join(sd["sky"] or []) or "-"
                print(f"  {name:<18} sky {sky:<10} formats {', '.join(sd['formats']) or '-'}")
        elif group == "respect":
            print(f"\nRESPECT: never {', '.join(vals['blocked_actions'])} on")
            print("  " + ", ".join(vals["types"]))
        else:
            print(f"\n{group.upper()} ({len(vals)})")
            print("  " + ", ".join(vals))
    return 0


if __name__ == "__main__":
    sys.exit(main())
