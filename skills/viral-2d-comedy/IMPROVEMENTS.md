# Improvements log: viral 2D comedy

Owner's rule: every batch must improve something in how the videos are made. Read this before a batch; add a dated
line after it (newest first). Say what changed, where, and why.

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

- Measure the ~190 unmeasured source clips' lengths in one slow pass and store them in `rem_dur.txt`.
- Use `phone`, `slide_down`, `trombone`, `gasp` (downloaded, not yet automatic) via `storyboard/sfx_extra.json` or a spec field.
