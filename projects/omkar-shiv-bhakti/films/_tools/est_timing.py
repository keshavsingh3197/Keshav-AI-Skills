"""Estimated voice timing for a film that has no voice yet, so its shots can be planned and boarded early.

    python -I -X utf8 est_timing.py <slug>   ->  <films>/<slug>/voice/est_words.json

Same shape as voice/words.json. Fitted on three voiced films (Gemini lite, Orus, Hindi):
line seconds = 1.228 + 0.0873 * characters (mean error 0.6 s), gap 0.86 s, first line at 0.34 s,
1.45 s of tail. Words inside a line are spread by length. kplan uses this only while words.json is
missing; the film is always re-boarded on the real voice before rendering.
"""
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import FILMS  # noqa: E402
import sys

slug = sys.argv[1]
d = f"{FILMS}/{slug}"
text = [l.strip() for l in open(f"{d}/script.txt", encoding="utf-8") if l.strip()]
t, lines, words = 0.34, [], []
for i, s in enumerate(text, 1):
    dur = 1.228 + 0.0873 * len(s)
    ws = s.split()
    total = sum(len(w) for w in ws) + 0.0
    cur, lw = t, []
    for w in ws:
        wd = dur * len(w) / total
        lw.append({"w": w, "start": round(cur, 3), "end": round(cur + wd * 0.92, 3), "line": i})
        cur += wd
    lines.append({"i": i, "text": s, "start": round(t, 3), "end": round(t + dur, 3), "words": lw})
    words += lw
    t += dur + 0.86
end = lines[-1]["end"]
os.makedirs(f"{d}/voice", exist_ok=True)
out = {"source": "estimate", "estimated": True, "duration": round(end + 1.45, 3), "lines": lines, "words": words}
json.dump(out, open(f"{d}/voice/est_words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{slug}: {len(lines)} lines, estimated {out['duration']:.1f} s")
