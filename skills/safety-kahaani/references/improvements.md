# Improvements log

Every run that writes or renders stories improves the generator by at least one thing and adds a line here (newest
first). Look at the latest `qa_sheet.png` files first; fix the cause in the scripts, not by hand in one video.

| Date | What changed | Why |
|---|---|---|
| 2026-12-31 | Choice screen: cards moved up to y 330-690, badge smaller at y 785 | The narrator's caption covered the "YA" badge (seen in RK-05..07 QA sheets) |
| 2026-12-31 | `--stills` now draws each scene's longest caption | Caption overlaps were only visible after a full render |
| 2026-12-31 | `storyboard.py` uniqueness check + `--topics` list | Owner rule: every story must be a new concept |
| 2026-12-31 | `fetch_sfx.py` fills empty sound folders from Wikimedia Commons with credits | Most sound kinds had no file, so those cues were silent |
| 2026-12-31 | Props/backgrounds: kitchen, khet-dusk, cabin-day, snake, balti, auto, dinner_table, khamba, earbuds, heater, gas_smell | New stories needed new places and objects |

## Ideas waiting for a run
- Thumbnail: try a two-face split (worried face vs. the danger) and check click-through against the single face.
- Lying-down poses look stiff (rot 70-80 on a standing figure); a proper lying pose would read better in hospital scenes.
- The doctor and the mother share a look at small size; give the doctor a stethoscope.
- Choice screen could show a small icon for each option (e.g. phone, water) for viewers who skim.
- A short "previously" hook at the start of a story that follows on from another one.
