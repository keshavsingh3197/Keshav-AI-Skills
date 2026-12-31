# Improvements log: viral 2D comedy

Owner's rule: every batch must improve something in how the videos are made. Read this before a batch; add a dated
line after it (newest first). Say what changed, where, and why.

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
- A classroom background scene for teacher/student clips (now the courtyard stands in).
