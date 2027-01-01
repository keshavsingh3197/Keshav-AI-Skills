"""Batch h assets (RK-72..76): colony road / school gate / market lane, village aangan (day + night), school bus,
scorpion, a pair of shoes, ORS packet + jug + glass, fizzy-drink bottles, steel spoon, single seat belt strap,
front airbag, child booster seat."""
import math
import random

from PIL import Image, ImageDraw

import engine as E

LW, LH = 1920, 1080
O = "#1b1410"  # outline


def _sky(d, top, bottom, h):
    for y in range(h):
        k = y / max(1, h - 1)
        d.rectangle((0, y, LW, y + 1), fill=tuple(int(a + (b - a) * k) for a, b in zip(top, bottom)))


def _tree(d, x, base, h, rnd, leaf="#3f7a35", dark="#2c5a27", trunk="#5a3b22"):
    d.polygon([(x - 14, base), (x - 8, base - h * 0.55), (x + 8, base - h * 0.55), (x + 14, base)], fill=trunk, outline=O, width=3)
    d.line([(x + 2, base - 10), (x + 4, base - h * 0.5)], fill="#7a5233", width=4)
    for i in range(7):
        a = i / 7 * math.pi * 2
        r = h * 0.22
        cx, cy = x + math.cos(a) * r * 0.9, base - h * 0.72 + math.sin(a) * r * 0.55
        rr = h * rnd.uniform(0.17, 0.22)
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=dark, outline=O, width=3)
    for i in range(5):
        a = i / 5 * math.pi * 2 + 0.4
        cx, cy = x + math.cos(a) * h * 0.13 - h * 0.04, base - h * 0.78 + math.sin(a) * h * 0.08
        rr = h * 0.15
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=leaf)


