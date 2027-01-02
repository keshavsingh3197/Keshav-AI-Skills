"""
Long-form 16:9 story renderer (1920x1080) for KESHAV ANIM FF "Raat Ki Kahaaniyan" — dialogue-only family dramas
with one or two "aap kya karte?" moments and a short narrated lesson at the very end.

Reuses the shorts engine for characters, Gemini voices (via AnimStudio), timeline and the voices-only mix.
Scene layers draw back to front: ("bg", name) | ("fg", name) | ("actor", style, x, y, s, mood, look, opts) |
("prop", name, x, by, s, opts).  Optional per-scene: rain, water=(from_level, to_level), tint, cam, shake, chips.
"""
import json
import os
import math
import random
import subprocess
import sys
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import engine as E
import vehicles as V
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
# more cast (RK-37 onward): grandmother, schoolteacher, driver
E.GEMINI_CAST.setdefault("dadi", ("Gacrux", "Indian grandmother in her seventies, warm, slightly shaky, loving Hindi"))
E.VOICES.setdefault("dadi", (E.SWARA, "-14Hz", "-6%"))
E.STYLES.setdefault("dadi", dict(hair="bun", outfit="saree", c1="#e9e4d4", c2="#8a6d3b", sleeve="#e9e4d4", bindi=True,
                                 earrings=False, skin="#a86a3e", voice="dadi", glasses=True))
E.GEMINI_CAST.setdefault("teacher", ("Despina", "Indian schoolteacher in her thirties, clear, kind, a little strict Hindi"))
E.VOICES.setdefault("teacher", (E.SWARA, "-2Hz", "+4%"))
E.STYLES.setdefault("teacher", dict(hair="bob", outfit="saree", c1="#3a7d5c", c2="#e6c35c", sleeve="#3a7d5c", bindi=True,
                                    earrings=True, skin="#c08050", voice="teacher"))
E.GEMINI_CAST.setdefault("driver", ("Enceladus", "Indian driver in his forties, gruff, practical, everyday Hindi"))
E.VOICES.setdefault("driver", (E.MADHUR, "-12Hz", "+2%"))
E.STYLES.setdefault("driver", dict(hair="short", outfit="tshirt", c1="#6d6f73", c2="#4a4c50", sleeve="#6d6f73", bindi=False,
                                   earrings=False, skin="#94603a", voice="driver", moustache=True))

LOOKS = {
    "beta":    dict(hair="side", face="oval", eyes="round"),                          # Rahul: side parting, long face
    "papa":    dict(face="square", eyes="narrow"),                                    # thin hair, glasses, moustache
    "mummy":   dict(face="oval", nosepin=True, eyes="almond"),                        # bun, bindi, studs, nose pin
    "beti":    dict(face="chubby", eyes="big"),                                       # pigtails, round cheeks, big eyes
    "dost":    dict(hair="curly", face="chubby", eyes="round"),                       # curly mop
    "sunny":   dict(hair="short", face="square", cap="#d7263d", eyes="round"),        # red cap
    "ajnabi":  dict(hair="short", face="square", stubble="#5b3b2c", cap="#2a2a2a", eyes="narrow"),   # stranger: dark cap, stubble
    "nakli":   dict(hair="side", face="oval", stubble="#5b3b2c", eyes="narrow"),      # scammer: slick hair, stubble
    "kaka":    dict(hair="bald", hair_col="#e8e6e0", beard="#efedea", shawl="#7a4b2a", stick=True, face="oval",
                    moustache=False, eyes="narrow"),                                  # elder: bald, white beard, shawl, stick
    "aurat":   dict(hair="braid", face="chubby", earrings="hoop", eyes="almond"),     # neighbour: braid, hoops
    "doctor":  dict(hair="bob", face="oval", bindi=False, glasses=True, eyes="almond"),  # doctor: bob cut, glasses, coat
    "police":  dict(face="square", cap="#8c7640", badge=True, eyes="narrow"),         # khaki peaked cap + badge
    "fireman": dict(face="round", helmet="#f2c230", eyes="round"),                    # yellow helmet
    "dadi":    dict(face="chubby", hair_col="#dcd8d0", glasses=True, eyes="almond"),  # grandmother: white bun, glasses
    "teacher": dict(hair="bob", face="square", glasses=False, earrings="hoop", eyes="almond"),  # teacher: bob, hoops
    "driver":  dict(face="square", cap="#3a4a6a", stubble="#4a3020", eyes="narrow"),  # driver: navy cap, stubble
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
    """Inside the car, camera on the dashboard looking back: side windows split by the B/C pillars, door panels with
    handles and window switches, rear window with defogger lines, parcel shelf, rear bench with headrests and belt
    buckles, roof liner with grab handles and a cabin light. day=True: parked in hard sunshine."""
    im = Image.new("RGB", (LW, LH), "#1a1d26" if not day else "#4a3a30")
    d = ImageDraw.Draw(im, "RGBA")
    trim = "#262a35" if not day else "#5e4c3e"
    trim_hi = _mix(trim, "#ffffff", 0.08)
    for box in WINDOWS:
        d.rounded_rectangle(box, 40, fill="#0c1430" if not day else "#ffe9a8")
        x0, y0, x1, y1 = box
        _trees(d, y1 - 30, "#060a18" if not day else "#b9a46a", seed=x0, n=5, hmin=60, hmax=150)
        d.rounded_rectangle(box, 40, outline="#0a0b10", width=14)  # rubber seal
        d.line((x0 + 40, y0 + 30, x0 + 120, y0 + 30), fill=(255, 255, 255, 40 if not day else 90), width=6)  # glass glint
    x0, y0, x1, y1 = WINDOWS[2]
    for k in range(1, 6):  # rear defogger lines
        yy = y0 + k * (y1 - y0) / 6
        d.line((x0 + 30, yy, x1 - 30, yy), fill=(200, 120, 60, 70), width=3)
    for px in (360, 560, 1360, 1560):  # C pillars between side and rear glass
        d.rectangle((px - 2 if px in (360, 1360) else px - 0, 130, px + 2 + (200 if px in (360, 1360) else 0) - 2, 560), fill=trim)
    d.rectangle((360, 130, 560, 560), fill=trim)
    d.rectangle((1360, 130, 1560, 560), fill=trim)
    for px in (460, 1460):
        d.line((px - 70, 160, px - 40, 540), fill=trim_hi, width=4)  # pillar moulding
        d.rounded_rectangle((px - 26, 200, px + 26, 250), 10, fill="#15171e")  # rear belt guide
        d.line((px, 250, px + (60 if px < 960 else -60), 560), fill="#101114", width=22)  # rear belt strap
    d.rectangle((560, 470, 1360, 520), fill=_mix(trim, "#000000", 0.25))  # parcel shelf
    d.rounded_rectangle((1220, 478, 1330, 506), 8, fill="#7a1010")  # third brake light from inside
    for side in (0, 1):  # door panels under the side windows
        bx0, bx1 = (0, 330) if side == 0 else (1590, LW)
        d.rectangle((bx0, 560, bx1, LH), fill=trim)
        d.rounded_rectangle((bx0 + 30, 600, bx1 - 30, 760), 24, fill=_mix(trim, "#000000", 0.2), outline="#101219", width=4)
        hx = 250 if side == 0 else 1670
        d.rounded_rectangle((hx - 40, 640, hx + 40, 672), 12, fill="#9aa1ad", outline="#222", width=3)  # door handle
        d.rounded_rectangle((hx - 60, 700, hx + 60, 740), 10, fill="#111318")  # window switches
        for k in (-30, 10):
            d.rectangle((hx + k, 708, hx + k + 22, 732), fill="#3a3f4a")
        d.rounded_rectangle((bx0 + 40, 820, bx1 - 40, 900), 18, fill=_mix(trim, "#000000", 0.3))  # door pocket
    d.rounded_rectangle((-40, -60, LW + 40, 130), 60, fill="#2a2e3a" if not day else "#6a5646")  # roof liner
    for gx in (180, 1740):
        d.arc((gx - 70, 60, gx + 70, 170), 200, 340, fill="#14161c", width=16)  # grab handles
    d.rounded_rectangle((870, 30, 1050, 100), 24, fill="#3a3f4c", outline="#14161c", width=4)  # cabin light housing
    if not day:
        d.rounded_rectangle((890, 44, 1030, 86), 16, fill="#f3e3a0")
        d.ellipse((760, 0, 1160, 260), fill=(255, 230, 160, 22))  # soft spill
    # rear bench with stitched panels, side bolsters, headrests and belt buckles
    seat, seat_hi = "#3a3340", "#463d4d"
    for hx in (560, 960, 1360):
        d.rounded_rectangle((hx - 90, 420, hx + 90, 520), 30, fill=seat_hi, outline="#111", width=6)
    d.rounded_rectangle((330, 520, 1590, 1000), 70, fill=seat, outline="#111", width=8)
    d.rounded_rectangle((330, 520, 1590, 600), 50, fill=seat_hi)
    for sx in (520, 760, 1160, 1400):
        d.line((sx, 610, sx, 990), fill=_mix(seat, "#000000", 0.3), width=5)  # stitched seams
    for bx in (700, 960, 1220):
        d.rounded_rectangle((bx - 22, 900, bx + 22, 960), 8, fill="#16171c")
        d.rectangle((bx - 10, 910, bx + 10, 922), fill="#c33")  # red release button
    return im


WINDOWS = [(40, 150, 360, 560), (1560, 150, 1880, 560), (560, 150, 1360, 470)]


def fg_front_seats():
    """Front seats from the dashboard side: sculpted backrest with side bolsters and stitching, headrest on chrome posts."""
    im = _rgba()
    d = ImageDraw.Draw(im)
    base, hi, lo = "#4a3f52", "#5a4e63", "#3a3141"
    for cx in (620, 1300):
        d.rounded_rectangle((cx - 260, 640, cx + 260, 1100), 80, fill=base, outline="#111", width=8)
        d.rounded_rectangle((cx - 250, 660, cx - 170, 1090), 40, fill=hi)  # side bolsters
        d.rounded_rectangle((cx + 170, 660, cx + 250, 1090), 40, fill=hi)
        d.line((cx - 168, 680, cx - 168, 1080), fill=lo, width=5)
        d.line((cx + 168, 680, cx + 168, 1080), fill=lo, width=5)
        for px in (cx - 70, cx + 70):  # headrest posts
            d.rectangle((px - 8, 640, px + 8, 668), fill="#b8bec8", outline="#333", width=2)
        d.rounded_rectangle((cx - 120, 556, cx + 120, 648), 40, fill=base, outline="#111", width=8)  # headrest
        d.rounded_rectangle((cx - 100, 566, cx + 100, 590), 12, fill=hi)
    return im


def fg_seatbelts():
    """Front seatbelts across Papa (driver) and Mummy in the car() layout: drawn over the actors, under the dash."""
    im = _rgba()
    d = ImageDraw.Draw(im)
    for (x0, y0, x1, y1) in ((420, 660, 760, 960), (1500, 660, 1160, 960)):
        d.line((x0, y0, x1, y1), fill="#16171b", width=34)
        d.line((x0, y0, x1, y1), fill="#2a2c33", width=22)
        d.rounded_rectangle((x0 - 26, y0 - 30, x0 + 26, y0 + 10), 10, fill="#9aa1ad", outline="#222", width=3)  # shoulder anchor
    return im


def fg_dash():
    """Dashboard seen from the windscreen: padded top with vents, A-pillars, rear-view mirror (back side) on its stalk,
    folded sun visors, full steering wheel with spokes and hub, and a phone holder with a glowing map."""
    im = _rgba()
    d = ImageDraw.Draw(im, "RGBA")
    # A-pillars framing the shot and folded sun visors on the roof
    d.polygon([(0, 0), (90, 0), (40, 1080), (0, 1080)], fill="#0f1116")
    d.polygon([(LW, 0), (LW - 90, 0), (LW - 40, 1080), (LW, 1080)], fill="#0f1116")
    for vx0, vx1 in ((150, 760), (1160, 1770)):
        d.rounded_rectangle((vx0, -30, vx1, 40), 24, fill="#2f3340", outline="#111", width=4)
        d.line((vx0 + 30, 22, vx1 - 30, 22), fill="#3b4050", width=4)
    # rear-view mirror from behind: stalk + rounded housing, a sliver of its glass edge catching light
    d.rectangle((950, 0, 970, 70), fill="#16181e")
    d.rounded_rectangle((800, 60, 1120, 150), 40, fill="#1b1d24", outline="#0a0a0c", width=5)
    d.line((830, 146, 1090, 146), fill=(160, 180, 220, 120), width=3)
    # dashboard
    d.rectangle((0, 950, LW, LH), fill="#14161c")
    d.rounded_rectangle((-50, 900, LW + 50, 1000), 40, fill="#22252e", outline="#111", width=6)
    d.line((0, 912, LW, 912), fill="#2e323d", width=4)
    for vx in (1000, 1160, 1840):  # air vents with slats
        d.rounded_rectangle((vx - 60, 930, vx + 60, 990), 14, fill="#0d0e12", outline="#2a2d36", width=3)
        for k in range(4):
            d.line((vx - 48, 942 + k * 13, vx + 48, 942 + k * 13), fill="#2a2d36", width=3)
    d.ellipse((1240, 940, 1290, 990), fill="#a31d1d", outline="#111", width=3)  # hazard button
    d.polygon([(1265, 950), (1280, 978), (1250, 978)], outline="#ffd0d0", width=3)
    # steering wheel from in front: rim, three spokes, hub with a small badge
    cx, cy, r = 620, 1000, 240
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline="#0d0e12", width=46)
    d.arc((cx - r + 6, cy - r + 6, cx + r - 6, cy + r - 6), 210, 300, fill="#2a2c33", width=6)  # rim highlight
    for a in (200, 340, 90):
        ra = math.radians(a)
        d.line((cx, cy, cx + math.cos(ra) * (r - 20), cy + math.sin(ra) * (r - 20)), fill="#15161b", width=40)
    d.ellipse((cx - 80, cy - 70, cx + 80, cy + 70), fill="#1b1c22", outline="#0a0a0c", width=5)
    d.ellipse((cx - 22, cy - 16, cx + 22, cy + 16), outline="#9aa1ad", width=4)
    # phone holder with a lit map
    d.rounded_rectangle((1580, 760, 1760, 960), 22, fill="#0d0e12", outline="#333", width=6)
    d.rounded_rectangle((1596, 776, 1744, 944), 14, fill="#163a2a")
    d.line((1610, 920, 1650, 860, 1700, 840, 1730, 790), fill="#3fa0ff", width=8, joint="curve")
    d.ellipse((1640, 850, 1660, 870), fill="#ffffff")
    d.rectangle((1650, 960, 1690, 1000), fill="#0d0e12")  # holder clamp
    return im


