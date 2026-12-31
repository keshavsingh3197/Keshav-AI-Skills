# Hand-off: OMKAR SHIV Bhakti (Bhakti Katha films)

Live state: [`TRACKER.md`](TRACKER.md) / [`tracker.json`](tracker.json), or the site's `tracker.html` page
(pick **OMKAR SHIV Bhakti**). Made with the [`rangmanch`](../../skills/rangmanch/SKILL.md) skill; tracked with the
[`project-tracker`](../../skills/project-tracker/SKILL.md) skill.

| | |
|---|---|
| Channel | **OMKAR SHIV Bhakti** · `@omkarshivbhakti` · `UChEkPFnexqQTL0aPqcmwlMw` |
| Series | Bhakti Katha, one film a day at **07:00 IST** (from 2027-01-01; order and dates in [`films/series.json`](films/series.json)) |
| Voice | Gemini TTS `gemini-3.8-flash-lite-tts`, voice **Orus**, Hindi (owner approved) |
| Everything to continue | [`films/`](films/) — tools, every film's script, granth check and plan, and the full [`films/HANDOVER.md`](films/HANDOVER.md) |

## Start here in a new session or account

1. Read [`films/HANDOVER.md`](films/HANDOVER.md): steps, commands, engine lessons, how to add the next batch.
2. The films folder on the owner's computer holds the media (voice, drafts, finals). On a new computer, copy
   `projects/omkar-shiv-bhakti/films/` anywhere, create `paths.local.json` there (see HANDOVER; never commit it),
   set `GEMINI_API_KEY` in the environment, and re-voice/re-render: every film can be rebuilt from its files here.
3. Restart the two background jobs (`_tools/voice_queue.py`, `_tools/auto.py`) as HANDOVER says. They skip finished work.

## The owner's rules (keep them)

1. **Devotional katha only** on this channel: Ram, Krishna, Shiv-Parvati, Hanuman, Durga, Ganesh, Vishnu... told as
   the scriptures tell them, each line checked against a named granth. Never call it "mythology". No safety or comedy
   videos here (those go to KESHAV ANIM FF).
2. The end-curtain call-to-action is **@omkarshivbhakti** only, never another channel's handle.
3. Voice Hindi (Gemini, voice Orus, one model per series), captions Hindi Devanagari.
4. Length = the complete katha. **16:9 when the final film is over 2 minutes**, otherwise 9:16.
5. Nothing is uploaded without the owner's OK; if channel access expires, ask the owner to reconnect it.
6. When the voice quota is out, keep creating: picture-only drafts, marked "audio pending"; the autopilot adds voice,
   music and sfx, renders and schedules once the quota returns.

## Keeping this copy current

From the films folder, after every batch or status change:

```bash
python -I -X utf8 _tools/export_repo.py <Keshav-AI-Skills checkout>
```

It copies tools, scripts, plans, the handover and the tracker into `films/`, refuses anything holding a computer path,
the AnimStudio id or a key, and rebuilds `TRACKER.md` / `tracker.json` here. Then check and commit:

```bash
python -I -X utf8 skills/project-tracker/scripts/tracker_status.py --check
```
