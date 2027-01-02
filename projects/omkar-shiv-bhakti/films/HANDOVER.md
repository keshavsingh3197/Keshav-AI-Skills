# Bhakti Katha series — handover (read this first in a new session or account)

Everything is in this films folder (called `<films>` below; any folder works). Nothing depends on a Claude
conversation or login: a new session, or a different Claude account, continues from these files.
A copy of the shareable part (tools, scripts, granth notes, plans, series, tracker) is kept in the public
Keshav-AI-Skills repo under `projects/omkar-shiv-bhakti/films/` — see "Copy to the repo" below.

**Current status of every film: [TRACKER.md](TRACKER.md)** (rebuilt by `_tools/track.py`; it shows
video, audio, voice, board, QA, YouTube and the next step for each film).

Skill used: **`rangmanch`** (Keshav-AI-Skills, `skills/rangmanch`: engine `render.mjs`, `check_plan.py`,
`sfx_cues.py`, `qa_score.py`, `voice_gemini.py`, `make_cards.py`). Tracking: the **`project-tracker`** skill.

## What this is
- Devotional katha films (Rangmanch shadow-puppet style), Hindi, for **OMKAR SHIV Bhakti**
  (@omkarshivbhakti, channel `UChEkPFnexqQTL0aPqcmwlMw`), one a day at **07:00 IST** from 2027-01-01.
  Order and dates: `series.json`. Films 12 onward have granth notes with *(verify)* items to re-check.
- Katha only, from the granth (each film has `granth_check.md`); never called "mythology"; Hindi.
- Voice: Gemini TTS `gemini-3.8-flash-lite-tts`, voice **Orus** (owner approved). Music: Mixkit
  "Indian Meditations" (Ahjay Stelino), credited in every description; the file is `govardhan/music/` (download it
  again from mixkit.co on a new computer — it is not in the repo).