def bg_road_night():
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im, "RGBA")
    _night_sky(d, 640)
    d.ellipse((1580, 90, 1690, 200), fill="#e9ecf5")
    d.ellipse((1560, 70, 1710, 220), fill=(233, 236, 245, 30))
    _trees(d, 660, "#0b1226", seed=3, n=18)
    d.rectangle((0, 640, LW, 744), fill="#1d2232")
    d.rectangle((0, 744, LW, 760), fill="#4a4a50")  # kerb
    road(d, 760, 1000, True)
    for x in range(0, LW, 6):
        pass
    d.line([(0, 772), (LW, 772)], fill="#8a8a8a", width=4)   # edge lines
    d.line([(0, 988), (LW, 988)], fill="#8a8a8a", width=4)
    for x in range(100, LW, 400):  # reflective road studs
        d.ellipse((x, 876, x + 12, 884), fill="#ffd27a")
    d.rectangle((0, 1000, LW, LH), fill="#14220f")
    for x in range(140, LW, 520):
        streetlight(d, x, 748, True, h=360)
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


# =========================================================================== room dressing (shared by indoor backgrounds)
def _room_light(d, wall_y, night=False, lamp=None):
    """Light and depth for a room: cornice at the ceiling line, darker upper corners, skirting board, a soft contact
    shadow where wall meets floor, floor darkening towards the camera, optional warm lamp pool on the wall."""
    a = 70 if night else 40
    for k in range(10):  # ceiling falloff
        d.rectangle((0, k * 14, LW, k * 14 + 14), fill=(0, 0, 0, int(a * (1 - k / 10))))
    for side in (0, 1):  # darker wall corners
        for k in range(8):
            w = 160 - k * 18
            x0 = 0 if side == 0 else LW - w
            d.rectangle((x0, 0, x0 + w, wall_y), fill=(0, 0, 0, 10))
    d.rectangle((0, 0, LW, 14), fill=(255, 255, 255, 30))  # cornice
    d.line((0, 16, LW, 16), fill=(0, 0, 0, 70), width=3)
    if lamp:
        lx, ly, lr = lamp
        for k in range(8):
            r = lr * (1 - k / 8)
            d.ellipse((lx - r * 1.4, ly - r, lx + r * 1.4, ly + r), fill=(255, 220, 150, 6 if night else 4))
    d.rectangle((0, wall_y - 26, LW, wall_y), fill=(0, 0, 0, 60))  # skirting board
    d.line((0, wall_y - 26, LW, wall_y - 26), fill=(255, 255, 255, 50), width=3)
    for k in range(6):  # contact shadow on the floor
        d.rectangle((0, wall_y + k * 8, LW, wall_y + k * 8 + 8), fill=(0, 0, 0, int(60 * (1 - k / 6))))
    for k in range(8):  # floor gets darker towards the camera
        y0 = LH - (8 - k) * 30
        d.rectangle((0, y0, LW, y0 + 30), fill=(0, 0, 0, 6))


def _window_dress(d, box, curtain="#8c4659", sill=True, curtains=True):
    """Window extras: inner bevel, sill with a shadow, glass glint, gathered curtains with folds and a rod."""
    x0, y0, x1, y1 = box
    d.rectangle((x0 + 8, y0 + 8, x1 - 8, y1 - 8), outline=(255, 255, 255, 40), width=4)
    d.line((x0 + 40, y0 + 40, x0 + 120, y0 + 40), fill=(255, 255, 255, 60), width=6)
    d.line((x0 + 40, y0 + 60, x0 + 90, y0 + 60), fill=(255, 255, 255, 40), width=4)
    if sill:
        d.rounded_rectangle((x0 - 30, y1, x1 + 30, y1 + 26), 6, fill="#d9d2c4", outline="#1b1b1b", width=4)
        d.rectangle((x0 - 26, y1 + 26, x1 + 26, y1 + 40), fill=(0, 0, 0, 50))
    if curtains:
        d.rectangle((x0 - 70, y0 - 46, x1 + 70, y0 - 34), fill="#6d5a40", outline="#1b1b1b", width=3)  # rod
        for cx0, cx1 in ((x0 - 60, x0 + 30), (x1 - 30, x1 + 60)):
            d.polygon([(cx0, y0 - 40), (cx1, y0 - 40), (cx1 - 6, y1 + 60), (cx0 + 6, y1 + 60)], fill=curtain, outline="#1b1b1b")
            for fx in range(int(cx0) + 18, int(cx1) - 6, 22):  # folds
                d.line((fx, y0 - 34, fx - 2, y1 + 56), fill=(0, 0, 0, 60), width=4)
            d.ellipse((cx0 - 4, (y0 + y1) / 2 + 30, cx1 + 4, (y0 + y1) / 2 + 50), fill=(0, 0, 0, 70))  # tie-back


def _door_dress(d, box, switch_side=-1):
    """Door extras: architrave frame, hinges, a lever handle with a back plate, kick plate, and a switchboard beside."""
    x0, y0, x1, y1 = box
    d.rectangle((x0 - 26, y0 - 26, x1 + 26, y1), outline="#e8dfcf", width=18)  # architrave
    d.rectangle((x0 - 26, y0 - 26, x1 + 26, y1), outline="#1b1b1b", width=3)
    hx = x1 - 10 if switch_side < 0 else x0 + 10
    for hy in (y0 + 60, y1 - 90):
        d.rectangle((hx - 6, hy, hx + 6, hy + 40), fill="#b8a060", outline="#1b1b1b", width=2)
    d.rectangle((x0 + 12, y1 - 70, x1 - 12, y1 - 14), fill=(0, 0, 0, 50))  # kick plate
    sx = x0 - 110 if switch_side < 0 else x1 + 50
    d.rounded_rectangle((sx, y0 + 230, sx + 60, y0 + 330), 8, fill="#f4f1ea", outline="#555", width=3)
    for k in range(2):
        d.rectangle((sx + 12, y0 + 246 + k * 40, sx + 48, y0 + 270 + k * 40), fill="#ddd8cc", outline="#888", width=2)


def _sofa_dress(d, x0, y0, x1, y1, col="#7a3b4c"):
    """Sofa extras: floor shadow, wooden legs, seat cushion seams, back cushions, arm rolls, a throw pillow."""
    d.ellipse((x0 + 20, y1 - 20, x1 - 20, y1 + 30), fill=(0, 0, 0, 70))
    for lx in (x0 + 50, x1 - 70):
        d.rectangle((lx, y1 - 6, lx + 20, y1 + 22), fill="#3b2a1a")
    n = 3
    for k in range(1, n):
        x = x0 + (x1 - x0) * k / n
        d.line((x, y0 + 100, x, y1 - 30), fill=(0, 0, 0, 80), width=5)
        d.line((x, y0 + 10, x, y0 + 120), fill=(0, 0, 0, 60), width=4)
    d.line((x0 + 40, y0 + 130, x1 - 40, y0 + 130), fill=(255, 255, 255, 40), width=4)  # seat edge highlight
    for ax in (x0, x1 - 70):
        d.rounded_rectangle((ax, y0 + 60, ax + 70, y1 - 20), 30, fill=_mix(col, "#000000", 0.12), outline="#1b1b1b", width=6)
    d.rounded_rectangle((x0 + 90, y0 + 20, x0 + 200, y0 + 110), 26, fill="#e3b448", outline="#1b1b1b", width=5)  # throw pillow
    d.line((x0 + 100, y0 + 30, x0 + 190, y0 + 100), fill=(0, 0, 0, 40), width=3)


def _switchboard(d, x, y, n=3):
    d.rounded_rectangle((x, y, x + 30 + n * 34, y + 90), 8, fill="#f4f1ea", outline="#555", width=3)
    for k in range(n):
        d.rectangle((x + 16 + k * 34, y + 18, x + 40 + k * 34, y + 50), fill="#e6e1d6", outline="#888", width=2)
    d.ellipse((x + 20, y + 60, x + 44, y + 82), fill="#e6e1d6", outline="#888", width=2)


def _plant(d, x, by, s=1.0):
    """Potted money plant: terracotta pot with rim and shade side, leaves in two greens."""
    d.polygon([(x - 50 * s, by - 110 * s), (x + 50 * s, by - 110 * s), (x + 38 * s, by), (x - 38 * s, by)], fill="#b5653a", outline="#1b1b1b")
    d.polygon([(x + 14 * s, by - 108 * s), (x + 50 * s, by - 110 * s), (x + 38 * s, by), (x + 8 * s, by)], fill=(0, 0, 0, 50))
    d.rounded_rectangle((x - 58 * s, by - 126 * s, x + 58 * s, by - 104 * s), int(6 * s), fill="#c7744a", outline="#1b1b1b", width=3)
    rnd = random.Random(int(x))
    for k in range(14):
        a = math.radians(rnd.uniform(200, 340))
        r = rnd.uniform(40, 120) * s
        lx, ly = x + math.cos(a) * r, by - 130 * s + math.sin(a) * r * 0.9
        d.line((x, by - 120 * s, lx, ly), fill="#2f6b34", width=3)
        d.ellipse((lx - 22 * s, ly - 14 * s, lx + 22 * s, ly + 14 * s), fill=rnd.choice(["#3f8f45", "#57a85a"]), outline="#1b1b1b", width=2)


def _rug(d, cx, cy, w, h, col="#8a3a2e"):
    d.ellipse((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), fill=col, outline="#1b1b1b", width=4)
    d.ellipse((cx - w / 2 + 26, cy - h / 2 + 12, cx + w / 2 - 26, cy + h / 2 - 12), outline="#e3b448", width=5)
    d.ellipse((cx - w / 4, cy - h / 5, cx + w / 4, cy + h / 5), outline=(255, 255, 255, 50), width=4)


def _tube_light(d, x, y, on=True):
    d.rounded_rectangle((x, y, x + 200, y + 22), 10, fill="#f6f2dc" if on else "#8c8c86", outline="#555", width=3)
    if on:
        for k in range(5):
            d.ellipse((x - 60 - k * 20, y - 30 - k * 12, x + 260 + k * 20, y + 60 + k * 30), fill=(255, 250, 220, 6))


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
    dd = ImageDraw.Draw(im, "RGBA")
    _rug(dd, 640, 980, 900, 150)
    _room_light(dd, 760, night=not day, lamp=None if day else (1250, 380, 260))
    _window_dress(dd, (120, 150, 620, 560))
    _door_dress(dd, (1380, 220, 1720, 800))
    _sofa_dress(dd, 180, 560, 980, 900)
    _plant(dd, 1140, 800, 1.0)
    dd.rectangle((708, 308, 852, 412), fill=(255, 255, 255, 30))  # photo glass
    dd.ellipse((910, 130, 1030, 250), outline=(255, 255, 255, 50), width=4)  # clock glass
    if not day:  # small table lamp beside the sofa, glowing
        dd.rectangle((1220, 700, 1290, 790), fill="#6b4a2b", outline="#1b1b1b", width=4)
        dd.polygon([(1210, 640), (1300, 640), (1280, 700), (1230, 700)], fill="#f3d9a0", outline="#1b1b1b")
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
    dd = ImageDraw.Draw(im, "RGBA")
    _room_light(dd, 780)
    dd.rectangle((0, 160, LW, 176), fill=(0, 0, 0, 60))
    for x in range(200, LW, 400):  # tube-light glow on the ceiling and wall
        for k in range(4):
            dd.ellipse((x - 40 - k * 30, 40 - k * 10, x + 200 + k * 30, 140 + k * 40), fill=(255, 250, 220, 7))
    dd.rectangle((262, 262, 738, 778), outline=(255, 255, 255, 30), width=6)  # lift steel frame bevel
    dd.line((500, 290, 500, 780), fill=(0, 0, 0, 90), width=4)  # lift door gap
    dd.line((330, 300, 330, 770), fill=(255, 255, 255, 60), width=8)  # brushed-steel sheen
    dd.line((545, 300, 545, 770), fill=(255, 255, 255, 60), width=8)
    _door_dress(dd, (1180, 300, 1500, 780), switch_side=-1)
    dd.rectangle((1620 - 22, 280 - 22, 1880 + 22, 780), outline="#e8dfcf", width=14)  # 903 frame
    dd.rounded_rectangle((900, 520, 1000, 640), 8, fill="#c62828", outline="#111", width=4)  # fire hose box
    dd.text((950, 545), "FIRE", font=E.F("ariblk.ttf", 22), fill="white", anchor="mm")
    dd.ellipse((920, 570, 980, 630), outline="#f2d16b", width=6)
    dd.rounded_rectangle((1560, 900, 1800, 960), 8, fill="#7a4a2a", outline="#111", width=3)  # door mat
    dd.text((1680, 930), "WELCOME", font=E.F("ariblk.ttf", 22), fill="#e3c38a", anchor="mm")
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


