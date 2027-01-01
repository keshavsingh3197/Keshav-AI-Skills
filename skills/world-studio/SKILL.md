---
name: world-studio
description: >-
  World Studio makes videos for KeshavSinghWorld (@keshavsinghworld), a channel for an INTERNATIONAL audience. Main
  series: "Bodo", an original no-words 2D slapstick comedy (16:9 long videos, 3-8 min) that anyone in any country
  understands, built from a beat-script JSON by a code-drawn cartoon engine (jointed rigs with poses, expressions,
  squash and stretch, props, rich sets, camera moves, inserts, particles, real CC0 sound effects and music). Also
  no-voice Race Shorts (non-animal) and planned English explainers. Every episode is a new story with new gags (checked
  against all earlier ones), the set changes every episode, and each batch improves characters, sets, motion or sound.
  Audio mastered to -14 LUFS, titles and descriptions in 8 languages. Use for "next Bodo episode", "silent comedy
  video", "Mr. Bean style cartoon", "long video for keshavsinghworld", "international cartoon", "make the next race
  short", or picking this channel's work up on another computer. Skips animal chase/fight content (owner makes it).
---

# World Studio (KeshavSinghWorld)

## Main series: Bodo, silent comedy (long 16:9)

**Idea -> `check_episode.py` -> episode JSON -> stills -> full render -> watch the QA sheet -> owner watches ->
schedule only after "schedule" -> tracker.** Say which step you are on.

Bodo (green pom-pom beanie, mustard jumper) is our own character: he never speaks, every joke is visual, so the video
works in every country. Cast in `scripts/toon.py` (`bodo`, `lulu` the neighbour girl, `ferro` the tall neighbour, `mira` the barber,
`sunny` the night cashier, `otto` the bus driver, `pip` the baby; add more there, original only). Sets so far: kitchen,
garden, living, barber, supermarket, snow, park, laundromat, street, gym, beach. 2D on purpose: flat, outlined cartoon art reads at phone size, renders a 3-minute episode in ~10 minutes on one PC,
and every new set or prop is a few dozen lines of code; 3D would need a Blender pipeline and hours per episode
for no gain in laughs. The style is *inspired by* classic silent slapstick, never a copy of any existing show or
character: no famous faces, suits, cars or catch-phrases.

| need | command (from `scripts/`) |
|---|---|
| is this episode new? | `python -I check_episode.py --idea "Bodo paints the fence" --set garden --gags paint_tsunami,ladder_seesaw` |
| character sheet | `python -I toon.py ../out/bodo_sheet.png bodo` |
| stills (8 across the episode) | `python -I -X utf8 silent.py <slug> --stills` (`--at 61.5` for one moment) |
| full render | `python -I -X utf8 silent.py <slug> --workers 16` -> `out/<slug>/episode.mp4`, `qa_sheet.jpg`, `thumb.jpg`, `schedule_meta.json`, `beats.txt` (chapters) |
| redo only the sound | `python -I -X utf8 silent.py <slug> --remux` |
| long compilation (5+ episodes, chapters) | `python -I -X utf8 compile.py s001_birthday_cake s002_the_fence ... --name bodo_vol1` -> `out/compilations/<name>/video.mp4`, `chapters.txt`, `meta.json` |

**Season plan:** 50 episodes are planned in [`references/season_plan.md`](references/season_plan.md) (title, set,
want, stakes, gags, warm ending). Make them in order and keep going without waiting between episodes: build the set,
write, check, render, QA, tracker, next. Improve something every episode (rig, set detail, motion, sound, story beat);
download any missing sound as CC0 (`get_freesound.py`).

**Writing an episode** (`episodes/s<NNN>_<name>.json`, copy `s001_birthday_cake.json`):

