"""
Long-form 16:9 story renderer (1920x1080) for KESHAV ANIM FF "Raat Ki Kahaaniyan" — dialogue-only family dramas
with one or two "aap kya karte?" moments and a short narrated lesson at the very end.

Reuses the shorts engine for characters, Gemini voices (via AnimStudio), timeline and the voices-only mix.
Scene layers draw back to front: ("bg", name) | ("fg", name) | ("actor", style, x, y, s, mood, look, opts) |
("prop", name, x, by, s, opts).  Optional per-scene: rain, water=(from_level, to_level), tint, cam, shake, chips.
"""
import json
import math
import random
import subprocess
import sys
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import engine as E
from storyboard import fit_captions

LW, LH, FPS = 1920, 1080, E.FPS
YEL = "#ffd23f"
RED = "#ff3b30"

# extra cast for long stories
E.GEMINI_CAST.setdefault("kaka", ("Iapetus", "old Indian villager in his sixties, rustic warm Hindi"))
E.GEMINI_CAST.setdefault("police", ("Alnilam", "Indian police inspector, firm and calm Hindi"))
E.VOICES.setdefault("kaka", (E.MADHUR, "-16Hz", "+0%"))
E.VOICES.setdefault("police", (E.MADHUR, "-10Hz", "+6%"))
E.STYLES.setdefault("kaka", dict(hair="thin", outfit="kurta", c1="#c9a46a", c2="#a8854f", sleeve="#c9a46a", bindi=False,
                                 earrings=False, skin="#8f5a32", voice="kaka", moustache=True))
E.GEMINI_CAST.setdefault("fireman", ("Rasalgethi", "Indian fire officer, loud, calm and commanding Hindi"))
E.VOICES.setdefault("fireman", (E.MADHUR, "-6Hz", "+8%"))
E.STYLES.setdefault("fireman", dict(hair="short", outfit="tshirt", c1="#b3261e", c2="#7f1a14", sleeve="#b3261e", bindi=False,
                                    earrings=False, skin="#a0683c", voice="fireman", moustache=True))
E.GEMINI_CAST.setdefault("aurat", ("Aoede", "Indian woman in her thirties, natural conversational Hindi"))
E.VOICES.setdefault("aurat", (E.SWARA, "-6Hz", "+6%"))
E.STYLES.setdefault("aurat", dict(hair="bun", outfit="saree", c1="#2e8b57", c2="#c9a227", sleeve="#6a3d9a", bindi=False,
                                  earrings=True, skin="#b97a4a", voice="aurat"))
E.GEMINI_CAST.setdefault("nakli", ("Orus", "Indian man in his thirties, smooth and overly polite, slightly suspicious Hindi"))
E.VOICES.setdefault("nakli", (E.MADHUR, "-4Hz", "+4%"))
E.STYLES.setdefault("nakli", dict(hair="short", outfit="tshirt", c1="#2b5fa8", c2="#1d417a", sleeve="#2b5fa8", bindi=False,
                                  earrings=False, skin="#9a6338", voice="nakli", moustache=True))
E.GEMINI_CAST.setdefault("sunny", ("Umbriel", "Indian teenage boy, easy-going, panics fast, natural conversational Hindi"))
E.VOICES.setdefault("sunny", (E.MADHUR, "+16Hz", "+10%"))
E.STYLES.setdefault("sunny", dict(hair="short", outfit="tshirt", c1="#2f9a4f", c2="#1f6b36", sleeve="#2f9a4f", bindi=False,
                                  earrings=False, skin="#b07444", voice="sunny"))
E.GEMINI_CAST.setdefault("doctor", ("Schedar", "Indian doctor in her forties, calm, clear, kind Hindi"))
E.VOICES.setdefault("doctor", (E.SWARA, "-2Hz", "+4%"))
E.STYLES.setdefault("doctor", dict(hair="bun", outfit="tshirt", c1="#f4f4f4", c2="#d9d9d9", sleeve="#f4f4f4", bindi=True,
                                   earrings=False, skin="#a86a3d", voice="doctor", coat=True, stethoscope=True))
E.GEMINI_CAST.setdefault("operator", ("Achernar", "Indian 108 ambulance call-centre operator, calm, slow, clear instructions in Hindi"))
E.VOICES.setdefault("operator", (E.SWARA, "-4Hz", "+0%"))
E.STYLES.setdefault("police", dict(hair="short", outfit="tshirt", c1="#b59a5b", c2="#8c7640", sleeve="#b59a5b", bindi=False,
                                   earrings=False, skin="#a0683c", voice="police", moustache=True))


# =========================================================================== backgrounds (static, cached)
# ---- distinct looks: every character has their own face shape, hair and one or two details, so nobody reads as a
# copy at small size (owner, 31 Dec: "their face looks the same, their haircut the same")
LOOKS = {
    "beta":    dict(hair="side", face="oval"),                                        # Rahul: side parting, long face
    "papa":    dict(face="square"),                                                   # thin hair, glasses, moustache
    "mummy":   dict(face="oval", nosepin=True),                                       # bun, bindi, studs, nose pin
    "beti":    dict(face="chubby"),                                                   # pigtails, round cheeks
    "dost":    dict(hair="curly", face="chubby"),                                     # curly mop
    "sunny":   dict(hair="short", face="square", cap="#d7263d"),                      # red cap
    "ajnabi":  dict(hair="short", face="square", stubble="#5b3b2c", cap="#2a2a2a"),   # stranger: dark cap, stubble
    "nakli":   dict(hair="side", face="oval", stubble="#5b3b2c"),                     # scammer: slick hair, stubble
    "kaka":    dict(hair="bald", hair_col="#e8e6e0", beard="#efedea", shawl="#7a4b2a", stick=True, face="oval",
                    moustache=False),                                                 # elder: bald, white beard, shawl, stick
    "aurat":   dict(hair="braid", face="chubby", earrings="hoop"),                    # neighbour: braid, hoops
    "doctor":  dict(hair="bob", face="oval", bindi=False, glasses=True),              # doctor: bob cut, glasses, coat
    "police":  dict(face="square", cap="#8c7640", badge=True),                        # khaki peaked cap + badge
    "fireman": dict(face="round", helmet="#f2c230"),                                  # yellow helmet
}
for _k, _v in LOOKS.items():
    if _k in E.STYLES:
        E.STYLES[_k].update(_v)


def _rgba():
    return Image.new("RGBA", (LW, LH), (0, 0, 0, 0))


def _night_sky(d, y1, top="#070b1f", bottom="#1b2a55"):
    a, b = np.array(Image.new("RGB", (1, 1), top).getpixel((0, 0))), np.array(Image.new("RGB", (1, 1), bottom).getpixel((0, 0)))
    for y in range(y1):
        c = tuple(int(v) for v in a + (b - a) * y / max(1, y1))
        d.line([(0, y), (LW, y)], fill=c)


def _trees(d, base, colour, seed, n=14, hmin=160, hmax=320):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.randint(-80, LW + 80)
        h = rnd.randint(hmin, hmax)
        w = h * 0.55
        d.ellipse((x - w, base - h, x + w, base + 20), fill=colour)
        d.rectangle((x - 10, base - 20, x + 10, base + 30), fill=colour)


def bg_car_cabin(day=False):
    """Inside the car, camera on the dashboard looking back: side windows, rear window, rear seat. day=True: parked in
    hard sunshine (bright glass, warm cabin, no cabin light)."""
    im = Image.new("RGB", (LW, LH), "#1a1d26" if not day else "#4a3a30")
    d = ImageDraw.Draw(im)
    for box in WINDOWS:
        d.rounded_rectangle(box, 40, fill="#0c1430" if not day else "#ffe9a8")
        x0, y0, x1, y1 = box
        _trees(d, y1 - 30, "#060a18" if not day else "#b9a46a", seed=x0, n=5, hmin=60, hmax=150)
    d.rounded_rectangle((-40, -60, LW + 40, 120), 60, fill="#2a2e3a" if not day else "#6a5646")  # roof liner
    if not day:
        d.ellipse((880, 40, 1040, 90), fill="#f3e3a0")  # cabin light
    d.rounded_rectangle((330, 520, 1590, 1000), 70, fill="#3a3340", outline="#111", width=8)  # rear bench
    d.rounded_rectangle((330, 520, 1590, 600), 50, fill="#463d4d")
    return im


WINDOWS = [(40, 150, 360, 560), (1560, 150, 1880, 560), (560, 150, 1360, 470)]


def fg_front_seats():
    im = _rgba()
    d = ImageDraw.Draw(im)
    for cx in (620, 1300):
        d.rounded_rectangle((cx - 260, 640, cx + 260, 1100), 80, fill="#4a3f52", outline="#111", width=8)
        d.rounded_rectangle((cx - 120, 560, cx + 120, 660), 40, fill="#4a3f52", outline="#111", width=8)  # headrest
    return im


def fg_dash():
    im = _rgba()
    d = ImageDraw.Draw(im)
    d.rectangle((0, 950, LW, LH), fill="#14161c")
    d.rounded_rectangle((-50, 900, LW + 50, 1000), 40, fill="#22252e", outline="#111", width=6)
    d.arc((380, 760, 860, 1240), 200, 340, fill="#0d0e12", width=46)  # steering wheel rim from behind
    d.rounded_rectangle((1580, 760, 1760, 960), 22, fill="#0d0e12", outline="#333", width=6)  # phone holder
    return im


def bg_road_night():
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    _night_sky(d, 640)
    d.ellipse((1580, 90, 1690, 200), fill="#e9ecf5")
    _trees(d, 660, "#0b1226", seed=3, n=18)
    d.rectangle((0, 640, LW, LH), fill="#1d2232")
    d.polygon([(0, 760), (LW, 760), (LW, 1000), (0, 1000)], fill="#2c3142")  # road band
    d.rectangle((0, 1000, LW, LH), fill="#14220f")
    return im


def bg_village_night():
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    _night_sky(d, 620, "#05070f", "#141b33")
    _trees(d, 640, "#070c18", seed=11, n=24, hmin=200, hmax=380)
    d.rectangle((0, 620, LW, LH), fill="#16200f")
    d.polygon([(700, 620), (1220, 620), (1700, LH), (220, LH)], fill="#3a3326")  # mud road towards camera
    d.rectangle((120, 520, 330, 640), fill="#1a1a1a")
    d.rectangle((140, 535, 310, 600), fill="#d8c24a")
    d.text((225, 568), "PULIYA", font=E.F("impact.ttf", 46), fill="#111", anchor="mm")
    d.rectangle((215, 640, 235, 760), fill="#1a1a1a")
    return im


UNDER_WATER_Y = 760  # flood surface in the underpass scenes


def bg_underpass(dawn=False):
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    if dawn:
        for y in range(560):
            c = (int(70 + 120 * y / 560), int(80 + 90 * y / 560), int(120 + 40 * y / 560))
            d.line([(0, y), (LW, y)], fill=c)
    else:
        _night_sky(d, 560)
    _trees(d, 470, "#2a3550" if dawn else "#0a1022", seed=5, n=20)
    # railway embankment + concrete arch
    d.rectangle((0, 300, LW, 470), fill="#5c6270" if dawn else "#2e3340")
    d.rectangle((0, 280, LW, 310), fill="#6f6f6f" if dawn else "#3c3c44")
    for x in range(0, LW, 70):
        d.rectangle((x, 268, x + 40, 282), fill="#4a3a2a")
    d.rectangle((560, 330, 1360, 820), fill="#0a0c12")
    d.rectangle((520, 300, 600, 820), fill="#7a7f8a" if dawn else "#3f4450")
    d.rectangle((1320, 300, 1400, 820), fill="#7a7f8a" if dawn else "#3f4450")
    d.rectangle((520, 300, 1400, 350), fill="#868b96" if dawn else "#4a4f5c")
    d.text((960, 326), "RAILWAY UNDERPASS", font=E.F("ariblk.ttf", 30), fill="#ddd" if dawn else "#9aa0ad", anchor="mm")
    # banks either side, sloping down to the dip
    bank = "#4a5a2e" if dawn else "#18240f"
    d.polygon([(0, 620), (520, 700), (520, LH), (0, LH)], fill=bank)
    d.polygon([(LW, 620), (1400, 700), (1400, LH), (LW, LH)], fill=bank)
    d.polygon([(0, 640), (560, 800), (1360, 800), (LW, 640), (LW, 700), (1360, 860), (560, 860), (0, 700)], fill="#3b3a36")
    # danger board on the left bank
    d.rectangle((160, 470, 420, 600), fill="#c9302c", outline="#111", width=5)
    d.text((290, 512), "PAANI BHARA", font=E.F("impact.ttf", 40), fill="white", anchor="mm")
    d.text((290, 560), "AAGE KHATRA", font=E.F("impact.ttf", 40), fill="white", anchor="mm")
    d.rectangle((280, 600, 300, 700), fill="#222")
    return im


