# Improvements log: viral 2D comedy

Owner's rule: every batch must improve something in how the videos are made. Read this before a batch; add a dated
line after it (newest first). Say what changed, where, and why.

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

- Remix EP-73–199 with the clean-punchline rule (`add_sfx.py` mixes from `verify/nosfx/`, so it is safe to rerun).
- Loud sources (EP-204 mean −4.8 dB) lose ~1.7 dB to the limiter: normalise the voice track before mixing.
- Bigger figures in 3-person acts would need wider slots or a two-row layout.
- A classroom background scene for teacher/student clips (now the courtyard stands in), and a shop/market scene.
- A colour-covered look for a character after Holi (the cast look can't change mid-episode yet).
- `fireworks_bed.ogg` is 30 s; a looping option in `add_sfx.py` would let it run under a whole long episode.
- Re-render EP-73–213 with the new motion (renders are local and not uploaded yet, so this is possible).
- The outro meme act is never drawn: the last story act overlaps its start and `find()` picks the story act.
