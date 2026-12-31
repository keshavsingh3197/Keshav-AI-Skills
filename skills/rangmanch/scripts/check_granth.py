"""Check that a katha film's script is sourced line by line from the granth (granth_check.md beside script.txt).

    python -I -X utf8 check_granth.py <film folder> [<film folder> ...] [--publish]

granth_check.md has a table "| # | line | sense | granth, place |", one row per script line, in order.
FAIL: a script line with no row, a row whose line differs from the script, an empty place, a sourced line outside the
      allowed closing lines with place "teaching"/"tradition", the word "mythology"/"myth" anywhere.
      With --publish, also any place still marked *(verify)*.
WARN: places marked *(verify)* (to be re-read before publishing).
Closing lines may be "teaching" or "jaikara" (the last 3 lines); the opening hook must still cite its place.
Exit code 1 when anything FAILs.
"""
import os
import re
import sys

FREE = {"teaching", "jaikara", "verse", "meaning"}
BANNED = re.compile(r"\bmyth(ology|ological|s)?\b|माइथोलॉजी", re.I)


def clean(s):
    return re.sub(r"\{[^}]*\}", "", s).strip()


def check(folder, publish):
    fails, warns = [], []
    sp, gp = os.path.join(folder, "script.txt"), os.path.join(folder, "granth_check.md")
    if not os.path.exists(gp):
        return [f"no granth_check.md in {folder}"], []
    lines = [clean(x) for x in open(sp, encoding="utf-8") if x.strip()]
    text = open(gp, encoding="utf-8").read()
    # two layouts: "| # | line | sense | granth, place |" (line text, compared with the script) and the older
    # "| # | line (sense) | granth, place | verdict |" (English sense only, checked online when written)
    head = re.search(r"^\|\s*#\s*\|(.*)$", text, re.M)
    cols = [c.strip().lower() for c in head.group(1).rstrip("|").split("|")] if head else []
    pi = next((i for i, c in enumerate(cols) if "granth" in c or "place" in c), len(cols) - 1)
    sense_only = any("(sense)" in c for c in cols)
    rows = re.findall(r"^\|\s*(\d+)\s*\|(.*)$", text, re.M)
    table = {}
    for n, rest in rows:
        cells = [c.strip() for c in rest.rstrip("|").split("|")]
        if len(cells) > pi:
            table[int(n)] = (None if sense_only else cells[0], cells[1] if len(cells) > 1 else "", cells[pi])
    if BANNED.search(text) or any(BANNED.search(x) for x in lines):
        fails.append("uses the word 'mythology'/'myth': these are katha from the granth")
    n = len(lines)
    for i, l in enumerate(lines, 1):
        if i not in table:
            fails.append(f"line {i} has no granth row: {l[:50]}")
            continue
        line, sense, place = table[i]
        if line is not None and clean(line) != l:
            fails.append(f"line {i} differs from granth_check.md row")
        p = place.lower()
        if not p:
            fails.append(f"line {i} has no granth place")
        elif p.strip("* ") in {"teaching", "tradition", "folk"} or p.startswith("tradition"):
            if i <= n - 3:
                fails.append(f"line {i} is not sourced ('{place}') but is not a closing line: give its granth place or cut it")
        if "verify" in p:
            (fails if publish else warns).append(f"line {i}: place not yet re-read ({place})")
    return fails, warns


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    publish = "--publish" in sys.argv
    if not args:
        sys.exit(__doc__)
    bad = False
    for f in args:
        fails, warns = check(f, publish)
        for w in warns:
            print(f"WARN {os.path.basename(f.rstrip('/'))}: {w}")
        for x in fails:
            print(f"FAIL {os.path.basename(f.rstrip('/'))}: {x}")
        print(f"GRANTH {'FAIL' if fails else 'OK'}: {f} ({len(fails)} fail, {len(warns)} to verify)")
        bad |= bool(fails)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