def bg_flat_night(hh=2, mm=15, num="904", day=False):
    im = Image.new("RGB", (LW, LH), "#2a3350")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, LW, 760), fill="#34406a")  # wall
    for x in range(0, LW, 120):
        d.line([(x, 0), (x, 760)], fill="#303b62", width=3)
    d.rectangle((0, 760, LW, LH), fill="#4a3b30")  # floor
    for x in range(-400, LW + 400, 160):
        d.line([(x, 760), (x - 300, LH)], fill="#3f3228", width=3)
    # window with city lights
    if day:
        d.rectangle((120, 150, 620, 560), fill="#9fd0f0", outline="#1b1b1b", width=12)
        for x0, h in ((140, 160), (260, 220), (420, 130), (520, 190)):
            d.rectangle((x0, 560 - h, x0 + 90, 556), fill="#c9c2b5", outline="#8a8478", width=3)
        d.line([(370, 150), (370, 560)], fill="#1b1b1b", width=10)
    else:
        d.rectangle((120, 150, 620, 560), fill="#0a1230", outline="#1b1b1b", width=12)
        rnd = random.Random(2)
        for _ in range(60):
            x, y = rnd.randint(140, 600), rnd.randint(300, 540)
            d.rectangle((x, y, x + 10, y + 14), fill=rnd.choice(["#f3d36b", "#d9b94c", "#6b7cc9"]))
        d.line([(370, 150), (370, 560)], fill="#1b1b1b", width=10)
        d.ellipse((470, 190, 540, 260), fill="#e9ecf5")
    # wall clock 2:15
    d.ellipse((900, 120, 1040, 260), fill="#f4efe2", outline="#1b1b1b", width=8)
    ma = math.radians(mm * 6 - 90)
    ha = math.radians((hh % 12 + mm / 60) * 30 - 90)
    d.line([(970, 190), (970 + 52 * math.cos(ma), 190 + 52 * math.sin(ma))], fill="#1b1b1b", width=6)
    d.line([(970, 190), (970 + 34 * math.cos(ha), 190 + 34 * math.sin(ha))], fill="#1b1b1b", width=9)
    # family photo
    d.rectangle((700, 300, 860, 420), fill="#c9a46a", outline="#1b1b1b", width=8)
    # sofa
    d.rounded_rectangle((180, 640, 980, 900), 50, fill="#7a3b4c", outline="#1b1b1b", width=8)
    d.rounded_rectangle((180, 560, 980, 700), 50, fill="#8c4659", outline="#1b1b1b", width=8)
    # main door, right
    d.rectangle((1380, 220, 1720, 800), fill="#6b4226", outline="#1b1b1b", width=10)
    d.rectangle((1420, 260, 1680, 480), outline="#55331d", width=6)
    d.rectangle((1420, 520, 1680, 760), outline="#55331d", width=6)
    d.ellipse((1430, 500, 1462, 532), fill="#d8b84a", outline="#1b1b1b", width=4)
    d.text((1550, 240), num, font=E.F("ariblk.ttf", 34), fill="#e7d19a", anchor="mt")
    if not day:
        d.rectangle((1380, 796, 1720, 808), fill="#ffb347")  # glow in the gap
    return im


def bg_corridor(floor="9", nb="903"):
    im = Image.new("RGB", (LW, LH), "#565b66")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, LW, 160), fill="#3a3e46")  # ceiling
    for x in range(200, LW, 400):
        d.rectangle((x, 60, x + 160, 90), fill="#e8e3c4")
    d.rectangle((0, 160, LW, 780), fill="#8c8f96")
    d.rectangle((0, 780, LW, LH), fill="#5a5148")
    for x in range(0, LW, 140):
        d.line([(x, 780), (x, LH)], fill="#4f473f", width=3)
    # lift
    d.rectangle((260, 260, 740, 780), fill="#5b5f66", outline="#1b1b1b", width=10)
    d.rectangle((290, 290, 495, 780), fill="#b8bcc4", outline="#1b1b1b", width=6)
    d.rectangle((505, 290, 710, 780), fill="#b8bcc4", outline="#1b1b1b", width=6)
    d.rectangle((420, 200, 580, 250), fill="#111")
    d.text((500, 225), floor, font=E.F("impact.ttf", 40), fill="#ff5a3c", anchor="mm")
    d.rounded_rectangle((770, 440, 830, 560), 10, fill="#2b2e33", outline="#1b1b1b", width=5)
    d.ellipse((782, 470, 818, 506), fill="#ffd23f")
    d.text((500, 330), "LIFT", font=E.F("ariblk.ttf", 40), fill="#444", anchor="mm")
    # exit door + green sign
    d.rectangle((1180, 300, 1500, 780), fill="#7a2f2f", outline="#1b1b1b", width=10)
    d.rectangle((1430, 520, 1460, 560), fill="#d8b84a")
    d.rounded_rectangle((1210, 200, 1470, 270), 10, fill="#1f9d55", outline="#1b1b1b", width=5)
    d.text((1340, 235), "SEEDHI / EXIT", font=E.F("ariblk.ttf", 30), fill="white", anchor="mm")
    # neighbour door 903
    d.rectangle((1620, 280, 1880, 780), fill="#6b4226", outline="#1b1b1b", width=10)
    d.text((1750, 300), nb, font=E.F("ariblk.ttf", 30), fill="#e7d19a", anchor="mt")
    d.ellipse((1640, 520, 1668, 548), fill="#d8b84a")
    return im


def bg_stairwell(floor="9"):
    im = Image.new("RGB", (LW, LH), "#4c5059")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, LW, LH), fill="#6e727b")
    steps = 9
    for i in range(steps):
        x0 = 300 + i * 150
        y0 = 520 + i * 70
        d.rectangle((x0, y0, LW, y0 + 70), fill="#8f8a80" if i % 2 else "#a09a8f", outline="#3a3632", width=4)
    d.rectangle((0, 520, 300, LH), fill="#a09a8f", outline="#3a3632", width=4)  # landing
    d.line([(300, 380), (LW, 380 + 70 * 11)], fill="#2b2b2b", width=14)  # handrail
    for i in range(10):
        x = 330 + i * 160
        y = 380 + (x - 300) * 70 / 150
        d.line([(x, y), (x, y + 140)], fill="#2b2b2b", width=6)
    d.rounded_rectangle((1380, 150, 1620, 250), 12, fill="#f3efe4", outline="#1b1b1b", width=6)
    d.text((1500, 200), f"FLOOR {floor}", font=E.F("impact.ttf", 54), fill="#1b1b1b", anchor="mm")
    return im


BUILD_X0, BUILD_X1, FLOOR_H, ROOF_Y = 560, 1360, 92, 80


def floor_y(n):  # top of floor n (1 = ground), 10 floors visible
    return ROOF_Y + (10 - n) * FLOOR_H


def bg_building_ext():
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    _night_sky(d, LH, "#050814", "#18213f")
    rnd = random.Random(8)
    for x0 in (0, 1500):  # neighbouring blocks
        d.rectangle((x0, 260, x0 + 420, LH), fill="#141a2e")
        for _ in range(30):
            x, y = rnd.randint(x0 + 20, x0 + 390), rnd.randint(280, 1000)
            d.rectangle((x, y, x + 22, y + 28), fill=rnd.choice(["#2a3150", "#c9a94a"]))
    d.rectangle((BUILD_X0, ROOF_Y, BUILD_X1, LH), fill="#5a5f6e", outline="#111", width=8)
    for n in range(1, 11):
        y = floor_y(n)
        d.line([(BUILD_X0, y + FLOOR_H), (BUILD_X1, y + FLOOR_H)], fill="#474b58", width=4)
        for k in range(4):
            wx = BUILD_X0 + 50 + k * 190
            lit = n not in (6, 7) and rnd.random() < 0.35
            d.rectangle((wx, y + 18, wx + 120, y + 72), fill="#e7c769" if lit else "#1c2238", outline="#111", width=4)
    # 9th floor balcony
    by = floor_y(9)
    d.rectangle((BUILD_X0 + 420, by + 60, BUILD_X0 + 720, by + 92), fill="#3c404c", outline="#111", width=5)
    for k in range(9):
        x = BUILD_X0 + 430 + k * 35
        d.line([(x, by + 30), (x, by + 62)], fill="#222", width=4)
    d.line([(BUILD_X0 + 420, by + 30), (BUILD_X0 + 720, by + 30)], fill="#222", width=6)
    d.rectangle((0, 1040, LW, LH), fill="#20232b")
    return im


def bg_balcony():
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    _night_sky(d, LH, "#060915", "#3a1e1a")  # orange glow from the fire below
    d.rectangle((0, 0, 380, LH), fill="#4e5260")  # wall left
    d.rectangle((60, 160, 340, 900), fill="#20283f", outline="#111", width=10)  # sliding door
    rnd = random.Random(12)
    d.rectangle((1100, 200, 1920, LH), fill="#141a2e")  # opposite tower
    for _ in range(40):
        x, y = rnd.randint(1120, 1890), rnd.randint(220, 1000)
        d.rectangle((x, y, x + 26, y + 30), fill=rnd.choice(["#2a3150", "#c9a94a", "#2a3150"]))
    d.rectangle((0, 880, LW, LH), fill="#3c404c")  # balcony floor
    return im


def bg_balcony_day():
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    for y in range(LH):  # afternoon sky
        k = y / LH
        d.line([(0, y), (LW, y)], fill=(int(120 + 70 * k), int(180 + 40 * k), int(235 + 10 * k)))
    rnd = random.Random(21)
    d.rectangle((1050, 150, 1920, LH), fill="#c9b79c")  # opposite tower in daylight
    for row in range(8):
        for col in range(7):
            x, y = 1090 + col * 118, 190 + row * 110
            d.rectangle((x, y, x + 70, y + 66), fill=rnd.choice(["#7fa3c4", "#93b5d3", "#6d8fae"]), outline="#8a7a62", width=4)
    d.rectangle((640, 420, 1000, LH), fill="#d8cdb8")  # a farther, lower block
    for row in range(5):
        for col in range(3):
            x, y = 670 + col * 110, 450 + row * 100
            d.rectangle((x, y, x + 60, y + 56), fill="#9db9cf", outline="#9c8f78", width=3)
    d.rectangle((0, 0, 380, LH), fill="#e6dccb")  # own wall, light paint
    d.rectangle((60, 160, 340, 900), fill="#8fb3cf", outline="#5b4a36", width=10)  # sliding glass door
    d.line([(200, 160), (200, 900)], fill="#5b4a36", width=8)
    d.rectangle((0, 880, LW, LH), fill="#b9ab94")  # balcony floor tiles
    for x in range(0, LW, 120):
        d.line([(x, 880), (x - 60, LH)], fill="#a89a82", width=3)
    # AC outdoor unit on a bracket OUTSIDE the railing, right side, lower than the rail top
    d.rectangle((1480, 830, 1800, 1010), fill="#e9e9e4", outline="#7c7c76", width=6)
    d.ellipse((1530, 850, 1680, 1000), fill="#cfcfc9", outline="#7c7c76", width=5)
    for i in range(6):
        a0 = i * math.pi / 3
        d.line([(1605, 925), (1605 + 62 * math.cos(a0), 925 + 62 * math.sin(a0))], fill="#9a9a94", width=6)
    d.line([(1470, 1010), (1820, 1010)], fill="#55554f", width=10)  # bracket
    d.rectangle((420, 860, 520, 960), fill="#b5653a", outline="#6a3a1f", width=5)  # flower pot
    d.ellipse((400, 760, 540, 880), fill="#3f8f4a")
    return im


def fg_balcony_rail():
    im = _rgba()
    d = ImageDraw.Draw(im)
    d.rectangle((380, 760, LW, 790), fill="#1d1d1d")
    for x in range(400, LW, 70):
        d.rectangle((x, 790, x + 14, 1000), fill="#1d1d1d")
    d.rectangle((380, 990, LW, 1010), fill="#1d1d1d")
    return im


def bg_street_fire(dawn=False, burnt=True):
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    if dawn:
        for y in range(LH):
            c = (int(80 + 110 * y / LH), int(90 + 80 * y / LH), int(130 + 30 * y / LH))
            d.line([(0, y), (LW, y)], fill=c)
    else:
        _night_sky(d, LH, "#050814", "#1d2240")
    d.rectangle((1100, 0, 1800, 820), fill="#6a6f7e" if dawn else "#4a4f5e", outline="#111", width=8)  # the tower, close
    for r in range(8):
        for k in range(4):
            x, y = 1140 + k * 165, 30 + r * 100
            burnt_w = burnt and r in (3, 4) and k in (1, 2)
            d.rectangle((x, y, x + 110, y + 60), fill="#1a1a1a" if burnt_w else ("#9aa3b8" if dawn else "#1c2238"), outline="#111", width=4)
    d.rectangle((0, 820, LW, LH), fill="#2c2f38" if not dawn else "#55596a")  # road
    d.rectangle((0, 800, LW, 830), fill="#8a8a8a")  # footpath edge
    return im


def bg_highway_dark():
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    _night_sky(d, 620, "#03050c", "#10162b")
    _trees(d, 640, "#060912", seed=21, n=26, hmin=180, hmax=360)
    d.rectangle((0, 620, LW, LH), fill="#121a10")
    d.polygon([(0, 760), (LW, 760), (LW, 1010), (0, 1010)], fill="#262a36")
    for x in range(0, LW, 220):
        d.rectangle((x, 878, x + 110, 890), fill="#c9c9c9")
    d.rounded_rectangle((1700, 700, 1780, 770), 12, fill="#f1f1f1", outline="#111", width=4)  # km stone
    d.chord((1700, 670, 1780, 730), 180, 360, fill="#e0a21b", outline="#111", width=4)
    d.text((1740, 742), "112", font=E.F("ariblk.ttf", 22), fill="#111", anchor="mm")
    d.text((1740, 712), "NH48", font=E.F("ariblk.ttf", 14), fill="#111", anchor="mm")
    return im


def fg_bushes():
    im = _rgba()
    d = ImageDraw.Draw(im)
    rnd = random.Random(31)
    for _ in range(26):
        x, r = rnd.randint(-60, 900), rnd.randint(70, 140)
        y = rnd.randint(860, 1010)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(12, 26, 14, 255), outline=(6, 14, 8, 255))
    return im


def bg_chowki(dawn=False):
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    if dawn:
        for y in range(640):
            c = (int(80 + 110 * y / 640), int(90 + 80 * y / 640), int(130 + 30 * y / 640))
            d.line([(0, y), (LW, y)], fill=c)
    else:
        _night_sky(d, 640, "#04060f", "#141b33")
    _trees(d, 640, "#2a3550" if dawn else "#070b16", seed=41, n=16)
    d.rectangle((0, 640, LW, LH), fill="#2b2f38" if not dawn else "#5a5e6a")
    # booth
    d.rectangle((1180, 300, 1640, 760), fill="#e8e1cf", outline="#111", width=8)
    d.rectangle((1150, 260, 1670, 320), fill="#1f4e9a", outline="#111", width=6)
    d.text((1410, 290), "POLICE CHOWKI", font=E.F("impact.ttf", 46), fill="white", anchor="mm")
    d.rectangle((1240, 380, 1420, 520), fill="#f4e7a1" if not dawn else "#c9d2e0", outline="#111", width=6)
    d.rectangle((1470, 420, 1590, 760), fill="#6b4226", outline="#111", width=6)
    d.rectangle((1250, 340, 1410, 352), fill="#ffffff")  # tube light
    if not dawn:
        d.polygon([(1180, 760), (1640, 760), (1800, LH), (1020, LH)], fill="#3a3e48")  # lit patch
    return im


