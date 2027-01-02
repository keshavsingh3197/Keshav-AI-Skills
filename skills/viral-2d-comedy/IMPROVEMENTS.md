# Improvements log: viral 2D comedy

Owner's rule: every batch must improve something in how the videos are made. Read this before a batch; add a dated
line after it (newest first). Say what changed, where, and why.

## 2027-01-02 (Smooth-2.5D renderer & thumbnail upgrade)

Video (2.5D depth, lighting & motion)
- **Upgraded `renderer/render_viral_episode.py` from flat 2D to Smooth-2.5D** (100% backwards-compatible with every
  existing `episode_plan.json` and spec, zero extra assets, ₹0 API cost):
  - **Pre-cached background Depth-of-Field (DoF):** each scene blurs once at startup into an offscreen half-res canvas
    (`blur(4.5px)`), blended smoothly per frame (stronger on close-up zooms, shakes, and speedlines) for zero-overhead
    foreground/background separation.
  - **Multi-plane 2.5D camera parallax:** background plane pans/zooms at `0.72×`, stage plane moves in the same
    direction at `1.0×` (pivoted on the floor line so feet never touch the caption box), and 16 soft foreground air
    motes drift at `1.35×`.
  - **Speaker foreground depth focus & Z-ordering:** all visible actors sort back-to-front by `floorY`; the active
    speaker smoothly eases forward (`+12 px` depth, `+4.2%` scale, subtle warm rim-aura) while listeners recede slightly.
  - **Two-layer feathered floor shadows:** replaced the single flat dark oval with a wide directional cast shadow +
    tight ambient-occlusion shoe contact shadow that narrows as characters bounce or walk.
  - **Lively cartoon physics:** RMS speech squash-and-stretch + bounce, laugh bounce, shock quiver, and walking step
    bob + subtle forward lean so walks don't skate horizontally.
  - **Scene-aware atmospheric lighting:** outdoor golden upper-left sunlight wash, indoor warm overhead lamp glow,
    festive shaadi tint, subtle bottom floor gradient for caption contrast, and dynamic dramatic edge vignette.
  - **2.5D 16:9 Thumbnails:** blurred DoF background (`blur(3px)`), warm rim-glow behind actors, and character drop
    shadows so foreground cast pops cleanly off the backdrop.
- **Verified on `EP-83`** (`ep83_kisse_byah_8YlHt21pJc0`, 69.4 s, try 1 OK + CC0 SFX remix) with side-by-side
  before/after inspection of thumbnail and 16-frame QA sheet: cleaner depth pop, zero clipping or overlap.

## 2027-01-01 (EP-268 + EP-73 to EP-82 YouTube schedule)

Generation
- **`scripts/dedupe.py` now resolves bare episode folder names.** Passing `ep268_rapper_damad_knM3mEleplA` (as
  `SKILL.md` suggests) used to fail with `FileNotFoundError` unless you passed the full path. It now falls back to
  `paths.EPISODES/<dir>` just like `validate.py` resolves bare spec names.

Video / Sound
- **EP-268 (*Rapper Boyfriend Mila Desi Papa Se!*, 72.5 s)** uses a Courtyard → Desi Room mid-story scene cut with
  automatic outdoor → indoor ambience transition, 4 walk footsteps, and story cues (`slide_up`, `gasp`, `slide_down`).
- **EP-73 to EP-82 (10 episodes)** uploaded and natively scheduled on `KESHAV ANIM FF` (`2027-03-12` → `2027-03-21
  19:00 IST`) with the upgraded CC0 comedy audio mix.

## 2027-01-01 (Audio upgrade EP-73 to EP-220 + source pool refresh)

Sound
- **Upgraded all 148 earlier local episodes (EP-73 to EP-220) to the latest CC0 comedy audio mix.** Remixed cleanly
  from untouched `verify/nosfx/` copies (`148/148 OK`, verified exact HD duration match against `nosfx`, 0 failures).
  Every single queued upload (EP-73 to EP-267, 195 episodes) now has real CC0 comedy SFX (replacing the old devotional
  gong/whoosh mix on EP-73–192), the clean-punchline rule, voice levelling toward −16 dB, place ambience beds
  (`amb_outdoor` / `amb_indoor` / `amb_crowd`), and alternating audience laughs (`laugh_crowd` / `laugh_crowd2`).

