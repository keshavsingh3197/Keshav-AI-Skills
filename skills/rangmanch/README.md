# Rangmanch · रंगमंच

Short devotional katha films on a hand-made paper stage, in a 2D jointed cut-out style: flat paper figures with brass
pins, props on strings, a warm backlit stage, a curtain that opens and closes. Everything is drawn in code, so there
are no video-model credits.
Only sacred katha, told as the granths tell them: Shri Ram and the Ramayana, Hanuman ji, Shri Krishna and the
Bhagavata, the Mahabharata and the Gita, Mahadev and Mata Parvati, Ganesh ji, Durga Maa, Narasimha and Prahlad,
Vishnu and Lakshmi, Yama, Garuda and more, with front-facing darshan poses and the vanvas look. Hindi first: Hindi or
English voice; captions in Hindi Devanagari, Hinglish, English small caps or none. Ten full painted backgrounds
(Ayodhya, Ram's court, Patal Lok, Kurukshetra, Hiranyakashipu's hall and more; see
`engine/examples/stills/premium_stages.jpg`), Hindi title plates and CC0 temple instruments (tanpura, bansuri,
sarangi, conch, bells).

## Start with one line
> make a rangmanch katha about Prahlad and Narasimha

Claude asks all its questions in one message, then: script -> GRANTH CHECK (which granth, and where in it, each line
follows) -> voice -> word timing -> plan ->
**storyboard (it stops and waits for your OK)** -> render -> sound -> QA -> the final MP4 in 9:16, 16:9 or both.

## Setup on Windows 11
1. Install Node.js and ffmpeg once (skip what you have):
   `winget install OpenJS.NodeJS.LTS Gyan.FFmpeg`
   and Python 3.10+ if missing: `winget install Python.Python.3.12`
2. Put this folder where your agent finds skills:
   - **Claude Code:** `%USERPROFILE%\.claude\skills\rangmanch\`
   - **Google Antigravity:** `<your workspace>\.agents\skills\rangmanch\` (it reads `AGENTS.md`, which points to `SKILL.md`)
3. Check and install the Python part (edge-tts + faster-whisper, about 250 MB, into `%LOCALAPPDATA%\rangmanch\venv`)
   and the engine part (`npm install` in `engine\`: playwright-core, about 10 MB; it renders with your Google Chrome):
   ```powershell
   powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\.claude\skills\rangmanch\scripts\setup.ps1" -Install
   ```
   It prints READY / MISSING for each part. Whisper models are not downloaded here: Hindi timing uses
   `large-v3-turbo` (1.6 GB); Claude asks before any download. Only if there is no Chrome or Chromium at all does
   `-Install` add Chromium (about 150 MB) with `npx playwright-core install chromium`.

## What you need for a film
- **A voice.** Pick one per film:
  - **Gemini TTS** (natural Hindi and English voices). Set your key once in your own terminal:
    `setx GEMINI_API_KEY "<your key from aistudio.google.com>"` (open a new terminal after). Or route it through a
    local AnimStudio install so the key stays in that app.
  - Your own recording (one file per script line, or one file).
  - ElevenLabs (Claude asks before using credits), or a free edge-tts test voice for drafts.
- **Make Gemini your default** (optional): create `%LOCALAPPDATA%\rangmanch\voice.json` (never put a key in it):
  ```json
  {"engine": "gemini", "via": "api", "voice": "Orus", "model": "gemini-3.8-flash-tts"}
  ```
  With it, Claude offers Gemini first and others on the same skill still choose their own voice. AnimStudio users
  write `"via": "animstudio"` plus `"animstudio_cli"` (the CLI's .csproj path) and `"animstudio_user"`.
  `scripts\voice_gemini.py --show-config` shows what is in force.
- **A music track** (calm, longer than the film). Music cannot ship inside a skill, so bring your own or download one
  Claude suggests (Mixkit's free licence allows it in videos). For a katha, the bundled CC0 tanpura or harmonium drone
  can be the music bed.
- **Your handle** for the closing curtain.

## Folder
```
SKILL.md              the workflow and its gates (read by Claude Code; Antigravity via AGENTS.md)
AGENTS.md             pointer for Antigravity and other agents
references/           script_formula, plan_rules (the plan.json schema), look_rules (our numbers), caption_modes
scripts/              setup.ps1, catalog.py (every name the engine knows), voice_gemini.py, voice_edge.py, transcribe.py, make_cards.py, check_plan.py, music_pick.py,
                      sfx_cues.py (sound pass + master), qa_score.py, package.ps1
assets/sfx/           CC0 sound effects + CREDITS.txt + sfx_map.json (the sound kinds)
assets/indian/        CC0 Indian instruments (drones, bansuri, sarangi, sitar, conch, bells, dhol, tabla, ghungroo) + CREDITS.txt
engine/, library/     the renderer and the puppet/prop library (node engine/render.mjs plan.json ...);
                      engine/lib/ = the devotional packs, engine/fonts/ = the fonts and their OFL licences,
                      engine/examples/ = example plans and small stills
```

## Sound rules
- Only real recordings. The bundled ones are CC0 (credits in `assets/sfx/CREDITS.txt`).
- Every planned cue must sound: `qa_score.py` FAILS a film with a silent cue. A kind with no CC0 file of its own yet
  (wood clack, rope creak, cloth swish, low drums, sword, war horn) plays a close real stand-in from the bundle (a CC0
  clack, the deep boom, the chop, the swish), marked in `SOUND.md`. Fire has no file and no stand-in: drop it
  (`--drop fire_crackle`) or add your own. Add a CC0 file named `<kind>_something.ogg` to `assets/sfx/`, or pass your
  own local files (for example Mixkit downloads) with `sfx_cues.py --extra`. `assets/sfx/CREDITS.txt` lists CC0 files
  that fit each kind.
- Indian instruments (CC0, `assets/indian/`, credits there): tanpura and harmonium drone beds, bansuri and sarangi
  phrases, sitar, conch, dark conch, temple bells, dhol, tabla and ghungroo, as sound kinds you write into the plan.
- Final mix: music 20-26 dB under the voice while it speaks (aim 23) and never closer than 20 dB on any speech frame (within 10 dB of the voice's own level),
  -14 LUFS, true peak -1 dBTP, measured on the exported MP4.

## Credits
- Workflow ideas (one message of start questions, the script beats, a hard storyboard gate before rendering, a final score
  against measured ranges) were studied from public puppet-style skills; all text and code here are our own.
- Fonts (all SIL Open Font Licence 1.1, see `engine/fonts/FONTS.txt`): Cormorant Garamond, Cinzel,
  Tiro Devanagari Hindi (Hindi captions), Yatra One (Hindi title plates), Poppins (Devanagari, the sans option).
- Sound effects: `assets/sfx/CREDITS.txt`; Indian instruments: `assets/indian/CREDITS.txt` (all CC0).

## Make the ZIP
`powershell -ExecutionPolicy Bypass -File scripts\package.ps1` writes `..\rangmanch.zip` (venvs, node_modules,
renders, music and any Mixkit or other local-only file left out; the CC0 sounds, the fonts and small example stills go in).
