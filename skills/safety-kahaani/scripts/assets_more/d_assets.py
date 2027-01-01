"""Batch "d" assets (RK-52..56): storm field with a lone tree, brick pump house, school gate, city crossing;
smartphone with story screens, lightning bolt + flash, wheat row (foreground), traffic signal, motorbike.
register(L) adds them to longform's _BG / LPROPS."""
import math
import random

from PIL import Image, ImageDraw

LW, LH = 1920, 1080


def _rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _shade(h, k):
    r, g, b = _rgb(h)
    if k < 1:
        return "#%02x%02x%02x" % (int(r * k), int(g * k), int(b * k))
    return "#%02x%02x%02x" % tuple(min(255, int(c + (255 - c) * (k - 1))) for c in (r, g, b))


def register(L):
    E = L.E
    O = "#1a1410"

    def F(name, size):
        return E.F(name, max(6, int(size)))

    def vgrad(d, y0, y1, top, bottom, x0=0, x1=LW):
        a, b = _rgb(top), _rgb(bottom)
        n = max(1, y1 - y0)
        for y in range(y0, y1, 2):
            k = (y - y0) / n
            d.rectangle((x0, y, x1, y + 2), fill=tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3)))

    def clouds(d, rnd, y0, y1, base, n=26):
        """Heavy storm clouds: overlapping puffs, dark bellies, pale tops."""
        for _ in range(n):
            x = rnd.randint(-150, LW + 150)
            y = rnd.randint(y0, y1)
            w, h = rnd.randint(220, 420), rnd.randint(90, 170)
            d.ellipse((x - w, y - h, x + w, y + h), fill=_shade(base, 1.0 + rnd.random() * 0.12))
            d.ellipse((x - w * 0.8, y - h * 0.1, x + w * 0.9, y + h * 1.05), fill=_shade(base, 0.78))
            d.ellipse((x - w * 0.6, y - h * 0.95, x + w * 0.4, y - h * 0.35), fill=(200, 210, 225, 28))

    def tree_canopy(d, cx, cy, rx, ry, rnd, dark, mid, light, n=46):
        for _ in range(n):  # dark under-mass first
            a = rnd.random() * math.tau
            r = rnd.random() ** 0.6
            x, y = cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r * 0.9 + ry * 0.12
            w = rnd.randint(70, 130)
            d.ellipse((x - w, y - w * 0.8, x + w, y + w * 0.8), fill=dark)
        for _ in range(n):  # mid leaves
            a = rnd.random() * math.tau
            r = rnd.random() ** 0.7
            x, y = cx + math.cos(a) * rx * r * 0.92, cy + math.sin(a) * ry * r * 0.85 - ry * 0.08
            w = rnd.randint(55, 105)
            d.ellipse((x - w, y - w * 0.75, x + w, y + w * 0.75), fill=mid)
        for _ in range(n // 2):  # light catches the upper-left clumps
            a = math.pi + rnd.random() * math.pi * 0.9
            r = 0.35 + rnd.random() * 0.55
            x, y = cx + math.cos(a) * rx * r * 0.85 - 20, cy + math.sin(a) * ry * r * 0.8
            w = rnd.randint(30, 60)
            d.ellipse((x - w, y - w * 0.7, x + w, y + w * 0.7), fill=light)

    def bricks(d, x0, y0, x1, y1, col, mortar, rnd, bh=36, bw=104):
        d.rectangle((x0, y0, x1, y1), fill=mortar)
        row = 0
        for y in range(y0, y1, bh):
            off = (bw // 2) * (row % 2)
            for x in range(x0 - off, x1, bw):
                c = _shade(col, 0.86 + rnd.random() * 0.24)
                d.rectangle((max(x0, x + 3), y + 3, min(x1, x + bw - 3), min(y1, y + bh - 3)), fill=c)
            row += 1

    # ------------------------------------------------------------------ backgrounds
    def bg_khet_storm():
        """Pre-monsoon storm over a ripe wheat field: bruised sky and low clouds, a lone peepal tree right of centre,
        a brick pump house (pakka shelter) far left, a small pond, an electric line on poles at the right edge."""
        rnd = random.Random(52)
        im = Image.new("RGB", (LW, LH), "#30364a")
        d = ImageDraw.Draw(im, "RGBA")
        vgrad(d, 0, 640, "#1e2232", "#5b6274")
        clouds(d, rnd, 30, 330, "#3a4052", n=30)
        d.rectangle((0, 520, LW, 640), fill=(120, 130, 150, 40))  # rain haze on the horizon
        # far tree line
        for i in range(26):
            x = rnd.randint(-60, LW + 60)
            h = rnd.randint(50, 110)
            d.ellipse((x - h, 640 - h, x + h, 650), fill="#262c2c")
        d.rectangle((0, 630, LW, 652), fill="#262c2c")
        # field: ripe wheat, darker in the storm light, perspective rows
        vgrad(d, 640, LH, "#7d7038", "#9a8640")
        for k in range(-14, 30):
            x_top = 960 + k * 70
            x_bot = 960 + k * 260
            d.line([(x_top, 645), (x_bot, LH)], fill=(60, 52, 20, 70), width=4)
        for _ in range(700):  # wheat ears texture, bigger near the camera
            y = rnd.randint(650, LH)
            k = (y - 640) / 440
            x = rnd.randint(0, LW)
            ln = 6 + 22 * k
            d.line([(x, y), (x + 3 * k, y - ln)], fill=(200, 175, 90, 110), width=max(1, int(3 * k)))
        # mud ridge path to the tree
        d.polygon([(1150, 690), (1215, 690), (980, LH), (720, LH)], fill="#6a5434")
        d.polygon([(1150, 690), (1165, 690), (780, LH), (720, LH)], fill=(0, 0, 0, 35))
        # pond with a reflection of the sky
        d.ellipse((420, 760, 800, 850), fill="#3a4458", outline="#4b3c22", width=6)
        d.ellipse((470, 775, 720, 815), fill=(140, 150, 175, 60))
        # brick pump house far left (the safe pakka room)
        bricks(d, 120, 470, 470, 660, "#9a4e32", "#6d3a26", rnd, bh=18, bw=52)
        d.polygon([(100, 474), (300, 430), (490, 474)], fill="#7d8088", outline=O)  # tin roof
        d.line([(100, 474), (490, 474)], fill="#55575e", width=6)
        d.rectangle((250, 540, 330, 660), fill="#3b2a1a", outline=O, width=4)  # door
        d.rectangle((370, 520, 430, 570), fill="#ffd07a", outline=O, width=4)  # lit window
        d.line([(400, 520), (400, 570)], fill=O, width=3)
        d.rectangle((140, 500, 220, 524), fill="#e8e2cc", outline=O, width=2)
        d.text((180, 512), "PUMP GHAR", font=F("ariblk.ttf", 12), fill="#333", anchor="mm")
        d.line([(470, 600), (560, 600), (560, 655)], fill="#5b6066", width=10)  # outlet pipe
        # electric poles + sagging wires on the right
        for px, top, bot in ((1820, 300, 700), (1560, 470, 665)):
            d.rectangle((px - 9, top, px + 9, bot), fill="#5f6266", outline=O, width=2)
            d.rectangle((px - 50, top + 10, px + 50, top + 22), fill="#4a4c50", outline=O, width=2)
        for dy in (0, 30):
            pts = [(1560 + (1820 - 1560) * k / 20, 482 + dy * 0.6 + (310 - 482) * k / 20 + 26 * math.sin(math.pi * k / 20) + dy)
                   for k in range(21)]
            d.line(pts, fill="#22252a", width=3)
            d.line([(1820, 312 + dy), (LW + 20, 260 + dy)], fill="#22252a", width=3)
        # the lone peepal tree
        cx = 1250
        d.ellipse((cx - 230, 700, cx + 230, 740), fill=(0, 0, 0, 70))  # ground shadow
        trunk = [(cx - 70, 725), (cx - 40, 620), (cx - 34, 470), (cx - 80, 360), (cx - 50, 350), (cx - 4, 430),
                 (cx + 30, 330), (cx + 62, 342), (cx + 30, 470), (cx + 40, 620), (cx + 82, 725)]
        d.polygon(trunk, fill="#4a3826", outline=O, width=4)
        d.polygon([(cx + 6, 725), (cx + 20, 600), (cx + 16, 470), (cx + 40, 400), (cx + 30, 470), (cx + 40, 620), (cx + 82, 725)],
                  fill="#33261a")  # shade side
        for y in range(470, 720, 34):  # bark furrows
            d.line([(cx - 24, y), (cx - 30, y + 26)], fill="#2c2015", width=3)
            d.line([(cx + 4, y + 10), (cx + 2, y + 34)], fill="#2c2015", width=3)
        for rx in (-110, -60, 70, 120):  # roots
            d.line([(cx + rx * 0.4, 718), (cx + rx, 734)], fill="#3b2a1a", width=10)
        for bx0, by0, bx1, by1 in ((cx - 70, 365, cx - 230, 250), (cx + 50, 340, cx + 220, 230), (cx - 10, 420, cx + 20, 200)):
            d.line([(bx0, by0), (bx1, by1)], fill="#4a3826", width=22)
        tree_canopy(d, cx, 230, 330, 190, random.Random(7), "#1f3322", "#2d4a2c", "#476b3c")
        d.rectangle((0, 0, LW, LH), fill=(10, 14, 30, 40))  # storm dimness over all
        return im

    def bg_pumphouse():
        """Inside the brick pump house during the storm: bare brick walls, tin roof on beams, a green motor pump with its
        pipe and a 440 V switchboard (keep away), grain sacks, a barred window, and the open door showing rain."""
        rnd = random.Random(5)
        im = Image.new("RGB", (LW, LH), "#5a3424")
        d = ImageDraw.Draw(im, "RGBA")
        bricks(d, 0, 90, LW, 800, "#9a5236", "#6a4030", rnd)
        # roof: tin sheet + two wooden beams
        d.rectangle((0, 0, LW, 96), fill="#6f737a")
        for x in range(0, LW, 46):
            d.line([(x, 0), (x, 96)], fill="#5a5e64", width=6)
            d.line([(x + 10, 0), (x + 10, 96)], fill="#8c9097", width=3)
        d.rectangle((0, 84, LW, 116), fill="#5b3f26", outline=O, width=4)
        # floor: rough concrete
        vgrad(d, 800, LH, "#6c6760", "#8a847a")
        d.line([(0, 800), (LW, 800)], fill="#3a2a20", width=8)
        for _ in range(14):
            x, y = rnd.randint(0, LW), rnd.randint(830, LH)
            d.line([(x, y), (x + rnd.randint(-80, 80), y + rnd.randint(10, 40))], fill="#5c5750", width=3)
        # barred window high on the left wall
        d.rectangle((150, 230, 390, 420), fill="#2c3346", outline="#3a2a20", width=14)
        for x in range(180, 390, 40):
            d.line([(x, 236), (x, 414)], fill="#4a4c50", width=8)
        for i in range(10):  # rain seen through it
            x = 170 + i * 22
            d.line([(x, 250 + (i * 37) % 120), (x - 8, 290 + (i * 37) % 120)], fill=(190, 205, 235, 120), width=2)
        # motor pump on a plinth, pipe up the wall, switchboard with a danger sign
        d.rectangle((470, 700, 820, 800), fill="#8d8a84", outline=O, width=4)
        d.rectangle((470, 700, 820, 712), fill="#a29f98")
        d.rounded_rectangle((500, 560, 700, 700), 30, fill="#2f7a45", outline=O, width=5)  # motor
        d.rounded_rectangle((520, 575, 590, 685), 16, fill="#3b9457")
        for y in range(585, 690, 16):
            d.line([(610, y), (690, y)], fill="#215a33", width=4)  # cooling fins
        d.ellipse((690, 590, 790, 690), fill="#3a6ea8", outline=O, width=5)  # pump casing
        d.ellipse((718, 618, 762, 662), fill="#2b5280", outline=O, width=3)
        d.rectangle((728, 230, 762, 600), fill="#6e7378", outline=O, width=4)  # delivery pipe
        d.rectangle((722, 420, 768, 440), fill="#5a5f64", outline=O, width=3)  # flange
        d.rectangle((900, 300, 1060, 470), fill="#d9d4c8", outline=O, width=5)  # switchboard
        d.rectangle((925, 330, 990, 400), fill="#2a2a2a", outline=O, width=3)
        d.rectangle((1005, 330, 1040, 360), fill="#c0392b", outline=O, width=3)
        d.polygon([(980, 412), (1004, 452), (956, 452)], fill="#ffd23f", outline=O)
        d.text((980, 440), "!", font=F("ariblk.ttf", 22), fill="#111", anchor="mm")
        d.rectangle((880, 474, 1080, 504), fill="#f4f1e6", outline=O, width=3)
        d.text((980, 489), "DANGER 440V", font=F("ariblk.ttf", 18), fill="#c0392b", anchor="mm")
        d.line([(980, 300), (980, 110)], fill="#222", width=6)
        d.line([(900, 420), (760, 560)], fill="#222", width=6)  # cable to the motor
        # grain sacks
        for sx, sy, w in ((1060, 690, 150), (1210, 700, 140), (1130, 600, 150)):
            d.rounded_rectangle((sx - w / 2, sy, sx + w / 2, sy + 110), 40, fill="#cdbb8e", outline=O, width=4)
            d.line([(sx - w / 2 + 20, sy + 30), (sx + w / 2 - 20, sy + 30)], fill="#a89567", width=4)
            d.text((sx, sy + 66), "GEHU", font=F("ariblk.ttf", 18), fill="#7a5a2e", anchor="mm")
        # open door on the right: storm outside
        x0, y0, x1, y1 = 1420, 300, 1740, 800
        d.rectangle((x0 - 18, y0 - 18, x1 + 18, y1), fill="#4a3220", outline=O, width=5)  # frame
        vgrad(d, y0, 600, "#2a3042", "#4c5468", x0, x1)
        d.rectangle((x0, 600, x1, y1), fill="#6f6332")
        d.ellipse((x1 - 170, 430, x1 + 40, 560), fill="#1f3322")  # the field tree far away
        for i in range(22):
            x = x0 + (i * 53) % (x1 - x0)
            y = y0 + (i * 89) % (y1 - y0 - 60)
            d.line([(x, y), (x - 9, y + 46)], fill=(200, 215, 240, 150), width=2)
        d.polygon([(x0, y0), (x0 - 160, y0 - 30), (x0 - 160, y1 + 30), (x0, y1)], fill="#6b4a2c", outline=O)  # door leaf
        for k in (0.25, 0.5, 0.75):
            yy = y0 + (y1 - y0) * k
            d.line([(x0 - 150, yy - 30 * (1 - k)), (x0 - 6, yy)], fill="#4f3520", width=6)
        d.polygon([(x0, y1), (x1, y1), (x1 + 80, LH - 60), (x0 - 60, LH - 60)], fill=(255, 255, 255, 18))  # wet light on floor
        d.rectangle((0, 0, LW, LH), fill=(20, 10, 0, 30))
        return im

    def bg_school_gate():
        """Mid-day outside a school: two-storey school block with a name board, compound wall, a green iron gate between
        pillars with a 'pickup only by registered guardians' notice, the guard cabin, gulmohar trees, footpath, road."""
        rnd = random.Random(54)
        im = Image.new("RGB", (LW, LH), "#9fd0ef")
        d = ImageDraw.Draw(im, "RGBA")
        vgrad(d, 0, 520, "#7fbbe6", "#d6ecf7")
        # school block
        d.rectangle((260, 150, 1660, 560), fill="#e9cf8f", outline=O, width=5)
        d.rectangle((260, 150, 1660, 178), fill="#c9a865")
        d.rectangle((260, 340, 1660, 356), fill="#d4b46e")  # floor band
        for row, y in enumerate((200, 380)):
            for x in range(310, 1640, 150):
                d.rectangle((x, y, x + 90, y + 110), fill="#5f7f98", outline="#6b4a2c", width=6)
                d.line([(x + 45, y), (x + 45, y + 110)], fill="#6b4a2c", width=4)
                d.rectangle((x - 6, y + 110, x + 96, y + 120), fill="#cbb07a")  # sill
                d.rectangle((x, y, x + 90, y + 18), fill=(0, 0, 0, 40))
        d.rounded_rectangle((700, 92, 1220, 160), 10, fill="#1f4e8c", outline=O, width=5)
        d.text((960, 126), "ADARSH VIDYA MANDIR", font=F("ariblk.ttf", 36), fill="white", anchor="mm")
        # gulmohar trees
        for tx in (150, 1790):
            d.rectangle((tx - 18, 330, tx + 18, 600), fill="#5b4330", outline=O, width=3)
            tree_canopy(d, tx, 300, 200, 130, random.Random(tx), "#2f5d2c", "#3f7a36", "#5d9a48", n=30)
            for _ in range(40):
                a, r = rnd.random() * math.tau, rnd.random()
                x, y = tx + math.cos(a) * 180 * r, 300 + math.sin(a) * 110 * r
                d.ellipse((x - 9, y - 7, x + 9, y + 7), fill="#e5502f")
        # compound wall, painted
        d.rectangle((0, 560, LW, 770), fill="#e4dccb", outline=O, width=4)
        d.rectangle((0, 560, LW, 584), fill="#b9ae96")
        d.rectangle((0, 730, LW, 770), fill="#8a3b2f")
        for x in range(60, LW, 230):
            if 700 < x < 1260:
                continue
            d.ellipse((x, 620, x + 90, 700), fill="#f0b43c", outline=O, width=3)  # painted sun / flower motifs
            d.ellipse((x + 28, 648, x + 62, 680), fill="#e5502f")
        # gate pillars + gate
        for px in (700, 1220):
            d.rectangle((px - 10, 470, px + 70, 770), fill="#c9bfa8", outline=O, width=5)
            d.rectangle((px + 40, 470, px + 70, 770), fill=(0, 0, 0, 40))
            d.rectangle((px - 20, 450, px + 80, 476), fill="#a99f88", outline=O, width=4)
            d.ellipse((px + 10, 410, px + 50, 452), fill="#fff4c2", outline=O, width=3)  # pillar lamp
        d.rectangle((770, 520, 1210, 770), fill="#b7c9b0")  # school yard through the gate
        d.rectangle((770, 700, 1210, 770), fill="#c8b48e")
        for gx0, gx1 in ((770, 920), (1060, 1210)):  # two leaves pulled half open
            d.rectangle((gx0, 540, gx1, 760), outline="#2e6b3e", width=10)
            for x in range(gx0 + 18, gx1, 22):
                d.line([(x, 540), (x, 760)], fill="#2e6b3e", width=7)
                d.polygon([(x - 6, 540), (x, 524), (x + 6, 540)], fill="#2e6b3e")
            d.line([(gx0, 650), (gx1, 650)], fill="#2e6b3e", width=8)
        d.rounded_rectangle((706, 500, 776, 610), 6, fill="#fff8e0", outline=O, width=3)  # notice on the pillar
        for i, ln in enumerate(("PICKUP", "SIRF", "LIST", "WALE", "ABHI-", "BHAVAK")):
            d.text((741, 514 + i * 16), ln, font=F("ariblk.ttf", 12), fill="#8a1f1f", anchor="mm")
        # guard cabin on the right
        d.rectangle((1380, 560, 1640, 770), fill="#d9d2c0", outline=O, width=5)
        d.rectangle((1360, 536, 1660, 566), fill="#7a2f26", outline=O, width=4)
        d.rectangle((1410, 600, 1530, 680), fill="#4d6a80", outline="#6b4a2c", width=6)
        d.rectangle((1550, 600, 1620, 770), fill="#6b4a2c", outline=O, width=4)
        d.rounded_rectangle((1420, 690, 1530, 724), 4, fill="#1f4e8c")
        d.text((1475, 707), "SECURITY", font=F("ariblk.ttf", 16), fill="white", anchor="mm")
        # footpath, kerb and road
        d.rectangle((0, 770, LW, 870), fill="#b5aca0")
        for x in range(0, LW, 80):
            d.line([(x, 770), (x - 20, 870)], fill="#a0978b", width=3)
        d.rectangle((0, 862, LW, 884), fill="#6e6a64")
        for x in range(0, LW, 120):
            d.rectangle((x, 862, x + 60, 884), fill="#e8e2d0")  # painted kerb
        vgrad(d, 884, LH, "#55575c", "#45474c")
        for x in range(1300, 1900, 70):  # zebra crossing at the school
            d.polygon([(x, 900), (x + 40, 900), (x + 70, LH), (x + 20, LH)], fill="#e9e9e4")
        d.rectangle((1745, 600, 1755, 860), fill="#777", outline=O, width=2)  # school ahead sign
        d.polygon([(1750, 520), (1805, 600), (1695, 600)], fill="#f2f2f2", outline="#c0392b", width=6)
        d.text((1750, 578), "SCHOOL", font=F("ariblk.ttf", 13), fill="#111", anchor="mm")
        return im

    def bg_chauraha():
        """A busy city crossing in afternoon light, seen from street level: shop row and flats behind, a median with a
        signal pole, road with lane arrows, stop line and a zebra crossing near the camera."""
        rnd = random.Random(53)
        im = Image.new("RGB", (LW, LH), "#9fc6e6")
        d = ImageDraw.Draw(im, "RGBA")
        vgrad(d, 0, 520, "#86b7e0", "#e2eef5")
        # buildings
        x = -40
        while x < LW:
            w = rnd.randint(220, 380)
            h = rnd.randint(260, 430)
            col = rnd.choice(["#e0b98a", "#c9d3c0", "#e8d2a6", "#b8c2d0", "#d9a98c"])
            top = 560 - h
            d.rectangle((x, top, x + w, 560), fill=col, outline=O, width=4)
            d.rectangle((x + w - 40, top, x + w, 560), fill=(0, 0, 0, 35))
            for wy in range(top + 30, 430, 76):
                for wx in range(x + 28, x + w - 60, 72):
                    d.rectangle((wx, wy, wx + 42, wy + 46), fill="#5d7690", outline="#4a3a2a", width=4)
                    d.rectangle((wx - 4, wy + 46, wx + 46, wy + 52), fill=_shade(col, 0.8))
            if rnd.random() < 0.6:  # AC unit
                ax = x + rnd.randint(30, max(31, w - 90))
                d.rectangle((ax, top + 50, ax + 56, top + 84), fill="#eeeeea", outline=O, width=2)
            x += w + rnd.randint(-10, 10)
        # shop row
        shops = [("CHEMIST", "#2e8b57"), ("CHAI · NAASHTA", "#c0392b"), ("MOBILE", "#1f4e8c"), ("SWEETS", "#d48b1a"),
                 ("HARDWARE", "#6b4a8c")]
        for i, (nm, col) in enumerate(shops):
            sx = 40 + i * 380
            d.rectangle((sx, 440, sx + 340, 600), fill="#4a4a4f", outline=O, width=4)
            for y in range(470, 600, 12):
                d.line([(sx + 10, y), (sx + 330, y)], fill="#5c5c62", width=3)  # shutter
            d.rectangle((sx, 410, sx + 340, 450), fill=col, outline=O, width=3)
            d.text((sx + 170, 430), nm, font=F("ariblk.ttf", 22), fill="white", anchor="mm")
        # pavement and road
        d.rectangle((0, 600, LW, 650), fill="#b0a898")
        d.rectangle((0, 648, LW, 664), fill="#e6dfcd")
        vgrad(d, 664, LH, "#4e5157", "#3d4045")
        d.rectangle((0, 740, LW, 760), fill="#d9c94a")  # median kerb (yellow-black)
        for xx in range(0, LW, 80):
            d.rectangle((xx, 740, xx + 40, 760), fill="#222")
        for xx in range(60, LW, 260):  # far lane dashes
            d.rectangle((xx, 700, xx + 120, 708), fill="#d8d8d0")
        d.rectangle((0, 850, LW, 862), fill="#efefe8")  # stop line
        for xx in range(-40, LW, 110):  # zebra near the camera
            d.polygon([(xx, 900), (xx + 60, 900), (xx + 75, LH), (xx + 5, LH)], fill="#e6e6e0")
        for ax in (520, 1360):  # lane arrows
            d.polygon([(ax, 790), (ax + 26, 820), (ax + 10, 820), (ax + 10, 846), (ax - 10, 846), (ax - 10, 820), (ax - 26, 820)],
                      fill="#e8e8e0")
        # signal on the median, far side (faces the other way: back of the head shown)
        d.rectangle((300, 470, 312, 745), fill="#3a3c40", outline=O, width=2)
        d.rounded_rectangle((280, 420, 332, 520), 8, fill="#2a2c30", outline=O, width=3)
        return im

    # ------------------------------------------------------------------ props
    def _wrap(text, font, width):
        words, lines, cur = text.split(" "), [], ""
        for w in words:
            nxt = (cur + " " + w).strip()
            if font.getlength(nxt) <= width or not cur:
                cur = nxt
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines

    def phone(d, cx, cy, s, t, screen="chat", title="", msgs=(), query="", results=(), amount="", payee="",
              alert=(), name="", number="", tilt=0):
        """A big smartphone held to camera. screen: chat (msgs=[(side 'in'/'out'/'img', text)]), search (query,
        results=[(tag, title, line)] with tag 'AD'/'OFFICIAL'), upi (amount, payee: 'enter PIN' keypad), alert
        (alert=[title, line...], red warning card), call (incoming call: name, number), dnd (driving mode), report
        (title + lines in msgs as a form)."""
        w, h = 520 * s, 1000 * s
        x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
        d.rounded_rectangle((x0 + 10 * s, y0 + 14 * s, x1 + 10 * s, y1 + 14 * s), int(60 * s), fill=(0, 0, 0, 90))  # shadow
        d.rounded_rectangle((x0, y0, x1, y1), int(60 * s), fill="#16181c", outline="#000", width=max(2, int(6 * s)))
        d.rounded_rectangle((x0 + 6 * s, y0 + 6 * s, x1 - 6 * s, y1 - 6 * s), int(54 * s), outline="#3a3e46", width=max(1, int(3 * s)))
        d.rectangle((x1 - 2 * s, y0 + 200 * s, x1 + 8 * s, y0 + 300 * s), fill="#2a2d33")  # side keys
        d.rectangle((x1 - 2 * s, y0 + 330 * s, x1 + 8 * s, y0 + 380 * s), fill="#2a2d33")
        sx0, sy0, sx1, sy1 = x0 + 22 * s, y0 + 22 * s, x1 - 22 * s, y1 - 22 * s
        bgc = {"chat": "#ece5dd", "search": "#ffffff", "upi": "#f4f6fb", "alert": "#2a1616", "call": "#1d2b3a",
               "dnd": "#10233a", "report": "#f4f6fb"}.get(screen, "#ffffff")
        d.rounded_rectangle((sx0, sy0, sx1, sy1), int(42 * s), fill=bgc)
        dark = screen in ("alert", "call", "dnd")
        sc = "#eee" if dark else "#333"
        d.text((sx0 + 40 * s, sy0 + 26 * s), "9:41", font=F("arialbd.ttf", 22 * s), fill=sc, anchor="lm")
        d.rounded_rectangle((sx1 - 80 * s, sy0 + 16 * s, sx1 - 36 * s, sy0 + 36 * s), int(4 * s), outline=sc, width=max(1, int(2 * s)))
        d.rectangle((sx1 - 76 * s, sy0 + 20 * s, sx1 - 50 * s, sy0 + 32 * s), fill=sc)
        d.ellipse((cx - 12 * s, sy0 + 14 * s, cx + 12 * s, sy0 + 38 * s), fill="#000")  # camera punch-hole
        top = sy0 + 50 * s
        iw = sx1 - sx0 - 60 * s
        if screen == "chat":
            d.rectangle((sx0, top, sx1, top + 90 * s), fill="#1f6f5c")
            d.ellipse((sx0 + 20 * s, top + 18 * s, sx0 + 74 * s, top + 72 * s), fill="#a7b3ba")
            d.ellipse((sx0 + 36 * s, top + 26 * s, sx0 + 58 * s, top + 48 * s), fill="#e9eef0")
            d.chord((sx0 + 28 * s, top + 46 * s, sx0 + 66 * s, top + 84 * s), 180, 360, fill="#e9eef0")
            d.text((sx0 + 88 * s, top + 45 * s), title, font=F("arialbd.ttf", 26 * s), fill="white", anchor="lm")
            y = top + 120 * s
            f = F("arial.ttf", 24 * s)
            for side, text in msgs:
                if side == "img":  # a blurred, censored picture: never show what it is
                    bw, bh = 300 * s, 260 * s
                    bx = sx0 + 26 * s
                    d.rounded_rectangle((bx, y, bx + bw, y + bh), int(16 * s), fill="#ffffff")
                    ix0, iy0, ix1, iy1 = bx + 10 * s, y + 10 * s, bx + bw - 10 * s, y + bh - 10 * s
                    d.rectangle((ix0, iy0, ix1, iy1), fill="#8a7f86")
                    for k in range(9):
                        rr = random.Random(k)
                        px, py = ix0 + rr.random() * (ix1 - ix0), iy0 + rr.random() * (iy1 - iy0)
                        r = (30 + rr.random() * 50) * s
                        d.ellipse((max(ix0, px - r), max(iy0, py - r), min(ix1, px + r), min(iy1, py + r)),
                                  fill=rr.choice(["#9d8f96", "#7a6f78", "#a99ca0", "#6e6670"]))
                    d.rectangle((ix0, iy0 + (iy1 - iy0) * 0.42, ix1, iy0 + (iy1 - iy0) * 0.62), fill="#111")
                    d.text(((ix0 + ix1) / 2, iy0 + (iy1 - iy0) * 0.52), text or "MORPHED · NAKLI",
                           font=F("ariblk.ttf", 22 * s), fill="#ff5a4f", anchor="mm")
                    y += bh + 18 * s
                    continue
                lines = _wrap(text, f, iw - 60 * s)
                bh = (len(lines) * 32 + 22) * s
                bw = max(f.getlength(ln) for ln in lines) + 40 * s
                bx = sx1 - 26 * s - bw if side == "out" else sx0 + 26 * s
                d.rounded_rectangle((bx, y, bx + bw, y + bh), int(16 * s), fill="#dcf8c6" if side == "out" else "#ffffff")
                for i, ln in enumerate(lines):
                    d.text((bx + 20 * s, y + (14 + i * 32) * s), ln, font=f, fill="#111")
                y += bh + 16 * s
                if y > sy1 - 120 * s:
                    break
            d.rounded_rectangle((sx0 + 16 * s, sy1 - 84 * s, sx1 - 90 * s, sy1 - 24 * s), int(30 * s), fill="#ffffff")
            d.ellipse((sx1 - 80 * s, sy1 - 86 * s, sx1 - 18 * s, sy1 - 24 * s), fill="#1f8f6f")
        elif screen == "search":
            d.rounded_rectangle((sx0 + 20 * s, top + 10 * s, sx1 - 20 * s, top + 80 * s), int(35 * s), fill="#f1f3f4", outline="#dadce0", width=max(1, int(2 * s)))
            d.ellipse((sx0 + 40 * s, top + 30 * s, sx0 + 66 * s, top + 56 * s), outline="#5f6368", width=max(1, int(4 * s)))
            d.line([(sx0 + 62 * s, top + 52 * s), (sx0 + 74 * s, top + 64 * s)], fill="#5f6368", width=max(1, int(4 * s)))
            d.text((sx0 + 90 * s, top + 45 * s), query, font=F("arial.ttf", 24 * s), fill="#202124", anchor="lm")
            y = top + 110 * s
            for tag, ttl, line in results:
                ad = tag == "AD"
                bh = 210 * s
                if ad:
                    d.rounded_rectangle((sx0 + 12 * s, y - 8 * s, sx1 - 12 * s, y + bh - 14 * s), int(12 * s), fill="#fff7e0")
                d.text((sx0 + 30 * s, y + 14 * s), "Sponsored" if ad else "aasmaanair.in · official",
                       font=F("arialbd.ttf" if ad else "arial.ttf", 20 * s), fill="#202124" if ad else "#188038", anchor="lm")
                for i, ln in enumerate(_wrap(ttl, F("arial.ttf", 28 * s), iw)[:2]):
                    d.text((sx0 + 30 * s, y + (54 + i * 34) * s), ln, font=F("arial.ttf", 28 * s), fill="#1a0dab", anchor="lm")
                yy = y + (54 + 34 * min(2, len(_wrap(ttl, F("arial.ttf", 28 * s), iw)))) * s
                if ad:
                    d.rounded_rectangle((sx0 + 30 * s, yy, sx1 - 30 * s, yy + 56 * s), int(28 * s), fill="#1a73e8")
                    d.text((cx, yy + 28 * s), line, font=F("arialbd.ttf", 26 * s), fill="white", anchor="mm")
                else:
                    d.text((sx0 + 30 * s, yy + 24 * s), line, font=F("arial.ttf", 22 * s), fill="#4d5156", anchor="lm")
                y += bh + 20 * s
        elif screen == "upi":
            d.rectangle((sx0, top, sx1, top + 80 * s), fill="#3b3f8f")
            d.text((cx, top + 40 * s), "UPI · BANK", font=F("arialbd.ttf", 26 * s), fill="white", anchor="mm")
            d.text((cx, top + 130 * s), "Paying", font=F("arial.ttf", 24 * s), fill="#555", anchor="mm")
            d.text((cx, top + 170 * s), payee, font=F("arialbd.ttf", 26 * s), fill="#111", anchor="mm")
            d.text((cx, top + 245 * s), amount, font=F("ariblk.ttf", 64 * s), fill="#111", anchor="mm")
            d.rounded_rectangle((sx0 + 40 * s, top + 300 * s, sx1 - 40 * s, top + 350 * s), int(8 * s), fill="#ffe1df")
            d.text((cx, top + 325 * s), "MONEY WILL BE DEBITED", font=F("arialbd.ttf", 20 * s), fill="#c0392b", anchor="mm")
            d.text((cx, top + 395 * s), "ENTER 6-DIGIT UPI PIN", font=F("arialbd.ttf", 24 * s), fill="#333", anchor="mm")
            for i in range(6):
                px = cx + (i - 2.5) * 52 * s
                d.line([(px - 18 * s, top + 450 * s), (px + 18 * s, top + 450 * s)], fill="#333", width=max(1, int(3 * s)))
                if i < int(t * 2) % 5:
                    d.ellipse((px - 9 * s, top + 425 * s, px + 9 * s, top + 443 * s), fill="#333")
            keys = "123456789<0>"
            for i, k in enumerate(keys):
                kx = sx0 + (60 + (i % 3) * 140) * s
                ky = top + (500 + (i // 3) * 92) * s
                d.rounded_rectangle((kx, ky, kx + 110 * s, ky + 76 * s), int(14 * s), fill="#e3e6ee")
                d.text((kx + 55 * s, ky + 38 * s), {"<": "DEL", ">": "OK"}.get(k, k), font=F("arialbd.ttf", 30 * s), fill="#222", anchor="mm")
        elif screen == "alert":
            d.rounded_rectangle((sx0 + 24 * s, top + 60 * s, sx1 - 24 * s, sy1 - 80 * s), int(24 * s), fill="#3a1d1d", outline="#ff6b4a", width=max(2, int(4 * s)))
            bolt = [(cx + 10 * s, top + 110 * s), (cx - 50 * s, top + 240 * s), (cx - 6 * s, top + 240 * s),
                    (cx - 30 * s, top + 340 * s), (cx + 56 * s, top + 196 * s), (cx + 12 * s, top + 196 * s), (cx + 40 * s, top + 110 * s)]
            d.polygon(bolt, fill="#ffd23f", outline="#8a5a00")
            y = top + 390 * s
            for i, ln in enumerate(alert):
                f = F("ariblk.ttf", (34 if i == 0 else 24) * s)
                for sub in _wrap(ln, f, iw - 40 * s):
                    d.text((cx, y), sub, font=f, fill="#ff8a6a" if i == 0 else "#f2e6e0", anchor="mm")
                    y += (46 if i == 0 else 36) * s
                y += 14 * s
        elif screen == "call":
            d.text((cx, top + 120 * s), "Incoming call", font=F("arial.ttf", 26 * s), fill="#b8c4d0", anchor="mm")
            d.ellipse((cx - 80 * s, top + 180 * s, cx + 80 * s, top + 340 * s), fill="#5b6b7a")
            d.text((cx, top + 260 * s), (name or "?")[:1], font=F("ariblk.ttf", 80 * s), fill="white", anchor="mm")
            d.text((cx, top + 400 * s), name, font=F("arialbd.ttf", 36 * s), fill="white", anchor="mm")
            d.text((cx, top + 450 * s), number, font=F("arial.ttf", 26 * s), fill="#b8c4d0", anchor="mm")
            pulse = 6 * math.sin(t * 8)
            for bx, col in ((cx - 120 * s, "#e74c3c"), (cx + 120 * s, "#2ecc71")):
                r = (56 + (pulse if col == "#2ecc71" else 0)) * s
                d.ellipse((bx - r, sy1 - 200 * s - r, bx + r, sy1 - 200 * s + r), fill=col)
        elif screen == "dnd":
            d.ellipse((cx - 110 * s, top + 140 * s, cx + 110 * s, top + 360 * s), fill="#1f4e8c")
            d.rounded_rectangle((cx - 70 * s, top + 220 * s, cx + 70 * s, top + 290 * s), int(16 * s), fill="white")  # car icon
            d.polygon([(cx - 46 * s, top + 222 * s), (cx - 26 * s, top + 188 * s), (cx + 26 * s, top + 188 * s), (cx + 46 * s, top + 222 * s)], fill="white")
            d.ellipse((cx - 56 * s, top + 280 * s, cx - 26 * s, top + 310 * s), fill="#10233a")
            d.ellipse((cx + 26 * s, top + 280 * s, cx + 56 * s, top + 310 * s), fill="#10233a")
            d.text((cx, top + 430 * s), title or "DRIVING MODE ON", font=F("ariblk.ttf", 34 * s), fill="white", anchor="mm")
            y = top + 500 * s
            for _, ln in msgs:
                for sub in _wrap(ln, F("arial.ttf", 24 * s), iw):
                    d.text((cx, y), sub, font=F("arial.ttf", 24 * s), fill="#b8d0ea", anchor="mm")
                    y += 34 * s
        elif screen == "report":
            d.rectangle((sx0, top, sx1, top + 90 * s), fill="#0b3d6e")
            d.text((cx, top + 45 * s), title or "cybercrime.gov.in", font=F("arialbd.ttf", 26 * s), fill="white", anchor="mm")
            y = top + 130 * s
            for tag, ln in msgs:
                on = tag == "on"
                d.rounded_rectangle((sx0 + 26 * s, y, sx1 - 26 * s, y + 70 * s), int(10 * s),
                                    fill="#e3f0ff" if on else "#ffffff", outline="#0b3d6e" if on else "#c9d2dc", width=max(1, int(3 * s)))
                d.text((sx0 + 46 * s, y + 35 * s), ln, font=F("arialbd.ttf" if on else "arial.ttf", 22 * s), fill="#0b3d6e" if on else "#333", anchor="lm")
                y += 88 * s
        d.rounded_rectangle((cx - 70 * s, sy1 - 16 * s, cx + 70 * s, sy1 - 8 * s), int(4 * s), fill="#888" if not dark else "#ccc")  # home bar
        d.polygon([(x0 + 40 * s, y0 + 40 * s), (x0 + 150 * s, y0 + 40 * s), (x0 + 40 * s, y0 + 300 * s)], fill=(255, 255, 255, 18))  # glass glint

    def bolt(d, x, y, s, t, to=(960, 760), at=(0.5, 2.4), flash=0.45, seed=3):
        """Lightning from (x, y) in the clouds down to `to`, with branches, a soft halo and a white sky flash. Shown only
        for ~0.3 s after each time in `at` (scene seconds), flickering twice."""
        live = [t - a for a in at if 0 <= t - a < 0.32]
        if not live:
            return
        u = live[0]
        k = 1.0 if u < 0.08 or 0.16 < u < 0.24 else 0.45
        if flash:
            d.rectangle((0, 0, LW, LH), fill=(235, 240, 255, int(255 * flash * k * 0.55)))
        rnd = random.Random(seed)
        pts, n = [(x, y)], 14
        for i in range(1, n + 1):
            f = i / n
            px = x + (to[0] - x) * f + (rnd.random() - 0.5) * 90 * s * (1 - f * 0.6)
            py = y + (to[1] - y) * f
            pts.append((px, py))
        pts[-1] = to
        for wd, col in ((34, (170, 190, 255, int(60 * k))), (16, (210, 225, 255, int(150 * k))), (6, (255, 255, 255, 255))):
            d.line(pts, fill=col, width=max(2, int(wd * s)), joint="curve")
        for b in (3, 6, 9):  # side branches
            bx, by = pts[b]
            q = [(bx, by)]
            dirn = 1 if b % 2 else -1
            for j in range(1, 8):
                q.append((q[-1][0] + dirn * (8 + rnd.random() * 18) * s, q[-1][1] + (14 + rnd.random() * 14) * s))
            d.line(q, fill=(220, 230, 255, int(200 * k)), width=max(2, int(4 * s)))
        d.ellipse((to[0] - 90 * s, to[1] - 40 * s, to[0] + 90 * s, to[1] + 40 * s), fill=(255, 250, 220, int(160 * k)))

    def crops(d, x, by, s, t, w=600, h=230, wind=1.0):
        """A row of ripe wheat right in front of the camera (drawn over actors to hide crouched legs); sways in the wind.
        Back stalks darker, front stalks lighter, each with a blade leaf and a bearded ear."""
        rnd = random.Random(int(x))
        n = int(w / 5)
        for layer in (0, 1):
            for i in range(n):
                sx = x - w / 2 + (i + rnd.random()) * w / n
                hh = h * s * (0.7 + rnd.random() * 0.4) * (1.0 if layer else 1.12)
                sway = (10 + 8 * rnd.random()) * s * wind * math.sin(t * 2.6 + i * 0.35)
                col = rnd.choice(["#b8963e", "#a4842f", "#c9a64a", "#8e7228"])
                if not layer:
                    col = _shade(col, 0.72)
                tip = (sx + sway, by - hh)
                mid = ((sx + tip[0]) / 2 + sway * 0.2, by - hh / 2)
                d.line([(sx, by + 4), mid, tip], fill=col, width=max(2, int(4 * s)), joint="curve")
                side = 1 if rnd.random() < 0.5 else -1
                d.polygon([(mid[0], mid[1] + 30 * s), (mid[0] + side * 34 * s + sway * 0.4, mid[1] - 10 * s),
                           (mid[0] + side * 6 * s, mid[1] + 20 * s)], fill=_shade(col, 0.85))  # blade leaf
                ex, ey = tip
                d.ellipse((ex - 7 * s, ey - 32 * s, ex + 7 * s, ey + 6 * s), fill=_shade(col, 1.12), outline=_shade(col, 0.6), width=max(1, int(2 * s)))
                for j in range(3):
                    d.line([(ex, ey - 26 * s + j * 9 * s), (ex - 14 * s + sway * 0.3, ey - 44 * s + j * 9 * s)], fill=_shade(col, 0.8), width=max(1, int(2 * s)))
                    d.line([(ex, ey - 26 * s + j * 9 * s), (ex + 12 * s + sway * 0.3, ey - 44 * s + j * 9 * s)], fill=_shade(col, 0.8), width=max(1, int(2 * s)))

    def signal(d, x, by, s, t, state="red", num=""):
        """Traffic signal on a striped pole: hooded red / amber / green lamps (the lit one glows), countdown below."""
        top = by - 640 * s
        d.rectangle((x - 12 * s, top + 300 * s, x + 12 * s, by), fill="#3a3c40", outline=O, width=max(2, int(3 * s)))
        for k in range(6):
            yy = by - (40 + k * 60) * s
            d.rectangle((x - 12 * s, yy - 30 * s, x + 12 * s, yy), fill="#f2f2f2" if k % 2 else "#222")
        d.rounded_rectangle((x - 60 * s, top, x + 60 * s, top + 330 * s), int(18 * s), fill="#25272b", outline=O, width=max(2, int(4 * s)))
        for i, (nm, on, off) in enumerate((("red", "#ff3b30", "#4a1a18"), ("amber", "#ffb52e", "#4a3a14"), ("green", "#2ee66b", "#163a22"))):
            cy = top + (60 + i * 104) * s
            lit = nm == state
            if lit:
                d.ellipse((x - 70 * s, cy - 70 * s, x + 70 * s, cy + 70 * s), fill=_rgb(on) + (70,))
            d.ellipse((x - 40 * s, cy - 40 * s, x + 40 * s, cy + 40 * s), fill=on if lit else off, outline=O, width=max(1, int(3 * s)))
            if lit:
                d.ellipse((x - 26 * s, cy - 30 * s, x - 6 * s, cy - 12 * s), fill=(255, 255, 255, 120))
            d.arc((x - 50 * s, cy - 50 * s, x + 50 * s, cy + 50 * s), 190, 350, fill="#111", width=max(2, int(8 * s)))  # hood
        if num:
            d.rounded_rectangle((x - 54 * s, top + 344 * s, x + 54 * s, top + 420 * s), int(8 * s), fill="#111", outline=O, width=2)
            d.text((x, top + 382 * s), str(num), font=F("ariblk.ttf", 50 * s), fill="#ff3b30" if state == "red" else "#2ee66b", anchor="mm")

    def bike(d, cx, by, s, t, colour="#7a1f24", plate="", flip=False, moving=False):
        """A commuter motorbike, side view: spoked wheels with tyres, mudguards, swingarm, finned engine, chrome exhaust,
        fuel tank with stripe and highlight, seat, side panel, tail light, fork, headlight, handlebar with mirror, and
        a rear number plate (plate="" = no plate: a dark empty bracket)."""
        m = -1 if flip else 1
        bob = 2 * math.sin(t * 14) if moving else 0

        def P(px, py, up=True):
            return (cx + m * px * s, by + (py + (bob if up and py < -150 else 0)) * s)

        def poly(pts, fill, w=3):
            d.polygon([P(*p) for p in pts], fill=fill, outline=O, width=max(2, int(w * s)))

        def ln(pts, col, w):
            d.line([P(*p) for p in pts], fill=col, width=max(2, int(w * s)), joint="curve")

        def circ(px, py, r, fill, w=3, outline=O):
            c = P(px, py)
            d.ellipse((c[0] - r * s, c[1] - r * s, c[0] + r * s, c[1] + r * s), fill=fill, outline=outline, width=max(1, int(w * s)))

        def arc(px, py, r, a0, a1, col, w):
            c = P(px, py)
            if m < 0:
                a0, a1 = 180 - a1, 180 - a0
            d.arc((c[0] - r * s, c[1] - r * s, c[0] + r * s, c[1] + r * s), a0, a1, fill=col, width=max(2, int(w * s)))
        d.ellipse((cx - 330 * s, by - 12 * s, cx + 330 * s, by + 12 * s), fill=(0, 0, 0, 80))  # ground shadow
        for wx in (-210, 215):  # wheels: tyre, rim, spokes, hub, brake drum
            circ(wx, -95, 95, "#141414", 4)
            circ(wx, -95, 74, "#2c2e33", 2)
            circ(wx, -95, 66, "#d2d5da", 2, "#8a8e95")
            for k in range(16):
                a = k * math.pi / 8 + (t * 10 if moving else 0)
                c = P(wx, -95)
                d.line([(c[0] + math.cos(a) * 14 * s, c[1] + math.sin(a) * 14 * s), (c[0] + math.cos(a + 0.4) * 64 * s, c[1] + math.sin(a + 0.4) * 64 * s)],
                       fill="#8d9198", width=max(1, int(2 * s)))
            circ(wx, -95, 24, "#7d8188", 3)
            circ(wx, -95, 8, "#3a3c40", 1)
        arc(-210, -95, 110, 185, 320, colour, 16)  # rear mudguard
        arc(215, -95, 108, 215, 300, colour, 14)  # front mudguard
        ln([(-210, -95), (-40, -128)], "#2b2d33", 16)  # swingarm
        ln([(-200, -100), (-150, -230)], "#55585e", 10)  # rear shock
        ln([(-196, -110), (-154, -220)], "#c9ccd1", 4)
        ln([(150, -295), (-40, -200), (-40, -125)], "#2b2d33", 16)  # main frame tube
        # engine + crankcase with cooling fins
        poly([(-60, -190), (70, -190), (90, -150), (80, -80), (-50, -78), (-70, -120)], "#7b7f86")
        for k in range(5):
            ln([(-50, -180 + k * 20), (75, -180 + k * 20)], "#5c6066", 4)
        circ(10, -100, 26, "#9aa0a8", 3)
        ln([(70, -100), (-140, -112), (-300, -128)], "#bfc3c9", 18)  # exhaust
        ln([(60, -104), (-140, -116), (-298, -132)], "#f4f5f7", 5)
        circ(-300, -128, 9, "#333", 2)
        ln([(-20, -70), (30, -70)], "#333", 8)  # foot peg
        # side panel, seat, tail
        poly([(-160, -228), (-40, -232), (-50, -168), (-150, -172)], colour)
        poly([(-230, -236), (-200, -262), (-8, -266), (14, -240), (-210, -226)], "#151515")
        ln([(-196, -256), (-20, -260)], "#2e2e30", 4)
        poly([(-330, -222), (-230, -238), (-215, -212), (-320, -200)], colour)
        poly([(-342, -226), (-326, -228), (-322, -204), (-338, -202)], "#ff3b30", 2)
        # tank
        poly([(-10, -240), (24, -292), (140, -298), (170, -258), (120, -228)], colour)
        ln([(30, -262), (150, -268)], "#e8e8ea", 8)
        ln([(40, -284), (130, -288)], (255, 255, 255, 120), 5)
        # fork, headlight, handlebar, mirror
        ln([(215, -95), (160, -310)], "#c9ccd1", 14)
        ln([(205, -110), (152, -300)], "#8d9198", 4)
        poly([(180, -330), (226, -326), (230, -276), (184, -270)], "#2b2d33")  # headlight shell
        circ(214, -300, 28, "#f6f2d4", 3)
        circ(206, -308, 9, "#ffffff", 0, "#ffffff")
        ln([(165, -330), (130, -358), (80, -362)], "#1d1f24", 10)
        ln([(80, -362), (60, -362)], "#111", 14)  # grip
        ln([(132, -356), (118, -430)], "#1d1f24", 4)
        circ(118, -436, 14, "#3a3c40", 3)
        # rear number plate
        pc = P(-300, -178)
        d.rectangle((pc[0] - 44 * s, pc[1] - 20 * s, pc[0] + 44 * s, pc[1] + 20 * s), fill="#f4f4f0" if plate else "#2b2d33", outline=O, width=2)
        if plate:
            d.text(pc, plate, font=F("ariblk.ttf", min(15, 150 / max(1, len(plate))) * s), fill="#111", anchor="mm")

    L._BG.update({"d-khet-storm": bg_khet_storm, "d-pumphouse": bg_pumphouse, "d-school-gate": bg_school_gate,
                  "d-chauraha": bg_chauraha})
    L.LPROPS.update({"d-phone": phone, "d-bolt": bolt, "d-crops": crops, "d-signal": signal, "d-bike": bike})
