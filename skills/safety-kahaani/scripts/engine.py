"""
Rendering engine for the POV safety-dilemma Shorts series (KESHAV ANIM FF, 12:30 IST slot).

An episode is plain data (see episodes.py): scenes of kind story / choice / steps / outro, each with
voice lines.  This module turns one episode into  out/<slug>/short.mp4  +  schedule_meta.json  +  qa_sheet.png.

Voices come from edge-tts, which sends the narration text to Microsoft's online TTS service.
"""
import asyncio
import hashlib
import json
import math
import os
import re
import subprocess
import time
import wave
from pathlib import Path

import edge_tts
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
TTS_CACHE = OUT / "tts"
W, H, FPS, SR = 1080, 1920, 30, 44100
FONTS = Path("C:/Windows/Fonts")
O = "#2a1a12"
YEL = "#ffd23f"
HANDLE = "@keshav-anim-ff"
SYNTH_FX = False  # generated sound effects/music bed; off: they sound fake

MADHUR, SWARA = "hi-IN-MadhurNeural", "hi-IN-SwaraNeural"
VOICES = {  # key -> (voice, pitch, rate)
    "narr": (MADHUR, "+0Hz", "+8%"),
    "mummy": (SWARA, "+0Hz", "+8%"),
    "beta": (MADHUR, "+30Hz", "+12%"),
    "papa": (MADHUR, "-8Hz", "+4%"),
    "beti": (SWARA, "+45Hz", "+10%"),
    "caller": (MADHUR, "-14Hz", "+18%"),
    "dost": (MADHUR, "+20Hz", "+14%"),
    "ajnabi": (MADHUR, "-20Hz", "+6%"),
}

_fonts = {}


def F(name, size):
    k = (name, size)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(str(FONTS / name), size)
    return _fonts[k]


# =========================================================================== TTS + timeline
def tts(text, voice_key, path, tries=4):
    voice, pitch, rate = VOICES[voice_key]
    part = path.with_suffix(".part")
    for attempt in range(1, tries + 1):
        try:
            asyncio.run(edge_tts.Communicate(text, voice, rate=rate, pitch=pitch).save(str(part)))
            if part.stat().st_size > 0:
                part.replace(path)
                return
        except edge_tts.exceptions.EdgeTTSException as e:
            print(f"  tts attempt {attempt} failed for {path.name}: {type(e).__name__}")
        time.sleep(3 * attempt)
    raise RuntimeError(f"TTS failed after {tries} attempts: {path.name}")


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0


# Gemini TTS cast: prebuilt Gemini voice + default delivery per character key. Lines may override the delivery.
GEMINI_CAST = {
    "narr": ("Orus", "calm, serious Hindi documentary narrator, clear and trustworthy"),
    "mummy": ("Kore", "Indian mother, natural conversational Hindi"),
    "papa": ("Charon", "Indian father in his fifties, natural conversational Hindi"),
    "beta": ("Puck", "Indian college boy, natural conversational Hindi"),
    "beti": ("Leda", "Indian girl of about ten, natural conversational Hindi"),
    "caller": ("Algenib", "smooth, pushy fraud caller pretending to be a bank officer, fast Hindi"),
    "dost": ("Fenrir", "Indian college boy, loud and careless, natural conversational Hindi"),
    "ajnabi": ("Algieba", "Indian man in his thirties, fake-friendly and soft, natural conversational Hindi"),
}
def _local_cfg():
    """Per-computer settings: kahaani.local.json beside the stories (not committed), overridden by KAHAANI_* env vars."""
    cfg = {}
    for base in (Path.cwd(), ROOT):
        f = base / "kahaani.local.json"
        if f.exists():
            cfg = json.loads(f.read_text(encoding="utf-8"))
            break
    for k in ("animstudio_cli", "animstudio_user", "rangmanch_sfx", "youtube_channel"):
        if os.environ.get("KAHAANI_" + k.upper()):
            cfg[k] = os.environ["KAHAANI_" + k.upper()]
    return cfg


LOCAL = _local_cfg()
ANIMSTUDIO_CLI = Path(LOCAL.get("animstudio_cli", "../Keshav-AnimStudio-AI/backend/AnimStudio.YouTubeCli/AnimStudio.YouTubeCli.csproj"))
ANIMSTUDIO_USER = LOCAL.get("animstudio_user", "")  # AnimStudio owner user id (not a secret): lets the app use its key pool


def _line_parts(line):
    voice_key, spk, text, chunks, *rest = line
    return voice_key, spk, text, chunks, (rest[0] if rest else None)


def gemini_batch(requests):
    """requests: list of (path, text, voice_key, style). Speaks the missing ones in one AnimStudio CLI call."""
    todo = [r for r in requests if not r[0].exists() or r[0].stat().st_size == 0]
    if not todo:
        return
    out_dir = todo[0][0].parent
    job = [dict(id=p.stem, text=text, voice=GEMINI_CAST[k][0], style=style or GEMINI_CAST[k][1], lang="hi")
           for p, text, k, style in todo]
    job_path = out_dir / "_batch.json"
    job_path.write_text(json.dumps(job, ensure_ascii=False), encoding="utf-8")
    extra = []
    if os.environ.get("POV_TTS_MODEL"):  # e.g. gemini-3.8-flash-lite-tts when the main model's daily quota is used
        extra += ["--model", os.environ["POV_TTS_MODEL"]]
    if os.environ.get("POV_TTS_LIMIT"):
        extra += ["--daily-limit", os.environ["POV_TTS_LIMIT"]]
    res = subprocess.run(["dotnet", "run", "--no-build", "--project", str(ANIMSTUDIO_CLI), "--", "tts-batch",
                          "--user", ANIMSTUDIO_USER, "--in", str(job_path), "--out-dir", str(out_dir), *extra],
                         capture_output=True, text=True, encoding="utf-8", errors="replace")
    report = [l for l in (res.stdout + res.stderr).splitlines() if l.startswith(("OK", "FAIL", "SKIP", "ERROR", "  speech"))]
    print("\n".join("  gemini: " + l for l in report))
    missing = [p.name for p, *_ in todo if not p.exists()]
    if missing:
        raise RuntimeError(f"Gemini TTS produced no audio for {len(missing)} line(s); see the gemini: lines above. "
                           "Add the key as AnimStudio setting Ai:Secrets:gemini-tts, or render a preview with POV_VOICE=edge.")


def build_timeline(scenes, backend=None):
    """backend: 'gemini' (default, via AnimStudio) or 'edge' (explicit preview only)."""
    backend = backend or os.environ.get("POV_VOICE", "gemini")
    cache = TTS_CACHE / backend
    cache.mkdir(parents=True, exist_ok=True)
    plan = []
    for sc in scenes:
        for line in sc["lines"]:
            k, spk, text, chunks, style = _line_parts(line)
            model = os.environ.get("POV_TTS_MODEL", "")
            ident = f"{backend}|{GEMINI_CAST[k] if backend == 'gemini' else VOICES[k]}|{style}|{text}" + (f"|{model}" if model else "")
            ext = ".wav" if backend == "gemini" else ".mp3"
            plan.append((cache / (hashlib.sha1(ident.encode()).hexdigest()[:14] + ext), text, k, style))
    if backend == "gemini":
        gemini_batch(plan)
    else:
        for p, text, k, _ in plan:
            if not p.exists() or p.stat().st_size == 0:
                tts(text, k, p)

    t, i = 0.0, 0
    for si, sc in enumerate(scenes):
        cur = 0.15 if si == 0 else 0.3
        sc["voice"] = []
        for line in sc["lines"]:
            k, spk, text, chunks, _ = _line_parts(line)
            pcm = decode(plan[i][0])
            i += 1
            dur = len(pcm) / SR
            total = sum(len(c) for c in chunks)
            acc, ch = 0, []
            for c in chunks:  # caption chunk timing proportional to its length
                ch.append((cur + dur * acc / total, cur + dur * (acc + len(c)) / total, spk, c))
                acc += len(c)
            sc["voice"].append(dict(start=cur, dur=dur, pcm=pcm, key=k, chunks=ch))
            cur += dur + sc.get("gap", 0.25)
        sc["vo_end"] = cur
        sc["dur"] = cur + sc.get("hold", 0) + 0.35
        sc["t0"] = t
        t += sc["dur"]
    return t


# =========================================================================== backgrounds
def _glow(im, box, colour, strength=120, blur=160):
    g = Image.new("L", (W, H), 0)
    ImageDraw.Draw(g).ellipse(box, fill=strength)
    g = g.filter(ImageFilter.GaussianBlur(blur))
    return Image.composite(Image.new("RGB", (W, H), colour), im, g)


def night_window(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill="#6b4329", outline=O, width=6)
    d.rectangle((x0 + 25, y0 + 25, x1 - 25, y1 - 25), fill="#16213d")
    d.ellipse((x1 - 135, y0 + 65, x1 - 65, y0 + 135), fill="#f4e7b0")
    for fx, fy in [(0.2, 0.2), (0.38, 0.38), (0.25, 0.7), (0.55, 0.62), (0.8, 0.8)]:
        x, y = x0 + fx * (x1 - x0), y0 + fy * (y1 - y0)
        d.ellipse((x - 4, y - 4, x + 4, y + 4), fill="#cfd8ff")
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    d.line([(mx, y0 + 25), (mx, y1 - 25)], fill="#6b4329", width=14)
    d.line([(x0 + 25, my), (x1 - 25, my)], fill="#6b4329", width=14)


def kitchen_bg(daylight=False):
    im = Image.new("RGB", (W, H), "#e7b170")
    d = ImageDraw.Draw(im)
    for y in range(0, 1160, 96):
        d.line([(0, y), (W, y)], fill="#cf9655", width=4)
    for x in range(0, W, 96):
        d.line([(x, 0), (x, 1160)], fill="#cf9655", width=4)
    night_window(d, (90, 180, 470, 580))
    if daylight:
        d.rectangle((115, 205, 445, 555), fill="#9fd3f0")
        d.ellipse((330, 240, 410, 320), fill="#fff3b0")
        d.line([(280, 205), (280, 555)], fill="#6b4329", width=14)
        d.line([(115, 380), (445, 380)], fill="#6b4329", width=14)
    d.rounded_rectangle((560, 110, 1050, 470), 20, fill="#8a5632", outline=O, width=6)
    d.line([(805, 110), (805, 470)], fill=O, width=6)
    for x in (780, 830):
        d.ellipse((x - 9, 300, x + 9, 318), fill="#e0b25a", outline=O, width=3)
    d.rectangle((560, 560, 1050, 585), fill="#6b4329", outline=O, width=5)
    for i, c in enumerate(["#c0392b", "#f1c40f", "#27ae60", "#e67e22", "#8e44ad"]):
        x = 600 + i * 90
        d.rounded_rectangle((x, 490, x + 60, 560), 10, fill=c, outline=O, width=4)
        d.rectangle((x + 8, 478, x + 52, 495), fill="#4a3424", outline=O, width=3)
    d.rectangle((0, 1150, W, 1215), fill="#4e3a2e")
    d.line([(0, 1150), (W, 1150)], fill=O, width=6)
    d.rectangle((0, 1215, W, H), fill="#9a643a")
    for x0 in (25, 385, 745):
        d.rounded_rectangle((x0, 1260, x0 + 310, 1880), 16, fill="#a8703f", outline=O, width=6)
        d.rounded_rectangle((x0 + 140, 1300, x0 + 170, 1380), 8, fill="#e0b25a", outline=O, width=3)
    d.rounded_rectangle((400, 1095, 920, 1160), 14, fill="#2c2c30", outline=O, width=6)
    for x in (450, 870):
        d.ellipse((x - 18, 1110, x + 18, 1146), fill="#bdbdbd", outline=O, width=4)
    return _glow(im, (140, -300, 940, 700), "#fff1c9")


