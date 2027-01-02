---
name: rangmanch
description: >-
  Rangmanch (रंगमंच, "the stage") makes short DEVOTIONAL katha films (bhakti) in a rich 2.5D hand-made paper-theatre
  look: layered multi-plane parallax, grounded floor shadows, volumetric light shafts, warm fire bounce, divine darshan
  aura, jointed cut-out figures with brass pins, props hung on strings, painted temple-art backgrounds and a curtain
  that opens and closes, all drawn in code (no video-model credits). Every film tells a
  sacred katha as the scriptures tell it: Shri Ram and the Ramayana, Hanuman ji, Shri Krishna and the Bhagavata,
  the Mahabharata and the Gita, Mahadev and Mata Parvati, Ganesh ji, Durga Maa, Narasimha and Prahlad, Vishnu and
  Lakshmi, with darshan poses and CC0 temple sounds (tanpura, bansuri, conch, bells). Hindi first: voice in Hindi or
  English; captions in Hindi Devanagari, Hinglish, English small caps or none. Writes the script, checks every line
  against a named granth (Valmiki Ramayana, Ramcharitmanas, Bhagavata Purana, Mahabharata, Shiva Purana, Devi
  Mahatmya ...), voices it (Gemini TTS by default where this computer is set up for it, the user's own recording,
  ElevenLabs after a yes, or a free edge-tts test voice), times every word, plans the shots, shows a storyboard and
  STOPS, then renders, adds real sound and music, masters to -14 LUFS and scores the final MP4. 9:16, 16:9 or both.
  Windows 11 first; works in Claude Code and Google Antigravity. Use for "make a rangmanch katha about ...",
  "devotional story video", "bhakti katha film", "Ramayana / Krishna / Hanuman / Shiva katha short", "puppet
  katha", "kathputli style katha", or a sacred story the user wants in this look.
---

# Rangmanch

A devotional katha studio. **One line from the user -> one message of questions -> script -> GRANTH CHECK -> voice ->
word timing -> plan -> storyboard (STOP for OK) -> render -> sound -> QA score -> MP4.** Ten steps; say which one you are on.

| need | command (from the skill folder) |
|---|---|
| is this computer ready? | `scripts\setup.ps1` (add `-Install` after a yes) |
| every name the engine knows (cast, stages, actions, sounds) | `scripts\catalog.py` (`--only stages`, `--json`) |
| is the plan valid? | `scripts\check_plan.py plan.json` (`--list` for the shot list) |
| voice (Gemini default) | `scripts\voice_gemini.py script.txt --out voice\ --lang hi` (`--show-config`, `--count`) |
| storyboard stills | `node engine\render.mjs plan.json --stills 1 --no-video --out out\x.mp4` |
| final film | `node engine\render.mjs plan.json --out out\film_silent_9x16.mp4` then `scripts\sfx_cues.py` |
| score it | `scripts\qa_score.py <film>.mp4 --plan plan.json --sound sound\loudness.json` |

