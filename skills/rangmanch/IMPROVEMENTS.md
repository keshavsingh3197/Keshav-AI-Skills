# Rangmanch improvements log

Each batch of films leaves the engine better (SKILL.md, "Improve the engine every time"). Newest first.

## 2026-12-31 (Bhakti Katha full granth audit, films 12-61)
- **Audit method proved.** Re-reading every row online (not only rows marked *(verify)*) found 106 unsupported details
  in 43 of 50 films, mostly small ones (folded hands, a smile, "ash", a leaf, a named river) and five folk scenes. Rule
  added to practice: a row written from memory is unverified until its exact verse is read.
- **`check_plan.py` warns on an inherited mount.** The engine keeps a figure on its first `rides` until a shot sets
  `rides: null`; a missed dismount left Indra on Airavata in Bal Hanuman. Now: `WARN s16/indra: still rides 'airavata'
  from its first shot; set rides to it again, or null to dismount`.
- **Second, independent pass checks order and doer, not only details.** Fresh readers given only the text found
  wrong sequence (Rantideva gave the water before his vow; Gandiva returned before the Pashupata), a wrong direction
  (Vrikasur fled "north"), and wrong doers; lines fixed in 23 films. Rule: after line fixes, a second reader who did
  not write the lines checks the story's order against the chapter.
- **`check_plan.py` fails shots written out of order.** Swapping script lines left shot blocks out of order in four
  films; `kplan.save()` does not sort, so those shots got the wrong line's timing. Now:
  `FAIL s10: comes after s11; put the shot blocks back in script order`.

## 2026-12-31 (Bhakti Katha batch 6)
- **Granth fidelity built in.** `scripts/check_granth.py` (every script line sourced in granth_check.md, closing lines
  only unsourced, no "mythology", `--publish` refuses *(verify)* places) and `scripts/check_canon.py` with
  `references/granth_canon.json` (each role's true figure, forbidden actions, granth basis). Found and fixed: a Karna
  line resting on a popular epithet; the Markandeya–Yama story (only a temple tradition) was dropped.
- **Sound library complete.** 13 CC0 recordings from Freesound: fire crackle, wood clack, low drums, rope creak, war horn,
  sword, cloth swish, and new kinds water_flow, birds_morning, wind, cow_moo, damru, splash. `sfx_cues.py` now places
  water, wind, birds, cow and damru automatically; fire also under bonfire/yajna/forge pieces.
- **Fixes.** `check_plan.py` counts `enter_fade` as a big action (as documented). The engine honours `rides` written
  inside `opts` (Indra in Bal Hanuman now rides Airavata, as in Valmiki).
- **Devotional pack 5** (`engine/lib/myth5.js`): Brahma (four faces, hamsa), Narada (veena), Indra (vajra, Airavata),
  Kamdev (sugarcane bow), Rati, Balaram (plough), Yashoda, Kirata and Shiva-as-Kirata, cow, calf, hamsa, boar, shivling,
  one-tusk elephant; Arjun empty-handed; garland on any figure. (See the pack's manifest for options.)
