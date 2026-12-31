---
name: project-tracker
description: >-
  Keeps and reads the production trackers in the Keshav-AI-Skills repo (projects/<name>/tracker.json + TRACKER.md +
  HANDOFF.md) so a channel's or series' work carries on across computers, accounts and AI tools: what is scheduled,
  rendered, waiting for voices, written or only an idea, the next step for each item, and the owner's rules. Shows the
  same data visually on the site's tracker.html dashboard. Use for "what is pending", "what is left to schedule",
  "pick up where we left off", "update the tracker", "add a new project tracker", or before starting work on any
  project in projects/.
---

# Project tracker

**Read → do the next step → regenerate → commit.** Never trust memory of a chat over the tracker.

## Which channel?

`projects/channels.json` maps every YouTube channel to its time slots and the project that tracks each slot. Every
`tracker.json` names its `project.channel`. Never upload a video to a channel other than the one its tracker names.

## Pick up work

1. `python -I -X utf8 skills/project-tracker/scripts/tracker_status.py` lists every project's still-to-finish items,
   sorted by planned date, each with its `next` step (`--project <name>`, `--json` for tools).
2. Open that project's `HANDOFF.md`: where the code is, setup on a new computer, daily limits, and **the owner's rules**.
   Follow them; they were set on purpose.
3. Do the `next` step with the project's own skill (`project.skill` in tracker.json, e.g. `safety-kahaani`).

## After every change (render, upload, new item)

1. Regenerate with the project's generator (safety stories: `python tracker.py --out <repo>/projects/keshav-anim-ff`; comedy: `python skills/viral-2d-comedy/scripts/comedy_tracker.py`;
   from the working folder). Don't hand-edit statuses.
2. `python -I -X utf8 skills/project-tracker/scripts/tracker_status.py --check` must say `trackers ok`.
3. Copy changed skill files (stories, storyboards) into `skills/<skill>/`, commit, push. Branch first if on `main`.

## See it

`python -I -X utf8 tools/build_site.py` then `python -I -m http.server 8000 --directory _site` and open
`http://127.0.0.1:8000/tracker.html`: channel cards with their time slots, a next-7-days calendar across all channels,
then per channel: totals, "still to finish", per-series tables with YouTube links, filters, and sound folders. The published site shows the same page after a push to `main`.

## Import a tracker kept elsewhere

The Bhakti films keep their own `TRACKER.md` in the films folder. Copy it to `projects/omkar-shiv-bhakti/TRACKER.md`
and run `python -I -X utf8 skills/project-tracker/scripts/import_films_tracker.py projects/omkar-shiv-bhakti/TRACKER.md
--out projects/omkar-shiv-bhakti`.

## New project

Make `projects/<name>/` (lowercase, dashes) with a `tracker.json` in the `keshav-tracker/1` schema
(`projects/README.md`), a `HANDOFF.md`, and a small generator script in the project's skill. The site picks it up
automatically and adds it to the dashboard's project picker.

## Hard rules

- The repo is **public**: no keys, passwords, tokens, connection strings or personal data in `projects/`. Per-computer
  values go in an uncommitted `*.local.json`.
- Uploading, scheduling or publishing still needs the owner's explicit OK for that batch, whatever the tracker says.