def bg_office_night():
    im = Image.new("RGB", (LW, LH), "#1c2233")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, LW, 780), fill="#252d44")
    d.rectangle((1100, 120, 1800, 600), fill="#070c22", outline="#111", width=12)  # window, city at night
    rnd = random.Random(41)
    for _ in range(70):
        x, y = rnd.randint(1120, 1780), rnd.randint(300, 580)
        d.rectangle((x, y, x + 12, y + 16), fill=rnd.choice(["#f3d36b", "#6b7cc9", "#d9b94c"]))
    d.line([(1450, 120), (1450, 600)], fill="#111", width=10)
    for x in range(160, 900, 260):  # ceiling tube lights, mostly off
        d.rectangle((x, 40, x + 180, 62), fill="#3a425c" if x > 200 else "#e8e3c4")
    d.rectangle((0, 780, LW, LH), fill="#3b3a40")
    d.rectangle((120, 760, 1000, 800), fill="#5b4632", outline="#111", width=6)  # desk
    d.rectangle((420, 560, 760, 760), fill="#111", outline="#000", width=6)  # monitor
    d.rectangle((440, 580, 740, 740), fill="#3d6fb3")
    d.text((590, 660), "NIGHT SHIFT", font=E.F("ariblk.ttf", 30), fill="#dfe8f5", anchor="mm")
    return im


def bg_river(evening=False):
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    top, mid = ((40, 36, 90), (120, 70, 90)) if evening else ((250, 150, 70), (255, 205, 120))
    for y in range(600):
        k = y / 600
        d.line([(0, y), (LW, y)], fill=tuple(int(top[i] + (mid[i] - top[i]) * k) for i in range(3)))
    sun = (1400, 470)
    if not evening:
        d.ellipse((sun[0] - 70, sun[1] - 70, sun[0] + 70, sun[1] + 70), fill="#ffe08a")
    _trees(d, 600, "#2b2a35" if evening else "#4b3a3a", seed=51, n=30, hmin=60, hmax=140)  # far bank
    d.rectangle((0, 590, LW, 610), fill="#3b3a3a")
    river = (38, 70, 104) if evening else (64, 112, 140)
    d.rectangle((0, 610, LW, LH), fill=river)
    for i in range(26):  # current streaks
        rnd = random.Random(i)
        x, y = rnd.randint(0, LW), rnd.randint(640, 1060)
        d.line([(x, y), (x + rnd.randint(80, 200), y)], fill=(150, 190, 210) if not evening else (90, 120, 150), width=3)
    d.polygon([(0, 640), (900, 640), (700, LH), (0, LH)], fill="#8a7255" if not evening else "#5b4b3a")  # near bank
    for k in range(4):  # ghat steps
        y = 700 + k * 90
        d.rectangle((0, y, 860 - k * 52, y + 24), fill="#a89a86" if not evening else "#6f665a", outline="#3b3328", width=3)
    d.rectangle((150, 520, 166, 700), fill="#3b3328")  # warning sign
    d.rounded_rectangle((40, 430, 300, 540), 10, fill="#f2e9d6", outline="#b3261e", width=8)
    d.text((170, 462), "KHATRA", font=E.F("impact.ttf", 44), fill="#b3261e", anchor="mm")
    d.text((170, 510), "GEHRA PAANI", font=E.F("ariblk.ttf", 26), fill="#111", anchor="mm")
    return im


def bg_lift_inside(dark=True):
    im = Image.new("RGB", (LW, LH), "#5d6470")
    d = ImageDraw.Draw(im)
    d.polygon([(0, 0), (360, 120), (360, 900), (0, LH)], fill="#4a505a")  # left wall
    d.polygon([(LW, 0), (1560, 120), (1560, 900), (LW, LH)], fill="#4a505a")  # right wall
    d.rectangle((360, 120, 1560, 900), fill="#7a818d")  # back wall, steel panels
    for x in range(360, 1560, 200):
        d.line([(x, 120), (x, 900)], fill="#6a717c", width=4)
    d.line([(360, 640), (1560, 640)], fill="#9aa0aa", width=10)  # hand rail
    d.polygon([(0, LH), (360, 900), (1560, 900), (LW, LH)], fill="#3a3a40")  # floor
    d.rectangle((0, 0, LW, 120), fill="#2b2e35")
    d.polygon([(1640, 300), (1760, 260), (1760, 720), (1640, 700)], fill="#2b2e33", outline="#111")  # button panel
    for i in range(8):
        y = 330 + i * 44
        d.ellipse((1680, y, 1712, y + 32), fill="#d8d8d8", outline="#111", width=3)
    d.ellipse((1678, 680 - 20, 1716, 680 + 18), fill="#e0a21b", outline="#111", width=3)  # alarm bell button
    d.text((1700, 300), "7", font=E.F("impact.ttf", 30), fill="#ff5a3c", anchor="mm")
    d.rectangle((860, 40, 1060, 80), fill="#f2d16b" if dark else "#f4f4f4")  # emergency light
    d.text((960, 96), "ALARM: PEELA BATAN", font=E.F("ariblk.ttf", 22), fill="#e8e0c0", anchor="mm")
    if dark:
        arr = np.asarray(im, np.float32)
        yy, xx = np.mgrid[0:LH, 0:LW]
        glow = np.clip(1.15 - np.hypot(xx - 960, (yy - 60) * 1.3) / 1300, 0.35, 1.0)[..., None]
        im = Image.fromarray((arr * glow * np.array([1.0, 0.95, 0.75])).clip(0, 255).astype(np.uint8))
    return im


def bg_mela(desk=False):
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    _night_sky(d, 700, "#0a0820", "#3a2350")
    cx, cy, r = 1500, 360, 280  # giant wheel
    for k in range(12):
        a = k * math.pi / 6
        d.line([(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a))], fill="#c9a94a", width=5)
        d.ellipse((cx + r * math.cos(a) - 22, cy + r * math.sin(a) - 16, cx + r * math.cos(a) + 22, cy + r * math.sin(a) + 16),
                  fill=["#e04848", "#3fa7e0", "#f2c94c"][k % 3], outline="#111", width=3)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline="#e8c76a", width=8)
    d.polygon([(cx, cy), (cx - 160, 720), (cx + 160, 720)], outline="#c9a94a", width=8)
    for x0, col, name in [(40, "#c0392b", "CHAAT"), (500, "#2471a3", "GUBBARE"), (960, "#7d3c98", "KHILONE")] if not desk else [(40, "#c0392b", "CHAAT")]:
        d.rectangle((x0, 460, x0 + 400, 760), fill="#3b2a20", outline="#111", width=6)
        d.polygon([(x0 - 20, 470), (x0 + 200, 380), (x0 + 420, 470)], fill=col, outline="#111")
        d.text((x0 + 200, 520), name, font=E.F("impact.ttf", 50), fill="#ffe9a8", anchor="mm")
    if desk:  # police help desk tent
        d.rectangle((560, 380, 1240, 760), fill="#efe6cf", outline="#111", width=8)
        d.polygon([(520, 400), (900, 290), (1280, 400)], fill="#1f4e8c", outline="#111")
        d.rectangle((600, 420, 1200, 500), fill="#1f4e8c")
        d.text((900, 460), "POLICE SAHAYATA KENDRA", font=E.F("ariblk.ttf", 34), fill="white", anchor="mm")
        d.rectangle((640, 620, 1160, 760), fill="#8a6a45", outline="#111", width=6)  # table
        d.line([(1100, 620), (1080, 540)], fill="#222", width=8)  # mic stand
        d.ellipse((1066, 520, 1094, 548), fill="#222")
    rnd = random.Random(7)
    for k in range(3):  # string lights
        pts = [(x, 140 + k * 70 + 40 * math.sin(x / 300 + k)) for x in range(0, LW + 40, 40)]
        d.line(pts, fill="#222", width=2)
        for x, y in pts[::2]:
            d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=rnd.choice(["#ffd23f", "#ff6b6b", "#7fe3ff", "#a5ff7f"]))
    d.rectangle((0, 760, LW, LH), fill="#5a4630")
    for _ in range(40):
        x, y = rnd.randint(0, LW), rnd.randint(780, LH)
        d.ellipse((x, y, x + 8, y + 5), fill="#4a3826")
    return im


def bg_room_winter():
    im = Image.new("RGB", (LW, LH), "#3d3346")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, LW, 760), fill="#5a4a5e")  # plastered wall
    for _ in range(30):
        rnd = random.Random(_)
        x, y = rnd.randint(0, LW), rnd.randint(0, 740)
        d.ellipse((x, y, x + 40, y + 20), fill="#55465a")
    d.rectangle((0, 760, LW, LH), fill="#6b5a48")
    d.rectangle((1300, 160, 1660, 520), fill="#20283f", outline="#3b2a1a", width=16)  # window, shut tight
    d.line([(1480, 160), (1480, 520)], fill="#3b2a1a", width=12)
    d.line([(1300, 340), (1660, 340)], fill="#3b2a1a", width=12)
    d.rectangle((1290, 150, 1670, 200), fill="#7a3b4c")  # curtain pelmet
    d.rectangle((1290, 150, 1360, 540), fill="#8c4659")
    d.rectangle((1600, 150, 1670, 540), fill="#8c4659")
    d.text((1480, 560), "KHIDKI BAND", font=E.F("ariblk.ttf", 26), fill="#c9b8a0", anchor="mt")
    d.rectangle((80, 220, 380, 780), fill="#6b4226", outline="#111", width=10)  # door
    d.rectangle((60, 200, 400, 230), fill="#4a2e1a")
    d.ellipse((320, 500, 348, 528), fill="#d8b84a")
    d.rounded_rectangle((520, 600, 1240, 820), 20, fill="#7a5a3a", outline="#111", width=8)  # bed (charpai/takht)
    d.rounded_rectangle((540, 560, 1220, 660), 40, fill="#b33a3a", outline="#111", width=6)  # rajai
    d.ellipse((560, 540, 700, 600), fill="#efe6cf", outline="#111", width=5)  # pillow
    d.ellipse((880, 120, 960, 200), fill="#f2d16b")  # dim bulb
    d.line([(920, 0), (920, 120)], fill="#222", width=4)
    return im


def bg_hospital():
    im = Image.new("RGB", (LW, LH), "#dfe8ea")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, LW, 760), fill="#e6eef0")
    d.rectangle((0, 380, LW, 400), fill="#7fb7b0")
    d.rectangle((0, 760, LW, LH), fill="#b9c4c6")
    for x in range(0, LW, 160):
        d.line([(x, 760), (x, LH)], fill="#a8b3b5", width=3)
    d.rectangle((120, 140, 520, 320), fill="#9ccbe6", outline="#7a8a8c", width=10)  # window, daylight
    d.rounded_rectangle((1240, 600, 1820, 780), 20, fill="#f5f5f5", outline="#555", width=6)  # bed
    d.rectangle((1240, 560, 1300, 780), fill="#9aa0a6")
    d.line([(1160, 260), (1160, 760)], fill="#777", width=8)  # drip stand
    d.rounded_rectangle((1120, 240, 1200, 340), 12, fill="#dff1fb", outline="#777", width=4)
    d.rounded_rectangle((680, 140, 1000, 230), 10, fill="#2e7d5b", outline="#1b1b1b", width=5)
    d.text((840, 185), "EMERGENCY", font=E.F("ariblk.ttf", 34), fill="white", anchor="mm")
    return im


def bg_expressway(fog=True):
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    _night_sky(d, 560, "#8d939b", "#b9bec3")  # grey dawn
    _trees(d, 560, "#7d838a", seed=61, n=18, hmin=80, hmax=180)
    d.rectangle((0, 560, LW, LH), fill="#6d7066")
    d.polygon([(0, 700), (LW, 700), (LW, 1020), (0, 1020)], fill="#45474e")
    for x in range(0, LW, 260):
        d.rectangle((x, 852, x + 130, 864), fill="#e8e8e8")
    d.rectangle((0, 1010, LW, 1020), fill="#f0f0f0")
    d.rectangle((0, 640, LW, 664), fill="#b8bcc2", outline="#555", width=3)  # crash barrier (far side)
    for x in range(0, LW, 120):
        d.rectangle((x, 664, x + 10, 700), fill="#555")
    d.rounded_rectangle((1600, 520, 1880, 610), 10, fill="#1f6b36", outline="#eee", width=4)
    d.text((1740, 565), "AIRPORT 18 KM", font=E.F("ariblk.ttf", 28), fill="white", anchor="mm")
    return im


def fg_rail_near():
    im = _rgba()
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1030, LW, LH), fill=(96, 100, 88, 255))  # verge strip
    d.rectangle((0, 860, LW, 900), fill=(190, 194, 200, 255), outline=(60, 60, 60, 255), width=4)
    for x in range(40, LW, 180):
        d.rectangle((x, 900, x + 16, 1040), fill=(80, 80, 80, 255))
    return im


def bg_bathroom():
    im = Image.new("RGB", (LW, LH), "#cfe3e8")
    d = ImageDraw.Draw(im)
    for y in range(0, 780, 90):  # wall tiles
        for x in range(0, LW, 90):
            d.rectangle((x, y, x + 88, y + 88), fill="#d9ecf0", outline="#b5cfd6", width=2)
    d.rectangle((0, 780, LW, LH), fill="#8fa9b0")
    for x in range(0, LW, 120):
        d.line([(x, 780), (x - 200, LH)], fill="#7f979d", width=3)
    d.rounded_rectangle((1400, 300, 1560, 460), 12, fill="#f4f4f4", outline="#555", width=6)  # switch board
    d.rectangle((1420, 330, 1460, 380), fill="#e04848", outline="#111", width=3)  # switch ON (red)
    d.ellipse((1490, 340, 1540, 390), fill="#ddd", outline="#111", width=4)  # socket
    d.text((1480, 430), "ROD", font=E.F("ariblk.ttf", 24), fill="#333", anchor="mm")
    d.rectangle((150, 120, 330, 320), fill="#9bb7c9", outline="#666", width=8)  # small window, misty
    d.rectangle((1700, 160, 1880, 260), fill="#f4f4f4", outline="#555", width=6)  # MCB box
    d.text((1790, 210), "MAIN / MCB", font=E.F("ariblk.ttf", 22), fill="#333", anchor="mm")
    return im


