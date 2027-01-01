# AGENTS.md

Guide for any AI coding tool (Claude Code, Codex, Gemini / Antigravity, Copilot...) working in this repo.

## What is here

- `skills/<name>/` — installable agent skills (each has `SKILL.md` with frontmatter `name` + `description`).
  - `rangmanch` — devotional katha films. `safety-kahaani` — Hindi safety-story videos.
    `project-tracker` — reading and updating the production trackers. `world-studio` — international videos for KeshavSinghWorld (Bodo no-words comedy, no-voice Race Shorts). `viral-2d-comedy` — the daily
    19:00 comedy Shorts (batches of 7).
- `projects/channels.json` — every YouTube channel, its time slots, and which project tracks each slot.
  **Check the channel before any upload.**
- `projects/<name>/` — ongoing productions (`keshav-anim-ff` and `viral-2d-comedy` → KESHAV ANIM FF, `omkar-shiv-bhakti` → OMKAR SHIV Bhakti, `keshavsinghworld` → KeshavSinghWorld): `tracker.json` (state), `TRACKER.md` (tables), `HANDOFF.md` (how to pick
  the work up and the owner's rules). Schema: `projects/README.md`.
- `site/` + `tools/build_site.py` — the static showcase site, skill zips, and the `tracker.html` dashboard. CI
  (`.github/workflows/pages.yml`) compiles every script, builds the site, and deploys it from `main`.

## Before you start any production work

```bash
python -I -X utf8 skills/project-tracker/scripts/tracker_status.py      # what is pending, with the next step
```

Then read that project's `HANDOFF.md` and follow its rules.

## Checks before a commit

```bash
python -I -X utf8 -m py_compile skills/*/scripts/*.py tools/*.py
python -I -X utf8 skills/project-tracker/scripts/tracker_status.py --check
python -I -X utf8 tools/build_site.py --out _tmp/site_check
```

## Rules

- This repo is public. Never commit keys, tokens, passwords, connection strings, `.env` files or personal data.
  Per-computer settings live in uncommitted `*.local.json` files (see each skill's `*.local.example.json`).
- Don't upload, schedule or publish anything without the owner's explicit OK.
- Work on a branch, not `main`; commit only when asked.
- Update the project's tracker after every render, upload or new story.
