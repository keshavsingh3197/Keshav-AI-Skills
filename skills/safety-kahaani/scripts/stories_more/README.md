# Writing a new Raat Ki Kahaani story (RK-37 onward)

One story per file: `stories_more/rkNN_<slug>.py`, defining `STORY = dict(slug=..., thumb=..., scenes=[...], seo=...)`.
The loader at the end of `stories.py` appends every file here to `stories.STORIES` (a broken file is skipped with a
warning, so it never breaks the others).

Start of every story file:

```python
"""RK-NN  <one-line concept> (storyboard: storyboards/rkNN_<slug>.md)"""
import stories as S
from stories import YEL, RED, NIGHT, ASK   # also: DARK, COLD, SMOKY, and helpers like S.car(), S.close()
```

Never import `longform` from a story file. Copy the exact format of an existing story: RK-36 (`stories.py`, search
`BHOOKAMP`) is the best model: 3 choices, a reveal after each, a light beat, a steps card, an outro, full `seo`.

## Rules (the owner's; all of them matter)
- **A new concept.** `python storyboard.py --topics` lists what exists. Never repeat a danger or a twist.
- **Dialogue first.** Characters speak; the narrator (`"narr"`) speaks ONLY on choice screens, the steps card and
  the outro. The first scene's first line is a character, and it hooks (something is already off).
- **Never boring.** 3 to 7 minutes (14-24 scenes), 2-3 choices, a reveal after each choice showing what the wrong
  choice would have done, at least one light/funny beat, varied places and framings (no 3 scenes in a row in the
  same place with the same cam). Use cam push/pull (`cam=(z0, z1, fx, fy)`), `angle`, `tilt`, `ots`, `shake`, `red`,
  `tint`, `glow`, `fx` sounds, `chips`, `title` on scene 1.
- **Correct safety advice.** Follow official Indian guidance (NDMA, MoHFW/ICMR first aid, Red Cross, RBI/NPCI,
  cybercrime.gov.in / 1930, 112, 108, Tele-MANAS 14416, etc.). Never invent medicine doses. The steps card has 6-8
  short lines; the seo description repeats them and ends with the "kahani kaalpanik hai; suraksha salah asli hai" line.
- **Natural Hindi** (Devanagari in the line, Hinglish caption chunks with 1-2 CAPITALISED stress words each, max 4
  chunks per speech, each chunk short enough for one caption line). The delivery note says how it is said.
- **People:** cast styles `papa mummy beta beti dost sunny ajnabi nakli kaka aurat doctor police fireman dadi
  teacher driver` (voice key = style; `narr` for the narrator). The speaker name (2nd field) can be any name
  ("Sharma Uncle" played by `papa` is fine for a one-off). Feet must land on the floor: feet are at
  `y + 905 * scale`; people sitting: `{"sit": "chair"}` on a sofa, bench, stool or chair (lap, knees and shins drawn, feet on the floor line, so place y as if standing), `{"sit": "floor"}` cross-legged on the floor or a durrie (body is lowered 250 units, so the face sits 250*scale lower than a standing actor at the same y), `{"sit": True}` = no legs at all (car seats, bike/scooter riders whose prop draws the legs, anyone hidden behind a counter). Lying actors: `{"rot": 80}` (the layer now fits the whole body). Moods: happy worried sad shock pain angry relief. Poses: rest
  clasp cheeks clutch gesture point(+dir) wheel phone open stop pray cover (avoid reach). `{"back": True}` = seen
  from behind; `move=(dx, dy, a, b)` + `walk=True` to walk.
- **Places / props:** see `D:/GITHUB/Keshav-AI-Skills/skills/safety-kahaani/references/scene_reference.md` and run
  `python gallery.py bgs props` (sheets in `out/_gallery/`) to see every background and prop. Need a place or prop
  that does not exist? Add it in your own `assets_more/<your_batch>.py` with `def register(L): L._BG["name"] = fn`
  (fn returns a 1920x1080 RGB image; draw with `from PIL import Image, ImageDraw`; it is anti-aliased for you) or
  `L.LPROPS["name"] = fn(d, x, y, s, t, **opts)`. Make it look good: real detail, light side and shade side, trim,
  shadows (the owner checks graphics closely). Prefix your names with your batch letter to avoid clashes
  (e.g. `b-school-gate`). Never edit `longform.py`, `stories.py`, `engine.py` or another batch's files.
- **Sounds** (`fx=[(kind, t[, gain_db])]`): knock thunder thud siren horn brakes crash phone_ring door_open
  lift_ding alarm_bell splash glass cough. Real recordings only; never synthesise sounds.

## Check every story before you finish
```
python storyboard.py --check rkNN_<slug>      # 0 warnings; also prints estimated minutes
python storyboard.py rkNN_<slug>              # writes storyboards/rkNN_<slug>.md (fails if the concept repeats)
python longform.py rkNN_<slug> --stills       # one still per scene in out/rkNN_<slug>/ -- LOOK at them
```
Look at the stills: nobody floating or cut off at the knees by accident, captions not covering faces, props where
the story says, choices readable. Fix and re-run until clean. Do NOT pass `--queue` (the queue is filled centrally)
and do not render full videos (no voice quota is used by --stills).
