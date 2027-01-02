# Improvements log

Every run that writes or renders stories improves **every area**: characters, visual style, sound, story/script,
and screens/packaging. Each improvement gets a line here (newest first). Look at the latest `qa_sheet.png` files first; fix the cause in the scripts, not by hand in one video.

| Date | Area | What changed | Why |
|---|---|---|---|
| 2027-01-01 | Characters | Distinct eye shapes per character (`eyes`: `big` for kids, `almond` with upper lash for women, `narrow` for men/elders/officials, `round` for youth), `sleep=True` closed eyelids for sleeping/unconscious actors, and raised `cover` pose hands to the crown | All eyes looked identical; unconscious Dadaji in RK-08 was wide-eyed; `cover` hid the face |
| 2027-01-01 | Visual style | Added `high_beam=True` wide blinding glare cone in `vehicles.py` and let `glow` layers render over fog (`draw_world`), plus flickering warm fire glow on lit `angithi` scenes in RK-08 | RK-09's "HIGH BEAM = SAFED DEEWAAR" had no visible beam glare in fog; RK-08 winter room looked flatly lit |
| 2027-01-01 | Sound | Added Freesound CC0 1.0 fallback in `fetch_sfx.py`, mapped `crowd` and `office` to bundled CC0 comedy SFX, added `room-winter`→`wind` and keyword bed defaults (`bg_amb`) for `assets_more` backgrounds, and downloaded + audited CC0 files for all 6 remaining empty kinds (`brakes`, `crash`, `traffic`, `night`, `lift_ding`, `lift_hum`) | 8 sound kinds were still empty (including `brakes`, `crash`, `traffic` needed by RK-09 and `night` by RK-08); now 25/25 kinds have real recordings (0 empty) |
| 2027-01-01 | Story | Fixed RK-08 Dadaji defaulting to `happy` while unconscious in Scenes 2–3 (now `sad` + `sleep=True`, `rot=88`), added Dadaji to hospital Scene 10 for continuity and centred him on the pillow in Scenes 10/11/13; added high-beam fog-bounce glare to RK-09 Scene 2 | Stills check caught Dadaji smiling wide-eyed during CO poisoning and missing in Scene 10 |
| 2027-01-01 | Screens | Moved outro title up (`y=160`→`65`) to stay clear of cast heads, and centred the last card on odd-count lesson (`steps`) screens | Outro titles touched/crowded heads (RK-08/10/11); 5-step lesson cards left an awkward empty right half |
| 2026-12-31 | Graphics | New `vehicles.py`: detailed car (wheel arches, 5-spoke rims, door/handle lines, wing mirrors, lights, plate) in five views: side, front, rear, top, three-quarter; night beams and hazards; 3x supersampled | Owner: the car did not look good, "from any type of angles they should be looking good" |
| 2026-12-31 | Graphics | Auto-rickshaw redrawn (rounded yellow fabric hood, narrow nose with one headlight, small front wheel, handlebar, bench, mirror); detailed lorry and fire engine with a split-out ladder | Old auto read as a van; trucks were boxes |
| 2026-12-31 | Graphics | Flipped vehicles keep plates and "HORN OK PLEASE" readable (labels drawn after the mirror) | Text came out mirrored when a vehicle faced left |
| 2026-12-31 | Visual style | Car interior: B/C pillars, door panels with handles and window switches, rear defogger, parcel shelf, rear headrests and belts, grab handles, cabin-light housing; front seats with bolsters and headrest posts; new `belts` layer (seatbelts over Papa and Mummy); dashboard with A-pillars, sun visors, rear-view mirror, vents, hazard button, full steering wheel with spokes, lit GPS phone | Cabin was three plain shapes |
| 2026-12-31 | Graphics | Every prop is anti-aliased: `draw_prop` measures what a prop draws, draws it at 2x in just that box, blends see-through parts properly and shrinks it | Props had jagged 1x edges |
| 2026-12-31 | Graphics | Props redrawn: bucket/balti (ribs, rim, lugs, highlight/shade, ripple), immersion rod (handle, power lamp, steam), puppy (jointed legs + paws, muzzle, eye shine, angry hackles), torch (ribbed body, switch, chrome head, two-layer beam), stool, water bottle, kite (bamboo spine, bow, tail, sagging string), angithi (feet, iron band, air holes, hot cores, dead ash when unlit), boom barrier (counterweight, lamp, STOP disc), stick | Props looked like placeholder shapes |
| 2026-12-31 | Visual style | Buildings and streets redrawn (window frames + sills, facades, AC units, shop shutters, streetlights, pavements, road markings); overhead `road-top` backgrounds | Owner: buildings and roads should look better too |
| 2026-12-31 | Visual style | Camera: low/high angle, Dutch tilt (static or animated), over-the-shoulder back view, overhead shots | Owner asked for good camera angles |
| 2026-12-31 | General | `gallery.py` contact sheets (backgrounds, props, car views, cast + feet) and a whole-catalogue frame regression | Weak drawings were only found inside finished videos |
| 2026-12-31 | Characters | Legs + footwear for every outfit (trousers/shoes, pyjama/chappal, frock/kids' shoes); saree falls to the ankle; feet planted while breathing, swing on `walk`; `sit` hides legs, automatic in car (`cabin*`) scenes | Owner: "where is foot?" Bodies ended at the hem whenever a full figure showed |
| 2026-12-31 | Characters | Distinct looks (`LOOKS` in longform.py): face shapes (oval/square/chubby), hair (side, curly, bald, braid, bob), hair colour, beard/stubble, cap+badge, helmet colour, shawl, walking stick, nose pin, hoops | Owner: everyone had the same face and haircut |
| 2026-12-31 | Visual style | RK-36 stairwell: feet placed on the stair line; floor sign moved clear of the handle | Characters floated beside the stairs |
| 2026-12-31 | Graphics | Title plate: soft dark band behind story/outro titles | Titles sat on the wall clock (RK-10 QA) |
| 2026-12-31 | Graphics | `("glow", x, y, r, colour, k[, flicker])` light layer (lamp pools, phone light on faces, fire flicker) | Scenes were flat-lit; night scenes had no light sources |
| 2026-12-31 | Graphics | New props `lamp_swing`, `cracks` (animated), `debris`, `pillow`, `table_open`; backgrounds `flat-quake`, `stairwell4` (stairwell sign takes a floor) | Earthquake story needed them; reusable for any disaster scene |
| 2026-12-31 | Characters | New moods `angry` (heavy brows over the eyes, flush, gritted teeth) and `relief` (closed happy eyes); new pose `cover` (hands over head) | Only worried/shock/happy/sad/pain existed; arguments and relief looked the same |
| 2026-12-31 | Screens | Lesson card fits 7-8 steps (tighter rows) above the caption; stills now split captions like the render | 8-step card ran into the caption |
| 2026-12-31 | Story | `storyboard.py --check` pacing: scene > 28 s, same place + framing 3 scenes running, < 2 choices past 5 min, > 11 min | Owner: up to 10 min allowed, but never boring |
| 2026-12-31 | Story | RK-09: inspector push-in, morning pull-back (fixed a same-shot stretch); RK-36 earthquake: 3 choices, a reveal after each, light beats | Pacing check findings; first long-form story |
| 2026-12-31 | Characters | Doctor gets a white coat (lapels, pocket pen) + stethoscope (`coat`/`stethoscope` style keys) | Doctor and mother looked alike at small size |
| 2026-12-31 | Visual style | 0.3 s smoothstep cross-fade between story scenes (`cut: True` keeps a hard cut) | Every scene change was a hard jump |
| 2026-12-31 | Screens | Choice card sits on a blurred, darkened frame of the scene before it | Flat dark screen lost the story's place and mood |
| 2026-12-31 | Screens | Captions that would wrap to two lines auto-split into timed one-line pieces (`fit_captions`) | 129 captions across RK-01..35 wrapped; two lines can't be read in a glance |
| 2026-12-31 | Story | `storyboard.py --check`: hook on a character line, no narrator mid-story, max 4 chunks a speech, choice + lesson present | Dialogue-first rules were only in docs, not checked |
| 2026-12-31 | Sound | `fetch_sfx.py` whole-word matching + `avoid` lists; real fetch of empty kinds | Dry-run picks were wrong (clown laugh as alarm bell) |
| 2026-12-31 | General | Choice screen: cards moved up to y 330-690, badge smaller at y 785 | The narrator's caption covered the "YA" badge (seen in RK-05..07 QA sheets) |
| 2026-12-31 | General | `--stills` now draws each scene's longest caption | Caption overlaps were only visible after a full render |
| 2026-12-31 | General | `storyboard.py` uniqueness check + `--topics` list | Owner rule: every story must be a new concept |
| 2026-12-31 | General | `fetch_sfx.py` fills empty sound folders from Wikimedia Commons with credits | Most sound kinds had no file, so those cues were silent |
| 2026-12-31 | General | Props/backgrounds: kitchen, khet-dusk, cabin-day, snake, balti, auto, dinner_table, khamba, earbuds, heater, gas_smell | New stories needed new places and objects |
| 2026-12-31 | Graphics | Snake redrawn: tapered body from a 34-point spine, blotches with pale rims, belly line, shaped head, slit eye, flicking forked tongue | Snake was a plain tube |
| 2026-12-31 | Screens | Rooms dressed (flat, winter room, hospital, bathroom, office, corridor, kitchen): ceiling falloff, corner shade, cornice, skirting, contact shadow, curtains, door frames, switchboards, plants, rugs, tube lights | Rooms looked flat next to the dressed car cabin |
| 2026-12-31 | Graphics | Props drawn 2x inside their own box (`draw_prop`), see-through shapes composited per shape | Prop edges were jagged; flames lost their drawing on RGBA layers |
| 2026-12-31 | Characters | New cast: `dadi` (white saree, bun, glasses), `teacher` (green saree, bob, hoops), `driver` (cap, stubble) with their own Gemini voices | Grandmother/teacher/driver were played by mummy/aurat/ajnabi and looked alike |
| 2026-12-31 | Characters | Seated poses: `sit: "chair"` (lap, knees, shins, feet) and `sit: "floor"` (cross-legged, body lowered); `sit: True` stays legless for cars/bikes | 6 of 10 writers reported sitters reading as short people standing |
| 2026-12-31 | Characters | Lying actors (`rot`) get a layer big enough for the feet; walking stick hidden when lying; `jerk` (seizure jolts) now works in long-form | Lying legs were cut off; seizure scenes could not shake |
| 2026-12-31 | Story | `stories_more/` + `assets_more/` loaders and a writer brief (`stories_more/README.md`): 10 parallel writers added 50 stories (RK-37..86) and ~70 backgrounds/props without touching core files | One 500 KB stories.py could not take parallel writers |
| 2026-12-31 | Story | Push-in camera framing on 12 older stories' repeated same-place scenes | `--check` pacing warnings; now 0 across 86 stories |

## Ideas waiting for a run
- Graphics: still plain: khamba box, peephole, pillow, pills, iron rod, dupatta, earbuds, shuttle.
- Graphics: auto, lorry and fire engine have only a side view; add front/rear views like the car.
- Characters: a side/profile view (walking across the frame looks flat with a front-facing body).
- Graphics: a real flower-pot prop falling (RK-36 uses debris chips); a lit "LIFT BAND" display.
- Thumbnail: try a two-face split (worried face vs. the danger) and check click-through against the single face.
- Lying-down poses still look stiff (rot 70-80 on a standing figure); a proper lying pose would read better. Batch e has an `e-fits` lying-actor prop worth folding into the engine.
- Impact font draws the rupee sign as a box; ship a font with it or keep using "Rs".
- Choice screen could show a small icon for each option (e.g. phone, water) for viewers who skim.
- A short "previously" hook at the start of a story that follows on from another one.