def bg_rooftop():
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    for y in range(700):
        k = y / 700
        d.line([(0, y), (LW, y)], fill=(int(120 + 90 * k), int(180 + 50 * k), int(235 + 10 * k)))
    rnd = random.Random(71)
    for _ in range(9):  # other kites in the sky
        x, y, c = rnd.randint(100, LW - 100), rnd.randint(60, 380), rnd.choice(["#e04848", "#f2c94c", "#3fa7e0", "#7d3c98", "#2f9a4f"])
        d.polygon([(x, y - 26), (x + 20, y), (x, y + 26), (x - 20, y)], fill=c, outline="#111")
    for x0, w, h, col in [(0, 420, 300, "#c9a98a"), (380, 360, 240, "#d8c3a5"), (1500, 420, 330, "#b9a38c")]:
        d.rectangle((x0, 700 - h, x0 + w, 700), fill=col, outline="#7a6a58", width=4)  # neighbours' houses
    d.line([(1180, 120), (1180, 700)], fill="#4a4a4a", width=18)  # electric pole
    d.line([(1120, 160), (1240, 160)], fill="#4a4a4a", width=10)
    for k, yy in enumerate((150, 175, 200)):  # wires sagging across, close to the roof
        pts = [(x, yy + 120 * math.sin(math.pi * x / LW) + k * 6) for x in range(0, LW + 40, 40)]
        d.line(pts, fill="#1b1b1b", width=4)
    d.rectangle((0, 700, LW, LH), fill="#bfb3a3")  # our roof
    d.rectangle((0, 680, LW, 720), fill="#9c8f7f", outline="#6a5f52", width=4)  # parapet
    d.rounded_rectangle((60, 520, 300, 700), 20, fill="#2b2b2b", outline="#111", width=6)  # water tank
    d.text((180, 610), "SINTEX", font=E.F("ariblk.ttf", 30), fill="#ddd", anchor="mm")
    return im


def bg_blur(name):
    base = get_bg(name)
    return base.resize((LW // 4, LH // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(4)).resize((LW, LH), Image.BILINEAR)


_BG = {"cabin": bg_car_cabin, "cabin-day": lambda: bg_car_cabin(True), "road-night": bg_road_night, "village-night": bg_village_night,
       "underpass": bg_underpass, "underpass-dawn": lambda: bg_underpass(True),
       "flat-night": bg_flat_night, "corridor": bg_corridor, "stairwell": bg_stairwell, "building-ext": bg_building_ext,
       "balcony": bg_balcony, "street-fire": bg_street_fire, "street-dawn": lambda: bg_street_fire(True),
       "flat-midnight": lambda: bg_flat_night(12, 20, "504"), "corridor5": lambda: bg_corridor("5", "504"),
       "office-night": lambda: bg_office_night(), "river-dusk": lambda: bg_river(), "river-evening": lambda: bg_river(True),
       "lift-dark": bg_lift_inside, "lift-lit": lambda: bg_lift_inside(False), "corridor7": lambda: bg_corridor("7", "702"), "flat-quake": lambda: bg_flat_night(3, 12, "702"), "stairwell4": lambda: bg_stairwell("4"),
       "mela": bg_mela, "mela-desk": lambda: bg_mela(True),
       "room-winter": bg_room_winter, "hospital": bg_hospital, "expressway": bg_expressway,
       "bathroom": bg_bathroom, "kitchen": lambda: bg_kitchen(), "khet-dusk": lambda: bg_khet(True), "khet-night": lambda: bg_khet(False), "kitchen-night": lambda: bg_kitchen(True), "flat-day": lambda: bg_flat_night(2, 0, "504", day=True),
       "rooftop": bg_rooftop, "street-day": lambda: bg_street_fire(True, burnt=False),
       "balcony-day": bg_balcony_day, "highway-dark": bg_highway_dark, "chowki": bg_chowki, "chowki-dawn": lambda: bg_chowki(True)}
_FG = {"front-seats": fg_front_seats, "dash": fg_dash, "balcony-rail": fg_balcony_rail, "bushes": fg_bushes, "rail-near": fg_rail_near}


@lru_cache(None)
def get_bg(name):
    if name.endswith(":blur"):
        return bg_blur(name[:-5])
    return _BG[name]()


@lru_cache(None)
def get_fg(name):
    return _FG[name]()


# =========================================================================== props
def car_side(d, cx, by, s, t, lights=True, moving=False, colour="#c33d3d", hazard=False, flip=False):
    bob = 3 * math.sin(t * 9) if moving else 0
    y = by + bob
    d.polygon([(cx - 270 * s, y - 70 * s), (cx - 200 * s, y - 175 * s), (cx + 120 * s, y - 175 * s),
               (cx + 210 * s, y - 95 * s), (cx + 280 * s, y - 85 * s), (cx + 290 * s, y - 20 * s), (cx - 280 * s, y - 20 * s)],
              fill=colour, outline="#111", width=max(3, int(6 * s)))
    d.polygon([(cx - 180 * s, y - 160 * s), (cx - 30 * s, y - 160 * s), (cx - 30 * s, y - 100 * s), (cx - 230 * s, y - 100 * s)],
              fill="#1c2a44", outline="#111", width=max(2, int(4 * s)))
    d.polygon([(cx - 10 * s, y - 160 * s), (cx + 110 * s, y - 160 * s), (cx + 180 * s, y - 100 * s), (cx - 10 * s, y - 100 * s)],
              fill="#1c2a44", outline="#111", width=max(2, int(4 * s)))
    for wx in (cx - 170 * s, cx + 170 * s):
        r = 52 * s
        d.ellipse((wx - r, y - 20 * s - r, wx + r, y - 20 * s + r), fill="#151515", outline="#111", width=4)
        rr = r * 0.45
        a = t * 14 if moving else 0
        d.ellipse((wx - rr, y - 20 * s - rr, wx + rr, y - 20 * s + rr), fill="#8a8a8a")
        d.line([(wx, y - 20 * s), (wx + rr * math.cos(a), y - 20 * s + rr * math.sin(a))], fill="#333", width=4)
    if hazard and int(t * 2.5) % 2 == 0:
        for hx in (cx + 262 * s, cx - 290 * s):
            d.ellipse((hx, y - 80 * s, hx + 34 * s, y - 46 * s), fill=(255, 170, 30, 255))
            d.ellipse((hx - 30 * s, y - 110 * s, hx + 64 * s, y - 16 * s), fill=(255, 170, 30, 70))
    if lights:
        d.ellipse((cx + 262 * s, y - 78 * s, cx + 292 * s, y - 50 * s), fill="#fff6c8")
        d.polygon([(cx + 285 * s, y - 70 * s), (cx + 900 * s, y - 160 * s), (cx + 900 * s, y + 60 * s)], fill=(255, 246, 200, 40))
    d.rectangle((cx - 285 * s, y - 70 * s, cx - 265 * s, y - 50 * s), fill="#ff4030")


def torch(d, cx, cy, s, t, aim=1):
    d.rounded_rectangle((cx - 18 * s, cy - 50 * s, cx + 18 * s, cy + 50 * s), 8, fill="#333", outline="#111", width=3)
    flick = 0.85 + 0.15 * math.sin(t * 23)
    d.polygon([(cx, cy - 50 * s), (cx + aim * 520 * s, cy - 260 * s), (cx + aim * 520 * s, cy + 120 * s)],
              fill=(255, 240, 180, int(55 * flick)))


def gps_phone(d, cx, cy, s, t, alt=False):
    w, h = 520 * s, 900 * s
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(50 * s), fill="#111", outline="#000", width=8)
    x0, y0, x1, y1 = cx - w / 2 + 24 * s, cy - h / 2 + 70 * s, cx + w / 2 - 24 * s, cy + h / 2 - 70 * s
    d.rectangle((x0, y0, x1, y1), fill="#1e2a22")
    for i in range(7):
        xx = x0 + (x1 - x0) * i / 6
        d.line([(xx, y0), (xx + 60 * s, y1)], fill="#2b3b30", width=3)
    pts_main = [(x0 + 60 * s, y1 - 40 * s), (x0 + 80 * s, y0 + 420 * s), (x1 - 160 * s, y0 + 260 * s), (x1 - 60 * s, y0 + 60 * s)]
    pts_short = [(x0 + 60 * s, y1 - 40 * s), (x0 + 260 * s, y0 + 520 * s), (x1 - 60 * s, y0 + 60 * s)]
    d.line(pts_main, fill="#c0392b", width=int(16 * s), joint="curve")
    blink = int(t * 3) % 2 == 0
    d.line(pts_short, fill="#2f7cf6" if blink or alt else "#1c4fa8", width=int(18 * s), joint="curve")
    d.rounded_rectangle((x0 + 10 * s, y0 + 10 * s, x1 - 10 * s, y0 + 150 * s), 20, fill="#2f7cf6")
    d.text(((x0 + x1) / 2, y0 + 55 * s), "SHORTCUT", font=E.F("impact.ttf", int(56 * s)), fill="white", anchor="mm")
    d.text(((x0 + x1) / 2, y0 + 112 * s), "15 MIN FAST", font=E.F("ariblk.ttf", int(32 * s)), fill="#e8f0ff", anchor="mm")
    d.rounded_rectangle((x0 + 10 * s, y1 - 140 * s, x1 - 10 * s, y1 - 20 * s), 20, fill="#c0392b")
    d.text(((x0 + x1) / 2, y1 - 80 * s), "HIGHWAY: 40 MIN JAM", font=E.F("ariblk.ttf", int(30 * s)), fill="white", anchor="mm")


def rope(d, x0, y0, x1, y1, s, t):
    sag = 40 + 6 * math.sin(t * 3)
    pts = [(x0 + (x1 - x0) * k / 20, y0 + (y1 - y0) * k / 20 + sag * math.sin(math.pi * k / 20)) for k in range(21)]
    d.line(pts, fill="#c8a165", width=int(8 * s))


def flames(d, cx, by, s, t, w=120):
    for k in range(7):
        ph = t * (5 + k) + k * 1.7
        h = (70 + 40 * math.sin(ph) + 25 * math.sin(ph * 2.3)) * s
        x = cx + (k - 3) * w * s / 7
        ww = w * s / 5
        d.polygon([(x - ww, by), (x + 0.3 * ww * math.sin(ph), by - h), (x + ww, by)], fill=(255, 120 + 15 * k, 30, 220))
        d.polygon([(x - ww * 0.5, by), (x, by - h * 0.55), (x + ww * 0.5, by)], fill=(255, 230, 120, 230))
    d.ellipse((cx - w * s, by - 160 * s, cx + w * s, by + 40 * s), fill=(255, 140, 40, 40))


def fire_truck(d, cx, by, s, t, ext=0.0, ladder_to=(0, 0)):
    d.rounded_rectangle((cx - 380 * s, by - 230 * s, cx + 300 * s, by - 50 * s), int(20 * s), fill="#c62828", outline="#111", width=6)
    d.rounded_rectangle((cx + 200 * s, by - 300 * s, cx + 400 * s, by - 50 * s), int(24 * s), fill="#d32f2f", outline="#111", width=6)
    d.rectangle((cx + 240 * s, by - 280 * s, cx + 380 * s, by - 200 * s), fill="#1c2a44", outline="#111", width=4)
    d.rectangle((cx - 380 * s, by - 140 * s, cx + 300 * s, by - 120 * s), fill="#f5f5f5")
    blink = int(t * 4) % 2
    d.rectangle((cx + 260 * s, by - 320 * s, cx + 300 * s, by - 300 * s), fill="#ff2a2a" if blink else "#3a0d0d")
    d.rectangle((cx + 310 * s, by - 320 * s, cx + 350 * s, by - 300 * s), fill="#2a5aff" if not blink else "#0d1a3a")
    for wx in (cx - 250 * s, cx + 40 * s, cx + 300 * s):
        r = 55 * s
        d.ellipse((wx - r, by - 50 * s - r, wx + r, by - 50 * s + r), fill="#151515", outline="#111", width=4)
        d.ellipse((wx - r * 0.4, by - 50 * s - r * 0.4, wx + r * 0.4, by - 50 * s + r * 0.4), fill="#9a9a9a")
    if ext > 0:  # ladder from the turntable towards ladder_to
        x0, y0 = cx - 120 * s, by - 240 * s
        x1, y1 = x0 + (ladder_to[0] - x0) * ext, y0 + (ladder_to[1] - y0) * ext
        nx, ny = (y1 - y0), -(x1 - x0)
        ln = math.hypot(nx, ny) or 1
        nx, ny = nx / ln * 16 * s, ny / ln * 16 * s
        d.line([(x0 - nx, y0 - ny), (x1 - nx, y1 - ny)], fill="#d9d9d9", width=int(8 * s) + 2)
        d.line([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny)], fill="#d9d9d9", width=int(8 * s) + 2)
        n = int(math.hypot(x1 - x0, y1 - y0) / (30 * s))
        for i in range(n):
            k = i / max(1, n)
            px, py = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
            d.line([(px - nx, py - ny), (px + nx, py + ny)], fill="#bdbdbd", width=max(2, int(4 * s)))


def dupatta(d, cx, cy, s, t):
    pts = [(cx, cy)]
    for i in range(1, 7):
        pts.append((cx + i * 28 * s, cy - 40 * s + 22 * s * math.sin(t * 7 - i * 0.8)))
    pts += [(x, y + 60 * s) for x, y in reversed(pts[1:])]
    d.polygon(pts, fill=(248, 248, 240, 240), outline=(80, 80, 80, 255))