Generation
- **Refreshed `source_pool/all_shorts.txt` (746 → 750) and `rem_dur.txt`** with 4 newly posted standalone Shorts from
  `@MrNaveenComedian` (`0E3NfB5nAFs` 97 s, `1Dx0nk3qF1w` 81 s, `n4CRf-7LERM` 164 s, `knM3mEleplA` 72 s).

## 2027-01-01 (EP-263 to EP-267, Holi batch)

Generation
- **Two more spec checks in `scripts/validate.py`.** (1) The outro caption must start exactly where the last act
  starts, because `add_sfx.py` fires the ba-dum + laugh at that act's start. (2) Every sticker must sit inside its own
  act's time. The first check caught a real bug in already-rendered EP-222: the last act began 1.8 s before the
  punchline caption, so the sting landed on "सुनो तो सही!". EP-222 was split into a plea act + outro act and re-rendered.
- The source pool is now used up: this batch has 5 episodes, not 8 (see HANDOFF). The run made 47 of the 50 asked.

## 2027-01-01 (EP-256 to EP-262)

Sound
- **A second real audience laugh.** New CC0 `laugh_crowd2.ogg` (craigsmith, "Radio Show Audience Laughter", 6.3 s cut
  from 0:04.8, matched to the first laugh's loudness). `add_sfx.py` uses it on even episode numbers and the old laugh
  on odd ones, so back-to-back Shorts no longer end on the identical laugh.

## 2027-01-01 (EP-249 to EP-255)

Generation
- **Renders no longer come out short on a busy machine.** `render_viral_episode.py` had fixed time caps: 45 s for the
  page that draws caption cards and the thumbnail, and 360 s for each of the 4 frame workers. With other sessions
  using the CPU, EP-221/225/226 failed every try ("thumbnail not found"), and long EP-221 came out 69.6 of 92.8 s on
  every try because unfinished chunks were joined anyway. Both waits are now progress-based: keep waiting while
  overlays or frames are still arriving, stop only after 180 s with no progress, and then fail with a clear message
  (closing the encoders) instead of writing a short video.

## 2027-01-01 (EP-242 to EP-248)

Sound
- **Crowd murmur for busy places.** New CC0 `amb_crowd.ogg` (Martin.Sadoux, "India outdoor crowd", recorded near a
  temple in Kolhapur). `add_sfx.py` puts it under bus stand, tea stall/chowk, shaadi pandal, thana, market and station
  scenes (`CROWD` list) instead of the quiet village-pond bed; it loops like the other beds and sits 1.5 dB lower
  because it is speech-like.

## 2027-01-01 (EP-235 to EP-241)

Video
- **Two-person acts are centred.** `SLOTS2` in `build_plan.py` was 380/740 (midpoint 560, 20 px right of the 1080 px
  centre). Now 350/730: centred, and 380 px apart, so two characters don't crowd each other.

## 2026-12-31 (EP-228 to EP-234)

Video
- **Bigger, centred 3-person acts.** `SLOTS3` was 300/620/920, which left the right edge empty; now 215/540/865
  (centred, 325 px apart), and 3-person figures scale ×1.06 (was 1.0) via `ACTOR_SCALE`.

## 2026-12-31 (EP-221 to EP-227)

Sound
- **Voice levelling.** `add_sfx.py` measures each episode's voice (ffmpeg volumedetect) and applies gain toward a
  -16 dB mean, clamped to −8…+6 dB and limited so peaks stay under −1 dB. Loud sources no longer get squashed by the
  limiter, and quiet ones no longer sink under the effects. It prints "voice ±x dB" per episode.
- **Place ambience.** New CC0 beds `amb_outdoor.ogg` (Garuda1982, village pond with birds) and `amb_indoor.ogg`
  (richwise, empty room tone). One bed runs under each stretch of acts on the same background (indoor by scene name),
  about 26 dB under the voice, with a 0.4 s fade in; not used when the story already has fireworks.
- **Looping beds.** The 30 s beds (and `fireworks_bed.ogg`) loop with `aloop`, so they cover episodes of any length.

Generation
- `get_sources.py` strips its arguments: an id list with Windows line endings had failed every fetch with "bad id".
- `build_plan.py` now explains that the outro act is a timing marker that is never drawn (the meme picture is
  realistic art that clashes with the toons, so it stays hidden on purpose).

## 2026-12-31 (EP-214 to EP-220)

Owner's request: characters must not vanish and pop back between acts; they should move smoothly and act out what
the plan says.

Video (character animation)
- **No more popping between acts.** In `renderer/render_viral_episode.py`, when the next act is on the same
  background (and neither is the outro): actors who stay glide from where they stood to their new spot (walking
  with a stride and facing the way they move if it is more than 60 px); actors who leave walk out to the nearer
  edge; new actors walk in from the nearer edge. Before, every act cut straight to a new layout.
- **Gesture blending.** Arms ease from the previous gesture over 0.25 s instead of snapping.
- **Breathing.** Standing actors scale by about 1% on a slow cycle so nobody looks frozen.
- **Listeners face the speaker,** with the turn smoothed over about 0.3 s so heads don't flick.
- First used in this batch: EP-215 (papa walks in), EP-216 (Bhola walks in behind Naveen for the reveal),
  EP-219 (the friend walks in), EP-214 (Golu leaves before Pinki's answer).

Generation
- **The renderer is now part of the skill.** `renderer/render_viral_episode.py` and `renderer/prep_episode_audio.py`
  were copied from an untracked AnimStudio folder into the skill, so changes like the above are versioned.
  `paths.FACTORY` points there; the esbuild entry is generated at runtime in the temp folder.

Sound
- **Footsteps.** New CC0 `footsteps.ogg` (JohnsonBrandEditing on Freesound, see CREDITS). `add_sfx.py` adds a short,
  quiet (-21 dB) step cue when an actor walks in, walks out or crosses the stage between acts. It is left out at the
  punchline so the joke lands clean.

## 2026-12-31 (EP-207 to EP-213)

Video
- **Scene changes inside an episode.** Spec acts may set `"bg": "<scene path>"`; `build_plan.py` adds it to the
  plan's scenes (the renderer already loads every scene listed) and `validate.py` checks the file exists. First uses:
  EP-209 cuts from the lane (Holi colour) to home (papa doesn't recognise him), EP-210 from tau's lane to the family
  room. Needed now that the batch uses long clips (38–85 s) that would otherwise sit on one background.
- **Longer stories, more beats.** First batch built from the 27–90 s pool that `measure_pool.py` found: EP-207 is
  85 s with 9 acts and 7 stickers, so a sticker or act change lands every 5–12 s.

Generation / process
- **`scripts/get_sources.py` replaces the hand-written caption and audio loops.** A shell `while read` loop around
  yt-dlp let yt-dlp swallow the loop's input and created two folders with garbled names (`ep8_…`, `epdiwali_…`,
  deleted and redone). The script closes stdin for every child, resumes caption downloads, refuses an episode number
  already used by another folder or an id already in `used_ids.txt`, and prints each duration.
- **Validator checks the main scene and act scenes exist** (a typo used to surface only as a render error).
- **Render failures say why.** `render_checked.ps1` threw away the renderer's output, so EP-208/209 failed 3× with
  only "no HD video". It now keeps `verify/render_log_try<N>.txt`, prints the error line, and waits 20 s before a retry.
  Cause this time: headless Chrome competing with other renders on the computer (37 Chrome processes); both rendered
  on a later try.
- **A re-render is no longer undone by the next mix.** `add_sfx.py` always mixed from its first clean copy in
  `verify/nosfx/`, so re-rendering an already-mixed episode and mixing again silently put the old picture back. A video
  newer than the last mix (`verify/sfx_cues.json`) now replaces the clean copy.

Sound
- **Festival sounds downloaded:** `cracker_bang.ogg` (grobbd, "firecracker") and `fireworks_bed.ogg` (felix.blume,
  real New Year fireworks and crackers), both CC0 on Freesound, fetched by `fetch_sfx.py` from their `CREDITS.txt` rows.
  Used as a quiet bed under the Diwali openings (EP-207, 210) and on the rocket/chakri purchases.

## 2026-12-31 (EP-200 to EP-206)

Video
- **Bigger characters in 1- and 2-person acts.** The EP-193–199 QA sheets showed small figures standing under a lot of
  empty sky. `build_plan.py` now scales actors by `ACTOR_SCALE` (solo ×1.18, two ×1.12); 3-person acts keep the old
  size because their slots would overlap. Checked on frames: feet and heads clear the caption box and the banner.
- **Long silent intros split into two acts** with opposite pans (EP-200's 9 s of music) instead of one still shot.

Generation / process
- **Source lengths measured in one pass.** New `scripts/measure_pool.py` measures every unused clip missing from
  `rem_dur.txt` in throttled, resumable chunks (189 of 190 measured). Finding: 144 unused clips are "( part - N )"
  series parts, which the format skips (SKILL.md step 1 now says so), but 22 standalone clips are 27–90 s: longer
  stories for the next batches.
- **Near-copy check before picking**: grep past spec titles for the topic. Caught EQASwpsM6uI (grain for ice cream),
  a near-copy of EP-86.

Sound
- **Story sounds from the spec.** New optional spec field `sfx: [[kind, t, length?, gain?]]` (phone ring on a call,
  sad trombone on a let-down, gasp, slide whistles), written to `storyboard/sfx_extra.json` by `build_plan.py` and
  checked by `validate.py`. This finally uses the downloaded phone/trombone/gasp/slide sounds (old "idea not done").
- **Clean punchline.** The last story act starts together with the outro, so every episode stacked whoosh + ba-dum-tss
  + boing + laugh within 0.5 s. `add_sfx.py` now gives the punchline only ba-dum-tss + laugh, and cuts story sounds
  off before it (EP-200's trombone ran into the sting).

## 2026-12-31 (EP-193 to EP-199)

- **Real comedy sounds instead of cinematic ones** (owner: the sounds felt odd). The mix used the devotional film set
  (gong at every outro, whooshes on stickers). Downloaded 11 real CC0 recordings from Freesound into `assets/sfx/`
  (boing, slap, sitcom laugh, ba-dum-tss, record scratch, pop, slide whistles, sad trombone, crowd gasp, phone ring),
  credited in `assets/sfx/CREDITS.txt`. New mapping in `add_sfx.py`: outro = ba-dum-tss + short audience laugh,
  sticker = pop, shock shake = record scratch, slap gesture = real slap, speedlines = boing, act cuts = softer whoosh.
  Rule: never synthesise sounds; real recordings only. Mean loudness changed < 1 dB, so dialogue stays on top.
- **Render check failed closed.** `render_checked.ps1 -Dirs a,b,c` run through `powershell -File` received the whole
  list as one folder name, and then printed `OK … 0 s` because both lengths were 0. It now splits on commas and prints
  `FAIL` when the audio length or the HD video is missing.
- **Sound effects never "succeed" on nothing.** `add_sfx.py` printed cue counts for episodes with no video. It now
  prints `FAIL` and exits 1 when `render/` has no video.
- **Missing sound effects download themselves.** New `scripts/fetch_sfx.py`: reads `CREDITS.txt` in the sound folders,
  opens the Freesound page, refuses unless it still shows CC0, downloads the HQ preview from cdn.freesound.org only, and
  converts it to OGG on the same drive. `add_sfx.py` runs it automatically when a file is missing.
- **Contact sheets by episode number.** `sheets.py 28 --n 193-199` (or explicit folders) replaces the brace glob that
  failed and the inline PIL script used instead; it fails when it finds no images.
- **Silent stretches in thin clips** (10–14 s without speech in EP-193, 195, 199) were filled with an act change plus a
  sticker that carries the story, instead of one long still act.

## Earlier (from batch notes)

- No flag emojis in on-screen text: the renderer draws 🇮🇳 as "IN" (found on EP-180).
- `used_ids.txt` holds every id looked at, used or skipped; reasons go in `source_pool/skipped.md`.

## Ideas not done yet

- Optional video re-render of still-local EP-84–268 with the new Smooth-2.5D renderer (EP-83 is already upgraded and
  verified in 2.5D; all queued episodes already have the upgraded CC0 comedy audio mix).
- A classroom background scene for teacher/student clips (now the courtyard or chowk stands in), and a shop/market scene.
- A colour-covered look for a character after Holi (the cast look can't change mid-episode yet).
- A phone-call look: an off-screen caller's voice could get a light telephone EQ (needs a per-act flag in the spec).
- New sources: all 750 Shorts in `all_shorts.txt` have been checked (603 used/skipped, 145 series parts); new uploads
  from `@MrNaveenComedian` are needed before EP-269+.
