# World Studio improvements log

Each batch leaves the engine better (SKILL.md, "Improve every batch"). Newest first.

## 2027-01-01 (S-009 to S-012: street, gym, beach, baby sitting)
- **Sets:** `street` (shop fronts, pavement, road, bus stop), `gym` (mirror wall, rack, posters, rubber floor),
  `beach` (sea band, a shallow-water wedge on the left where waves come from, sun, parasol, rocks, lifeguard hut).
- **Characters:** Otto the bus driver (navy cap, moustache); Pip the baby (new `baby` build: big round head, one curl
  via `tuft`, onesie). New poses `flex` and `lift`.
- **Props:** bus with see-through windows, sliding doors and a destination sign (riders sit behind the glass, a
  chassis skirt hides their feet), bus stop, puddle (splash), brolly (blows inside out); treadmill, barbell (bends),
  gym bench, dumbbell, plate; sandcastle (towers build up, flag, an ice-cream scoop crown, `flat` when washed away),
  bucket, spade, ice cream (scoops wobble), sun cream (squirt jet), towel, **wave** (a tall curling breaker with a
  hollow face and foam on the lip, rolling in from the left); baby bottle (milk jet, `flip` -1 = back at the holder),
  toy blocks (tower of n that tumbles and scatters), rattle.
- **Engine:** `deckchair` takes `flip` (back leans right for a sitter facing left); clock inserts take minutes
  (`clock:7:55`); thoughts for every episode (castle dream, tide fear, human wall, easy job, disguise, lullaby...).
- **Sound:** new CC0 recordings: `wave`, `sea`, `baby_laugh` (2), `baby_cry` (2), credited in `assets/sfx/CREDITS.md`.
- **Story rule kept:** the plan's "crab in shorts" (S-011) became a sun-cream squirt in Ferro's face; no animals.
- **Fixed after stills:** the set's parasol sat right behind Ferro's head and read as a hat (moved right); the first
  wave was a low blue hill (redrawn as a breaker 640 px tall); thought-bubble waves and blocks spilled out of the
  cloud; the three-person wall overlapped; Pip sat on the floor instead of on the sofa for the lullaby.

## 2026-12-31 (S-006 to S-008: snow, park, laundromat + compilations)
- **Long videos:** `compile.py` joins rendered episodes into one 16:9 video without re-encoding and writes YouTube
  chapters and a title. Test: S-001..S-005 = 12:22, true peak -2.4 dBTP.
- **Sets:** `snow` (two houses, lamppost with an icicle, pines, drifts), `park` (trees, pond, bench, path, flowers),
  `laundromat` (row of machines, window, posters, folding table).
- **Props:** snowman (balls 0..3 build-up, tilt, arm that reaches out to "hold hands"), snowball (rolling lumps),
  carrot, sledge, medal, cocoa; blanket (flat or flying sheet), basket, deckchair (snaps shut), kite (string to the hand),
  umbrella, jam jar, rain cloud (rain to the floor; can be held over a head so it follows Bodo), sandwich; washer
  (door, spin, foam, a face spinning inside), jumper, foam mountain, detergent (pours), sock, teddy (wears the jumper),
  stain.
- **Engine:** `fx` `snowfall`; actor `outfit` op; `chest` hold point; kite `rel` string end.
- **Story rule kept:** no animals as characters or gags (the plan's ants and wasp in S-007 became a jam jar and a
  personal rain cloud).
- **Fixed after stills:** a snow-pile decal showed as an outlined ghost; the cast hid the "snowmen holding hands"
  payoff; Ferro floated over the bench; the blanket missed Ferro's head; the stage in a thought bubble spilled out.

## 2026-12-31 (S-005 "Supermarket Sweep")
- **New set** `supermarket` (glass doors, four-level shelves, fridge wall, fruit picture) and props `trolley`
  (shows the items actually picked: `items: "bread,apple"`), `grocery` (milk, bread, apples, cheese, eggs, can),
  `can_tower` (tins tumble on arcs and can be rebuilt by tweening `fall` back to 0), `wet_sign`, `checkout`
  (waist-high so the cashier stays in view, moving belt, till drawer), `shop_clock`.
- **New character** Sunny, the night cashier (round build, glasses, green shop polo).
- **Engine:** `hold` takes `lock_y` (a trolley follows the hand along the floor, never up and down); a `"bg": true`
  beat runs in the background without holding the story (someone walking across while Bodo acts).
- **Insert** `list:N` (the shopping list with N ticks and the closing-time clock); thoughts `fridge_empty`,
  `shop_closed`, `list_done`, `trolley_ride`, `eggs_top`.
- **Sound (CC0, Freesound, credited):** cash register, tins falling (2), shopping trolley, shoe squeak, shop door bell.
- **Fixed after stills:** the counter hid Sunny (lowered to waist height); Bodo slid into Ferro (Ferro now arrives later);
  Sunny kept a shocked face for a whole chapter (reset after the tins are rebuilt).