def phone_light(d, cx, cy, s, t):
    if int(t * 3) % 2 == 0:
        d.ellipse((cx - 70 * s, cy - 70 * s, cx + 70 * s, cy + 70 * s), fill=(255, 255, 230, 120))
        d.ellipse((cx - 14 * s, cy - 14 * s, cx + 14 * s, cy + 14 * s), fill=(255, 255, 255, 255))


def towels(d, x0, y, s, t, x1=0):
    for k in range(4):
        xa = x0 + k * (x1 - x0) / 4
        d.rounded_rectangle((xa, y - 30 * s, xa + (x1 - x0) / 4 - 6, y + 4), 10, fill=(230, 225, 210, 255), outline=(60, 60, 60, 255), width=3)


def smoke_layer(d, t, y0, y1, k=1.0, rise=False):
    rnd = SMOKE
    for i in range(int(70 * k)):
        sx, sy, sr = rnd[i % len(rnd)]
        x = (sx * (LW + 400) + t * (25 + 40 * sr)) % (LW + 400) - 200
        if rise:
            y = y1 - ((sy * (y1 - y0) + t * (60 + 60 * sr)) % (y1 - y0))
        else:
            y = y0 + sy * (y1 - y0) + 20 * math.sin(t * 0.8 + i)
        r = 70 + 110 * sr
        g = int(70 + 40 * sr)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(g, g, g + 4, int(55 * min(1.0, k))))


SMOKE = np.random.default_rng(9).random((120, 3))


def glare(d, cx, cy, s, t):
    """Headlights of a vehicle following, seen through the rear window: they grow and wobble."""
    g = 0.6 + 0.4 * min(1.0, t / 4)
    for dx in (-60, 60):
        x = cx + dx * s * g + 8 * math.sin(t * 3)
        r = 46 * s * g
        d.ellipse((x - r * 2.2, cy - r * 2.2, x + r * 2.2, cy + r * 2.2), fill=(255, 250, 220, 50))
        d.ellipse((x - r, cy - r, x + r, cy + r), fill=(255, 252, 235, 230))


def barrier(d, cx, by, s, t, up=0.0):
    d.rectangle((cx - 20 * s, by - 160 * s, cx + 20 * s, by), fill="#333")
    ang = -math.radians(80 * up)
    ex, ey = cx + 520 * s * math.cos(ang), by - 140 * s + 520 * s * math.sin(ang)
    d.line([(cx, by - 140 * s), (ex, ey)], fill="#d32f2f", width=int(22 * s))
    for k in range(1, 6, 2):
        px, py = cx + (ex - cx) * k / 6, by - 140 * s + (ey - by + 140 * s) * k / 6
        d.line([(px - 18 * s * math.cos(ang), py - 18 * s * math.sin(ang)), (px + 18 * s * math.cos(ang), py + 18 * s * math.sin(ang))],
               fill="white", width=int(22 * s))


def stick(d, cx, cy, s, t):
    d.line([(cx, cy), (cx + 40 * s, cy - 220 * s)], fill="#6b4a2b", width=int(14 * s))


def bottle(d, cx, cy, s, t):
    d.rounded_rectangle((cx - 22 * s, cy - 60 * s, cx + 22 * s, cy + 60 * s), int(14 * s), fill=(150, 200, 235, 230), outline="#111", width=max(2, int(5 * s)))
    d.rectangle((cx - 10 * s, cy - 78 * s, cx + 10 * s, cy - 60 * s), fill="#1f6fd1", outline="#111", width=max(2, int(4 * s)))


def peephole_ring(d, cx, cy, s, t):
    d.ellipse((cx - 40 * s, cy - 40 * s, cx + 40 * s, cy + 40 * s), fill="#d8b84a", outline="#111", width=max(2, int(6 * s)))
    d.ellipse((cx - 16 * s, cy - 16 * s, cx + 16 * s, cy + 16 * s), fill="#0b0b0b")


def balloons(d, cx, cy, s, t):
    for k, col in enumerate(["#e04848", "#3fa7e0", "#f2c94c", "#5ccf6b"]):
        bx = cx + (k - 1.5) * 50 * s + 6 * s * math.sin(t * 2 + k)
        by = cy - 260 * s - (k % 2) * 40 * s
        d.line([(cx, cy), (bx, by + 40 * s)], fill="#ddd", width=max(1, int(2 * s)))
        d.ellipse((bx - 34 * s, by - 44 * s, bx + 34 * s, by + 44 * s), fill=col, outline="#111", width=max(2, int(4 * s)))


def angithi(d, cx, by, s, t, lit=True):
    d.polygon([(cx - 90 * s, by - 120 * s), (cx + 90 * s, by - 120 * s), (cx + 60 * s, by), (cx - 60 * s, by)], fill="#5b4a3a", outline="#111")
    d.rectangle((cx - 100 * s, by - 140 * s, cx + 100 * s, by - 115 * s), fill="#3b3028", outline="#111")
    if lit:
        for k in range(7):
            x = cx - 70 * s + k * 23 * s
            glow = 160 + int(80 * (0.5 + 0.5 * math.sin(t * 3 + k)))
            d.ellipse((x - 16 * s, by - 160 * s, x + 16 * s, by - 128 * s), fill=(glow, 60, 20, 255), outline="#2a1a10")
        for k in range(3):  # faint, nearly invisible fumes
            yy = by - 180 * s - ((t * 40 + k * 70) % 220) * s
            d.ellipse((cx - 50 * s + k * 30 * s, yy - 30 * s, cx + 10 * s + k * 30 * s, yy + 30 * s), fill=(210, 210, 210, 40))


def lorry(d, cx, by, s, t, tail=True, flip=False):
    sx = -1 if flip else 1
    d.rectangle((cx - 420 * s, by - 330 * s, cx + 200 * s, by - 70 * s), fill="#c77d1e", outline="#111", width=6)  # cargo
    xc0, xc1 = sorted([cx + sx * 200 * s, cx + sx * 380 * s])
    d.rounded_rectangle((xc0, by - 260 * s, xc1, by - 70 * s), int(20 * s), fill="#2f5d8a", outline="#111", width=6)  # cab
    d.text((cx - 110 * s, by - 200 * s), "HORN OK PLEASE", font=E.F("ariblk.ttf", max(12, int(34 * s))), fill="#fff3c0", anchor="mm")
    if tail:
        xt = cx - sx * 420 * s
        for dy in (0, 50 * s):
            d.rectangle((xt - 14 * s, by - 160 * s + dy, xt + 14 * s, by - 130 * s + dy), fill="#ff2a2a")
    for wx in (cx - 300 * s, cx - 120 * s, cx + 280 * s):
        r = 55 * s
        d.ellipse((wx - r, by - 70 * s - r, wx + r, by - 70 * s + r), fill="#151515", outline="#111", width=4)


def bucket_rod(d, cx, by, s, t, on=True):
    d.polygon([(cx - 110 * s, by - 220 * s), (cx + 110 * s, by - 220 * s), (cx + 85 * s, by), (cx - 85 * s, by)], fill="#2f7fd1", outline="#111")
    d.ellipse((cx - 110 * s, by - 240 * s, cx + 110 * s, by - 200 * s), fill="#6fb6e8", outline="#111", width=4)
    d.arc((cx - 112 * s, by - 290 * s, cx + 112 * s, by - 160 * s), 200, 340, fill="#111", width=max(2, int(6 * s)))  # handle
    d.line([(cx + 20 * s, by - 230 * s), (cx + 20 * s, by - 330 * s)], fill="#444", width=max(3, int(10 * s)))  # rod stem
    d.line([(cx + 20 * s, by - 330 * s), (1515, 365)], fill="#111", width=max(2, int(5 * s)))  # wire to the socket
    if on:
        for k in range(3):  # tiny bubbles
            yy = by - 210 * s - ((t * 60 + k * 15) % 30) * s
            d.ellipse((cx - 40 * s + k * 30 * s, yy - 5 * s, cx - 30 * s + k * 30 * s, yy + 5 * s), fill=(220, 240, 255, 200))


def puppy(d, cx, by, s, t, angry=False, flip=False):
    sx = -1 if flip else 1
    wag = 12 * s * math.sin(t * 14)
    d.ellipse((cx - 70 * s, by - 110 * s, cx + 70 * s, by - 40 * s), fill="#b8864b", outline="#111", width=max(2, int(5 * s)))  # body
    for lx in (-45, -15, 25, 50):
        d.rectangle((cx + lx * s, by - 60 * s, cx + (lx + 14) * s, by), fill="#b8864b", outline="#111", width=max(2, int(3 * s)))
    hx = cx + sx * 75 * s
    d.ellipse((hx - 42 * s, by - 160 * s, hx + 42 * s, by - 85 * s), fill="#c9975a", outline="#111", width=max(2, int(5 * s)))  # head
    d.polygon([(hx - 30 * s, by - 150 * s), (hx - 44 * s, by - 185 * s), (hx - 12 * s, by - 158 * s)], fill="#8a5f30", outline="#111")
    d.polygon([(hx + 30 * s, by - 150 * s), (hx + 44 * s, by - 185 * s), (hx + 12 * s, by - 158 * s)], fill="#8a5f30", outline="#111")
    d.ellipse((hx + sx * 8 * s - 6 * s, by - 135 * s, hx + sx * 8 * s + 6 * s, by - 123 * s), fill="#111")
    d.ellipse((hx + sx * 34 * s - 7 * s, by - 118 * s, hx + sx * 34 * s + 7 * s, by - 106 * s), fill="#111")  # nose
    if angry:
        d.line([(hx + sx * 10 * s, by - 100 * s), (hx + sx * 38 * s, by - 96 * s)], fill="white", width=max(2, int(5 * s)))  # teeth
    tx = cx - sx * 70 * s
    d.line([(tx, by - 90 * s), (tx - sx * 40 * s, by - 130 * s + wag)], fill="#8a5f30", width=max(3, int(10 * s)))


def kite(d, cx, cy, s, t, x1=None, y1=None, colour="#e04848"):
    wob = 8 * s * math.sin(t * 3)
    d.polygon([(cx, cy - 50 * s + wob), (cx + 40 * s, cy + wob), (cx, cy + 50 * s + wob), (cx - 40 * s, cy + wob)], fill=colour, outline="#111")
    d.line([(cx, cy - 50 * s + wob), (cx, cy + 50 * s + wob)], fill="#111", width=2)
    d.polygon([(cx, cy + 50 * s + wob), (cx - 14 * s, cy + 80 * s + wob), (cx + 14 * s, cy + 80 * s + wob)], fill=colour, outline="#111")
    if x1 is not None:
        d.line([(cx, cy + wob), (x1, y1)], fill="#f5f5f5", width=2)


def iron_rod(d, cx, cy, s, t):
    d.line([(cx, cy), (cx + 60 * s, cy - 380 * s)], fill="#8a8f96", width=int(12 * s))


def stool(d, cx, by, s, t, colour="#2f7cf6"):
    """Plastic stool, by = floor line."""
    w, h = 120 * s, 130 * s
    d.polygon([(cx - w * .55, by - h), (cx + w * .55, by - h), (cx + w * .5, by - h + 18 * s), (cx - w * .5, by - h + 18 * s)], fill=colour, outline="#111", width=4)
    for dx in (-w * .45, w * .45):
        d.polygon([(cx + dx - 10 * s, by - h + 18 * s), (cx + dx + 10 * s, by - h + 18 * s), (cx + dx * 1.15 + 9 * s, by), (cx + dx * 1.15 - 9 * s, by)], fill=colour, outline="#111", width=3)


def shuttle(d, cx, cy, s, t):
    """Badminton shuttlecock lying on its side."""
    d.polygon([(cx - 10 * s, cy - 14 * s), (cx + 46 * s, cy - 30 * s), (cx + 46 * s, cy + 30 * s), (cx - 10 * s, cy + 14 * s)], fill="#fbfbf6", outline="#333", width=3)
    d.ellipse((cx - 30 * s, cy - 16 * s, cx + 2 * s, cy + 16 * s), fill="#e0412f", outline="#333", width=3)


def pills(d, cx, cy, s, t, spilled=False):
    """A blister strip of tablets and a small bottle; spilled=True scatters a few tablets."""
    d.rounded_rectangle((cx - 80 * s, cy - 34 * s, cx + 80 * s, cy + 34 * s), int(8 * s), fill="#d9dde3", outline="#555", width=3)
    for i in range(5):
        for j in range(2):
            x, y = cx - 62 * s + i * 31 * s, cy - 16 * s + j * 32 * s
            d.ellipse((x - 10 * s, y - 10 * s, x + 10 * s, y + 10 * s), fill="#f07ca8" if (i + j) % 2 else "#f4f4f4", outline="#888", width=2)
    d.rounded_rectangle((cx + 100 * s, cy - 60 * s, cx + 150 * s, cy + 34 * s), int(8 * s), fill="#c8792e", outline="#5a3412", width=3)
    d.rectangle((cx + 98 * s, cy - 76 * s, cx + 152 * s, cy - 58 * s), fill="#f2f2f2", outline="#555", width=2)
    if spilled:
        rnd = random.Random(5)
        for _ in range(6):
            x, y = cx + rnd.uniform(-140, 40) * s, cy + rnd.uniform(50, 90) * s
            d.ellipse((x - 9 * s, y - 9 * s, x + 9 * s, y + 9 * s), fill=rnd.choice(["#f07ca8", "#f4f4f4"]), outline="#888", width=2)

