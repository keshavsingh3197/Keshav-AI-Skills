"""Batch f assets (RK-62..RK-66): bedroom, kitchen sink, city junction, monsoon waterfall (clear / muddy), temple-fair
gate; props: almirah (front / side, tips over), TV on a stand, cola bottle, phenyl can, scooter (side / top), lorry
from the top with its blind zones, a truck mirror close-up, muddy flood water, waterfall streaks, barricade railing,
a dense crowd and a chappal.

Prop opts that change over a scene accept a 4-tuple (from, to, t0, t1): value goes from -> to between t0 and t1 seconds.
"""
import math
import random

from PIL import Image, ImageDraw

import engine as E

O = "#141414"
LW, LH = 1920, 1080


# ----------------------------------------------------------------------------------------------- helpers
def _sh(c, k):
    """Lighter (k > 1) or darker (k < 1) #rrggbb."""
    h = c.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    if k >= 1:
        r, g, b = (int(v + (255 - v) * (k - 1)) for v in (r, g, b))
    else:
        r, g, b = (int(v * k) for v in (r, g, b))
    return "#%02x%02x%02x" % tuple(max(0, min(255, v)) for v in (r, g, b))


def _rgb(c):
    h = c.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _at(v, t):
    """4-tuple (a0, a1, t0, t1) -> value at time t (smoothstep); anything else is returned as is."""
    if isinstance(v, tuple) and len(v) == 4:
        a0, a1, t0, t1 = v
        u = min(1.0, max(0.0, (t - t0) / max(0.01, t1 - t0)))
        u = u * u * (3 - 2 * u)
        return a0 + (a1 - a0) * u
    if isinstance(v, tuple) and len(v) == 2:  # engine-style pair without timing: hold the end value
        return v[1]
    return v


def _grad(d, x0, y0, x1, y1, top, bottom, step=4):
    a, b = _rgb(top), _rgb(bottom)
    h = max(1, y1 - y0)
    for y in range(int(y0), int(y1), step):
        k = (y - y0) / h
        d.rectangle((x0, y, x1, y + step), fill=tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3)))


class Pen:
    """Local units -> frame: origin at (cx, by), scale s, optional rotation `ang` (deg, clockwise) about a local pivot,
    optional mirror. Every shape is a polygon so rotation is exact."""

    def __init__(self, d, cx, by, s, ang=0.0, pivot=(0.0, 0.0), flip=False):
        self.d, self.cx, self.by, self.s = d, cx, by, s
        self.c, self.sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        self.px, self.py = pivot
        self.fx = -1 if flip else 1

    def T(self, x, y):
        x, y = x - self.px, y - self.py
        X, Y = x * self.c - y * self.sn, x * self.sn + y * self.c
        return (self.cx + (X + self.px) * self.s * self.fx, self.by + (Y + self.py) * self.s)

    def W(self, w):
        return max(1, int(round(w * self.s)))

    def poly(self, pts, fill, outline=O, w=5):
        self.d.polygon([self.T(x, y) for x, y in pts], fill=fill, outline=outline, width=self.W(w) if outline else 0)

    def rect(self, x0, y0, x1, y1, fill, outline=O, w=5):
        self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, outline, w)

    def rrect(self, x0, y0, x1, y1, r, fill, outline=O, w=5, n=5):
        pts = []
        for (cx, cy, a0) in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
            for i in range(n + 1):
                a = math.radians(a0 + 90 * i / n)
                pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        self.poly(pts, fill, outline, w)

    def ell(self, cx, cy, rx, ry, fill, outline=O, w=5, n=28):
        self.poly([(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)],
                  fill, outline, w)

    def line(self, pts, fill, w=5):
        self.d.line([self.T(x, y) for x, y in pts], fill=fill, width=self.W(w), joint="curve")


