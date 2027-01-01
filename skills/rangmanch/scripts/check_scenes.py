"""check_scenes.py: is every film planned scene by scene, with its own places?

    python -I -X utf8 check_scenes.py <film_dir> [<film_dir> ...]      one or more films
    python -I -X utf8 check_scenes.py --all <films_root>               every film, plus films that look alike

A katha moves: Kedarnath, then Kailash, then Vaikuntha. A film built from the same hills, trees and flowers in
every shot looks like every other film. This reads <film>/plan.json (and script.txt for the line each shot speaks):

  FAIL  a shot says place=... that the plan's "places" table does not have
  WARN  no places table: plan the scenes first (f.place in make_plan.py; references/scene_plan.md)
  WARN  a shot shows only generic pieces (hills, trees, flowers, sun, clouds...): it is "nowhere"
  WARN  the line names a place (कैलाश, लंका, नदी, आश्रम, महल...) and the shot shows none of its pieces
  WARN  fewer than 3 different places in the whole film
  WARN  a figure ends a shot cut off at the frame edge without walking or fading out
  WARN  (--all) two films are built from mostly the same places, or neighbours open on the same place
Prints SCENES OK / SCENES WARN per film. Warnings do not stop a film: they say what to make unique.
"""
import glob
import json
import os
import re
import sys

for _s in (sys.stdout, sys.stderr):          # Hindi on a cp1252 console
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

# pieces that dress a place but do not make one
GENERIC = {"flowers", "flower", "hills", "clouds", "cloud", "cloud_row", "sunrise", "rising_sun", "dawn_sun", "lamp",
           "oil_lamp", "trees", "stars", "star", "ground_mist", "mist", "dust", "birds", "smoke", "foreground", "fg",
           "front", "moon", "moons", "moon_disc", "big_moon", "full_moon", "sun", "ground", "floor", "shadow_ground",
           "rain", "lightning", "nameplate", "pillar", "khamba", "petals", "fire", "torch", "torches"}

# a place the line names -> pieces (or skies) that show it. Hindi stems are matched inside words.
PLACES = [
    (("कैलाश",), {"kailash", "kailasa", "mount_kailash"}, {"kailash"}),
    (("लंका",), {"lanka", "lanka_city", "lanka_hall", "lanka_throne", "ravan_throne"}, set()),
    (("समुद्र", "सागर"), {"sea", "milk_ocean", "kshir_sagar", "ksheer_sagar", "ocean_of_milk", "setu", "ram_setu"}, {"sea", "kshir", "kshir_sagar", "teal_sea"}),
    (("नदी", "यमुना", "गंगा", "तट", "किनारे", "सरयू"), {"river", "river_waves", "bank", "boat", "reeds", "ghat", "yamuna_bank", "yamuna", "kalindi", "ganga_ghat", "ganga", "kashi_ghat", "sea", "ocean", "sea_waves", "waves"}, set()),
    (("आश्रम", "कुटिया", "कुटी", "पर्णकुटी"), {"ashram", "parnakuti", "leaf_hut", "hut", "panchavati"}, set()),
    (("महल", "राजभवन", "सभा", "दरबार", "राजसभा"), {"palace", "palace_door", "palace_gate", "ram_court", "court", "darbar", "hall", "throne", "ram_sabha", "sabha_v", "lanka_hall", "asur_hall", "demon_hall", "hiranya_hall", "palace_hall"}, {"court"}),
    (("कारागार", "कारागृह", "बंदी"), {"chains", "chain", "prison", "kara_griha", "karagar", "karagriha", "jail", "bandigriha"}, set()),
    (("रणभूमि", "युद्धभूमि", "कुरुक्षेत्र"), {"kurukshetra", "kurukshetra_field", "army", "dharmakshetra"}, {"kurukshetra", "battle"}),
    (("वैकुंठ", "वैकुण्ठ"), {"vaikuntha"}, {"vaikuntha", "kshir"}),
    (("हिमालय", "हिमवान", "केदार"), {"himalaya", "himalaya_range", "himalayas", "kedarnath", "mountain", "mountains"}, {"snow", "himalaya_night"}),
    (("गुफा", "कंदरा"), {"cave", "gufa", "kandara"}, {"cave"}),
    (("पाताल", "नागलोक"), {"patal", "patal_lok", "patala", "patal_shaft", "nag_lok", "naga_lok"}, {"patal", "naglok"}),
    (("स्वर्ग", "इंद्रलोक", "अमरावती"), {"swarga", "amaravati", "svarga", "indralok", "heaven"}, {"swarga"}),
    (("गोकुल", "व्रज", "ब्रज", "वृंदावन", "गोशाला"), {"gokul", "cowshed", "kadamba", "vraj_village", "vraj_gokul", "vraj", "braj", "gokul_village", "vrindavan", "yamuna_bank"}, set()),
    (("यज्ञ", "हवन"), {"yajna", "yajna_shala", "yagya", "yagyashala", "yajnashala", "havan", "vedi", "fire"}, set()),
    (("जंगल", "वन में"), {"forest_deep", "van", "vana", "jungle", "deep_forest", "tree", "banyan", "parnakuti", "panchavati", "ashram", "kadamba"}, set()),
    (("मंदिर", "शिवालय"), {"temple", "shivling", "linga", "lingam", "kedarnath", "kedar", "mountain_temple", "ganga_ghat"}, set()),
]


# words that hold a place name but mean no place (the ocean of worldly life, the ocean of mercy)
FIGURATIVE = re.compile(r"(भव|संसार|करुणा|कृपा|दया|प्रेम|गुण|सुख)\s*-?\s*सागर")