def earbuds(d, cx, cy, s, t, music=True, ear=60):
    """White earphones: two buds at the ears (cx +/- ear*s, cy), wires joining at the chest and running to a phone;
    music=True draws small notes floating up so it reads as 'loud music'."""
    for ex in (cx - ear * s, cx + ear * s):
        d.ellipse((ex - 12 * s, cy - 12 * s, ex + 12 * s, cy + 12 * s), fill="#f6f6f6", outline="#333", width=3)
        d.line([(ex, cy + 10 * s), (cx, cy + 150 * s)], fill="#f0f0f0", width=max(2, int(4 * s)))
    d.line([(cx, cy + 150 * s), (cx + 40 * s, cy + 260 * s)], fill="#f0f0f0", width=max(2, int(4 * s)))
    d.rounded_rectangle((cx + 20 * s, cy + 250 * s, cx + 70 * s, cy + 330 * s), int(8 * s), fill="#1b1b1b", outline="#555", width=3)
    if music:
        for k in range(3):
            ph = (t * 0.7 + k / 3) % 1.0
            x, y = cx + 90 * s + 30 * s * math.sin(ph * 6 + k), cy - 30 * s - 160 * s * ph
            d.ellipse((x - 10 * s, y - 7 * s, x + 10 * s, y + 7 * s), fill=(255, 220, 80, int(255 * (1 - ph))))
            d.line([(x + 9 * s, y), (x + 9 * s, y - 34 * s)], fill=(255, 220, 80, int(255 * (1 - ph))), width=max(2, int(4 * s)))


def heater(d, cx, by, s, t, on=True):
    """A small rod room heater on the floor; on=True makes the two rods glow orange and flicker a little."""
    d.rounded_rectangle((cx - 130 * s, by - 230 * s, cx + 130 * s, by - 20 * s), int(18 * s), fill="#d8d8d8", outline="#111", width=6)
    d.rectangle((cx - 100 * s, by - 200 * s, cx + 100 * s, by - 60 * s), fill="#2a2a2a")
    for k, y in enumerate((by - 165 * s, by - 105 * s)):
        glow = 200 + int(40 * math.sin(t * 7 + k)) if on else 90
        col = (255, glow - 60, 40) if on else (90, 90, 90)
        d.rounded_rectangle((cx - 92 * s, y - 12 * s, cx + 92 * s, y + 12 * s), int(10 * s), fill=col)
    for gx in range(-90, 100, 30):
        d.line([(cx + gx * s, by - 200 * s), (cx + gx * s, by - 60 * s)], fill="#8a8a8a", width=max(1, int(3 * s)))
    d.rectangle((cx - 110 * s, by - 20 * s, cx + 110 * s, by), fill="#555", outline="#111", width=4)
    if on:
        d.ellipse((cx - 260 * s, by - 340 * s, cx + 260 * s, by + 60 * s), fill=(255, 130, 40, 45))

def bg_kitchen(night=False):
    """Indian kitchen: tiled wall, granite platform with a two-burner stove on the right, the red LPG cylinder with its
    regulator in the open cabinet below, a window on the left, a switchboard by the door."""
    im = Image.new("RGB", (LW, LH), "#d8cdb4" if not night else "#3a3a4e")
    d = ImageDraw.Draw(im)
    tile, line = ("#e6dcc4", "#c9bc9f") if not night else ("#45455c", "#38384c")
    for y in range(0, 600, 80):
        for x in range(0, LW, 80):
            d.rectangle((x, y, x + 78, y + 78), fill=tile, outline=line, width=2)
    d.rectangle((0, 760, LW, LH), fill="#6b5a48" if not night else "#2f2a28")  # floor
    d.rectangle((150, 120, 560, 460), fill="#9fd0f0" if not night else "#141a33", outline="#3b2a1a", width=14)  # window
    d.line([(355, 120), (355, 460)], fill="#3b2a1a", width=10)
    d.rectangle((1000, 560, LW, 620), fill="#3c3c44", outline="#111", width=6)  # platform top
    d.rectangle((1000, 620, LW, 900), fill="#8a6a48" if not night else "#4a3a2a", outline="#111", width=6)  # cabinet
    d.rectangle((1460, 650, 1800, 880), fill="#2a2018")  # open shelf, dark inside
    d.rounded_rectangle((1550, 680, 1710, 880), 40, fill="#c8312b", outline="#111", width=6)  # LPG cylinder
    d.rectangle((1600, 650, 1660, 690), fill="#9a9a9a", outline="#111", width=4)  # regulator
    d.ellipse((1612, 630, 1648, 660), fill="#f0b400", outline="#111", width=3)  # regulator knob
    d.line([(1630, 650), (1560, 600), (1480, 590)], fill="#f2a900", width=8)  # pipe to the stove
    d.rounded_rectangle((1200, 520, 1620, 570), 10, fill="#2a2a2a", outline="#111", width=5)  # stove
    for bx in (1300, 1520):
        d.ellipse((bx - 60, 510, bx + 60, 540), fill="#555", outline="#111", width=4)
    for kx in (1260, 1340, 1480, 1560):
        d.ellipse((kx - 12, 545, kx + 12, 569), fill="#bbb", outline="#111", width=2)
    d.rounded_rectangle((760, 300, 900, 420), 10, fill="#f4f4f4", outline="#555", width=5)  # switchboard
    for k in range(3):
        d.rectangle((778 + k * 40, 330, 806 + k * 40, 380), fill="#ddd", outline="#111", width=3)
    d.text((830, 400), "BIJLI", font=E.F("ariblk.ttf", 18), fill="#333", anchor="mm")
    return im


def gas_smell(d, cx, cy, s, t, k=1.0):
    """Faint pale-green wavy lines drifting up, to show a smell of gas in the air (strength k)."""
    for i in range(6):
        ph = (t * 0.35 + i / 6) % 1.0
        y = cy - 260 * s * ph
        x0 = cx + (i - 2.5) * 70 * s
        pts = [(x0 + j * 12 * s, y + 14 * s * math.sin(j * 0.9 + t * 3 + i)) for j in range(9)]
        d.line(pts, fill=(170, 230, 160, int(200 * k * (1 - ph))), width=max(2, int(6 * s)))

def bg_khet(dusk=True):
    """Village edge at dusk: orange sky, tree line, a mud hut with a lantern on the left, green field and a footpath."""
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    for y in range(620):
        k = y / 620
        c = (int(240 - 120 * k), int(150 - 60 * k), int(80 + 20 * k)) if dusk else (int(20 + 10 * k), int(26 + 14 * k), int(55 + 20 * k))
        d.line([(0, y), (LW, y)], fill=c)
    _trees(d, 640, "#2a2416" if dusk else "#070c18", seed=7, n=20, hmin=160, hmax=320)
    d.rectangle((0, 620, LW, LH), fill="#4f6b2a" if dusk else "#16200f")  # field
    for x in range(-200, LW + 200, 90):
        d.line([(x, 640), (x - 160, LH)], fill="#5d7a33" if dusk else "#1c2a14", width=6)  # crop rows
    d.polygon([(860, 620), (1060, 620), (1300, LH), (560, LH)], fill="#7a6040" if dusk else "#3a3326")  # footpath
    d.rectangle((100, 420, 520, 760), fill="#9a6a3e", outline="#3b2a1a", width=8)  # mud hut
    d.polygon([(70, 430), (310, 280), (550, 430)], fill="#8a7a3a", outline="#3b2a1a")  # thatch
    d.rectangle((260, 560, 360, 760), fill="#3b2a1a")  # door
    d.rectangle((424, 488, 436, 500), fill="#3b2a1a")  # lantern hook
    d.rounded_rectangle((412, 500, 448, 548), 8, fill="#ffd36a", outline="#3b2a1a", width=4)  # lantern
    return im


def snake(d, cx, by, s, t, gone=False):
    """A brown-and-black snake gliding along the ground (cx, by); gone=True draws only its tail leaving to the right."""
    n = 6 if gone else 22
    off = 300 * s if gone else 0
    pts = [(cx + off + i * 18 * s, by - 14 * s * math.sin(i * 0.7 - t * 4)) for i in range(n)]
    for i in range(len(pts) - 1):
        w = max(3, int((16 - 0.4 * i) * s))
        d.line([pts[i], pts[i + 1]], fill="#5a3d1e" if i % 3 else "#1d140a", width=w)
    if not gone:
        hx, hy = pts[0]
        d.ellipse((hx - 18 * s, hy - 12 * s, hx + 10 * s, hy + 12 * s), fill="#5a3d1e", outline="#1d140a", width=3)
        d.line([(hx - 18 * s, hy), (hx - 34 * s, hy - 4 * s)], fill="#d22", width=max(2, int(3 * s)))

def balti(d, cx, by, s, t, splash=False, colour="#2f7fd1"):
    """A plain plastic bucket full to the brim with water; splash=True throws a few drops up."""
    d.polygon([(cx - 110 * s, by - 220 * s), (cx + 110 * s, by - 220 * s), (cx + 85 * s, by), (cx - 85 * s, by)], fill=colour, outline="#111")
    d.ellipse((cx - 110 * s, by - 240 * s, cx + 110 * s, by - 200 * s), fill="#6fb6e8", outline="#111", width=4)
    d.arc((cx - 112 * s, by - 290 * s, cx + 112 * s, by - 160 * s), 200, 340, fill="#111", width=max(2, int(6 * s)))  # handle
    if splash:
        for k in range(6):
            ph = (t * 1.5 + k / 6) % 1.0
            x = cx + (k - 2.5) * 40 * s
            y = by - 240 * s - 120 * s * math.sin(ph * math.pi)
            d.ellipse((x - 9 * s, y - 12 * s, x + 9 * s, y + 12 * s), fill=(150, 205, 245, 220))


def auto(d, cx, by, s, t, moving=False, flip=False):
    """An auto-rickshaw seen from the side: yellow-green body, black canopy, three wheels; flip faces it left."""
    sx = -1 if flip else 1
    bob = 3 * math.sin(t * 10) if moving else 0
    y = by + bob
    X = lambda v: cx + sx * v * s
    body = [(X(-230), y - 40 * s), (X(-230), y - 200 * s), (X(120), y - 200 * s), (X(230), y - 120 * s), (X(240), y - 40 * s)]
    d.polygon(body, fill="#2e8b3e", outline="#111", width=max(3, int(5 * s)))
    d.polygon([(X(-230), y - 40 * s), (X(-230), y - 110 * s), (X(240), y - 110 * s), (X(240), y - 40 * s)], fill="#f2c230", outline="#111")
    d.polygon([(X(-250), y - 200 * s), (X(-240), y - 290 * s), (X(150), y - 290 * s), (X(130), y - 200 * s)], fill="#1b1b1b", outline="#111")  # canopy
    d.polygon([(X(-200), y - 195 * s), (X(-60), y - 195 * s), (X(-60), y - 120 * s), (X(-200), y - 120 * s)], fill="#1c2a44")  # open side
    d.text((X(10), y - 75 * s), "DL 1R 0000", font=E.F("ariblk.ttf", max(10, int(26 * s))), fill="#111", anchor="mm")
    for wx in (X(-160), X(170)):
        r = 44 * s
        d.ellipse((wx - r, y - 40 * s - r, wx + r, y - 40 * s + r), fill="#151515", outline="#111", width=4)
        d.ellipse((wx - r * 0.4, y - 40 * s - r * 0.4, wx + r * 0.4, y - 40 * s + r * 0.4), fill="#8a8a8a")
    d.ellipse((X(228) - 12 * s, y - 100 * s, X(228) + 12 * s, y - 76 * s), fill="#fff6c8")

def dinner_table(d, cx, by, s, t, w=900):
    """A dining table seen from the front (list it after the actors so it hides their legs): wooden top, plates with
    roti, dal bowls and a steel jug."""
    top = by - 300 * s
    d.rectangle((cx - w / 2 * s, top, cx + w / 2 * s, top + 40 * s), fill="#8a5a32", outline="#111", width=max(3, int(5 * s)))
    d.rectangle((cx - w / 2 * s + 20 * s, top + 40 * s, cx + w / 2 * s - 20 * s, by), fill="#6e4524", outline="#111", width=max(3, int(5 * s)))
    for k in range(4):
        px = cx + (k - 1.5) * (w / 4.2) * s
        d.ellipse((px - 70 * s, top - 22 * s, px + 70 * s, top + 14 * s), fill="#e8e8ea", outline="#666", width=3)  # thali
        d.ellipse((px - 40 * s, top - 18 * s, px + 10 * s, top + 4 * s), fill="#d9a55a", outline="#8a5a20", width=2)  # roti
        d.ellipse((px + 18 * s, top - 18 * s, px + 52 * s, top + 2 * s), fill="#e0b020", outline="#7a5a10", width=2)  # dal
    d.rounded_rectangle((cx + w / 2 * s - 90 * s, top - 90 * s, cx + w / 2 * s - 40 * s, top), int(10 * s), fill="#c8ccd2", outline="#555", width=3)  # jug

def table_open(d, cx, by, s, t, w=700, shake=0.0):
    """A study/dining table with open legs (list it after crouching actors: only the top and legs cover them)."""
    jx = shake * 10 * math.sin(t * 40)
    top = by - 330 * s
    lw = max(3, int(6 * s))
    for lx in (cx - w / 2 * s + 30 * s, cx + w / 2 * s - 60 * s):
        d.rectangle((lx + jx, top + 40 * s, lx + 30 * s + jx, by), fill="#6e4524", outline="#111", width=lw)
    d.rectangle((cx - w / 2 * s + jx, top, cx + w / 2 * s + jx, top + 44 * s), fill="#8a5a32", outline="#111", width=lw)


def lamp_swing(d, cx, cy, s, t, amp=0.0, on=True):
    """Ceiling lamp on a wire from the top edge; amp (degrees) makes it swing, the first sign of a quake."""
    ang = math.radians(amp * math.sin(t * 5.5))
    lx, ly = cx + math.sin(ang) * cy, math.cos(ang) * cy
    d.line([(cx, 0), (lx, ly)], fill="#111", width=max(3, int(5 * s)))
    r = 70 * s
    d.chord((lx - r, ly - r * 0.6, lx + r, ly + r * 0.9), 180, 360, fill="#2f6b5a", outline="#111", width=max(3, int(5 * s)))
    d.ellipse((lx - 24 * s, ly + 4 * s, lx + 24 * s, ly + 40 * s), fill="#fff2b0" if on else "#777", outline="#111", width=3)