# =========================================================================== backgrounds
def bg_bedroom():
    """Kids' bedroom, afternoon: peach wall with a dado band, a window with patterned curtains and sunlight, a single
    bed with a quilt and pillows on the right, wall clock, drawings taped on the wall, a study corner shelf, tiled
    floor with skirting. Left third kept clear for the almirah prop (stands against the wall, base ~ y 860)."""
    im = Image.new("RGB", (LW, LH), "#e8b894")
    d = ImageDraw.Draw(im, "RGBA")
    _grad(d, 0, 0, LW, 800, "#f1c7a3", "#dca983")
    d.rectangle((0, 560, LW, 800), fill="#d39f7c")  # dado band
    d.rectangle((0, 552, LW, 568), fill="#f6dcc4")  # dado rail
    d.line([(0, 568), (LW, 568)], fill="#b88364", width=3)
    for x in range(0, LW, 46):  # subtle texture on the dado
        d.line([(x, 572), (x, 800)], fill=(150, 100, 70, 40), width=2)
    # floor: light tiles in perspective, skirting
    d.rectangle((0, 800, LW, LH), fill="#cbbfae")
    for i in range(9):
        y = 800 + (i * i) * 4 + i * 14
        d.line([(0, y), (LW, y)], fill="#b2a693", width=2)
    for x in range(-900, LW + 900, 170):
        d.line([(960 + (x - 960) * 0.55, 800), (x, LH)], fill="#b2a693", width=2)
    d.rectangle((0, 786, LW, 808), fill="#8a5a3c")
    d.line([(0, 786), (LW, 786)], fill="#b07a55", width=3)
    # window with sunlight, grill and curtains
    wx0, wy0, wx1, wy1 = 760, 150, 1180, 500
    d.rectangle((wx0 - 22, wy0 - 22, wx1 + 22, wy1 + 30), fill="#f4ede2", outline="#8a7a66", width=4)  # frame
    _grad(d, wx0, wy0, wx1, wy1, "#8fcbf0", "#d7eefb")
    for bx, bw, bh in ((780, 80, 170), (880, 110, 230), (1010, 70, 140), (1090, 80, 200)):
        d.rectangle((bx, wy1 - bh, bx + bw, wy1), fill="#d9d2c4", outline="#a89f8e", width=2)
        for yy in range(wy1 - bh + 16, wy1 - 10, 30):
            d.rectangle((bx + 10, yy, bx + bw - 10, yy + 12), fill="#b6c9d6")
    for x in range(wx0, wx1 + 1, 42):  # grill
        d.line([(x, wy0), (x, wy1)], fill="#4a4a4a", width=4)
    d.line([(wx0, (wy0 + wy1) // 2), (wx1, (wy0 + wy1) // 2)], fill="#4a4a4a", width=4)
    d.rectangle((wx0 - 30, wy1 + 20, wx1 + 30, wy1 + 40), fill="#e6dccb", outline="#8a7a66", width=3)  # sill
    d.rectangle((wx0 - 120, 110, wx1 + 120, 124), fill="#7a5a3a")  # curtain rod
    for side in (-1, 1):
        x_in = wx0 + 40 if side < 0 else wx1 - 40
        x_out = wx0 - 110 if side < 0 else wx1 + 110
        pts = [(x_out, 120), (x_in, 120)] + [(x_in + side * 0 - side * 20 * math.sin(k / 3), 120 + k * 24) for k in range(1, 18)] + [(x_out, 540)]
        d.polygon(pts, fill="#3f8f8a", outline="#22524f")
        for k in range(4):
            fx_ = x_out + (x_in - x_out) * (k + 0.5) / 4
            d.line([(fx_, 126), (fx_, 536)], fill="#2f6f6b", width=4)
        for k in range(6):
            for j in range(4):
                fx_ = x_out + (x_in - x_out) * (j + 0.5) / 4
                d.ellipse((fx_ - 6, 160 + k * 62, fx_ + 6, 172 + k * 62), fill="#f2d16b")
    d.polygon([(wx0, wy1 + 40), (wx1, wy1 + 40), (wx1 + 260, 1000), (wx0 - 160, 1000)], fill=(255, 240, 200, 38))  # sunlight
    # wall clock (3:10) and drawings
    d.ellipse((1310, 130, 1430, 250), fill="#fbf6ea", outline="#3a2a20", width=8)
    for k in range(12):
        a = math.radians(k * 30)
        d.line([(1370 + 48 * math.cos(a), 190 + 48 * math.sin(a)), (1370 + 54 * math.cos(a), 190 + 54 * math.sin(a))], fill="#3a2a20", width=3)
    d.line([(1370, 190), (1370 + 44 * math.cos(math.radians(-30)), 190 + 44 * math.sin(math.radians(-30)))], fill="#222", width=5)
    d.line([(1370, 190), (1370 + 30 * math.cos(math.radians(5)), 190 + 30 * math.sin(math.radians(5)))], fill="#222", width=8)
    for x0, y0, col in ((560, 250, "#fff8e6"), (1480, 300, "#eef7ff")):
        d.polygon([(x0, y0), (x0 + 130, y0 - 6), (x0 + 136, y0 + 100), (x0 + 4, y0 + 106)], fill=col, outline="#9a8a76")
        d.ellipse((x0 + 20, y0 + 16, x0 + 60, y0 + 56), fill="#f2b134")  # sun
        d.polygon([(x0 + 60, y0 + 96), (x0 + 95, y0 + 40), (x0 + 130, y0 + 96)], fill="#5aa05a")
        d.rectangle((x0 + 55, y0 - 8, x0 + 75, y0 + 4), fill=(240, 240, 200, 180))  # tape
    # study shelf on the wall above the bed head
    d.rectangle((1500, 470, 1860, 490), fill="#9a6a44", outline="#5a3a22", width=3)
    for i, (w, h, c) in enumerate(((26, 70, "#c0392b"), (22, 60, "#2980b9"), (30, 76, "#27ae60"), (24, 58, "#8e44ad"), (28, 66, "#f39c12"))):
        bx = 1520 + i * 34
        d.rectangle((bx, 470 - h, bx + w, 470), fill=c, outline="#222", width=2)
    d.ellipse((1760, 420, 1820, 470), fill="#e6d3a0", outline="#7a5a3a", width=3)  # globe
    # bed (right): headboard, mattress, quilt, pillows, legs
    d.rounded_rectangle((1440, 520, 1500, 900), 12, fill="#7a4a2a", outline="#3a2414", width=5)  # headboard post
    d.rounded_rectangle((1460, 560, 1920, 640), 20, fill="#8a5a36", outline="#3a2414", width=5)  # headboard
    d.rectangle((1460, 700, 1920, 780), fill="#f4efe6", outline="#7a6a5a", width=4)  # mattress
    d.polygon([(1560, 690), (1920, 690), (1920, 820), (1540, 820)], fill="#d9536f", outline="#7a2a3a")  # quilt
    for k in range(6):
        d.line([(1580 + k * 60, 694), (1560 + k * 64, 816)], fill="#c0435d", width=3)
    for k in range(5):
        for j in range(2):
            d.ellipse((1600 + k * 64, 720 + j * 44, 1614 + k * 64, 734 + j * 44), fill="#f6d36b")
    d.rounded_rectangle((1490, 650, 1640, 710), 26, fill="#fdfaf2", outline="#9a8a76", width=4)  # pillow
    d.rectangle((1460, 780, 1920, 840), fill="#6b4024", outline="#3a2414", width=5)  # bed frame
    for lx in (1480, 1880):
        d.rectangle((lx, 840, lx + 24, 900), fill="#5a361e")
    d.ellipse((1450, 890, 1940, 920), fill=(0, 0, 0, 50))
    # soft shadow line where the almirah will stand
    d.rectangle((0, 0, LW, 6), fill="#c99a76")
    return im


def bg_sink():
    """Kitchen sink corner, afternoon: pale green tiles, steel sink in a black granite counter with a swan-neck tap and
    a dish rack, a small window above the sink, a high wall cabinet (with padlock) on the right, an under-sink cabinet
    with one door open (pipes inside), a fridge on the left edge, stone floor."""
    im = Image.new("RGB", (LW, LH), "#d7e6dc")
    d = ImageDraw.Draw(im, "RGBA")
    for y in range(0, 640, 72):
        for x in range(0, LW, 72):
            d.rectangle((x, y, x + 70, y + 70), fill="#d9e9df", outline="#b9cfc1", width=2)
            d.line([(x + 6, y + 6), (x + 30, y + 6)], fill=(255, 255, 255, 90), width=3)
    for x in range(0, LW, 72 * 3):  # a decorative row
        d.rectangle((x + 72, 432, x + 142, 502), fill="#7fb39a", outline="#b9cfc1", width=2)
        d.ellipse((x + 92, 452, x + 122, 482), fill="#f2e6b0")
    d.rectangle((0, 840, LW, LH), fill="#8d8478")  # floor
    for x in range(-600, LW + 600, 200):
        d.line([(960 + (x - 960) * 0.6, 840), (x, LH)], fill="#7a7266", width=3)
    for y in (880, 940, 1020):
        d.line([(0, y), (LW, y)], fill="#7a7266", width=3)
    # window above the sink
    d.rectangle((720, 110, 1100, 380), fill="#f1ece1", outline="#7d7262", width=5)
    _grad(d, 740, 130, 1080, 360, "#9fd4f2", "#e3f3fb")
    d.ellipse((960, 160, 1040, 240), fill="#fff2b0")
    d.line([(910, 130), (910, 360)], fill="#7d7262", width=8)
    d.rectangle((700, 376, 1120, 398), fill="#e9e2d3", outline="#7d7262", width=3)
    d.rounded_rectangle((760, 330, 800, 378), 8, fill="#c0392b", outline="#222", width=3)  # dish soap
    d.rounded_rectangle((812, 344, 852, 378), 6, fill="#f2c94c", outline="#222", width=3)  # scrub
    # high wall cabinet with padlock (right)
    d.rectangle((1300, 90, 1760, 360), fill="#a8794e", outline="#4a2f18", width=6)
    d.line([(1530, 90), (1530, 360)], fill="#4a2f18", width=5)
    for x0 in (1320, 1550):
        d.rectangle((x0, 110, x0 + 190, 340), outline="#c99a6c", width=4)
    d.rectangle((1510, 200, 1520, 250), fill="#d0d0d0", outline="#222", width=2)
    d.rectangle((1540, 200, 1550, 250), fill="#d0d0d0", outline="#222", width=2)
    d.arc((1512, 232, 1548, 268), 180, 360, fill="#8a8a8a", width=6)  # padlock shackle
    d.rounded_rectangle((1506, 250, 1554, 292), 6, fill="#d4a017", outline="#222", width=3)  # padlock body
    d.ellipse((1525, 262, 1535, 272), fill="#222")
    d.rectangle((1290, 360, 1770, 372), fill=(0, 0, 0, 40))
    # counter: granite top + cabinets below
    d.rectangle((300, 560, LW, 600), fill="#2b2b30", outline="#111", width=5)
    rnd = random.Random(5)
    for _ in range(160):
        x, y = rnd.randint(305, LW - 5), rnd.randint(565, 595)
        d.ellipse((x, y, x + 3, y + 2), fill=rnd.choice(["#555", "#888", "#1a1a1a"]))
    d.rectangle((300, 600, LW, 850), fill="#c89f74", outline="#5a3a22", width=5)
    for x0 in range(300, LW, 260):
        d.rectangle((x0 + 12, 616, x0 + 248, 834), outline="#9a7450", width=4)
        d.rounded_rectangle((x0 + 220, 690, x0 + 232, 760), 4, fill="#d8d8d8", outline="#333", width=2)
    # under-sink cabinet (x 820..1080) with its left door swung open, dark inside, S-trap pipes
    d.rectangle((820, 612, 1080, 838), fill="#2a221c")
    d.rectangle((820, 612, 1080, 640), fill="#3a3028")
    d.line([(950, 600), (950, 680), (930, 710), (950, 740), (990, 740), (1040, 740), (1080, 740)], fill="#b8bcc2", width=14)
    d.line([(950, 600), (950, 680), (930, 710), (950, 740), (990, 740), (1040, 740), (1080, 740)], fill="#e1e4e8", width=4)
    d.rectangle((820, 800, 1080, 838), fill="#4a3a2c")  # cabinet floor
    d.polygon([(820, 612), (720, 590), (720, 860), (820, 838)], fill="#d8b085", outline="#5a3a22")  # open door
    d.rounded_rectangle((736, 700, 748, 770), 4, fill="#d8d8d8", outline="#333", width=2)
    # sink basin + tap + dish rack
    d.rounded_rectangle((760, 548, 1100, 572), 10, fill="#c9cdd3", outline="#555", width=4)
    d.rounded_rectangle((790, 552, 1070, 568), 8, fill="#8e949b")
    d.line([(930, 548), (930, 460), (960, 430), (1000, 440), (1000, 470)], fill="#c9cdd3", width=14)
    d.line([(930, 548), (930, 460), (960, 430), (1000, 440), (1000, 470)], fill="#eef0f2", width=4)
    d.rounded_rectangle((900, 520, 960, 550), 6, fill="#b0b5bb", outline="#444", width=3)
    d.rectangle((1150, 500, 1330, 560), outline="#9aa0a8", width=5)  # dish rack
    for k in range(6):
        d.ellipse((1160 + k * 28, 430, 1206 + k * 28, 556), fill="#eef1f4", outline="#7a8088", width=3)
    d.rounded_rectangle((1380, 490, 1440, 560), 10, fill="#e9eef2", outline="#555", width=3)  # steel glass
    # fridge at the left edge
    d.rounded_rectangle((-40, 160, 260, 860), 24, fill="#cfd6dc", outline="#555", width=6)
    d.line([(-40, 420), (260, 420)], fill="#8a939b", width=5)
    d.rounded_rectangle((220, 240, 236, 380), 6, fill="#8a939b", outline="#444", width=2)
    d.rounded_rectangle((220, 460, 236, 640), 6, fill="#8a939b", outline="#444", width=2)
    d.rectangle((40, 220, 120, 300), fill="#f2d16b", outline="#555", width=2)  # magnets / notes
    d.ellipse((150, 250, 190, 290), fill="#e74c3c", outline="#555", width=2)
    d.rectangle((260, 160, 280, 860), fill=(0, 0, 0, 50))
    return im


def bg_junction():
    """City junction by day, seen from the far footpath: shops with painted signboards, a side lane opening between
    them, a traffic signal and a lamp post, black-yellow kerb, a zebra crossing and lane markings on the road."""
    im = Image.new("RGB", (LW, LH), "#9cc8e6")
    d = ImageDraw.Draw(im, "RGBA")
    _grad(d, 0, 0, LW, 420, "#7fb6e0", "#d8ecf6")
    for cx, cy in ((300, 120), (1180, 90), (1600, 150)):  # clouds
        for dx, r in ((-60, 40), (0, 56), (60, 42), (110, 30)):
            d.ellipse((cx + dx - r, cy - r, cx + dx + r, cy + r), fill=(255, 255, 255, 200))
    # far buildings
    rnd = random.Random(11)
    for x0 in range(-40, LW, 150):
        h = rnd.randint(120, 260)
        d.rectangle((x0, 420 - h, x0 + 140, 430), fill=rnd.choice(["#c8bfb0", "#b9b0a2", "#d4c9b7"]), outline="#8a8274", width=3)
        for yy in range(420 - h + 20, 410, 40):
            for xx in range(x0 + 14, x0 + 130, 36):
                d.rectangle((xx, yy, xx + 20, yy + 22), fill="#7d97ad")
    # shop row (two blocks with the side lane between them at x 860..1140)
    shops = [(0, 300, "#e0b45a", "MEDICAL", "#1f7a3a"), (300, 560, "#d9715a", "CHAI NASHTA", "#7a2a1a"),
             (560, 860, "#7fa7c9", "HARDWARE", "#1f3f6a"), (1140, 1460, "#c9a0d4", "MOBILE", "#4a1f6a"),
             (1460, 1920, "#e6cf7a", "KIRANA STORE", "#6a4a10")]
    for x0, x1, col, name, ink in shops:
        d.rectangle((x0, 330, x1, 720), fill=_sh(col, 0.9), outline="#5a4a3a", width=4)
        d.rectangle((x0, 330, x1, 410), fill=col, outline="#5a4a3a", width=4)  # signboard band
        d.rectangle((x0 + 10, 342, x1 - 10, 398), fill="#fbf4e2", outline=ink, width=4)
        d.text(((x0 + x1) / 2, 370), name, font=E.F("ariblk.ttf", 34 if x1 - x0 > 300 else 28), fill=ink, anchor="mm")
        d.rectangle((x0 + 20, 450, x1 - 20, 720), fill="#3a3430")  # open shop front
        for k in range(3):  # shelves with goods
            yy = 490 + k * 70
            d.rectangle((x0 + 30, yy + 40, x1 - 30, yy + 48), fill="#7a5a3a")
            for xx in range(x0 + 40, x1 - 50, 34):
                d.rectangle((xx, yy + 8, xx + 24, yy + 40), fill=rnd.choice(["#e74c3c", "#3498db", "#f1c40f", "#2ecc71", "#ecf0f1"]))
        d.polygon([(x0 + 10, 410), (x1 - 10, 410), (x1 + 10, 450), (x0 - 10, 450)], fill="#c0392b" if x0 % 600 else "#2471a3")  # awning
        for xx in range(x0, x1, 40):
            d.line([(xx, 410), (xx - 4, 450)], fill=(255, 255, 255, 90), width=8)
    # side lane between the blocks, receding
    d.polygon([(860, 720), (1140, 720), (1060, 450), (940, 450)], fill="#5a5d64")
    d.rectangle((860, 330, 1140, 450), fill=(0, 0, 0, 0))
    d.line([(1000, 470), (1000, 700)], fill="#f4f4f4", width=4)
    d.rectangle((900, 260, 1100, 300), fill="#2e7d32", outline="#fff", width=3)  # direction board
    d.text((1000, 280), "<- SABZI MANDI", font=E.F("ariblk.ttf", 22), fill="white", anchor="mm")
    d.line([(1000, 300), (1000, 330)], fill="#555", width=6)
    # footpath + kerb + road
    d.rectangle((0, 720, LW, 790), fill="#a59d90")
    for x in range(0, LW, 80):
        d.line([(x, 720), (x - 10, 790)], fill="#8e877b", width=3)
    for i, x in enumerate(range(0, LW, 60)):
        d.rectangle((x, 790, x + 60, 812), fill="#f2c230" if i % 2 else "#1c1c1c")
    d.rectangle((0, 812, LW, LH), fill="#55585f")
    for _ in range(700):
        x, y = rnd.randrange(LW), rnd.randrange(816, LH)
        d.ellipse((x, y, x + 3, y + 2), fill=rnd.choice([(255, 255, 255, 18), (0, 0, 0, 26)]))
    for x in range(0, LW, 200):
        d.rectangle((x, 1010, x + 110, 1022), fill="#f2f2f2")
    for k in range(7):  # zebra crossing near the lane mouth
        d.polygon([(880 + k * 44, 812), (910 + k * 44, 812), (870 + k * 52, 1080), (830 + k * 52, 1080)], fill=(240, 240, 240, 200))
    # traffic signal + lamp post
    sx = 1110
    d.rectangle((sx - 8, 470, sx + 8, 790), fill="#3a3a3a")
    d.rectangle((sx - 14, 776, sx + 14, 792), fill="#2a2a2a")
    d.rounded_rectangle((sx - 38, 470, sx + 38, 640), 12, fill="#222", outline="#111", width=4)
    for k, c in enumerate(("#5a1a1a", "#f2b134", "#1a4a1a")):
        d.ellipse((sx - 20, 482 + k * 52, sx + 20, 522 + k * 52), fill=c, outline="#000", width=2)
        d.chord((sx - 26, 476 + k * 52, sx + 26, 528 + k * 52), 180, 360, fill="#111")
        d.ellipse((sx - 20, 482 + k * 52, sx + 20, 522 + k * 52), fill=c, outline="#000", width=2)
    d.ellipse((sx - 38, 522, sx + 38, 598), fill=(255, 190, 60, 60))
    d.rectangle((260, 300, 274, 790), fill="#4a4a4a")
    d.line([(267, 300), (330, 280)], fill="#4a4a4a", width=10)
    d.rounded_rectangle((316, 270, 380, 292), 8, fill="#ddd", outline="#333", width=3)
    return im


def _waterfall(muddy=False):
    """Monsoon waterfall: misty green hills under a grey sky, a dark layered cliff with the fall pouring into a pool,
    wet mossy rocks sloping from the viewing ledge (left, people stand at feet y ~ 900) down to the pool edge (x 1000-1350,
    feet y ~ 860), a warning board, ferns. muddy=True: darker sky, swollen brown water, floating branches."""
    im = Image.new("RGB", (LW, LH), "#8a9aa0")
    d = ImageDraw.Draw(im, "RGBA")
    if muddy:
        _grad(d, 0, 0, LW, 520, "#3e4650", "#7c8580")
    else:
        _grad(d, 0, 0, LW, 520, "#8fa3b0", "#cfd8d6")
    rnd = random.Random(21 if not muddy else 22)
    for k in range(7 if muddy else 4):  # rain clouds over the hills upstream
        cx, cy = rnd.randint(0, LW), rnd.randint(40, 200)
        for dx in range(-160, 170, 60):
            r = rnd.randint(50, 90)
            d.ellipse((cx + dx - r, cy - r * 0.6, cx + dx + r, cy + r * 0.6), fill=(70, 78, 88, 150) if muddy else (230, 235, 238, 170))
    if muddy:
        for k in range(60):  # distant rain shafts
            x = rnd.randint(1200, LW)
            d.line([(x, 140), (x - 40, 420)], fill=(200, 210, 220, 50), width=2)
    for base, col, amp in ((430, "#7d9a8a", 60), (480, "#5f8a66", 80), (540, "#3f6f45", 70)):  # hills
        pts = [(x, base - amp * (0.5 + 0.5 * math.sin(x / 260 + base))) for x in range(0, LW + 40, 40)]
        d.polygon(pts + [(LW, 700), (0, 700)], fill=col if not muddy else _sh(col, 0.7))
    for y, a in ((400, 70), (470, 60)):  # mist bands
        d.rectangle((0, y, LW, y + 40), fill=(235, 240, 240, a))
    # cliff (center-right), layered rock strata with shading
    cliff = [(1080, 820), (1120, 300), (1240, 160), (1380, 120), (1700, 130), (1860, 220), (1920, 260), (1920, 840)]
    d.polygon(cliff, fill="#4d4a44" if not muddy else "#3a3833")
    def edge_x(y):  # cliff's left edge at height y
        if y >= 300:
            return 1120 - (y - 300) * 40 / 520 + 12
        return 1120 + (300 - y) * 120 / 140 + 12
    for k in range(9):
        y = 230 + k * 66
        y1 = y - 30 + (k % 2) * 16
        d.line([(edge_x(y), y), (1920, y1)], fill="#3a3732", width=6)
        d.line([(edge_x(y + 6), y + 6), (1920, y1 + 6)], fill="#6a665e", width=2)
    d.polygon([(1080, 820), (1120, 300), (1240, 160), (1260, 200), (1170, 380), (1140, 820)], fill="#5e5a52")  # lit edge
    for k in range(40):  # moss and ferns on the cliff
        x, y = rnd.randint(1120, 1900), rnd.randint(180, 760)
        d.ellipse((x, y, x + rnd.randint(30, 70), y + rnd.randint(14, 30)), fill=rnd.choice(["#3f6f3a", "#4f8a45", "#2f5a2c"]))
    # the fall itself
    fall = (1430, 1640)
    wcol, wdark = ("#e9f3f6", "#a9c6d2") if not muddy else ("#b38a5a", "#7a5a36")
    d.polygon([(fall[0] + 20, 130), (fall[1] - 20, 130), (fall[1] + 30, 840), (fall[0] - 30, 840)], fill=wcol)
    for k in range(14):
        x = fall[0] + 10 + k * 15
        d.line([(x, 140), (x + (k - 7) * 3, 836)], fill=wdark, width=4)
    d.polygon([(fall[0] + 20, 130), (fall[1] - 20, 130), (fall[1] - 40, 150), (fall[0] + 40, 150)], fill=_sh(wcol, 1.1) if not muddy else "#c49a6a")
    # pool
    pool = "#4f8ea0" if not muddy else "#7a5634"
    d.polygon([(980, 860), (1300, 830), (1920, 820), (1920, LH), (1180, LH)], fill=pool)
    for k in range(24):
        x, y = rnd.randint(1150, 1900), rnd.randint(860, 1060)
        d.line([(x, y), (x + rnd.randint(40, 120), y)], fill=(255, 255, 255, 70) if not muddy else (210, 170, 120, 90), width=3)
    for k in range(22):  # foam at the base of the fall
        x, y = rnd.randint(fall[0] - 80, fall[1] + 80), rnd.randint(810, 870)
        r = rnd.randint(18, 40)
        d.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), fill=(250, 252, 252, 200) if not muddy else (214, 186, 140, 210))
    if muddy:
        for x, y, a in ((1300, 940, 10), (1640, 1000, -14), (1800, 900, 6)):  # floating branches
            dx, dy = 90 * math.cos(math.radians(a)), 90 * math.sin(math.radians(a))
            d.line([(x - dx, y - dy), (x + dx, y + dy)], fill="#4a3220", width=10)
            d.line([(x, y), (x + 30, y - 30)], fill="#4a3220", width=6)
            d.ellipse((x + 22, y - 44, x + 48, y - 26), fill="#3f6f3a")
    # wet rocks: from the viewing ledge (left) down to the pool edge
    rocks = [(-20, 860, 700, 1090, "#6b665e"), (560, 820, 1000, 960, "#5e5a52"), (880, 830, 1180, 930, "#57534b"),
             (1080, 840, 1320, 900, "#4f4b44"), (-20, 950, 1100, 1100, "#625d55")]
    for x0, y0, x1, y1, col in rocks:
        d.rounded_rectangle((x0, y0, x1, y1), 60, fill=col if not muddy else _sh(col, 0.85), outline="#2e2b27", width=5)
        d.rounded_rectangle((x0 + 30, y0 + 10, x1 - 60, y0 + 34), 14, fill=(255, 255, 255, 46))  # wet sheen
        for k in range(5):
            mx = rnd.randint(x0 + 20, max(x0 + 21, x1 - 80))
            d.ellipse((mx, y0 + 4, mx + rnd.randint(40, 90), y0 + 22), fill=(60, 110, 55, 200))  # moss
    d.polygon([(0, 1000), (LW, 1000), (LW, LH), (0, LH)], fill=(0, 0, 0, 0))
    # ferns on the left edge
    for k in range(9):
        bx, by = rnd.randint(-20, 260), rnd.randint(700, 880)
        for j in range(-3, 4):
            a = math.radians(-90 + j * 22)
            d.line([(bx, by), (bx + 110 * math.cos(a), by + 110 * math.sin(a))], fill="#2f6a2c", width=8)
    # warning board (left)
    d.rectangle((300, 560, 316, 870), fill="#5a4a3a")
    d.rectangle((356, 560, 372, 870), fill="#5a4a3a")
    d.rounded_rectangle((200, 420, 470, 590), 10, fill="#f7f1df", outline="#b3261e", width=9)
    d.text((335, 458), "KHATRA!", font=E.F("impact.ttf", 50), fill="#b3261e", anchor="mm")
    d.text((335, 508), "AAGE JAANA MANA", font=E.F("ariblk.ttf", 22), fill="#111", anchor="mm")
    d.text((335, 540), "FISALAN · TEZ BAHAAV", font=E.F("ariblk.ttf", 18), fill="#111", anchor="mm")
    d.text((335, 568), "VAN VIBHAG", font=E.F("ariblk.ttf", 14), fill="#555", anchor="mm")
    return im


def bg_temple_gate(night=False):
    """Temple fair at dusk (night=True: after dark): temple shikhara with a saffron flag behind, a big painted gate
    with marigold torans narrowing the way in, steel barricade lanes converging on it, stalls and string lights."""
    im = Image.new("RGB", (LW, LH), "#3a2a4a")
    d = ImageDraw.Draw(im, "RGBA")
    if night:
        _grad(d, 0, 0, LW, 640, "#0d0b24", "#3a2350")
    else:
        _grad(d, 0, 0, LW, 640, "#5a3a78", "#f29a5a")
    # temple shikhara (tiered spire) behind the gate
    cx = 960
    d.polygon([(cx - 260, 560), (cx - 210, 300), (cx - 120, 180), (cx, 90), (cx + 120, 180), (cx + 210, 300), (cx + 260, 560)],
              fill="#d98e4a" if not night else "#7a4a2a", outline="#5a2a10")
    for k in range(7):
        y = 200 + k * 52
        hw = 120 + k * 22
        d.line([(cx - hw, y), (cx + hw, y)], fill="#a8602a" if not night else "#5a3a1a", width=6)
    d.polygon([(cx - 260, 560), (cx - 210, 300), (cx - 120, 180), (cx, 90), (cx - 40, 200), (cx - 120, 330), (cx - 180, 560)], fill=(0, 0, 0, 40))
    d.ellipse((cx - 34, 56, cx + 34, 100), fill="#e8b23a", outline="#5a2a10", width=4)  # kalash
    d.line([(cx, 56), (cx, -10)], fill="#5a3a1a", width=5)
    d.polygon([(cx, -6), (cx + 90, 14), (cx, 34)], fill="#ff7a1a", outline="#a83a00")  # flag
    # side stalls
    rnd = random.Random(3)
    for x0, col, name in ((0, "#c0392b", "PRASAD"), (300, "#2471a3", "PHOOL MAALA"), (1460, "#7d3c98", "KHILONE"), (1720, "#16a085", "CHAAT")):
        d.rectangle((x0 + 10, 470, x0 + 250, 760), fill="#3b2a20", outline="#111", width=5)
        d.polygon([(x0 - 10, 480), (x0 + 130, 400), (x0 + 270, 480)], fill=col, outline="#111")
        d.text((x0 + 130, 520), name, font=E.F("impact.ttf", 34), fill="#ffe9a8", anchor="mm")
        for k in range(5):
            d.ellipse((x0 + 30 + k * 44, 600, x0 + 64 + k * 44, 634), fill=rnd.choice(["#f39c12", "#e74c3c", "#f1c40f"]))
    # the gate: two painted pillars, an arch, marigold torans, sign
    for px in (cx - 330, cx + 250):
        d.rectangle((px, 330, px + 80, 780), fill="#e9c27a", outline="#5a2a10", width=6)
        for y in range(350, 770, 60):
            d.rectangle((px + 8, y, px + 72, y + 40), outline="#b3261e", width=4)
        d.rectangle((px - 10, 760, px + 90, 790), fill="#c99a5a", outline="#5a2a10", width=5)
        d.rectangle((px + 52, 330, px + 80, 780), fill=(0, 0, 0, 40))
    d.chord((cx - 330, 210, cx + 330, 470), 180, 360, fill="#e9c27a", outline="#5a2a10", width=8)
    d.chord((cx - 250, 270, cx + 250, 470), 180, 360, fill="#2a1a2a" if not night else "#1a0f1a")
    d.rectangle((cx - 250, 340, cx + 250, 780), fill="#2a1a2a" if not night else "#1a0f1a")  # dark passage beyond
    d.rectangle((cx - 210, 236, cx + 210, 296), fill="#b3261e", outline="#f2d16b", width=5)
    d.text((cx, 266), "DARSHAN DWAAR", font=E.F("ariblk.ttf", 36), fill="#fff3c0", anchor="mm")
    for k in range(13):  # marigold toran
        x = cx - 300 + k * 50
        y = 330 + 26 * math.sin(math.pi * (k % 4) / 3)
        for j in range(4):
            d.ellipse((x - 10, y + j * 22, x + 10, y + j * 22 + 20), fill="#ff9f1a" if j % 2 else "#ffd23f", outline="#a8600a", width=2)
        d.polygon([(x - 8, y + 88), (x + 8, y + 88), (x, y + 108)], fill="#2e8b3e")
    d.rectangle((0, 780, LW, LH), fill="#6a5238" if not night else "#3a2c20")
    for _ in range(60):
        x, y = rnd.randint(0, LW), rnd.randint(790, LH)
        d.ellipse((x, y, x + 9, y + 5), fill="#57432e" if not night else "#2c2118")
    for _ in range(30):  # marigold petals on the ground
        x, y = rnd.randint(0, LW), rnd.randint(800, LH)
        d.ellipse((x, y, x + 7, y + 5), fill="#ff9f1a")
    # steel barricade lanes converging on the gate
    for side in (-1, 1):
        for k in range(3):
            xa = cx + side * (260 + k * 260)
            xb = cx + side * (180 + k * 30)
            for yy, ww in ((0, 8), (34, 6)):
                d.line([(xa, 1000 - yy), (xb, 780 - yy * 0.4)], fill="#b8bcc2", width=ww)
            for u in range(6):
                f = u / 5
                d.line([(xa + (xb - xa) * f, 1000 + (780 - 1000) * f), (xa + (xb - xa) * f, 1000 + (780 - 1000) * f - 50 * (1 - f * 0.6))],
                       fill="#9aa0a8", width=5)
    # string lights
    for k in range(3):
        pts = [(x, 140 + k * 60 + 40 * math.sin(x / 280 + k)) for x in range(0, LW + 40, 40)]
        d.line(pts, fill="#222", width=2)
        for x, y in pts[::2]:
            d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=rnd.choice(["#ffd23f", "#ff6b6b", "#7fe3ff", "#a5ff7f"]))
    return im


