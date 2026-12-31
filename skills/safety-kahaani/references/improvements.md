# Improvements log

Every run that writes or renders stories improves **every area**: characters, visual style, sound, story/script,
and screens/packaging. Each improvement gets a line here (newest first). Look at the latest `qa_sheet.png` files first; fix the cause in the scripts, not by hand in one video.

| Date | Area | What changed | Why |
|---|---|---|---|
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

## Ideas waiting for a run
- Screens: big titles ("RAAT 1:00", the outro question) can sit on the wall clock (seen in RK-10 QA). Give titles a
  backing plate, or keep props out of the title band (y < 260).
- Sound: lift_ding, lift_hum, crowd, traffic, night, office, brakes, crash still empty; try again when Commons search is back.
- Thumbnail: try a two-face split (worried face vs. the danger) and check click-through against the single face.
- Lying-down poses look stiff (rot 70-80 on a standing figure); a proper lying pose would read better in hospital scenes.
- Choice screen could show a small icon for each option (e.g. phone, water) for viewers who skim.
- A short "previously" hook at the start of a story that follows on from another one.