def cracks(d, cx, cy, s, t, ext=1.0, seed=3):
    """Jagged wall cracks spreading from cx, cy; animate with ext=(0, 1)."""
    rnd = random.Random(seed)
    for _ in range(4):
        x, y, a = cx, cy, rnd.uniform(0, 2 * math.pi)
        for k in range(9):
            if k / 9 > ext:
                break
            a += rnd.uniform(-0.7, 0.7)
            nx, ny = x + math.cos(a) * 45 * s, y + math.sin(a) * 45 * s
            d.line([(x, y), (nx, ny)], fill="#1a1a1a", width=max(2, int((6 - k * 0.5) * s)))
            x, y = nx, ny


def debris(d, cx, cy, s, t, w=900, n=16, k=1.0):
    """Plaster chips and dust falling from the ceiling band around cx (k = how much)."""
    rnd = random.Random(11)
    for i in range(int(n * k)):
        x0, sp, ph, sz = rnd.uniform(-w / 2, w / 2), rnd.uniform(500, 900), rnd.random(), rnd.uniform(6, 16)
        y = cy + ((t * sp / 1000 + ph) % 1) * 900
        x = cx + x0 + 10 * math.sin(t * 3 + i)
        d.polygon([(x, y), (x + sz * s, y + sz * 0.4 * s), (x + sz * 0.5 * s, y + sz * s)], fill="#cfc8bb", outline="#555")


def pillow(d, cx, cy, s, t):
    d.rounded_rectangle((cx - 120 * s, cy - 55 * s, cx + 120 * s, cy + 55 * s), int(40 * s), fill="#f1ede4", outline="#111", width=max(3, int(5 * s)))
    d.line([(cx - 80 * s, cy), (cx + 80 * s, cy)], fill="#d9d2c2", width=max(2, int(4 * s)))


def khamba(d, cx, by, s, t, sparks=False):
    """A concrete electric pole with a cross-arm and wires; sparks=True flickers blue-white sparks at its base."""
    d.rectangle((cx - 16 * s, by - 760 * s, cx + 16 * s, by), fill="#8d8d8d", outline="#333", width=max(2, int(4 * s)))
    d.rectangle((cx - 120 * s, by - 720 * s, cx + 120 * s, by - 700 * s), fill="#555", outline="#222", width=3)
    for k in (-100, 0, 100):
        d.ellipse((cx + k * s - 8 * s, by - 735 * s, cx + k * s + 8 * s, by - 719 * s), fill="#d8d8d8")
        d.line([(cx + k * s, by - 727 * s), (cx + k * s - 900 * s, by - 690 * s)], fill="#1a1a1a", width=max(2, int(3 * s)))
        d.line([(cx + k * s, by - 727 * s), (cx + k * s + 900 * s, by - 700 * s)], fill="#1a1a1a", width=max(2, int(3 * s)))
    d.rectangle((cx - 40 * s, by - 380 * s, cx + 40 * s, by - 300 * s), fill="#c9c9c9", outline="#333", width=3)  # junction box
    d.line([(cx + 30 * s, by - 300 * s), (cx + 60 * s, by - 40 * s)], fill="#222", width=max(2, int(4 * s)))  # loose earth wire
    if sparks and int(t * 8) % 2 == 0:
        rnd = random.Random(int(t * 8))
        for _ in range(7):
            a = rnd.uniform(0, math.pi)
            r = rnd.uniform(20, 70) * s
            x0, y0 = cx + 60 * s, by - 40 * s
            d.line([(x0, y0), (x0 + r * math.cos(a), y0 - r * math.sin(a))], fill=(200, 230, 255, 240), width=max(2, int(4 * s)))
        d.ellipse((cx + 60 * s - 40 * s, by - 80 * s, cx + 60 * s + 40 * s, by), fill=(170, 210, 255, 90))


LPROPS = {"car": car_side, "torch": torch, "gps": gps_phone, "rope": lambda d, x, y, s, t, **o: rope(d, x, y, o["x1"], o["y1"], s, t),
          "flames": flames, "truck": fire_truck, "dupatta": dupatta, "phonelight": phone_light,
          "towels": lambda d, x, y, s, t, **o: towels(d, x, y, s, t, o["x1"]),
          "glare": glare, "barrier": barrier, "stick": stick, "bottle": bottle, "peephole": peephole_ring, "balloons": balloons, "angithi": angithi, "lorry": lorry, "bucket": bucket_rod, "puppy": puppy, "kite": kite, "iron_rod": iron_rod,
          "stool": stool, "shuttle": shuttle, "pills": pills, "earbuds": earbuds, "heater": heater, "gas_smell": gas_smell, "snake": snake, "balti": balti, "auto": auto, "dinner_table": dinner_table, "khamba": khamba,
          "table_open": table_open, "lamp_swing": lamp_swing, "cracks": cracks, "debris": debris, "pillow": pillow}


# =========================================================================== overlays
_rain_rnd = np.random.default_rng(4)
RAIN = _rain_rnd.random((260, 3))


def rain(d, t, boxes=None, k=1.0):
    boxes = boxes or [(0, 0, LW, LH)]
    for x0, y0, x1, y1 in boxes:
        w, h = x1 - x0, y1 - y0
        for i in range(int(len(RAIN) * k * w * h / (LW * LH)) + 8):
            rx, ry, rl = RAIN[i % len(RAIN)]
            x = x0 + (rx * w + t * 120) % w
            y = y0 + (ry * h + t * 1400 * (0.8 + 0.4 * rl)) % h
            ln = 20 + 30 * rl
            d.line([(x, y), (x - 6, min(y1, y + ln))], fill=(190, 210, 240, 110), width=2)


def water(d, level, t, x0=0, x1=LW, alpha=200):
    pts = [(x, level + 8 * math.sin(x / 70 + t * 3) + 4 * math.sin(x / 23 - t * 5)) for x in range(int(x0), int(x1) + 40, 40)]
    d.polygon(pts + [(x1, LH), (x0, LH)], fill=(46, 84, 110, alpha))
    d.line(pts, fill=(170, 210, 230, 200), width=5)


def chip(d, x, y, text, bg="white", fg="#111", size=36):
    f = E.F("ariblk.ttf", size)
    w = f.getlength(text)
    d.rounded_rectangle((x, y, x + w + 36, y + size + 26), 14, fill=bg, outline="#111", width=4)
    d.text((x + 18, y + 11), text, font=f, fill=fg)


def title_plate(im, y, h, k=1.0):
    """Soft dark band behind a story title so it stays readable over busy props (clocks, windows, signs)."""
    band = np.zeros((LH, 1), np.float32)
    y0, y1 = max(0, int(y - 40)), min(LH, int(y + h + 40))
    ramp = np.linspace(0, np.pi, max(1, y1 - y0))
    band[y0:y1, 0] = np.sin(ramp) ** 0.6 * 0.55 * min(1.0, max(0.0, k))
    arr = np.asarray(im, np.float32) * (1 - band[..., None])
    im.paste(Image.fromarray(arr.clip(0, 255).astype(np.uint8)))


def big_title(im, rows, y, pop=1.0, plate=False):
    if plate:
        title_plate(im, y, sum(int(r[2] * 1.02) for r in rows), pop)
    layer = _rgba()
    ld = ImageDraw.Draw(layer)
    cy = 0
    for txt, col, size in rows:
        f = E.F("impact.ttf", size)
        ld.text((LW / 2, cy), txt, font=f, fill=col, anchor="mt", stroke_width=max(6, size // 12), stroke_fill="#111")
        cy += int(size * 1.02)
    layer = layer.crop((0, 0, LW, cy + 20))
    if abs(pop - 1) > 0.01:
        layer = layer.resize((max(1, int(LW * pop)), max(1, int(layer.height * pop))), Image.BILINEAR)
    im.paste(layer, (int((LW - layer.width) / 2), int(y)), layer)


def caption(img, spk, text, appear=1.0):
    d = ImageDraw.Draw(img)
    f = E.F("ariblk.ttf", 44)

    def is_key(w):
        c = w.strip(".,?!:+=…")
        return c.isupper() and len(c) > 1
    words = ([(spk + ":", YEL)] if spk else []) + [(w, YEL if is_key(w) else "white") for w in text.split()]
    lines, cur, cw = [], [], 0
    space = f.getlength(" ")
    for w, c in words:
        ww = f.getlength(w)
        if cur and cw + space + ww > 1500:
            lines.append((cur, cw))
            cur, cw = [], 0
        cw += (space if cur else 0) + ww
        cur.append((w, c, ww))
    if cur:
        lines.append((cur, cw))
    y = LH - 70 - 58 * len(lines) + (1 - min(1, appear)) * 20
    for li, (ws, lw_) in enumerate(lines):
        x = (LW - lw_) / 2
        for w, c, ww in ws:
            d.text((x, y + li * 58), w, font=f, fill=c, stroke_width=6, stroke_fill="#111")
            x += ww + space


_yy, _xx = np.mgrid[0:LH, 0:LW].astype(np.float32)
VIG = (1 - 0.5 * (((_xx - LW / 2) / (LW * 0.7)) ** 2 + ((_yy - LH / 2) / (LH * 0.75)) ** 2)).clip(0.4, 1)[..., None]
del _yy, _xx


def camera(im, z, fx=0.5, fy=0.5, sx=0.0, sy=0.0):
    cw, chh = LW / z, LH / z
    cx = min(max(fx * LW + sx, cw / 2), LW - cw / 2)
    cy = min(max(fy * LH + sy, chh / 2), LH - chh / 2)
    return im.crop((int(cx - cw / 2), int(cy - chh / 2), int(cx + cw / 2), int(cy + chh / 2))).resize((LW, LH), Image.BILINEAR)


# =========================================================================== frames
def moved(opts, sc, t):
    """opts["move"] = (dx, dy[, from_frac, to_frac]): slide by (dx, dy) across that part of the scene, eased."""
    mv = opts.get("move")
    if not mv:
        return 0.0, 0.0
    dx, dy, a, b = (*mv, 0.0, 1.0)[:4] if len(mv) == 2 else mv
    k = min(1.0, max(0.0, (t / max(0.1, sc["dur"]) - a) / max(0.01, b - a)))
    k = k * k * (3 - 2 * k)
    bob = 6 * abs(math.sin(t * 9)) if opts.get("walk") and 0 < k < 1 else 0
    return dx * k, dy * k - bob


def apply_fog(im, f):
    """Fog over the scenery only (called before any foreground or actor is drawn)."""
    grey = np.array([196, 200, 205], np.float32)
    arr = np.asarray(im, np.float32)
    if f == "windows":
        m = fog_window_mask()
        arr = arr * (1 - m) + grey * m
    else:
        arr = arr * (1 - FOG_RAMP * f) + grey * FOG_RAMP * f
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8))


@lru_cache(64)
def _glow_mask(r):
    yy, xx = np.mgrid[-r:r, -r:r].astype(np.float32)
    return (np.clip(1 - np.sqrt(xx ** 2 + yy ** 2) / r, 0, 1) ** 2)[..., None]


def add_glow(im, x, y, r, colour, k):
    """Additive soft light (screen blend) centred at x, y."""
    r = int(r)
    arr = np.asarray(im, np.float32)
    x0, y0 = int(x) - r, int(y) - r
    sx0, sy0, sx1, sy1 = max(0, x0), max(0, y0), min(LW, x0 + 2 * r), min(LH, y0 + 2 * r)
    if sx0 >= sx1 or sy0 >= sy1:
        return im
    m = _glow_mask(r)[sy0 - y0:sy1 - y0, sx0 - x0:sx1 - x0] * k
    c = np.array(Image.new("RGB", (1, 1), colour).getpixel((0, 0)), np.float32)
    part = arr[sy0:sy1, sx0:sx1]
    arr[sy0:sy1, sx0:sx1] = 255 - (255 - part) * (1 - m * c / 255)
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8))


def draw_world(sc, t):
    im = None
    seated = False
    fogged = not sc.get("fog")
    for item in sc["layers"]:
        kind = item[0]
        if not fogged and (kind in ("fg", "actor") or (sc["fog"] == "windows" and kind != "bg")):
            im, fogged = apply_fog(im, sc["fog"]), True
        if kind == "bg":
            im = get_bg(item[1]).copy()
            seated = item[1].startswith("cabin")  # inside a car everyone sits: no legs
        elif kind == "fg":
            im.paste(get_fg(item[1]), (0, 0), get_fg(item[1]))
        elif kind == "actor":
            _, style, x, y, s, mood, look, *rest = item
            opts = rest[0] if rest else {}
            if seated and "sit" not in opts:
                opts = dict(opts, sit=True)
            mx, my = moved(opts, sc, t)
            x, y = x + mx, y + my
            talk = E.talking(sc, t, E.STYLES[style]["voice"])
            if opts.get("rot"):
                size = int(1800 * s)
                layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
                E.person(ImageDraw.Draw(layer), style, size / 2, size / 2, s, t, talk, look, mood, opts)
                layer = layer.rotate(opts["rot"], resample=Image.BICUBIC)
                im.paste(layer, (int(x - size / 2), int(y - size / 2)), layer)
            else:
                E.person(ImageDraw.Draw(im), style, x, y, s, t, talk=talk, look=look, mood=mood, opts=opts)
        elif kind == "prop":
            _, name, x, y, s, opts = item
            mx, my = moved(opts, sc, t)
            opts = {k: v for k, v in opts.items() if k not in ("move", "walk")}
            if isinstance(opts.get("up"), tuple):
                a0, a1 = opts["up"]
                opts["up"] = a0 + (a1 - a0) * min(1.0, t / max(0.1, sc["dur"] * 0.5))
            if isinstance(opts.get("ext"), tuple):  # animate e.g. a ladder extending over the scene
                a0, a1 = opts["ext"]
                opts["ext"] = a0 + (a1 - a0) * min(1.0, t / max(0.1, sc["dur"] * 0.8))
            LPROPS[name](ImageDraw.Draw(im, "RGBA"), x + mx, y + my, s, t, **opts)
        elif kind == "glow":  # ("glow", x, y, radius, "#rrggbb", strength[, flicker]): lamp pool, screen light, fire
            _, gx, gy, gr, gcol, gk, *gf = item
            if gf and gf[0]:
                gk *= 0.85 + 0.15 * math.sin(t * 13) * math.sin(t * 7.3 + 1)
            im = add_glow(im, gx, gy, gr, gcol, gk)
        elif kind == "smoke":  # ("smoke", y_top, y_bottom, density[, rise])
            smoke_layer(ImageDraw.Draw(im, "RGBA"), t, item[1], item[2], item[3], item[4] if len(item) > 4 else False)
        elif kind == "water":  # water drawn in front of whatever came before it
            lv0, lv1 = item[1], item[2]
            level = lv0 + (lv1 - lv0) * min(1.0, t / max(0.1, sc["dur"]))
            water(ImageDraw.Draw(im, "RGBA"), level, t, *(item[3] if len(item) > 3 else (0, LW)), *(item[4:5]))
    if not fogged:
        im = apply_fog(im, sc["fog"])
    if sc.get("rain"):
        r = sc["rain"]
        rain(ImageDraw.Draw(im, "RGBA"), t, WINDOWS if r == "windows" else None)
    return im


