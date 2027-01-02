---
name: viral-2d-comedy
description: >-
  Makes the daily 19:00 IST "Viral 2D comedy" Shorts for KESHAV ANIM FF: takes a source comedy Short (audio used with
  the creator's permission), writes a softened Hindi caption + acting spec, renders a 9:16 2D cartoon with the
  AnimStudio toon renderer, mixes CC0 sound effects, checks the frames, and writes a schedule script (7 per batch, one
  per day). Keeps projects/viral-2d-comedy/ tracker up to date. Use for "start next 7", "make the next comedy batch",
  "what comedy episodes are pending upload", "upload the pending comedy shorts", or picking this series up on a new
  computer or another AI tool.
---

# Viral 2D comedy shorts

**First read [`projects/viral-2d-comedy/HANDOFF.md`](../../projects/viral-2d-comedy/HANDOFF.md)** (owner's rules,
where things are) and [`TRACKER.md`](../../projects/viral-2d-comedy/TRACKER.md) (what is done, what is waiting).

The renderer is versioned here in **`renderer/`** (`render_viral_episode.py`, `prep_episode_audio.py`); it was an
untracked folder in Keshav-AnimStudio-AI (`.agent/skills/viral-2d-comedy-factory/`, original runbook in
`references/animstudio_factory_SKILL.md`). It still draws expressive 2D characters with AnimStudio's toon engine
(`frontend/src/app/features/video-cartoon/`, bundled with esbuild from `frontend/node_modules`) inside a **Smooth-2.5D
camera & lighting rig**, automatically on top of every plan (100% compatible with existing specs):
- **2.5D depth & parallax:** pre-cached background Depth-of-Field blur (deepens on close-ups, shakes, and speedlines),
  multi-plane parallax (background `0.72×`, stage `1.0×`, floating depth motes `1.35×`), painter Z-ordering by floor
  depth, and active speaker foreground focus (+12 px floor depth, +4% scale, subtle warm rim-aura).
- **Grounded shadows & lighting:** two-layer feathered radial cast + contact floor shadows that react to walk bob and
  speech bounce, plus scene-aware lighting (outdoor golden sunlight, indoor warm overhead lamp, festive shaadi glow) and
  cinematic edge vignette.
- **Smooth cartoon motion:** between acts on the same background a character who stays glides (or walks with step bob
  and lean) to the new spot, a new one walks in from the nearer edge, one who leaves walks out; arms ease over 0.25 s
  when a gesture changes; standing characters breathe; active speech/laughs add subtle RMS squash-and-stretch. A change
  of background is a hard cut (new place). Footsteps (real CC0) are added by `add_sfx.py` at those walks.
- **2.5D thumbnails:** soft DoF background, warm rim-glow behind the cast, and drop-shadow character relief.

This skill also holds the batch scripts, every spec
ever written (`specs/`), and the list of source Shorts already used (`source_pool/`). All paths come from
`scripts/paths.py` (side-by-side checkout by default; override with `COMEDY_PACK` / `COMEDY_ANIMSTUDIO` or an
uncommitted `scripts/comedy.local.json`).

Run everything with `PYTHONIOENCODING=utf-8` (Hindi text). `S=skills/viral-2d-comedy/scripts`, `EP=<pack>/episodes`.

## Make the next batch of 7 ("start next 7")

1. **Pick 7 sources.** From `source_pool/all_shorts.txt`, take ids **not** in `source_pool/used_ids.txt`. Prefer ≥ 27 s
   (`rem_dur.txt` has lengths; `python -X utf8 $S/measure_pool.py` measures any unused clip it lacks, in throttled
   chunks, resumable). Never reuse an id: that is the "never recreate" rule. Titles with "( part - N )" are series
   parts: skip them (standalone Shorts only). Check past titles for near-copies of the same joke before picking.
2. **Captions:** `python -X utf8 $S/get_sources.py captions <cand_dir> <id> <id> ...` (waits between ids so YouTube
   doesn't answer HTTP 429, skips ids already fetched, lists ids with no Hindi captions; can take ~1–2 min per id).
   `python $S/vttdump.py <cand_dir>` prints them. Read, and drop unusable ones (see rules). Add every id you looked at,
   used or skipped, to `source_pool/used_ids.txt`, and the reason for each skip to `source_pool/skipped.md`.
3. **Audio:** `python -X utf8 $S/get_sources.py audio <cand_dir> <n>:<slug>:<id> ...` creates
   `$EP/ep<n>_<slug>_<id>/source/`, downloads the audio, copies the vtt, runs the factory's `prep_episode_audio.py`
   (writes `audio/audio_env.json` with `duration`) and prints the length. It refuses a number already taken by another
   folder. Don't write shell `while read` loops around yt-dlp: it eats the loop's input (garbled two folder names once).
   `python $S/dedupe.py <epDirs>` prints clean timed transcripts.
4. **Spec:** write `specs/batch<K>_specs.json` (copy the shape of the last batch). Per episode: `dir, n, slug, banner,
   base, scene, cast{id:[name, role, badge, color, look]}, captions[[s,e,speaker,text]], stickers, acts[{t, who[[id,
   mood, speakMood, gesture, speakGesture]], z?, p?, shake?, speedlines?, hearts?, stk?}], thumb{lines[3], badge,
   actors}, title (≤100, contains EP-N), desc, tags`. Acts cover 0 → duration with no gaps, ≤ 3 actors, captions
   never overlap, last caption speaker `outro`. Optional `sfx: [[kind, t, length_s?, gain_db?]]` adds story sounds on
   top of the automatic ones (kinds = `add_sfx.py` `FILES`, e.g. `phone` for a call, `trombone` for a let-down,
   `gasp`, `slide_up`/`slide_down`); `build_plan.py` writes them to `storyboard/sfx_extra.json`, `validate.py` checks
   them. Don't stack one on an automatic cue at the same moment (shake → scratch, speedlines → boing). Actors in 1- and
   2-person acts are drawn larger automatically (`ACTOR_SCALE` in `build_plan.py`); 3-person acts keep the old size. An act
   may set `"bg": "<scene path>"` to change place mid-story (e.g. lane → home); use it in long (40 s+) episodes so they
   don't sit on one background. `validate.py` checks the scene files exist. Festival sounds: `fireworks` (bed, keep it
   around −27 dB), `cracker` (single bang). No flag emojis (🇮🇳) in on-screen text: the renderer draws them as letters ("IN"); they are fine in title/desc. Moods/gestures allowed: see `scripts/validate.py`.
5. `python $S/validate.py batch<K>_specs.json` must print OK for all 7, then `python $S/build_plan.py specs/batch<K>_specs.json`.
   Besides cast/moods/gaps it checks that the outro caption starts exactly where the last act starts (the sting fires
   there) and that each sticker stays inside its act.
6. **Render** (background, ~1 min each): `powershell -File $S/render_checked.ps1 -Dirs <dir1>,<dir2>,...`. It re-renders
   up to 3× if a video comes out shorter than the audio. Every line must say `OK`.
   On a busy machine it waits as long as frames keep coming and stops only after 180 s with no progress, with
   "stopped sending frames" / "overlay page stopped": re-run just those episodes (ideally when fewer renders run).
7. **Sound effects:** `python $S/add_sfx.py $EP/<dir> ...` (real CC0 comedy recordings in `assets/sfx/` plus whooshes from `skills/rangmanch/assets`; never synthesised; clean copies kept in
   `verify/nosfx/`, so reruns never stack). A missing sound file is downloaded again automatically (`scripts/fetch_sfx.py`: opens the source page in
   the `CREDITS.txt` beside it, refuses it unless the page still shows CC0, converts to OGG). `python $S/fetch_sfx.py --check`
   lists missing files without downloading. New sounds: add a CC0 file plus its `CREDITS.txt` row and a key in `add_sfx.py` `FILES`.
   Automatic on top of the cues: the voice is levelled toward a −16 dB mean (prints `voice ±x dB`); a quiet place bed
   runs under each stretch of acts on one background — `amb_indoor` (room, office, clinic…), `amb_crowd` (bus stand,
   chowk/tea stall, shaadi, thana, market) or `amb_outdoor` (everything else), looped, ~26 dB under the voice; the
   outro laugh alternates `laugh_crowd2` (even episode numbers) and `laugh_crowd` (odd).
8. **Look at it:** `python $S/sheets.py 28 --n 193-199` (or explicit folders) → open `_sheets/thumbs28.jpg` and `_sheets/qa28.jpg`. Fix
   anything wrong (cut-off text, wrong character, empty frame) before going on.
9. **Schedule script:** `python $S/sched.py batch<K>_specs.json <first date>` (date = tracker's "Next batch starts").
   Writes `tools/schedule_epA_to_epB.ps1` + rows in `tools/PENDING_UPLOADS.md`. **Uploads nothing.**
10. **Improve every batch (owner's rule, not optional).** Learn from this batch and make it better than the last, in
    each of these three areas where you can, at least one per batch:
    - **Video:** what the frames show (tiny figures, cut-off or long captions, dull silent stretches, wrong gesture,
      same zoom every act, empty frame).
    - **Generation / process:** a script that failed quietly, a step done by hand that a script could do, a check that
      would have caught a mistake, faster picking of sources.
    - **Sound:** a missing or wrong effect, effects too loud or stacked, a moment that needs a real sound. New sounds
      are real CC0 recordings downloaded with credits (never synthesised).
    Make it in the scripts/specs/this file, and add a dated entry to [`IMPROVEMENTS.md`](IMPROVEMENTS.md) under
    Video / Generation / Sound saying what changed and why. Read that file (and its "Ideas not done yet") before each
    batch so fixes stick, and pick the next improvement from there.
11. `python -I -X utf8 $S/comedy_tracker.py`, then `python -I -X utf8 skills/project-tracker/scripts/tracker_status.py --check`.

## Upload (only with the owner's OK for that batch)

YouTube allows about 6 uploads a day per project; quota resets 13:30 IST. Run the scripts in the order of the
tracker's "Upload queue" (`powershell -File <pack>/tools/schedule_epA_to_epB.ps1`). Each first lists the channel's
publications and skips tags already there, and stops on the first error, so re-running is safe. After a success,
add the episode with its `youtube_video_id` and `scheduled_ist` to `<pack>/channel_manifest.json`, remove its row
from `PENDING_UPLOADS.md`, and regenerate the tracker.
