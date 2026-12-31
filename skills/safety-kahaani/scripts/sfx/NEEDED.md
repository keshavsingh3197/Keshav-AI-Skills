# Sound effects for Raat Ki Kahaani / POV Safety

**Quickest:** `python fetch_sfx.py` downloads suitable free recordings for every empty folder from Wikimedia
Commons and writes the credits to `sfx/CREDITS.md`. Listen to them before a render goes out.

Drop real recordings (`.ogg`, `.wav`, `.mp3`, `.flac`) into the folder named for the sound. The renderer
(`sfx.py`) picks them up on the next render; nothing else to change. A folder with no file stays silent.
Use files you are allowed to use in YouTube videos (CC0 from Freesound, Mixkit, Pixabay sound effects, YouTube Audio
Library). Please avoid music tracks here; these are sound effects only. Clean recordings, without music under them,
work best.

**Already working** (from the CC0 files in Keshav-AI-Skills / Rangmanch): `rain`, `storm`, `thunder`, `knock` (soft
impact used as a knock). A better real door knock in `knock/` replaces it automatically.

| Folder | What to download | Length | Used in |
|---|---|---|---|
| `knock/` | knocking on a wooden door, 2–4 knocks | 1–3 s | RK-04 door, any door scene |
| `fire/` | fire crackling / building fire | 10–30 s loop | RK-02 fire |
| `siren/` | Indian police / fire siren passing | 3–8 s | RK-02, RK-03, RK-09 |
| `crowd/` | fair / market crowd, Indian mela ambience | 20–60 s loop | RK-07 mela |
| `river/` | river flowing / water current | 20–60 s loop | RK-05 river |
| `splash/` | someone jumping into water | 1–2 s | RK-05 |
| `traffic/` | highway traffic passing (distant) | 20–60 s loop | RK-09 expressway |
| `brakes/` | car tyres screeching / hard braking | 1–3 s | RK-09 |
| `crash/` | car collision (not a big explosion) | 1–3 s | RK-09 |
| `horn/` | Indian car / truck horn | 1–2 s | RK-09, highway scenes |
| `night/` | night crickets, quiet outdoors | 20–60 s loop | RK-03, RK-08, village / highway nights |
| `wind/` | cold winter wind outside | 20–60 s loop | RK-08 |
| `lift_hum/` | elevator interior hum / ventilation | 10–30 s loop | RK-06 lift |
| `lift_ding/` | lift arrival ding / doors opening | 1–2 s | RK-06 |
| `alarm_bell/` | lift alarm bell ringing | 2–4 s | RK-06 |
| `office/` | quiet office at night, AC hum | 10–30 s loop | RK-04 Papa's office |
| `hospital/` | hospital ward ambience, monitor beeps | 10–30 s loop | RK-08 |
| `phone_ring/` | mobile phone ringing | 2–4 s | phone calls |
| `door_open/` | door unlocking / opening | 1–2 s | door scenes |
| `cough/` | person coughing (adult or child) | 1–2 s | RK-08 smoke / gas |
| `glass/` | glass breaking | 1–2 s | future stories |

Keep a note of where each file came from in a `SOURCE.txt` inside its folder (site + link + licence).
