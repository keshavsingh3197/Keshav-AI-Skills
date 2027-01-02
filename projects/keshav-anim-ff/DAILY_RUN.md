# Daily run list: Raat Ki Kahaani (KESHAV ANIM FF, 21:00 IST)

**No timers are running.** Nothing renders or uploads by itself. Each day, after **13:30 IST** (when the
voice and YouTube limits reset), run these steps yourself or ask the assistant: "do today's daily run".

Run everything in the studio folder (`pov-short-sample`).

## Every day

1. See what is waiting:
   ```
   python daily.py
   ```
2. **Check** each rendered story before scheduling it: open `out/<slug>/qa_sheet.png` and `out/<slug>/thumb.jpg`,
   and listen to part of `video.mp4`.
3. **Schedule** each checked story for its planned date. `daily.py` prints the exact command for each one
   (AnimStudio YouTube CLI, `--publish-at <date>T21:00:00+05:30`). About 6 uploads fit in one day.
4. **Render** the next two stories (about 60–70 voice lines fit in one day on the lite model):
   ```
   python daily.py --render 2
   ```
   If the voice limit runs out partway, finished lines are saved; run it again the next day.
5. **Improve every area**: one thing each in characters, visual style, sound, story/script, and screens/thumbnail
   (start from today's QA sheets) and log each in
   `skills/safety-kahaani/references/improvements.md`. If a story needs a sound kind with no file:
   `python fetch_sfx.py --kind <kind>`.
6. Update the tracker and commit it:
   ```
   python tracker.py --out <Keshav-AI-Skills>/projects/keshav-anim-ff
   ```

## Plan (IST dates)

New story? Check `python storyboard.py --topics` first (every story must be a new concept), then
`python storyboard.py <slug> --queue YYYY-MM-DD` writes its storyboard, refuses a repeat, and adds it to the queue.

| Day | Check + schedule | Render |
|---|---|---|
| 1 Jan | DONE: RK-05, RK-06, RK-07 (6–8 Jan), EP-11 (11 Jan 12:30), RK-10 (fixed 1930 + night scenes, 11 Jan), RK-11 (12 Jan) all QA-checked and scheduled | DONE: RK-08 & RK-09 rendered (2 Jan, 0 missing SFX, all 25/25 SFX filled) |
| 2 Jan | DONE: RK-08 (`7TAZLVCNag4`, 9 Jan) & RK-09 (`-iTGC4_7MNw`, 10 Jan) scheduled! RK-13 (13 Jan) & RK-12 (14 Jan) rendered in 2.5D & QA-checked (ready for owner OK) | DONE: RK-12 & RK-13 rendered in 2.5D (26/26 SFX filled) |
| 3 Jan | RK-13, RK-12 → 13, 14 Jan (waiting on owner OK; can schedule today too) | RK-14 (15 Jan), RK-15 (16 Jan) |
| 4 Jan | RK-14, RK-15 → 15, 16 Jan | RK-16, RK-17 |
| 5 Jan | RK-14, RK-15 → 15, 16 Jan | RK-16, RK-17 |
| 6 Jan | RK-16, RK-17 → 17, 18 Jan | RK-18, RK-19 |
| 7 Jan | RK-18, RK-19 → 19, 20 Jan | RK-20, RK-21 |
| 8 Jan | RK-20, RK-21 → 21, 22 Jan | RK-22, RK-23 |
| 9 Jan | RK-22, RK-23 → 23, 24 Jan | RK-24, RK-25 |
| 10 Jan | RK-24, RK-25 → 25, 26 Jan | RK-26, RK-27 |
| 11 Jan | RK-26, RK-27 → 27, 28 Jan | RK-28, RK-29 |
| 12 Jan | RK-28, RK-29 → 29, 30 Jan | RK-30, RK-31 |
| 13 Jan | RK-30, RK-31 → 31 Jan, 1 Feb | RK-32, RK-33 |
| 14 Jan | RK-32, RK-33 → 2, 3 Feb | RK-34, RK-35 |
| 15 Jan | RK-34, RK-35 → 4, 5 Feb | next new stories |

Each story is scheduled at least a day before it publishes. If a day is missed, do two days' checks
together; the publish dates stay the same.

The 12:30 POV shorts (EP-01..17) are all scheduled through 17 Jan (including EP-11 on 11 Jan).
