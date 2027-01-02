# Hand-off: KESHAV ANIM FF (safety stories)

Read this first if you are picking this channel's work up on another computer, account or AI tool.
Live state: [`TRACKER.md`](TRACKER.md) / [`tracker.json`](tracker.json), or the site's `tracker.html` page.
**Day by day:** [`DAILY_RUN.md`](DAILY_RUN.md) lists what to check, schedule and render each day. No timers run;
after 13:30 IST run `python daily.py` in the studio folder (also in `skills/safety-kahaani/scripts/`).

## What this project is

- **Channel:** KESHAV ANIM FF on YouTube (the owner also calls it "Case of NM" / "NMFF"). The channel id is in
  `CHANNEL_PLAN.md`.
- **Made with:** the [`safety-kahaani`](../../skills/safety-kahaani/SKILL.md) skill (Python + PIL + ffmpeg; voices are
  Gemini TTS through AnimStudio's key pool; uploads through AnimStudio's YouTube CLI).

| Slot (IST) | Series | Format |
|---|---|---|
| 12:30 | POV Safety shorts (EP-xx) | 9:16, 60–80 s |
| 19:00 | Viral 2D comedy (EP-xx), tracked in [`../viral-2d-comedy`](../viral-2d-comedy/HANDOFF.md) | 9:16 short |
| 21:00 | Raat Ki Kahaani (RK-xx) | 16:9, 2–5 min family safety story |

## The owner's rules (keep them)

1. **Characters speak the story.** Narrator only asks the two "aap kya karte?" questions and reads the lesson at the end.
2. **Every story is a new concept** and the feel varies (thriller, emotion, suspense, drama, light comedy). Run
   `python storyboard.py --topics` before inventing one; `storyboard.py` refuses a repeat (same main topic, or two
   shared specific tags). `--allow-similar` only when the owner asks for a sequel.
3. **Real sound only.** Recorded effects from `scripts/sfx/<kind>/` or the CC0 files bundled in this repo (Rangmanch
   and comedy skills). Never synthesized whooshes or thuds ("dhoos dhoos" / "fus fus" was rejected). **If a kind a story
   needs is empty, download it** with `python fetch_sfx.py` (Wikimedia Commons; public domain / CC0 first, CC BY with
   the credit in `sfx/CREDITS.md` and the video description). Listen before using. Nothing suitable = it stays silent.
4. **Scenes must match:** day scenes show a day window and no night clock. Poses read naturally (no "hands up").
5. **Storyboard and frame check before every render**, then look at `qa_sheet.png` and `thumb.jpg`.
6. **Nothing is uploaded or scheduled without the owner's OK** for that batch.
7. Safety advice must be correct and current (helplines: 112, 108, 101, 1930 cyber, 1912 electricity, 1906 LPG).
8. **Length up to about 10 min, never boring.** Long stories need something new every 20-30 s (place, person, reveal,
   camera) and a choice after each big turn. `storyboard.py --check` flags slow stretches.