## 2026-12-31 (S-002 to S-004: garden, living room, barber shop)
- **Sets:** `garden`, `living`, `barber`; Mira the barber; hairdos (`stripe`, `spiky`, `spiky_neat`, `bald`) and
  hat-off showing Bodo's curly mop.
- **Seated poses:** every common arm pose has a `sit_` version (legs bent on a chair), so a seated character can
  present, point or be shocked without standing up in the chair.
- **Sound master:** a click at the `-shortest` cut pushed true peak to +1.9 dBFS. `audio.mux` now fades 0.03 s in and
  0.12 s out and re-checks true peak (ceiling -1 dBTP), plus a limiter in `master`. S-002..S-004 measure -3.2 to -4.4 dBTP.
- **Fixed:** Windows pipe error 1450 in the frame pool (chunksize 1, one big frame per message); flipped flat-pack
  instructions crashed on inverted ellipses (the card is now rotated 180 instead); `check_episode.py` added (gag ledger,
  one shared gag at most, no two episodes in a row in the same set).

## 2026-12-31 (S-001 v2: thought bubbles)
- **Owner's note:** "at the start I didn't understand; later I understood he thinks, but that should be visualised."
  Added `think` beats: a cloud with puffs rising from the head, pictures inside that change in sequence, kept fully
  inside the frame. 7 pictures (`lulu_party`, `lulu_sad`, `clock_rush`, `bodo_bakes`, `recipe`, `stool_idea`,
  `fast_oven`). The opening now reads: calendar -> he imagines Lulu happy with a cake -> Lulu sad with no cake ->
  clock 3 -> 5 -> idea: bake it himself -> recipe. The stool plan and the oven trick are shown before he does them.
- Decision: stay 2D (phone-readable, fast to render, cheap to extend).

## 2026-12-31 (S-001 "The Birthday Cake", first Bodo episode)
- **New main format: long silent comedy.** The owner called R-001 "just normal" and wants long videos with better
  characters and sets. Built `toon.py` (jointed cartoon rig, ~34 poses, ~22 expressions, squash and stretch,
  blink, flour/batter face cover, walk/run/tiptoe/sneak/wobble cycles; cast bodo, lulu, ferro), `props.py` (20 props
  and a detailed kitchen set drawn at 3x so close-ups stay sharp), `silent.py` (beat-script compiler: tracks with
  easing, prop holds on joints, throws, particles, decals that drip, inserts, chapter marks, numpy sound mixer with
  auto footsteps), `check_episode.py` (gag ledger, set rotation).
- **Characters:** took the big-eye, outlined, flat-colour face style from safety-kahaani's latest character upgrade
  (legs and feet for everyone, distinct looks) and pushed it further with jointed limbs and posed expressions.
- **Fixed:** the camera crashed at "full room" because a 16:9 frame can't fit the 2600-wide set; wide shots now follow
  the cast with a slight lag (a calm camera operator) and close-ups lock in place.
- **Fixed:** JSON colours (lists) crashed Pillow; `draw_prop` converts them to tuples.
- **Sound:** about 25 new CC0 kinds (egg crack, splat, mixer, doorbell, sneeze, giggle, three music beds) from Freesound,
  plus the comedy effects already credited in viral-2d-comedy.
- **Next to improve:** a second set (garden or barber shop) for S-002; mouth/eye animation during reactions (double
  takes); dust puffs on landings; a 20-30 min compilation builder once 5+ episodes exist.

## 2026-12-31 (R-001, first race)
- **Engine built.** `race.py` (timeline with slow motion / fast forward, photo-finish freeze, results, end card),
  `racers.py` (10 code-drawn original racers with a running cycle), `themes.py` (savanna, stadium, night),
  `audio.py` (real-recording cue mixer, two-pass -14 LUFS master), `get_freesound.py` (CC0-checked downloads),
  `check_unique.py`, `tracker.py`.
- **Fixed after the first stills:** racers were drawn at canvas size, so they looked tiny; now scaled from each figure's
  real outline to fill the lane, with a relative size per animal (`vis`). Lanes made taller (track 420-1530).
- **Fixed:** half the lanes showed only arrows mid-race; the camera now zooms (10-40 px/m) so the first five racers
  stay on screen when the winner finishes.
- **Fixed:** "-207 m" after the winner finished; racers behind the camera now show "N m to go" once the race is won.
- **Sound:** Commons search found wrong files (applause for a start gun, MIDI for a bell); switched to hand-picked CC0
  Freesound recordings, 20 files, credited in `assets/sfx/CREDITS.md`. Countdown now matches the beep recording (1 s).
- **Next to improve:** racer gait still reads like a trot for some animals (stronger gallop poses); add a dust puff at
  the feet; more themes (snow, ocean, space) before races 4-6.
