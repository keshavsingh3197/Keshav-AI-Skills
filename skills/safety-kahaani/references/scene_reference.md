# Scene reference (longform.py)

## Scene dict
`dict(kind="story"|"choice"|"steps"|"outro", layers=[...], lines=[...], ...)`

- **lines:** `(voice_key, speaker_name, devanagari_text, [caption chunks in Hinglish], delivery_style)`; style `None` for the narrator.
- **layers (drawn back to front):** `("bg", name)` · `("fg", name)` · `("actor", style, x, y, scale, mood, look, opts)` ·
  `("prop", name, x, base_y, scale, opts)` · `("water", from_level, to_level[, (x0, x1)[, alpha]])` · `("smoke", y0, y1, k[, rise])`
- **scene keys:** `cam=(z0, z1, fx, fy)`, `shake=(amp, decay|None)`, `chips=[(text, bg, fg, t_from)]`, `title=[(text, colour, size)]`,
  `rain="windows"|"all"`, `fog=0..1|"windows"`, `tint=(r, g, b, a)`, `red=True`, `police=True`, `iris=(cx, cy, r)` (peephole),
  `amb="rain"` (sound bed), `fx=[(kind, t, gain_db)]` (sound one-shots).
- **camera keys:** `angle="low"|"high"` (perspective), `tilt=deg` or `(deg0, deg1)` (Dutch angle, animated),
  `ots=(style, side[, mood])` (blurred over-the-shoulder back view in front), `cut=True` (no cross-fade).
- **glow layer:** `("glow", x, y, radius, "#rrggbb", strength[, flicker])` for lamp pools, screen light, fire.
- **choice:** `a=(title, sub)`, `b=(title, sub)`, `hold=2.8`; last line is the narrator question.
- **steps:** `steps=[6 short lines]`, `steps_title`; one narrator line read over it.
- **outro:** `outro_title=[...]`; the narrator asks for comments.
- **actor opts:** `pose` (rest, walk, clasp, cheeks, clutch, gesture, point + `dir`, wheel, phone, open, stop, pray, reach, cover),
  `move=(dx, dy[, a, b])` + `walk=True`, `rot` (lying/tilted, whole body fits), `jerk` (seizure jolts, pixels), `still`, `sleep` (closed eyelids for sleeping/unconscious actors), `bandage="neck"`, `tear`, `sweat`, `back` (seen from behind). Styles also support `eyes`: `"round"` | `"almond"` | `"narrow"` | `"big"`.
  Sitting: `sit: "chair"` (sofa/bench/stool: knees + shins + feet, place y as if standing), `sit: "floor"` (cross-legged,
  body lowered 250 units: raise y by 250*scale), `sit: True` (no legs: car seats, bike riders, behind counters).
  Moods: happy, worried, sad, shock, pain, angry, relief.
- **thumb:** `dict(scene=i, face=(style, mood, x, y, scale), text=[(text, colour, size)], zoom, focus)`.

## Backgrounds
`cabin`, `cabin-day`, `road-night`, `village-night`, `underpass`, `underpass-dawn`, `flat-night`, `corridor`, `stairwell`, `building-ext`, `balcony`, `street-fire`, `street-dawn`, `flat-midnight`, `corridor5`, `office-night`, `river-dusk`, `river-evening`, `lift-dark`, `lift-lit`, `corridor7`, `mela`, `mela-desk`, `room-winter`, `hospital`, `expressway`, `bathroom`, `flat-day`, `rooftop`, `street-day`, `balcony-day`, `highway-dark`, `chowki`, `chowki-dawn`, `kitchen`, `kitchen-night`, `khet-dusk`, `khet-night` (add `:blur` for close-ups)

## Foregrounds
`front-seats`, `belts` (seatbelts over Papa + Mummy in the `car()` layout), `dash`, `balcony-rail`, `bushes`, `rail-near`

