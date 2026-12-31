"""Voices every slug listed in <films>/_voice_queue.txt (one per line), one at a time, skipping finished ones.
Re-reads the queue after each film, so slugs can be appended while it runs. Exits when nothing is left."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import FILMS  # noqa: E402
import subprocess
import sys

Q = f"{FILMS}/_voice_queue.txt"


def done(slug):
    w, s = f"{FILMS}/{slug}/voice/words.json", f"{FILMS}/{slug}/script.txt"
    return os.path.exists(w) and os.path.getmtime(w) > os.path.getmtime(s)


while True:
    todo = [l.strip() for l in open(Q, encoding="utf-8") if l.strip() and not done(l.strip())]
    if not todo:
        print("QUEUE EMPTY", flush=True)
        break
    slug = todo[0]
    print(f"=== voicing {slug}", flush=True)
    p = subprocess.run([sys.executable, "-I", "-X", "utf8", f"{FILMS}/_tools/katha.py", "voice", slug])
    print(f"=== {slug} exit {p.returncode}", flush=True)
    if p.returncode != 0 and not done(slug):
        print(f"FAILED {slug}; stopping", flush=True)
        break
