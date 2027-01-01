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
| what exists (read before a new idea) | `python storyboard.py --topics` (also `storyboards/TOPICS.txt`) |
| script-craft check (before rendering) | `python storyboard.py --check [slug]` |
| storyboard + uniqueness check + queue | `python storyboard.py <slug> --queue YYYY-MM-DD` (stops if the concept repeats a story) |
| fill empty sound folders | `python fetch_sfx.py` (`--dry-run` to preview; Wikimedia Commons, free licences, credits kept) |
| today's checks / renders | `python daily.py` / `python daily.py --render 2` |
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
- **Length follows the story, up to about 10 minutes.** A bigger story may run long, but it must **never get boring**:
  a new place, a new person, a reveal or a camera change at least every 20-30 s; stakes rise through the story; a
  choice screen after each big turn (two or more in long stories); a light or warm beat between tense ones; no scene
  where people only stand and explain. `python storyboard.py --check` flags slow stretches.
- **Improvement is the default, every batch, even when nobody asks.** See "Improve every area, every batch" below.
- **Every safety fact must be correct** (112, 108, 101, 1930, CPR rate 100–120/min, etc.). Stories are fictional and
  say so in the description.
- **Every story is a new concept.** Read `python storyboard.py --topics` before inventing one; `storyboard.py` refuses a
  story whose main topic (first SEO tag) is already used or that shares two specific tags with another story. Pick the
  hazard, the setting and the people fresh each time; `--allow-similar` only when the owner asks for a sequel.
- **Sound: real recordings only** (`sfx.py`): files in `sfx/<kind>/` or the CC0 files bundled with Rangmanch. Never
  generated thumps/whooshes. **If a story needs a kind that has no file, fetch it** with `python fetch_sfx.py --kind
  <kind>` (Wikimedia Commons; public domain / CC0 / CC BY / CC BY-SA only, author and licence written to
  `sfx/CREDITS.md`). Listen to a new file before using it; CC BY files need the credit line in the video description.
  If nothing suitable is found the kind stays silent and `sfx/NEEDED.md` says what to add by hand.
- **Improve every area, every batch.** Each session that renders or writes stories makes at least one improvement in
  **each** of these areas and logs every one in `references/improvements.md` (date + area + why):
  1. **Characters**: looks, faces, expressions, poses, clothes, age/role cues (e.g. stethoscope for a doctor).
  2. **Visual style**: backgrounds, props, colours, lighting/time of day, camera moves, transitions.
  3. **Sound**: fill an empty sound kind (`fetch_sfx.py`), better mixing/levels, a better-fitting recording.
  4. **Story and script**: hook, tension, dialogue that sounds natural, the payoff, a new genre feel.
  5. **Screens and packaging**: captions, choice screen, safety card, thumbnail, title/description.
  Start from the latest QA sheets and the "Ideas waiting" list. Fix the cause in code or assets, never by hand in one
  video. If an area truly has nothing to fix, write why in the log instead of skipping it silently.
- **No upload without the owner's "schedule"**, every time. YouTube allows about 6 uploads a day (resets 13:30 IST).
- Hands and poses: avoid `reach` (reads as hands-up); prefer point/open/stop/clasp/cheeks/phone/wheel.
- **Every character looks different** (face shape, hair, one or two details; see `LOOKS` in `longform.py`). A new
  character gets a combination nobody else has; check a side-by-side line-up before using it.
- **Feet on the ground:** feet sit at `y + 905 * scale`. When they are inside the frame they must land on the floor
  (or a stair). Seated: `"sit": "chair"` on a sofa/bench/stool (knees + feet drawn), `"sit": "floor"` cross-legged,
  `"sit": True` only where legs are hidden (car seats, bike riders; automatic in `cabin*` backgrounds).
- **Quality bar for every drawing** (vehicles, buildings, roads, props, rooms, people). The owner wants it to look
  good from any angle, so:
  - **Smooth edges always.** Backgrounds and foregrounds are drawn at 2x and scaled down (`_antialiased`), people on a
    2x layer, props through `draw_prop` (2x, cropped to what they draw), vehicles at 3x (`vehicles.py`). New drawing
    code goes through these paths; never draw straight onto the frame at 1x.
  - **Real detail, not boxes.** A vehicle has wheel arches, spoked rims, door lines, handles, mirrors, lights, a plate;
    a room has trim, switches, shadows; a prop has a rim, a highlight side and a shade side, and its working parts
    (a torch's lens and switch, a bucket's handle lugs, a stool's brace). Curved shapes use `_bez` curves.
  - **Every angle that a scene needs.** `V.car(view=...)`: `side`, `front`, `rear`, `top` (overhead, `road-top`
    backgrounds), `three_quarter`; `flip=True` mirrors it, and writing (plates, "HORN OK PLEASE") stays readable.
    Camera options per scene: `angle` (`low`/`high`), `tilt` (Dutch angle, number or animated tuple), `ots`
    (over-the-shoulder back view), cam push/pull. People have a back view (`opts["back"]`).
  - **Check it in the gallery** before using anything new: `python gallery.py [bgs props car cast]` writes contact
    sheets to `out/_gallery/` (every background, every prop with a demo, every car view day/night, the cast with a
    feet close-up). A prop that needs options gets a `PROP_DEMO` entry. Look at the sheet, fix what looks weak.
  - **Regression:** after drawing changes, render one frame of every scene (all stories) and expect 0 failures;
    a frame should stay under ~300-450 ms. Time it with nothing else running (a parallel render or site build makes
    frames read 10-25 s).
- After every render or upload, update the tracker so nothing is lost.

## Read when needed
- `references/scene_reference.md` — every layer, scene key, background, prop, pose and cast voice.
- `references/story_formula.md` — the beat sheet the stories follow and how to write a new one.
- `references/improvements.md` — what each run improved, and ideas waiting for a run.
- `storyboards/` — one per story already made.
- `scripts/stories_more/README.md` — the brief for writing stories in parallel: one file per story in
  `stories_more/`, new assets in `assets_more/<batch>_assets.py`, checks to pass. Use it to split big batches
  across several writers without touching `stories.py` or `longform.py`.
