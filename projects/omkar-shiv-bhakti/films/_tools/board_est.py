"""Boards films on ESTIMATED timing (no voice yet): estimated captions from auto.ACCENT, then katha.py board.

    python -I -X utf8 _tools/board_est.py <slug> [<slug> ...]
Prints any FAIL lines from check_plan and the RESULT line per film. Look at <slug>/out/storyboard.jpg after.
"""
import importlib.util
import os
import subprocess
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import FILMS, SKILL  # noqa: E402

spec = importlib.util.spec_from_file_location("auto", f"{FILMS}/_tools/auto.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
for s in sys.argv[1:]:
    d = f"{FILMS}/{s}"
    subprocess.run([sys.executable, "-I", "-X", "utf8", f"{SKILL}/scripts/make_cards.py", "--words", f"{d}/voice/est_words.json",
                    "--script", f"{d}/script.txt", "--mode", "hindi", "--accent", m.ACCENT[s], "--out", f"{d}/captions.json"],
                   capture_output=True)
    p = subprocess.run([sys.executable, "-I", "-X", "utf8", f"{FILMS}/_tools/katha.py", "board", s],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = p.stdout + p.stderr
    print(s, [ln.strip() for ln in out.splitlines() if "FAIL" in ln or "RESULT: " in ln or "rror" in ln][-6:], flush=True)
