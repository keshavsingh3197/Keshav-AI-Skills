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
| 1 Jan | RK-05, RK-06, RK-07 → publish 6, 7, 8 Jan (re-rendered 31 Dec; check the new videos). RK-10, RK-11 also rendered: check | RK-12 (resume), RK-08, RK-09 |
| 2 Jan | RK-08, RK-09 → 9, 10 Jan | RK-10, RK-11 |
| 3 Jan | RK-10, RK-11 → 11, 12 Jan | RK-12, RK-13 |
| 4 Jan | RK-12, RK-13 → 13, 14 Jan | RK-14, RK-15 |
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

The 12:30 POV shorts (EP-01..17) are already scheduled through 17 Jan. EP-11 is rendered and waiting
for the owner's check.