- One simple want + a clock (Lulu's birthday at 5): the viewer must understand the goal from pictures in 10 s.
- **Show every thought.** Whenever Bodo wants, fears, plans or remembers something, put it in a thought bubble
  (`{"a": "bodo", "think": ["lulu_party", "lulu_sad"], "dur": 6}`): the happy outcome, then the bad one (stakes),
  then the plan. The owner's first-watch note on S-001 was "at the start I didn't understand what he thinks": never
  leave a plan only in the acting. Pictures live in `silent.py` `THOUGHTS` (add new ones there); `insert` cards
  (calendar, clock) are for things he *sees*.
- 5-7 chapters (`{"mark": "..."}`), each one obstacle with escalating attempts (try, fail, smarter try, bigger fail,
  small win). Rule of three; a pause and a look at camera (close-up `cam`) after each big fail; a delayed payoff
  (the ceiling drip) per chapter; a warm ending with a friend.
- List every joke in `gags` (snake_case). Two episodes may share at most one running gag. New set every episode
  (build it in `props.py` `SETS`: sets are drawn at 3x so close-ups stay sharp).
- Beats: `a` (actor ops walk/run/tiptoe/jump/fall/getup/turn/pose/expr/cycle/shake/cover), `prop` (show/hide/hold/
  release/throw/drop/set/shake), `fx` (poof/splash/confetti/stars/breath/drip/sparkle/zzz/lines), `decal`, `cam`
  (`zoom: "full"` follows the cast; `x/y/zoom` locks a close-up), `camshake`, `insert`, `card`, `music`, `sfx`, `wait`;
  `"with": true` runs a beat alongside the previous one, `at` offsets it; `"bg": true` runs it in the background without
  holding the story (someone crossing the shot, a washer spinning). `outfit` swaps an actor's colours (Bodo in a white
  vest); `hold` takes `lock_y` (a trolley rolls with the hand along the floor) and hands `r_hand`, `l_hand`, `head`,
  `head_top`, `hip`, `chest`; seated poses are `sit_<pose>`. Full list in the `silent.py` docstring.
- Music beds: `music_playful`, `music_whistle`, `music_sneaky`; drop music (`"music": null`) right before a big gag
  so the silence lands. Sounds: `assets/sfx/<kind>/`; fetch a missing kind with `get_freesound.py` (CC0 only).

Checks before handing over: stills show no one cut off and props in hands; the QA sheet reads as a story with no
words; `ffmpeg -i episode.mp4 -af ebur128 -f null -` about -14 LUFS.

## Race Shorts (9:16, no voice, non-animal topics)

**Idea -> uniqueness check -> fact check -> race JSON -> stills -> full render -> QA -> owner -> schedule -> tracker.**
The owner called R-001 (animals) "just normal" and makes animal content elsewhere: races here are vehicles, sports,
space, records.

Read first: [`references/international.md`](references/international.md) (the channel's rules: built for the whole
world), and the project hand-off [`projects/keshavsinghworld/HANDOFF.md`](../../projects/keshavsinghworld/HANDOFF.md).

| need | command (from `scripts/`) |
|---|---|
| is this idea new? | `python -I check_unique.py --idea "fastest birds" --racers falcon,eagle --distance 1000` |
| layout stills only | `python -I race.py <slug> --stills` -> `out/<slug>/still_XX.png` |
| full render | `python -I race.py <slug>` -> `out/<slug>/short.mp4`, `thumb.jpg`, `qa_sheet.jpg`, `schedule_meta.json` |
| redo only the sound | `python -I race.py <slug> --remux` (reuses `out/<slug>/_video.mp4`) |
| all racer drawings | `python -I racers.py ../out/racers_sheet.png` |
| add a real sound | `python -I get_freesound.py <kind> https://freesound.org/people/<user>/sounds/<id>/` (CC0 checked on the page) |
| sounds on a new computer | `python -I get_freesound.py --restore` |
| tracker | `python -I tracker.py` then commit `projects/keshavsinghworld/` |

Run with `-X utf8` on Windows (localised titles). Needs Python 3.10+, Pillow, ffmpeg/ffprobe on PATH.

## 1. Pick the race (unique every time)

