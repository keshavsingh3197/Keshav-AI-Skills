# Keshav AI Skills

Agent skills for **Claude Code** and **Google Antigravity**. Each one teaches the agent a whole job from start to finish,
including the checks and stops a careful person would add. The showcase site lets you preview each skill and download it.

| skill | what it makes | folder |
|---|---|---|
| **Rangmanch** (रंगमंच) | Short devotional katha films on a hand-made paper stage: script, Granth check, voice, word-timed captions, a storyboard gate, render, real sound, −14 LUFS master and a QA score. Hindi or English, 9:16 and/or 16:9. | [`skills/rangmanch`](skills/rangmanch) |
| **Safety Kahaani** | Flat 2D Hindi safety story videos for YouTube, drawn in code: long "Raat Ki Kahaani" family stories (16:9) and "POV Safety" shorts (9:16), with spoken dialogue (Gemini TTS via AnimStudio), choice cards, lesson cards, real sound effects, thumbnails and a production tracker. | [`skills/safety-kahaani`](skills/safety-kahaani) |

## Install a skill
1. Download `<skill>.zip` from the showcase site (or build it yourself, see below).
2. Unzip it so the folder sits at `%USERPROFILE%\.claude\skills\<skill>\` (Claude Code) or `.agents\skills\<skill>\` in
   your workspace (Antigravity).
3. Follow that skill's `README.md` (Rangmanch: run `scripts\setup.ps1`, which prints READY / MISSING).

## Repository layout
```
skills/<name>/          one folder per skill (SKILL.md + everything it needs); this is exactly what the zip contains
site/                   the showcase pages (static HTML/CSS/JS, no external requests, strict CSP)
  media/<name>/         preview clips and stills rendered by the skill itself
  data/                 gallery lists for the pages
tools/build_site.py     builds _site/: the pages, downloads/<name>.zip, downloads/manifest.json, data/<name>.catalog.json
tools/make_previews.py  re-renders Rangmanch's preview media with its own engine
.github/workflows/      checks the skills, builds the site and deploys it to GitHub Pages on every push to main
```

## Build and preview locally
```powershell
python -I -X utf8 tools/build_site.py
python -I -m http.server 8791 --bind 127.0.0.1 --directory _site
```
Then open http://127.0.0.1:8791/. Zips are built, never committed; a push to `main` rebuilds and redeploys them.

To refresh Rangmanch's preview media after an engine change (needs Node 18+, `npm ci` in
`skills/rangmanch/engine`, Chrome and ffmpeg):
```powershell
python -I -X utf8 tools/make_previews.py
```

## Adding a skill
Put it in `skills/<name>/` with a `SKILL.md` whose front matter has `name:` and `description:`. The build zips it
automatically. Add a card to `site/index.html` and, if you like, a page like `site/rangmanch.html`. A skill with
`scripts/catalog.py --json` gets its name list published for the page's explorer.

## Project trackers
`projects/<channel>/TRACKER.md` records what each channel has made, what is left and what is scheduled, so work can
continue from any computer or account. Regenerate it with `skills/safety-kahaani/scripts/tracker.py`.

## Licences of bundled assets
Rangmanch ships fonts under the SIL Open Font Licence 1.1 (texts beside each font) and sound recordings under CC0 1.0
(credits in `skills/rangmanch/assets/*/CREDITS.txt`). No music ships in any skill.
