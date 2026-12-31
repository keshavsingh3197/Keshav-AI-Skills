# Brief: Rangmanch devotional katha scripts (OMKAR SHIV Bhakti channel)

You are writing ready-to-voice Hindi katha scripts for short paper-theatre films made with the Rangmanch skill
(the `rangmanch` skill in Keshav-AI-Skills, `skills/rangmanch`). Template of a finished one: govardhan/script.txt and
govardhan/granth_check.md — match that quality and format exactly.

For EACH katha assigned to you, create the folder <slug>/ with three files:

## 1. script.txt
- Hindi (Devanagari), simple spoken Hindi, devout and warm (a kathavachak telling it). One spoken line per text line.
- 150-185 words in total (it is voiced at ~1.65 words/s, so the film stays under 2 minutes). Each line 4-12 words.
- Beats: line 1 = an opening under 4 s that draws the viewer in; then the katha told completely and faithfully, one
  moment per line; the TURN (where grace/bhakti shows itself) at 60-80 % of the lines; then one line of teaching
  (ideally a short Sanskrit phrase/shloka from the granth or the Gita, followed by its sense in Hindi); last line a
  jaikara such as "जय श्री कृष्ण।" / "जय श्री राम।" / "जय माता दी।" / "ॐ नमो नारायणाय।".
- `{pause 0.5}` inside a line adds a pause (use 2-4 times, before the turn and the teaching).
- Respectful forms always (श्री राम, माता सीता, हनुमान जी, भगवान श्री कृष्ण, महादेव, माँ दुर्गा, भगवान विष्णु).
  Never say myth/legend/kahani-kaalpanik; say katha, leela, prasang.
- No gore, no wounds, no blood, no killing described graphically: an asura's end is told as light, the Devi's/Bhagwan's
  power, and liberation. Nothing comic or irreverent.
- Every line must be showable with the engine's figures and scenery: read _catalog.txt (every name the engine
  knows) and `skills/rangmanch/references/plan_rules.md` (sections "Devotional cast",
  "Devotional set pieces", "Premium stages"). If a figure does not exist (e.g. no Kartikeya, no Indra figure, no
  Narad as a named type), keep that person in words only, or use a generic type (sage for a rishi/Narad, villager,
  woman, child, king, queen, old_man, boy) — say which in shots.md.

## 2. granth_check.md
Same table format as the Govardhan one: | # | line (sense, in English) | granth, place | verdict |.
- READ the source text online (WebFetch) before writing; do not rely on memory. Good sources: vedabase.io (Bhagavata
  Purana, e.g. https://vedabase.io/en/library/sb/7/8/ ; Bhagavad Gita https://vedabase.io/en/library/bg/2/47/),
  valmikiramayan.net or valmiki.iitk.ac.in (Valmiki Ramayana), sacred-texts.com (Mahabharata, Ganguli; Markandeya
  Purana / Devi Mahatmya), wisdomlib.org (Puranas, Devi Mahatmya), ramcharitmanas sources (e.g. hindi text sites,
  gita press pages) for Ramcharitmanas doha/chaupai.
- Name ONE main granth at the top and the chapter/verse for every line. A detail that is popular but NOT in the named
  granth must either be dropped or marked "popular tradition, not in <granth>" in the row and avoided in the script
  unless it is central (then say "कथा परंपरा में..." in the line itself).
- List at the end the URLs you actually read.

## 3. shots.md
One row per script line: line number | sky | set pieces | cast (catalog type names, e.g. `vishnu` with
`"pose": "darshan"`, `gajendra`, `crocodile` with `bite: true`, `sage`, `villager`) | action ideas (from the catalog's
actions: pranam, bless, bow, raise_arm, point, walk, startle, nod, speak, fly, roar, enter_fade, exit_fade, draw_bow, release...).
Use the premium stages (palace_gate, ayodhya, ram_court, katha_box, patal_shaft, vasuki_court, ring_mountain,
yuga_wheel, kurukshetra, asur_hall) where they fit; otherwise classic pieces (hills, banyan, river, lotus_lake,
milk_ocean, kailash, himalaya, parnakuti, flowers, sunrise, big_moon, birds, clouds, rain, storm, palace, hut, lamp...).
Mark the one darshan frame (vishnu/shiva/krishna `"pose": "darshan"`) if the katha has one.

Report back: for each katha, the folder, the word count, the main granth, and anything you dropped or flagged.
Do not voice, render, install or upload anything. Write only inside <your slugs>/.