def room_bg():
    im = Image.new("RGB", (W, H), "#6f8fb5")
    d = ImageDraw.Draw(im)
    for x in range(0, W, 70):
        d.line([(x, 0), (x, 1400)], fill="#6886ad", width=18)
    night_window(d, (80, 200, 420, 600))
    d.rectangle((600, 260, 900, 470), fill="#e9d8b4", outline=O, width=8)  # wall photo
    d.ellipse((700, 300, 800, 400), fill="#c98352", outline=O, width=4)
    d.rectangle((0, 1400, W, H), fill="#8a5a3a")
    for y in range(1400, H, 80):
        d.line([(0, y), (W, y)], fill="#77492c", width=4)
    # bed
    d.rounded_rectangle((430, 960, 1100, 1260), 30, fill="#7a4a2e", outline=O, width=6)
    d.rounded_rectangle((390, 1200, 1100, 1430), 24, fill="#ece5d3", outline=O, width=6)
    d.rounded_rectangle((700, 1120, 990, 1230), 40, fill="white", outline=O, width=6)
    d.rounded_rectangle((390, 1300, 1100, 1520), 24, fill="#c0504d", outline=O, width=6)
    # side table + socket
    d.rounded_rectangle((50, 1190, 340, 1480), 14, fill="#9a643a", outline=O, width=6)
    d.rectangle((40, 1170, 350, 1200), fill="#7d4f2c", outline=O, width=5)
    d.rounded_rectangle((180, 1030, 260, 1110), 10, fill="#f4f4f4", outline=O, width=5)
    for x in (205, 235):
        d.ellipse((x - 6, 1062, x + 6, 1074), fill="#333")
    return _glow(im, (500, 700, 1300, 1500), "#ffd9a0", 90, 180)


def _sky(d, top, bottom, y1):
    a, b = np.array(Image.new("RGB", (1, 1), top).getpixel((0, 0))), np.array(Image.new("RGB", (1, 1), bottom).getpixel((0, 0)))
    for y in range(0, y1, 4):
        c = tuple(int(v) for v in a + (b - a) * (y / y1))
        d.rectangle((0, y, W, y + 4), fill=c)


def road_bg(night=True):
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    _sky(d, "#0b1029" if night else "#6fc2ef", "#26335e" if night else "#cdeefc", 1160)
    if night:
        d.ellipse((780, 140, 880, 240), fill="#f4e7b0")
        for x, y in [(120, 120), (300, 220), (520, 90), (650, 300), (960, 330), (420, 380)]:
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill="#cfd8ff")
    else:
        d.ellipse((800, 120, 920, 240), fill="#fff3b0")
    rng = np.random.default_rng(3)
    x = -20
    while x < W:  # skyline with windows
        w, h = int(rng.integers(120, 220)), int(rng.integers(280, 620))
        col = "#1a2140" if night else ["#e8b27a", "#c98f6b", "#9fb7c9", "#d9c38a"][int(rng.integers(0, 4))]
        d.rectangle((x, 1160 - h, x + w, 1160), fill=col, outline=O, width=4)
        for wy in range(1160 - h + 30, 1130, 70):
            for wx in range(x + 20, x + w - 30, 50):
                lit = night and rng.random() < 0.45
                d.rectangle((wx, wy, wx + 26, wy + 36), fill="#ffd86b" if lit else ("#2b3358" if night else "#cfe8f7"))
        x += w + int(rng.integers(5, 30))
    d.rectangle((0, 1160, W, 1260), fill="#8f8f95" if not night else "#4a4a55")
    d.line([(0, 1260), (W, 1260)], fill=O, width=6)
    d.rectangle((0, 1260, W, 1700), fill="#3a3a40" if not night else "#24242b")
    for xx in range(0, W, 160):
        d.rectangle((xx, 1470, xx + 90, 1490), fill="#f2f2f2" if not night else "#bdbdbd")
    d.rectangle((0, 1700, W, H), fill="#8d8d93" if not night else "#45454f")
    d.line([(0, 1700), (W, 1700)], fill=O, width=6)
    # bus stop shelter
    d.rectangle((40, 880, 420, 910), fill="#2f6fd6", outline=O, width=5)
    for px in (60, 390):
        d.rectangle((px, 910, px + 14, 1180), fill="#555", outline=O, width=3)
    d.rounded_rectangle((120, 920, 340, 975), 8, fill=YEL, outline=O, width=4)
    d.text((230, 948), "BUS STOP", font=F("ariblk.ttf", 30), fill="#111", anchor="mm")
    d.rectangle((80, 1110, 380, 1135), fill="#7a4a2e", outline=O, width=4)
    # street light
    d.rectangle((870, 520, 888, 1180), fill="#3a3a3a", outline=O, width=3)
    d.line([(879, 525), (760, 525)], fill="#3a3a3a", width=14)
    d.ellipse((720, 510, 800, 550), fill="#ffe9a3" if night else "#d8d8d8", outline=O, width=4)
    if night:
        im = _glow(im, (520, 520, 1000, 1500), "#ffe2a0", 110, 90)
    return im


def village_bg():
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    _sky(d, "#070b1f", "#1c2a4d", 1000)
    d.ellipse((120, 150, 300, 330), fill="#f4e7b0")
    for x, y in [(420, 120), (600, 260), (820, 100), (980, 300), (700, 420), (360, 470)]:
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill="#cfd8ff")
    for i in range(0, W + 120, 120):  # tree line
        d.ellipse((i - 90, 820, i + 90, 1040), fill="#0c1a14")
    d.rectangle((0, 960, W, 1520), fill="#16301e")
    for y in range(990, 1520, 48):
        d.line([(0, y), (W, y + 20)], fill="#1f4029", width=6)
    # hut with lantern
    d.rectangle((620, 760, 1000, 1020), fill="#7a4f33", outline=O, width=6)
    d.polygon([(580, 780), (810, 600), (1040, 780)], fill="#9c7a3e", outline=O, width=6)
    d.rectangle((760, 870, 860, 1020), fill="#2a1a10", outline=O, width=5)
    d.ellipse((880, 860, 920, 910), fill="#ffcf6b", outline=O, width=4)
    d.polygon([(0, H), (0, 1560), (380, 1500), (700, 1500), (W, 1600), (W, H)], fill="#4d3b2a", outline=O)
    d.rectangle((0, 1560, W, H), fill="#4d3b2a")
    im = _glow(im, (720, 760, 1080, 1060), "#ffbf5a", 120, 70)
    return im


BACKGROUNDS = {}


def get_bg(name):
    if name not in BACKGROUNDS:
        base, _, mod = name.partition(":")
        im = {"kitchen": kitchen_bg, "kitchen-day": lambda: kitchen_bg(True), "room": room_bg,
              "road-night": road_bg, "road-day": lambda: road_bg(False), "village-night": village_bg}[base]()
        if mod == "blur":  # out-of-focus close-up backdrop
            im = im.crop((250, 700, 1080, H)).resize((W, H), Image.BILINEAR).filter(ImageFilter.GaussianBlur(10))
        BACKGROUNDS[name] = im
    return BACKGROUNDS[name]


# =========================================================================== props
def flame(d, cx, by, s, t):
    for i in range(9):
        x = cx + (-170 + i * 42.5) * s
        h = (34 + 14 * math.sin(t * 23 + i * 1.7)) * s
        d.polygon([(x - 14 * s, by + 6 * s), (x, by - h), (x + 14 * s, by + 6 * s)], fill="#3d7bff")
        d.polygon([(x - 7 * s, by + 6 * s), (x, by - h * 0.55), (x + 7 * s, by + 6 * s)], fill="#a9cbff")


def cooker(d, cx, by, s, t, flame_on=True, lid_rattle=0.0):
    if flame_on:
        flame(d, cx, by, s, t)

    def R(x0, y0, x1, y1):
        return (cx + x0 * s, by + y0 * s, cx + x1 * s, by + y1 * s)
    lw = max(3, int(6 * s))
    ll = abs(math.sin(t * 30)) * lid_rattle
    d.rounded_rectangle(R(120, -205, 330, -172), int(14 * s), fill="#1f1f1f", outline=O, width=lw)
    d.rounded_rectangle(R(-150, -235, 150, 0), int(40 * s), fill="#b8bdc5")
    d.rectangle(R(-112, -225, -72, -12), fill="#eef0f3")
    d.rectangle(R(78, -225, 118, -12), fill="#8f959e")
    d.rounded_rectangle(R(-150, -235, 150, 0), int(40 * s), outline=O, width=lw)
    d.rounded_rectangle(R(-165, -262 - ll, 165, -228 - ll), int(16 * s), fill="#d2d6dc", outline=O, width=lw)
    d.rounded_rectangle(R(130, -262 - ll, 370, -232 - ll), int(14 * s), fill="#1f1f1f", outline=O, width=lw)
    d.rectangle(R(-14, -300 - ll, 14, -262 - ll), fill="#3c3c3c", outline=O, width=lw)
    d.ellipse(R(-32, -332 - ll, 32, -292 - ll), fill="#2a2a2a", outline=O, width=lw)