# =========================================================================== props
def almirah(d, cx, by, s, t, view="front", drawers=0.0, tip=0.0, dir=1, strap=False, top=None, colour="#6f8a80"):
    """Tall steel almirah (Godrej style), base centre at (cx, by), 1000 units tall.
    view="front": double doors over three drawers, 3/4 side panel for depth. view="side": seen from the side with the
    front facing `dir`; open drawers stick out of the front; tip (0..1, or a timed 4-tuple) rotates it forward about the
    front-bottom edge up to ~80 degrees. drawers 0..1 = how far the drawers are pulled out. strap=True: wall anchor
    bracket + strap. top="dabba": steel tin of laddoos on top; top="remote" a TV remote."""
    tip, drawers = _at(tip, t), _at(drawers, t)
    col, dk, lt = colour, _sh(colour, 0.7), _sh(colour, 1.25)
    if view == "side":
        dep = 300
        ang = 90 * tip
        p = Pen(d, cx, by, s, ang=ang * (1 if dir > 0 else -1) * 1, pivot=(dep / 2 * (1 if dir > 0 else -1), 0))
        f = 1 if dir > 0 else -1
        if tip < 0.02:
            d.ellipse((cx - (dep / 2 + 40) * s, by - 12 * s, cx + (dep / 2 + 40) * s, by + 12 * s), fill=(0, 0, 0, 70))
        bx0, bx1 = -dep / 2, dep / 2
        p.rect(bx0, -1000, bx1, -40, col, O, 6)  # side panel
        p.rect(bx0 + 14, -980, bx1 - 14, -60, None, _sh(col, 0.82), 3)  # pressed panel line
        for k in range(6):  # side vents
            p.line([(bx0 + 70, -900 + k * 16), (bx1 - 70, -900 + k * 16)], _sh(col, 0.6), 4)
        p.poly([(bx0 + 14, -980), (bx0 + 40, -980), (bx0 + 40, -60), (bx0 + 14, -60)], (255, 255, 255, 40), None)
        p.line([(bx0 + 14, -430), (bx1 - 14, -430)], _sh(col, 0.75), 4)
        p.poly([(bx0, -1000), (bx1, -1000), (bx1, -990), (bx0, -990)], lt, None)
        p.rect(bx0 + 10, -40, bx1 - 10, 0, "#3a3a3a", O, 4)  # plinth
        fr = bx1 if f > 0 else bx0
        p.rect(fr - 8 * f if f > 0 else fr, -1000, fr if f > 0 else fr + 8, -40, dk, None)  # front edge (door thickness)
        for k in range(3):  # drawers stick out of the front
            y0, y1 = -400 + k * 120, -300 + k * 120
            out = drawers * 170 * f
            if abs(out) > 2:
                xa, xb = (fr, fr + out) if f > 0 else (fr + out, fr)
                p.rect(xa, y0 + 6, xb, y1 - 6, _sh(col, 0.9), O, 5)
                p.rect(xa, y0 + 6, xb, y0 + 18, "#2b2b2b", None)  # dark inside rim
                fx_ = fr + out
                p.rect(fx_ - 6 if f > 0 else fx_, y0, fx_ if f > 0 else fx_ + 6, y1, dk, O, 4)  # drawer front edge
                p.rect(fx_ - 2 * f if f > 0 else fx_ - 14, (y0 + y1) / 2 - 8, fx_ + 14 if f > 0 else fx_ + 2, (y0 + y1) / 2 + 8, "#cfd3d8", O, 3)
        if top == "dabba" and tip < 0.5:
            p.rrect(-90, -1110, 60, -1000, 10, "#c9ced6", O, 5)
            p.rect(-96, -1124, 66, -1104, "#e6e9ee", O, 4)
            p.line([(-80, -1080), (50, -1080)], "#9aa0a8", 3)
        elif top == "remote" and tip < 0.5:
            p.rrect(-60, -1020, 70, -1000, 6, "#222", O, 3)
        if strap:
            bk = bx0 if f > 0 else bx1
            p.rect(bk - 4 * f if f > 0 else bk - 4, -1010, bk + 60 * f if f > 0 else bk, -990, "#9aa0a8", O, 3)
            p.line([(bk, -1000), (bk - 90 * f, -1060)], "#2f6fd6", 9)  # strap to the wall
            p.rect(bk - 110 * f - 8 if f > 0 else bk + 90, -1080, bk - 90 * f if f > 0 else bk + 110 + 8, -1040, "#7a7f86", O, 3)
        return
    # front view
    p = Pen(d, cx, by, s, ang=30 * tip * dir, pivot=(210 * dir, 0))
    if tip < 0.02:
        d.ellipse((cx - 250 * s, by - 14 * s, cx + 290 * s, by + 14 * s), fill=(0, 0, 0, 70))
    p.poly([(210, -1000), (260, -1030), (260, -60), (210, -40)], dk)  # side panel (depth)
    p.poly([(-210, -1000), (-160, -1030), (260, -1030), (210, -1000)], lt)  # top surface
    p.rect(-210, -1000, 210, -40, col, O, 6)
    p.rect(-200, -990, 0, -430, col, O, 4)  # doors
    p.rect(0, -990, 200, -430, col, O, 4)
    for x0 in (-180, 20):  # pressed panels on the doors
        p.rect(x0, -960, x0 + 160, -470, None, _sh(col, 0.85), 3)
        p.line([(x0 + 8, -952), (x0 + 152, -952)], lt, 3)
    p.rrect(-26, -760, -10, -650, 4, "#d9dde2", O, 3)  # handles
    p.rrect(10, -760, 26, -650, 4, "#d9dde2", O, 3)
    p.ell(18, -620, 9, 9, "#c9a227", O, 2)  # keyhole
    p.line([(-40, -990), (-40, -430)], (255, 255, 255, 60), 6)  # sheen
    for k in range(3):
        y0, y1 = -420 + k * 125, -305 + k * 125
        o = drawers * 40
        p.rect(-200, y0 + o * 0.4, 200, y1 + o * 0.4, _sh(col, 0.95), O, 4)
        if o > 1:
            p.poly([(-200, y0 + o * 0.4), (200, y0 + o * 0.4), (180, y0 - o * 0.6), (-180, y0 - o * 0.6)], "#2b2b2b", O, 3)
        p.rrect(-50, (y0 + y1) / 2 - 10 + o * 0.4, 50, (y0 + y1) / 2 + 10 + o * 0.4, 6, "#d9dde2", O, 3)
    p.rect(-200, -40, 200, 0, "#3a3a3a", O, 4)
    if top == "dabba":
        p.rrect(-80, -1140, 70, -1010, 12, "#c9ced6", O, 5)
        p.rect(-86, -1156, 76, -1132, "#e6e9ee", O, 4)
        p.line([(-70, -1060), (60, -1060)], "#9aa0a8", 3)
        for k in range(3):
            p.ell(-40 + k * 40, -1168, 18, 14, "#f2a33a", O, 3)  # a laddoo peeking
    elif top == "remote":
        p.rrect(-60, -1030, 70, -1008, 6, "#222", O, 3)
    if strap:
        for sx in (-150, 150):
            p.rect(sx - 24, -1046, sx + 24, -1020, "#9aa0a8", O, 3)  # L-bracket
            p.line([(sx, -1040), (sx + 20, -1090)], "#2f6fd6", 8)