- Choose a set of racers people argue about, with **real, sourced top speeds**: land animals, birds, sea animals,
  insects, dog breeds, vehicles by decade, trains, planes, space objects, sports balls, historic records.
- Run `check_unique.py --idea ...` first. A clash (same title, same concept, or same distance with 60 %+ the same
  racers) means pick another idea. Never "redo" an old race with small changes.
- Build in a surprise: a photo finish (two speeds within ~0.06 s over the distance), an underdog, a famous racer that
  loses. The hook question must be honest.
- Theme must differ from the race before it (`savanna`, `stadium`, `night`; add more in `themes.py`).

## 2. Fact check (no number without a source)

- Every racer has `speed_kmh` and a `source` URL that states that number. Use the **highest reliably measured** value,
  or the upper end of the range the source states. Never use a figure the source calls discredited or unconfirmed.
  Note the choice in the source text, e.g. `"(stated range 60-70 km/h; upper value)"`.
- Disputed speeds go in only with the reliable figure (ostrich 61 km/h, not 97).
- The race is "top speed, flying start": the footnote and description say so. Don't claim more than the maths shows.

## 3. Write `races/<slug>.json`

Slug `r<NNN>_<short_name>`. Fields: `n`, `title`, `subtitle`, `hook`, `hook_sub`, `distance_m`, `theme`, `seed`,
`concept`, `racers[] {name, rig, speed_kmh, source, [scale], [accent]}`, `next_ideas[3]`, `yt_title`, `description`,
`tags`, `localizations {es, pt, fr, de, hi, ar, id}` (title + description each, natural phrasing, not word-for-word).
Copy [`races/r001_land_animals_100m.json`](races/r001_land_animals_100m.json).

`rig` must exist in `racers.RIGS` (cheetah, pronghorn, springbok, greyhound, lion, horse, elephant, bear, human,
ostrich). A new racer = a new rig function in `racers.py`: draw it, check `racers.py` sheet, then use it.

## 4. Render and check

1. `race.py <slug> --stills` and look at every still: names readable, nobody cut off, badge and clock clear.
2. `race.py <slug>`. ~6 min for 40 s at 30 fps. It prints any sound kind with no recording; fetch one before release.
3. Open `qa_sheet.jpg` and watch `short.mp4` once with sound. Check: hook in the first frame, countdown on the beeps,
   photo finish frozen with shutter, results match the maths, end card readable.
4. Loudness is mastered to -14 LUFS (two-pass). `ffmpeg -i short.mp4 -af ebur128 -f null -` should say about -14.

## 5. Hand over, then schedule (only after the owner says "schedule")

- Tell the owner where `short.mp4` is and what to look at. Nothing is uploaded without their explicit OK.
- On "schedule": upload through AnimStudio's YouTube CLI to **KeshavSinghWorld only** (check
  `projects/channels.json`), at 22:30 IST, with `schedule_meta.json` (title, description, tags, localizations).
- Record `planned` and `video_id` in `projects/keshavsinghworld/status.json`, run `tracker.py`, commit.

## 6. Improve every batch

Each batch (or each video while there are few) leaves the engine better: one concrete improvement in an area that
showed a weakness (characters, motion, layout, sound, story, localisation), logged in
[`IMPROVEMENTS.md`](IMPROVEMENTS.md) with what changed. Missing sound = download a real CC0 recording (never synthesise).

## Rules

- Built for the whole world: no words in Bodo, no voice in Shorts, few simple English words on screen, km/h AND mph, metres, no
  India-only references, titles/descriptions in 8 languages. See `references/international.md`.
- Original characters only: no Marvel, anime, game or brand characters, no real people's names or faces.
- No gore, no cruelty; slapstick is cartoon-safe (nobody is really hurt, everyone gets up).
- Only CC0 recordings from Freesound (page checked by `get_freesound.py`). Never Pixabay/Mixkit/"free" sites.
- Never commit keys, tokens or personal data; renders (`out/`) stay local.
- All formats: [`references/formats.md`](references/formats.md).
