"""Measure lengths of unused source clips that rem_dur.txt does not know yet, and append them.

    python -X utf8 scripts/measure_pool.py [--limit N] [--chunk 15]

Only ids in all_shorts.txt, not in used_ids.txt and not already in rem_dur.txt are asked for. yt-dlp is called in
chunks with --sleep-requests so YouTube does not answer HTTP 429; each chunk's results are appended at once, so an
interrupted run keeps what it measured and a rerun continues. Exits 1 if a chunk measures nothing (likely throttled).
"""
import argparse
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import POOL  # noqa: E402


def read_ids(name):
    path = os.path.join(POOL, name)
    with open(path, encoding="utf-8-sig") as f:
        return [line.split("|", 1)[0].split()[0] for line in f if line.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0, help="measure at most N ids (0 = all)")
    ap.add_argument("--chunk", type=int, default=15)
    args = ap.parse_args()

    used = set(read_ids("used_ids.txt"))
    known = set(read_ids("rem_dur.txt"))
    todo = [i for i in read_ids("all_shorts.txt") if i not in used and i not in known]
    if args.limit:
        todo = todo[: args.limit]
    print(f"{len(todo)} unmeasured unused clips")
    out = os.path.join(POOL, "rem_dur.txt")
    done = 0
    for k in range(0, len(todo), args.chunk):
        part = todo[k : k + args.chunk]
        cmd = ["yt-dlp", "--skip-download", "--no-warnings", "--ignore-errors", "--sleep-requests", "1.5",
               "--print", "%(id)s %(duration)s", "--"] + part
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        got = []
        for line in res.stdout.splitlines():
            p = line.split()
            if len(p) == 2 and p[0] in part and p[1] not in ("NA", "None"):
                got.append(f"{p[0]} {int(float(p[1]))}")
        if not got:
            print(f"FAIL: chunk {k // args.chunk + 1} measured nothing\n{res.stderr[-600:]}")
            sys.exit(1)
        with open(out, "a", encoding="utf-8") as f:
            f.write("\n".join(got) + "\n")
        done += len(got)
        print(f"chunk {k // args.chunk + 1}: {len(got)}/{len(part)} measured ({done} total)", flush=True)
    print(f"OK: {done} lengths appended to rem_dur.txt")


if __name__ == "__main__":
    main()
