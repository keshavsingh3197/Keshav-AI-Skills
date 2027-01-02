# Formats

## Bodo: silent comedy (built: `scripts/silent.py`, `toon.py`, `props.py`) - MAIN SERIES

16:9, 1920x1080, 24 fps, 3-8 min, no words at all. Title card -> the want shown in pictures (inserts) -> 5-7 chapters
of escalating physical gags (YouTube chapters from `beats.txt`) -> warm ending with a friend -> "THE END / Bodo will be
back!" card. Music beds under the action, silence before the big gags, real CC0 effects on every hit. Episodes can
later be joined into 20-30 min compilations ("Bodo's kitchen disasters") with no extra drawing work.

Why it scales: one beat JSON (~250 lines) per episode, the rig/props/sets are reused, a new set or prop is added once and
reused forever, and `check_episode.py` stops repeats.


## Race Shorts (built: `scripts/race.py`)

9:16, 30-45 s, no voice. Hook (2.6 s, all racers at the start + question) -> countdown 3-2-1-GO on a real beep
recording (4 s) -> race (winner's run is ~11 s of video; slow motion / fast forward badge; camera follows the leader,
zooms so ~5 racers stay on screen; racers behind the camera show an arrow with the gap) -> photo finish freeze when two
finish within 0.06 s -> results (6.5 s) -> "Which race next?" end card with 3 ideas (3 s).

Maths: finish time = distance / top speed (flying start). The clock is real seconds.

Ideas to keep the series fresh (check each with `check_unique.py`): fastest birds (level flight vs dive), sea animals,
insects per body length, dog breeds, big cats, slowest animals (time-lapse), cars by decade, trains, planes, space
(planets orbiting), sports balls (fastest serve, kick, pitch), human records by sport, animals vs vehicles.

## Animal Battle Shorts (dropped: the owner makes animal content elsewhere)

9:16, 30-40 s, no voice. Two original animal characters face each other; 5 stat cards fill in one by one with sourced
numbers (weight, bite force, speed, armour/size, special skill), a bar fills for each side, then a verdict card
"ON PAPER: <winner>" with the honest reason and "What do you think?". No fighting animation, no wounds: it is a
comparison, not violence. Reuses `racers.py` rigs (add idle poses), `audio.py`, the end card and localisation.

To build: `battle.py <slug>` reading `battles/<slug>.json` {a, b, stats[{label, a, b, unit, source, higher_wins}],
verdict, reason}.

## How Does It Work? (planned, weekly long video)

16:9, 4-6 min, simple English voice (Gemini TTS through AnimStudio, like the other skills), burned-in captions +
subtitle files. Code-drawn diagrams that build step by step (GPS, planes, locks, internet, fridges). Every claim has a
source; script checked line by line like Rangmanch's granth check. One 45 s Short cut from each.