def clean(line):
    return re.sub(r"\{[^}]*\}", "", line).strip()


def pieces(shot):
    return [p.get("piece", "") for p in shot.get("set", []) if isinstance(p, dict)]


def signature(shot):
    real = sorted({p for p in pieces(shot) if p not in GENERIC})
    return (shot.get("sky"), tuple(real))


def lines_of(shot):
    """The script lines a shot speaks: kplan writes "lines": [a, b]; older plans fall back to the id
    (s05 = line 5), which drifts once a line is split with upto."""
    ln = shot.get("lines")
    if isinstance(ln, list) and len(ln) == 2 and all(isinstance(v, int) for v in ln):
        return list(range(ln[0], ln[1] + 1))
    m = re.match(r"s(\d+)", str(shot.get("id", "")))
    return [int(m.group(1))] if m else []


def check_film(d):
    pj = os.path.join(d, "plan.json")
    plan = json.load(open(pj, encoding="utf-8"))
    shots = [s for s in plan.get("shots", []) if isinstance(s, dict)]
    sp = os.path.join(d, "script.txt")
    lines = [clean(x) for x in open(sp, encoding="utf-8").read().splitlines() if clean(x)] if os.path.exists(sp) else []
    places = plan.get("places") or {}
    fails, warns = [], []
    if not places:
        warns.append("no places table: plan the scenes first (f.place in make_plan.py; references/scene_plan.md)")
    nowhere = []
    for s in shots:
        sid = s.get("id")
        if s.get("place") and s["place"] not in places:
            fails.append(f"{sid}: place {s['place']!r} is not in the places table")
        pcs = set(pieces(s))
        if not (pcs - GENERIC) and s.get("sky") not in {"kailash", "vaikuntha", "kshir", "patal", "naglok", "kurukshetra", "asur_hall", "court", "sea", "cave"}:
            nowhere.append(sid)
        ns = [n for n in lines_of(s) if 0 < n <= len(lines)]
        if lines and ns and not str(sid).endswith("b"):
            parts = [lines[n - 1] for n in ns]
            if s.get("upto") and s["upto"] in parts[-1]:      # split line: only the words this shot speaks
                parts[-1] = parts[-1].split(s["upto"], 1)[0]
            if s.get("from") and s["from"] in parts[0]:
                parts[0] = s["from"] + parts[0].split(s["from"], 1)[1]
            text = FIGURATIVE.sub(" ", " ".join(parts))
            for stems, want, skies in PLACES:
                if any(st in text for st in stems) and not (pcs & want) and s.get("sky") not in skies:
                    warns.append(f"{sid}: the line names {next(st for st in stems if st in text)!r} but the shot shows none of "
                                 f"{', '.join(sorted(want)[:4])}")
                    break
        # cut off at the edge at the end of the shot
        for cm in s.get("cast", []):
            x = float(cm.get("x", 0.5))
            acts = cm.get("actions") or []
            for a in acts:
                if a.get("do") in ("walk", "fly") and "to" in a:
                    x = float(a["to"])
            gone = any(a.get("do") in ("exit_fade", "fade", "exit") for a in acts) or x < -0.05 or x > 1.05
            if not gone and (x < 0.07 or x > 0.93):
                warns.append(f"{sid}/{cm.get('id')}: ends at x={x:.2f}, cut off at the frame edge; move it in or walk it off")
    if nowhere:
        share = len(nowhere) / max(1, len(shots))
        msg = f"{len(nowhere)} of {len(shots)} shots show only generic pieces (nowhere): {', '.join(nowhere[:8])}"
        warns.append(msg + ("; give each a place of the story" if share > 0.25 else ""))
    sigs = {signature(s) for s in shots}
    real = {sg for sg in sigs if sg[1]}
    if len(real) < 3:
        warns.append(f"only {len(real)} different places in the film; a katha moves (plan 3 or more)")
    return plan, shots, fails, warns


def report(d, fails, warns):
    name = os.path.basename(os.path.normpath(d))
    for f in fails:
        print(f"FAIL  {name} {f}")
    for w in warns:
        print(f"WARN  {name} {w}")
    print(f"SCENES {'FAIL' if fails else ('WARN' if warns else 'OK')}: {name} ({len(fails)} fail, {len(warns)} warn)")


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    alls = argv[0] == "--all"
    dirs = sorted(os.path.dirname(p) for p in glob.glob(os.path.join(argv[1], "*", "plan.json"))) if alls else argv
    films, bad = {}, 0
    for d in dirs:
        plan, shots, fails, warns = check_film(d)
        films[os.path.basename(os.path.normpath(d))] = (shots, {signature(s) for s in shots if signature(s)[1]})
        report(d, fails, warns)
        bad += bool(fails)
    if alls:
        order = list(films)
        sp = os.path.join(argv[1], "series.json")
        if os.path.exists(sp):
            ser = json.load(open(sp, encoding="utf-8"))
            items = ser.get("films", ser) if isinstance(ser, dict) else ser
            order = [it.get("slug") for it in items if isinstance(it, dict) and it.get("slug") in films] or order
        names = list(films)
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                A, B = films[a][1], films[b][1]
                if A and B:
                    j = len(A & B) / len(A | B)
                    if j >= 0.5:
                        print(f"WARN  look-alike: {a} and {b} share {j:.0%} of their places; give one of them its own")
        for a, b in zip(order, order[1:]):
            sa, sb = films[a][0], films[b][0]
            if sa and sb and signature(sa[0]) == signature(sb[0]) and len(sa) > 1 and signature(sa[1]) == signature(sb[1]):
                print(f"WARN  neighbours {a} and {b} open on the same two places")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
