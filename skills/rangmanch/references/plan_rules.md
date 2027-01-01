# plan.json: the engine's input

The schema is fixed and shared with the render engine (`engine/render.mjs`). Use only the names listed here.
`scripts/check_plan.py` checks all of it.

## Shape
```json
{
  "title": "Prahlad and Narasimha",
  "format": "9x16",            // "9x16" | "16x9" | "both"
  "fps": 30,
  "duration": 45.5,            // seconds; the last shot ends here
  "captions": {"mode": "hindi", "cards": [
    {"start": 0.36, "end": 1.58, "words": [{"w": "एक", "start": 0.36, "end": 0.52}]}]},
  "shots": [{
    "id": "s01", "start": 0.0, "end": 4.32, "sky": "asur_hall",
    "set": [{"piece": "asur_hall"}],
    "cast": [{"id": "prahlad", "type": "prahlad", "x": 0.30, "facing": "right",
              "opts": {"held": "none"},
              "actions": [{"t": 1.08, "do": "pranam"}]},
             {"id": "hiranyakashipu", "type": "hiranyakashipu", "x": 0.80, "facing": "left"}],
    "camera": {"move": "push", "amount": 0.04, "focus": [0.3, 0.6]},
    "transition_in": "curtain_open",
    "title": {"hindi": "हिरण्यकशिपु का महल"}
  }],
  "end": {"type": "curtain_close", "cta": "your_handle"}
}
```
- `x` is across the stage (0 = left edge, 1 = right edge). `y` (hung pieces) is down from the top.
- `layer` for set pieces: 0 = back, 1 = middle, 2 = front.
- Action `t` is **seconds from the shot's start** (check_plan.py `--action-clock shot`, the default).
- `title` is optional: a plate with a Hindi line (`hindi`, Devanagari) and/or an English line (`en`), for the first shot at a new place.
- Keep the same `id` for the same character in every shot.
- **A character keeps the mount, type and opts of its FIRST shot.** Once `yama` rides his buffalo, every later shot
  shows him on it unless that cast entry says `"rides": null`. Write `"rides": null` on every on-foot shot of a
  character who rode earlier, and look for it on the storyboard.
- Room on a 9:16 stage is tight: a horse is about half the width, an elephant about 0.6. Two big animals or three
  riders: put the back ones on cast `"layer": 1` (smaller, higher, behind) or give them `"scale"` 0.6-0.85, and keep
  standing people about 0.2 apart. The title plate takes `"x"`, `"y"` and `"scale"` (centre it with x 0.5, y 0.11,
  scale 1.2 and keep hung pieces and flying animals out of its way).

## Names the engine knows
The full, current list is `engine/README.md` and `engine/plan.schema.json` (check_plan.py reads both, plus the piece
names in `library/props.js` and the `names` block of every `engine/lib/*.manifest.json`: the devotional packs below).
The core set:

| field | values |
|---|---|
| sky | amber, night, sea, dusk, ember, void (aliases: day, storm, teal, sunset, fire, battle, black, dark) |
| people (`type`) | king, warrior, queen, sage, child, villager, messenger, indian_warrior |
| animals (`type` or `rides`) | horse, elephant, camel, lion, eagle, snake (riding: horse, elephant, camel) |
| set `piece` | sun, moon, star(s), cloud(s), river, reeds, palm, tree, mountain(s), hills, dunes, tent, hut, palace, city_gate, arch, banner, torch, fire, ship, throne, chains, lamp, camp, army, smoke, rain, storm, lightning, ground_mist |
| actions (`do`) | raise_arm, lower_arm, point, bow, kneel, stand, walk (`to`), turn, nod, strike, fall, trunk_swing, rear, enter_rise, enter_drop, enter_fade, exit_fade, speak, roar, flap, idle |
| camera `move` | push, pull, pan_left, pan_right, rise, sink (`amount` 0.02-0.06) |
| `transition_in` | curtain_open (first shot only), cut, dissolve, slit, glide (the next stage slides in smoothly; the normal join between premium stages) |