def tvstand(d, cx, by, s, t, tip=0.0, dir=1, strap=False, remote=True, on=True, tvtip=0.0):
    """Wooden TV stand with a flat TV on top, base centre (cx, by). tip (0..1 / timed tuple) tilts the whole unit towards
    `dir` about its bottom corner; tvtip tilts only the TV off the stand. strap=True: anti-tip strap from the TV to a
    wall bracket. remote=True: remote on top of the TV."""
    tip, tvtip = _at(tip, t), _at(tvtip, t)
    p = Pen(d, cx, by, s, ang=35 * tip * dir, pivot=(260 * dir, 0))
    if tip < 0.02:
        d.ellipse((cx - 300 * s, by - 14 * s, cx + 300 * s, by + 14 * s), fill=(0, 0, 0, 70))
    wood, wdk = "#8a5a36", "#5a3a20"
    p.rect(-260, -280, 260, -20, wood, O, 6)
    p.rect(-260, -280, 260, -256, _sh(wood, 1.2), O, 4)
    p.rect(-240, -240, 0, -40, "#3a2616", O, 4)  # open shelf
    p.rect(-226, -150, -40, -140, wdk, None)
    p.rrect(-210, -136, -120, -44, 8, "#2b2b2b", O, 3)  # set-top box
    p.ell(-140, -90, 5, 5, "#3aff6a", None)
    p.rect(20, -240, 240, -40, _sh(wood, 0.92), O, 4)  # drawer
    p.rrect(100, -150, 160, -134, 5, "#d9c08a", O, 3)
    p.rect(-250, -20, -220, 0, wdk, O, 3)
    p.rect(220, -20, 250, 0, wdk, O, 3)
    # TV on its stand foot (its own tilt about the stand-top front edge)
    q = Pen(d, cx, by, s, ang=35 * tip * dir + 70 * tvtip * dir, pivot=(120 * dir, -280))
    q.rect(-60, -300, 60, -280, "#2b2b2b", O, 3)
    q.rect(-14, -340, 14, -300, "#2b2b2b", O, 3)
    q.rrect(-250, -640, 250, -330, 10, "#1a1a1a", O, 5)
    if on:
        q.rect(-232, -622, 232, -350, "#3a78c9", None)
        q.poly([(-232, -400), (-100, -470), (40, -420), (232, -500), (232, -350), (-232, -350)], "#3fa35a", None)  # cartoon hills
        q.ell(150, -560, 34, 34, "#ffd23f", None)
        q.poly([(-232, -622), (-60, -622), (-200, -350), (-232, -350)], (255, 255, 255, 30), None)
    else:
        q.rect(-232, -622, 232, -350, "#20262e", None)
        q.poly([(-232, -622), (-80, -622), (-200, -350), (-232, -350)], (255, 255, 255, 22), None)
    q.ell(0, -338, 5, 4, "#e33", None)
    if remote:
        q.rrect(-80, -664, 60, -640, 6, "#2b2b2b", O, 3)
        for k in range(5):
            q.ell(-60 + k * 24, -652, 5, 5, "#c33" if k == 0 else "#888", None)
    if strap:
        q.line([(200, -560), (290, -700)], "#2f6fd6", 8)
        q.rect(276, -722, 316, -690, "#9aa0a8", O, 3)