def _house(d, x0, x1, top, base, wall, shade, rnd, shop=None):
    """Two-storey Indian colony house: plastered front, a shaded side band, parapet, windows with grills and chajja."""
    d.rectangle((x0, top, x1, base), fill=wall, outline=O, width=4)
    d.rectangle((x1 - 26, top, x1, base), fill=shade)  # shade side
    d.rectangle((x0 - 8, top - 22, x1 + 8, top), fill=shade, outline=O, width=4)  # parapet
    for xx in range(int(x0 + 10), int(x1), 46):
        d.rectangle((xx, top - 18, xx + 22, top - 4), fill=wall)
    mid = top + (base - top) * 0.48
    d.rectangle((x0 - 10, mid - 10, x1 + 10, mid + 6), fill="#cfc6b6", outline=O, width=3)  # floor band / chajja
    d.polygon([(x0 - 10, mid + 6), (x1 + 10, mid + 6), (x1 - 6, mid + 22), (x0 + 6, mid + 22)], fill=(0, 0, 0, 40))
    w = x1 - x0
    for row, (y0, y1) in enumerate(((top + 34, mid - 30), (mid + 40, base - 40))):
        if row == 1 and shop:
            # shop shutter + signboard
            d.rectangle((x0 + 20, mid + 70, x1 - 40, base), fill="#8d939c", outline=O, width=4)
            for yy in range(int(mid + 80), int(base), 14):
                d.line([(x0 + 22, yy), (x1 - 42, yy)], fill="#6f757d", width=3)
            d.rectangle((x0 + 20, mid + 70, x1 - 40, mid + 140), fill="#3a3f46")
            d.rectangle((x0 + 36, mid + 86, x1 - 56, base), fill="#2a2420")
            for i in range(5):  # goods on shelves
                yy = mid + 160 + i * 52
                if yy > base - 20:
                    break
                d.rectangle((x0 + 40, yy, x1 - 60, yy + 6), fill="#6b4a2c")
                for j in range(int((w - 110) // 34)):
                    c = rnd.choice(["#d94a3a", "#f2c14e", "#3f8fd2", "#5fae5a", "#e8e2d0"])
                    d.rectangle((x0 + 46 + j * 34, yy - 36, x0 + 70 + j * 34, yy - 2), fill=c, outline=O, width=2)
            d.rectangle((x0 + 10, mid + 30, x1 - 30, mid + 82), fill=shop[1], outline=O, width=4)
            d.text(((x0 + x1 - 20) / 2, mid + 56), shop[0], font=E.F("impact.ttf", 34), fill="white", anchor="mm")
            continue
        n = max(1, int(w // 150))
        gap = w / n
        for i in range(n):
            wx0, wx1 = x0 + i * gap + gap * 0.22, x0 + (i + 1) * gap - gap * 0.22
            d.rectangle((wx0 - 8, y0 - 14, wx1 + 8, y0 - 2), fill="#bdb3a2", outline=O, width=3)  # chajja
            d.rectangle((wx0, y0, wx1, y1), fill="#6d8fb0", outline=O, width=4)
            d.polygon([(wx0 + 4, y0 + 4), (wx0 + (wx1 - wx0) * 0.45, y0 + 4), (wx0 + 4, y0 + (y1 - y0) * 0.5)], fill="#9fbad3")
            for gx in range(int(wx0 + 14), int(wx1), 16):
                d.line([(gx, y0), (gx, y1)], fill="#2b2b2b", width=2)
            d.line([(wx0, (y0 + y1) / 2), (wx1, (y0 + y1) / 2)], fill="#2b2b2b", width=2)


def bg_colony(mode="colony"):
    """Day lane: houses (or shops) on a footpath with kerb stones, trees, an electric pole, road with a zebra
    crossing. mode="school": a school boundary wall + gate with a board in the middle. mode="market": shop fronts."""
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im, "RGBA")
    _sky(d, (120, 178, 228), (214, 232, 244), 700)
    rnd = random.Random(11)
    for cx, cy, r in ((260, 120, 60), (330, 110, 70), (400, 128, 52), (1320, 90, 54), (1380, 80, 66), (1450, 96, 50)):
        d.ellipse((cx - r * 1.3, cy - r * 0.7, cx + r * 1.3, cy + r * 0.7), fill=(255, 255, 255, 200))
    base = 690
    walls = [("#e8d6b0", "#c9b48c"), ("#d9a77b", "#b98a5f"), ("#c9d6c4", "#a6b5a0"), ("#e9c9c9", "#c9a6a6"), ("#e3dfcf", "#c2bca8")]
    shops = [("KIRANA STORE", "#c23b2e"), ("SHARMA MEDICAL", "#2a7a4a"), ("FRUITS", "#d0802a"), ("STATIONERY", "#2f5fa8"), ("SWEETS", "#9a3a7a")]
    xs = [-40, 330, 700, 1080, 1460, 1960]
    for i in range(5):
        x0, x1 = xs[i] + 10, xs[i + 1] - 20
        top = 250 + rnd.randint(-30, 40)
        if mode == "school" and i in (1, 2, 3):
            continue
        _house(d, x0, x1, top, base, *walls[i], rnd, shop=shops[i] if mode == "market" else None)
    if mode == "school":
        # school building behind the wall
        d.rectangle((360, 200, 1440, base), fill="#e9b86a", outline=O, width=5)
        d.rectangle((1400, 200, 1440, base), fill="#c99a52")
        d.rectangle((340, 176, 1460, 204), fill="#b3533a", outline=O, width=4)
        for r in range(2):
            for c in range(9):
                wx = 400 + c * 112
                wy = 250 + r * 150
                d.rectangle((wx, wy, wx + 70, wy + 90), fill="#6d8fb0", outline=O, width=4)
                d.line([(wx + 35, wy), (wx + 35, wy + 90)], fill=O, width=3)
                d.polygon([(wx + 4, wy + 4), (wx + 30, wy + 4), (wx + 4, wy + 40)], fill="#9fbad3")
        # boundary wall with gate
        d.rectangle((330, 520, 1470, base), fill="#d8cfbd", outline=O, width=5)
        for x in range(330, 1471, 95):
            d.rectangle((x - 12, 500, x + 12, base), fill="#c4b9a3", outline=O, width=3)
        d.rectangle((330, 520, 1470, 548), fill="#b3533a", outline=O, width=3)
        d.rectangle((800, 470, 1000, base), fill="#3c4a3c")  # gate opening
        for gx in range(806, 1000, 18):
            d.line([(gx, 520), (gx, base)], fill="#2a2f2a", width=5)
        d.line([(800, 560), (1000, 560)], fill="#2a2f2a", width=6)
        d.line([(800, 640), (1000, 640)], fill="#2a2f2a", width=6)
        for px in (780, 1000):
            d.rectangle((px, 430, px + 20, base), fill="#b3533a", outline=O, width=4)
        d.rounded_rectangle((640, 330, 1160, 430), 10, fill="#1f4f8a", outline=O, width=5)
        d.text((900, 366), "SUNRISE PUBLIC SCHOOL", font=E.F("impact.ttf", 44), fill="white", anchor="mm")
        d.text((900, 408), "BUS STOP  ·  SCHOOL ZONE", font=E.F("ariblk.ttf", 22), fill="#ffd23f", anchor="mm")
    # trees and pole
    for x, h in (((160, 380), (1560, 420)) if mode != "market" else ((40, 360), (1900, 400))):
        _tree(d, x, base + 6, h, rnd)
    d.rectangle((1240, 230, 1256, base), fill="#8e8e8e", outline=O, width=3)
    d.rectangle((1240, 230, 1246, base), fill="#a9a9a9")
    d.line([(1180, 250), (1316, 250)], fill="#5a5a5a", width=6)
    for wy in (246, 262):
        d.line([(0, wy + 10), (1248, wy)], fill="#2a2a2a", width=2)
        d.line([(1248, wy), (LW, wy + 16)], fill="#2a2a2a", width=2)
    # footpath + kerb
    d.rectangle((0, base, LW, 770), fill="#bdb6a8")
    for x in range(0, LW, 120):
        d.line([(x, base), (x - 30, 770)], fill="#a49d8f", width=3)
    for i, x in enumerate(range(0, LW, 80)):
        d.rectangle((x, 770, x + 80, 794), fill="#f2f2f2" if i % 2 else "#2b2b2b")
    # road
    d.rectangle((0, 794, LW, LH), fill="#565b63")
    for y in range(800, LH, 6):
        d.line([(0, y), (LW, y)], fill=(255, 255, 255, int(6 + 10 * (y - 800) / 280)))
    for x in range(-40, LW, 260):
        d.rectangle((x, 958, x + 140, 972), fill="#f1f1f1")
    if mode != "market":
        for i in range(8):  # zebra crossing (in perspective)
            y0 = 806 + i * 34
            d.polygon([(1640 - i * 8, y0), (1840 + i * 8, y0), (1844 + i * 8, y0 + 18), (1636 - i * 8, y0 + 18)], fill="#f2f2f2")
    d.rectangle((0, 794, LW, 802), fill=(0, 0, 0, 60))
    return im


def bg_aangan(night=False):
    """Village courtyard: plastered mud wall with a wooden door and a niche, neem tree over the wall, tulsi chaura,
    a charpai, earthen matkas, and shoes left by the threshold. night: moonlit blue with a warm lantern by the door."""
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im, "RGBA")
    if night:
        _sky(d, (10, 16, 40), (34, 44, 78), 420)
        d.ellipse((1560, 70, 1650, 160), fill="#f3f0d8")
        rnd = random.Random(3)
        for _ in range(60):
            x, y = rnd.randint(0, LW), rnd.randint(0, 360)
            d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(255, 255, 255, rnd.randint(90, 220)))
    else:
        _sky(d, (246, 204, 150), (250, 232, 196), 420)  # early-morning sky
        d.ellipse((1500, 160, 1640, 300), fill="#fff1c4")
    rnd = random.Random(8)
    leaf, dark = ("#3f7a35", "#2c5a27") if not night else ("#1d3324", "#13241a")
    _tree(d, 300, 470, 520, rnd, leaf, dark, "#4a3220" if not night else "#2a1e14")
    wall, wshade = ("#c98f5c", "#a8723f") if not night else ("#5a4a5a", "#463a4a")
    # back wall (house front) with tiled roof edge
    d.rectangle((520, 250, LW, 760), fill=wall, outline=O, width=5)
    d.polygon([(490, 250), (LW, 250), (LW, 200), (560, 200)], fill="#9c4a2c" if not night else "#4a2a2a", outline=O)
    for x in range(560, LW, 40):
        d.arc((x, 186, x + 40, 226), 0, 180, fill=O, width=3)
    d.rectangle((520, 690, LW, 760), fill=wshade)  # plinth
    for x in range(540, LW, 160):  # plaster texture
        d.arc((x, 300 + (x % 7) * 20, x + 90, 360 + (x % 7) * 20), 200, 330, fill=(0, 0, 0, 30), width=3)
    # door
    d.rectangle((900, 330, 1160, 700), fill="#5a3520", outline=O, width=6)
    d.rectangle((880, 310, 1180, 336), fill="#7a4a2a", outline=O, width=4)
    d.line([(1030, 336), (1030, 700)], fill=O, width=4)
    for yy in (390, 520, 640):
        for xx in (930, 1060):
            d.ellipse((xx - 7, yy - 7, xx + 7, yy + 7), fill="#c9a24a", outline=O, width=2)
            d.ellipse((xx + 60 - 7, yy - 7, xx + 60 + 7, yy + 7), fill="#c9a24a", outline=O, width=2)
    d.polygon([(900, 700), (1160, 700), (1190, 730), (870, 730)], fill="#8a7a66", outline=O, width=3)  # threshold step
    # niche with diya / lantern
    d.rounded_rectangle((1260, 420, 1340, 520), 30, fill=wshade, outline=O, width=4)
    d.polygon([(1284, 500), (1316, 500), (1310, 512), (1290, 512)], fill="#b5652e", outline=O)
    d.ellipse((1294, 482, 1306, 500), fill="#ffcf5a")
    # window
    d.rectangle((1480, 360, 1680, 540), fill="#3a2a20", outline=O, width=6)
    for gx in range(1500, 1680, 24):
        d.line([(gx, 360), (gx, 540)], fill="#7a5a3a", width=5)
    # courtyard floor (lipa mud)
    d.rectangle((0, 760, LW, LH), fill="#b79466" if not night else "#3e3a46")
    for i in range(14):
        y = 780 + i * 22
        d.arc((-200 + (i % 3) * 300, y, 2200, y + 80), 190, 350, fill=(0, 0, 0, 22), width=3)
    d.rectangle((520, 760, LW, 790), fill=(0, 0, 0, 45))  # wall shadow on the floor
    for x, y, r in ((300, 900, 90), (1100, 980, 120), (700, 1040, 70)):
        d.ellipse((x - r * 2, y - r * 0.4, x + r * 2, y + r * 0.4), fill=(255, 255, 255, 18) if not night else (0, 0, 0, 30))
    # left boundary wall
    d.polygon([(0, 470), (520, 470), (520, 760), (0, 800)], fill=wall, outline=O)
    d.line([(0, 470), (520, 470)], fill=O, width=6)
    d.rectangle((0, 456, 520, 472), fill=wshade, outline=O, width=3)
    # tulsi chaura
    d.rectangle((640, 640, 780, 790), fill="#e6dccd" if not night else "#8a8494", outline=O, width=5)
    d.rectangle((620, 620, 800, 648), fill="#d4c6b0" if not night else "#7a7484", outline=O, width=4)
    d.rectangle((640, 700, 780, 712), fill="#c0392b")
    for i in range(9):
        a = -math.pi / 2 + (i - 4) * 0.28
        x1, y1 = 710 + math.cos(a) * 90, 620 + math.sin(a) * 110
        d.line([(710, 620), (x1, y1)], fill="#3d6b2a" if not night else "#24402a", width=5)
        d.ellipse((x1 - 12, y1 - 8, x1 + 12, y1 + 8), fill="#4f8a35" if not night else "#2c4a30")
    # matkas
    for mx in (1420, 1500):
        d.ellipse((mx - 46, 680, mx + 46, 770), fill="#a9542c" if not night else "#5a3a34", outline=O, width=4)
        d.ellipse((mx - 20, 668, mx + 20, 686), fill="#7a3a1c", outline=O, width=3)
        d.arc((mx - 34, 694, mx + 10, 740), 200, 280, fill=(255, 255, 255, 70), width=5)
    # charpai (right)
    cx0, cx1, cy = 1600, 1900, 800
    for lx in (cx0 + 10, cx1 - 20):
        d.rectangle((lx, cy - 10, lx + 18, cy + 70), fill="#6b4426", outline=O, width=3)
    d.rectangle((cx0, cy - 30, cx1, cy - 6), fill="#8a5a32", outline=O, width=4)
    for x in range(cx0 + 10, cx1, 18):
        d.line([(x, cy - 28), (x + 10, cy - 8)], fill="#d9c79a", width=3)
    if night:
        d.ellipse((1200, 600, 1340, 640), fill=(0, 0, 0, 0))
    return im


# =========================================================================== props
def schoolbus(d, cx, by, s, t, flip=False, moving=False, door=True, lights=False):
    """Indian school bus, side view, front to the right (flip=True: front to the left). by = ground line.
    Yellow body with a brown waist band, SCHOOL BUS lettering, a window row with seats and glints, folding front
    door (door=True: open), mirror, headlamp, bumper, wheel arches with tyres and hubs."""
    f = -1 if flip else 1
    bob = 3 * s * math.sin(t * 10) if moving else 0
    y = by + bob

    def P(px, py):
        return (cx + f * px * s, y + py * s)

    def R(x0, y0, x1, y1):
        a, b = P(x0, y0), P(x1, y1)
        return (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))

    lw = max(2, int(5 * s))
    d.ellipse(R(-470, -24, 470, 16), fill=(0, 0, 0, 70))  # shadow
    # body
    body = [P(-460, -60), P(-460, -330), P(-440, -350), P(380, -350), P(420, -330), P(450, -200), P(470, -190),
            P(470, -60)]
    d.polygon(body, fill="#f4b400", outline=O, width=lw)
    d.polygon([P(-460, -60), P(470, -60), P(470, -100), P(-460, -100)], fill="#d79a00")  # lower skirt shade
    d.polygon([P(-440, -350), P(380, -350), P(400, -340), P(-450, -340)], fill="#ffd34d")  # roof highlight
    d.rectangle(R(-460, -190, 470, -160), fill="#7a3d14", outline=O, width=max(1, lw // 2))  # waist band
    d.rectangle(R(-460, -112, 470, -104), fill="#7a3d14")
    # windows
    for i in range(7):
        x0 = -440 + i * 104
        d.rounded_rectangle(R(x0, -320, x0 + 86, -205), int(8 * s), fill="#2a3a52", outline=O, width=lw)
        d.rectangle(R(x0 + 10, -250, x0 + 76, -205), fill="#4a5a72")  # seat backs
        d.polygon([P(x0 + 6, -314), P(x0 + 40, -314), P(x0 + 6, -270)], fill=(255, 255, 255, 60))
        d.line([P(x0, -262), P(x0 + 86, -262)], fill="#c9c9c9", width=max(1, int(3 * s)))  # sliding rail
    # windscreen + door
    d.polygon([P(290, -320), P(380, -320), P(430, -205), P(290, -205)], fill="#2a3a52", outline=O, width=lw)
    d.polygon([P(300, -314), P(350, -314), P(300, -260)], fill=(255, 255, 255, 60))
    if door:
        d.rectangle(R(300, -200, 400, -64), fill="#1b1b1b", outline=O, width=lw)  # open doorway
        d.rectangle(R(310, -96, 392, -80), fill="#6a6a6a")  # step
        d.rectangle(R(394, -200, 410, -64), fill="#3a4a62", outline=O, width=max(1, lw // 2))  # folded door
    else:
        d.rectangle(R(300, -200, 400, -64), fill="#3a4a62", outline=O, width=lw)
        d.line([P(350, -200), P(350, -64)], fill=O, width=lw)
    # front details
    d.rectangle(R(440, -150, 476, -120), fill="#fff4c4", outline=O, width=max(1, lw // 2))  # headlamp
    if lights:
        d.polygon([P(476, -144), P(760, -190), P(760, -60), P(476, -124)], fill=(255, 240, 180, 50))
    d.rectangle(R(-470, -78, 482, -56), fill="#3a3a3a", outline=O, width=max(1, lw // 2))  # bumpers
    d.line([P(430, -300), P(470, -320), P(470, -250)], fill=O, width=max(2, int(4 * s)))  # mirror arm
    d.rounded_rectangle(R(460, -300, 486, -250), int(4 * s), fill="#222", outline=O, width=max(1, lw // 2))
    d.rectangle(R(-470, -300, -460, -230), fill="#e23b2e")  # rear lamp
    # lettering (always readable: not mirrored)
    tx, ty = P(-80, -134)
    d.text((tx, ty), "SCHOOL BUS", font=E.F("impact.ttf", max(10, int(46 * s))), fill="#1b1b1b", anchor="mm")
    tx, ty = P(-80, -176)
    d.text((tx, ty), "SUNRISE PUBLIC SCHOOL", font=E.F("ariblk.ttf", max(8, int(18 * s))), fill="#ffd34d", anchor="mm")
    # wheels
    for wx in (-300, 200):
        d.chord(R(wx - 86, -146, wx + 86, 26), 180, 360, fill="#2a2a2a")  # arch
        d.ellipse(R(wx - 66, -126, wx + 66, 6), fill="#1e1e1e", outline=O, width=lw)
        d.ellipse(R(wx - 34, -94, wx + 34, -26), fill="#b9b9b9", outline=O, width=max(1, lw // 2))
        a0 = t * 8 if moving else 0
        for k in range(5):
            a = a0 + k * math.pi * 2 / 5
            d.line([P(wx, -60), P(wx + math.cos(a) * 28, -60 + math.sin(a) * 28)], fill="#6a6a6a", width=max(1, int(4 * s)))
        d.ellipse(R(wx - 9, -69, wx + 9, -51), fill="#5a5a5a")


def scorpion(d, cx, by, s, t, angry=True, flip=False):
    """Dark brown scorpion seen from the side-top, head (pincers) to the left: segmented body with a top highlight,
    eight legs, two claws, and the tail arched over the back to a stinger that twitches (angry=True)."""
    f = -1 if flip else 1

    def P(px, py):
        return (cx + f * px * s, by + py * s)

    body, shade, hi = "#5a3318", "#3a2010", "#8a5a30"
    lw = max(2, int(3 * s))
    d.ellipse((cx - 110 * s, by - 6 * s, cx + 110 * s, by + 10 * s), fill=(0, 0, 0, 70))
    # legs
    for i in range(4):
        lx = -20 + i * 22
        for side in (-1, 1):
            k = math.sin(t * 9 + i + side) * 3 if angry else 0
            d.line([P(lx, -16), P(lx - 14 + side * 6, -34 + k), P(lx - 26 + side * 10, 0)], fill=shade, width=max(2, int(4 * s)))
    # claws: arm, swollen hand, two curved fingers (open when angry)
    for side, yo in ((-1, -26), (1, -12)):
        d.line([P(-40, -20), P(-66, yo - 10), P(-92, yo - 6)], fill=O, width=max(3, int(10 * s)))
        d.line([P(-40, -20), P(-66, yo - 10), P(-92, yo - 6)], fill=body, width=max(2, int(6 * s)))
        hand = [P(-86, yo - 6), P(-96, yo - 18), P(-118, yo - 20), P(-128, yo - 10), P(-118, yo), P(-96, yo + 2)]
        d.polygon(hand, fill=body, outline=O, width=lw)
        op = 6 + (3 * math.sin(t * 7 + side) if angry else 0)
        d.polygon([P(-124, yo - 16), P(-150, yo - 18 - op), P(-160, yo - 10 - op), P(-128, yo - 10)], fill=body, outline=O, width=max(1, lw // 2))
        d.polygon([P(-124, yo - 4), P(-152, yo + op - 2), P(-158, yo - 6 + op), P(-128, yo - 10)], fill=shade, outline=O, width=max(1, lw // 2))
        d.line([P(-112, yo - 16), P(-98, yo - 14)], fill=hi, width=max(1, int(3 * s)))
    # body: one tapered shell with segment lines, a top highlight
    shell = [P(-50, -20), P(-44, -34), P(-10, -38), P(30, -36), P(56, -30), P(62, -20), P(56, -8), P(20, -4), P(-20, -4), P(-46, -8)]
    d.polygon(shell, fill=body, outline=O, width=lw)
    for i in range(6):
        x0 = -30 + i * 15
        d.line([P(x0, -36), P(x0 + 2, -6)], fill=shade, width=max(1, int(3 * s)))
    d.line([P(-36, -30), P(40, -32)], fill=hi, width=max(2, int(5 * s)))
    # tail: overlapping segments arching up and over the back, ending in a bulb + curved stinger
    sw = 0.08 * math.sin(t * 6) if angry else 0
    px, py = 56, -24
    ang = -0.9
    pts = [(px, py)]
    for i in range(6):
        ang -= 0.36 + sw
        px, py = px + math.cos(ang) * 17, py + math.sin(ang) * 17
        pts.append((px, py))
    d.line([P(x, y) for x, y in pts], fill=O, width=max(3, int(22 * s)))
    d.line([P(x, y) for x, y in pts], fill=body, width=max(2, int(16 * s)))
    for i, (x, y) in enumerate(pts[1:]):
        r = 10 - i * 0.6
        a, b = P(x - r, y - r), P(x + r, y + r)
        d.ellipse((min(a[0], b[0]), a[1], max(a[0], b[0]), b[1]), fill=body, outline=O, width=max(1, lw // 2))
        d.ellipse((min(a[0], b[0]) + 3 * s, a[1] + 2 * s, min(a[0], b[0]) + 8 * s, a[1] + 6 * s), fill=hi)
    bx, by2 = px + math.cos(ang) * 10, py + math.sin(ang) * 10
    a, b = P(bx - 11, by2 - 9), P(bx + 11, by2 + 9)
    d.ellipse((min(a[0], b[0]), a[1], max(a[0], b[0]), b[1]), fill="#7a4a24", outline=O, width=lw)
    tip = P(bx + math.cos(ang + 2.5) * 22, by2 + math.sin(ang + 2.5) * 22)
    d.polygon([P(bx - 4, by2 + 4), P(bx + 4, by2 + 6), tip], fill="#1a0c04", outline=O)
    ex, ey = P(-40, -30)
    d.ellipse((ex - 3 * s, ey - 3 * s, ex + 3 * s, ey + 3 * s), fill="#111")


def juti(d, cx, by, s, t, tipped=False, colour="#4a2a18"):
    """A pair of worn leather shoes left outside (side view, toes to the right). tipped=True: the front shoe lies
    on its side, as if just shaken out."""
    lw = max(2, int(4 * s))
    for k, (ox, oy) in enumerate(((-70, -6), (40, 0))):
        x, y = cx + ox * s, by + oy * s
        d.ellipse((x - 80 * s, y - 8 * s, x + 90 * s, y + 8 * s), fill=(0, 0, 0, 60))
        if tipped and k == 1:
            d.ellipse((x - 70 * s, y - 70 * s, x + 80 * s, y), fill=colour, outline=O, width=lw)
            d.ellipse((x - 40 * s, y - 52 * s, x + 30 * s, y - 18 * s), fill="#1a0f08", outline=O, width=lw)
            continue
        d.polygon([(x - 72 * s, y - 8 * s), (x - 70 * s, y - 62 * s), (x - 30 * s, y - 66 * s), (x + 10 * s, y - 48 * s),
                   (x + 60 * s, y - 36 * s), (x + 86 * s, y - 20 * s), (x + 88 * s, y - 8 * s)], fill=colour, outline=O, width=lw)
        d.rectangle((x - 76 * s, y - 10 * s, x + 90 * s, y), fill="#2a1a10", outline=O, width=max(1, lw // 2))  # sole
        d.ellipse((x - 64 * s, y - 70 * s, x - 18 * s, y - 56 * s), fill="#140a05", outline=O, width=max(1, lw // 2))  # opening
        d.arc((x - 50 * s, y - 60 * s, x + 50 * s, y - 20 * s), 300, 350, fill=(255, 255, 255, 80), width=max(2, int(5 * s)))
        for i in range(3):
            d.line([(x + (0 + i * 12) * s, y - (50 - i * 4) * s), (x + (8 + i * 12) * s, y - (40 - i * 4) * s)], fill="#d9c9a0", width=max(1, int(3 * s)))


def ors(d, cx, by, s, t, glass=True, jug=True, label="ORS"):
    """ORS packet standing up (white + orange, big ORS letters, a drop icon) with a steel jug of clean water and a
    glass; by = table top."""
    lw = max(2, int(4 * s))
    if jug:
        jx = cx - 150 * s
        d.ellipse((jx - 60 * s, by - 8 * s, jx + 60 * s, by + 6 * s), fill=(0, 0, 0, 50))
        d.polygon([(jx - 50 * s, by), (jx - 56 * s, by - 160 * s), (jx + 50 * s, by - 160 * s), (jx + 44 * s, by)], fill="#c9cdd2", outline=O, width=lw)
        d.polygon([(jx - 44 * s, by - 10 * s), (jx - 46 * s, by - 150 * s), (jx - 22 * s, by - 150 * s), (jx - 20 * s, by - 10 * s)], fill="#eef1f4")
        d.polygon([(jx + 50 * s, by - 160 * s), (jx + 78 * s, by - 176 * s), (jx + 56 * s, by - 150 * s)], fill="#c9cdd2", outline=O, width=lw)
        d.arc((jx - 96 * s, by - 140 * s, jx - 36 * s, by - 50 * s), 90, 270, fill=O, width=max(2, int(8 * s)))
    # packet
    d.polygon([(cx - 55 * s, by), (cx - 60 * s, by - 170 * s), (cx + 60 * s, by - 170 * s), (cx + 55 * s, by)], fill="#f7f7f2", outline=O, width=lw)
    for i in range(6):
        d.line([(cx - 58 * s + i * 23 * s, by - 170 * s), (cx - 52 * s + i * 23 * s, by - 160 * s)], fill="#9a9a9a", width=max(1, int(2 * s)))
    d.rectangle((cx - 57 * s, by - 150 * s, cx + 57 * s, by - 96 * s), fill="#f08a1c")
    d.text((cx, by - 123 * s), label, font=E.F("impact.ttf", max(10, int(44 * s))), fill="white", anchor="mm")
    d.text((cx, by - 80 * s), "1 PACKET", font=E.F("ariblk.ttf", max(6, int(14 * s))), fill="#1b5e9a", anchor="mm")
    d.polygon([(cx, by - 66 * s), (cx - 14 * s, by - 40 * s), (cx + 14 * s, by - 40 * s)], fill="#3a8ad8")
    d.ellipse((cx - 14 * s, by - 52 * s, cx + 14 * s, by - 24 * s), fill="#3a8ad8")
    d.text((cx, by - 12 * s), "1 LITRE PAANI", font=E.F("ariblk.ttf", max(6, int(10 * s))), fill="#333", anchor="mm")
    if glass:
        gx = cx + 140 * s
        d.ellipse((gx - 46 * s, by - 6 * s, gx + 46 * s, by + 6 * s), fill=(0, 0, 0, 50))
        d.polygon([(gx - 40 * s, by - 120 * s), (gx + 40 * s, by - 120 * s), (gx + 32 * s, by), (gx - 32 * s, by)], fill=(220, 236, 246, 150), outline=O, width=lw)
        d.polygon([(gx - 36 * s, by - 80 * s), (gx + 36 * s, by - 80 * s), (gx + 32 * s, by - 2 * s), (gx - 32 * s, by - 2 * s)], fill=(250, 236, 200, 200))
        d.line([(gx - 28 * s, by - 110 * s), (gx - 22 * s, by - 10 * s)], fill=(255, 255, 255, 180), width=max(2, int(5 * s)))
        d.ellipse((gx - 6 * s, by - 160 * s, gx + 6 * s, by - 90 * s), fill="#c9cdd2", outline=O, width=max(1, lw // 2))  # spoon


def cola(d, cx, by, s, t, n=2, crossed=False):
    """n dark fizzy-drink bottles with a red label and rising bubbles; crossed=True stamps a big red X over them."""
    lw = max(2, int(4 * s))
    for i in range(n):
        x = cx + (i - (n - 1) / 2) * 80 * s
        d.ellipse((x - 36 * s, by - 6 * s, x + 36 * s, by + 6 * s), fill=(0, 0, 0, 60))
        d.polygon([(x - 30 * s, by), (x - 32 * s, by - 120 * s), (x - 14 * s, by - 170 * s), (x - 12 * s, by - 200 * s),
                   (x + 12 * s, by - 200 * s), (x + 14 * s, by - 170 * s), (x + 32 * s, by - 120 * s), (x + 30 * s, by)],
                  fill="#3a1a10", outline=O, width=lw)
        d.rectangle((x - 13 * s, by - 212 * s, x + 13 * s, by - 198 * s), fill="#c0392b", outline=O, width=max(1, lw // 2))
        d.rectangle((x - 31 * s, by - 96 * s, x + 31 * s, by - 52 * s), fill="#d93a2e")
        d.text((x, by - 74 * s), "FIZZ", font=E.F("impact.ttf", max(8, int(22 * s))), fill="white", anchor="mm")
        d.line([(x - 22 * s, by - 160 * s), (x - 24 * s, by - 10 * s)], fill=(255, 255, 255, 70), width=max(2, int(6 * s)))
        for k in range(4):
            ph = (t * 0.8 + k / 4 + i * 0.3) % 1
            bx, byy = x + 8 * s * math.sin(k * 2 + t * 3), by - 20 * s - ph * 100 * s
            d.ellipse((bx - 3 * s, byy - 3 * s, bx + 3 * s, byy + 3 * s), outline=(255, 220, 200, int(200 * (1 - ph))), width=max(1, int(2 * s)))
    if crossed:
        w = 70 * s * n
        d.line([(cx - w, by - 230 * s), (cx + w, by + 10 * s)], fill="#ff3b30", width=max(4, int(16 * s)))
        d.line([(cx + w, by - 230 * s), (cx - w, by + 10 * s)], fill="#ff3b30", width=max(4, int(16 * s)))


def spoon(d, cx, cy, s, t, angle=-35):
    """A steel tablespoon, bowl at (cx, cy), handle at `angle` degrees."""
    a = math.radians(angle)
    hx, hy = cx + math.cos(a) * 170 * s, cy + math.sin(a) * 170 * s
    lw = max(2, int(3 * s))
    d.line([(cx, cy), (hx, hy)], fill="#7d848c", width=max(3, int(14 * s)))
    d.line([(cx, cy), (hx, hy)], fill="#c9cfd6", width=max(2, int(8 * s)))
    d.ellipse((cx - 30 * s, cy - 20 * s, cx + 30 * s, cy + 20 * s), fill="#c9cfd6", outline="#4a4f55", width=lw)
    d.ellipse((cx - 18 * s, cy - 12 * s, cx + 6 * s, cy + 2 * s), fill="#eef2f6")


def belt(d, x, y, s, t, x1=None, y1=None, buckle=True):
    """One seat-belt strap from the shoulder anchor (x, y) across the chest to the buckle at (x1, y1)."""
    x1 = x + 160 * s if x1 is None else x1
    y1 = y + 260 * s if y1 is None else y1
    w = max(6, int(34 * s))
    d.line([(x, y), (x1, y1)], fill="#22252b", width=w)
    ang = math.atan2(y1 - y, x1 - x)
    ox, oy = -math.sin(ang) * w * 0.32, math.cos(ang) * w * 0.32
    d.line([(x + ox, y + oy), (x1 + ox, y1 + oy)], fill="#3a3f48", width=max(2, w // 4))
    d.line([(x - ox * 1.4, y - oy * 1.4), (x1 - ox * 1.4, y1 - oy * 1.4)], fill="#101215", width=max(1, w // 8))
    if buckle:
        d.rounded_rectangle((x1 - 20 * s, y1 - 14 * s, x1 + 20 * s, y1 + 14 * s), int(5 * s), fill="#b9bec6", outline="#2a2a2a", width=max(1, int(3 * s)))
        d.rectangle((x1 - 26 * s, y1 + 12 * s, x1 + 26 * s, y1 + 40 * s), fill="#1b1d22", outline="#2a2a2a", width=max(1, int(3 * s)))
        d.rectangle((x1 - 12 * s, y1 + 18 * s, x1 + 12 * s, y1 + 26 * s), fill="#c0392b")


def airbag(d, cx, cy, s, t, k=1.0):
    """A front airbag bursting out of the dashboard at (cx, cy): white cushion growing with k (0..1, or animated
    when k is None over the first 0.3 s), fold creases, powder puff."""
    if k is None:
        k = min(1.0, t / 0.3)
    r = 230 * s * (0.25 + 0.75 * k)
    d.ellipse((cx - r * 1.1 - 20 * s, cy - r - 20 * s, cx + r * 1.1 + 20 * s, cy + r * 0.8 + 20 * s), fill=(240, 240, 240, int(90 * k)))
    d.ellipse((cx - r * 1.1, cy - r, cx + r * 1.1, cy + r * 0.8), fill="#f4f4f2", outline="#7a7a7a", width=max(2, int(5 * s)))
    d.ellipse((cx - r * 0.8, cy - r * 0.8, cx + r * 0.2, cy - r * 0.1), fill="#ffffff")
    for i in range(4):
        a = -2.4 + i * 0.6
        d.arc((cx - r * 0.7, cy - r * 0.6, cx + r * 0.7, cy + r * 0.5), math.degrees(a) + 180, math.degrees(a) + 230, fill="#b9b9b9", width=max(2, int(4 * s)))
    d.rectangle((cx - 70 * s, cy + r * 0.7, cx + 70 * s, cy + r * 0.8 + 30 * s), fill="#2a2a2a")


def booster(d, cx, by, s, t, colour="#c0392b"):
    """High-back child booster seat on the rear bench (draw it before the child): red shell with side wings, grey
    padding, belt guide, cushion; by = seat cushion line."""
    lw = max(2, int(5 * s))
    d.rounded_rectangle((cx - 120 * s, by - 380 * s, cx + 120 * s, by), int(40 * s), fill=colour, outline=O, width=lw)
    d.rounded_rectangle((cx - 90 * s, by - 350 * s, cx + 90 * s, by - 30 * s), int(30 * s), fill="#5a5f68", outline=O, width=max(1, lw // 2))
    for side in (-1, 1):  # head wings
        d.rounded_rectangle((cx + side * 150 * s - 34 * s, by - 380 * s, cx + side * 150 * s + 34 * s, by - 240 * s), int(16 * s), fill=colour, outline=O, width=lw)
        d.rectangle((cx + side * 112 * s - 14 * s, by - 200 * s, cx + side * 112 * s + 14 * s, by - 180 * s), fill="#1b1b1b")  # belt guide
    d.line([(cx - 70 * s, by - 330 * s), (cx - 70 * s, by - 60 * s)], fill=(255, 255, 255, 60), width=max(2, int(8 * s)))
    d.rounded_rectangle((cx - 140 * s, by - 60 * s, cx + 140 * s, by + 20 * s), int(20 * s), fill=colour, outline=O, width=lw)


def charpai(d, cx, by, s, t, w=560):
    """A village charpai (woven cot) seen from the front, slightly from above: turned wooden legs, side rails,
    jute weave in a diagonal pattern, shadow; by = floor line. A lying actor goes on top (draw it after)."""
    lw = max(2, int(5 * s))
    hw = w * s / 2
    top, depth = by - 150 * s, 70 * s
    d.ellipse((cx - hw - 30 * s, by - 16 * s, cx + hw + 30 * s, by + 14 * s), fill=(0, 0, 0, 60))
    for lx in (cx - hw + 10 * s, cx + hw - 34 * s):  # legs
        d.rounded_rectangle((lx, top - 10 * s, lx + 24 * s, by), int(8 * s), fill="#6b4426", outline=O, width=lw)
        for yy in (top + 40 * s, top + 90 * s):
            d.ellipse((lx - 4 * s, yy - 8 * s, lx + 28 * s, yy + 8 * s), fill="#7d5230", outline=O, width=max(1, lw // 2))
    weave = [(cx - hw, top - depth), (cx + hw, top - depth), (cx + hw, top), (cx - hw, top)]
    d.polygon(weave, fill="#d9c08a")
    step = 22 * s
    k = -depth
    while k < 2 * hw + depth:
        x0 = cx - hw + k
        d.line([(max(cx - hw, x0), top - depth + max(0, cx - hw - x0)), (min(cx + hw, x0 + depth), top - max(0, x0 + depth - cx - hw))], fill="#a8884c", width=max(1, int(3 * s)))
        k += step
    d.rectangle((cx - hw - 6 * s, top - depth - 8 * s, cx + hw + 6 * s, top - depth + 6 * s), fill="#8a5a32", outline=O, width=lw)
    d.rectangle((cx - hw - 10 * s, top - 6 * s, cx + hw + 10 * s, top + 18 * s), fill="#8a5a32", outline=O, width=lw)
    d.line([(cx - hw, top + 2 * s), (cx + hw, top + 2 * s)], fill="#b07a48", width=max(1, int(4 * s)))


def register(L):
    L._BG["h-colony-road"] = lambda: bg_colony("colony")
    L._BG["h-school-gate"] = lambda: bg_colony("school")
    L._BG["h-market"] = lambda: bg_colony("market")
    L._BG["h-aangan"] = lambda: bg_aangan(False)
    L._BG["h-aangan-night"] = lambda: bg_aangan(True)
    L.LPROPS["h-schoolbus"] = schoolbus
    L.LPROPS["h-scorpion"] = scorpion
    L.LPROPS["h-juti"] = juti
    L.LPROPS["h-ors"] = ors
    L.LPROPS["h-cola"] = cola
    L.LPROPS["h-spoon"] = spoon
    L.LPROPS["h-belt"] = belt
    L.LPROPS["h-airbag"] = airbag
    L.LPROPS["h-booster"] = booster
    L.LPROPS["h-charpai"] = charpai
