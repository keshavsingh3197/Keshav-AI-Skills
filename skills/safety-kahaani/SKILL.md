---
name: safety-kahaani
description: >-
  Safety Kahaani makes flat 2D cartoon SAFETY STORY videos in Hindi/Hinglish for YouTube, all drawn in code (PIL +
  ffmpeg, no video-model credits): long "Raat Ki Kahaani" family stories (16:9, 2–5 min) and "POV Safety" shorts
  (9:16, 60–80 s). Characters speak the story (Gemini TTS through AnimStudio's key pool), two "aap kya karte?" choice
  cards with a narrator question, a narrated 6-point lesson card, real recorded sound effects (rain, knocks, crowd,
  traffic...) and a thumbnail with a reaction face. Storyboard first, layout stills, a QA contact sheet, then the
  owner watches and says "schedule" before anything is uploaded through AnimStudio's YouTube CLI. Keeps a production
  tracker so work continues on any computer or account. Use for "make the next Raat Ki Kahaani", "safety story video",
  "POV safety short", "aap kya karte video", "schedule the next stories on KESHAV ANIM FF".
---

# Safety Kahaani

**Idea -> storyboard (STOP for OK when asked) -> scenes in `stories.py` -> layout stills -> voices -> render -> QA sheet
+ thumbnail -> owner watches -> schedule (only after "schedule") -> tracker.** Say which step you are on.

| need | command (from `scripts/`) |
|---|---|
| layout stills, no voices | `python -u longform.py <slug> --stills` -> `out/<slug>/still_XX.png` |
| full long story | `python -u longform.py <slug>` -> `out/<slug>/video.mp4`, `thumb.jpg`, `qa_sheet.png`, `schedule_meta.json` |
| POV short | `python -u build.py <slug>` -> `out/<slug>/short.mp4` |
| lite voices (main model out of quota) | set `POV_TTS_MODEL=gemini-3.8-flash-lite-tts` and `POV_TTS_LIMIT=400` first |
| tracker | `python tracker.py --out <Keshav-AI-Skills>/projects/<channel>` then commit it |
| schedule (owner said yes) | `dotnet run --no-build --project <AnimStudio.YouTubeCli> -- schedule --channel <id> --video out/<slug>/video.mp4 --thumb out/<slug>/thumb.jpg --meta out/<slug>/schedule_meta.json --publish-at <ISO time>` |

## Setup (once per computer)
1. Python 3.11+ with `numpy` and `pillow`; `ffmpeg` on PATH; Windows fonts (impact, ariblk, Nirmala).
2. Copy `scripts/kahaani.local.example.json` to `kahaani.local.json` (where you run) and fill the AnimStudio CLI path,
   owner user id and channel id. No secrets: the Gemini key stays in AnimStudio's MongoDB key pool.
3. Build AnimStudio's YouTube CLI once (`dotnet build`); voices go through its `tts-batch` command.

## Rules that matter (the owner set these; keep them)
- **Characters speak the story.** No narrator during the story; the narrator only asks the two choice questions, reads
  the lesson card and the outro.
- **Rotate genres** (thriller, horror, suspense, drama, emotion) and structures; never two of the same in a row.
- **Every safety fact must be correct** (112, 108, 101, 1930, CPR rate 100–120/min, etc.). Stories are fictional and
  say so in the description.
- **Sound: real recordings only** (`sfx.py`): files in `sfx/<kind>/` or the CC0 files bundled with Rangmanch. Never
  generated thumps/whooshes. A kind with no file stays silent; `sfx/NEEDED.md` lists what to download.
- **No upload without the owner's "schedule"**, every time. YouTube allows about 6 uploads a day (resets 13:30 IST).
- Hands and poses: avoid `reach` (reads as hands-up); prefer point/open/stop/clasp/cheeks/phone/wheel.
- After every render or upload, update the tracker so nothing is lost.

## Read when needed
- `references/scene_reference.md` — every layer, scene key, background, prop, pose and cast voice.
- `references/story_formula.md` — the beat sheet the stories follow and how to write a new one.
- `storyboards/` — one per story already made.