def render_frame(sc, t):
    kind, dur = sc["kind"], sc["dur"]
    punch = 1 + 0.05 * max(0.0, 1 - t / 0.35) ** 2
    if kind in ("story", "outro"):
        z0, z1, fx, fy = sc.get("cam", (1.0, 1.04, 0.5, 0.5))
        amp, decay = sc.get("shake", (0, None))
        a = amp * (max(0.0, 1 - t / decay) if decay else 1)
        im = camera(draw_world(sc, t), (z0 + (z1 - z0) * t / dur) * punch, fx, fy,
                    a * math.sin(t * 61) * math.cos(t * 23), a * math.sin(t * 47 + 1))
        d = ImageDraw.Draw(im)
        y = 40
        for text, bg, fg, t_from in sc.get("chips", []):
            if t >= t_from:
                chip(d, 50, y, text, bg, fg)
            y += 80
        if sc.get("title"):
            big_title(im, sc["title"], 120, E.ease_back(t / 0.5), plate=True)
        if kind == "outro":
            big_title(im, sc.get("outro_title", [("AAP KYA KARTE?", "white", 110), ("COMMENT KARO", YEL, 120)]), 160,
                      E.ease_back(t / 0.5), plate=True)
    elif kind == "choice":
        im = sc["backdrop"].copy() if sc.get("backdrop") is not None else Image.new("RGB", (LW, LH), "#14161c")
        d = ImageDraw.Draw(im)
        for i, (x0, col, lab, (txt, sub)) in enumerate([(120, "#c7362f", "A", sc["a"]), (1000, "#2f9a4f", "B", sc["b"])]):
            k = E.ease_back((t - 0.4 - i * 0.5) / 0.4)
            if k <= 0:
                continue
            off = (1 - k) * (-LW if i == 0 else LW)
            # cards sit at y 330-690 and the badge at y 785 so the narrator's caption (bottom ~200 px) never covers them
            d.rounded_rectangle((x0 + off, 330, x0 + 800 + off, 690), 36, fill=col, outline="#111", width=8)
            d.ellipse((x0 + 40 + off, 430, x0 + 190 + off, 580), fill="white", outline="#111", width=6)
            d.text((x0 + 115 + off, 505), lab, font=E.F("impact.ttf", 100), fill="#111", anchor="mm")
            size = 84
            while E.F("impact.ttf", size).getlength(txt) > 560:
                size -= 4
            d.text((x0 + 220 + off, 430), txt, font=E.F("impact.ttf", size), fill="white", stroke_width=5, stroke_fill="#111")
            d.text((x0 + 224 + off, 550), sub, font=E.F("ariblk.ttf", 38), fill="#ffe9e0")
        cd = t - sc["vo_end"]
        label = "YA" if cd < 0 else str(max(1, 3 - int(cd / (sc["hold"] / 3))))
        r = 64 + (6 * math.sin(cd * 12) if cd >= 0 else 0)
        d.ellipse((960 - r, 785 - r, 960 + r, 785 + r), fill=YEL, outline="#111", width=8)
        d.text((960, 785), label, font=E.F("impact.ttf", 74), fill="#111", anchor="mm")
        im = camera(im, punch)
        big_title(im, [("AAP KYA KARTE?", YEL, 130)], 120, E.ease_back(t / 0.45))
    else:  # steps: narrated lesson card
        im = Image.new("RGB", (LW, LH), "#13203a")
        d = ImageDraw.Draw(im)
        for x in range(0, LW, 60):
            d.line([(x, 0), (x, LH)], fill="#182847", width=2)
        for y in range(0, LH, 60):
            d.line([(0, y), (LW, y)], fill="#182847", width=2)
        starts = [c[0] for v in sc["voice"] for c in v["chunks"]]
        n = len(sc["steps"])
        for i, txt in enumerate(sc["steps"]):
            k = E.ease_back((t - (starts[min(i, len(starts) - 1)] if starts else i * 0.3) + 0.1) / 0.4)
            if k <= 0:
                continue
            col, row = i % 2, i // 2
            # 7-8 steps: tighter rows so the 4th row ends above the narrator's caption (bottom ~180 px)
            pitch, ch_ = (150, 130) if n > 6 else (190, 160)
            x0, y0 = 70 + col * 900, (270 if n > 6 else 300) + row * pitch
            off = (1 - k) * LW
            d.rounded_rectangle((x0 + off, y0, x0 + 880 + off, y0 + ch_), 26, fill="white", outline="#111", width=6)
            d.ellipse((x0 + 25 + off, y0 + ch_ / 2 - 50, x0 + 125 + off, y0 + ch_ / 2 + 50), fill="#2f9a4f", outline="#111", width=5)
            d.text((x0 + 75 + off, y0 + ch_ / 2), str(i + 1), font=E.F("impact.ttf", 66), fill="white", anchor="mm")
            size = 44
            while E.F("ariblk.ttf", size).getlength(txt) > 700 and size > 28:
                size -= 2
            d.text((x0 + 145 + off, y0 + ch_ / 2), txt, font=E.F("ariblk.ttf", size), fill="#111", anchor="lm")
        im = camera(im, punch)
        big_title(im, [(sc.get("steps_title", "SAHI TARIKA"), YEL, 120)], 100, E.ease_back(t / 0.45))

    d = ImageDraw.Draw(im)
    d.text((LW - 40, 50), E.HANDLE, font=E.F("ariblk.ttf", 30), fill="white", anchor="rm", stroke_width=4, stroke_fill="#111")
    ac = E.active_chunk(sc, t)
    if ac:
        caption(im, ac[0], ac[1], appear=ac[2] / 0.15)
    arr = np.asarray(im, dtype=np.float32)
    if sc.get("red"):
        red = 0.18 + 0.1 * (0.5 + 0.5 * math.sin(t * 9))
        arr = arr * (1 - red) + np.array([255, 30, 20], np.float32) * red
    if sc.get("police"):
        col = np.array([230, 40, 40] if int(t * 4) % 2 == 0 else [40, 80, 240], np.float32)
        arr = arr * 0.82 + col * 0.18
    if sc.get("tint"):
        r_, g_, b_, a_ = sc["tint"]
        arr = arr * (1 - a_) + np.array([r_, g_, b_], np.float32) * a_
    if sc.get("iris"):  # peephole view: everything outside a soft circle goes black
        arr *= iris_mask(*sc["iris"])
    if kind in ("story", "outro"):
        arr *= VIG
    return arr.clip(0, 255).astype(np.uint8)


FOG_RAMP = np.clip(1.1 - np.arange(LH, dtype=np.float32) / LH * 0.55, 0, 1)[:, None, None]


@lru_cache(None)
def fog_window_mask():
    m = Image.new("L", (LW, LH), 0)
    for box in WINDOWS:
        ImageDraw.Draw(m).rounded_rectangle(box, 40, fill=235)
    return (np.asarray(m, np.float32) / 255.0)[..., None]


@lru_cache(None)
def iris_mask(cx=960, cy=540, r=430):
    m = Image.new("L", (LW, LH), 0)
    ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(40))
    return (np.asarray(m, np.float32) / 255.0)[..., None]


# =========================================================================== thumbnail
def thumbnail(ep, path):
    th = ep["thumb"]
    sc = dict(ep["scenes"][th["scene"]], dur=1.0, voice=[])
    im = Image.fromarray(render_frame(dict(sc, title=None, chips=[]), 0.6)).convert("RGB")
    im = camera(im, th.get("zoom", 1.0), *th.get("focus", (0.5, 0.5)))
    d = ImageDraw.Draw(im)
    if th.get("face"):  # a big reaction face sells the thumbnail
        style, mood, x, y0, s = th["face"]
        d.ellipse((x - 430 * s, y0 - 380 * s, x + 430 * s, y0 + 480 * s), fill=(255, 210, 63))
        E.person(d, style, x, y0, s, 1.3, talk=True, look=(-1, 0.2), mood=mood, opts={"sweat": True})
    y = 60
    for txt, col, size in th["text"]:
        d.text((60, y), txt, font=E.F("impact.ttf", size), fill=col, stroke_width=size // 10, stroke_fill="#111")
        y += int(size * 1.05)
    im.resize((1280, 720), Image.LANCZOS).save(path, quality=92)


# =========================================================================== render
XFADE = 0.3  # seconds of cross-fade from one story scene into the next (a scene with cut=True keeps a hard cut)


def add_backdrops(scenes):
    """Give every choice scene a blurred, darkened frame of the story scene before it, so the question keeps its place."""
    for i, s in enumerate(scenes):
        if s["kind"] != "choice":
            continue
        prev = next((p for p in reversed(scenes[:i]) if p["kind"] in ("story", "outro")), None)
        if prev is None:
            continue
        p = dict(prev, title=None, chips=[], lines=[], voice=[], dur=prev.get("dur", 4.0))
        im = Image.fromarray(render_frame(p, p["dur"] * 0.8)).filter(ImageFilter.GaussianBlur(22))
        s["backdrop"] = Image.blend(im, Image.new("RGB", im.size, "#0d0f14"), 0.55)


def render_long(ep, stills=False):
    out = E.OUT / ep["slug"]
    out.mkdir(parents=True, exist_ok=True)
    scenes = [dict(s) for s in ep["scenes"]]
    if stills:  # layout check without voices: one frame per scene
        for i, s in enumerate(scenes):
            s.update(dur=4.0, voice=[], vo_end=2.0, hold=s.get("hold", 2.0), t0=0)
        fit_captions(scenes)  # same caption split as the real render
        add_backdrops(scenes)
        for i, s in enumerate(scenes):
            im = Image.fromarray(render_frame(s, 1.5 if s.get("kind") == "choice" else 2.5))
            if s.get("lines"):  # show the longest caption chunk too, so text overlaps show up in the layout check
                ln = s["lines"][0]
                caption(im, ln[1], max(ln[3], key=len))
            im.resize((960, 540)).save(out / f"still_{i:02d}.png")
        print(f"[{ep['slug']}] {len(scenes)} stills -> {out}")
        return
    fit_captions(scenes)  # a caption that would wrap to two lines becomes two timed one-line captions
    total = E.build_timeline(scenes)
    add_backdrops(scenes)
    print(f"[{ep['slug']}] {total:.1f}s ({total / 60:.1f} min), {len(scenes)} scenes")

    video = out / "video_noaudio.mp4"
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{LW}x{LH}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                            "-pix_fmt", "yuv420p", str(video)], stdin=subprocess.PIPE)
    frames = int(total * FPS)
    tails = {}  # index of a story scene -> its last frame, for the cross-fade into the next one
    for fi in range(frames):
        gt = fi / FPS
        i = next((k for k, s in enumerate(scenes) if s["t0"] <= gt < s["t0"] + s["dur"]), len(scenes) - 1)
        sc, lt = scenes[i], gt - scenes[i]["t0"]
        frame = render_frame(sc, lt)
        prev = scenes[i - 1] if i else None
        if (prev and lt < XFADE and not sc.get("cut") and sc["kind"] in ("story", "outro")
                and prev["kind"] in ("story", "outro")):
            if i - 1 not in tails:
                tails[i - 1] = render_frame(prev, prev["dur"] - 1 / FPS).astype(np.float32)
            a = lt / XFADE
            a = a * a * (3 - 2 * a)  # smoothstep
            frame = (tails[i - 1] * (1 - a) + frame.astype(np.float32) * a).astype(np.uint8)
        enc.stdin.write(frame.tobytes())
        if fi % (FPS * 30) == 0:
            print(f"  {gt / 60:.1f} / {total / 60:.1f} min", flush=True)
    enc.stdin.close()
    if enc.wait() != 0:
        raise RuntimeError("ffmpeg video encode failed")

    wav = out / "mix.wav"
    E.build_audio(scenes, total, wav)
    final = out / "video.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(wav), "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    str(final)], check=True)
    video.unlink()
    wav.unlink()

    # QA contact sheet: one frame from 70% into every scene, 6 per row
    tiles = []
    for i, s in enumerate(scenes):
        fp = out / f"_qa{i:02d}.png"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{s['t0'] + s['dur'] * 0.7:.2f}", "-i", str(final),
                        "-frames:v", "1", "-vf", "scale=320:180", str(fp)], check=True)
        tiles.append(Image.open(fp).copy())
        fp.unlink()
    sheet = Image.new("RGB", (320 * 6, 180 * ((len(tiles) + 5) // 6)), "black")
    for i, tile in enumerate(tiles):
        sheet.paste(tile, ((i % 6) * 320, (i // 6) * 180))
    sheet.save(out / "qa_sheet.png")

    thumbnail(ep, out / "thumb.jpg")
    seo = ep["seo"]
    meta = dict(title=seo["title"], description=seo["description"], tags=seo["tags"], categoryId="24",
                projectId=f"raat-ki-kahaani-{ep['slug']}", madeForKids=False, notifySubscribers=True, language="hi",
                durationSeconds=round(total, 2), width=LW, height=LH)
    (out / "schedule_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[{ep['slug']}] done -> {final}")
    return final


if __name__ == "__main__":
    from stories import STORIES
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for ep in STORIES:
        if not args or ep["slug"] in args:
            render_long(ep, stills="--stills" in sys.argv)