def cola(d, cx, by, s, t, liquid="#3a1f12", level=0.85, label="COLA", tipped=0.0, cap=True):
    """Old 600 ml soft-drink PET bottle, base centre (cx, by), 300 units tall: cap, neck ring, contoured body, a red
    wrap label with `label`, petal base. liquid colour + level (0..1). tipped (0..1) lays it on its side."""
    tipped, level = _at(tipped, t), _at(level, t)
    p = Pen(d, cx, by, s, ang=-90 * tipped, pivot=(0, -50))
    body = [(-38, -232), (-48, -200), (-56, -150), (-50, -110), (-58, -60), (-56, -16), (-44, 0), (44, 0), (56, -16), (58, -60),
            (50, -110), (56, -150), (48, -200), (38, -232), (20, -262), (-20, -262)]
    if tipped < 0.05:
        d.ellipse((cx - 64 * s, by - 8 * s, cx + 64 * s, by + 8 * s), fill=(0, 0, 0, 70))
    p.poly(body, (215, 235, 230, 90), O, 4)
    lv = -6 - 230 * level
    p.poly([(x * 0.88, max(y, lv)) for x, y in body], liquid, None)
    p.rect(-56, -150, 56, -96, "#c62828", O, 3)  # label
    p.rect(-56, -112, 56, -104, "#f5f5f5", None)
    d.text(p.T(0, -128), label, font=E.F("ariblk.ttf", max(8, int(24 * s))), fill="white", anchor="mm")
    p.line([(-30, -220), (-36, -160)], (255, 255, 255, 140), 6)  # highlight
    p.line([(-40, -80), (-42, -20)], (255, 255, 255, 110), 6)
    p.rect(-24, -276, 24, -262, "#dcdcdc", O, 3)  # neck ring
    if cap:
        p.rrect(-22, -306, 22, -276, 4, "#c62828", O, 3)
        for k in range(5):
            p.line([(-18 + k * 9, -302), (-18 + k * 9, -280)], "#8e1b1b", 2)