People `opts` (from `library/people.js`; anything left out takes the type's default):
`headwear` crown / helmet_plume / turban / veil / cap / none, `held` sword / spear / bow / staff / scroll / lamp / none,
`beard` full / short / none, `costume` robe / armor / dress / tunic / dhoti, `color` indigo / oxblood / terracotta / teal /
sage / ochre / cream / brown / black / white, `pattern` buti / lozenge / stripes / checks / leaf / scale / dots / plain,
`skin` light / fair / medium / olive / brown / dark.

**Armies:** a `warrior` is an Indian soldier (turban, dhoti, spear) by default. For armoured soldiers set
`"opts": {"side": "armoured"}` (scale armour, plumed helmet). For the Lanka war use the devotional cast instead
(`vanara`, `rakshasa`). Dress each army the
same way in every shot; the first shot fixes it.

**Weather:** `{"piece": "rain", "heavy": true, "lightning": [0.7, 2.1]}` draws paper rain on strings, and a bolt and a
sky flash at those shot-local seconds (`true` = 0.5 and 2.0 s). `{"piece": "storm"}` is heavy rain with lightning. Pair it
with the `night` sky and two or three hung clouds (`"dark": true`). The sound pass adds a rain bed, storm wind and a
thunder 0.3 s after every flash.

**Palace** is an ancient pillared hall (no domes, no spires), standing back at the horizon.

## Premium stages (use these first)
Ten full backgrounds: sky, sun, buildings, ground and the lamp-lit front are all in the one piece. They look far
richer than separate pieces, so build a katha film from them and use the older pieces only for a place that is not here.

**Three rules.** (1) One stage per shot, and it is the only background: add no ground, hills, sun or palace to it.
(2) Give each cast member only `x` and `facing`: the stage puts the feet on its floor and picks the size. Leave `y` and
`scale` out. (3) Pair the stage with its own sky, from the table.

| stage (`piece`) | what it shows | `sky` | people at `x` | shapes |
|---|---|---|---|---|
| `palace_gate` | Ram's palace gate with a lit path; `time`: "raat" / "moon" / "sun", `petals`: 40 | ayodhya (bhor by day) | .27 and .79 | both |
| `ayodhya` | the city of Ayodhya and its river; `time`: "sun" | bhor | .30 and .68 | 9:16 |
| `ram_court` | Ram's throne hall with the great sun; `name`: "अयोध्या महल" | court | .30 and .80 | both |
| `katha_box` | a painted kaavad (katha box) that opens at `at`: a character is introduced | court | .49, one person | 9:16 |
| `patal_shaft` | the shaft down to Patal, a naga city below | naglok | .55, one person flying down: `"opts": {"pose": "fly", "flyAngle": 118}`, `"y": 0.2`, `"scale": 0.5`, action `fly` to `y` 0.47 | 9:16 |
| `vasuki_court` | the serpent king Vasuki over a thali of rings (he is part of the stage) | naglok | .165, one person | 9:16 |
| `ring_mountain` | a mountain of rings | naglok | .118, one person | 9:16 |
| `yuga_wheel` | the great wheel of the four yugas | naglok | .50, one person | 9:16 |
| `kurukshetra` | the two armies of the Mahabharata face to face; `calm`: true (nobody moves: the Gita), `arrows`: true | kurukshetra | .27 and .74, a chariot at .50 | both |
| `asur_hall` | Hiranyakashipu's dark hall with fire bowls | asur_hall | .22 and .80 | both |
| `vraj_gokul` | Vraj village: painted mud homes, goshala, kadamba, matki pots, path, Govardhan; `time` | bhor / subah by day, sanjh at dusk, chandni at night | .27 and .74 (the path runs between them) | both |
| `yamuna_bank` | the dark-blue Yamuna, a kadamba leaning over it, sand, reeds, lotus; `time` | subah / bhor, chandni at night | .27 and .74 on the sand | both |
| `ganga_ghat` | stone ghat steps down to the Ganga, shrines and umbrellas on the steps, diyas; `time` | naya_din / subah, sanjh for the evening aarti | .27 and .74 on the top landing | both |
| `swarga` | Amaravati: gold pavilion on clouds, kalpavriksha, petals | swarga | .27 and .74 on the clouds; Indra / a deva at .74 before the pavilion door | both |
| `yajna_shala` | sacrificial hall, square vedi with fire and smoke at .50; `fire`: false = unlit | court (shivir for a war camp yajna) | .27 and .74, either side of the vedi (keep .50 clear) | both |
| `kedarnath` | stone Himalayan shrine on a snow slope, peaks behind; `shrine`: false = slope and peaks only (tapas); `time` | kailash at night, subah / naya_din by day | .27 and .74 (the shrine door is at .50) | both |
| `forest_deep` | deep forest: tall trunks, creepers, light shafts, ferns; `night`: true = fireflies | naya_din / subah / lotus; moonlit at night | .27 and .74 in the clearings of light | both |
| `cave` | rock cave interior with an opening to the light; `time`: night = moon outside | cave | .27 and .74 (16:9: the mouth is behind .62) | both |
| `kara_griha` | prison cell: barred moonlit window, iron door at .84, chains, one lamp | moonlit / night | .27 and .74 (the moonbeam lands near .55) | both |
| `rajmahal_inner` | palace inner chamber: jharokhas, curtains, low gold seat at .50, lamp niches; `simple`: true = plain wooden house (Vidura), also `vidura_house`; `time` for the window view | court | .27 and .74, the seat between them | both |

**Pack 6 places** (the ten rows after `asur_hall`): one drawing for both shapes, and the same three rules. `time`
("day" / "dusk" / "night", default night under a cool sky such as chandni / moonlit / kailash, else day) re-tints the
whole painted card, swaps sun for moon and lights doorways and diyas, so one place can carry a morning scene and a
night scene in the same film and still look different. Use the place the line names (गोकुल -> `vraj_gokul`, यमुना ->
`yamuna_bank`, गंगा -> `ganga_ghat`, स्वर्ग -> `swarga`, यज्ञ / हवन -> `yajna_shala`, केदार / हिमालय tapas -> `kedarnath`
with `shrine: false`, जंगल / वन में -> `forest_deep`, गुफा -> `cave`, कारागार -> `kara_griha`, महल inner room ->
`rajmahal_inner`, Vidura's house -> `vidura_house`); scripts/check_scenes.py checks this. Each is a whole background:
add only small pieces (`nameplate`, `dust`, a `cow` in the cast), never hills, sun, trees or ground.

"9:16" stages FAIL in a 16:9 film (check_plan.py says which to use instead). In a Hindi film `palace_gate` shows the board राम का द्वार and `katha_box` कथा: set `"name"` to your own words, or `"name": false` on
the gate for no board. Small pieces that may be added to a stage:
`pillar` (`x`, `at`: a stone pillar that splits with light at that second; without `at` it stays whole), `nameplate` (`text`, `sub`,
`x`, `y`, `at`, `w`), `dust` (`x`, `y` .722, `at`), `floor_crack` with `crack_light` (`x`, `y` .70, `at`), `falling_ring` (`x0`, `y0`,
`x1`, `y1` in pixels, `at`, `dur`).

**Small acts** (actions like any other, best on the premium stages): `pranam` (joined hands; use `"opts": {"held": "none"}`), `bless` (the open
hand rises), `offer` (the hand opens towards something), `plant` (a step, and the mace or spear is planted), `startle` (a sudden step back), `stagger`
(shocked or wounded but on his feet; never on a god), `charge` (a rider leans in with the weapon), `pound`, `boat` (sways as if on water).
`t` is when it starts, `dur` how long; one act per person per shot.

**Movement in a premium film:** `curtain_open`, then `glide` for most joins, a `dissolve` when the place stays the same, exactly one
`slit` at the twist; every shot `"camera": {"move": "push", "amount": 0.05, "focus": [x, y]}` with the focus on the one who acts.
A person walks in from off stage with `"x": -0.1` and `walk` `to` the table's x. Shots of 3.5-5 s suit these stages.

```json
{"id": "s01", "start": 0, "end": 4.4, "sky": "ayodhya", "transition_in": "curtain_open", "set": [{"piece": "palace_gate"}],
 "cast": [{"id": "yama", "type": "yama", "rides": "buffalo", "x": -0.1, "facing": "right", "actions": [{"t": 0.2, "do": "walk", "to": 0.27, "dur": 2.6}]},
          {"id": "hanuman", "type": "hanuman", "x": 0.79, "facing": "left", "actions": [{"t": 2.9, "do": "plant"}]}],
 "camera": {"move": "push", "amount": 0.05, "focus": [0.55, 0.6]}}
```

## Devotional cast
Loaded from `engine/lib/` (catalogue: `engine/lib/bhakti1.manifest.json`). Use the ids; the aliases in brackets also work.
Every person here takes the people `opts` above plus the devotional opts below.

**Ramayana (pack 1)**
| `type` | look and options |
|---|---|
| `ram` (rama, raam) | blue skin, tall gold mukut, dhanush with a live string, quiver, yellow dhoti, calm face; actions `draw_bow`, `release` |
| `lakshman` (laxman, lakshmana) | like Ram, fairer skin, smaller crown |
| `sita` (seeta) | sari with the pallu over the head, jewellery |
| `hanuman` (hanumaan) | dignified monkey face, gada back on the shoulder, jointed tail; `pose`: stand / lift (the mountain overhead, `held: "mountain"`) / fly (horizontal, use the `fly` action) |
| `ravan` (ravana, raavan) | 10 heads on their own pins (they sway; the fan widens by itself when he is small), gold crown, dark armour, 6 extra arms with weapons, chandrahas; `pose: "sit"` on `lanka_throne` |
| `rakshasa` (demon, rakshas) | demon soldier: green-grey skin, wild hair, axe (`held: "spear"` works) |
| `vanara` (monkey_soldier, vanar) | monkey soldier with a boulder overhead (`held: "none"` walks empty-handed) |
| `ram_exile` (ram_vanvas, rama_exile) | **the exile look:** jata top-knot with rudraksha beads, bark-cloth (valkala) dhoti, bow and quiver, a mala, no crown; same opts as ram. Prefer it for the forest years and the Lanka war; a character keeps one look through a film |
| `lakshman_exile` (lakshman_vanvas, laxman_exile) | as ram_exile, fairer skin, teal sash |
| `sushena` (sushen, vaidya) | the old vaidya: white beard, robe, herb pouch (`held: "herb_pouch"`) |
| `meghnad` (meghnath, indrajit, indrajeet) | rakshasa prince, dark armour, Ravan-style crown, the shakti spear (`held: "shakti"`; the `throw` action lets it go) |
Animal: `golden_deer` (deer, maricha): gold coat, silver spots, jewelled antlers, four-leg walk.

**Gods and the wider cast (pack 2)**
| `type` | look and options |
|---|---|
| `vishnu` (narayan, narayana, vishnuji) | blue skin, kirita, four arms: shankh, sudarshan chakra (spins), gada, padma; vanamala, yellow pitambar; `pose`: stand / darshan / recline (on Sheshnag's coils) |
| `lakshmi` (laxmi, laxmiji) | red sari with a gold border, crown, lotus; `pose`: stand / sitg (seated at Vishnu's feet) |
| `garuda` (garud) | eagle-man: beaked golden face, crown, wings on their own pins, hands in namaskar; `opts.flap: true` = full wing beats (flight) |
| `yama` (yamraj, yamaraj, yamaraja) | dark green-black skin, crown, red garments, gada and noose (pasha); `"rides": "buffalo"` |
| `urmila` | princess in a teal and gold sari, hair in a bun with flowers |
| `nidra` (nidra_devi, yoganidra) | Nidra Devi: deep indigo sari, crescent ornaments, half-closed eyes |
| `mohini` | rose sari, jewellery, the glowing pot of amrit (kalash) |
| `luv` (lav, lava), `kush` (kusha) | twin boys with topknots, small bows and quivers, different colours |
| `valmiki` (valmiki_rishi) | sage: saffron robe, low matted bun, long white beard, palm-leaf manuscript |
| `shani` (shanidev, shani_dev) | dark blue-black skin, crown, blue garments, sword resting point-down by the leg, calm face; his crow is the `crow` animal |
| `shiva` (mahadev, shankar, bholenath) | ash-blue skin, jata bun with the crescent and Ganga's stream, third eye, tripundra, snake at the neck, rudraksha, tiger skin, trishul with damru; `pose`: stand / darshan / meditate (padmasana on a tiger skin, eyes half closed) |
| `parvati` (parvathi, uma) | green and gold sari, crown, lotus |
| `ganesha` (ganesh, ganpati, ganapati, vinayak) | elephant head with ONE broken tusk, swaying trunk and ear, round belly, red dhoti, modak; his vahana is the `mouse` |
| `krishna` (kanha, krishn) | blue skin, crown with a peacock feather, flute at the lips, yellow dhoti, vanamala; `pose`: stand / darshan (flute held across) |
| `ketu` | a crowned body with a serpent's head; calm, never gory |
Animals (`type`): `sheshnag` (sesh, shesha, sheshnaga; seven hoods that sway, `opts.hoodScale` default 1.8), `sheshnag5`
(five hoods), `vasuki` (crowned serpent, long enough to wrap), `rahu` (a crowned head on a serpent's body; calm, never
gory), `buffalo` (mahisha; rideable, Yama's mount), `bull`, `nandi` (Shiva's bull, seated, garland and bell), `mouse`
(mushika, mushak; holds a modak), `crow` (kaka; `opts.pose: "fly"` beats the wings), `jatayu` (vulture; `pose: "fly"`
for flight), `crocodile` (makara; `opts.bite: true` = the grip on Gajendra's leg, no blood), `gajendra` (gaja; raises
a lotus in his trunk).

**Mahabharata, Durga Maa, Narasimha (pack 3)**
| `type` | look and options |
|---|---|
| `arjun` (arjuna) | silver scale armour, ivory and blue dhoti, crown, quiver, the bow Gandiva: `draw_bow`, `release`; `"rides": "rath"` = his chariot, Krishna driving, Hanuman on the banner |
| `karna` (karn) | the Sun's son: golden armour with a sun on it, big gold earrings, the Sun's rays behind his head, bow; his chariot: `"rides": "rath", "mount_opts": {"driver": "charioteer", "flag": "sun"}` |
| `durga` (durga_maa, maa_durga, sherawali) | red sari, crown, third eye, eight arms with trishul, chakra, sword, conch, bow and lotus, the front hand blessing; `"rides": "sher"` = on her lion (`roar` works) |
| `narasimha` (narsimha, narsingh, nrisimha) | a lion's face with a great golden mane, crown, four arms with chakra and conch; `roar`, `bless` |
| `prahlad` (prahlada) | a small boy, topknot, tilak, garland, hands joined |
| `hiranyakashipu` (hiranyakashyap) | the asura king: plum armour, tall crown, moustache, mace on the shoulder |
| `mahishasur` (mahishasura) | the buffalo-horned asura: green armour, wild hair, mace |
Mounts: `sher` (durga_lion, simha), `rath` (chariot; `mount_opts`: `driver` krishna / charioteer / none, `flag` hanuman / sun, `color`, `coat`).
A chariot or a rider takes the middle of a 9:16 stage: one per shot. A chariot stands at x .5 (its horses reach far ahead);
it rolls in from x -.5 and leaves to 1.5, and the next shot on foot needs `"rides": null`. Two archers who draw their bows stand at x .18 and .84 with
`"scale": 0.85`.

**How a slaying is told (Narasimha, Durga Maa, Karna, Ravan).** Raise the weapon or open the pillar, let light fill the stage, let the
asura `stagger` and `exit_fade`, then show the calm after it: the god's `bless`, the devotee's `pranam`. Never a wound, blood,
claws on a body or a fallen body. For Karna: the chariot wheel in the ground, Arjun's `draw_bow`, then `kurukshetra` with `"calm": true` and nobody in it.
```json
{"id": "s05", "start": 18, "end": 22, "sky": "asur_hall", "transition_in": "slit", "set": [{"piece": "asur_hall"}, {"piece": "pillar", "x": 0.5, "at": 0.9}],
 "cast": [{"id": "narasimha", "type": "narasimha", "x": 0.5, "facing": "right", "actions": [{"t": 1.1, "do": "enter_fade"}, {"t": 2.0, "do": "roar"}]},
          {"id": "prahlad", "type": "prahlad", "x": 0.84, "facing": "left"}],
 "camera": {"move": "push", "amount": 0.05, "focus": [0.5, 0.55]}}
```

**Festival dress.** Gods and heroes wear it by themselves: a glowing halo, jewels, a flower garland, a flowing scarf. `"opts": {"halo": false}`
hides the halo (when a face stands in front of a big sun); `"rich": false` gives the plain older dress.

**Devotional opts** (on top of the people opts): `pose` stand / sit / sitg (on the ground) / lie (on the back; `lieAngle`,
`lieDy`) / lift / fly (`flyAngle`) / darshan / meditate / recline; `held` dhanush, gada, mountain, rock, chandrahas, axe,
shield, bow_x, shakti, herb_pouch, herb, shankh, chakra, padma (lotus), modak, kalash (amrit), pasha (noose), manuscript
(palm_leaf), trishul, damru, ring (anguthi), plus the library items; `heldBack` (an item in the far hand); `eyes` open / closed / half
(live eyelids; the `open_eyes` / `close_eyes` actions need it); `tilak` (true or "u"); `headwear` adds jata (the exile
top-knot), jata_bun (Shiva's matted bun; `jataLow` flattens it for a sage), peacock, bun, crescent, topknot.
Leave the rest (fourArms, wings, thirdEye, swordDown, heads, noFlip ...) to the type: each type sets its own.

**Darshan** (`"opts": {"pose": "darshan"}` on vishnu, shiva or krishna): the figure turns to face the viewer, arms on
their own pins (Vishnu's four arms with shankh, chakra, gada and padma; Shiva's abhaya hand and trishul; Krishna's flute
held across). A front-facing figure is never mirrored: `facing` is ignored. Use it for the one reverent hero frame of a
film (a blessing, an appearance), centred, with nothing crossing in front.

**Devotional actions:** `fly` `{t, do, to, y, dur}` (a glide with a gentle bob; any actor), `draw_bow` `{t, dur}`, `release`,
`throw` (the held item leaves the hand), `sit_up` `{t, dur}` (from lying to sitting), `open_eyes` / `close_eyes` `{t, dur}`,
`drop_ring` `{t, to, dur}` (the held `ring` slips from the hand, bounces and goes into the shot's `floor_crack`; with no crack
it comes to rest on the floor at x = `to`).

**Weapons and faces.** A standing or seated figure with a `gada`, `dhanush` or `bow` in hand raises and points with the free
hand by itself, and bows with the weapon at rest, so the weapon never crosses the face. Keep `strike` and `draw_bow` for
real fights. Two armed figures stand at least 0.4 apart.

**Devotional skies:** dawn (sunrise, first_light), predawn (before_dawn), moonlit (moonlight, moon), kshir (kshir_sagar, milk,
vaikuntha), kailash (himalaya_night, snow), lotus (lake), patal (patal_lok, underworld, cave).

**Devotional set pieces:** `lanka` (golden city on a three-peaked hill; x, y, scale), `lanka_hall` (throne-room wall and floor;
columns, frieze), `lanka_throne` (x, seat, stool), `parnakuti` (ashram, leaf_hut, panchavati), `banyan`, `flowers`
(count, x0, x1), `setu` (ram_setu, bridge; y = walking surface), `pushpak` (vimana; hangs and bobs), `himalaya`,
`dronagiri` (herbs, herbScale, glow), `herbs` (herb_field, sanjeevani), `herb`, `foreground` (fg, front; kind grass /
rocks / snow / shore / clouds / battle; replaces the stage lip), `shakti_bolt` (a glowing javelin flying between shot
seconds t0 and t1), `sunrise` (rising_sun; x, y, r), `big_moon` (full_moon), `birds` (count, x0, x1, y),
`shadow_ground` (for silhouettes), `milk_ocean` (kshir_sagar; y = first wave row, `lotus: false`), `kailash` (kailasa;
x, y = summit), `palace_door` (ram_door, door, dwar; x, scale), `lotus_lake` (lake, sarovar, pond; y = water line),
`patal` (patal_lok, underworld, naga_lok: the cavern under the earth with a far naga city, serpent pillars and gems; use it with
sky `patal`, it brings its own ground and front), `ring` (one large glowing ring; x, y = foot, scale), `ring_heap` (rings,
heap_of_rings: a thali heaped with rings that look alike; x, y, scale, count), `floor_crack` (crack, darar; x, scale).

**Show what the voice names.** When a line is about an object (a ring, a crack, a door), that object is on screen in that
shot. The story of Ram's ring, for example:
```json
{"id": "s06", "sky": "ember", "set": [{"piece": "lanka_hall"}, {"piece": "floor_crack", "x": 0.52}],
 "cast": [{"id": "ram", "type": "ram", "x": 0.28, "facing": "right", "opts": {"held": "ring"}, "actions": [{"t": 0.9, "do": "drop_ring"}]},
          {"id": "hanuman", "type": "hanuman", "x": 0.76, "facing": "left"}]}
{"id": "s08", "sky": "patal", "set": [{"piece": "patal"}, {"piece": "ring_heap", "x": 0.64}],
 "cast": [{"id": "hanuman", "type": "hanuman", "opts": {"pose": "stand"}, "x": 0.28, "facing": "right", "actions": [{"t": 0.5, "do": "point"}]}]}
```
An option such as `held` stays with the cast `id` in later shots: give Ram `"opts": {"held": "dhanush"}` (or `"none"`) when the
ring is gone.

**Respect rules (the engine and check_plan.py enforce them).** Deities, sages, divine serpents and vahanas (every type in
`respect.types` and `respect.animal_types` of the manifest: Ram, Lakshman, Sita, Hanuman and their exile looks, Vishnu,
Lakshmi, Garuda, Yama, Urmila, Nidra, Mohini, Luv, Kush, Valmiki, Shani, Shiva, Parvati, Ganesha, Krishna, Ketu,
Sheshnag, Vasuki, Rahu, Nandi, the mouse, the crow, Jatayu, Gajendra, Arjun, Karna, Durga Maa and
her lion, Narasimha, Prahlad) never `fall`, `trip` or `stagger`: check_plan.py FAILS the plan
and the engine skips the action with a warning. No comic beats, no mocking faces, nothing gory: Rahu's beheading is
told as the chakra flashing and a cut to Rahu and Ketu, never a wound. A god is never shown losing in a mocking way, and
a story is told from one named telling (see the GRANTH CHECK in SKILL.md).

**Pack 6 cast: faces, touch, gifts** (`engine/lib/bhakti6_cast.js`, names in `lib/bhakti6_cast.manifest.json`; test sheet
`examples/pack6_cast.plan.json`, render it in both sizes). Every name works in 9:16 and 16:9 and under every sky.
- **Mood** (`opts.mood`): `calm` (default, the old face exactly), `smile`, `laugh` (open mouth, the head shakes),
  `angry` (brows down, the head juts), `sad` (eyes lowered, the head bows), `fear` (wide eyes, small open mouth, leans
  back). Change it mid-shot with `{"t": 1.2, "do": "mood", "to": "angry"}` (eases over ~0.4 s). A mood set in a person's
  first shot stays until changed. Deities never show `fear` (`references/granth_canon.json` `never_mood`; check_canon.py
  fails it, the engine warns and keeps the face calm): for Krishna in the Damodara lila use `sad`. Works on the human
  and rakshasa faces, Hanuman / vanara and the library cast; figures drawn with live eyes or a beard change only the
  mouth (bearded faces show only the open-mouth moods). Not on front-facing darshan figures, Ganesha, Garuda,
  Narasimha or naga faces (the engine warns and ignores it).
- **Actions**: `sing` (mouth pulses, gentle sway; with a veena held it reads as kirtan), `weep` (`dur` default 2.0:
  head bows, a hand to the eyes, sobbing shoulders, mood sad, then back), `pour` (`dur` 2.4, `amount` 0-1: the held
  kalash tips and a water stream falls; abhishek: put the `shivling` piece where the stream lands, about +.27 x right of
  a right-facing pourer in 9:16 and about +.12 in 16:9). Three pair actions take `"with": "<cast id>"` (a person in the
  same shot): `embrace` (walks to 150 px gap and both hold; the partner is drawn in front), `carry` (walks in, bends,
  lifts: a child / small person sits on the hip and is carried when the carrier walks; give the partner
  `opts.pose: "lie"` to carry a lying body, e.g. Hanuman with Lakshman), `give` (`item`, e.g. `ring`, `padma`, `kalash`,
  `fruit`: the giver walks to a reach, the item passes hand to hand and the receiver keeps holding it). Start pairs at
  about .36 and .64 in 9:16 (.42 / .58 in 16:9: people are smaller there, so the same walk crosses less screen).
  embrace, carry, give, weep and pour count as big actions.
- **bee** (`type`, aliases bhramara, bhanwara, bumblebee): a small striped bee with fluttering wings, hovering at `y`
  (default .40). `opts.path`: `[[x,y], ...]` (fractions) flies a smooth loop through the points; `opts.loop` (s) sets
  the lap time. Put it near `flowers`, a `lotus` pond or a garden; any day sky.
- **arrow** piece (aliases baan, bana, shara, teer): `{"piece": "arrow", "x": .8, "y": .6}` is an arrow stuck at that
  point (quivers); add `x0`, `y0` and `t` to fly it from x0 to x at time t (`dur` .55, `arc` .05) and stick; `angle`
  tilts a stuck arrow; `stick: false` makes it fade instead. Time it right after a `release`. `held: "arrow"` puts one
  arrow ready in the hand (Arjun, Ram, kirata Shiva).
- **Camera `pan`**: `{"move": "pan", "from": .3, "to": .7}` slides across the stage (fractions .2-.8, default .38 to
  .62); use it on wide backdrops (himalaya, forest, kurukshetra). `rise` already existed.
- **Transition `petal`**: the new shot opens through a gold-edged lotus with drifting petals (1.25 s). Use it at most
  once or twice a film, on a darshan or a divine arrival.

**Hindi films:** `captions.mode "hindi"` (Tiro Devanagari cards, automatic band placement, `caption_modes.md`) and title
plates with `"title": {"hindi": "संजीवनी", "en": "...", "x": 0.5, "y": 0.08, "scale": 0.8}` (Yatra One on a toran
plate; `"font": "sans"` = Poppins Devanagari, `"shape": "arch"` = the plain arch).

Optional keys the engine also reads (leave them out unless needed): `end.at` (when the curtain starts closing; default
duration - 2.4 s), `captions.font` (`"cinzel"`; `"sans"` in hindi mode), a card's `pos` (`"high"` / `"low"`; hindi
also `"top"` / `"foot"` / `"base"`), a word's `accent` (hindi), an action's `dur`, a cast member's `y`, `scale`, `layer` (1 back row
at 0.72 size, 2 default, 3 front), `mount_opts`; a title's `x`, `y`, `scale` (`hindi`, `font`, `shape` for Devanagari
plates); a shot's `label` (a name printed on contact sheets), `board` (the second of the shot its storyboard still
shows) and `sfx` (written sound cues, below). Unknown keys are
ignored with a warning.

## Timing and pacing
- Anchor to the voice: a shot cut lands ~0.2 s before the first word of its line; an action lands on the word it
  illustrates ("stopped" -> `rear`, "elephants" -> `trunk_swing`).
- A visual change about every 2.6 s (a new shot, a big action or a camera beat). Never more than 7 s without one.
- Shots of 2-4.5 s; one camera move per shot.
- Joins: mostly cuts, about 1 in 3 a dissolve (on premium stages: mostly `glide`), **exactly one `slit`** (the reveal, usually on the "but" twist),
  `curtain_open` on the first shot, `end.curtain_close` at the end (it starts 2.4 s before the end, then the CTA).
- All caption cards end before the closing curtain starts.
- Act out only what the line says. If the story says someone never kneels, never give them `kneel`
  (`check_plan.py --forbid id:kneel`).

## How the sound pass reads the plan
`sfx_cues.py` turns the plan into sound cues, so a good plan also sounds right:
curtain_open / curtain_close -> curtain swoosh; cut -> short whoosh 2 frames early; dissolve and glide -> very soft swish;
pillar -> a swell and a deep hit as it splits; plant / pound -> thud;
slit -> a swell that ends on the reveal + whoosh; a title plate -> deep hit; raise_arm / point / bow -> small swish;
drop_ring -> swish, then a clack as the ring lands;
strike -> air chop (+ sword if the user has one); rear on a horse -> whinny + hooves; trunk_swing -> elephant trumpet;
fall / enter_drop -> thud; hung pieces -> rope creak; a rain or storm piece -> rain bed (+ storm wind when heavy or
at night) and thunder 0.3 s after each lightning flash (without one: night + 2 hung clouds -> storm beds + thunder);
fire or torch -> crackle bed; 2+ strikes in one shot -> battle boom; 3+ riders -> war horn; the last shot -> soft gong.
A kind with no file plays its `fallback` from `assets/sfx/sfx_map.json` (marked as a stand-in). A cue with nothing to
play is SILENT, and qa_score.py fails the film, so run `sfx_cues.py ... --plan-only` at the storyboard and get 0 SILENT.

**Written cues** add sounds the structure cannot guess (a conch on the word "dawn", a drone under a scene):
```json
"shots": [{"id": "s05", "...": "...", "sfx": [{"t": 0.06, "kind": "conch_dark"}, {"t": 0, "kind": "drone_tanpura", "end": 3.2}]}],
"sfx": {"cues": [{"t": 47.9, "kind": "conch", "desc": "Lakshman opens his eyes"}],
        "swap": {"title": "sitar", "lesson": "bell"}, "drop": ["fire_crackle"]}
```
A shot's `sfx` times are seconds from the shot start; `sfx.cues` are film seconds (anchor them to a word in words.json).
`end` stops a one-shot early or sets where a bed stops. `swap` makes planned cues of one kind play another, `drop`
leaves a planned kind out (listed in SOUND.md). Written cues play exactly the kind they name. check_plan.py checks every
kind and time. The same can be passed on the command line: `sfx_cues.py --cues cues.json --swap title=sitar --drop fire_crackle`.

**Indian instruments** (CC0, `assets/indian/`), for every katha; never placed automatically:
beds `drone_tanpura`, `drone_harmonium` (cue with an `end`; loops, dips under the voice); music phrases `bansuri`,
`sarangi` (up to 8 s with fades, dip under the voice; for a flight, night, grief, the moral line); moments `sitar` (a
title pluck), `conch` (a god arrives, dawn; it leads by 0.95 s so the call lands on the cue), `conch_dark` (an omen, a
demon), `bell` (a blessing, the lesson), `dhol` (a battle starts, 3 s), `tabla` (a journey, 4 s), `ghungroo` (a dance,
3 s). Beds and phrases dip 6 dB under the voice but are NOT held 20 dB under it like the music track, and QA's
music-under-voice check does not see them: put a bansuri or sarangi phrase between lines (or under a short line), not
under a long speech. A drone under the whole film can stand in for music: pass it as the music track (70 s long)
(`--music "$SKILL\assets\indian\drone_tanpura_a.ogg" --music-license "CC0 1.0"`).
