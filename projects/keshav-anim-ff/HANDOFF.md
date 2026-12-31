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
2. **Vary the feel:** thriller, emotion, suspense, drama, light comedy. Never two stories on the same topic.
3. **Real sound only.** Recorded effects from `scripts/sfx/<kind>/` or the CC0 Rangmanch set. Never synthesized
   whooshes or thuds ("dhoos dhoos" / "fus fus" was rejected). A missing kind stays silent.
4. **Scenes must match:** day scenes show a day window and no night clock. Poses read naturally (no "hands up").
5. **Storyboard and frame check before every render**, then look at `qa_sheet.png` and `thumb.jpg`.
6. **Nothing is uploaded or scheduled without the owner's OK** for that batch.
7. Safety advice must be correct and current (helplines: 112, 108, 101, 1930 cyber, 1912 electricity).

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
```

After every render or upload: run `tracker.py`, copy any changed `stories.py` / storyboards into
`skills/safety-kahaani/`, commit and push.

## Adding the next story

1. Pick a topic not already in `TRACKER.md` (all titles are listed there).
2. Write `storyboards/<slug>.md`, then the scenes in `stories.py` (copy the shape of the last story; helpers `ghar`,
   `flat`, `close`, `call`, `room`, `roof`...). Backgrounds and props are listed in
   `skills/safety-kahaani/references/scene_reference.md`.
3. Add it to `longform_manifest.json` with the next free 21:00 date, run `--stills`, check, then queue the render.