def phenyl_can(d, cx, by, s, t, label="PHENYL"):
    """5-litre white plastic can of phenyl, base centre (cx, by): handle, screw cap, a big label with the name, a red
    danger diamond and 'BACHCHON KI PAHUNCH SE DOOR'."""
    p = Pen(d, cx, by, s)
    d.ellipse((cx - 150 * s, by - 10 * s, cx + 150 * s, by + 10 * s), fill=(0, 0, 0, 70))
    p.rrect(-130, -330, 130, 0, 26, "#f1f1ec", O, 5)
    p.poly([(120, -330), (140, -310), (140, -10), (130, 0)], "#cfcfc8", None)  # side shade
    p.rrect(-120, -400, 20, -330, 18, "#f1f1ec", O, 5)  # handle
    p.rrect(-90, -380, -10, -346, 10, "#2a2a2a", None)  # handle hole
    p.rrect(50, -384, 110, -330, 6, "#2e7d32", O, 4)  # cap
    p.rect(-110, -280, 110, -60, "#2e7d32", O, 4)  # label
    d.text(p.T(0, -240), label, font=E.F("impact.ttf", max(8, int(52 * s))), fill="white", anchor="mm")
    p.poly([(0, -200), (36, -164), (0, -128), (-36, -164)], "#ffffff", "#c62828", 5)  # danger diamond
    d.text(p.T(0, -164), "!", font=E.F("impact.ttf", max(8, int(40 * s))), fill="#c62828", anchor="mm")
    d.text(p.T(0, -98), "BACHCHON SE DOOR", font=E.F("ariblk.ttf", max(6, int(17 * s))), fill="#ffeb3b", anchor="mm")
    p.line([(-104, -320), (-104, -30)], (255, 255, 255, 140), 8)


def scooter(d, cx, by, s, t, colour="#c62828", flip=False, rider=None, moving=False, lights=True, fallen=0.0):
    """Gearless scooter from the side (front at +x; flip for -x), ground at by, 500 units long, seat top at y -228.
    rider="#2b3550" draws the rider's legs (jeans + shoes) from the seat to the floorboard: put a sitting actor
    ({"sit": True}) BEFORE this prop with hips on the seat: actor x = cx - 50*s*dir, actor y = by - 228*s - 560*actor_s.
    fallen (0..1) lays the scooter down on its side (skid)."""
    fallen = _at(fallen, t)
    bob = 2 * s * math.sin(t * 11) if moving else 0
    p = Pen(d, cx, by + bob, s, ang=-80 * fallen, pivot=(0, 0), flip=flip)
    d.ellipse((cx - 260 * s, by - 10 * s, cx + 260 * s, by + 12 * s), fill=(0, 0, 0, 80))
    dk, lt = _sh(colour, 0.68), _sh(colour, 1.3)

    def wheel(wx):
        p.ell(wx, -46, 46, 46, "#1a1a1a", O, 4)
        p.ell(wx, -46, 40, 40, None, "#333", 2)
        p.ell(wx, -46, 26, 26, "#c9ced6", "#6d727a", 3)
        a0 = t * 16 if moving else 0.3
        for k in range(5):
            a = a0 + k * 2 * math.pi / 5
            p.line([(wx + 7 * math.cos(a), -46 + 7 * math.sin(a)), (wx + 24 * math.cos(a), -46 + 24 * math.sin(a))], "#8b9099", 4)
        p.ell(wx, -46, 8, 8, "#555", O, 2)
    p.line([(-165, -46), (-60, -70)], "#3a3a3a", 14)  # swing-arm / engine case
    p.rrect(-120, -96, -30, -50, 14, "#4a4a4a", O, 4)  # engine
    wheel(-165)
    wheel(178)
    rear = [(-246, -120), (-236, -172), (-200, -196), (-110, -210), (40, -208), (66, -186), (70, -130), (40, -96), (-30, -84),
            (-110, -92), (-150, -118), (-200, -100), (-240, -104)]
    p.poly(rear, colour)
    p.poly([(-236, -150), (-120, -152), (-60, -120), (-30, -88), (-110, -94), (-150, -120), (-200, -102), (-240, -106)], dk, None)
    p.line([(-226, -168), (50, -176)], lt, 4)  # body crease highlight
    p.poly([(-246, -150), (-236, -172), (-222, -168), (-232, -146)], "#ff3b30", O, 3)  # tail light
    p.poly([(-212, -104), (-120, -104), (-106, -70), (-218, -66)], dk, O, 4)  # rear mudguard over the wheel
    p.rrect(-160, -230, 50, -204, 13, "#262626", O, 4)  # seat
    p.line([(-150, -224), (36, -224)], "#454545", 3)
    p.rect(-176, -212, -150, -200, "#888", O, 2)  # grab rail
    p.poly([(36, -100), (138, -100), (146, -86), (36, -86)], "#3a3a3a", O, 4)  # floorboard
    apron = [(130, -88), (146, -280), (170, -298), (196, -296), (214, -110), (196, -84)]
    p.poly(apron, colour)
    p.poly([(176, -286), (194, -290), (208, -116), (192, -100)], lt, None)
    p.poly([(146, -86), (204, -82), (232, -64), (140, -62)], dk, O, 4)  # front mudguard
    p.line([(204, -76), (180, -46)], "#555", 8)  # fork
    p.line([(186, -296), (200, -326)], "#333", 9)  # steering column
    p.rrect(142, -346, 240, -318, 12, colour, O, 4)  # handlebar cover
    p.rect(150, -342, 200, -334, lt, None)
    p.ell(236, -326, 14, 12, "#fff6c8" if lights else "#cfcfc0", O, 3)  # headlight
    p.ell(222, -306, 6, 5, "#ffa531", O, 2)  # indicator
    p.line([(160, -346), (150, -392)], "#333", 4)  # mirror stalk
    p.ell(150, -400, 15, 11, "#3a3f47", O, 3)
    p.line([(128, -332), (170, -332)], "#222", 9)  # grip
    if rider:
        p.line([(-40, -236), (84, -246)], rider, 46)  # thigh, a touch upwards to the knee
        p.line([(84, -246), (108, -112)], _sh(rider, 0.85), 40)  # shin down to the floorboard
        p.ell(84, -246, 24, 24, rider, None)
        p.rrect(92, -122, 160, -98, 10, "#2c3442", O, 3)  # shoe
        p.line([(100, -340), (150, -334)], "#b87445", 16)  # hand on the grip
    if lights and fallen < 0.1:
        hx = cx + (250 if not flip else -250) * s
        dx = 600 * s * (1 if not flip else -1)
        d.polygon([(hx, by - 326 * s), (hx + dx, by - 400 * s), (hx + dx, by - 200 * s)], fill=(255, 246, 200, 28))