9. **Improve every area, every batch, by default** (even if the request doesn't mention it): characters, visual style, sound, story/script, and screens/thumbnail. At least
   one improvement in each (start from the latest `qa_sheet.png`), fix the cause in the scripts or assets, and log it in
   [`skills/safety-kahaani/references/improvements.md`](../../skills/safety-kahaani/references/improvements.md).

## Resume on a new computer

1. Install Python 3.11+ (`pillow`, `numpy`), ffmpeg on PATH, .NET 10 SDK.
2. Check out `Keshav-AnimStudio-AI` beside this repo and set its Mongo connection with `dotnet user-secrets` (ask the
   owner; never commit it). Voices use the Gemini keys stored in AnimStudio's admin settings, not a file here.
3. Copy `skills/safety-kahaani/scripts/` to a working folder, and `kahaani.local.example.json` to
   `kahaani.local.json` with this computer's paths and the AnimStudio owner id (local only, never committed).
4. Build the CLI once: `dotnet build <AnimStudio.YouTubeCli csproj>`.
5. Open `TRACKER.md` → "Still to finish" and do each row's `next` step.

## Daily limits (they shape the queue)

- **Gemini lite TTS:** about 60–70 voice lines a day (`POV_TTS_MODEL=gemini-3.8-flash-lite-tts`, `POV_TTS_LIMIT=400`).
  One long story is 15–47 lines, so plan about two stories a day. Finished lines are cached, so re-running a render
  after a quota failure only asks for the missing lines.
- **YouTube uploads:** about 6 a day through the CLI.
- Both reset at **13:30 IST** (midnight Pacific).
- **Timers:** on the owner's Windows/Git Bash, `TZ=Asia/Kolkata date -d ...` is ignored (read as UTC). Schedule timed
  jobs in UTC: 13:36 IST = `date -u -d "YYYY-MM-DD 08:06"`. Timed jobs only run while that computer and app are on.
  If they were missed, the tracker still shows the item as not done, so just run its `next` step.

## Commands (from the working folder)

```bash
python -u longform.py <slug> --stills          # layout stills, no voices
python -u longform.py <slug>                   # voices + full render -> out/<slug>/
dotnet run --no-build --project <cli csproj> -- schedule --channel <channel id> \
  --video out/<slug>/video.mp4 --thumb out/<slug>/thumb.jpg --meta out/<slug>/schedule_meta.json \
  --publish-at 2027-01-15T21:00:00+05:30 > out/<slug>/schedule_result.txt
python tracker.py --out <Keshav-AI-Skills>/projects/keshav-anim-ff
python daily.py [--render 2]                   # today's checks / schedule commands / next renders
python storyboard.py --topics                  # every story's concept (read before a new idea)
python storyboard.py --check [slug]            # script-craft warnings (hook, narrator mid-story, long speech)
python storyboard.py <slug> --queue YYYY-MM-DD # storyboard + uniqueness check + add to the 21:00 queue
python fetch_sfx.py [--dry-run] [--kind horn]  # fill empty sound folders (Commons, credits kept)
```

After every render or upload: run `tracker.py`, copy any changed `stories.py` / storyboards into
`skills/safety-kahaani/`, commit and push.

## Adding the next story

1. Read `python storyboard.py --topics` and pick a concept that is not there (new hazard, place and people).
2. Write the scenes in `stories.py` (copy the shape of the last story; helpers `ghar`, `close`, `call`, `room`,
   `rasoi`, `parked`, `khaana`, `gali_paani`...). Backgrounds and props: `skills/safety-kahaani/references/scene_reference.md`.
3. `python -u longform.py <slug> --stills` and look at every still (captions are drawn on them too).
4. `python storyboard.py <slug> --queue <next free date>` (stops if the concept repeats), then add a row to
   `DAILY_RUN.md`, run `tracker.py`, copy changed files into the skill, commit and push.
5. If the story uses a sound kind with no file, run `python fetch_sfx.py --kind <kind>`.

## Where things stand (2 Jan 2027)

- RK-01..07, RK-10, RK-11 scheduled (2–8 Jan, 11–12 Jan 2027) and all 17 POV Safety shorts EP-01..17 scheduled
  (1–17 Jan 2027, including EP-11 `dx7pahrJN60` on 11 Jan).
- 1 Jan (evening): QA-checked and scheduled RK-05 (`4V4HDs2Xbqw`), RK-06 (`fTNCHzKKDwc`), RK-07 (`p8lfJ6PLHiE`),
  EP-11 (`dx7pahrJN60`), RK-10 (`a75wfXZJ31k`), and RK-11 (`xlemOVyZSck`) — full 6-upload daily YouTube quota used.
  Before scheduling RK-10, fixed two bugs in `stories.py` (spoken helpline "एक सौ उन्नीस तीस" → "उन्नीस तीस" for 1930
  in 3 lines, and `bg="flat-day"` → `flat-midnight` + `tint=NIGHT` on the `RAAT 9:00` scenes), re-rendered, and
  verified audio + QA sheet.
- 2 Jan: Filled all 8 remaining empty sound folders (`brakes`, `crash`, `traffic`, `night`, `lift_ding`, `lift_hum`
  via Freesound CC0 1.0 fallback added to `fetch_sfx.py`, plus `crowd` and `office` mapped to bundled CC0 comedy SFX)
  and ear-checked every new file — **all 25/25 sound kinds now have real recordings (0 empty)**; added `bg_amb()`
  keyword ambient defaults for `assets_more` backgrounds and `room-winter` → `wind`.
- 2 Jan (5-area improvements + renders): added distinct eye shapes (`eyes`), closed sleeping eyelids (`sleep=True`),
  raised `cover` pose hands, `high_beam=True` fog glare in `vehicles.py` + `glow` over fog, flickering angithi glow,
  higher outro titles (`y=65`), centered odd lesson cards, and fixed RK-08 Dadaji unconscious pose/continuity. Full
  regression passed (1,327 scenes across 86 stories, 0 failures, 169 ms/frame). Rendered **RK-08** (`149.2 s`, 24 lines)
  and **RK-09** (`118.7 s`, 20 lines) with 0 missing SFX and inspected QA sheets, thumbnails, and audio — both ready
  for the owner's "schedule" OK (publish slots 9 & 10 Jan; YouTube upload quota resets 13:30 IST).
- Next renders, in order (after 13:30 IST voice quota reset): RK-13 (13 Jan, 23 lines), RK-12 (resume; 19 voice lines
  left, 14 Jan), RK-14..36, then RK-37..86, one voice-quota day at a time.
- Audio files in `sfx/` are gitignored; `skills/safety-kahaani/scripts/sfx/CREDITS.md` lists every Wikimedia/Freesound
  source and licence.
- RK-08..35 written (storyboards + scenes, stills checked), queued 9 Jan – 5 Feb.
- 31 Dec: characters got legs/feet and distinct looks.
- RK-36 "Raat 3:12, Bhookamp!" (earthquake, ~3.5-4 min, 18 scenes, 3 choices) written, stills checked, queued 6 Feb.
- The 12 older stories' same-place runs were reframed with push-in cameras: `--check` is 0 warnings over all 86.
- 31 Dec (later): graphics pass after the owner said the car looked bad: new `vehicles.py` (car in 5 views, auto,
  lorry, fire engine), car interior + seatbelts, buildings/roads, camera angles (low/high/tilt/OTS/overhead), every
  prop anti-aliased and the weakest ones redrawn. `python gallery.py` shows everything; all 453 scenes render a frame
  with 0 failures.
- 31 Dec (night): snake redrawn; rooms dressed (flat, winter room, hospital, bathroom, office, corridor, kitchen);
  new cast `dadi`, `teacher`, `driver`; seated poses `sit: "chair"` / `"floor"`; lying actors no longer cut off; `jerk`
  works in long-form. RK-05, 06, 07, 10, 11 were re-rendered in the new look 1 Jan and scheduled that evening.
- RK-37..86 (50 new stories) written by 10 parallel writers into `stories_more/` with assets in `assets_more/`; each
  passed `--check`, storyboard uniqueness and a stills review. Queued one a day 7 Feb – 28 Mar 2027, 21:00 IST.
  Not rendered (voice quota resets 13:30 IST daily). Facts to double-check before they go out: RK-78 Jeevan Pramaan
  (November window; a stopped pension resumes once submitted), RK-55 StopNCII is adults-only / Take It Down for
  under-18s, RK-72 MV Act s.194B child restraint.
- The skill's work continues on branch `feat/safety-kahaani-skill` (PRs #2–#6 merged into `main`).