def _mix(c1, c2, k):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(x + (y - x) * k) for x, y in zip(a, b))


def window(d, x, y, w, h, lit, night, rnd, burnt=False):
    """One apartment window: frame, sill, cross bar; lit windows get warm glass and a curtain, dark ones a reflection."""
    if burnt:
        d.rectangle((x, y, x + w, y + h), fill="#141414", outline="#111", width=4)
        d.polygon([(x, y), (x + w, y), (x + w * 0.7, y - 26), (x + w * 0.2, y - 34)], fill="#26221f")  # soot
        return
    glass = "#f0c96a" if lit else ("#1c2238" if night else "#8fa6c4")
    d.rectangle((x - 6, y - 6, x + w + 6, y + h + 6), fill="#d9d4c8" if not night else "#3a3e4a")  # frame
    d.rectangle((x, y, x + w, y + h), fill=glass, outline="#111", width=3)
    if lit:
        cw = rnd.randint(int(w * 0.18), int(w * 0.35))
        d.rectangle((x, y, x + cw, y + h), fill=rnd.choice(["#c0504d", "#7a8f3a", "#3f6fb0", "#b07a2a"]))
        d.rectangle((x + w - cw * 0.6, y, x + w, y + h), fill=rnd.choice(["#c0504d", "#7a8f3a", "#3f6fb0"]))
    elif not night:
        d.polygon([(x + w * 0.15, y + h), (x + w * 0.45, y), (x + w * 0.6, y), (x + w * 0.3, y + h)], fill="#b9cbe0")
    d.line([(x + w / 2, y), (x + w / 2, y + h)], fill="#111", width=3)
    d.rectangle((x - 10, y + h + 4, x + w + 10, y + h + 12), fill="#bdb7aa" if not night else "#2c2f38", outline="#111", width=2)  # sill


def facade(d, x0, x1, top, bottom, floor_h, cols, wx0, wstep, ww, wh, wy, night, seed, lit_p=0.35, dark_floors=(),
           burnt=(), colour=None, shops=True, balconies=(), tank=True):
    """Detailed apartment block. Window grid = (wx0 + k * wstep, floor top + wy), so scenes that place things at windows
    keep lining up. burnt = {(row, col)} with row 0 at the top."""
    rnd = random.Random(seed)
    wall = colour or ("#8a8f9c" if not night else "#4a4f5e")
    d.rectangle((x0, top, x1, bottom), fill=wall, outline="#111", width=8)
    for xx in range(x0 + 30, x1, 60):  # subtle vertical panel texture
        d.line([(xx, top + 8), (xx, bottom)], fill=_mix(wall, "#000000", 0.06), width=2)
    rows = int((bottom - top) // floor_h)
    for r in range(rows):
        fy = top + r * floor_h
        d.line([(x0, fy + floor_h), (x1, fy + floor_h)], fill=_mix(wall, "#000000", 0.25), width=5)  # slab
        if shops and fy + floor_h >= bottom - 2:
            break
        for k in range(cols):
            x = wx0 + k * wstep
            lit = night and r not in dark_floors and rnd.random() < lit_p
            window(d, x, fy + wy, ww, wh, lit, night, rnd, burnt=(r, k) in burnt)
            if rnd.random() < 0.3 and (r, k) not in burnt:  # AC unit under the window
                ax = x + rnd.randint(0, max(1, ww - 60))
                d.rectangle((ax, fy + wy + wh + 16, ax + 56, fy + wy + wh + 48), fill="#e8e8e4", outline="#111", width=3)
                d.ellipse((ax + 30, fy + wy + wh + 20, ax + 52, fy + wy + wh + 44), outline="#777", width=2)
        if r in balconies:  # balcony railing across the floor
            ry = fy + floor_h - 34
            d.rectangle((x0 + 20, ry, x1 - 20, ry + 8), fill="#2a2a2e")
            for xx in range(x0 + 30, x1 - 20, 26):
                d.line([(xx, ry), (xx, fy + floor_h)], fill="#2a2a2e", width=3)
    d.rectangle((x0 + 24, top, x0 + 40, bottom), fill=_mix(wall, "#000000", 0.18))  # drain pipe
    d.rectangle((x0 - 10, top - 26, x1 + 10, top + 4), fill=_mix(wall, "#ffffff", 0.15), outline="#111", width=5)  # parapet
    if tank:
        tx = x0 + (x1 - x0) * 0.62
        d.rectangle((tx, top - 120, tx + 110, top - 26), fill="#2c2c2c", outline="#111", width=4)  # water tank
        for yy in range(int(top - 110), int(top - 30), 18):
            d.line([(tx + 4, yy), (tx + 106, yy)], fill="#3e3e3e", width=2)
        d.ellipse((x0 + 60, top - 80, x0 + 120, top - 30), outline="#bbb", width=5)  # dish
        d.line([(x0 + 90, top - 55), (x0 + 90, top - 26)], fill="#999", width=4)
    if shops:  # ground floor: shutters + signboard
        sy = bottom - floor_h
        d.rectangle((x0, sy, x1, bottom), fill=_mix(wall, "#000000", 0.2), outline="#111", width=6)
        n = max(1, (x1 - x0) // 230)
        for i in range(n):
            sx = x0 + 20 + i * ((x1 - x0 - 40) / n)
            sw = (x1 - x0 - 40) / n - 20
            d.rectangle((sx, sy + 34, sx + sw, sy + 52), fill=rnd.choice(["#c0392b", "#2e86c1", "#d68910", "#229954"]), outline="#111", width=3)
            d.rectangle((sx, sy + 58, sx + sw, bottom), fill="#9aa0a8" if not night else "#3a3e46", outline="#111", width=3)
            for yy in range(int(sy + 66), int(bottom), 12):
                d.line([(sx + 4, yy), (sx + sw - 4, yy)], fill="#7d838b" if not night else "#2c2f36", width=2)


def streetlight(d, x, base, night, h=420, arm=1):
    d.rectangle((x - 7, base - h, x + 7, base), fill="#3a3d44", outline="#111", width=2)
    d.line([(x, base - h + 6), (x + arm * 90, base - h - 18)], fill="#3a3d44", width=10)
    hx = x + arm * 96
    d.rounded_rectangle((hx - 34, base - h - 30, hx + 34, base - h - 10), 8, fill="#2a2c31", outline="#111", width=3)
    d.ellipse((hx - 22, base - h - 16, hx + 22, base - h - 4), fill="#fff3c4" if night else "#cfd3d8")
    if night:
        d.polygon([(hx - 24, base - h - 8), (hx + 24, base - h - 8), (hx + 150, base), (hx - 150, base)], fill=(255, 236, 170, 26))


def pavement(d, top, kerb, night, stripes=True):
    """Footpath from top to kerb, with paving joints and a black-yellow kerb edge."""
    d.rectangle((0, top, LW, kerb), fill="#a39d92" if not night else "#3a3a40")
    for x in range(0, LW, 120):
        d.line([(x, top), (x - 30, kerb)], fill="#8c867b" if not night else "#2f2f35", width=3)
    if stripes:
        for x in range(0, LW, 80):
            d.rectangle((x, kerb, x + 40, kerb + 16), fill="#f1c40f" if not night else "#6b5a1a")
            d.rectangle((x + 40, kerb, x + 80, kerb + 16), fill="#1b1b1b")


def road(d, top, bottom, night, dashes=True):
    d.rectangle((0, top, LW, bottom), fill="#4a4d54" if not night else "#20232b")
    rnd = random.Random(top)
    for _ in range(500):
        x, y = rnd.randrange(LW), rnd.randrange(int(top), int(bottom))
        d.point((x, y), fill="#5a5d64" if not night else "#2a2d35")
    if dashes:
        mid = (top + bottom) / 2
        for x in range(0, LW, 200):
            d.polygon([(x, mid - 5), (x + 110, mid - 5), (x + 110, mid + 5), (x, mid + 5)], fill="#f2f2f2" if not night else "#9b9b9b")


def bg_building_ext():
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im, "RGBA")
    _night_sky(d, LH, "#050814", "#18213f")
    rnd = random.Random(8)
    for x0, x1, top, col in ((0, 430, 300, "#1a2036"), (1480, 1920, 220, "#161c30"), (360, 560, 520, "#20263d")):  # neighbours
        d.rectangle((x0, top, x1, LH), fill=col)
        d.rectangle((x0, top - 14, x1, top), fill=_mix(col, "#ffffff", 0.1))
        for yy in range(top + 30, 1000, 70):
            for xx in range(x0 + 24, x1 - 40, 64):
                if rnd.random() < 0.55:
                    d.rectangle((xx, yy, xx + 30, yy + 38), fill=rnd.choice(["#2a3150", "#2a3150", "#c9a94a", "#e0b85a"]))
    facade(d, BUILD_X0, BUILD_X1, ROOF_Y, 1040, FLOOR_H, 4, BUILD_X0 + 50, 190, 120, 54, 18, night=True, seed=8,
           dark_floors=(3, 4), shops=False, balconies=())
    by = floor_y(9)  # the 9th-floor balcony (RK-02)
    d.rectangle((BUILD_X0 + 420, by + 60, BUILD_X0 + 720, by + 92), fill="#3c404c", outline="#111", width=5)
    for k in range(9):
        x = BUILD_X0 + 430 + k * 35
        d.line([(x, by + 30), (x, by + 62)], fill="#222", width=4)
    d.line([(BUILD_X0 + 420, by + 30), (BUILD_X0 + 720, by + 30)], fill="#222", width=6)
    d.rectangle((0, 1040, LW, LH), fill="#20232b")
    d.rectangle((0, 1030, LW, 1042), fill="#3a3a40")
    streetlight(d, 1440, 1040, True, h=380, arm=-1)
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
    """Street in front of a tower (x 1100-1800). dawn=True with burnt=False is also 'street-day'."""
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im, "RGBA")
    night = not dawn
    if dawn:
        for y in range(LH):
            c = (int(80 + 110 * y / LH), int(90 + 80 * y / LH), int(130 + 30 * y / LH))
            d.line([(0, y), (LW, y)], fill=c)
    else:
        _night_sky(d, LH, "#050814", "#1d2240")
    rnd = random.Random(5)
    for x0, x1, top, col in ((0, 300, 420, "#7d8699"), (280, 620, 560, "#a39a8a"), (620, 1000, 470, "#8c9aa8")):  # far blocks
        col = col if dawn else _mix(col, "#0a0d18", 0.75)
        d.rectangle((x0, top, x1, 820), fill=col, outline="#111", width=4)
        for yy in range(top + 30, 780, 64):
            for xx in range(x0 + 20, x1 - 40, 58):
                d.rectangle((xx, yy, xx + 30, yy + 36), fill=_mix(col, "#1c2238", 0.5) if (dawn or rnd.random() < 0.6) else "#d8b45a")
    facade(d, 1100, 1800, 30, 820, 100, 4, 1140, 165, 110, 60, 22, night=night, seed=11, lit_p=0.3,
           colour="#6a6f7e" if dawn else "#4a4f5e", burnt={(3, 1), (3, 2), (4, 1), (4, 2)} if burnt else set(),
           shops=True, tank=False)
    pavement(d, 800, 840, night)
    road(d, 856, LH, night)
    d.rectangle((0, 840, LW, 856), fill="#5a5d64" if dawn else "#2a2c33")  # gutter
    streetlight(d, 240, 830, night)
    streetlight(d, 1000, 830, night)
    d.rectangle((60, 560, 72, 830), fill="#5a4a3a", outline="#111", width=2)  # electric pole + wires
    d.line([(20, 580), (110, 580)], fill="#333", width=6)
    for k in range(3):
        d.line([(30 + k * 30, 584), (1100, 470 + k * 14)], fill="#222", width=2)
    return im

