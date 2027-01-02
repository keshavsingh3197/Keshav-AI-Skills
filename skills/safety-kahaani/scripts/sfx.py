"""
Real recorded sound effects for the stories (never synthesised).

Where sounds come from, first match wins:
  1. sfx/<kind>/*.ogg|wav|mp3|flac in this repo — files the owner downloads (one folder per kind; see sfx/NEEDED.md)
  2. CC0 recordings that ship with the Rangmanch skill (Keshav-AI-Skills; rain, thunder, soft impact)
A kind with no file stays silent (the old voices-only rule), and the render log says which kinds were missing.

Scene keys (longform scenes):
  amb="rain"                      a bed looped under the whole scene; quiet under speech, a little up between lines
  fx=[("knock", 0.2), ("thunder", 1.5, -6)]   one-shots at seconds from the scene start, optional gain in dB
Scenes with rain= get amb="rain" automatically.
"""
import glob
import os
import subprocess
from functools import lru_cache

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LOCAL = os.path.join(os.getcwd(), "sfx") if os.path.isdir(os.path.join(os.getcwd(), "sfx")) else os.path.join(HERE, "sfx")
def _skill_dir():
    try:
        import engine
        if engine.LOCAL.get("rangmanch_sfx"):
            return engine.LOCAL["rangmanch_sfx"]
    except Exception:
        pass
    return os.path.normpath(os.path.join(HERE, "..", "..", "rangmanch", "assets", "sfx"))  # when it sits in skills/<name>/engine


SKILL = _skill_dir()

# kind -> files bundled with the Rangmanch skill (CC0, credits in that folder's CREDITS.txt)
BUILTIN = {
    "rain": ["rain_heavy_short.ogg", "rain_and_wind.ogg"],
    "storm": ["rain_and_wind.ogg"],
    "thunder": ["thunder_rumble.ogg"],
    "knock": ["thud_soft.ogg"],  # a real soft impact, played three times as a knock on a door
    "thud": ["thud_soft.ogg"],
    "fire": ["fire_crackle_ahriik.ogg"],
    "splash": ["splash_petenice.ogg"],
    "river": ["water_flow_burghrecords.ogg"],
    "wind": ["wind_crashoverride6.ogg"],
    "phone_ring": [os.path.join("..", "..", "..", "viral-2d-comedy", "assets", "sfx", "phone_ring.ogg")],  # CC0, comedy skill
    "crowd": [os.path.join("..", "..", "..", "viral-2d-comedy", "assets", "sfx", "amb_crowd.ogg")],       # CC0, India outdoor crowd
    "office": [os.path.join("..", "..", "..", "viral-2d-comedy", "assets", "sfx", "amb_indoor.ogg")],     # CC0, empty office room tone
}
# how a kind is played: bed level (RMS while someone speaks / between lines) or one-shot level and repeat pattern
BEDS = {"rain": (0.020, 0.042), "storm": (0.020, 0.045), "crowd": (0.015, 0.032), "traffic": (0.014, 0.028),
        "river": (0.017, 0.035), "night": (0.008, 0.018), "fire": (0.017, 0.038), "wind": (0.012, 0.025),
        "office": (0.007, 0.014), "hospital": (0.007, 0.014), "lift_hum": (0.008, 0.016)}
ONESHOT = {"knock": (0.20, (0.0, 0.28, 0.56)), "thunder": (0.18, (0.0,)), "thud": (0.15, (0.0,)),
           "siren": (0.08, (0.0,)), "horn": (0.10, (0.0,)), "brakes": (0.14, (0.0,)), "crash": (0.18, (0.0,)),
           "phone_ring": (0.08, (0.0,)), "door_open": (0.12, (0.0,)), "lift_ding": (0.10, (0.0,)),
           "alarm_bell": (0.07, (0.0,)), "splash": (0.16, (0.0,)), "glass": (0.12, (0.0,)), "cough": (0.10, (0.0,)),
           "dog_bark": (0.13, (0.0,))}
# background bed picked from the scene's background when a scene names none
BG_AMB = {"highway-dark": "night", "road-night": "night", "village-night": "night", "chowki": "night", "chowki-dawn": "night",
          "khet-night": "night", "khet-dusk": "night", "road-top-night": "night",
          "mela": "crowd", "mela-desk": "crowd", "river-dusk": "river", "river-evening": "river",
          "expressway": "traffic", "road-top": "traffic", "street-day": "traffic", "street-dawn": "traffic",
          "room-winter": "wind", "rooftop": "wind",
          "office-night": "office", "hospital": "hospital", "lift-dark": "lift_hum", "lift-lit": "lift_hum",
          "street-fire": "fire", "balcony": "fire", "building-ext": "fire"}
