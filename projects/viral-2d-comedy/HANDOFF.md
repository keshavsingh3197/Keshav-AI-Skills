# Hand-off: Viral 2D comedy shorts (KESHAV ANIM FF, 19:00 IST)

Read this first if you pick this series up on another computer, account or AI tool. Nothing important lives only in
a chat: live state is [`TRACKER.md`](TRACKER.md) / [`tracker.json`](tracker.json) and the site's `tracker.html`
dashboard (pick "Viral 2D comedy shorts"). How to make episodes: [`skills/viral-2d-comedy/SKILL.md`](../../skills/viral-2d-comedy/SKILL.md).

## What this is

- **Channel:** KESHAV ANIM FF (`UC9k7WYGuPndYSpmdTUWr7eA`, also called "Case of NM / NMFF"). Slots on this channel:
  12:30 POV safety, **19:00 this comedy**, 21:00 Raat Ki Kahaani (see [`../channels.json`](../channels.json)).
- **Source:** Shorts from the Naveen Comedy Club channel (@MrNaveenComedian). The owner has the creator's permission
  to use the audio. Each episode = that audio + a new 2D cartoon (Naveen is the raccoon) + Hindi captions.
- **Format:** 9:16, 1080×1920, 20–90 s, one per day at 19:00 IST, batches of 7, standalone Shorts (no series parts).
- **Where the files are:** `Keshav-AnimStudio-AI/storage/channel-packs/mrnaveen-2d/` (not in git: large media):
  `episodes/ep<N>_<slug>_<sourceId>/` (render, thumbnail, schedule_meta.json), `tools/schedule_*.ps1`,
  `tools/PENDING_UPLOADS.md`, `channel_manifest.json` (what is on YouTube), `_skipped/` (removed episodes).

## The owner's rules (keep them)

1. **Never recreate or duplicate an episode.** A source id in `source_pool/used_ids.txt` is never used again; the
   upload scripts also skip any EP tag already on the channel.
2. **No credit line in descriptions.** "🎙️ Original audio & story: Naveen Comedy Club (@MrNaveenComedian), used with
   permission." was removed from all descriptions on purpose. Don't add it back.
3. **Don't reject clips on taste, soften them instead:** no phone numbers, real names or surnames (swap for Bhola,
   Pinki...); slurs → mild words like "नालायक"; alcohol/theka → food (jalebi, pakode); violence against women → a
   harmless contest. Skip only what can't be softened: drugs, cigarettes/chillum, black market, guns, toilet humour,
   near-copies of an earlier episode, and clips too thin to make a story.
4. **Skip personal events and vlogs** (the creator's family function, chief-guest visits, etc.). If one slipped in,
   move it to `_skipped/` and renumber (done for the old EP-121/123).
5. **Sound effects on every episode, real recordings only.** Comedy sounds (boing, slap, audience laugh, ba-dum-tss,
   record scratch, pop, slide whistle, sad trombone, gasp, phone ring, firecracker, fireworks) are real CC0 Freesound recordings in
   `skills/viral-2d-comedy/assets/sfx/` (credited in its `CREDITS.txt`), plus whooshes from `skills/rangmanch/assets`.
   Never synthesise sounds (the owner finds them weird). A missing file is re-downloaded automatically by
   `scripts/fetch_sfx.py` after it confirms CC0 on the source page.
6. **Check thumbnails and QA frames** of every batch before writing its schedule script.
7. **Improve every batch: video, generation and sound.** Learn from each batch and make the next better: look for
   improvements in the video (frames), in how it is generated (scripts, checks, picking), and in the sound effects
   (real downloaded CC0 only). Log each with a date in
   [`skills/viral-2d-comedy/IMPROVEMENTS.md`](../../skills/viral-2d-comedy/IMPROVEMENTS.md). Read it before a batch.
8. **Upload quota is used up, so keep everything local and keep creating.** Upload later, only with the owner's OK for
   that batch. Commit only when asked; work on a branch.

## Where it stands

See `TRACKER.md` for live numbers. Last update 2026-12-31: EP-01–72 are on YouTube (to 2027-03-11); **EP-73–220 are
rendered, have sound effects, have schedule scripts, and wait for upload** (2027-03-12 → 2027-08-06). The next batch
is EP-221 from 2027-08-07. EP-214–220 are the first with the new motion (characters walk in/out and glide
between acts, footsteps sound); EP-73–213 could be re-rendered with it before upload. Source pool: 6 reserve clips listed in `skipped.md` (EP-214–220 came from the 18–22 s clips; of 30 checked, 19 were skipped and 4 kept as reserves) (see `source_pool/skipped.md`); `rem_dur.txt` now has
lengths for all unused clips (`scripts/measure_pool.py` fills any gap). Of 321 unused: 144 are "( part - N )" series
parts (skipped); of the standalone ones, **22 are 27–90 s: use those first** (e.g. B1MQm_ZBgYM 85 s, SXPXfRivWQQ 72 s,
sM9hisQE24k 61 s), then 39 of 20–26 s.

## Resume on a new computer

1. Python 3.11+ with `pillow`, `numpy`; ffmpeg on PATH; `yt-dlp`; Google Chrome (the renderer draws frames in headless Chrome) and `npm ci` in AnimStudio `frontend/` (it needs esbuild);
   .NET 10 SDK for uploads.
2. Check out `Keshav-AI-Skills` and `Keshav-AnimStudio-AI` side by side (e.g. `D:\GITHUB\`). Copy the channel pack
   folder `storage/channel-packs/mrnaveen-2d/` from the old computer (renders aren't in git). Other locations: set
   `COMEDY_PACK` / `COMEDY_ANIMSTUDIO` or `skills/viral-2d-comedy/scripts/comedy.local.json` (uncommitted).
3. For uploads, build `backend/AnimStudio.YouTubeCli` once and sign in to the channel's Google account through it; the
   OAuth token stays on that computer, never in git.
4. `python -I -X utf8 skills/viral-2d-comedy/scripts/comedy_tracker.py` — it must show the same counts as `TRACKER.md`.
5. Continue with the tracker's "Upload queue" (when the owner says upload) or "start next 7" (SKILL.md).