def bg_highway_dark():
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im)
    _night_sky(d, 620, "#03050c", "#10162b")
    _trees(d, 640, "#060912", seed=21, n=26, hmin=180, hmax=360)
    d.rectangle((0, 620, LW, LH), fill="#121a10")
    d.polygon([(0, 760), (LW, 760), (LW, 1010), (0, 1010)], fill="#262a36")
    d.line([(0, 772), (LW, 772)], fill="#d8d8d8", width=5)  # edge lines
    d.line([(0, 998), (LW, 998)], fill="#d8d8d8", width=5)
    for x in range(0, LW, 220):
        d.rectangle((x, 878, x + 110, 890), fill="#c9c9c9")
    for x in range(60, LW, 300):  # reflector posts on the verge
        d.rectangle((x, 700, x + 12, 760), fill="#e8e8e8", outline="#111", width=2)
        d.rectangle((x, 708, x + 12, 722), fill="#ff9a2a")
        d.ellipse((x + 160, 878, x + 172, 888), fill="#ff5a4a")  # studs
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
    dd = ImageDraw.Draw(im, "RGBA")
    _room_light(dd, 780, night=True)
    for k in range(4):  # monitor glow on the wall and desk
        r = 260 + k * 70
        dd.ellipse((590 - r, 660 - r * 0.7, 590 + r, 660 + r * 0.7), fill=(90, 140, 230, 10))
    dd.rectangle((560, 760, 620, 770), fill="#111")  # monitor stand
    dd.rectangle((150, 800, 175, 1000), fill="#3b2c20")  # desk legs
    dd.rectangle((945, 800, 970, 1000), fill="#3b2c20")
    dd.rounded_rectangle((470, 770, 720, 790), 6, fill="#2a2a2a", outline="#111", width=3)  # keyboard
    dd.rounded_rectangle((760, 728, 800, 762), 6, fill="#f4f1ea", outline="#111", width=3)  # mug
    dd.rounded_rectangle((200, 700, 340, 760), 6, fill="#e8e2d0", outline="#555", width=3)  # file stack
    dd.line((200, 720, 340, 720), fill="#b5ad98", width=3)
    _window_dress(dd, (1100, 120, 1800, 600), curtains=False)
    for k in range(9):  # window blinds, half raised
        dd.rectangle((1112, 132 + k * 18, 1788, 142 + k * 18), fill=(180, 190, 210, 90))
    _plant(dd, 1900, 1010, 1.1)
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
    dd = ImageDraw.Draw(im, "RGBA")
    _room_light(dd, 760, night=True, lamp=(920, 260, 300))
    dd.rectangle((86, 226, 374, 774), outline=(255, 255, 255, 30), width=6)  # door panels + frame
    dd.rectangle((120, 270, 340, 470), outline=(0, 0, 0, 60), width=6)
    dd.rectangle((120, 520, 340, 740), outline=(0, 0, 0, 60), width=6)
    dd.ellipse((520, 800, 1240, 860), fill=(0, 0, 0, 80))  # bed shadow
    for lx in (540, 1200):
        dd.rectangle((lx, 815, lx + 26, 850), fill="#4a3020", outline="#111", width=3)  # bed legs
    for k in range(4):  # quilt quilting lines
        dd.line((600 + k * 150, 568, 640 + k * 150, 652), fill=(0, 0, 0, 60), width=4)
    dd.rectangle((1290, 540, 1670, 560), fill="#d9d2c4", outline="#1b1b1b", width=4)  # sill
    _switchboard(dd, 430, 430, 2)
    dd.rounded_rectangle((1720, 600, 1880, 780), 10, fill="#7a5a3a", outline="#111", width=6)  # small trunk/almirah
    dd.rectangle((1730, 650, 1870, 660), fill=(0, 0, 0, 70))
    dd.ellipse((1790, 680, 1810, 700), fill="#d8b84a", outline="#111", width=2)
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
    dd = ImageDraw.Draw(im, "RGBA")
    for x in (300, 1000, 1600):
        _tube_light(dd, x, 30)
    _room_light(dd, 760)
    _window_dress(dd, (120, 140, 520, 320), curtain="#7fb7b0")
    dd.rectangle((1250, 612, 1810, 650), fill="#cfe3f0")  # sheet edge
    dd.rounded_rectangle((1310, 580, 1460, 630), 20, fill="#ffffff", outline="#777", width=4)  # pillow
    dd.line((1240, 780, 1240, 840), fill="#777", width=8)
    dd.line((1820, 780, 1820, 840), fill="#777", width=8)
    for wx in (1240, 1820):
        dd.ellipse((wx - 16, 834, wx + 16, 866), fill="#333")  # castor wheels
    dd.rounded_rectangle((1500, 300, 1720, 440), 12, fill="#1b1f24", outline="#555", width=6)  # monitor
    dd.line((1516, 380, 1560, 380, 1580, 330, 1600, 420, 1620, 380, 1704, 380), fill="#3fe07a", width=5)
    dd.line((1610, 440, 1610, 600), fill="#777", width=6)
    dd.rounded_rectangle((1060, 500, 1110, 720), 6, fill="#d33", outline="#111", width=4)  # fire extinguisher on wall
    dd.rectangle((1072, 480, 1098, 500), fill="#222")
    _switchboard(dd, 560, 420, 3)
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
    dd = ImageDraw.Draw(im, "RGBA")
    _room_light(dd, 780)
    dd.rectangle((158, 128, 322, 312), outline=(255, 255, 255, 50), width=5)  # misty window frame
    for k in range(5):
        dd.ellipse((170 + k * 28, 150 + (k % 2) * 60, 200 + k * 28, 180 + (k % 2) * 60), fill=(255, 255, 255, 40))  # mist drops
    dd.rectangle((560, 0, 580, 320), fill="#b8bcc4")  # shower pipe and head
    dd.rounded_rectangle((520, 300, 640, 330), 10, fill="#d0d4da", outline="#555", width=4)
    dd.rounded_rectangle((420, 520, 520, 560), 8, fill="#d0d4da", outline="#555", width=4)  # tap
    dd.rectangle((462, 470, 478, 520), fill="#b8bcc4")
    dd.rounded_rectangle((700, 180, 900, 420), 16, fill="#a9c7d6", outline="#555", width=6)  # mirror
    dd.line((730, 210, 790, 270), fill=(255, 255, 255, 120), width=6)
    dd.rounded_rectangle((690, 430, 910, 450), 6, fill="#e8e8e8", outline="#555", width=3)  # shelf
    for k, c in enumerate(("#3fa7e0", "#e04848", "#f2c94c")):
        dd.rounded_rectangle((720 + k * 60, 380, 750 + k * 60, 430), 6, fill=c, outline="#333", width=2)  # bottles
    dd.rounded_rectangle((60, 880, 300, 930), 12, fill="#7fb07a", outline="#2b4a2a", width=4)  # anti-skid mat
    for k in range(6):
        dd.line((80 + k * 36, 890, 80 + k * 36, 920), fill="#2b4a2a", width=3)
    dd.ellipse((1100, 940, 1180, 960), fill="#5d7379")  # drain
    for k in range(3):
        dd.line((1112 + k * 20, 944, 1112 + k * 20, 956), fill="#2f3a3d", width=3)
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


def bg_road_top(night=False):
    """Overhead shot of a two-lane road: footpaths with kerbs and paving joints, edge lines, dashed centre line,
    a manhole, tree crowns and their shadows on the verge. For top-view vehicles."""
    rnd = random.Random(7)
    im = Image.new("RGB", (LW, LH), "#2c3e2a" if not night else "#0f1812")
    d = ImageDraw.Draw(im, "RGBA")
    asphalt = "#4a4d54" if not night else "#1d1f25"
    d.rectangle((0, 260, LW, 820), fill="#9a948a" if not night else "#3a3833")  # footpaths
    for x in range(0, LW, 90):
        d.line([(x, 260), (x, 330)], fill="#857f74", width=3)
        d.line([(x + 45, 750), (x + 45, 820)], fill="#857f74", width=3)
    d.rectangle((0, 330, LW, 750), fill=asphalt)
    for _ in range(900):  # asphalt grain
        x, y = rnd.randrange(LW), rnd.randrange(330, 750)
        c = rnd.choice([(255, 255, 255, 14), (0, 0, 0, 22)])
        d.ellipse((x, y, x + 3, y + 3), fill=c)
    d.rectangle((0, 322, LW, 336), fill="#d8d4cc" if not night else "#6b6860")  # kerbs
    d.rectangle((0, 744, LW, 758), fill="#d8d4cc" if not night else "#6b6860")
    d.line([(0, 352), (LW, 352)], fill="#f2f2f2" if not night else "#9a9a9a", width=6)  # edge lines
    d.line([(0, 728), (LW, 728)], fill="#f2f2f2" if not night else "#9a9a9a", width=6)
    for x in range(0, LW, 160):
        d.rectangle((x, 534, x + 90, 546), fill="#f4d03f" if not night else "#8a7a30")  # centre dashes
    d.ellipse((1500, 600, 1570, 670), fill="#3a3c42", outline="#26282c", width=5)  # manhole
    for x0 in range(60, LW, 340):  # verge trees: shadow then crown
        for yc in (150, 930):
            cx = x0 + rnd.randint(-40, 40)
            d.ellipse((cx - 90 + 30, yc - 90 + 30, cx + 90 + 30, yc + 90 + 30), fill=(0, 0, 0, 70))
            col = (46, 110, 52) if not night else (18, 40, 22)
            d.ellipse((cx - 90, yc - 90, cx + 90, yc + 90), fill=col + (255,), outline="#1b3b1e", width=4)
            d.ellipse((cx - 50, yc - 60, cx + 20, yc - 5), fill=(255, 255, 255, 28))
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
       "lift-dark": bg_lift_inside, "lift-lit": lambda: bg_lift_inside(False), "corridor7": lambda: bg_corridor("7", "702"), "flat-quake": lambda: bg_flat_night(3, 12, "702"), "road-top": lambda: bg_road_top(), "road-top-night": lambda: bg_road_top(True), "stairwell4": lambda: bg_stairwell("4"),
       "mela": bg_mela, "mela-desk": lambda: bg_mela(True),
       "room-winter": bg_room_winter, "hospital": bg_hospital, "expressway": bg_expressway,
       "bathroom": bg_bathroom, "kitchen": lambda: bg_kitchen(), "khet-dusk": lambda: bg_khet(True), "khet-night": lambda: bg_khet(False), "kitchen-night": lambda: bg_kitchen(True), "flat-day": lambda: bg_flat_night(2, 0, "504", day=True),
       "rooftop": bg_rooftop, "street-day": lambda: bg_street_fire(True, burnt=False),
       "balcony-day": bg_balcony_day, "highway-dark": bg_highway_dark, "chowki": bg_chowki, "chowki-dawn": lambda: bg_chowki(True)}
_FG = {"front-seats": fg_front_seats, "belts": fg_seatbelts, "dash": fg_dash, "balcony-rail": fg_balcony_rail, "bushes": fg_bushes, "rail-near": fg_rail_near}


# ---- anti-aliasing: backgrounds/foregrounds are drawn once at AA x size through a scaling proxy and shrunk smoothly
AA = 2


class _ScaledDraw:
    """ImageDraw stand-in that multiplies every coordinate, width, radius and font size by k."""

    def __init__(self, d, k, ox=0.0, oy=0.0, blend=False):
        self._d, self._k, self._ox, self._oy = d, k, ox, oy  # (ox, oy): frame point that maps to the layer's (0, 0)
        self._blend = blend  # transparent RGBA layer: see-through colours must be composited, not written over

    def _see_through(self, kw):
        return self._blend and any(isinstance(kw.get(c), tuple) and len(kw[c]) == 4 and kw[c][3] < 255
                                   for c in ("fill", "outline"))

    def _xy(self, xy):
        k, ox, oy = self._k, self._ox, self._oy
        if len(xy) and isinstance(xy[0], (tuple, list)):
            return [((x - ox) * k, (y - oy) * k) for x, y in xy]
        return [(v - (ox if i % 2 == 0 else oy)) * k for i, v in enumerate(xy)]

    def _kw(self, kw):
        for key in ("width", "stroke_width"):
            if kw.get(key):
                kw[key] = int(round(kw[key] * self._k))
        if kw.get("radius"):
            kw["radius"] = kw["radius"] * self._k
        if kw.get("font") is not None and hasattr(kw["font"], "path"):
            kw["font"] = E.F(os.path.basename(kw["font"].path), int(kw["font"].size * self._k))
        return kw

    def _shape(name):
        def f(self, xy, *a, **kw):
            if name == "rounded_rectangle" and a:
                a = (a[0] * self._k,) + a[1:]
            pts, kw = self._xy(xy), self._kw(kw)
            if not self._see_through(kw):
                return getattr(self._d, name)(pts, *a, **kw)
            # see-through: draw on a scratch layer the size of this shape only, then composite it over the layer
            base = self._d._image
            flat = [p for q in pts for p in q] if pts and isinstance(pts[0], (tuple, list)) else list(pts)
            pad = (kw.get("width") or 1) + 2
            x0, y0 = max(0, int(min(flat[0::2]) - pad)), max(0, int(min(flat[1::2]) - pad))
            x1, y1 = min(base.width, int(max(flat[0::2]) + pad) + 1), min(base.height, int(max(flat[1::2]) + pad) + 1)
            if x1 <= x0 or y1 <= y0:
                return
            scratch = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))
            moved = [(p[0] - x0, p[1] - y0) for p in pts] if isinstance(pts[0], (tuple, list)) else \
                [v - (x0 if i % 2 == 0 else y0) for i, v in enumerate(pts)]
            getattr(ImageDraw.Draw(scratch, "RGBA"), name)(moved, *a, **kw)
            base.alpha_composite(scratch, (x0, y0))
        return f
    for _n in ("polygon", "rectangle", "rounded_rectangle", "ellipse", "line", "arc", "chord", "pieslice", "point", "regular_polygon"):
        locals()[_n] = _shape(_n)
    del _n

    def text(self, xy, text, *a, **kw):
        return self._d.text(((xy[0] - self._ox) * self._k, (xy[1] - self._oy) * self._k), text, *a, **self._kw(kw))

    def textlength(self, text, font=None, *a, **kw):
        return self._d.textlength(text, font=font, *a, **kw)

    def __getattr__(self, n):
        return getattr(self._d, n)


_SELF_AA = {"car", "car_old", "lorry", "auto", "truck"}  # vehicles.py already supersamples these (and pastes by itself)


def draw_prop(im, name, x, y, s, t, opts):
    """Draw a prop smoothly: at AA x size on a transparent layer, cropped to what was drawn, shrunk and pasted.
    Vehicles draw themselves (already smooth). Any prop that cannot be scaled falls back to a 1x draw."""
    fn = LPROPS[name]
    if name in _SELF_AA or AA == 1:
        fn(ImageDraw.Draw(im, "RGBA"), x, y, s, t, **opts)
        return
    rec = _BoxRecorder()
    try:
        fn(rec, x, y, s, t, **opts)  # pass 1: only measure where it draws
        if rec.box is None:
            return
        pad = rec.pad + 4
        bx0, by0 = max(0, int(rec.box[0] - pad)), max(0, int(rec.box[1] - pad))
        bx1, by1 = min(LW, int(rec.box[2] + pad) + 1), min(LH, int(rec.box[3] + pad) + 1)
        if bx1 <= bx0 or by1 <= by0:
            return
        big = Image.new("RGBA", ((bx1 - bx0) * AA, (by1 - by0) * AA), (0, 0, 0, 0))
        fn(_ScaledDraw(ImageDraw.Draw(big, "RGBA"), AA, bx0, by0, blend=True), x, y, s, t, **opts)  # pass 2: draw at AA x
    except (TypeError, ValueError, AttributeError):
        fn(ImageDraw.Draw(im, "RGBA"), x, y, s, t, **opts)
        return
    layer = big.reduce(AA)
    im.paste(layer, (bx0, by0), layer)