# keyword defaults for assets_more/* backgrounds that aren't explicitly listed in BG_AMB
BG_KEYWORDS = (
    (("aag", "fire"), "fire"),
    (("storm",), "storm"),
    (("waterfall", "river", "flood"), "river"),
    (("shaadi", "wedding", "market", "temple", "station", "platform", "school", "sports", "mela"), "crowd"),
    (("highway", "chauraha", "junction", "crossing", "road", "gali"), "traffic"),
    (("chhat", "roof"), "wind"),
    (("bank", "office", "class", "study"), "office"),
    (("raat", "night", "ramgarh"), "night"),
)


def bg_amb(bg):
    if not bg:
        return None
    if bg in BG_AMB:
        return BG_AMB[bg]
    low = bg.lower()
    # night-specific streets/lanes get night crickets unless they are clearly highway/traffic
    if any(w in low for w in ("raat", "night")) and not any(w in low for w in ("highway", "platform", "station")):
        return "night"
    for words, kind in BG_KEYWORDS:
        if any(w in low for w in words):
            return kind
    return None
EXT = ("*.ogg", "*.wav", "*.mp3", "*.flac", "*.m4a")
missing = set()


def files_for(kind):
    found = []
    for e in EXT:
        found += sorted(glob.glob(os.path.join(LOCAL, kind, e)))
    if not found:
        found = [os.path.join(SKILL, f) for f in BUILTIN.get(kind, []) if os.path.exists(os.path.join(SKILL, f))]
    return found


@lru_cache(None)
def load(path, sr):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    x = np.frombuffer(p.stdout, np.float32).copy()
    x -= x.mean() if len(x) else 0
    return x


def _rms(x):
    loud = x[np.abs(x) > 0.005]
    return float(np.sqrt(np.mean(loud ** 2))) if len(loud) else 0.0


def real_track(scenes, n, sr, duck):
    """Everything from recordings, on the film clock. duck: 0..1 per sample, 1 while someone speaks."""
    out = np.zeros(n, np.float32)
    for k, sc in enumerate(scenes):
        t0, dur = sc["t0"], sc["dur"]
        bg = next((l[1].split(":")[0] for l in sc.get("layers", []) if l[0] == "bg"), None)
        amb = sc.get("amb") or ("rain" if sc.get("rain") else bg_amb(bg))
        if amb:
            fs = files_for(amb)
            if not fs:
                missing.add(amb)
            else:
                x = load(fs[k % len(fs)], sr)
                i, m = int(t0 * sr), int(dur * sr)
                m = min(m, n - i)
                if m > 0 and len(x):
                    reps = int(np.ceil(m / len(x))) + 1
                    seg = np.tile(x, reps)[(k * 3 * sr) % len(x):][:m]
                    r = _rms(seg) or 1.0
                    lo, hi = BEDS.get(amb, (0.02, 0.04))
                    level = (hi - (hi - lo) * duck[i:i + m]) / r
                    fade = np.minimum(1.0, np.minimum(np.arange(m), np.arange(m)[::-1]) / (0.25 * sr))
                    out[i:i + m] += seg * level * fade
        for cue in sc.get("fx", []):
            kind, at = cue[0], cue[1]
            gdb = cue[2] if len(cue) > 2 else 0.0
            fs = files_for(kind)
            if not fs:
                missing.add(kind)
                continue
            x = load(fs[(k + int(at * 10)) % len(fs)], sr)
            x = x[: int(6 * sr)]
            if not len(x):
                continue
            target, pattern = ONESHOT.get(kind, (0.12, (0.0,)))
            g = target / (_rms(x) or 1.0) * 10 ** (gdb / 20)
            fl = min(len(x), int(0.1 * sr))
            x = x.copy()
            x[-fl:] *= np.linspace(1, 0, fl)
            for off in pattern:
                i = int((t0 + at + off) * sr)
                j = min(n, i + len(x))
                if 0 <= i < n:
                    out[i:j] += x[: j - i] * g * (1 - 0.4 * duck[i:j])
    return out