`SKILL_DIR` = the folder this file is in. On Windows (PowerShell) set once per session:
```powershell
$SKILL = "<SKILL_DIR>"
$PY = "$env:LOCALAPPDATA\rangmanch\venv\Scripts\python.exe"   # made by setup.ps1
```
Run every Python script as `& $PY -I -X utf8 "$SKILL\scripts\<name>.py" ...`. Make one project folder per film
(for example `D:\Films\<katha>\`) and keep every file of that film in it. Give the user full paths.
Tell the user which step they are on ("Step 3 of 10: voice") and what you need from them next.

## What this skill makes
Only devotional katha: the lives, leelas and teachings of Bhagwan, the devi-devtas and their bhakts, as the granths
tell them. Speak of them as sacred and true to the scriptures: say **katha**, **leela**, **prasang**; never call
them "myth", "legend", "mythology" or "fiction", and never present them as made up.
Not this skill: history of kings and wars, folk tales, fables, fiction, politics, or comedy. When asked for one, say
in one line that Rangmanch makes devotional katha only, and offer a katha close to the request (a story of valour ->
Hanuman ji at Lanka; a story of friendship -> Krishna and Sudama).

## Hard rules
1. **One message with all the start questions.** Never drip questions one by one.
2. **GRANTH CHECK before any voice.** Every line follows a named granth with its place; nothing from memory alone,
   no invented dialogue or events, no folk or TV additions, no story that has only a temple (sthala) telling (step 3).
   `check_granth.py <film>` must print GRANTH OK; nothing is published while a place is still marked *(verify)*
   (`--publish`).
3. **Never spend ElevenLabs credits without a yes in chat** (say the character count first). Gemini TTS: say the
   request and character count (`voice_gemini.py ... --count`) before generating; ask first when it runs on a key the
   user has not set as this computer's default voice (no voice.json), since that may be a paid key. Never print, log
   or write any API key; keys live only in the environment or inside AnimStudio.
4. **STORYBOARD GATE: render stills, show them, STOP. No final render until the user says OK.**
5. **Ask before any install or download over ~500 MB** (whisper large-v3 ~3 GB, medium ~1.5 GB).
6. Sound is never synthesised: real recorded effects from `assets/sfx` and temple instruments from `assets/indian`
   (all CC0) or the user's own files; music is a real track the user supplies (or a CC0 tanpura / harmonium drone
   from `assets/indian`). Never code-made beeps or tones.
7. The CTA on the closing curtain is the user's own handle. Never name or imitate another channel.
8. **Reverence, always.** Bhagwan, devi-devtas, rishis, divine serpents and vahanas never fall, trip, stagger, play
   comic beats or wear mocking faces; nothing is gory, even an asura's end (show the light, the pillar, the blessing,
   not the wound). Feet of the divine are never pointed at the viewer in a slight; a bhakt bows (`pranam`) to them.
   `check_plan.py` FAILS a blocked action on any figure under the respect rules.
9. **Characters as the granth describes them.** Brahma with four faces on his hamsa, Ganesha Ekadanta with his mouse,
   Yama dark with noose on his buffalo, Indra with the vajra on Airavata, Narada with his veena, Shiva blessing with the open
   hand (abhaya) while the trishul stays still. `references/granth_canon.json` lists every role, its true figure and its granth basis;
   `check_canon.py plan.json` FAILS a wrong figure when the true one exists and WARNS on a stand-in. Add a role
   there (with its basis) before using a new character.

## Step 0: setup (first time on a computer)
`powershell -ExecutionPolicy Bypass -File "$SKILL\scripts\setup.ps1"` prints READY / MISSING for Node, Playwright
(engine), Chrome, ffmpeg, Python, the venv, edge-tts, faster-whisper, the cached whisper models and the optional
Gemini voice. Missing parts: say the size (Python packages ~250 MB, engine `npm install` ~10 MB, Chromium ~150 MB only
when there is no Chrome) and ask, then run it again with `-Install`. Missing Node or ffmpeg: give the printed
`winget` line and ask the user to run it.

## Step 1: the start questions (send exactly one message)
1. **Katha:** which prasang (for example "Hanuman ji finds Ram's ring in Patal", "Prahlad and Narasimha",
   "Krishna lifts Govardhan"), your own script, or a recording you already have? And which granth to follow, if you
   have one in mind (else I pick the classic telling and name it).
2. **Voice language:** Hindi or English?
3. **Captions:** Hindi (Devanagari), Hinglish (Hindi in Roman letters), English small caps, or none?
   (`references/caption_modes.md`)
4. **Voice:** Gemini TTS (natural Hindi and English voices; your own Gemini key or AnimStudio), your own recording,
   ElevenLabs (uses your credits, I ask first), or a free test voice? **If this computer has a voice.json with
   `"engine": "gemini"` (check with `voice_gemini.py --show-config`), Gemini is the default: say so in the question
   ("Voice: Gemini (your default) unless you want another").**
5. **Format:** 9:16, 16:9 or both?
6. **Length:** 30-60 s (default 45 s).
7. **Music:** a bhajan-style instrumental you have the rights to, or the bundled CC0 tanpura / harmonium drone
   (the default), or I suggest 2-3 to download (Mixkit). Music cannot ship inside the skill.
8. **Your handle** for the closing curtain.

Anything skipped gets the default (Hindi voice, Hindi captions, 9:16, 45 s, tanpura drone; voice: Gemini where
voice.json says so, else own recording); say which defaults you used.

## Step 2: script
Write it with `references/script_formula.md`: an opening of 4 s or less that draws the viewer into the katha, the
prasang told simply and faithfully, the turn where grace or bhakti shows itself (at 60-80 %), one line of the
teaching (the bhav of the katha, ideally a line or its sense from the granth), and the CTA. Words = seconds x 2.1.
One spoken line per text line in `script.txt`; `{pause 0.6}` adds a pause. Use the respectful forms (Shri Ram,
Hanuman ji, Mata Sita, Bhagwan Shri Krishna, Mahadev). Show it and **wait for the user's final wording** (they own
the script).

## Step 3: GRANTH CHECK
Write `granth_check.md`: one row per line | what the line says | the granth, kand / skandha / parva / adhyay (and
the verse or doha when you have it) | verdict keep / fix / drop. Read the source; do not answer from memory. Tellings
differ (who said what, which herb, how many heads), so keep **one granth per film** and say so at the top ("follows
Ramcharitmanas, Sundar Kand"); a line from another granth says so in the script ("as the Valmiki Ramayana tells it
..."). A line that no named granth supports is fixed or dropped, never voiced; the hook and closing teaching are the
only lines without a place (`check_granth.py` allows "teaching"/"jaikara" only in the last three lines). A well-known bhakti-tradition telling
that is not in the main granth (for example a lok-parampara prasang sung in kathas) is named as such in the row and
in the hand-over. Show the table and the changes.

## Step 4: voice (one file per line, with the exact text)
- **Gemini TTS:** `voice_gemini.py script.txt --out voice\ --lang hi` (`--voice Orus` by default; also Charon, Kore,
  Puck, Leda, Fenrir and the other Gemini voices; `--style "..."` is the delivery note, default a devout, unhurried
  kathavachak). First run it with `--count` and tell the user the number of requests (free-tier keys have a small
  daily limit). The route comes from `voice.json` (`--show-config` prints it, never a key):
  - `animstudio`: through the local AnimStudio app's `tts-batch`, so the key stays inside AnimStudio.
  - `api`: straight to Gemini with `GEMINI_API_KEY` from the environment. If it is missing, ask the user to set it
    themselves (`setx GEMINI_API_KEY ...` in their own terminal, then a new shell); never ask them to paste a key in chat.
  It writes the same files as the test voice, and keeps a `.gemini_cache\` so a re-run only voices changed lines.
- **Own recording:** ask for one file per script line (`parts/01.m4a` + the line's text), or one file for the whole script.
- **ElevenLabs:** count characters, ask "This uses about N credits. OK?", generate only after yes.
- **Free test voice:** `voice_edge.py script.txt --out voice\ --voice hi-IN-MadhurNeural` (English:
  `en-US-ChristopherNeural`, rate -12 %). Tell the user it is a test voice.
- Names said wrongly get a respelling for the voice only, with either voice script: `--say "Prahlad=Prahlaad"`
  (captions and words.json keep the script's spelling; `parts\NN.say.txt` shows what was voiced). Check every divine
  name and place this way before the storyboard: a mispronounced name of Bhagwan is not acceptable.

## Step 5: word timing and captions
- edge-tts: `words.json` already has the timings.
- Gemini: `words.json` has exact line times but ESTIMATED word times (`"timing": "estimated"`): fine for the
  storyboard; before the final render run `transcribe.py voice\voice.wav --lang hi --script script.txt --out voice\words.json`.
- A recording: `transcribe.py voice.wav --lang hi --script script.txt --out voice\words.json`
  (Hindi uses the cached `large-v3-turbo`; `medium` or `large-v3` only after asking about the download).
- Hindi cards: `make_cards.py --words voice\words.json --script script.txt --mode hindi --accent "राम हनुमान संजीवनी"
  --out captions.json` (the divine names and key nouns, most important first): 2-4 word cards split only on spaces, no
  card starting on को/ने/में or ending on तो/और/के, the danda dropped, one gold accent word a card. Captions render in
  Tiro Devanagari Hindi and place themselves where no figure is.
- Hinglish or English: `make_cards.py ... --mode hinglish` (or `en_smallcaps`). The script gives the text, the voice
  gives the times. 2-5 words a card, new card after punctuation.

## Step 6: plan
**Scene plan first** (`references/scene_plan.md`): from the granth passage, list every place the story moves
through, give each its own backdrop, sky and time of day, and block who stands where, before writing any shot.
In a kplan `make_plan.py` this is `f.place(...)`, and every shot says `place=`. `check_scenes.py <film>` warns on a
shot that is "nowhere" (only hills, trees, flowers), a line naming a place its shot does not show, fewer than three
places, a figure cut off at the edge; `check_scenes.py --all <films>` finds films that look alike.
Write `plan.json` with `references/plan_rules.md` (the fixed schema, library names, pacing). `catalog.py` prints
every name this engine accepts (skies, cast, animals, set pieces, the 10 painted stages and their formats, actions,
sound kinds), so pick names from it instead of guessing. Anchor every shot cut and action to a spoken word from
`words.json`. Then: `check_plan.py plan.json` must print PASS (`--forbid id:action` for things the katha must never
show, e.g. `ravan:pranam` in a telling where he never bows).
Build the film from the painted stages in `plan_rules.md` ("Premium stages"); the cast and poses are in
"Devotional cast". Darshan (`"pose": "darshan"`, Vishnu, Shiva or Krishna facing the viewer, never mirrored) is the
one reverent hero frame of a film. For the vanvas years use `ram_exile` / `lakshman_exile` (jata, bark cloth, no
crown). Devanagari place names go on title plates (`"title": {"hindi": "लंका"}`). Sounds the structure cannot guess
(a conch on "dawn", a temple bell on darshan, a tanpura bed under a scene, `"swap": {"title": "sitar"}`) are written
into the plan's `sfx` (plan_rules.md, "Written cues").
Then `check_canon.py plan.json`: every deity, sage and vahana drawn with its true figure (Hard rule 9).
(`check_plan.py --sheet` is only for test sheets such as a cast line-up: it skips the film-only rules.)

## Step 7: STORYBOARD GATE
`node "$SKILL\engine\render.mjs" plan.json --stills 1 --no-video --out out\film_silent.mp4 --size 9x16`
(`--stills N` = N stills per shot). It writes `out\storyboard.jpg` (contact sheet) and `out\storyboard\sNN.png`,
and prints engine warnings: fix every warning in plan.json. Look at the sheet yourself first: a rider who should be
on foot (add `"rides": null`), figures on top of each other, a hung piece over the title plate, anything that would
look disrespectful (a divine figure cut off at the head, a back turned at darshan). Then show the sheet and the shot
list (`check_plan.py plan.json --list` prints it: time, join, sky, who is on stage, the words said).
Ask: "OK to render, or what should change?" **Stop here. Do not render the film until the user says OK.**
Notes come back: edit plan.json, check it, make stills again (`--shot s05` redoes one shot).
Also run `sfx_cues.py plan.json --extra <map> --work sound\ --plan-only`: it must print **0 SILENT**. Every cue sounds.
If a story needs a sound the library lacks, download a CC0 recording (Freesound, licence read on the sound's own page),
trim and peak-normalise it to OGG as `assets/sfx/<kind>_<maker>.ogg`, add the kind to `sfx_map.json` and a line to
`CREDITS.txt`. Never Mixkit/Pixabay files inside the skill (they may be used in a video, not redistributed).

## Step 8: render (only after OK)
`node "$SKILL\engine\render.mjs" plan.json --out out\film_silent_9x16.mp4 --size 9x16` (and again with
`--out out\film_silent_16x9.mp4 --size 16x9` for "both": the same plan, the engine re-lays the stage). Rendering takes a
few minutes; run it in the background. The encoder is H.264 CRF 21 **capped at 4 Mbit/s** with BT.709 colour tags: the
paper grain alone would cost about 15 Mbit/s, so the cap keeps a 54 s film near 28 MB with no visible banding.
`--maxrate 6M` keeps more grain (~42 MB); `--maxrate 0` removes the cap (`look_rules.md`, "Encoding").

## Step 9: sound
Pick music by measurement when the user has several tracks: `music_pick.py "<folder>\*.mp3" --min-length <film s>`.
Then:
```
sfx_cues.py plan.json --video film_silent.mp4 --voice voice\voice.wav --words voice\words.json
  --music <track> --music-start <s> --music-source "<title, artist, link>" --music-license "<licence>"
  --out <name>_9x16.mp4 --work sound\
```
It places real sounds on transitions, actions, weather and shot starts, ducks the music under the voice (20-26 dB under
while speaking, aim 23, and never closer than 20 dB on any speech frame), masters to -14 LUFS / -1 dBTP and measures
the exported MP4. A kind with no file plays its fallback (a marked stand-in); a cue with nothing to play is SILENT, and
`--strict` stops before mixing. The user's own local sounds go in with `--extra map.json`; they are never copied into
the skill. Cues written in the plan's `sfx` play too; `--cues cues.json` adds more on the film clock, `--swap
title=sitar` and `--drop fire_crackle` change or leave out planned kinds (all listed in SOUND.md). Temple sounds
(CC0, `assets/indian`): beds `drone_tanpura`, `drone_harmonium`; phrases `bansuri` (Krishna), `sarangi`; moments
`sitar`, `conch` (Vishnu, dawn, the start of battle at Kurukshetra), `conch_dark`, `bell` (darshan, aarti), `dhol`,
`tabla`, `ghungroo`. Placed automatically (2026-12-31): `fire_crackle` under fire/yajna/forge pieces, `water_flow`
by rivers and lakes, `wind` on Himalaya/Kailash/snow, `birds_morning` at sunrise in ashram or forest, `cow_moo` when a
cow or calf is on stage, `damru` when Shiva enters (enter_fade). Also on hand: `splash`, `sword`, `war_horn`,
`drums_low`, `wood_clack`, `cloth_swish`, `rope_creak`. The default music bed:
`--music "$SKILL\assets\indian\drone_tanpura_a.ogg" --music-source "tanpura drone, assets/indian (CC0)" --music-license "CC0 1.0"`.
The master limits the voice's peaks just enough that loudnorm stays LINEAR (one gain, no pumping) and lands on -14.0;
SOUND.md says the mode and how many dB the limiter took.
For "both", run it once per video (`--video out\film_silent_16x9.mp4 --out <name>_16x9.mp4 --work sound_16x9\`).

## Step 10: QA and hand-over
`qa_score.py <name>_9x16.mp4 --plan plan.json --sound sound\loudness.json`. Fix every FAIL and run it again. It FAILS on
any silent cue and on music closer than 20 dB to the voice on any speech frame, and WARNS on stand-in sounds.
Hand over: the MP4 path(s), the QA score, the granth the film follows, `granth_check.md`, `SOUND.md` (loudness numbers,
music licence, the 5 moments to check with headphones) and `CREDITS.txt`. Never say "it sounds good": Claude cannot listen.

## Running a daily series

A whole channel series made with this skill (scripts, granth checks, plans, the production tools, autopilot and the
hand-off) lives in [`projects/omkar-shiv-bhakti/`](../../projects/omkar-shiv-bhakti/HANDOFF.md): Bhakti Katha on
OMKAR SHIV Bhakti. Start there to continue it or to copy its set-up for another series.

## Improve the engine every time
Every film or batch leaves the engine better. Whatever the storyboard could not show truly (a stand-in figure, a
missing prop, a bug, a sound with no file), fix at least one thing in the engine or library before the next batch,
test-render it, and log it in [`IMPROVEMENTS.md`](IMPROVEMENTS.md) (date, what, why, which films it fixes). Re-board the
films it touches. `check_canon.py` WARN lines are the to-do list.

## Known limits (say them)
- No crowd cheer yet (a CC0 one waits for someone to listen for spoken words); `splash` is a low-fi recording.
- Granths differ in details; each film follows the one named in its GRANTH CHECK, and the hand-over says which.
- Gemini word times inside a line are estimated until transcribe.py runs; edge-tts is a test voice; whisper's Hindi
  spelling can be rough (the script supplies the caption text, so only timing depends on it).