class _BoxRecorder:
    """ImageDraw stand-in that draws nothing and records the bounding box of every shape (plus line widths / text)."""

    def __init__(self):
        self.box, self.pad = None, 0

    def _add(self, pts, extra=0):
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        b = (min(xs) - extra, min(ys) - extra, max(xs) + extra, max(ys) + extra)
        self.box = b if self.box is None else (min(self.box[0], b[0]), min(self.box[1], b[1]),
                                               max(self.box[2], b[2]), max(self.box[3], b[3]))

    @staticmethod
    def _pts(xy):
        if len(xy) and isinstance(xy[0], (tuple, list)):
            return [tuple(p) for p in xy]
        return [(xy[i], xy[i + 1]) for i in range(0, len(xy) - 1, 2)]

    def _shape(name):
        def f(self, xy, *a, **kw):
            pts = self._pts(xy)
            if name == "regular_polygon":  # ((cx, cy, r), n)
                cx, cy, r = xy[0] if isinstance(xy[0], (tuple, list)) else xy
                pts = [(cx - r, cy - r), (cx + r, cy + r)]
            if pts:
                self.pad = max(self.pad, (kw.get("width") or 1) + 2)
                self._add(pts)
        return f
    for _n in ("polygon", "rectangle", "rounded_rectangle", "ellipse", "line", "arc", "chord", "pieslice", "point", "regular_polygon"):
        locals()[_n] = _shape(_n)
    del _n

    def text(self, xy, text, *a, **kw):
        size = getattr(kw.get("font"), "size", 20) + (kw.get("stroke_width") or 0)
        self._add([xy], size * max(1, len(text)) * 0.7)

    def textlength(self, text, font=None, *a, **kw):
        return getattr(font, "size", 20) * len(text) * 0.6

    def __getattr__(self, n):
        raise AttributeError(n)


def _antialiased(fn):
    """Run a background/foreground function at AA x size, then scale down. Falls back to 1x if it cannot scale."""
    full = (LW, LH)
    big = (LW * AA, LH * AA)
    orig_new, orig_draw = Image.new, ImageDraw.Draw

    def new(mode, size, *a, **kw):
        return orig_new(mode, big if tuple(size) == full else size, *a, **kw)

    def draw(im, mode=None):
        d = orig_draw(im, mode)
        return _ScaledDraw(d, AA) if im.size == big else d
    Image.new, ImageDraw.Draw = new, draw
    try:
        im = fn()
    except Exception:
        im = None
    finally:
        Image.new, ImageDraw.Draw = orig_new, orig_draw
    if im is None or im.size != big:
        return fn()
    return im.resize(full, Image.LANCZOS)


@lru_cache(None)
def get_bg(name):
    if name.endswith(":blur"):
        return bg_blur(name[:-5])
    return _antialiased(_BG[name])


@lru_cache(32)
def get_bg_dof(name):
    return get_bg(name).filter(ImageFilter.BoxBlur(2.5))


@lru_cache(None)
def get_fg(name):
    return _antialiased(_FG[name])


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
    """Torch held on its side, lens towards aim (+1 right / -1 left): ribbed body, switch, chrome head, lit lens and
    a soft beam with a brighter core."""
    lw = max(2, int(4 * s))
    flick = 0.85 + 0.15 * math.sin(t * 23)
    hx = cx + aim * 54 * s
    d.polygon([(hx, cy - 34 * s), (cx + aim * 560 * s, cy - 280 * s), (cx + aim * 560 * s, cy + 140 * s), (hx, cy + 34 * s)], fill=(255, 240, 180, int(40 * flick)))
    d.polygon([(hx, cy - 18 * s), (cx + aim * 560 * s, cy - 150 * s), (cx + aim * 560 * s, cy + 40 * s), (hx, cy + 18 * s)], fill=(255, 246, 210, int(40 * flick)))
    x0, x1 = sorted((cx - aim * 60 * s, cx + aim * 30 * s))
    d.rounded_rectangle((x0, cy - 20 * s, x1, cy + 20 * s), int(10 * s), fill="#2b2d33", outline="#111", width=lw)  # body
    for k in range(5):
        gx = cx - aim * (48 - k * 10) * s
        d.line([(gx, cy - 16 * s), (gx, cy + 16 * s)], fill="#1a1b1f", width=max(1, int(3 * s)))  # grip ribs
    d.rounded_rectangle((cx - 8 * s, cy - 28 * s, cx + 8 * s, cy - 18 * s), int(3 * s), fill="#d33", outline="#111", width=1)  # switch
    h0, h1 = sorted((cx + aim * 26 * s, hx))
    d.polygon([(cx + aim * 26 * s, cy - 22 * s), (hx, cy - 34 * s), (hx, cy + 34 * s), (cx + aim * 26 * s, cy + 22 * s)], fill="#b8bec8", outline="#111", width=lw)  # chrome head
    d.ellipse((hx - 8 * s, cy - 32 * s, hx + 8 * s, cy + 32 * s), fill="#fff6c8", outline="#111", width=max(1, int(3 * s)))  # lens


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
    return V.fire_truck(d, cx, by, s, t, ext, ladder_to, ladder=fire_ladder)


def fire_ladder(d, cx, by, s, t, ext, ladder_to):
    """Extending ladder from the fire engine's turntable towards ladder_to (ext 0..1)."""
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
    """Boom barrier: base post with a counterweight and a lamp, striped boom that lifts with `up` (0 down .. 1 up),
    a STOP disc hanging at its tip."""
    lw = max(2, int(4 * s))
    d.rounded_rectangle((cx - 34 * s, by - 170 * s, cx + 34 * s, by), int(8 * s), fill="#f2c230", outline="#111", width=lw)  # housing
    for k in range(4):
        d.polygon([(cx - 34 * s, by - 150 * s + k * 40 * s), (cx + 34 * s, by - 170 * s + k * 40 * s), (cx + 34 * s, by - 150 * s + k * 40 * s), (cx - 34 * s, by - 130 * s + k * 40 * s)], fill="#111")
    d.ellipse((cx - 14 * s, by - 196 * s, cx + 14 * s, by - 168 * s), fill="#ff3b30" if up < 0.5 and int(t * 2) % 2 == 0 else "#5a1010", outline="#111", width=max(1, int(3 * s)))
    ang = -math.radians(80 * up)
    ca, sa = math.cos(ang), math.sin(ang)
    px, py = cx, by - 140 * s
    d.line([(px, py), (px - 70 * s * ca, py - 70 * s * sa)], fill="#333", width=int(26 * s))  # counterweight arm
    d.ellipse((px - 70 * s * ca - 22 * s, py - 70 * s * sa - 22 * s, px - 70 * s * ca + 22 * s, py - 70 * s * sa + 22 * s), fill="#444", outline="#111", width=lw)
    ex, ey = px + 520 * s * ca, py + 520 * s * sa
    d.line([(px, py), (ex, ey)], fill="#111", width=int(28 * s))
    d.line([(px, py), (ex, ey)], fill="#f5f5f5", width=int(20 * s))
    for k in range(0, 8, 2):
        a0, a1 = k / 8, (k + 1) / 8
        d.line([(px + (ex - px) * a0, py + (ey - py) * a0), (px + (ex - px) * a1, py + (ey - py) * a1)], fill="#d32f2f", width=int(20 * s))
    d.ellipse((px - 16 * s, py - 16 * s, px + 16 * s, py + 16 * s), fill="#888", outline="#111", width=max(1, int(3 * s)))  # pivot
    d.line([(ex, ey), (ex, ey + 40 * s)], fill="#333", width=max(1, int(3 * s)))
    d.ellipse((ex - 26 * s, ey + 36 * s, ex + 26 * s, ey + 88 * s), fill="#d32f2f", outline="white", width=max(2, int(4 * s)))
    d.text((ex, ey + 62 * s), "STOP", fill="white", anchor="mm", font=E.F("ariblk.ttf", max(8, int(14 * s))))


def stick(d, cx, cy, s, t):
    """A knotted wooden lathi/stick with bark lines and a darker grip."""
    x1, y1 = cx + 40 * s, cy - 220 * s
    d.line([(cx, cy), (x1, y1)], fill="#111", width=int(18 * s))
    d.line([(cx, cy), (x1, y1)], fill="#7a5533", width=int(12 * s))
    d.line([(cx + 3 * s, cy - 4 * s), (x1 + 2 * s, y1 + 6 * s)], fill="#9a7048", width=max(1, int(3 * s)))  # light edge
    for k in (0.3, 0.62):
        kx, ky = cx + (x1 - cx) * k, cy + (y1 - cy) * k
        d.ellipse((kx - 8 * s, ky - 6 * s, kx + 8 * s, ky + 6 * s), fill="#5a3d22", outline="#111", width=1)  # knots
    d.line([(cx + (x1 - cx) * 0.82, cy + (y1 - cy) * 0.82), (x1, y1)], fill="#3e2a18", width=int(14 * s))  # grip


def bottle(d, cx, cy, s, t):
    """Plastic water bottle: shaped shoulders, waist grip, label band, water line, ribbed cap, glint."""
    lw = max(2, int(4 * s))
    body = [(cx - 12 * s, cy - 76 * s), (cx + 12 * s, cy - 76 * s), (cx + 24 * s, cy - 50 * s), (cx + 24 * s, cy - 6 * s),
            (cx + 19 * s, cy + 6 * s), (cx + 24 * s, cy + 18 * s), (cx + 24 * s, cy + 56 * s), (cx + 18 * s, cy + 64 * s),
            (cx - 18 * s, cy + 64 * s), (cx - 24 * s, cy + 56 * s), (cx - 24 * s, cy + 18 * s), (cx - 19 * s, cy + 6 * s),
            (cx - 24 * s, cy - 6 * s), (cx - 24 * s, cy - 50 * s)]
    d.polygon(body, fill=(190, 225, 245, 150), outline="#111", width=lw)
    d.polygon([(cx - 23 * s, cy - 20 * s), (cx + 23 * s, cy - 20 * s), (cx + 23 * s, cy + 56 * s), (cx + 18 * s, cy + 63 * s), (cx - 18 * s, cy + 63 * s), (cx - 23 * s, cy + 56 * s)], fill=(90, 160, 220, 150))  # water
    d.rectangle((cx - 24 * s, cy + 22 * s, cx + 24 * s, cy + 44 * s), fill="#e8f1fb", outline="#111", width=max(1, int(2 * s)))  # label
    d.rectangle((cx - 24 * s, cy + 29 * s, cx + 24 * s, cy + 37 * s), fill="#1f6fd1")
    d.line([(cx - 14 * s, cy - 44 * s), (cx - 14 * s, cy - 10 * s)], fill=(255, 255, 255, 170), width=max(2, int(4 * s)))  # glint
    d.rounded_rectangle((cx - 12 * s, cy - 92 * s, cx + 12 * s, cy - 74 * s), int(3 * s), fill="#1f6fd1", outline="#111", width=max(1, int(3 * s)))
    for k in range(4):
        gx = cx - 8 * s + k * 5.5 * s
        d.line([(gx, cy - 90 * s), (gx, cy - 76 * s)], fill="#164f99", width=1)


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
    """Clay/iron angithi (coal brazier): tapered bowl on three short feet, metal band, air holes, glowing coals with
    hot cores, faint fumes (the danger in a closed room)."""
    lw = max(2, int(4 * s))
    for fx in (-50, 0, 50):
        d.rectangle((cx + fx * s - 8 * s, by - 16 * s, cx + fx * s + 8 * s, by), fill="#2a221c", outline="#111", width=max(1, int(2 * s)))
    d.polygon([(cx - 90 * s, by - 120 * s), (cx + 90 * s, by - 120 * s), (cx + 60 * s, by - 14 * s), (cx - 60 * s, by - 14 * s)], fill="#6b4f3a", outline="#111", width=lw)
    d.polygon([(cx + 40 * s, by - 118 * s), (cx + 88 * s, by - 118 * s), (cx + 58 * s, by - 16 * s), (cx + 26 * s, by - 16 * s)], fill=(0, 0, 0, 50))
    d.rectangle((cx - 80 * s, by - 80 * s, cx + 80 * s, by - 68 * s), fill="#3e3a38")  # iron band
    for k in range(-2, 3):
        d.ellipse((cx + k * 26 * s - 7 * s, by - 50 * s, cx + k * 26 * s + 7 * s, by - 36 * s), fill="#2a1a10" if not lit else (200, 80, 20))  # air holes
    d.rounded_rectangle((cx - 102 * s, by - 142 * s, cx + 102 * s, by - 114 * s), int(8 * s), fill="#3b3028", outline="#111", width=lw)  # rim
    if lit:
        for k in range(8):
            x = cx - 78 * s + k * 22 * s
            yk = by - 150 * s - (k % 2) * 8 * s
            g = 0.5 + 0.5 * math.sin(t * 3 + k * 1.7)
            d.ellipse((x - 16 * s, yk - 14 * s, x + 16 * s, yk + 14 * s), fill=(int(150 + 80 * g), int(50 + 30 * g), 20), outline="#2a1a10", width=max(1, int(2 * s)))
            d.ellipse((x - 6 * s, yk - 5 * s, x + 6 * s, yk + 5 * s), fill=(255, int(170 + 60 * g), 80))  # hot core
        for k in range(3):  # faint, nearly invisible fumes
            yy = by - 180 * s - ((t * 40 + k * 70) % 220) * s
            d.ellipse((cx - 50 * s + k * 30 * s, yy - 30 * s, cx + 10 * s + k * 30 * s, yy + 30 * s), fill=(210, 210, 210, 40))
    else:
        for k in range(8):
            x = cx - 78 * s + k * 22 * s
            d.ellipse((x - 16 * s, by - 160 * s, x + 16 * s, by - 132 * s), fill="#3a3533", outline="#1c1a19", width=max(1, int(2 * s)))  # dead ash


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
    """Bucket of water with an immersion rod hanging in it; its black wire runs to the wall socket."""
    _pail(d, cx, by, s, "#2f7fd1")
    d.rounded_rectangle((cx + 4 * s, by - 236 * s, cx + 36 * s, by - 214 * s), int(5 * s), fill="#555", outline="#111", width=2)  # coil top under water
    d.line([(cx + 20 * s, by - 230 * s), (cx + 20 * s, by - 330 * s)], fill="#444", width=max(3, int(10 * s)))  # rod stem
    d.rounded_rectangle((cx + 6 * s, by - 350 * s, cx + 34 * s, by - 318 * s), int(6 * s), fill="#1b1b1b", outline="#000", width=2)  # handle
    d.ellipse((cx + 14 * s, by - 344 * s, cx + 26 * s, by - 334 * s), fill="#ff3b30" if on else "#401010")  # power lamp
    d.line([(cx + 20 * s, by - 350 * s), (cx + 120 * s, by - 420 * s), (1515, 365)], fill="#111", width=max(2, int(5 * s)), joint="curve")
    if on:
        for k in range(5):  # bubbles and a little steam
            yy = by - 214 * s - ((t * 60 + k * 9) % 28) * s
            d.ellipse((cx - 40 * s + k * 22 * s, yy - 5 * s, cx - 30 * s + k * 22 * s, yy + 5 * s), fill=(220, 240, 255, 200))
        for k in range(2):
            yy = by - 260 * s - ((t * 30 + k * 40) % 80) * s
            d.ellipse((cx - 60 * s + k * 50 * s, yy - 18 * s, cx - 20 * s + k * 50 * s, yy + 18 * s), fill=(230, 230, 230, 35))