## Props
`car` (opts `view`=side/front/rear/top/three_quarter, `lights`, `high_beam`, `moving`, `colour`, `hazard`, `flip`; top view: y is the car's centre), `car_old`, `torch` (opt `aim`), `gps`, `rope`, `flames`, `truck`, `dupatta`, `phonelight`, `towels`, `glare`, `barrier`, `stick`, `bottle`, `peephole`, `balloons`, `angithi`, `lorry` (opts `tail`, `flip`), `bucket` (opt `on`), `puppy`, `kite`, `iron_rod` (opt `sparks`), `stool`, `shuttle`, `pills`, `earbuds` (opts `ear`, `music`), `heater` (opt `on`), `gas_smell` (opt `k`), `snake` (opt `gone`), `balti` (opts `splash`, `colour`), `auto` (opts `moving`, `flip`), `dinner_table` (opt `w`; list after the actors), `khamba` (opt `sparks`), `table_open`, `lamp_swing` (opt `amp`), `cracks` (opt `ext`), `debris`, `pillow`, `tap_water`, `manjha_line` (opt `cut`), `truck` (opts `ext`, `ladder_to`), `barrier` (opt `up`, animated tuple ok)

Backgrounds also: `flat-quake`, `stairwell4`, `road-top`, `road-top-night` (overhead). Check any of them with
`python gallery.py bgs props car cast` (sheets in `out/_gallery/`).

## Cast (Gemini voice)
| style | voice | voice brief | outfit |
|---|---|---|---|
| `mummy` | Kore | Indian mother, natural conversational Hindi | saree |
| `beta` | Puck | Indian college boy, natural conversational Hindi | tshirt |
| `papa` | Charon | Indian father in his fifties, natural conversational Hindi | kurta |
| `beti` | Leda | Indian girl of about ten, natural conversational Hindi | frock |
| `dost` | Fenrir | Indian college boy, loud and careless, natural conversational Hindi | tshirt |
| `ajnabi` | Algieba | Indian man in his thirties, fake-friendly and soft, natural conversational Hindi | tshirt |
| `kaka` | Iapetus | old Indian villager in his sixties, rustic warm Hindi | kurta |
| `fireman` | Rasalgethi | Indian fire officer, loud, calm and commanding Hindi | tshirt |
| `aurat` | Aoede | Indian woman in her thirties, natural conversational Hindi | saree |
| `nakli` | Orus | Indian man in his thirties, smooth and overly polite, slightly suspicious Hindi | tshirt |
| `sunny` | Umbriel | Indian teenage boy, easy-going, panics fast, natural conversational Hindi | tshirt |
| `doctor` | Schedar | Indian doctor in her forties, calm, clear, kind Hindi | tshirt |
| `police` | Alnilam | Indian police inspector, firm and calm Hindi | tshirt |
| `dadi` | Gacrux | Indian grandmother in her seventies, warm, slightly shaky Hindi | white saree, bun, glasses |
| `teacher` | Despina | Indian schoolteacher in her thirties, clear, kind, a little strict Hindi | green saree, bob, hoops |
| `driver` | Enceladus | Indian driver in his forties, gruff, practical Hindi | grey tshirt, navy cap, stubble |

## More stories and assets (parallel writers)
New stories go in `scripts/stories_more/<slug>.py` (one `STORY` each, loaded in file-name order); new backgrounds,
foregrounds and props go in `scripts/assets_more/<batch>_assets.py` (`register(L)`, names prefixed with the batch
letter, e.g. `e-trunk`). The writer brief is `scripts/stories_more/README.md`. RK-37..86 added ~70 assets: see each
`assets_more/*_assets.py` docstring, and `python longform.py <slug> --stills` to see them in place.

## Sound kinds
Beds: `rain`, `storm`, `crowd`, `traffic`, `river`, `night`, `fire`, `wind`, `office`, `hospital`, `lift_hum`. One-shots: `knock`, `thunder`, `thud`, `siren`, `horn`, `brakes`, `crash`, `phone_ring`, `door_open`, `lift_ding`, `alarm_bell`, `splash`, `glass`, `cough`, `dog_bark`.
Backgrounds pick a bed automatically (`sfx.bg_amb`).