def tawa(d, cx, by, s, t, flame_on=True):
    if flame_on:
        flame(d, cx, by, s, t)
    lw = max(3, int(6 * s))
    d.rounded_rectangle((cx + 150 * s, by - 32 * s, cx + 380 * s, by - 8 * s), int(10 * s), fill="#5a3b25", outline=O, width=lw)
    d.ellipse((cx - 180 * s, by - 45 * s, cx + 180 * s, by + 10 * s), fill="#1b1b1b", outline=O, width=lw)
    d.ellipse((cx - 120 * s, by - 40 * s, cx + 110 * s, by - 2 * s), fill="#e8c07a", outline=O, width=max(2, lw // 2))
    for ox in (-60, -10, 45):
        d.ellipse((cx + (ox - 9) * s, by - 26 * s, cx + (ox + 9) * s, by - 16 * s), fill="#9a5b2a")


def heat_waves(d, cx, top, s, t, colour="#ff5a3c"):
    for k in (-1, 0, 1):
        pts = []
        for j in range(12):
            y = top - j * 12 * s
            x = cx + k * 45 * s + math.sin(j * 0.9 - t * 9 + k) * 10 * s
            pts.append((x, y))
        d.line(pts, fill=colour, width=max(3, int(6 * s)))


def phone(d, cx, by, s, t, swollen=True, plugged=True, hot=True, socket=(220, 1100)):
    lw = max(3, int(6 * s))
    if plugged:
        sx, sy = socket
        d.line([(sx, sy), (sx, sy + 70), (cx - 60 * s, by + 30 * s), (cx, by + 30 * s), (cx, by)], fill="#111",
               width=max(6, int(9 * s)), joint="curve")
    if swollen:  # puffed battery pushing the back cover out
        d.ellipse((cx + 40 * s, by - 250 * s, cx + 115 * s, by - 50 * s), fill="#d9d4c5", outline=O, width=lw)
    d.rounded_rectangle((cx - 85 * s, by - 300 * s, cx + 85 * s, by), int(22 * s), fill="#232323", outline=O, width=lw)
    d.rounded_rectangle((cx - 70 * s, by - 280 * s, cx + 70 * s, by - 22 * s), int(12 * s), fill="#1d3557")
    if swollen:
        d.line([(cx + 70 * s, by - 250 * s), (cx + 20 * s, by - 190 * s), (cx + 45 * s, by - 140 * s)], fill="#cfd8ff",
               width=max(2, int(3 * s)))
    # battery icon + 5%
    d.rounded_rectangle((cx - 40 * s, by - 190 * s, cx + 30 * s, by - 150 * s), int(6 * s), outline="#ff4d4d", width=max(2, int(4 * s)))
    d.rectangle((cx + 30 * s, by - 178 * s, cx + 38 * s, by - 162 * s), fill="#ff4d4d")
    d.rectangle((cx - 34 * s, by - 184 * s, cx - 26 * s, by - 156 * s), fill="#ff4d4d")
    d.text((cx, by - 110 * s), "5%", font=F("ariblk.ttf", max(12, int(34 * s))), fill="#ff4d4d", anchor="mm")
    if hot:
        heat_waves(d, cx, by - 320 * s, s * 0.9, t)


def hand_burn(d, cx, cy, s, t, burn=True):
    lw = max(4, int(7 * s))
    skin = "#c98352"
    d.line([(cx - 420 * s, cy + 620 * s), (cx - 40 * s, cy + 90 * s)], fill=O, width=int(170 * s))
    d.line([(cx - 420 * s, cy + 620 * s), (cx - 40 * s, cy + 90 * s)], fill="#3d6fb6", width=int(156 * s))
    d.ellipse((cx - 115 * s, cy + 40 * s, cx + 25 * s, cy + 150 * s), fill="#f2b134", outline=O, width=lw)  # bangle
    for i, (ox, h) in enumerate([(-75, 150), (-25, 175), (25, 165), (72, 135)]):  # fingers
        d.rounded_rectangle((cx + (ox - 24) * s, cy - (h + 60) * s, cx + (ox + 24) * s, cy - 40 * s), int(24 * s),
                            fill=skin, outline=O, width=lw)
    d.rounded_rectangle((cx + 80 * s, cy - 60 * s, cx + 190 * s, cy + 0 * s), int(30 * s), fill=skin, outline=O, width=lw)
    d.rounded_rectangle((cx - 110 * s, cy - 110 * s, cx + 110 * s, cy + 90 * s), int(60 * s), fill=skin, outline=O, width=lw)
    if burn:
        p = 1 + 0.08 * math.sin(t * 8)
        r = 62 * s * p
        d.ellipse((cx - 20 * s - r, cy - 10 * s - r * 0.8, cx - 20 * s + r, cy - 10 * s + r * 0.8), fill="#e0503a")
        r2 = r * 0.55
        d.ellipse((cx - 20 * s - r2, cy - 10 * s - r2 * 0.8, cx - 20 * s + r2, cy - 10 * s + r2 * 0.8), fill="#ff8a6a")
        d.ellipse((cx + 5 * s, cy - 40 * s, cx + 30 * s, cy - 15 * s), fill="#fff3e8", outline="#e0503a", width=max(2, int(3 * s)))


def toothpaste(d, cx, cy, s, t):
    lw = max(3, int(6 * s))
    d.polygon([(cx - 150 * s, cy - 45 * s), (cx + 110 * s, cy - 55 * s), (cx + 110 * s, cy + 55 * s), (cx - 150 * s, cy + 45 * s)],
              fill="white", outline=O, width=lw)
    d.rectangle((cx - 60 * s, cy - 48 * s, cx + 10 * s, cy + 48 * s), fill="#d7263d")
    d.rounded_rectangle((cx + 110 * s, cy - 28 * s, cx + 170 * s, cy + 28 * s), int(8 * s), fill="#2f6fd6", outline=O, width=lw)


def phone_call(d, cx, by, s, t, caller="UNKNOWN", sub="+91 98XXX XX210"):
    lw = max(3, int(6 * s))
    ring = (t * 1.6) % 1
    for k in range(3):  # ringing arcs
        r = (60 + 50 * k + 40 * ring) * s
        col = "#7CFC9A" if (k + int(t * 3)) % 2 == 0 else "#ffd23f"
        for sgn in (-1, 1):
            d.arc((cx + sgn * (110 * s) - r, by - 200 * s - r, cx + sgn * (110 * s) + r, by - 200 * s + r),
                  -40 if sgn > 0 else 140, 40 if sgn > 0 else 220, fill=col, width=max(3, int(7 * s)))
    d.rounded_rectangle((cx - 90 * s, by - 340 * s, cx + 90 * s, by), int(24 * s), fill="#1b1b1b", outline=O, width=lw)
    d.rounded_rectangle((cx - 76 * s, by - 320 * s, cx + 76 * s, by - 20 * s), int(14 * s), fill="#0f3d2e")
    d.ellipse((cx - 36 * s, by - 300 * s, cx + 36 * s, by - 228 * s), fill="#6b7b86", outline=O, width=max(2, lw // 2))
    d.text((cx, by - 195 * s), caller, font=F("ariblk.ttf", max(10, int(24 * s))), fill="white", anchor="mm")
    d.text((cx, by - 165 * s), sub, font=F("arialbd.ttf", max(8, int(15 * s))), fill="#bfe8d4", anchor="mm")
    p = 1 + 0.12 * math.sin(t * 10)
    for bx, col in ((-42, "#e53935"), (42, "#2ecc71")):
        r = 24 * s * (p if bx > 0 else 1)
        d.ellipse((cx + bx * s - r, by - 70 * s - r, cx + bx * s + r, by - 70 * s + r), fill=col, outline=O, width=max(2, lw // 2))


def snake(d, cx, by, s, t, strike=0.0):
    pts = []
    for i in range(44):
        x = cx + (-320 + i * 14) * s
        y = by + math.sin(i * 0.42 - t * 6) * 24 * s * (1 - i / 60)
        pts.append((x, y))
    hx, hy = pts[-1][0] + strike * 60 * s, pts[-1][1] - strike * 40 * s
    pts.append((hx, hy))
    d.line(pts, fill=O, width=int(44 * s), joint="curve")
    d.line(pts, fill="#3f8f3a", width=int(34 * s), joint="curve")
    for x, y in pts[2:-2:4]:
        d.ellipse((x - 7 * s, y - 7 * s, x + 7 * s, y + 7 * s), fill="#d9c33a")
    d.ellipse((hx - 34 * s, hy - 26 * s, hx + 40 * s, hy + 26 * s), fill="#3f8f3a", outline=O, width=max(3, int(6 * s)))
    d.ellipse((hx + 8 * s, hy - 16 * s, hx + 22 * s, hy - 2 * s), fill=YEL)
    d.ellipse((hx + 13 * s, hy - 13 * s, hx + 18 * s, hy - 5 * s), fill="#111")
    if math.sin(t * 11) > 0:
        tx = hx + 40 * s
        d.line([(tx, hy + 4 * s), (tx + 36 * s, hy + 4 * s)], fill="#e53935", width=max(2, int(5 * s)))
        d.line([(tx + 36 * s, hy + 4 * s), (tx + 50 * s, hy - 6 * s)], fill="#e53935", width=max(2, int(4 * s)))
        d.line([(tx + 36 * s, hy + 4 * s), (tx + 50 * s, hy + 14 * s)], fill="#e53935", width=max(2, int(4 * s)))


def bike(d, cx, by, s, t, spin=True):
    lw = max(3, int(6 * s))
    for wx in (-160, 160):
        x, y, r = cx + wx * s, by - 72 * s, 72 * s
        d.ellipse((x - r, y - r, x + r, y + r), fill="#1b1b1b", outline=O, width=lw)
        d.ellipse((x - r * 0.62, y - r * 0.62, x + r * 0.62, y + r * 0.62), fill="#9a9aa2", outline=O, width=max(2, lw // 2))
        ang = (t * 9 if (spin and wx < 0) else 0.3)
        for k in range(4):
            a = ang + k * math.pi / 4
            d.line([(x - math.cos(a) * r * 0.6, y - math.sin(a) * r * 0.6), (x + math.cos(a) * r * 0.6, y + math.sin(a) * r * 0.6)],
                   fill="#444", width=max(2, lw // 2))
    d.polygon([(cx - 120 * s, by - 100 * s), (cx + 130 * s, by - 112 * s), (cx + 70 * s, by - 190 * s), (cx - 70 * s, by - 175 * s)],
              fill="#c62828", outline=O, width=lw)
    d.rounded_rectangle((cx - 110 * s, by - 205 * s, cx + 10 * s, by - 178 * s), int(10 * s), fill="#1b1b1b", outline=O, width=lw)
    d.line([(cx + 110 * s, by - 150 * s), (cx + 190 * s, by - 230 * s)], fill="#3a3a3a", width=max(4, int(10 * s)))
    d.ellipse((cx + 150 * s, by - 190 * s, cx + 200 * s, by - 140 * s), fill="#ffe27a", outline=O, width=lw)
    for k in range(5):  # scattered debris
        dx = (k * 97 % 260) - 130
        d.polygon([(cx + dx * s, by + 18 * s), (cx + (dx + 14) * s, by + 8 * s), (cx + (dx + 22) * s, by + 22 * s)], fill="#cfd8dc")


def remote(d, cx, by, s, t):
    lw = max(3, int(6 * s))
    d.rounded_rectangle((cx - 170 * s, by - 50 * s, cx + 170 * s, by + 30 * s), int(30 * s), fill="#202020", outline=O, width=lw)
    for k, col in enumerate(["#e53935", "#43a047", "#fdd835", "#1e88e5", "#9e9e9e", "#9e9e9e"]):
        x = cx + (-120 + k * 45) * s
        d.ellipse((x - 12 * s, by - 22 * s, x + 12 * s, by + 2 * s), fill=col)
    d.rounded_rectangle((cx + 130 * s, by - 80 * s, cx + 230 * s, by - 40 * s), int(8 * s), fill="#2b2b2b", outline=O, width=lw)  # cover off
    d.ellipse((cx - 250 * s, by - 10 * s, cx - 205 * s, by + 25 * s), fill="#cfd3d9", outline=O, width=max(2, lw // 2))


def coin_battery(d, cx, cy, s, t):
    lw = max(3, int(6 * s))
    r = 150 * s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill="#c9ced6", outline=O, width=lw)
    d.ellipse((cx - r * 0.8, cy - r * 0.8, cx + r * 0.8, cy + r * 0.8), outline="#8f959e", width=lw)
    d.text((cx, cy - 20 * s), "+", font=F("impact.ttf", int(120 * s)), fill="#5a6068", anchor="mm")
    d.text((cx, cy + 70 * s), "3V", font=F("ariblk.ttf", int(48 * s)), fill="#5a6068", anchor="mm")
    g = (t * 0.7) % 1
    d.line([(cx - r * 0.6 + g * r, cy - r * 0.7), (cx - r * 0.2 + g * r, cy - r * 0.3)], fill="white", width=lw * 2)


def door(d, cx, by, s, t, feet=True, rattle=0.0, locked=False, light=True):
    """A closed room door seen from inside: light leaking under it, shadow feet in the gap, a rattling handle."""
    lw = max(3, int(6 * s))
    x0, x1, top = cx - 210 * s, cx + 210 * s, by - 900 * s
    d.rectangle((x0 - 30 * s, top - 30 * s, x1 + 30 * s, by), fill="#3b2a1e", outline=O, width=lw)
    d.rectangle((x0, top, x1, by - 14 * s), fill="#6b4a32", outline=O, width=lw)
    for yy in (top + 60 * s, top + 480 * s):
        d.rectangle((x0 + 40 * s, yy, x1 - 40 * s, yy + 360 * s), outline="#4e3524", width=lw)
    if light:
        d.rectangle((x0, by - 14 * s, x1, by), fill="#ffd98a")
        if feet:
            off = 30 * s * math.sin(t * 1.3)
            for fx in (-70, 40):
                d.rectangle((cx + (fx - 25) * s + off, by - 14 * s, cx + (fx + 25) * s + off, by), fill="#120c08")
    hx, hy = x1 - 70 * s, by - 450 * s
    ang = math.sin(t * 38) * 0.5 * rattle
    d.ellipse((hx - 22 * s, hy - 22 * s, hx + 22 * s, hy + 22 * s), fill="#d4b25a", outline=O, width=lw)
    d.line([(hx, hy), (hx - 70 * s * math.cos(ang), hy + 70 * s * math.sin(ang))], fill="#d4b25a", width=max(6, int(16 * s)))
    if locked:
        d.rounded_rectangle((x1 - 120 * s, hy - 120 * s, x1 - 20 * s, hy - 85 * s), int(8 * s), fill="#9e9e9e", outline=O, width=lw)


PROPS = dict(cooker=cooker, tawa=tawa, phone=phone, hand_burn=hand_burn, toothpaste=toothpaste, phone_call=phone_call,
             snake=snake, bike=bike, remote=remote, coin_battery=coin_battery, door=door)


# =========================================================================== people
STYLES = {
    "mummy": dict(hair="bun", outfit="saree", c1="#d0475f", c2="#f2b134", sleeve="#3d6fb6", bindi=True, earrings=True,
                  skin="#c98352", voice="mummy"),
    "beta": dict(hair="short", outfit="tshirt", c1="#2f9a8f", c2="#1f6f68", sleeve="#2f9a8f", bindi=False, earrings=False,
                 skin="#b87445", voice="beta"),
    "papa": dict(hair="thin", outfit="kurta", c1="#efeadb", c2="#cfc6ad", sleeve="#efeadb", bindi=False, earrings=False,
                 skin="#b0703f", voice="papa", moustache=True, glasses=True),
    "beti": dict(hair="pigtails", outfit="frock", c1="#f28cb1", c2="#ffd23f", sleeve="#f28cb1", bindi=False, earrings=False,
                 skin="#c98352", voice="beti"),
    "dost": dict(hair="short", outfit="tshirt", c1="#e0662f", c2="#a8461c", sleeve="#e0662f", bindi=False, earrings=False,
                 skin="#a86a3d", voice="dost"),
    "ajnabi": dict(hair="short", outfit="tshirt", c1="#3b3f4a", c2="#25282f", sleeve="#3b3f4a", bindi=False, earrings=False,
                   skin="#9c6038", voice="ajnabi", moustache=True),
}


def _dark(hex_col, k=0.7):
    h = hex_col.lstrip("#")
    return "#%02x%02x%02x" % tuple(int(int(h[i:i + 2], 16) * k) for i in (0, 2, 4))


FOOT_Y = 905  # person units below the face centre where the soles touch the ground (place actors with this in mind)


def legs(d, st, cx, cy, s, t, lw, skin, look, opts):
    """Legs and footwear under the outfit. Feet stay planted (no breathing bob); opts["walk"] swings them;
    opts["sit"] (car seat, sofa, bed) draws none."""
    if opts.get("sit") in ("chair", "floor"):
        return seated_legs(d, st, cx, cy, s, lw, skin, look, opts["sit"])
    if opts.get("sit"):
        return
    outfit = st["outfit"]
    pants = st.get("pants") or {"kurta": "#e9e4d4", "tshirt": "#2b3550"}.get(outfit, skin)
    shoe = st.get("shoes") or {"frock": "#e8e8ec", "tshirt": "#2c3442"}.get(outfit, "#3b2a20")
    top = 560 if outfit in ("tshirt", "kurta") else 640
    half = 52 if outfit == "frock" else 62
    face = 1 if look[0] >= 0 else -1
    chappal = outfit in ("kurta", "saree")
    for side in (-1, 1):
        ph = 0 if side < 0 else math.pi
        sw = 26 * math.sin(t * 9 + ph) if opts.get("walk") else 0.0
        lift = max(0.0, 14 * math.sin(t * 9 + ph)) if opts.get("walk") else 0.0
        x0 = side * 66 + sw
        fy = FOOT_Y - lift  # sole line
        col = skin if outfit in ("frock", "saree") else pants
        ank = half * 0.55  # legs taper to the ankle
        poly = [(x0 - half, top), (x0 + half, top), (x0 + ank, fy - 34), (x0 - ank, fy - 34)]
        d.polygon([(cx + x * s, cy + y * s) for x, y in poly], fill=col, outline=O, width=lw)
        if outfit == "kurta":  # pyjama cuff
            d.line([(cx + (x0 - ank - 4) * s, cy + (fy - 52) * s), (cx + (x0 + ank + 4) * s, cy + (fy - 52) * s)],
                   fill="#c9c2b0", width=max(2, lw // 2))

        def F(px, py):  # foot space: +px points the way the character faces
            return (cx + (x0 + face * px) * s, cy + (fy + py) * s)
        if chappal:  # thin sole, bare foot with toes, V strap
            d.polygon([F(-36, 0), F(-38, -8), F(84, -8), F(86, 0)], fill="#2b1d14", outline=O, width=max(2, lw // 2))
            d.polygon([F(-30, -8), F(-32, -30), F(-12, -46), F(30, -44), F(62, -34), F(80, -22), F(80, -8)],
                      fill=skin, outline=O, width=lw)  # foot
            for tx in (58, 67, 75):  # toes
                d.line([F(tx, -24), F(tx + 2, -10)], fill=O, width=max(1, lw // 2))
            d.line([F(-4, -42), F(34, -18), F(62, -34)], fill="#c8742a", width=max(3, int(lw * 1.8)))  # strap
        else:  # closed shoe: heel, rounded toe, sole, laces
            sole = "#f2f2f2" if outfit != "frock" else "#d9d9df"
            d.polygon([F(-34, -2), F(-34, -34), F(-14, -44), F(26, -42), F(58, -30), F(80, -16), F(82, -2)],
                      fill=shoe, outline=O, width=lw)
            d.polygon([F(-36, 0), F(-36, -10), F(84, -10), F(84, 0)], fill=sole, outline=O, width=max(2, lw // 2))
            if outfit == "tshirt":
                for k in range(3):
                    d.line([F(4 + k * 12, -40 + k * 2), F(14 + k * 12, -30 + k * 3)], fill="#e8e8ec", width=max(1, lw // 2))
            else:  # kids' strap shoe
                d.line([F(0, -40), F(30, -36)], fill="#e6397a", width=max(2, lw))
    if outfit == "saree":  # lower saree, ankle length, drawn over the legs (the upper saree is drawn by person())
        hem = FOOT_Y - 36
        d.polygon([(cx - 232 * s, cy + 690 * s), (cx + 232 * s, cy + 690 * s), (cx + 250 * s, cy + hem * s), (cx - 250 * s, cy + hem * s)],
                  fill=st["c1"], outline=O, width=lw)
        for px in (-90, -30, 30):  # pleats
            d.line([(cx + px * s, cy + 700 * s), (cx + (px * 1.1) * s, cy + (hem - 4) * s)], fill=st["c2"], width=max(2, lw))
        d.line([(cx - 248 * s, cy + (hem - 14) * s), (cx + 248 * s, cy + (hem - 14) * s)], fill=st["c2"], width=max(3, lw + 2))  # border


SIT_DROP = 250  # person units a floor-sitter is lowered, so the crossed legs rest on the floor line (y + FOOT_Y*s)


def seated_legs(d, st, cx, cy, s, lw, skin, look, how):
    """Legs of a seated person, seen from the front three-quarter view.
    how="chair": lap and knees just under the hem, shins down to the feet on the floor at FOOT_Y (bench, sofa, stool, chair).
    how="floor": cross-legged on the floor (person() has already lowered the body by SIT_DROP)."""
    outfit = st["outfit"]
    pants = st.get("pants") or {"kurta": "#e9e4d4", "tshirt": "#2b3550"}.get(outfit, skin)
    cloth = st["c1"] if outfit in ("saree", "frock") else pants
    face = 1 if look[0] >= 0 else -1
    shoe = st.get("shoes") or {"frock": "#e8e8ec", "tshirt": "#2c3442"}.get(outfit, "#3b2a20")
    bare = outfit in ("kurta", "saree")

    def P(x, y):
        return (cx + x * s, cy + y * s)

    def foot(x, y, f, flat=False):  # small foot / shoe pointing the way f says (+1 right)
        col = skin if bare else shoe
        if flat:  # sole towards the camera, tucked under the other leg
            d.ellipse((cx + (x - 34) * s, cy + (y - 26) * s, cx + (x + 34) * s, cy + (y + 26) * s), fill=col, outline=O, width=lw)
            return
        pts = [(-30, 0), (-30, -36), (-8, -46), (30, -42), (66, -26), (80, -6), (80, 0)]
        d.polygon([P(x + f * px, y + py) for px, py in pts], fill=col, outline=O, width=lw)
        if not bare:
            d.line([P(x - f * 32, y), P(x + f * 82, y)], fill="#f2f2f2", width=max(3, lw))
    if how == "chair":
        knee_y, ank_y = 735, FOOT_Y - 30
        # lap: thighs come towards the camera, so the knees spread wider than the hips and bulge past the hem
        d.polygon([P(-170, 640), P(170, 640), P(265, knee_y + 20), P(225, knee_y + 70), P(-225, knee_y + 70), P(-265, knee_y + 20)],
                  fill=cloth, outline=O, width=lw)
        d.line([P(0, 700), P(face * 10, knee_y + 60)], fill=O, width=max(2, lw // 2))  # gap between the thighs
        if outfit == "saree":  # the saree drapes over the knees and falls in pleats to the ankles; only the feet show
            d.polygon([P(-250, knee_y + 40), P(250, knee_y + 40), P(205, ank_y + 4), P(-205, ank_y + 4)],
                      fill=st["c1"], outline=O, width=lw)
            for px in (-90, 0, 90):
                d.line([P(px, knee_y + 60), P(px * 0.9, ank_y)], fill=st["c2"], width=max(2, lw))
            d.line([P(-205, ank_y - 12), P(205, ank_y - 12)], fill=st["c2"], width=max(3, lw + 2))
            d.arc((cx - 255 * s, cy + (knee_y - 20) * s, cx - 125 * s, cy + (knee_y + 70) * s), 150, 330, fill=st["c2"], width=max(2, lw))
            d.arc((cx + 125 * s, cy + (knee_y - 20) * s, cx + 255 * s, cy + (knee_y + 70) * s), 210, 30, fill=st["c2"], width=max(2, lw))
        else:
            for side in (-1, 1):
                kx = side * 170
                ax = side * 105 + face * 30  # shins come in towards the feet, angled the way the person faces
                col = cloth if outfit != "frock" else skin
                d.polygon([P(kx - 50, knee_y + 40), P(kx + 50, knee_y + 40), P(ax + 32, ank_y), P(ax - 32, ank_y)],
                          fill=col, outline=O, width=lw)
                d.ellipse((cx + (kx - 64) * s, cy + (knee_y - 8) * s, cx + (kx + 64) * s, cy + (knee_y + 76) * s),
                          fill=cloth, outline=O, width=lw)  # knee
        for side in (-1, 1):
            foot(side * 105 + face * 30, FOOT_Y, face)
        return
    # floor: crossed shins in front of the lap, one foot tucked (sole up), the other peeking out
    top, bot = 650, 800
    d.polygon([P(-270, bot), P(-250, top + 30), P(-120, top), P(120, top), P(250, top + 30), P(270, bot)],
              fill=cloth, outline=O, width=lw)  # thighs spread to both knees
    d.polygon([P(-250, bot - 10), P(-60, bot - 70), P(250, bot - 40), P(240, bot + 10), P(-40, bot - 10), P(-240, bot + 20)],
              fill=_dark(cloth, 0.85) if cloth.startswith("#") else cloth, outline=O, width=lw)  # front shin across
    if outfit == "saree":
        for px in (-150, -40, 70, 170):
            d.line([P(px, top + 20), P(px * 1.1, bot - 30)], fill=st["c2"], width=max(2, lw))
        d.line([P(-262, bot - 6), P(262, bot - 6)], fill=st["c2"], width=max(3, lw + 2))
    foot(-face * 205, bot - 20, -face, flat=True)
    foot(face * 230, bot + 8, face)


def person(d, style, cx, cy, s, t, talk=False, look=(1.0, 0.0), mood="worried", opts=None):
    opts = opts or {}
    st = STYLES[style]
    if opts.get("sit") == "floor":
        cy += SIT_DROP * s
    lw = max(3, int(6 * s))
    skin, hair = st["skin"], st.get("hair_col") or ("#3b302a" if st["hair"] == "thin" else "#2b1a14")
    phase = (sum(map(ord, style)) % 7) * 0.9
    legs(d, st, cx, cy, s, t, lw, skin, look, opts)  # before the outfit, so the hem covers the top of the legs
    if not opts.get("still"):
        cy += 5 * s * math.sin(t * 2.2 + phase)  # breathing
    off = [0.0, 0.0]

    def P(x, y):
        return (cx + (x + off[0]) * s, cy + (y + off[1]) * s)

    def B(x0, y0, x1, y1):
        return (cx + (x0 + off[0]) * s, cy + (y0 + off[1]) * s, cx + (x1 + off[0]) * s, cy + (y1 + off[1]) * s)
    if st["outfit"] == "saree":
        d.polygon([P(-230, 700), P(-140, 175), P(140, 175), P(230, 700)], fill=st["c1"], outline=O, width=lw)
        d.polygon([P(-140, 175), P(-60, 175), P(200, 700), P(90, 700)], fill=st["c2"], outline=O, width=lw)
    elif st["outfit"] == "frock":
        d.polygon([P(-260, 700), P(-130, 175), P(130, 175), P(260, 700)], fill=st["c1"], outline=O, width=lw)
        d.chord(B(-70, 140, 70, 230), 0, 180, fill=st["c2"], outline=O, width=lw)
        d.line([P(-200, 520), P(200, 520)], fill=st["c2"], width=lw * 3)
    else:
        d.polygon([P(-200, 700), P(-150, 175), P(150, 175), P(200, 700)], fill=st["c1"], outline=O, width=lw)
        if not opts.get("back"):
            d.polygon([P(-40, 175), P(0, 235), P(40, 175)], fill=st["c2"], outline=O, width=lw)
        if st["outfit"] == "kurta" and not opts.get("back"):
            d.line([P(0, 235), P(0, 420)], fill=st["c2"], width=lw)
            for by in (270, 320, 370):
                d.ellipse(B(-8, by - 8, 8, by + 8), fill="#8a7a5a")
    d.ellipse(B(-175, 165, -95, 265), fill=st["sleeve"], outline=O, width=lw)
    d.ellipse(B(95, 165, 175, 265), fill=st["sleeve"], outline=O, width=lw)
    if st.get("shawl"):  # shawl over both shoulders, ends hanging in front
        d.polygon([P(-185, 170), P(185, 170), P(150, 430), P(70, 430), P(0, 250), P(-70, 430), P(-150, 430)],
                  fill=st["shawl"], outline=O, width=lw)
        for yy in (400, 415):
            d.line([P(-150, yy), P(-70, yy)], fill="#e8d9a8", width=max(2, lw // 2))
            d.line([P(70, yy), P(150, yy)], fill="#e8d9a8", width=max(2, lw // 2))
    if st.get("stick") and not opts.get("sit") and not opts.get("rot"):  # no stick seated or lying  # walking stick by the right hand
        d.line([P(235, 430), P(250, FOOT_Y - 5)], fill="#6b4423", width=max(4, int(16 * s)))
        d.arc(B(185, 395, 265, 470), 180, 360, fill="#6b4423", width=max(4, int(16 * s)))
    d.rectangle(B(-38, 110, 38, 185), fill=skin, outline=O, width=lw)
    if opts.get("bandage") == "neck":  # white gauze dressing on the neck (e.g. after manjha cut)
        d.rounded_rectangle(B(-44, 128, 44, 168), radius=max(2, int(8 * s)), fill="#f7f7f5", outline=O, width=max(2, lw // 2))
        d.line([P(-32, 148), P(32, 148)], fill="#cfd5dc", width=max(1, lw // 2))
    if st.get("coat"):  # doctor's coat: lapels and a pocket pen, reads as "doctor" even at thumbnail size
        for sx in (-1, 1):
            d.polygon([P(sx * 40, 175), P(sx * 120, 190), P(sx * 60, 420)], fill="#ffffff", outline=O, width=lw)
        d.rectangle(B(70, 300, 130, 380), outline=O, width=max(2, lw // 2))
        d.line([P(90, 290), P(90, 340)], fill="#2f6fd6", width=lw)
    if st.get("stethoscope"):
        tube = "#2b2f3a"
        d.line([P(-40, 185), P(-75, 300), P(-30, 390)], fill=tube, width=lw + 2, joint="curve")
        d.line([P(40, 185), P(75, 300), P(30, 390)], fill=tube, width=lw + 2, joint="curve")
        d.line([P(-30, 390), P(0, 410), P(30, 390)], fill=tube, width=lw + 2, joint="curve")
        d.line([P(0, 410), P(0, 470)], fill=tube, width=lw + 2)
        d.ellipse(B(-26, 462, 26, 514), fill="#c9ced6", outline=O, width=lw)
    if not opts.get("still"):
        off[0] = 5 * math.sin(t * 1.3 + phase) + (6 * math.sin(t * 4.1) if talk else 0)
        off[1] = (5 * abs(math.sin(t * 6.5)) if talk else 0)
    if st["hair"] == "bun":
        d.ellipse(B(-200, -170, -90, -60), fill=hair, outline=O, width=lw)
    elif st["hair"] == "bob":  # hair frames the face down to the jaw
        d.rounded_rectangle(B(-178, -165, 178, 110), radius=int(90 * s), fill=hair, outline=O, width=lw)
    elif st["hair"] == "braid":  # one braid over the right shoulder
        for k in range(6):
            yy = 20 + k * 52
            d.ellipse(B(120 + k * 6, yy, 190 + k * 6, yy + 62), fill=hair, outline=O, width=max(2, lw // 2))
        d.ellipse(B(140 + 36, 330, 176 + 36, 360), fill="#e6397a", outline=O, width=max(2, lw // 2))
    face = st.get("face", "round")
    if face == "oval":
        d.ellipse(B(-135, -160, 135, 158), fill=skin, outline=O, width=lw)
    elif face == "square":
        d.rounded_rectangle(B(-146, -150, 146, 150), radius=int(72 * s), fill=skin, outline=O, width=lw)
    elif face == "chubby":
        d.ellipse(B(-166, -142, 166, 152), fill=skin, outline=O, width=lw)
    else:
        d.ellipse(B(-150, -150, 150, 150), fill=skin, outline=O, width=lw)
    if opts.get("back"):  # seen from behind: hair (or bald scalp) over the head, ears, no face; then the arms
        bx = B(-150, -150, 150, 150)
        for sx in (-1, 1):
            d.ellipse(B(sx * 150 - 22, -20, sx * 150 + 22, 40), fill=skin, outline=O, width=max(2, lw // 2))
        if st["hair"] == "bald" and not (st.get("cap") or st.get("helmet") or st.get("topi")):
            d.ellipse(B(-150, -150, 150, 150), fill=skin, outline=O, width=lw)
            d.chord(B(-150, -150, 150, 150), 15, 165, fill=hair, outline=O, width=lw)  # band of hair low at the back
            d.arc(B(-60, -120, 20, -70), 200, 300, fill="#ffffff", width=max(2, lw))
        else:
            d.ellipse(bx, fill=st.get("helmet") or st.get("cap") or hair, outline=O, width=lw)
            if st["hair"] == "bun":
                d.ellipse(B(-55, -60, 55, 50), fill=hair, outline=O, width=lw)
            elif st["hair"] == "braid":
                for k in range(5):
                    d.ellipse(B(-30, 60 + k * 50, 30, 115 + k * 50), fill=hair, outline=O, width=max(2, lw // 2))
            elif st["hair"] == "pigtails":
                for sx in (-1, 1):
                    d.ellipse(B(sx * 150 - 45, -40, sx * 150 + 45, 50), fill=hair, outline=O, width=lw)
            elif not (st.get("cap") or st.get("helmet")):
                for k in range(4):  # hair strands
                    d.arc(B(-110 + k * 50, -120, -40 + k * 50, 60), 240, 300, fill=_dark(hair), width=max(2, lw // 2))
        arms(d, st, P, s, lw, skin, t, talk, mood, opts)
        return
    if st.get("beard"):  # full beard along the jaw (mouth is drawn on top later)
        d.chord(B(-140, -40, 140, 175), 0, 180, fill=st["beard"], outline=O, width=lw)
    elif st.get("stubble"):
        d.chord(B(-128, -10, 128, 150), 10, 170, fill=st["stubble"])
    if opts.get("helmet") or st.get("helmet"):
        d.chord(B(-178, -190, 178, 150), 180, 360, fill=st.get("helmet") or "#d7263d", outline=O, width=lw)
        d.rectangle(B(-178, -32, 178, -12), fill="#1f1f1f", outline=O, width=max(2, lw // 2))
        d.line([P(-20, -185), P(-20, -40)], fill="white", width=lw * 2)
    elif st.get("cap"):  # peaked cap (police: khaki with a badge; others: any colour)
        d.chord(B(-160, -175, 160, 40), 180, 360, fill=st["cap"], outline=O, width=lw)
        d.polygon([P(-160, -68), P(190, -68), P(160, -40), P(-150, -40)], fill="#2a2a2a", outline=O, width=max(2, lw // 2))
        if st.get("badge"):
            d.ellipse(B(-22, -150, 22, -106), fill="#e0b020", outline=O, width=max(2, lw // 2))
    elif st.get("topi"):  # Gandhi topi over grey sides
        for sx in (-1, 1):
            d.ellipse(B(sx * 140 - 22, -70, sx * 140 + 22, 10), fill=hair, outline=O, width=max(2, lw // 2))
        d.polygon([P(-140, -70), P(140, -70), P(120, -150), P(-110, -135)], fill=st["topi"], outline=O, width=lw)
    elif st["hair"] == "bald":  # shiny top, tufts over the ears
        d.arc(B(-90, -135, -20, -95), 200, 300, fill="#ffffff", width=max(2, lw))
        for sx in (-1, 1):
            d.ellipse(B(sx * 142 - 24, -80, sx * 142 + 24, 20), fill=hair, outline=O, width=max(2, lw // 2))
    elif st["hair"] == "side":  # side parting with a swoop over the forehead
        d.chord(B(-156, -168, 156, 30), 180, 360, fill=hair, outline=O, width=lw)
        d.polygon([P(-150, -70), P(-60, -150), P(120, -120), P(40, -45)], fill=hair)
        d.line([P(-60, -150), P(-90, -80)], fill="#5a4136", width=max(2, lw // 2))
    elif st["hair"] == "curly":
        for k in range(9):
            a = math.pi + k * math.pi / 8
            x, y = 130 * math.cos(a), -40 + 120 * math.sin(a)
            d.ellipse(B(x - 44, y - 44, x + 44, y + 44), fill=hair, outline=O, width=max(2, lw // 2))
    elif st["hair"] in ("bob", "braid"):
        d.chord(B(-158, -165, 158, 80), 180, 360, fill=hair, outline=O, width=lw)
        d.polygon([P(-150, -60), P(-20, -150), P(20, -60)], fill=hair)
    elif st["hair"] in ("bun", "pigtails"):
        d.chord(B(-158, -160, 158, 120), 180, 360, fill=hair, outline=O, width=lw)
        if st["hair"] == "pigtails":
            for sx in (-1, 1):
                d.ellipse(B(sx * 150 - 45, -40, sx * 150 + 45, 50) if sx > 0 else B(-195, -40, -105, 50), fill=hair, outline=O, width=lw)
                d.ellipse(B(sx * 138 - 16, -60, sx * 138 + 16, -28), fill="#e6397a", outline=O, width=max(2, lw // 2))
    elif st["hair"] == "thin":
        d.chord(B(-152, -158, 152, 0), 180, 360, fill=hair, outline=O, width=lw)
        d.chord(B(-120, -130, 120, -10), 180, 360, fill=skin)
        for sx in (-1, 1):
            d.ellipse(B(sx * 140 - 22, -70, sx * 140 + 22, 10), fill="#8c8278", outline=O, width=max(2, lw // 2))
    else:
        d.chord(B(-156, -165, 156, 40), 180, 360, fill=hair, outline=O, width=lw)
        for k in range(5):  # fringe spikes
            x = -110 + k * 55
            d.polygon([P(x - 30, -60), P(x + 10, -10), P(x + 30, -62)], fill=hair)
    if st["earrings"] == "hoop":
        for sx in (-1, 1):
            d.ellipse(B(sx * 152 - 22, 10, sx * 152 + 22, 62), outline=YEL, width=max(3, lw))
    elif st["earrings"]:
        d.ellipse(B(-168, 10, -136, 42), fill=YEL, outline=O, width=max(2, lw // 2))
        d.ellipse(B(136, 10, 168, 42), fill=YEL, outline=O, width=max(2, lw // 2))
    if st.get("nosepin"):
        d.ellipse(B(16, 34, 30, 48), fill=YEL, outline=O, width=max(1, lw // 3))
    blink = (t % 3.3) < 0.13
    lx, ly = look
    eye_shape = st.get("eyes", "round")
    for ex in (-55, 55):
        if opts.get("sleep"):  # sleeping / unconscious: gentle downward closed eyelids
            d.arc(B(ex - 38, -14, ex + 38, 28), 20, 160, fill=O, width=lw + 2)
            continue
        if mood == "relief":  # eyes closed in happy arcs
            d.arc(B(ex - 38, -20, ex + 38, 30), 200, 340, fill=O, width=lw + 2)
            continue
        if blink:
            d.line([P(ex - 40, 0), P(ex + 40, 0)], fill=O, width=lw)
            continue
        if mood == "shock":
            ew, eh = 42, 54
        elif eye_shape == "big":
            ew, eh = 44, 52
        elif eye_shape == "almond":
            ew, eh = 44, 38
        elif eye_shape == "narrow":
            ew, eh = 40, 34
        else:
            ew, eh = 40, 46
        d.ellipse(B(ex - ew, -eh, ex + ew, eh), fill="white", outline=O, width=lw)
        if eye_shape == "almond" and mood != "shock":
            d.arc(B(ex - ew - 2, -eh - 2, ex + ew + 2, eh), 195, 345, fill=O, width=lw + 2)
        pr = 13 if mood == "shock" else (20 if eye_shape == "big" else 17)
        px, py = ex + lx * 14, ly * (10 if eye_shape in ("narrow", "almond") else 14)
        d.ellipse(B(px - pr, py - pr, px + pr, py + pr), fill="#111")
        d.ellipse(B(px - pr * 0.2, py - pr * 0.75, px + pr * 0.35, py - pr * 0.2), fill="white")
    if st.get("glasses"):
        for ex in (-55, 55):
            d.ellipse(B(ex - 50, -54, ex + 50, 54), outline="#3a2a1a", width=lw)
        d.line([P(-5, -10), P(5, -10)], fill="#3a2a1a", width=lw)
    raise_ = {"worried": 0, "shock": -22, "happy": -6, "pain": 4, "sad": 0, "angry": 0, "relief": -10}[mood]
    for ex, sgn in ((-55, -1), (55, 1)):
        inner = -62 + raise_ - (12 if mood in ("worried", "pain", "sad") else 0) + (12 if mood == "angry" else 0)
        outer = -58 + raise_ + (6 if mood in ("worried", "pain", "sad") else 0) - (14 if mood == "angry" else 0)
        if mood == "angry":  # steep, heavy brows pulled down to the nose
            d.line([P(ex - sgn * 18, -18), P(ex + sgn * 44, -56)], fill=O, width=lw * 2 + 4)
        else:
            d.line([P(ex - sgn * 10, inner), P(ex + sgn * 38, outer)], fill=O, width=lw + 2)
    if mood == "angry":  # flushed cheeks
        for cx_ in (-85, 85):
            d.ellipse(B(cx_ - 30, 40, cx_ + 30, 70), fill="#d8574a")
    if st["bindi"]:
        d.ellipse(B(-12, -100, 12, -76), fill="#d7263d")
    d.arc(B(-14, 30, 14, 60), 200, 340, fill=O, width=lw)
    if opts.get("bleed"):
        drip = 30 + 25 * ((t * 0.8) % 1)
        d.polygon([P(-12, 55), P(12, 55), P(6, 55 + drip), P(-6, 55 + drip)], fill="#c0141e")
        d.ellipse(B(-9, 52 + drip, 9, 70 + drip), fill="#c0141e")
    if opts.get("sweat"):
        for sx, ph in ((-1, 0.0), (1, 0.5)):
            yy = -90 + 60 * ((t * 0.7 + ph) % 1)
            d.polygon([P(sx * 125, yy - 22), P(sx * 113, yy), P(sx * 137, yy)], fill="#7ec8f2")
            d.ellipse(B(sx * 125 - 12, yy - 8, sx * 125 + 12, yy + 14), fill="#7ec8f2", outline=O, width=max(2, lw // 3))
    if opts.get("tear") and not blink:
        yy = 45 + 70 * ((t * 0.6) % 1)
        d.ellipse(B(-80, yy - 12, -60, yy + 14), fill="#7ec8f2", outline=O, width=max(2, lw // 3))
    if st.get("moustache"):
        d.chord(B(-58, 62, 58, 100), 180, 360, fill=hair, outline=O, width=max(2, lw // 2))
    if mood == "shock":
        d.ellipse(B(-26, 78, 26, 134), fill="#5a1f1f", outline=O, width=lw)
    elif talk:
        o = abs(math.sin(t * 17)) * 30 + 6
        d.ellipse(B(-28, 96 - o / 2, 28, 96 + o / 2), fill="#5a1f1f", outline=O, width=lw)
    elif mood in ("happy", "relief"):
        d.chord(B(-40, 60, 40, 120), 0, 180, fill="#5a1f1f", outline=O, width=lw)
    elif mood == "angry":
        d.rounded_rectangle(B(-36, 96, 36, 126), radius=max(2, int(8 * s)), fill="white", outline=O, width=lw)
        d.line([P(-36, 111), P(36, 111)], fill=O, width=max(2, lw // 2))
        for tx in (-12, 12):
            d.line([P(tx, 96), P(tx, 126)], fill=O, width=max(1, lw // 3))
    elif mood == "pain":
        d.rectangle(B(-34, 92, 34, 116), fill="white", outline=O, width=lw)
        d.line([P(-34, 104), P(34, 104)], fill=O, width=max(2, lw // 2))
    else:
        d.arc(B(-30, 90, 30, 130), 200, 340, fill=O, width=lw)
    off[0] = off[1] = 0.0
    arms(d, st, P, s, lw, skin, t, talk, mood, opts)


def arm_targets(t, talk, mood, opts):
    """Hand positions (person units, origin = face centre) for the pose; None = keep that arm at rest."""
    pose = opts.get("pose")
    if pose is None:
        pose = {"shock": "cheeks", "worried": "clasp", "sad": "clasp", "pain": "clutch"}.get(mood, "rest")
        if opts.get("walk") and pose in ("rest", "clasp"):
            pose = "walk"
        elif talk and pose in ("rest", "clasp"):
            pose = "gesture"
    rest_l, rest_r = (-190, 470), (190, 470)
    w = math.sin(t * 2.6)
    sw = 85 * math.sin(t * 9)  # synced to legs() walk stride
    return {
        "rest": (rest_l, rest_r),
        "walk": ((-185 + sw, 450 - abs(sw) * 0.25), (185 - sw, 450 - abs(sw) * 0.25)),
        "clasp": ((-28, 360), (28, 360)),
        "cheeks": ((-165 - 6 * w, 70), (165 + 6 * w, 70)),
        "clutch": ((-40, 300), rest_r),
        "gesture": (rest_l, (215 + 25 * w, 260 - 80 * abs(math.sin(t * 3.1)))),
        "point": (rest_l, (330 * opts.get("dir", 1), 140)),
        "wheel": ((-105 + 8 * w, 400), (105 + 8 * w, 400)),
        "phone": (rest_l, (150, 20)),
        "open": ((-300, 260 - 20 * w), (300, 260 + 20 * w)),
        "stop": (rest_l, (190, -40 + 10 * w)),
        "pray": ((-14, 300), (14, 300)),
        "reach": ((-120, -150 - 20 * w), (120, -150 + 20 * w)),
        "cover": ((-95, -185), (95, -185)),  # hands protecting the crown while keeping the face visible
    }[pose]


def arms(d, st, P, s, lw, skin, t, talk, mood, opts):
    left, right = arm_targets(t, talk, mood, opts)
    full_sleeve = st["outfit"] == "kurta"
    aw = max(6, int(44 * s))
    for (sx, sy), (hx, hy), side in (((-135, 215), left, -1), ((135, 215), right, 1)):
        mx, my = (sx + hx) / 2, (sy + hy) / 2
        dx, dy = hx - sx, hy - sy
        ln = math.hypot(dx, dy) or 1
        bend = 38 if ln < 330 else 14
        ex, ey = mx - dy / ln * bend * -side, my + dx / ln * bend * -side  # elbow bends outward
        if abs(hx) < 60:  # hands meeting in front: elbows out to the sides
            ex, ey = sx + side * 55, (sy + hy) / 2 + 20
        for (ax, ay), (bx, by), col in (((sx, sy), (ex, ey), st["sleeve"]),
                                         ((ex, ey), (hx, hy), st["sleeve"] if full_sleeve else skin)):
            d.line([P(ax, ay), P(bx, by)], fill=O, width=aw + 2 * lw)
            d.line([P(ax, ay), P(bx, by)], fill=col, width=aw)
            r = (aw + 2 * lw) / 2 / s
            d.ellipse((*P(bx - r, by - r), *P(bx + r, by + r)), fill=O)
            r2 = aw / 2 / s
            d.ellipse((*P(bx - r2, by - r2), *P(bx + r2, by + r2)), fill=col)
        hr = 30
        d.ellipse((*P(hx - hr, hy - hr), *P(hx + hr, hy + hr)), fill=skin, outline=O, width=max(2, lw))
        tx = hx + side * -22
        d.ellipse((*P(tx - 13, hy - 30), *P(tx + 13, hy - 4)), fill=skin, outline=O, width=max(2, lw // 2))  # thumb


# =========================================================================== particles + UI
def puffs(base, emitters, t, s=1.0, strength=1.0, n=16, smoke=False):
    ov = Image.new("RGBA", (W // 2, H // 2), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    col = (90, 90, 95) if smoke else (255, 255, 255)
    for k, (ex, ey, dirx) in enumerate(emitters):
        for i in range(n):
            ph = (t * 0.85 * (0.6 + 0.4 * strength) + i / n + k * 0.37) % 1.0
            x = ex + dirx * ph * 110 * s + math.sin(ph * 7 + i) * 22 * s
            y = ey - ph * 380 * s * (0.7 + 0.3 * strength)
            r = (14 + ph * 60) * s * (0.8 + 0.4 * strength)
            a = int(170 * (1 - ph) * min(1.0, strength))
            od.ellipse(((x - r) / 2, (y - r) / 2, (x + r) / 2, (y + r) / 2), fill=col + (a,))
    ov = ov.filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BILINEAR)
    base.paste(ov, (0, 0), ov)


def chip(d, x, y, text, bg="white", fg="#111", size=44):
    f = F("ariblk.ttf", size)
    while f.getlength(text) > W - 2 * x - 40 and size > 28:
        size -= 2
        f = F("ariblk.ttf", size)
    tw = f.getlength(text)
    d.rounded_rectangle((x, y, x + tw + 36, y + size + 26), 10, fill=bg, outline="#111", width=4)
    d.text((x + 18, y + 8), text, font=f, fill=fg)


def ease_back(x):
    x = min(max(x, 0.0), 1.0)
    c1 = 1.70158
    return 1 + (c1 + 1) * (x - 1) ** 3 + c1 * (x - 1) ** 2


def title(img, rows, y, pop=1.0):
    if pop <= 0.01:
        return
    layer = Image.new("RGBA", (W, 560), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    cy = 10
    for txt, col, size in rows:
        f = F("impact.ttf", size)
        while f.getlength(txt) > W - 80 and size > 40:
            size -= 4
            f = F("impact.ttf", size)
        ld.text((W / 2, cy), txt, font=f, fill=col, anchor="mt", stroke_width=max(6, size // 12), stroke_fill="#111")
        cy += int(size * 1.02)
    layer = layer.crop((0, 0, W, min(560, cy + 20)))
    if abs(pop - 1) > 0.01:
        layer = layer.resize((max(1, int(W * pop)), max(1, int(layer.height * pop))), Image.BILINEAR)
    img.paste(layer, (int((W - layer.width) / 2), int(y)), layer)


def caption(img, spk, text, y=1470, appear=1.0):
    d = ImageDraw.Draw(img)
    f = F("ariblk.ttf", 58)

    def is_key(w):
        c = w.strip(".,?!:+=")
        return c.isupper() and len(c) > 1
    words = ([(spk + ":", YEL)] if spk else []) + [(w, YEL if is_key(w) else "white") for w in text.split()]
    lines, cur, cw = [], [], 0
    space = f.getlength(" ")
    for w, c in words:
        ww = f.getlength(w)
        if cur and cw + space + ww > 940:
            lines.append((cur, cw))
            cur, cw = [], 0
        cw += (space if cur else 0) + ww
        cur.append((w, c, ww))
    if cur:
        lines.append((cur, cw))
    dy = (1 - min(1, appear)) * 30
    for li, (ws, lw_) in enumerate(lines):
        x = (W - lw_) / 2
        for w, c, ww in ws:
            d.text((x, y + li * 74 + dy), w, font=f, fill=c, stroke_width=7, stroke_fill="#111")
            x += ww + space


_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - 0.55 * (((_xx - W / 2) / (W * 0.75)) ** 2 + ((_yy - H / 2) / (H * 0.7)) ** 2)).clip(0.35, 1)[..., None]
del _yy, _xx


def camera(im, z, fx=0.5, fy=0.5, sx=0.0, sy=0.0):
    cw, chh = W / z, H / z
    cx = min(max(fx * W + sx, cw / 2), W - cw / 2)
    cy = min(max(fy * H + sy, chh / 2), H - chh / 2)
    return im.crop((int(cx - cw / 2), int(cy - chh / 2), int(cx + cw / 2), int(cy + chh / 2))).resize((W, H), Image.BILINEAR)


# =========================================================================== scene rendering
def active_chunk(sc, t):
    for v in sc["voice"]:
        for a, b, spk, c in v["chunks"]:
            if a - 0.05 <= t < b + 0.2:
                return spk, c, t - a
    return None


def talking(sc, t, voice_key):
    return any(v["key"] == voice_key and v["start"] <= t < v["start"] + v["dur"] for v in sc["voice"])


def draw_world(sc, t):
    im = get_bg(sc["bg"]).copy()
    d = ImageDraw.Draw(im)
    jitter = sc.get("jitter", 0)
    jx, jy = jitter * math.sin(t * 61), jitter * math.cos(t * 47)
    for name, x, y, s, opts in sc.get("props", []):
        PROPS[name](d, x + jx, y + jy, s, t, **opts)
    for style, x, y, s, mood, look, *rest in sc.get("actors", []):
        opts = rest[0] if rest else {}
        talk = talking(sc, t, STYLES[style]["voice"])
        jerk = opts.get("jerk", 0)  # seizure-style shaking
        x, y = x + jerk * math.sin(t * 43), y + jerk * math.cos(t * 37)
        if opts.get("rot"):  # lying / tilted actor: draw on a layer, rotate, composite
            size = int(1800 * s)
            layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
            person(ImageDraw.Draw(layer), style, size / 2, size / 2, s, t, talk, look, mood, opts)
            layer = layer.rotate(opts["rot"], resample=Image.BICUBIC)
            im.paste(layer, (int(x - size / 2), int(y - size / 2)), layer)
            d = ImageDraw.Draw(im)
        else:
            person(d, style, x, y, s, t, talk=talk, look=look, mood=mood, opts=opts)
    for name, x, y, s, opts in sc.get("front_props", []):
        PROPS[name](d, x + jx, y + jy, s, t, **opts)
    if sc.get("steam"):
        puffs(im, sc["steam"], t, sc.get("steam_s", 1.0), sc.get("steam_k", 1.0), sc.get("steam_n", 16), sc.get("smoke", False))
    return im


def render_frame(sc, t):
    kind, dur = sc["kind"], sc["dur"]
    punch = 1 + 0.09 * max(0.0, 1 - t / 0.35) ** 2
    red = 0.0
    if kind in ("story", "outro"):
        z0, z1, fx, fy = sc.get("cam", (1.0, 1.06, 0.5, 0.55))
        amp, decay = sc.get("shake", (0, None))
        a = amp * (max(0.0, 1 - t / decay) if decay else 1)
        im = camera(draw_world(sc, t), (z0 + (z1 - z0) * t / dur) * punch, fx, fy,
                    a * math.sin(t * 61) * math.cos(t * 23), a * math.sin(t * 47 + 1))
        if sc.get("red"):
            red = 0.22 + 0.12 * (0.5 + 0.5 * math.sin(t * 9))
        d = ImageDraw.Draw(im)
        y = 150
        for text, bg, fg, t_from in sc.get("chips", []):
            if t >= t_from:  # "{T:300}" renders a live mm:ss countdown from 300 s
                text = re.sub(r"\{T:(\d+)\}", lambda m: "%d:%02d" % divmod(max(0, int(int(m.group(1)) - t)), 60), text)
                chip(d, 60, y, text, bg, fg)
            y += 90
        if sc.get("title"):
            title(im, sc["title"], 330 if sc.get("chips") and len(sc["chips"]) > 1 else 260, ease_back(t / 0.5))
        if sc.get("xmark"):
            k = ease_back(t / 0.35)
            r = 150 * k
            d.ellipse((540 - r, 540 - r, 540 + r, 540 + r), fill="#ff3b30", outline="white", width=10)
            d.text((540, 540), "X", font=F("impact.ttf", int(200 * k) + 1), fill="white", anchor="mm")
        if kind == "outro":
            last = sc["voice"][-1]["chunks"][-1][0] - 0.2
            if t > last:
                title(im, sc.get("outro_title", [("AAP KYA KARTE?", "white", 110), ("COMMENT KARO", YEL, 130)]), 330, ease_back((t - last) / 0.45))
                by = 650 + 18 * math.sin(t * 8)
            if t > last and sc.get("arrow", True):
                d.polygon([(500, by), (580, by), (580, by + 60), (620, by + 60), (540, by + 130), (460, by + 60), (500, by + 60)],
                          fill=YEL, outline="#111", width=6)
    elif kind == "choice":
        im = Image.new("RGB", (W, H), "#14161c")
        d = ImageDraw.Draw(im)
        for i, (y0, col, lab, (txt, sub)) in enumerate([(560, "#c7362f", "A", sc["a"]), (1080, "#2f9a4f", "B", sc["b"])]):
            k = ease_back((t - 0.4 - i * 0.5) / 0.4)
            if k <= 0:
                continue
            off = (1 - k) * (W if i == 0 else -W)
            d.rounded_rectangle((70 + off, y0, 1010 + off, y0 + 400), 36, fill=col, outline="#111", width=8)
            d.ellipse((110 + off, y0 + 120, 270 + off, y0 + 280), fill="white", outline="#111", width=6)
            d.text((190 + off, y0 + 200), lab, font=F("impact.ttf", 110), fill="#111", anchor="mm")
            size = 92
            while F("impact.ttf", size).getlength(txt) > 660:
                size -= 4
            d.text((310 + off, y0 + 120), txt, font=F("impact.ttf", size), fill="white", stroke_width=5, stroke_fill="#111")
            d.text((314 + off, y0 + 240), sub, font=F("ariblk.ttf", 44), fill="#ffe9e0")
        cd = t - sc["vo_end"]
        label = "YA" if cd < 0 else str(max(1, 3 - int(cd / (sc["hold"] / 3))))
        r = 95 + (8 * math.sin(cd * 12) if cd >= 0 else 0)
        d.ellipse((540 - r, 1020 - r, 540 + r, 1020 + r), fill=YEL, outline="#111", width=8)
        d.text((540, 1020), label, font=F("impact.ttf", 110), fill="#111", anchor="mm")
        im = camera(im, punch)
        title(im, [("AAP KYA", "white", 120), ("KAROGE?", YEL, 160)], 170, ease_back(t / 0.45))
    else:  # steps
        im = Image.new("RGB", (W, H), "#13203a")
        d = ImageDraw.Draw(im)
        for x in range(0, W, 60):
            d.line([(x, 0), (x, H)], fill="#182847", width=2)
        for y in range(0, H, 60):
            d.line([(0, y), (W, y)], fill="#182847", width=2)
        starts = [c[0] for v in sc["voice"] for c in v["chunks"]]
        for i, txt in enumerate(sc["steps"]):
            k = ease_back((t - starts[i] + 0.1) / 0.4)
            if k <= 0:
                continue
            y0 = 520 + i * 215
            off = (1 - k) * W
            d.rounded_rectangle((80 + off, y0, 1000 + off, y0 + 180), 28, fill="white", outline="#111", width=6)
            d.ellipse((110 + off, y0 + 35, 220 + off, y0 + 145), fill="#2f9a4f", outline="#111", width=5)
            d.text((165 + off, y0 + 90), str(i + 1), font=F("impact.ttf", 76), fill="white", anchor="mm")
            size = 50
            while F("ariblk.ttf", size).getlength(txt) > 720 and size > 30:
                size -= 2
            d.text((250 + off, y0 + 90), txt, font=F("ariblk.ttf", size), fill="#111", anchor="lm")
        im = camera(im, punch)
        title(im, [(sc.get("steps_title", "SAHI TARIKA"), YEL, 140)], 220, ease_back(t / 0.45))

    d = ImageDraw.Draw(im)
    d.text((W - 40, 1830), HANDLE, font=F("ariblk.ttf", 34), fill="white", anchor="rm", stroke_width=4, stroke_fill="#111")
    ac = active_chunk(sc, t)
    if ac:
        caption(im, ac[0], ac[1], appear=ac[2] / 0.15)
    arr = np.asarray(im, dtype=np.float32)
    if red > 0:
        arr = arr * (1 - red) + np.array([255, 30, 20], np.float32) * red
    if sc.get("police"):  # red/blue siren wash from outside the window
        col = np.array([230, 40, 40] if int(t * 4) % 2 == 0 else [40, 80, 240], np.float32)
        arr = arr * 0.78 + col * 0.22
    if sc.get("tint"):  # mood grade, e.g. cold blue for thriller beats
        r_, g_, b_, a_ = sc["tint"]
        arr = arr * (1 - a_) + np.array([r_, g_, b_], np.float32) * a_
    arr *= VIG
    if t < 0.18:
        a = 0.6 * (1 - t / 0.18)
        arr = arr * (1 - a) + 255 * a
    return arr.clip(0, 255).astype(np.uint8)


# =========================================================================== audio
def env(n, a, r):
    e = np.ones(n, np.float32)
    na, nr = int(a * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] = np.minimum(e[-nr:], np.linspace(1, 0, nr))
    return e


def lowpass(x, alpha):
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += alpha[i] * (x[i] - acc)
        y[i] = acc
    return y


def build_audio(scenes, total, path):
    rng = np.random.default_rng(7)
    n = int(total * SR) + SR
    mix = np.zeros(n, np.float32)

    def add(sig, t, g=1.0):
        i = max(0, int(t * SR))
        j = min(n, i + len(sig))
        mix[i:j] += sig[: j - i] * g

    tt = np.arange(n) / SR
    split = next((s["t0"] for s in scenes if s["kind"] == "steps"), total)
    minor = sum(np.sin(2 * np.pi * f * tt) for f in (110.0, 130.8, 164.8, 220.0))
    major = sum(np.sin(2 * np.pi * f * tt) for f in (130.8, 164.8, 196.0, 261.6))
    trem = 0.75 + 0.25 * np.sin(2 * np.pi * 0.5 * tt)
    xf = np.clip((tt - split) / 0.6, 0, 1)
    mix += (0.008 * trem * (minor * (1 - xf) + major * xf)).astype(np.float32)
    voice = np.zeros(n, np.float32)

    for sc in scenes:
        t0, d = sc["t0"], sc["dur"]
        fx = sc.get("sfx", [])
        if "heartbeat" in fx:
            k = 0.0
            while k < d - 0.3:
                m = int(0.18 * SR)
                tb = np.arange(m) / SR
                add(np.sin(2 * np.pi * 58 * tb) * np.exp(-tb * 22), t0 + k, 0.45)
                add(np.sin(2 * np.pi * 52 * tb) * np.exp(-tb * 22), t0 + k + 0.22, 0.3)
                k += 0.85
        if "ring" in fx:  # Indian-style double ring
            k = 0.0
            while k < d - 0.5:
                for off in (0.0, 0.6):
                    m = int(0.4 * SR)
                    tb = np.arange(m) / SR
                    add((np.sin(2 * np.pi * 440 * tb) + np.sin(2 * np.pi * 480 * tb)) * env(m, 0.02, 0.05), t0 + k + off, 0.08)
                k += 2.4
        if "steps" in fx:  # slow heavy footsteps on stairs
            k = 0.3
            while k < d - 0.3:
                m = int(0.25 * SR)
                tb = np.arange(m) / SR
                add(np.sin(2 * np.pi * 70 * tb) * np.exp(-tb * 18) + 0.3 * rng.standard_normal(m) * np.exp(-tb * 40), t0 + k, 0.35)
                k += 0.9
        if "knock" in fx:  # handle rattle / door knock bursts
            for k in (0.6, 0.85, 1.1, 2.4, 2.6):
                if k < d:
                    m = int(0.12 * SR)
                    tb = np.arange(m) / SR
                    add(np.sin(2 * np.pi * 180 * tb) * np.exp(-tb * 35) + 0.4 * rng.standard_normal(m) * np.exp(-tb * 60), t0 + k, 0.4)
        if "creak" in fx:  # slow door/stair creak
            m = int(1.4 * SR)
            tb = np.arange(m) / SR
            f = 220 + 90 * np.sin(2 * np.pi * 0.7 * tb)
            add(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(m, 0.2, 0.4) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * tb)), t0 + 0.2, 0.06)
        if "siren" in fx:  # Indian police siren wail
            m = int(max(0.5, d - 0.2) * SR)
            tb = np.arange(m) / SR
            f = 750 + 300 * np.sin(2 * np.pi * 0.6 * tb)
            add(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(m, 0.8, 0.5), t0, 0.07)
        if "crash" in fx:
            m = int(1.2 * SR)
            tb = np.arange(m) / SR
            add(rng.standard_normal(m).astype(np.float32) * np.exp(-tb * 5), t0 + 0.05, 0.35)
            add(sum(np.sin(2 * np.pi * f * tb) for f in (523, 787, 1210, 1650)) * np.exp(-tb * 4), t0 + 0.05, 0.08)
        if sc.get("hiss"):
            m = int(d * SR)
            add(np.diff(rng.standard_normal(m + 1)).astype(np.float32) * env(m, 0.3, 0.3), t0, sc["hiss"])
        if sc["kind"] == "choice":
            k = 0.0
            while k < d - 0.3:
                m = int(0.18 * SR)
                tb = np.arange(m) / SR
                add(np.sin(2 * np.pi * 58 * tb) * np.exp(-tb * 22), t0 + k, 0.5)
                k += 0.75
            for i in range(3):
                m = int(0.08 * SR)
                tb = np.arange(m) / SR
                add(np.sin(2 * np.pi * 1500 * tb) * np.exp(-tb * 60), t0 + sc["vo_end"] + i * sc["hold"] / 3, 0.35)
        if sc.get("red"):
            m = int(1.4 * SR)
            tb = np.arange(m) / SR
            add(np.sin(2 * np.pi * 50 * tb) * np.exp(-tb * 3), t0, 0.6)
        if sc["kind"] == "steps":
            for v in sc["voice"]:
                for a, *_ in v["chunks"]:
                    m = int(0.7 * SR)
                    tb = np.arange(m) / SR
                    add((np.sin(2 * np.pi * 1320 * tb) + 0.5 * np.sin(2 * np.pi * 1980 * tb)) * np.exp(-tb * 6), t0 + a, 0.12)
        for v in sc["voice"]:
            pcm = v["pcm"]
            rms = float(np.sqrt(np.mean(pcm[np.abs(pcm) > 0.01] ** 2))) if np.any(np.abs(pcm) > 0.01) else 0.0
            g = min(4.0, 0.12 / rms) if rms > 0 else 1.0
            i = max(0, int((t0 + v["start"]) * SR))
            j = min(n, i + len(pcm))
            voice[i:j] += pcm[: j - i] * g

    # Effects and music step back while anyone speaks, so lines are never buried.
    active = (np.abs(voice) > 0.01).astype(np.float32)
    win = int(0.25 * SR)
    duck = np.convolve(active, np.ones(win, np.float32) / win, mode="same").clip(0, 1)
    duck = np.convolve((duck > 0.02).astype(np.float32), np.ones(win, np.float32) / win, mode="same")
    # Voices only. Synthesized thumps, static and hums sound fake ("dhoos dhoos", "fus fus"), so they stay out
    # unless SYNTH_FX is switched on. Add real recorded effects here when a library is available.
    mix = (mix * (1 - 0.85 * duck) + voice) if SYNTH_FX else voice
    try:  # real recorded effects (sfx.py): rain beds, knocks... silent where no recording exists
        import sfx
        mix = mix + sfx.real_track(scenes, n, SR, duck)
        if sfx.missing:
            print("  sfx: no recording yet for", ", ".join(sorted(sfx.missing)), "(silent)")
    except ImportError:
        pass
    mix = mix[: int(total * SR)]
    mix /= max(1e-6, np.abs(mix).max() / 0.92)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((mix * 32767).astype(np.int16).tobytes())


# =========================================================================== episode
def render_episode(ep):
    out = OUT / ep["slug"]
    out.mkdir(parents=True, exist_ok=True)
    scenes = [dict(s) for s in ep["scenes"]]
    for s in scenes:
        if s["kind"] == "steps":
            assert sum(len(l[3]) for l in s["lines"]) == len(s["steps"]), f"{ep['slug']}: one caption chunk per step"
    total = build_timeline(scenes)
    print(f"[{ep['slug']}] {total:.1f}s  " + "  ".join(f"{s['kind']}={s['dur']:.1f}" for s in scenes))

    video = out / "video_noaudio.mp4"
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                            "-pix_fmt", "yuv420p", str(video)], stdin=subprocess.PIPE)
    frames = int(total * FPS)
    for fi in range(frames):
        gt = fi / FPS
        sc = next((s for s in scenes if s["t0"] <= gt < s["t0"] + s["dur"]), scenes[-1])
        enc.stdin.write(render_frame(sc, gt - sc["t0"]).tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        raise RuntimeError("ffmpeg video encode failed")

    wav = out / "mix.wav"
    build_audio(scenes, total, wav)
    final = out / "short.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(wav), "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac",
                    "-b:a", "192k", "-shortest", str(final)], check=True)
    video.unlink()
    wav.unlink()

    # QA contact sheet: one frame from 70% into every scene
    inputs = []
    for s in scenes:
        inputs += ["-ss", f"{s['t0'] + s['dur'] * 0.7:.2f}", "-i", str(final)]
    n = len(scenes)
    fc = "".join(f"[{i}:v]scale=300:-1[v{i}];" for i in range(n)) + "".join(f"[v{i}]" for i in range(n)) + f"hstack=inputs={n}"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", fc, "-frames:v", "1", str(out / "qa_sheet.png")],
                   check=True)

    seo = ep["seo"]
    meta = dict(title=seo["title"], description=seo["description"], tags=seo["tags"], categoryId=seo.get("categoryId", "27"),
                projectId=f"pov-safety-{ep['slug']}", madeForKids=False, notifySubscribers=True, language="hi",
                durationSeconds=round(total, 2), width=W, height=H)
    (out / "schedule_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[{ep['slug']}] done -> {final}")
    return final