def puppy(d, cx, by, s, t, angry=False, flip=False):
    """Street puppy (cx, by = feet): rounded body with a pale belly, four jointed legs with paws, collar-less neck,
    floppy ears, muzzle, eye shine, wagging curled tail. angry=True: ears back, bared teeth, raised hackles."""
    sx = -1 if flip else 1
    X = lambda u: cx + sx * u * s
    lw = max(2, int(4 * s))
    fur, dark, belly = "#b8864b", "#7a5530", "#e3c69a"
    wag = 14 * math.sin(t * 14)
    d.line([(X(-62), by - 96 * s), (X(-92), by - 128 * s + wag * s), (X(-80), by - 150 * s + wag * s)], fill=dark, width=max(3, int(12 * s)), joint="curve")  # tail
    for lx, ph in ((-48, 0), (-24, math.pi), (34, math.pi), (56, 0)):  # legs: thigh + paw
        far = lx in (-24, 34)
        col = _mix(fur, "#000000", 0.18) if far else fur
        d.rounded_rectangle((X(lx) - 9 * s, by - 70 * s, X(lx) + 9 * s, by - 6 * s), int(8 * s), fill=col, outline="#111", width=lw)
        d.ellipse((X(lx) - 13 * s + sx * 4 * s, by - 14 * s, X(lx) + 13 * s + sx * 4 * s, by + 2 * s), fill=col, outline="#111", width=lw)
    d.ellipse((X(-75) if sx > 0 else X(75), by - 120 * s, X(75) if sx > 0 else X(-75), by - 52 * s), fill=fur, outline="#111", width=lw)  # body
    d.chord((min(X(-50), X(50)), by - 96 * s, max(X(-50), X(50)), by - 56 * s), 20, 160, fill=belly)  # belly
    if angry:
        for k in range(5):  # raised hackles along the back
            hx0 = X(-30 + k * 16)
            d.polygon([(hx0 - 6 * s, by - 116 * s), (hx0, by - 132 * s), (hx0 + 6 * s, by - 116 * s)], fill=dark)
    hx, hy = X(78), by - 128 * s
    d.ellipse((hx - 42 * s, hy - 40 * s, hx + 42 * s, hy + 36 * s), fill="#c9975a", outline="#111", width=lw)  # head
    d.ellipse((hx + sx * 22 * s - 26 * s, hy + 2 * s, hx + sx * 22 * s + 26 * s, hy + 34 * s), fill=belly, outline="#111", width=lw)  # muzzle
    d.ellipse((hx + sx * 40 * s - 9 * s, hy + 4 * s, hx + sx * 40 * s + 9 * s, hy + 18 * s), fill="#111")  # nose
    ear_y = -6 if angry else 0
    for ex in (-26, 22):  # floppy ears (pinned back when angry)
        e = hx + sx * ex * s
        d.polygon([(e - 14 * s, hy - 28 * s), (e + 14 * s, hy - 32 * s), (e + sx * (-18 if angry else 6) * s, hy + (ear_y + 10) * s)], fill=dark, outline="#111", width=max(1, int(3 * s)))
    ex, ey = hx + sx * 10 * s, hy - 10 * s
    d.ellipse((ex - 8 * s, ey - 8 * s, ex + 8 * s, ey + 8 * s), fill="#111")
    d.ellipse((ex - 3 * s, ey - 6 * s, ex + 2 * s, ey - 1 * s), fill="white")  # eye shine
    if angry:
        d.line([(ex - 12 * s, ey - 16 * s), (ex + sx * 10 * s, ey - 8 * s)], fill="#111", width=max(2, int(4 * s)))  # brow
        d.rectangle((min(hx + sx * 8 * s, hx + sx * 42 * s), hy + 22 * s, max(hx + sx * 8 * s, hx + sx * 42 * s), hy + 30 * s), fill="white", outline="#111", width=max(1, int(2 * s)))
    else:
        d.arc((hx + sx * 14 * s - 12 * s, hy + 14 * s, hx + sx * 14 * s + 12 * s, hy + 30 * s), 20, 160, fill="#111", width=max(1, int(3 * s)))
        d.ellipse((hx + sx * 18 * s - 6 * s, hy + 26 * s, hx + sx * 18 * s + 6 * s, hy + 38 * s), fill="#e06a7a")  # tongue


def kite(d, cx, cy, s, t, x1=None, y1=None, colour="#e04848"):
    """Paper patang: diamond with a contrasting half, bamboo spine and bow, small tail tuft, string with a sag."""
    wob = 8 * s * math.sin(t * 3)
    tilt = 6 * s * math.sin(t * 2.1)
    T, R, B, L_ = (cx + tilt, cy - 56 * s + wob), (cx + 46 * s, cy + wob), (cx - tilt, cy + 56 * s + wob), (cx - 46 * s, cy + wob)
    if x1 is not None:
        mx, my = (cx + x1) / 2, (cy + y1) / 2 + 60 * s
        d.line([(cx, cy + 10 * s + wob), (mx, my), (x1, y1)], fill="#f5f5f5", width=max(1, int(2 * s)), joint="curve")
    d.polygon([T, R, B, L_], fill=colour, outline="#111", width=max(2, int(3 * s)))
    d.polygon([T, R, (cx, cy + wob)], fill=_mix(colour, "#ffffff", 0.45))  # contrasting quarter
    d.polygon([B, L_, (cx, cy + wob)], fill=_mix(colour, "#000000", 0.2))
    d.line([T, B], fill="#7a5a2a", width=max(2, int(4 * s)))  # spine
    d.arc((cx - 48 * s, cy - 30 * s + wob, cx + 48 * s, cy + 30 * s + wob), 180, 360, fill="#7a5a2a", width=max(2, int(3 * s)))  # bow
    tx, ty = B
    d.polygon([(tx, ty), (tx - 16 * s, ty + 26 * s), (tx + 16 * s, ty + 26 * s)], fill=colour, outline="#111", width=max(1, int(2 * s)))
    for k in range(3):  # tail ribbons
        d.line([(tx, ty + 24 * s), (tx + (k - 1) * 14 * s + 6 * s * math.sin(t * 6 + k), ty + 60 * s)], fill=_mix(colour, "#ffffff", 0.3), width=max(1, int(3 * s)))


def iron_rod(d, cx, cy, s, t, sparks=False):
    """Metal iron rod with dark outline, metallic sheen, red grip wrap and curved hook tip (for kite-on-wire danger)."""
    x0, y0 = cx, cy
    x1, y1 = cx + 75 * s, cy - 410 * s
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy) or 1
    ux, uy = dx / ln, dy / ln
    nx, ny = -uy, ux  # perpendicular for metallic edge highlight
    w = max(5, int(18 * s))
    d.line([(x0, y0), (x1, y1)], fill="#14161a", width=w + max(4, int(6 * s)))  # outline
    d.line([(x0, y0), (x1, y1)], fill="#7b8390", width=w)  # steel body
    d.line([(x0 + nx * 3 * s, y0 + ny * 3 * s), (x1 + nx * 3 * s, y1 + ny * 3 * s)],
           fill="#dce3ee", width=max(2, int(4 * s)))  # specular edge
    # curved steel hook at top tip
    hx, hy = x1, y1
    hook = [(hx, hy), (hx + 22 * s, hy - 26 * s), (hx + 46 * s, hy - 14 * s), (hx + 42 * s, hy + 14 * s)]
    d.line(hook, fill="#14161a", width=max(4, int(14 * s)), joint="curve")
    d.line(hook, fill="#8e96a4", width=max(3, int(9 * s)), joint="curve")
    # red grip tape near the hand
    gx0, gy0 = x0 + ux * 15 * s, y0 + uy * 15 * s
    gx1, gy1 = x0 + ux * 115 * s, y0 + uy * 115 * s
    d.line([(gx0, gy0), (gx1, gy1)], fill="#b82924", width=w + max(2, int(4 * s)))
    for k in range(4):
        p = 0.2 + k * 0.2
        px, py = gx0 + (gx1 - gx0) * p, gy0 + (gy1 - gy0) * p
        d.line([(px - nx * 8 * s, py - ny * 8 * s), (px + nx * 8 * s, py + ny * 8 * s)],
               fill="#6e1612", width=max(1, int(3 * s)))
    if sparks and int(t * 9) % 2 == 0:
        rnd = random.Random(int(t * 9))
        for _ in range(6):
            a = rnd.uniform(0, 2 * math.pi)
            r = rnd.uniform(18, 58) * s
            d.line([(hx + 24 * s, hy - 16 * s), (hx + 24 * s + r * math.cos(a), hy - 16 * s + r * math.sin(a))],
                   fill=(210, 238, 255, 240), width=max(2, int(4 * s)))
        d.ellipse((hx - 12 * s, hy - 50 * s, hx + 60 * s, hy + 20 * s), fill=(160, 215, 255, 90))


def tap_water(d, cx, cy, s, t):
    """Animated running tap water stream + soap bubbles (for 15-min hand/wound wash scenes)."""
    h = 280 * s
    pts = [(cx + math.sin(t * 14 + k * 0.7) * 5 * s, cy + h * k / 12) for k in range(13)]
    d.line(pts, fill=(115, 200, 245, 195), width=max(4, int(18 * s)), joint="curve")
    d.line(pts, fill=(225, 248, 255, 210), width=max(2, int(7 * s)), joint="curve")
    for k in range(8):  # splashing droplets + soap foam bubbles
        ph = (t * 1.4 + k * 0.21) % 1.0
        bx = cx + math.sin(k * 2.3 + t * 2) * (24 + ph * 46) * s
        by = cy + 160 * s - ph * 95 * s
        r = (8 + (k % 3) * 5) * s * (1 - 0.3 * ph)
        a = int(200 * (1 - ph))
        d.ellipse((bx - r, by - r, bx + r, by + r), fill=(240, 250, 255, a), outline=(140, 210, 245, a), width=max(1, int(2 * s)))


def manjha_line(d, cx, cy, s, t, cut=True):
    """Glinting taut glass-coated kite string (manjha) across the frame at (cx, cy)."""
    x0, y0 = cx - 640 * s, cy - 115 * s
    x1, y1 = cx + 640 * s, cy + 85 * s
    d.line([(x0, y0), (x1, y1)], fill=(235, 242, 255, 190), width=max(2, int(4 * s)))
    d.line([(x0, y0 + 2 * s), (x1, y1 + 2 * s)], fill=(40, 45, 60, 120), width=max(1, int(2 * s)))
    for k in range(7):  # glass-coating glints sparkling along the thread
        u = ((k / 7.0) + t * 0.15) % 1.0
        gx, gy = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        r = (5 + 4 * abs(math.sin(t * 9 + k))) * s
        d.line([(gx - r, gy), (gx + r, gy)], fill=(255, 255, 255, 230), width=max(1, int(2 * s)))
        d.line([(gx, gy - r), (gx, gy + r)], fill=(255, 255, 255, 230), width=max(1, int(2 * s)))
    if cut:  # subtle crimson flash right at the neck contact point
        p = 0.7 + 0.3 * math.sin(t * 10)
        d.ellipse((cx - 16 * s, cy - 10 * s, cx + 16 * s, cy + 12 * s), fill=(220, 28, 28, int(210 * p)))