def scooter_top(d, cx, cy, s, t, colour="#c62828", helmet="#d7263d", shirt="#2f9a8f", rot=0.0, flip=False):
    """Scooter + rider seen from above (front at +x), centre (cx, cy), ~230 units long. rot rotates (deg, clockwise)."""
    rot = _at(rot, t)
    p = Pen(d, cx, cy, s, ang=rot, flip=flip)
    p.ell(10, 8, 120, 34, (0, 0, 0, 70), None)
    p.rrect(-115, -12, -80, 12, 6, "#1a1a1a", O, 3)  # rear tyre
    p.rrect(85, -10, 118, 10, 6, "#1a1a1a", O, 3)  # front tyre
    p.ell(-20, 0, 92, 30, colour, O, 4)  # body
    p.ell(-30, -6, 60, 12, _sh(colour, 1.3), None)
    p.rrect(70, -50, 84, 50, 5, "#333", O, 3)  # handlebar
    p.ell(77, -60, 9, 9, "#3a3f47", O, 2)  # mirrors
    p.ell(77, 60, 9, 9, "#3a3f47", O, 2)
    p.ell(-10, 0, 30, 48, shirt, O, 4)  # shoulders
    p.line([(10, -36), (70, -46)], shirt, 16)  # arms to the grips
    p.line([(10, 36), (70, 46)], shirt, 16)
    p.ell(-6, 0, 24, 24, helmet, O, 4)  # helmet
    p.ell(-12, -6, 9, 7, (255, 255, 255, 120), None)


def lorry_top(d, cx, cy, s, t, rot=0.0, zones=0.0, blink=False, flip=False, colour="#2f5d8a"):
    """Lorry seen from above (cab at +x), centre (cx, cy): tarpaulin-covered cargo with ropes, cab roof, side mirrors.
    blink=True flashes the LEFT indicators (left = -y side when facing +x). zones (0..1) shades its blind spots red:
    the whole left flank (biggest), just ahead of the cab, right behind, and a patch by the right door."""
    rot, zones = _at(rot, t), _at(zones, t)
    p = Pen(d, cx, cy, s, ang=rot, flip=flip)
    if zones > 0.01:
        a = int(110 * zones)
        p.poly([(380, -130), (160, -130), (-420, -170), (-420, -330), (60, -330), (380, -220)], (255, 40, 30, a), (255, 60, 40, int(220 * zones)), 4)
        p.poly([(380, -125), (470, -125), (470, 125), (380, 125)], (255, 40, 30, a), (255, 60, 40, int(220 * zones)), 4)
        p.poly([(-420, -125), (-640, -125), (-640, 125), (-420, 125)], (255, 40, 30, a), (255, 60, 40, int(220 * zones)), 4)
        p.poly([(300, 130), (200, 130), (240, 210), (330, 210)], (255, 40, 30, int(a * 0.8)), (255, 60, 40, int(200 * zones)), 3)
    p.rrect(-420, -125, 400, 135, 18, (0, 0, 0, 60), None)  # shadow
    p.rrect(-430, -130, 170, 130, 12, "#c06a24", O, 6)  # cargo body edge
    p.rrect(-418, -116, 158, 116, 10, "#3f7a4a", O, 4)  # green tarpaulin
    for x in range(-380, 160, 70):
        p.line([(x, -116), (x + 10, 116)], "#2f5a36", 4)  # folds
    for k in range(5):  # ropes
        x = -390 + k * 130
        p.line([(x, -126), (x + 60, 0), (x, 126)], "#e8d9a8", 4)
    p.rect(170, -110, 200, 110, "#2a2a2a", O, 3)  # gap/chassis
    p.rrect(196, -118, 380, 118, 22, colour, O, 6)  # cab
    p.rrect(230, -96, 340, 96, 16, _sh(colour, 1.25), O, 3)  # cab roof
    p.rect(344, -100, 372, 100, "#1d2c47", O, 3)  # windscreen edge
    for sy in (-1, 1):
        p.line([(250, sy * 118), (262, sy * 160)], "#2a2a2a", 6)  # mirror arms
        p.rrect(244, sy * 160 - 14, 284, sy * 160 + 14, 5, "#1d2c47", O, 3)
    on = blink and (t * 2.4) % 1.0 < 0.55
    for (x, y) in ((376, -112), (-424, -118)):
        p.ell(x, y, 13, 13, "#ffb020" if on else "#7a5a20", O, 3)
        if on:
            p.ell(x, y, 34, 34, (255, 176, 32, 90), None)


def mirror(d, cx, cy, s, t, face=True, rider=False):
    """Close-up of a lorry's left side mirror (big rectangular glass on an arm). face=True: the driver's face is visible
    in it (so he can see you); face=False: only sky, road and the lorry's flank. rider=True also shows a small
    scooter rider in the glass."""
    p = Pen(d, cx, cy, s)
    p.line([(-380, -40), (-160, -10)], "#2a2a2a", 26)  # arm
    p.line([(-380, 160), (-160, 120)], "#2a2a2a", 20)
    p.rrect(-170, -260, 170, 260, 30, "#1c1c1c", O, 8)  # housing
    p.rrect(-150, -240, 150, 240, 22, "#9fc6e0", None)  # glass: sky
    p.poly([(-150, 40), (150, 10), (150, 240), (-150, 240)], "#6a6d74", None)  # road
    p.poly([(-150, 140), (150, 100), (150, 112), (-150, 152)], "#f2f2f2", None)  # lane line
    p.poly([(60, -240), (150, -240), (150, 240), (90, 240), (40, 60)], "#b5651d", None)  # lorry flank (wood)
    for y in (-180, -110, -40, 30):
        p.line([(56 + (y + 240) * -0.03, y), (150, y)], "#8a4a14", 3)
    if face:
        p.rrect(-120, -200, 20, -10, 16, "#1d2c47", None)  # cab window in the glass
        p.ell(-50, -110, 46, 54, "#94603a", O, 4)  # driver's face
        p.poly([(-96, -140), (-4, -140), (-10, -176), (-90, -176)], "#3a4a6a", O, 3)  # cap
        p.ell(-66, -112, 6, 6, "#111", None)
        p.ell(-34, -112, 6, 6, "#111", None)
        p.line([(-70, -84), (-30, -84)], "#3a2418", 6)
    if rider:
        p.ell(-60, 60, 22, 22, "#d7263d", O, 3)
        p.rrect(-84, 80, -36, 140, 10, "#2f9a8f", O, 3)
    p.poly([(-150, -240), (-60, -240), (-150, 60)], (255, 255, 255, 50), None)  # glare
    p.rrect(-150, -240, 150, 240, 22, None, "#3a3a3a", 4)


