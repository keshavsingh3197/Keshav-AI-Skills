# Rangmanch improvements log

Each batch of films leaves the engine better (SKILL.md, "Improve the engine every time"). Newest first.

## 2027-01-02 (pack 7: 2.5D depth, lighting, shadows & multi-plane parallax)
- **Full 2.5D visual upgrade (`engine/lib/bhakti7_depth25d.js`), backward-compatible with every existing plan.**
  Every film now renders as a layered 2.5D miniature / shadow-theatre stage automatically (disable or scale per plan
  with `plan.look.depth25d = false` or `0..1.5`, default `1.0`):
  - **Multi-plane stereo parallax** (stage-safe on painted floors: back `0.90` on stages / `0.80` on open skies,
    hang `0.92`, back cast `0.95`, hero cast `1.00`, foreground `1.18`, out-of-focus foreground bokeh `1.35`) plus a
    gentle horizontal breathing drift so depth planes glide smoothly on every shot.
  - **Grounded two-layer floor contact shadows** beneath every standing, seated, kneeling, mounted, and flying actor
    (wide directional projected shadow + tight contact AO core under feet; fades smoothly when airborne or rising from
    a trapdoor).
  - **Inter-plane atmospheric depth & lighting:** peripheral backdrop recession (`multiply`) + warm/cool horizon mist
    between Layer 0 and the cast, soft floor-plane light pool, slanted volumetric light shafts (sunbeams/moonlight),
    animated golden/silver specular water shimmer on Ganga/Yamuna/ocean/Kshir Sagar scenes, dynamic flickering warm
    firelight on yajna/fire/diya scenes (projected onto both the floor and nearby figures), and serene radial divine
    `tejas` aura + slow-breathing rays behind darshan deities.
  - **Sculpted 2.5D figure shading:** per-actor directional key-to-shadow gradient + bottom foot ambient occlusion
    clipped inside `castPass` before the rim edge, plus theatrical side-wing depth framing and 1.35x-parallax
    out-of-focus foreground bokeh motes/embers.
- **Clean kplan metadata handling.** Added `places`, `estimated_timing` (`KNOWN.plan`) and `place`, `lines`, `upto`,
  `from` (`KNOWN.shot`) in `engine/js/stage.js`, eliminating harmless unknown-key warnings on every kplan render;
  also preserved `plan.look` in `normalizePlan()`.
- **Verified visually & by metrics** across 16:9 and 9:16 stills (`kevat`, `vaman_bali`, `ajamil`, `ganga_avataran`,
  `sanjeevani`) and a 4 s video benchmark (~22.9 ms/frame draw, 62.4 ms/frame effective with 3 workers; luma and
  corner vignette ratios stay cleanly inside QA bounds).

## 2027-01-01 (re-plan of films 10-61, people of the katha, bhakti naming)
- **All 52 draft films re-planned scene by scene.** Every shot now names a place from a per-film places table, each
  place with its own look and time of day. Sweep after: 0 FAIL, 0 look-alike pairs (from 4), and the "nowhere"
  shots and missed place names gone from films 10-61; the 15 films still warning were read by hand and each
  remaining warning is text-true (a goddess named before she reaches earth, a place spoken of from elsewhere).
- **People of the katha only.** `lib/bhakti6_people.js` redresses the plain figure types (villager, messenger, sage,
  king, warrior, queen) in dhoti, pagdi, sari, jata and tilak; caps, plumed helmets, checks and green/teal robes are
  mapped to katha dress. Re-planners also recoloured every green/teal robe and replaced helmeted "devas" with Indra
  or crowned kings. Rule in `references/look_rules.md`.
- **No "myth" anywhere.** Sanatan katha is not myth: lib files, examples, stills and docs renamed myth -> bhakti
  (bhakti1..bhakti6). Only the rules that ban the word still contain it.
- **Hindi words, not Urdu.** 15 unpublished scripts had Urdu loanwords (हज़ार, ज़ोर, आवाज़, जहाज़...) changed to
  Hindi (सहस्र, बल, ध्वनि, नौका); voices are read by the autopilot from per-film `accent.txt` as well as its table.
- **check_scenes reads the real line.** Shot ids are only a count, so one `upto` split shifted every later shot onto
  the wrong line. kplan now writes `lines`, `upto` and `from` on each shot, and the check reads only the words that
  shot speaks. A sea shore counts as a shore, and figurative oceans (भवसागर, कृपासागर) are not places.
- **Engine gaps the re-planners hit** (closest true look used for now): no Surya figure, ashoka or kadamba or arjuna
  tree, goddess temple, forge, paduka, umbrella and kamandalu, Shiva's bow, Varuna's pasha; no flying pose for kings
  or Garuda; women cannot sit; the 16:9 palace_gate and ram_court always draw a night sky; the lotus lake and milk
  ocean fill the floor so people stand in water; Parvati's built-in sari is green; Ravan's ten heads crowd 9:16.

## 2026-12-31 (pack 6: scene plan, places, Shiva's trishul)
- **Trishul redrawn and held.** The owner saw that the trishul looked wrong and did not stay in Shiva's hand. The old
  head (a leaf-shaped centre prong, side prongs sweeping back) is now the traditional trishul: a straight spear-point
  centre prong, side prongs curving out and then rising to their own points, a gold collar, and the damru tied below
  the head (`M2.trishul`, lib/bhakti2.js). The hand round a trishul or plough shaft is now a closed fist with finger
  creases (`fistArt`, lib/bhakti5.js), in the side view and in darshan. The trishul joins the plough, veena and sugarcane
  bow in staying upright whatever the arm does; on `strike`/`throw` it tips its prongs forward, then comes back.
  Before, a raised arm swung the prongs backwards behind his head.
- **Scene plan before shots.** `references/scene_plan.md`, `f.place(...)`/`place=` in kplan, and
  `scripts/check_scenes.py`. The first check of all 61 films found 23 with more than a quarter of their shots
  "nowhere" (only hills, trees and flowers), 61 lines naming a place their shot did not show, and 4 look-alike pairs.
- **Ten new place stages** (lib/bhakti6_places.js): vraj_gokul, yamuna_bank, ganga_ghat, swarga, yajna_shala, kedarnath,
  forest_deep, cave, kara_griha, rajmahal_inner (with `simple` for Vidura's house); `time` day/dusk/night on most.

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
- **Devotional pack 5** (`engine/lib/bhakti5.js`): Brahma (four faces, hamsa), Narada (veena), Indra (vajra, Airavata),
  Kamdev (sugarcane bow), Rati, Balaram (plough), Yashoda, Kirata and Shiva-as-Kirata, cow, calf, hamsa, boar, shivling,
  one-tusk elephant; Arjun empty-handed; garland on any figure. (See the pack's manifest for options.)