def stool(d, cx, by, s, t, colour="#2f7cf6"):
    """Plastic patla stool, by = floor line: thick seat with a hand-hole, splayed legs with a cross brace, highlight."""
    w, h = 120 * s, 130 * s
    lw = max(2, int(4 * s))
    dk = _mix(colour, "#000000", 0.3)
    for dx in (-w * .3, w * .3):  # back legs, darker
        d.polygon([(cx + dx - 8 * s, by - h + 18 * s), (cx + dx + 8 * s, by - h + 18 * s), (cx + dx * 1.2 + 7 * s, by - 10 * s), (cx + dx * 1.2 - 7 * s, by - 10 * s)], fill=dk, outline="#111", width=max(1, lw - 1))
    d.line([(cx - w * .48, by - 44 * s), (cx + w * .48, by - 44 * s)], fill=dk, width=max(3, int(10 * s)))  # brace
    for dx in (-w * .45, w * .45):  # front legs
        d.polygon([(cx + dx - 11 * s, by - h + 18 * s), (cx + dx + 11 * s, by - h + 18 * s), (cx + dx * 1.15 + 10 * s, by), (cx + dx * 1.15 - 10 * s, by)], fill=colour, outline="#111", width=lw)
    d.polygon([(cx - w * .58, by - h - 6 * s), (cx + w * .58, by - h - 6 * s), (cx + w * .52, by - h + 20 * s), (cx - w * .52, by - h + 20 * s)], fill=colour, outline="#111", width=lw)
    d.line([(cx - w * .5, by - h - 2 * s), (cx + w * .5, by - h - 2 * s)], fill=(255, 255, 255, 90), width=max(2, int(4 * s)))
    d.rounded_rectangle((cx - 18 * s, by - h + 2 * s, cx + 18 * s, by - h + 12 * s), int(4 * s), fill=dk)  # hand-hole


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
    dd = ImageDraw.Draw(im, "RGBA")
    _room_light(dd, 760, night=night, lamp=(1400, 300, 280) if night else None)
    _window_dress(dd, (150, 120, 560, 460), curtain="#d9a441")
    for k in range(3):  # cabinet doors with handles on the left part
        x = 1020 + k * 145
        dd.rectangle((x, 640, x + 130, 880), outline=(0, 0, 0, 80), width=5)
        dd.rounded_rectangle((x + 100, 740, x + 112, 790), 4, fill="#c9c2b5", outline="#111", width=2)
    dd.line((1000, 566, LW, 566), fill=(255, 255, 255, 50), width=4)  # granite edge shine
    dd.rounded_rectangle((1040, 380, 1180, 440), 8, fill="#7a5233", outline="#111", width=4)  # spice shelf
    for k, c in enumerate(("#d84315", "#f9a825", "#6d4c41", "#2e7d32")):
        dd.rounded_rectangle((1050 + k * 32, 340, 1076 + k * 32, 380), 6, fill="#ececec", outline="#333", width=2)
        dd.rectangle((1052 + k * 32, 356, 1074 + k * 32, 378), fill=c)
    dd.rounded_rectangle((1250, 440, 1330, 520), 10, fill="#9e9e9e", outline="#111", width=4)  # steel pressure cooker
    dd.rectangle((1280, 420, 1300, 440), fill="#333")
    dd.line((1330, 470, 1390, 470), fill="#222", width=8)
    for k in range(4):  # ladle hooks + utensils
        hx = 1720 + k * 40
        dd.line((hx, 300, hx, 420), fill="#9e9e9e", width=6)
        dd.ellipse((hx - 14, 410, hx + 14, 440), fill="#b0b0b0", outline="#555", width=2)
    dd.rectangle((1700, 290, 1880, 300), fill="#6d5a40")
    dd.rounded_rectangle((640, 700, 760, 760), 10, fill="#3b6ea5", outline="#111", width=4)  # water can on floor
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
    """A brown snake (Russell's viper-like chain pattern) gliding along the ground; head at (cx, by), body trailing to
    the right. Tapered body built from its spine, darker blotches with pale edges, light belly line, a top highlight,
    shaped head with eye, nostril and a flicking forked tongue. gone=True: only the tail slipping away to the right."""
    n = 34
    seg = 14 * s
    off = 300 * s if gone else 0
    first = n - 10 if gone else 0  # gone: only the last 10 segments, starting at cx + off
    spine = [(cx + off + (i - first) * seg, by - 16 * s * math.sin(i * 0.42 - t * 4) * min(1.0, i / 6)) for i in range(first, n)]

    def width(i):
        k = (i + (n - 10 if gone else 0)) / (n - 1)
        return max(1.5, (13 - 11 * k ** 1.6) * s) if k > 0.06 else 10 * s

    top, bot = [], []
    for i, (x, y) in enumerate(spine):
        x0, y0 = spine[max(0, i - 1)]
        x1, y1 = spine[min(len(spine) - 1, i + 1)]
        dx, dy = x1 - x0, y1 - y0
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        w = width(i)
        top.append((x + nx * w, y + ny * w))
        bot.append((x - nx * w, y - ny * w))
    body = top + bot[::-1]
    d.polygon(body, fill="#8a6535", outline="#1d140a", width=max(2, int(3 * s)))
    d.line(top, fill="#d9c08a", width=max(2, int(4 * s)))  # pale belly edge (the +normal side faces down)
    for i in range(2, len(spine) - 2, 3):  # chain of dark blotches with pale rims
        x, y = spine[i]
        w = width(i) * 0.8
        d.ellipse((x - w * 1.2, y - w, x + w * 1.2, y + w), fill="#d9c08a")
        d.ellipse((x - w, y - w * 0.8, x + w, y + w * 0.8), fill="#3a2612")
    d.line(bot, fill=(255, 235, 190, 70), width=max(1, int(2 * s)))  # back highlight
    if gone:
        return
    hx, hy = spine[0]
    hx -= 10 * s
    head = [(hx - 26 * s, hy), (hx - 14 * s, hy - 13 * s), (hx + 8 * s, hy - 14 * s), (hx + 18 * s, hy - 7 * s),
            (hx + 18 * s, hy + 7 * s), (hx + 8 * s, hy + 13 * s), (hx - 14 * s, hy + 11 * s)]
    d.polygon(head, fill="#7a5a2e", outline="#1d140a", width=max(2, int(3 * s)))
    d.polygon([(hx - 8 * s, hy - 10 * s), (hx + 10 * s, hy - 11 * s), (hx + 2 * s, hy - 2 * s)], fill="#3a2612")  # head mark
    d.ellipse((hx - 14 * s, hy - 9 * s, hx - 6 * s, hy - 1 * s), fill="#e8c34a", outline="#111", width=1)  # eye
    d.line([(hx - 10 * s, hy - 8 * s), (hx - 10 * s, hy - 2 * s)], fill="#111", width=max(1, int(2 * s)))  # slit pupil
    d.ellipse((hx - 24 * s, hy - 3 * s, hx - 21 * s, hy), fill="#111")  # nostril
    if math.sin(t * 9) > 0:  # tongue flicks in and out
        tx = hx - 26 * s
        d.line([(tx, hy + 2 * s), (tx - 16 * s, hy + 3 * s)], fill="#d22", width=max(2, int(3 * s)))
        d.line([(tx - 16 * s, hy + 3 * s), (tx - 24 * s, hy - 2 * s)], fill="#d22", width=max(1, int(2 * s)))
        d.line([(tx - 16 * s, hy + 3 * s), (tx - 24 * s, hy + 8 * s)], fill="#d22", width=max(1, int(2 * s)))


def _pail(d, cx, by, s, colour, water=True):
    """Plastic bucket body shared by balti and bucket_rod: tapered shell with ribs and a side highlight, thick rim,
    water surface with a ripple ring, handle on lugs. Top of rim at by - 240*s."""
    lw = max(2, int(5 * s))
    d.polygon([(cx - 110 * s, by - 220 * s), (cx + 110 * s, by - 220 * s), (cx + 85 * s, by), (cx - 85 * s, by)], fill=colour, outline="#111", width=lw)
    d.polygon([(cx - 100 * s, by - 214 * s), (cx - 70 * s, by - 214 * s), (cx - 52 * s, by - 8 * s), (cx - 78 * s, by - 8 * s)], fill=(255, 255, 255, 50))
    d.polygon([(cx + 60 * s, by - 214 * s), (cx + 104 * s, by - 214 * s), (cx + 80 * s, by - 8 * s), (cx + 46 * s, by - 8 * s)], fill=(0, 0, 0, 45))
    for yy in (by - 170 * s, by - 60 * s):  # moulded ribs (width follows the taper: 110 at the top, 85 at the base)
        w = 85 + 25 * (by - yy) / (220 * s)
        d.line([(cx - w * s + 4 * s, yy), (cx + w * s - 4 * s, yy)], fill=(0, 0, 0, 70), width=max(2, int(4 * s)))
    d.ellipse((cx - 116 * s, by - 248 * s, cx + 116 * s, by - 200 * s), fill=colour, outline="#111", width=lw)  # rim
    d.ellipse((cx - 100 * s, by - 240 * s, cx + 100 * s, by - 208 * s), fill="#6fb6e8" if water else "#1b2a3a", outline=(0, 0, 0, 120), width=max(1, int(3 * s)))
    if water:
        d.ellipse((cx - 50 * s, by - 230 * s, cx + 30 * s, by - 216 * s), outline=(255, 255, 255, 120), width=max(1, int(3 * s)))
    for sx in (-1, 1):
        d.ellipse((cx + sx * 112 * s - 10 * s, by - 232 * s, cx + sx * 112 * s + 10 * s, by - 212 * s), fill=_mix(colour, "#000000", 0.3), outline="#111", width=max(1, int(3 * s)))
    d.arc((cx - 112 * s, by - 300 * s, cx + 112 * s, by - 170 * s), 200, 340, fill="#222", width=max(3, int(8 * s)))
    d.rounded_rectangle((cx - 30 * s, by - 306 * s, cx + 30 * s, by - 290 * s), int(6 * s), fill="#222")  # grip


def balti(d, cx, by, s, t, splash=False, colour="#2f7fd1"):
    """A plastic bucket full to the brim with water; splash=True throws a few drops up."""
    _pail(d, cx, by, s, colour)
    if splash:
        for k in range(6):
            ph = (t * 1.5 + k / 6) % 1.0
            x = cx + (k - 2.5) * 40 * s
            y = by - 240 * s - 120 * s * math.sin(ph * math.pi)
            d.ellipse((x - 9 * s, y - 12 * s, x + 9 * s, y + 12 * s), fill=(150, 205, 245, 220), outline=(40, 90, 140, 160))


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


LPROPS = {"car": V.car, "car_old": car_side, "torch": torch, "gps": gps_phone, "rope": lambda d, x, y, s, t, **o: rope(d, x, y, o["x1"], o["y1"], s, t),
          "flames": flames, "truck": fire_truck, "dupatta": dupatta, "phonelight": phone_light,
          "towels": lambda d, x, y, s, t, **o: towels(d, x, y, s, t, o["x1"]),
          "glare": glare, "barrier": barrier, "stick": stick, "bottle": bottle, "peephole": peephole_ring, "balloons": balloons, "angithi": angithi, "lorry": V.lorry, "bucket": bucket_rod, "puppy": puppy, "kite": kite, "iron_rod": iron_rod,
          "stool": stool, "shuttle": shuttle, "pills": pills, "earbuds": earbuds, "heater": heater, "gas_smell": gas_smell, "snake": snake, "balti": balti, "auto": V.auto, "dinner_table": dinner_table, "khamba": khamba,
          "table_open": table_open, "lamp_swing": lamp_swing, "cracks": cracks, "debris": debris, "pillow": pillow,
          "tap_water": tap_water, "manjha_line": manjha_line}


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


_OUTDOOR_PARALLAX = ("road", "street", "highway", "expressway", "village", "river", "mela", "rooftop",
                     "balcony", "underpass", "building", "chowki", "khet", "a-gali", "a-maidan",
                     "b-diwali", "c-crossing", "c-lane", "d-chauraha", "d-khet", "d-school",
                     "e-picnic", "e-sports", "f-junction", "f-temple", "f-waterfall", "g-chhat",
                     "g-shaadi", "g-station", "h-aangan", "h-colony", "h-market", "h-school",
                     "j-goa", "j-highway", "j-platform", "j-ramgarh")
_PARALLAX_FG = {"rail-near", "balcony-rail", "bushes"}


