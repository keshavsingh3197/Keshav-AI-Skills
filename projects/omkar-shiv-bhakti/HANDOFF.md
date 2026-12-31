# Hand-off: OMKAR SHIV Bhakti (Bhakti Katha films)

Live state: [`TRACKER.md`](TRACKER.md) / [`tracker.json`](tracker.json), or the site's `tracker.html` page
(pick **OMKAR SHIV Bhakti**). Made with the [`rangmanch`](../../skills/rangmanch/SKILL.md) skill.

| | |
|---|---|
| Channel | **OMKAR SHIV Bhakti** · `@omkarshivbhakti` · `UChEkPFnexqQTL0aPqcmwlMw` |
| Series | Bhakti Katha, one film a day at **07:00 IST** (from 2027-01-01) |
| Working folder | the owner's films folder (on the owner's PC: `D:\Films\`), with its own `HANDOVER.md` and `_tools/` |

## The owner's rules (keep them)

1. **Devotional katha only** on this channel: Ram, Krishna, Shiv-Parvati, Hanuman, Durga, Ganesh, Vishnu... told as
   the scriptures tell them, each line checked against a named granth. Never call it "mythology". No safety or comedy
   videos here (those go to KESHAV ANIM FF).
2. The end-curtain call-to-action is **@omkarshivbhakti** only, never another channel's handle.
3. Voice Hindi (Gemini, voice Orus, one model per series), captions Hindi Devanagari.
4. Length = the complete katha. **16:9 when the final film is over 2 minutes**, otherwise 9:16.
5. Nothing is uploaded without the owner's OK; if channel access expires, ask the owner to reconnect it.

## How it is tracked

- The films folder's `_tools/track.py --channel` writes its `TRACKER.md`.
- Copy it here and rebuild the JSON so the dashboard and other tools see it:

```bash
cp <films folder>/TRACKER.md projects/omkar-shiv-bhakti/TRACKER.md
python -I -X utf8 skills/project-tracker/scripts/import_films_tracker.py projects/omkar-shiv-bhakti/TRACKER.md \
  --out projects/omkar-shiv-bhakti
```

- When the voice quota is out, films are drafted picture-only and marked "needs voices"; the films folder's
  `voice_queue.py` / `auto.py` add voice, render and schedule them once the quota returns.