- Format: 16:9 when the final film (voice + 2.4 s curtain) is over 2 minutes, else 9:16.
- End curtain call-to-action: @omkarshivbhakti only (never another channel's handle).

## Per-computer settings: `paths.local.json` (never committed, never shared)
```json
{ "rangmanch": "<path to Keshav-AI-Skills>/skills/rangmanch",
  "youtube_cli": "<path to Keshav-AnimStudio-AI>/backend/AnimStudio.YouTubeCli/AnimStudio.YouTubeCli.csproj",
  "animstudio_user": "<AnimStudio user id, only for reconnecting YouTube>" }
```
Or set `RANGMANCH_SKILL` / `ANIMSTUDIO_YOUTUBE_CLI`. When the films folder sits inside the Keshav-AI-Skills checkout,
the skill is found by itself. The Gemini key is read from the `GEMINI_API_KEY` environment variable only.
Needs: Python 3, Node (for the engine), ffmpeg, .NET 10 (YouTube CLI).

## How a film is made (one folder per film: `<films>/<slug>`)
| Step | Command (`python -I -X utf8 _tools/katha.py <step> <slug>`, run in `<films>`) | Makes |
|---|---|---|
| script | written by hand (see `_tools/new_batch3.py`) | `script.txt`, `granth_check.md`, `make_plan.py` |
| voice | `voice` | `voice/words.json`, `voice/voice.wav` (needs Gemini quota) |
| timing estimate | `python -I -X utf8 _tools/est_timing.py <slug>` | `voice/est_words.json` (used while no voice) |
| cards | `cards <slug> "<accent words>"` | `captions.json` (accent words are in `_tools/auto.py` ACCENT) |
| board | `board` | `plan.json`, `out/storyboard.jpg` (look at it; fix `make_plan.py`) |
| draft | `draft` | `drafts/<slug>_<fmt>_novoice.mp4` — picture + captions, **no audio**, + thumbnail |
| film | `film` | `<slug>_<fmt>.mp4` final with voice, music, sfx, mastered, QA scored (refuses estimated timing) |
| remaster | `remaster` | re-master + QA when only loudness failed |
| meta | `python -I -X utf8 _tools/make_meta.py` | `youtube_pack/schedule_meta.json` for every finished film |
| schedule | `powershell -ExecutionPolicy Bypass -File schedule_katha.ps1` | uploads + schedules every ready film not already on the channel |
| track | `python -I -X utf8 _tools/track.py --channel` | `TRACKER.md`, `_scheduled.json` |

A draft is never uploaded: the schedule script only picks up the final `<slug>_<fmt>.mp4` in the film folder.
Mastering target: −14.8…−13.4 LUFS, true peak ≤ −1.2 dBTP (QA accepts −15…−13 LUFS, TP ≤ −1.0).

## What runs by itself (restart these after a reboot, logout or new session)
```
cd <films>
python -I -X utf8 _tools/voice_queue.py > _voice_queue.log 2>&1      # voices _voice_queue.txt in order
python -I -X utf8 _tools/auto.py > _auto.out 2>&1                     # finishes + schedules each film once voiced
```
- `voice_queue.py` voices the slugs in `_voice_queue.txt`, skipping finished ones; while Google answers
  HTTP 429 (quota) it retries every 10 minutes. Log: `_voice_queue.log`.
- `auto.py` watches for each real voice, then: cards -> board on the real voice -> film -> remaster if needed
  -> meta -> schedule -> tracker. Log: `_auto.log`. A film it cannot finish is listed in `_auto_stopped.json`
  and under "Needs a person" in TRACKER.md; it never uploads a film that failed QA. To retry a stopped film, fix it,
  remove its entry from `_auto_stopped.json`, and the next pass picks it up.
- Both are safe to start again at any time: finished work is detected from the files and skipped.

## Things only the person can do
- **YouTube sign-in.** If scheduling says access expired, reconnect (opens Google sign-in; choose OMKAR SHIV Bhakti):
  `dotnet run --no-build --project <youtube_cli> -- connect --user <animstudio_user>` (both from `paths.local.json`),
  then run `schedule_katha.ps1`.
- **Gemini quota.** The voice limit is Google's (AI Studio rate limit on the API key), not AnimStudio's.
- YouTube upload quota resets 1:30 PM IST; just run `schedule_katha.ps1` again.
- Uploading/scheduling a new batch needs the owner's OK for that batch.

## Rules kept throughout
- No API keys, tokens, the AnimStudio user id or computer paths go into the public repo or chat.
- Storyboards are checked by eye before rendering (overlaps, figures on water, sizes in 16:9).
- A figure whose look changes between shots gets its own id automatically (`kplan.py`).

## Engine lessons (learned the hard way)
- `check_plan` fails a stretch over 7 s with no big action. Count: bless, bow, raise_arm, walk, throw, startle, fly,
  enter_fade, exit_fade, offer, pound. Do NOT count: pranam, nod, point, speak, kneel, sit_up. Add a late
  `{"t": 4.2, "do": "raise_arm"}` to fix one.
- Exactly one `slit` transition per film. Sfx kind `drum` is invalid. Since 2026-12-31 `fire_crackle`, `splash`, `water_flow`, `wind`,
  `birds_morning`, `cow_moo`, `damru` have real CC0 files (water/wind/birds/cow/damru are placed automatically).
- `lightning` needs `"at": [seconds]` (a list); a number crashes the render.
- No stagger/fall on deities, sages, Yama or vahanas.
- `pillar` (`x`, `at`) splits with light: used as Ahalya's stone. A small `mountain` piece does not render in front.
- `sheshnag5` facing left puts its hood about x+0.14; scale 1.35 makes a canopy.
- `ravan` with `rides:"rath"` does not draw the chariot; `katha_box` works only in 9:16.
- In 16:9 the title plate sits top-RIGHT on shot 1: keep figures clear of it.
- `fire` / `bonfire` are tiny unless given `"scale"` (~2). Flying figures need `y` ≈ 0.6 or the top is cut.
- `yuga_wheel`, `ayodhya`, `katha_box` stages are 9:16 only; `palace_gate` in 16:9 always shows night with a moon.
- Ravan `pose: "sitg"` renders as a broken lean: use standing + `kneel`. Shiva's `bless` swings the trishul across the frame:
  use his darshan pose to bless.
- Vishnu reclining on Shesha: `sheshnag5` x .46 facing left, y .86, scale .9, layer 0, with `vishnu` pose recline at y .7.
- `boy` is very small beside adults; use `man` for a youth. Ram/Lakshman bows cross neighbours: `held: "none"` when crowded.
- Plans can be written by helpers in parallel (one per 3-4 films); board each with `_tools/board_est.py <slug>` and
  look at every `out/storyboard.jpg` before drafting.
- Every name the engine knows: `_catalog.txt`.

## Granth fidelity (owner's rule, 2026-12-31)
- Every line comes from the granth with its place; no invented dialogue, no folk/TV additions; a story with only a
  temple tradition is dropped (Markandeya–Yama was, for Kirat–Arjun). Characters look as the granth says.
- `katha.py board` now runs `check_granth.py` and `check_canon.py` (rangmanch scripts) besides check_plan.
- The autopilot runs `check_granth.py --publish` before the final render: a film with any place still marked
  *(verify)* is listed in `_auto_stopped.json` ("granth not verified"). Re-read the place, fix the row (or the line),
  remove the entry, and the next pass finishes it.
- A wrong figure for a role (Brahma as a sage, a bull as a cow) FAILS once the engine has the true one; the role list
  is `references/granth_canon.json` in the skill. Each batch also improves the engine; see the skill's IMPROVEMENTS.md.
- **Full line-by-line audit done 2026-12-31 (films 12-61).** Every row of every granth_check.md was re-read against
  the online text (vedabase, valmikiramayan.net, sa.wikisource, sanskritdocuments Manas, Ganguli/Gutenberg + GRETIL,
  Pargiter, Shastri Shiva Purana). 106 lines in 43 films were rewritten from the text; each rewritten row's place cell
  says "Line rewritten 2026-12-31 ..." and what the old line had added. Folk scenes removed: Vidur's banana peels,
  Ganesh's broken pen/tusk, Nandi as Shiva's vahan, the Akshay Patra leaf, Shravan's kanwar, the Tandava Stotra in
  Ravan Kailash (lines 14-15 dropped; the film is now 18 lines), the वक्रतुण्ड verse in Ganesh Janm. Pre-audit files:
  `_backup_audit1/<slug>/`. All films pass `check_granth.py --publish`; none had a voice, so nothing was re-recorded.
- True figures (engine pack 5) are in every plan from film 10: brahma (on hamsa when arriving), narad (veena), indra
  (vajra; airavata when riding), kamdev, rati, balaram, yashoda, cow/calf, kirata_shiva, boar, shivling.
- `rides` stays on a figure id in later shots until a shot sets `rides=None`; `check_plan` now WARNs when a later shot
  inherits a mount silently.
- **Second independent pass 2026-12-31** (owner asked: "Bhasmasur story wrong"). Fresh readers re-checked every line
  for order, doer, place and invented quotes; the first audit had missed some (Vrikasur fled "north": SB 10.88 says to
  the ends of earth and sky; Rantidev gave the water before the vow; Kirat: Gandiva returned before Pashupata).
  Lines fixed in 23 films (vrikasur, jatayu, bal_hanuman, hanuman_ram_milan, rantidev, uddhav_gopi, putana_moksha,
  brahma_moh, dadhichi, nachiketa, prithu, kirat_arjun, vidur_bhoj, karn_kavach, nandi, shravan_kumar, valmiki_shloka,
  lav_kush, hanuman_samudra_langhan, lanka_dahan, ravan_kailash, ram_vanvas, krishna_janm); shots matched after.
  Pre-pass files: `_backup_audit2/<slug>/`. Published narasimha_prahlad (film 02) lines 15-16 ("evening", "end in the
  Lord's tejas") are not in SB 7.8.29 (doorway, thighs, nails): fixing it needs a re-voice and re-upload (owner's call).
- **Scene plan and re-plan, 2026-12-31 / 2027-01-01** (owner: "everything should be planned ... unique"). Every
  `make_plan.py` from film 10 starts with a places table (`f.place(key, name, sky, set, granth)`) and every shot says
  `place=`; `katha.py board` runs `check_scenes.py` (rangmanch scripts) too. Method: the skill's
  `references/scene_plan.md`. All 52 drafts were re-planned; sweep: 0 FAIL, no look-alike films; the warnings left
  are text-true. Engine pack 6 added place stages (vraj_gokul, yamuna_bank, ganga_ghat, swarga, yajna_shala,
  kedarnath, forest_deep, cave, kara_griha, rajmahal_inner), moods (calm/smile/laugh/angry/sad/fear; never fear on a
  deity), and actions sing/weep/pour/embrace/carry/give. Shiva's trishul was redrawn and is held in a fist.
- **Devotional naming and people (owner's rule).** Never "myth": engine files are `lib/bhakti1..6*.js`. Only people
  of the katha appear (`lib/bhakti6_people.js` dresses plain types in dhoti, pagdi, sari, jata, tilak; no caps,
  helmets, checks or green/teal robes). Scripts use Hindi words, not Urdu: 15 drafts fixed (backups
  `_backup_urdu/<slug>/`). Published film 02 (आज़माए) and film 03 (हज़ार) still have them; changing them needs a
  re-voice and re-upload (owner's call).
- **Accent words per film.** A new film may carry `<slug>/accent.txt` (one line: the caption accent words); the
  autopilot reads it when the slug is not in its ACCENT table, so new batches need no edit to auto.py.
- **2.5D Engine Upgrade (Pack 7), 2027-01-02.** `skills/rangmanch/engine/lib/bhakti7_depth25d.js` upgrades every
  existing and future film automatically from flat 2D into layered 2.5D (stage-safe multi-plane parallax, grounded
  two-layer floor shadows, inter-plane atmospheric mist & backdrop recession, volumetric light shafts, animated water
  shimmer, dynamic yajna/firelight bounce, divine darshan aura + rays, sculpted figure shading, and 1.35x foreground
  bokeh). Films 14 onward (`ajamil`+) inherit 2.5D automatically with zero `make_plan.py` changes (`plan.look.depth25d`
  defaults to `1.0`, set `false` for flat 2D). Also fixed `_tools/katha.py` `quota_wait()` so it never sends dummy
  `"ॐ"` API probes (which previously stole RPM/RPD quota) and added `KATHA_TTS_MODEL` / `KATHA_FAIL_ON_PERDAY` env
  overrides; films 10–13 (`kevat`, `gita_kurukshetra`, `vaman_bali`, `kaliya_daman`) are now scheduled through
  2027-01-13 (13 of 61 scheduled).
- **Batch 7 (films 62-111) in progress, 2027-01-01.** 50 new katha stories were started by helpers that stopped at
  the spend limit. Status of every slug (21 with a draft, 19 planned, 4 needing a pacing fix, 2 with script only,
  4 not started) is in `_next_batch7.txt`. None is in `series.json` or `_voice_queue.txt`: that needs the owner's OK.
  Cards for a film with no voice yet: run the skill's `make_cards.py --words <slug>/voice/est_words.json ...`
  (`katha.py cards` needs the real `voice/words.json`).

## Files
`series.json` (order, dates) · `TRACKER.md` (status) · `PENDING_UPLOADS.md` (local only: reconnect notes) ·
`_tools/` (paths.py, kplan.py, katha.py, est_timing.py, voice_queue.py, auto.py, make_meta.py, track.py,
export_repo.py, script writers) · `schedule_katha.ps1` · `_scheduled.json` (video ids) ·
`_auto_stopped.json` (films needing a person) · `_BRIEF.md` (script-writing brief) · `_catalog.txt`.

## Adding the next batch of films
1. Write `script.txt` + `granth_check.md` together (see `_tools/new_batch3.py`: each line carries its sense and granth
   place). Check `_catalog.txt` and existing folders so a story is not repeated (`samudra_manthan` already exists).
2. `python -I -X utf8 _tools/est_timing.py <slug>` -> estimated timing for planning.
3. Write `<slug>/make_plan.py` (copy a recent one). Rules: see "Engine lessons".
4. Put the caption accent words in `<slug>/accent.txt` (or `ACCENT` in `_tools/auto.py`), plan the places
   first (`f.place`, `place=`), then make cards and run `katha.py board <slug>`;
   look at `out/storyboard.jpg` and fix overlaps.
5. Add the film to `series.json` (next date, 07:00 +05:30), its metadata to `_tools/make_meta.py`, its slug to
   `_voice_queue.txt`.
6. `katha.py draft <slug>` for the picture-only draft. The autopilot re-reads `series.json` every pass, so it finishes
   and schedules the film once the voice exists.
7. Copy to the repo (below) and commit.

## Copy to the repo (keeps a signed-out or new account from losing anything)
```
python -I -X utf8 _tools/export_repo.py <Keshav-AI-Skills checkout>
```
It copies the tools, `series.json`, `schedule_katha.ps1`, `_BRIEF.md`, `_catalog.txt`, this file, `TRACKER.md` and
each film's `script.txt`, `granth_check.md`, `make_plan.py` into `projects/omkar-shiv-bhakti/films/`, refuses to copy
anything holding a computer path, the AnimStudio id or a key, and rebuilds the project tracker. Media (voice, mp4,
music) stays on the computer. Then commit and push in the repo.
