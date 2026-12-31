# Project trackers

Each folder here is one ongoing production (a channel, a series) made with the skills in `skills/`. The tracker is
how work carries on across computers, accounts and AI tools: nothing important lives only in one chat or one machine.

```
projects/<name>/
  tracker.json      machine-readable state (schema below): the dashboard and any AI tool read this
  TRACKER.md        the same state as tables, for people reading on GitHub
  HANDOFF.md        how to pick the work up: where things are, the owner's rules, what to do next
  *.json / *.md     plans and manifests the tracker is built from
```

**See it:** the site's [tracker page](../site/tracker.html) (`tracker.html` on the published site) draws every
`projects/*/tracker.json` with totals, a "still to finish" list, per-series tables and sound-folder coverage. Locally:

```bash
python -I -X utf8 tools/build_site.py
python -I -m http.server 8000 --directory _site     # then open http://127.0.0.1:8000/tracker.html
```

**Check it from a terminal or an agent:** `python skills/project-tracker/scripts/tracker_status.py` (all projects) or
`... --project keshav-anim-ff --json`.

## tracker.json schema (`keshav-tracker/1`)

```jsonc
{
  "schema": "keshav-tracker/1",            // required; the site build refuses a tracker without it
  "updated": "2026-12-31 14:00 IST",
  "project": {
    "name": "KESHAV ANIM FF",
    "skill": "safety-kahaani",              // the skill in skills/ that makes this project's work
    "handoff": "projects/keshav-anim-ff/HANDOFF.md",
    "series": { "raat_ki_kahaani": "Raat Ki Kahaani · long stories · 21:00 IST" },   // display names
    "statuses": ["idea", "storyboard + scenes", "needs voices", "rendered", "scheduled"]
  },
  "raat_ki_kahaani": [                      // any top-level list of objects with "status" is a series
    { "n": "RK-14", "slug": "rk14_digital_arrest", "title": "...", "lines": 17,
      "planned": "2027-01-15T21:00:00+05:30", "voice_model": "gemini-3.8-flash-lite-tts",
      "status": "storyboard + scenes", "video_id": null, "next": "voices + render" }
  ],
  "sound_kinds": { "rain": 2, "crowd": 0 }  // optional: recordings found per sound kind
}
```

Statuses, in order: `idea` → `storyboard + scenes` → `needs voices` → `rendered` → `scheduled` (`to make` is used for
shorts). `next` says the very next action in plain words.

## Rules for anyone (person or AI) updating a tracker

- Regenerate it from the real state (the project's `tracker.py`), don't hand-edit statuses.
- Update and commit after every render, upload or new story, so the next person sees the truth.
- Never put keys, passwords, tokens, connection strings or personal data in this folder. It is public. Per-computer
  values (paths, account ids) go in the skill's uncommitted `*.local.json`.
- Uploading or publishing anything still needs the owner's explicit OK each time.