def flood(d, x0, level, s, t, x1=1920, rise=None, bottom=1080, muddy=True):
    """Muddy flood water from x0 to x1 with its surface at `level` (or rise=(from, to, t0, t1) timed); churning waves,
    a foam line and twigs riding the current (left to right)."""
    if rise is not None:
        level = _at(rise, t)
    col = (122, 86, 52, 235) if muddy else (60, 110, 130, 220)
    foam = (226, 200, 156, 230) if muddy else (230, 240, 244, 230)
    pts = [(x, level + 10 * math.sin(x / 60 + t * 4) + 6 * math.sin(x / 23 - t * 7)) for x in range(int(x0), int(x1) + 30, 30)]
    d.polygon(pts + [(x1, bottom), (x0, bottom)], fill=col)
    d.line(pts, fill=foam, width=7)
    for k in range(12):
        ph = (t * 0.45 + k / 12) % 1.0
        x = x0 + (x1 - x0) * ph
        y = level + 30 + (k * 37) % max(30, int(bottom - level - 40))
        d.line([(x, y), (x + 70, y + 4)], fill=foam[:3] + (120,), width=4)
        if k % 3 == 0:
            d.line([(x, y - 18), (x + 60, y - 30)], fill=(74, 50, 32, 255), width=7)  # twig
            d.ellipse((x + 50, y - 44, x + 72, y - 28), fill=(63, 111, 58, 255))


def falls(d, cx, top, s, t, w=210, bottom=840, muddy=False):
    """Animated streaks running down a waterfall column (centre cx, from top to bottom, width w) over the background's
    static fall: makes the water move. muddy=True: brown spray."""
    col = (255, 255, 255, 160) if not muddy else (230, 200, 150, 170)
    for k in range(26):
        x = cx - w / 2 + (k * 53) % w
        ph = (t * 1.3 + k * 0.137) % 1.0
        y = top + (bottom - top) * ph
        d.line([(x, y), (x + (x - cx) * 0.02, min(bottom, y + 70))], fill=col, width=5)
    for k in range(8):
        ph = (t * 0.8 + k / 8) % 1.0
        r = 20 + 40 * ph
        x = cx - w / 2 + (k * 71) % w
        d.ellipse((x - r, bottom - r * 0.5 - 10, x + r, bottom + r * 0.5 - 10), outline=col[:3] + (int(150 * (1 - ph)),), width=4)


def railing(d, x0, by, s, t, w=500, board=True):
    """Yellow-black painted steel pipe railing from x0 to x0 + w (base by, ~ 260 units tall) with an optional red
    'KHATRA · AAGE MAT JAAO' board hung on it. Draw it after actors who are behind it."""
    h = 260 * s
    d.ellipse((x0 - 10, by - 8, x0 + w + 10, by + 10), fill=(0, 0, 0, 60))
    for k in range(int(w // (130 * s)) + 1):
        x = x0 + k * 130 * s
        d.rectangle((x - 9 * s, by - h, x + 9 * s, by), fill="#f2c230", outline=O, width=max(2, int(4 * s)))
        for j in range(4):
            y = by - h + j * h / 4
            d.rectangle((x - 9 * s, y, x + 9 * s, y + h / 8), fill="#1c1c1c")
    for yy, ww in ((by - h, 14), (by - h * 0.55, 11)):
        d.line([(x0, yy), (x0 + w, yy)], fill=O, width=max(3, int((ww + 6) * s)))
        d.line([(x0, yy), (x0 + w, yy)], fill="#f2c230", width=max(2, int(ww * s)))
    if board:
        bx = x0 + w / 2
        d.rounded_rectangle((bx - 120 * s, by - h * 0.95, bx + 120 * s, by - h * 0.95 + 90 * s), int(8 * s), fill="#f7f1df",
                            outline="#b3261e", width=max(3, int(7 * s)))
        d.text((bx, by - h * 0.95 + 30 * s), "KHATRA", font=E.F("impact.ttf", max(8, int(36 * s))), fill="#b3261e", anchor="mm")
        d.text((bx, by - h * 0.95 + 66 * s), "AAGE MAT JAAO", font=E.F("ariblk.ttf", max(6, int(18 * s))), fill="#111", anchor="mm")


_CLOTH = ["#d0475f", "#2f9a8f", "#f2b134", "#3d6fb6", "#7d3c98", "#e0662f", "#efeadb", "#16a085", "#c0392b", "#f28cb1",
          "#4a5a6a", "#ffd23f"]
_SKIN = ["#c98352", "#b87445", "#a86a3d", "#9c6038", "#c08050", "#b0703f"]


def crowd(d, cx, by, s, t, w=1920, rows=4, push=0.0, dir=1, seed=1, dim=0.0, gap=None):
    """Dense crowd: `rows` rows of head-and-shoulders figures across width w centred on cx, front row's shoulders at by
    (back rows higher, smaller, dimmer). push (0..1 / timed tuple) makes them sway and surge towards `dir`.
    gap=(x0, x1) leaves a hole in the front row (where the family stands)."""
    push = _at(push, t)
    rnd = random.Random(seed)
    for r in range(rows - 1, -1, -1):
        k = 1 - r * 0.16
        sc = s * k
        y = by - r * 70 * s
        step = 120 * sc
        n = int(w / step) + 2
        tone = 1 - (dim + r * 0.12)
        for i in range(n):
            x = cx - w / 2 + i * step + (step / 2 if r % 2 else 0) + rnd.uniform(-20, 20) * sc
            if gap and r == 0 and gap[0] < x < gap[1]:
                rnd.random(), rnd.random(), rnd.random(), rnd.random()
                continue
            sway = (10 + 30 * push) * sc * math.sin(t * (1.4 + 2.2 * push) + i * 0.7 + r) + dir * 40 * push * sc * math.sin(t * 1.1 + r)
            yy = y + rnd.uniform(-14, 14) * sc
            cloth = _sh(rnd.choice(_CLOTH), tone)
            skin = _sh(rnd.choice(_SKIN), tone)
            hair = _sh("#2b1a14", max(0.5, tone))
            xx = x + sway
            d.rounded_rectangle((xx - 62 * sc, yy - 40 * sc, xx + 62 * sc, yy + 120 * sc), int(40 * sc), fill=cloth,
                                outline=O, width=max(2, int(4 * sc)))
            d.rectangle((xx - 14 * sc, yy - 62 * sc, xx + 14 * sc, yy - 36 * sc), fill=skin)
            d.ellipse((xx - 40 * sc, yy - 140 * sc, xx + 40 * sc, yy - 50 * sc), fill=skin, outline=O, width=max(2, int(4 * sc)))
            kind = rnd.random()
            if kind < 0.35:  # dupatta / pallu over the head
                d.chord((xx - 46 * sc, yy - 150 * sc, xx + 46 * sc, yy - 40 * sc), 180, 360, fill=_sh(rnd.choice(_CLOTH), tone),
                        outline=O, width=max(2, int(4 * sc)))
            elif kind < 0.5:  # cap / topi
                d.chord((xx - 40 * sc, yy - 150 * sc, xx + 40 * sc, yy - 96 * sc), 180, 360, fill=_sh("#f4f4f4", tone), outline=O,
                        width=max(2, int(3 * sc)))
            else:
                d.chord((xx - 42 * sc, yy - 146 * sc, xx + 42 * sc, yy - 84 * sc), 180, 360, fill=hair)
            if push > 0.4 and rnd.random() < 0.3:  # raised arm
                d.line([(xx + 40 * sc, yy - 10 * sc), (xx + 70 * sc, yy - 150 * sc)], fill=cloth, width=max(4, int(24 * sc)))
                d.ellipse((xx + 56 * sc, yy - 174 * sc, xx + 84 * sc, yy - 146 * sc), fill=skin, outline=O, width=max(1, int(3 * sc)))


def chappal(d, cx, by, s, t, colour="#f28cb1", rot=20):
    """A child's chappal lying on the ground (top view, foreshortened), centre (cx, by)."""
    p = Pen(d, cx, by, s, ang=rot)
    p.ell(0, 6, 90, 22, (0, 0, 0, 60), None)
    p.ell(0, 0, 86, 30, colour, O, 4)
    p.ell(0, -4, 72, 20, _sh(colour, 1.25), None)
    p.line([(10, -4), (40, -24), (60, -4)], "#ffffff", 7)  # strap
    p.ell(40, -24, 5, 5, "#ffd23f", O, 2)


def blinker(d, cx, cy, s, t, rate=2.4):
    """Flashing amber indicator glow (side-view vehicles): put it on the lorry's corner."""
    if (t * rate) % 1.0 < 0.55:
        for r, a in ((46, 60), (28, 110), (14, 255)):
            d.ellipse((cx - r * s, cy - r * s, cx + r * s, cy + r * s), fill=(255, 176, 32, a))


def register(L):
    L._BG["f-bedroom"] = bg_bedroom
    L._BG["f-sink"] = bg_sink
    L._BG["f-junction"] = bg_junction
    L._BG["f-waterfall"] = lambda: _waterfall(False)
    L._BG["f-waterfall-muddy"] = lambda: _waterfall(True)
    L._BG["f-temple-gate"] = lambda: bg_temple_gate(False)
    L._BG["f-temple-night"] = lambda: bg_temple_gate(True)
    for name, fn in (("f-almirah", almirah), ("f-tvstand", tvstand), ("f-cola", cola), ("f-phenyl", phenyl_can),
                     ("f-scooter", scooter), ("f-scooter-top", scooter_top), ("f-lorry-top", lorry_top), ("f-mirror", mirror),
                     ("f-flood", flood), ("f-falls", falls), ("f-railing", railing), ("f-crowd", crowd), ("f-chappal", chappal),
                     ("f-blinker", blinker)):
        L.LPROPS[name] = fn