def _rim_light_25d(small, rim_rgb):
    """Add a subtle 2.5D top-left directional rim highlight on an RGBA actor layer."""
    arr = np.asarray(small, np.uint8).copy()
    a = arr[:, :, 3].astype(np.int16)
    shifted = np.zeros_like(a)
    shifted[3:, 3:] = a[:-3, :-3]
    edge = np.clip(a - shifted, 0, 255).astype(np.float32) * (0.28 / 255.0)
    for c in range(3):
        arr[:, :, c] = np.clip(arr[:, :, c].astype(np.float32) * (1.0 - edge) + rim_rgb[c] * edge, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def _paste_actor_25d(im, small, ix, iy, x, y, s, opts, rim_rgb):
    """Composite an actor with 2.5D ground contact shadow, soft separation drop shadow, and subtle rim highlight."""
    if not opts.get("rot") and opts.get("sit") is not True:
        gy = y + (E.SIT_DROP + 800 if opts.get("sit") == "floor" else E.FOOT_Y) * s
        if gy <= LH + 40:  # feet/base are inside (or right at) the frame: plant a ground contact shadow
            sd = ImageDraw.Draw(im, "RGBA")
            w1, h1 = 190 * s, 28 * s
            w2, h2 = 125 * s, 16 * s
            sd.ellipse((x - w1, gy - h1 * 0.55, x + w1, gy + h1 * 0.65), fill=(8, 10, 18, 46))
            sd.ellipse((x - w2, gy - h2 * 0.55, x + w2, gy + h2 * 0.65), fill=(8, 10, 18, 72))
    # soft depth drop-shadow behind the actor so characters pop off backgrounds in 2.5D
    if not opts.get("back"):
        dx, dy = max(4, int(10 * s)), max(3, int(6 * s))
        a_sh = small.getchannel("A").filter(ImageFilter.BoxBlur(max(2, int(4 * s)))).point(lambda v: (v * 52) >> 8)
        sh_im = Image.new("RGBA", small.size, (8, 12, 22, 255))
        sh_im.putalpha(a_sh)
        im.paste(sh_im, (ix + dx, iy + dy), sh_im)
        small = _rim_light_25d(small, rim_rgb)
    im.paste(small, (ix, iy), small)


def _draw_actor_item(im, item, sc, t, seated, rim_rgb):
    _, style, x, y, s, mood, look, *rest = item
    opts = rest[0] if rest else {}
    if seated and "sit" not in opts:
        opts = dict(opts, sit=True)
    mx, my = moved(opts, sc, t)
    x, y = x + mx, y + my
    if opts.get("jerk"):  # seizure / shiver: fast jolts of the whole body, amplitude in frame pixels (as in engine.py)
        k = 6.0 if opts["jerk"] is True else float(opts["jerk"])
        x += k * math.sin(t * 43) * (0.6 + 0.4 * math.sin(t * 7))
        y += k * math.cos(t * 37)
        if opts.get("rot"):
            opts = dict(opts, rot=opts["rot"] + k * 0.4 * math.sin(t * 31))
    # subtle forward walk tilt when moving horizontally with walk=True
    walk_lean = 0.0
    if opts.get("walk") and not opts.get("rot") and opts.get("move"):
        mv = opts["move"]
        if abs(mv[0]) > 20:
            walk_lean = (-3.5 if mv[0] > 0 else 3.5) * (0.65 + 0.35 * math.sin(t * 9))
    talk = E.talking(sc, t, E.STYLES[style]["voice"])
    # drawn at AA x on a layer fitted to the body and shrunk with a box filter: smooth outlines, low cost
    if opts.get("rot"):  # lying / tilted: a square around the face centre big enough for the feet at FOOT_Y
        w_ = h_ = int(2 * (E.FOOT_Y + 80) * s)
        ox, oy = w_ / 2, h_ / 2
    else:
        drop = E.SIT_DROP if opts.get("sit") == "floor" else 0  # floor-sitters are drawn lower
        w_, h_ = int(780 * s), int((1180 + drop) * s)
        ox, oy = 390 * s, 250 * s
    ix, iy = int(x - ox), int(y - oy)
    layer = Image.new("RGBA", (w_ * AA, h_ * AA), (0, 0, 0, 0))
    E.person(ImageDraw.Draw(layer), style, (x - ix) * AA, (y - iy) * AA, s * AA, t, talk, look, mood, opts)
    rot_deg = opts.get("rot") or walk_lean
    if rot_deg:
        layer = layer.rotate(rot_deg, resample=Image.BICUBIC, center=((x - ix) * AA, (y - iy) * AA))
    small = layer.reduce(AA)
    _paste_actor_25d(im, small, ix, iy, x, y, s, opts, rim_rgb)


def _rim_for_scene(sc, bg_name):
    """Pick a subtle 2.5D rim light colour that matches the scene's lighting mood."""
    if sc.get("red") or (bg_name and any(w in bg_name for w in ("fire", "aag", "balcony"))):
        return (255, 195, 140)
    if sc.get("tint") and sc["tint"][2] > sc["tint"][0] + 20:
        return (180, 215, 255)
    if bg_name and any(w in bg_name for w in ("night", "dark", "midnight", "quake", "winter", "raat")):
        return (195, 220, 255)
    return (255, 248, 225)


def draw_world(sc, t):
    im = None
    seated = False
    bg_name = ""
    fogged = not sc.get("fog")
    for item in sc["layers"]:
        kind = item[0]
        if not fogged and (kind in ("fg", "actor", "glow") or (sc["fog"] == "windows" and kind != "bg")):
            im, fogged = apply_fog(im, sc["fog"]), True
        if kind == "bg":
            bg_name = item[1]
            im = get_bg(bg_name).copy()
            seated = bg_name.startswith("cabin")  # inside a car everyone sits: no legs
        elif kind == "fg":
            im.paste(get_fg(item[1]), (0, 0), get_fg(item[1]))
        elif kind == "actor":
            _draw_actor_item(im, item, sc, t, seated, _rim_for_scene(sc, bg_name))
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
            draw_prop(im, name, x + mx, y + my, s, t, opts)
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


def draw_world_25d(sc, t, z, fx, fy, sx, sy):
    """2.5D multi-plane camera compositor: far background zooms slower (parallax) with subtle DoF on close-ups,
    midground actors/props move at 1x, and foreground rails/bushes/OTS move faster (1.28x)."""
    layers = sc["layers"]
    bg_item = next((l for l in layers if l[0] == "bg"), None)
    bg_name = bg_item[1] if bg_item else ""
    # Cabin interiors & fogged scenes stay on the unified plane so seats/belts and fog z-order never drift
    if not bg_item or bg_name.startswith("cabin") or sc.get("fog") or any(l[0] == "water" for l in layers):
        world = draw_world(sc, t)
        im = camera(world, z, fx, fy, sx, sy)
        if sc.get("ots"):
            ots_im = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
            ots_layer(ots_im, sc["ots"][0], sc["ots"][1], t, *(sc["ots"][2:3] or ["worried"]))
            zf = 1.0 + (z - 1.0) * 1.28
            ots_cam = camera(ots_im, zf, fx, fy, sx * 1.25, sy * 1.25)
            im.paste(ots_cam, (0, 0), ots_cam)
        return im
    outdoor = bg_name.split(":")[0].startswith(_OUTDOOR_PARALLAX)
    z_bg = 1.0 + (z - 1.0) * (0.62 if outdoor else 0.85)
    max_s = max((l[4] for l in layers if l[0] == "actor"), default=0.0)
    bg_im = (get_bg_dof(bg_name) if (max_s >= 0.85 and not bg_name.endswith(":blur")) else get_bg(bg_name)).copy()
    im = camera(bg_im, z_bg, fx, fy, sx * 0.65, sy * 0.65)
    mid = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    near = None
    rim_rgb = _rim_for_scene(sc, bg_name)
    glows = []
    for item in layers:
        kind = item[0]
        if kind == "bg":
            continue
        elif kind == "fg":
            fg_im = get_fg(item[1])
            if item[1] in _PARALLAX_FG:
                if near is None:
                    near = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
                near.paste(fg_im, (0, 0), fg_im)
            else:
                mid.paste(fg_im, (0, 0), fg_im)
        elif kind == "actor":
            _draw_actor_item(mid, item, sc, t, False, rim_rgb)
        elif kind == "prop":
            _, name, x, y, s, opts = item
            mx, my = moved(opts, sc, t)
            opts = {k: v for k, v in opts.items() if k not in ("move", "walk")}
            if isinstance(opts.get("up"), tuple):
                a0, a1 = opts["up"]
                opts["up"] = a0 + (a1 - a0) * min(1.0, t / max(0.1, sc["dur"] * 0.5))
            if isinstance(opts.get("ext"), tuple):
                a0, a1 = opts["ext"]
                opts["ext"] = a0 + (a1 - a0) * min(1.0, t / max(0.1, sc["dur"] * 0.8))
            draw_prop(mid, name, x + mx, y + my, s, t, opts)
        elif kind == "glow":
            glows.append(item)
        elif kind == "smoke":
            smoke_layer(ImageDraw.Draw(mid, "RGBA"), t, item[1], item[2], item[3], item[4] if len(item) > 4 else False)
    mid_cam = camera(mid, z, fx, fy, sx, sy)
    im.paste(mid_cam, (0, 0), mid_cam)
    if glows:
        cw, chh = LW / z, LH / z
        cx0 = min(max(fx * LW + sx, cw / 2), LW - cw / 2) - cw / 2
        cy0 = min(max(fy * LH + sy, chh / 2), LH - chh / 2) - chh / 2
        for item in glows:
            _, gx, gy, gr, gcol, gk, *gf = item
            if gf and gf[0]:
                gk *= 0.85 + 0.15 * math.sin(t * 13) * math.sin(t * 7.3 + 1)
            im = add_glow(im, (gx - cx0) * z, (gy - cy0) * z, gr * z, gcol, gk)
    if near is not None or sc.get("ots"):
        if near is None:
            near = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
        if sc.get("ots"):
            ots_layer(near, sc["ots"][0], sc["ots"][1], t, *(sc["ots"][2:3] or ["worried"]))
        zf = 1.0 + (z - 1.0) * 1.28
        near_cam = camera(near, zf, fx, fy, sx * 1.25, sy * 1.25)
        im.paste(near_cam, (0, 0), near_cam)
    if sc.get("rain"):
        r = sc["rain"]
        rain(ImageDraw.Draw(im, "RGBA"), t, WINDOWS if r == "windows" else None)
    return im


def _persp_coeffs(src, dst):
    """Coefficients for Image.transform(PERSPECTIVE) mapping output quad dst onto source quad src."""
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def shot_angle(im, mode, k=0.08):
    """Fake camera pitch with a keystone: 'low' (looking up: verticals converge upwards, people loom) or
    'high' (looking down: verticals converge downwards, people look small)."""
    dst = [(0, 0), (LW, 0), (LW, LH), (0, LH)]
    if mode == "low":
        src = [(0, 0), (LW, 0), (LW * (1 - k), LH), (LW * k, LH)]
    else:
        src = [(LW * k, 0), (LW * (1 - k), 0), (LW, LH), (0, LH)]
    return im.transform((LW, LH), Image.PERSPECTIVE, _persp_coeffs(src, dst), Image.BICUBIC)


def dutch(im, deg):
    """Tilted horizon (Dutch angle) for unease; zooms just enough to hide the corners."""
    if abs(deg) < 0.05:
        return im
    a = math.radians(abs(deg))
    z = math.cos(a) + math.sin(a) * LW / LH
    big = im.resize((int(LW * z) + 2, int(LH * z) + 2), Image.BILINEAR).rotate(deg, resample=Image.BICUBIC)
    x0, y0 = (big.width - LW) // 2, (big.height - LH) // 2
    return big.crop((x0, y0, x0 + LW, y0 + LH))


def ots_layer(im, style, side, t, mood="worried"):
    """Over-the-shoulder foreground: a big, soft, darker head and shoulder of a character at one edge."""
    s = 1.9
    layer = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    x = 120 if side == "left" else LW - 120
    E.person(ImageDraw.Draw(layer), style, x, 760, s, t, False, (1 if side == "left" else -1, 0), mood, {"still": True, "back": True})
    layer = layer.filter(ImageFilter.GaussianBlur(7))
    r, g, b, a = layer.split()
    dark = Image.merge("RGBA", (r.point(lambda v: v * 0.55), g.point(lambda v: v * 0.55), b.point(lambda v: v * 0.6), a))
    im.paste(dark, (0, 0), dark)
    return im


def render_frame(sc, t):
    kind, dur = sc["kind"], sc["dur"]
    punch = 1 + 0.05 * max(0.0, 1 - t / 0.35) ** 2
    if kind in ("story", "outro"):
        z0, z1, fx, fy = sc.get("cam", (1.0, 1.04, 0.5, 0.5))
        amp, decay = sc.get("shake", (0, None))
        a = amp * (max(0.0, 1 - t / decay) if decay else 1)
        im = draw_world_25d(sc, t, (z0 + (z1 - z0) * t / dur) * punch, fx, fy,
                            a * math.sin(t * 61) * math.cos(t * 23), a * math.sin(t * 47 + 1))
        if sc.get("angle"):  # "low" | "high"
            im = shot_angle(im, sc["angle"])
        if sc.get("tilt"):  # degrees, or (from, to) animated across the scene
            tl = sc["tilt"]
            im = dutch(im, tl[0] + (tl[1] - tl[0]) * min(1.0, t / max(0.1, dur)) if isinstance(tl, tuple) else tl)
        d = ImageDraw.Draw(im)
        y = 40
        for text, bg, fg, t_from in sc.get("chips", []):
            if t >= t_from:
                chip(d, 50, y, text, bg, fg)
            y += 80
        if sc.get("title"):
            big_title(im, sc["title"], 120, E.ease_back(t / 0.5), plate=True)
        if kind == "outro":
            big_title(im, sc.get("outro_title", [("AAP KYA KARTE?", "white", 110), ("COMMENT KARO", YEL, 120)]), 65,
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
            x0 = (LW - 880) // 2 if (n % 2 == 1 and i == n - 1) else 70 + col * 900
            y0 = (270 if n > 6 else 300) + row * pitch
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
    # left-side dark contrast scrim so thumbnail headlines pop cleanly at small mobile sizes
    arr = np.asarray(im, np.float32)
    gx = np.clip(1.0 - np.linspace(0.0, 1.0, LW, dtype=np.float32) / 0.62, 0.0, 1.0) ** 1.4 * 0.52
    arr *= (1.0 - gx[None, :, None])
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    if th.get("face"):  # a big reaction face sells the thumbnail, framed with a crisp 2.5D badge ring
        style, mood, x, y0, s = th["face"]
        box = (x - 430 * s, y0 - 380 * s, x + 430 * s, y0 + 480 * s)
        d.ellipse((box[0] - 12, box[1] - 12, box[2] + 12, box[3] + 12), fill="#111111")
        d.ellipse(box, fill=(255, 210, 63), outline="#ffffff", width=max(8, int(14 * s)))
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


def _load_assets():
    """Backgrounds/props added in assets_more/*.py (each module's register(L) fills _BG, _FG, LPROPS)."""
    import importlib
    import pkgutil
    import assets_more
    me = sys.modules[__name__]
    for m in sorted(pkgutil.iter_modules(assets_more.__path__), key=lambda m: m.name):
        try:
            importlib.import_module("assets_more." + m.name).register(me)
        except Exception as e:
            print(f"[longform] skipped assets_more/{m.name}.py: {e!r}", file=sys.stderr)


_load_assets()


if __name__ == "__main__":
    from stories import STORIES
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for ep in STORIES:
        if not args or ep["slug"] in args:
            render_long(ep, stills="--stills" in sys.argv)
