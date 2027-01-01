"""Batch g backgrounds and props (RK-67..71): railway platform, wedding lawn, rooftop with clotheslines,
monkeys, phone screens, a free USB charging kiosk, car keys and a biscuit packet.

Backgrounds: g-station, g-shaadi-lawn, g-chhat
Props: g-monkey, g-phone, g-usb-kiosk, g-keys, g-biscuits
"""
import math
import random

from PIL import Image, ImageDraw

import engine as E

LW, LH = 1920, 1080


def _f(name, size):
    return E.F(name, max(8, int(size)))


def _mix(c1, c2, k):
    a = tuple(int(c1[i:i + 2], 16) for i in (1, 3, 5)) if isinstance(c1, str) else c1[:3]
    b = tuple(int(c2[i:i + 2], 16) for i in (1, 3, 5)) if isinstance(c2, str) else c2[:3]
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def _grad(d, y0, y1, c0, c1, x0=0, x1=LW):
    for y in range(int(y0), int(y1)):
        k = (y - y0) / max(1, (y1 - y0))
        d.line([(x0, y), (x1, y)], fill=_mix(c0, c1, k), width=2)


# =========================================================================== backgrounds
def bg_station():
    """Railway platform at night: corrugated canopy on steel trusses, tube lights, a blue sleeper coach waiting at the
    platform, cream-and-green pillars, a departure board, a hanging clock, a bench, tactile yellow edge strip, tiles."""
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im, "RGBA")
    rnd = random.Random(69)
    _grad(d, 0, 300, "#0b1430", "#1d2a4a")
    # far side: city lights beyond the tracks
    for _ in range(70):
        x, y = rnd.randrange(LW), rnd.randrange(170, 280)
        d.rectangle((x, y, x + 5, y + 7), fill=rnd.choice(["#f6d36b", "#e9e3c0", "#9fb7e8"]))
    # the coach (ICF blue) standing at the platform
    cy0, cy1 = 250, 650
    d.rectangle((0, cy0 + 20, LW, cy1), fill="#23488f")
    d.rectangle((0, cy0, LW, cy0 + 26), fill="#5b6470", outline="#2b2f36", width=3)  # roof edge
    d.rectangle((0, cy0 + 26, LW, cy0 + 36), fill="#1a3570")
    d.rectangle((0, 520, LW, 540), fill="#e9c43a")  # yellow band
    d.rectangle((0, 548, LW, 556), fill="#e9c43a")
    for x0 in range(-40, LW, 640):  # one coach length = doors + windows + a gap between coaches
        d.rectangle((x0 + 600, cy0, x0 + 640, cy1), fill="#1b1f2a")  # vestibule gap
        for dx in (20, 520):  # doors
            d.rectangle((x0 + dx, 320, x0 + dx + 70, cy1 - 10), fill="#1f3f7d", outline="#0f1d3b", width=4)
            d.rectangle((x0 + dx + 14, 340, x0 + dx + 56, 410), fill="#ffe7a6", outline="#0f1d3b", width=3)
            d.rectangle((x0 + dx + 54, 450, x0 + dx + 62, 500), fill="#c9ced6")  # handle
        for k in range(4):  # windows with bars, warm light inside
            wx = x0 + 120 + k * 98
            d.rounded_rectangle((wx, 330, wx + 76, 420), 8, fill="#f3d58a", outline="#0f1d3b", width=4)
            d.rectangle((wx + 4, 334, wx + 72, 350), fill=(120, 90, 50, 120))  # top shade
            for b in range(1, 5):
                d.line([(wx, 330 + b * 18), (wx + 76, 330 + b * 18)], fill="#6b6f78", width=3)
            if rnd.random() < 0.6:  # passenger silhouette
                px = wx + rnd.randint(18, 56)
                d.ellipse((px - 12, 360, px + 12, 386), fill=(60, 45, 40, 200))
                d.rectangle((px - 18, 384, px + 18, 420), fill=(60, 45, 40, 200))
        d.text((x0 + 330, 470), "S4", font=_f("ariblk.ttf", 34), fill="#f2f2f2", anchor="mm")
        d.text((x0 + 330, 500), "SLEEPER", font=_f("arial.ttf", 18), fill="#dfe6f5", anchor="mm")
    d.rectangle((0, 600, LW, cy1), fill=(0, 0, 0, 70))  # coach underframe shade
    # canopy: corrugated roof + trusses
    d.rectangle((0, 0, LW, 120), fill="#5d6570")
    for x in range(0, LW, 24):
        d.line([(x, 0), (x, 120)], fill="#4e555f", width=6)
    d.rectangle((0, 112, LW, 140), fill="#3a3f47")
    for x0 in range(0, LW, 240):
        d.line([(x0, 140), (x0 + 120, 210), (x0 + 240, 140)], fill="#3a3f47", width=8)  # truss
        d.line([(x0 + 120, 140), (x0 + 120, 210)], fill="#3a3f47", width=6)
    d.line([(0, 210), (LW, 210)], fill="#2f343b", width=10)
    for x in (300, 900, 1500):  # tube lights with a glow
        d.line([(x + 40, 210), (x + 40, 236)], fill="#2f343b", width=4)
        d.line([(x + 160, 210), (x + 160, 236)], fill="#2f343b", width=4)
        for k in range(6):
            d.ellipse((x - 80 - k * 30, 200 - k * 15, x + 280 + k * 30, 290 + k * 30), fill=(255, 250, 225, 7))
        d.rounded_rectangle((x, 234, x + 200, 254), 9, fill="#fbf7e3", outline="#666", width=3)
    # departure board hanging from the truss
    d.line([(930, 210), (930, 250)], fill="#2f343b", width=5)
    d.line([(1250, 210), (1250, 250)], fill="#2f343b", width=5)
    d.rounded_rectangle((900, 248, 1280, 330), 8, fill="#101114", outline="#555", width=5)
    d.text((1090, 272), "12345  RAAT EXPRESS", font=_f("ariblk.ttf", 26), fill="#ff9f2e", anchor="mm")
    d.text((1090, 308), "22:40   PF 3   ON TIME", font=_f("ariblk.ttf", 24), fill="#ffd24a", anchor="mm")
    # platform floor (tiles in perspective) and the yellow tactile edge strip
    d.rectangle((0, 650, LW, LH), fill="#9a958c")
    d.rectangle((0, 650, LW, 668), fill="#d9d5cc")  # coping
    d.rectangle((0, 668, LW, 700), fill="#e6c22e")  # tactile strip
    for x in range(0, LW, 22):
        for y in (676, 690):
            d.ellipse((x + 6, y - 4, x + 14, y + 4), fill="#c9a622")
    for y in (760, 850, 960):
        d.line([(0, y), (LW, y)], fill="#87827a", width=3)
    for k in range(-14, 15):
        d.line([(LW / 2 + k * 90, 700), (LW / 2 + k * 190, LH)], fill="#87827a", width=3)
    # pillars (cream with green base) holding the canopy
    for px in (160, 760, 1360):
        d.rectangle((px, 210, px + 64, 1080), fill="#e8dfc6", outline="#6d6553", width=4)
        d.rectangle((px + 44, 210, px + 64, 1080), fill=(0, 0, 0, 40))  # shade side
        d.rectangle((px - 8, 900, px + 72, 1080), fill="#2f7a4c", outline="#1d4a2e", width=4)
        d.rectangle((px - 12, 892, px + 76, 906), fill="#3e8e5c")
        d.rectangle((px - 10, 210, px + 74, 230), fill="#cfc4a5", outline="#6d6553", width=3)
    d.rounded_rectangle((774, 560, 950, 616), 6, fill="#f6f1e0", outline="#333", width=4)  # PF number board
    d.text((862, 588), "PLATFORM 3", font=_f("ariblk.ttf", 22), fill="#1b3f8f", anchor="mm")
    # hanging clock (reads 22:31)
    d.line([(540, 210), (540, 270)], fill="#2f343b", width=4)
    d.ellipse((490, 266, 590, 366), fill="#f7f5ee", outline="#222", width=7)
    for k in range(12):
        a = k * math.pi / 6
        d.line([(540 + 40 * math.sin(a), 316 - 40 * math.cos(a)), (540 + 46 * math.sin(a), 316 - 46 * math.cos(a))], fill="#222", width=3)
    d.line([(540, 316), (540 + 22 * math.sin(-0.5), 316 - 22 * math.cos(-0.5))], fill="#111", width=6)
    d.line([(540, 316), (540 + 36 * math.sin(3.25), 316 - 36 * math.cos(3.25))], fill="#111", width=4)
    # bench on the right
    d.rectangle((1560, 820, 1880, 846), fill="#4f6a8a", outline="#22303f", width=4)
    d.rectangle((1560, 760, 1880, 790), fill="#4f6a8a", outline="#22303f", width=4)
    for lx in (1590, 1840):
        d.rectangle((lx, 790, lx + 14, 940), fill="#3a3f47")
    d.ellipse((1540, 930, 1900, 960), fill=(0, 0, 0, 60))
    return im


def bg_shaadi_lawn():
    """Wedding lawn late at night: marigold entry arch 'SHUBH VIVAH', a striped shamiana with fairy lights, round tables,
    lit trees, a gravel drive where cars park, warm haze on a dark sky."""
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im, "RGBA")
    rnd = random.Random(71)
    _grad(d, 0, 560, "#070b1f", "#2a1d3a")
    for _ in range(60):
        x, y = rnd.randrange(LW), rnd.randrange(0, 300)
        d.point((x, y), fill="#d8d8f0")
    # boundary wall with lamp posts along the back of the lawn
    d.rectangle((0, 520, LW, 622), fill="#3a2a2e")
    for x in range(0, LW, 80):
        d.rectangle((x, 520, x + 78, 528), fill="#5a434a")
        d.line([(x, 528), (x, 622)], fill="#2c1f23", width=2)
    for lx in range(60, LW, 420):
        d.rectangle((lx - 5, 440, lx + 5, 522), fill="#222")
        d.ellipse((lx - 16, 424, lx + 16, 452), fill="#fff0c0")
        for k in range(5):
            d.ellipse((lx - 30 - k * 14, 410 - k * 10, lx + 30 + k * 14, 466 + k * 10), fill=(255, 220, 150, 10))
    # trees wrapped in lights
    for tx in (120, 560, 1780):
        d.rectangle((tx - 14, 360, tx + 14, 600), fill="#2b1f18")
        for k in range(5):
            r = 120 - k * 10
            d.ellipse((tx - r, 200 + k * 26, tx + r, 420 + k * 20), fill=(16 + k * 3, 40 + k * 4, 26, 255))
        for _ in range(60):
            a, r = rnd.random() * math.tau, rnd.random() * 110
            x, y = tx + r * math.cos(a), 320 + 0.8 * r * math.sin(a)
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=rnd.choice(["#ffd86b", "#fff1b0", "#ff9e5e"]))
    # shamiana (striped tent) in the middle
    tx0, tx1, ty = 700, 1560, 300
    d.polygon([(tx0 - 40, ty + 60), ((tx0 + tx1) / 2, ty - 90), (tx1 + 40, ty + 60)], fill="#c83b3b", outline="#6b1d1d")
    for k in range(9):  # roof stripes
        x = tx0 - 40 + k * (tx1 - tx0 + 80) / 8
        d.line([((tx0 + tx1) / 2, ty - 90), (x, ty + 60)], fill="#f3e6c8", width=10)
    d.rectangle((tx0, ty + 60, tx1, 620), fill="#f6ecd4")
    for k in range(16):  # vertical stripes of the walls
        if k % 2:
            x = tx0 + k * (tx1 - tx0) / 16
            d.rectangle((x, ty + 60, x + (tx1 - tx0) / 16, 620), fill="#d84a4a")
    d.rectangle((tx0 + 160, 420, tx1 - 160, 620), fill="#ffe3a0")  # open front, lit inside
    for k in range(6):
        d.ellipse((tx0 + 100 - k * 30, 380 - k * 10, tx1 - 100 + k * 30, 640 + k * 10), fill=(255, 200, 120, 8))
    d.rectangle((tx0 + 200, 430, tx1 - 200, 520), fill="#d8a24a")  # stage backdrop of flowers
    for i in range(24):
        for j in range(3):
            d.ellipse((tx0 + 210 + i * 19, 440 + j * 26, tx0 + 226 + i * 19, 456 + j * 26), fill=["#ff6f91", "#fff3c4", "#ff9d1e"][(i + j) % 3])
    for k, gx in enumerate((tx0 + 230, tx0 + 330, tx1 - 330, tx1 - 250)):  # guests, dancing silhouettes
        hop = 4 * (k % 2)
        d.ellipse((gx - 12, 500 - hop, gx + 12, 524 - hop), fill=(90, 50, 40, 230))
        d.polygon([(gx - 20, 600), (gx - 14, 526 - hop), (gx + 14, 526 - hop), (gx + 20, 600)], fill=[(150, 40, 80, 230), (40, 70, 140, 230)][k % 2])
    for k in range(4):  # round tables inside with white cloths and chairs
        cx = tx0 + 250 + k * 120
        d.ellipse((cx - 50, 560, cx + 50, 586), fill="#ffffff", outline="#c8b89a", width=3)
        d.rectangle((cx - 50, 573, cx + 50, 616), fill="#f8f4ec")
        d.rectangle((cx - 70, 560, cx - 60, 616), fill="#c03a6a")
        d.rectangle((cx + 60, 560, cx + 70, 616), fill="#c03a6a")
    d.rectangle((tx0, ty + 56, tx1, ty + 76), fill="#e7b33a")  # gold valance
    for k in range(30):
        x = tx0 + k * (tx1 - tx0) / 29
        d.polygon([(x - 14, ty + 76), (x + 14, ty + 76), (x, ty + 96)], fill="#e7b33a")
    # fairy light strings swagged across the top
    for row, (y0, sag) in enumerate(((150, 60), (210, 50))):
        for seg in range(4):
            xa, xb = seg * LW / 4, (seg + 1) * LW / 4
            pts = [(xa + (xb - xa) * i / 20, y0 + sag * math.sin(math.pi * i / 20)) for i in range(21)]
            d.line(pts, fill="#2a2a2a", width=2)
            for i, (x, y) in enumerate(pts[1:-1]):
                c = ["#ffd24a", "#ff6b6b", "#7fd0ff", "#a6ff7a"][(i + row) % 4]
                d.ellipse((x - 6, y - 2, x + 6, y + 10), fill=c)
                d.ellipse((x - 14, y - 8, x + 14, y + 16), fill=c + "22" if isinstance(c, str) else c)
    # entry arch with marigolds on the left
    ax0, ax1 = 220, 600
    for ax in (ax0, ax1):
        d.rectangle((ax - 26, 330, ax + 26, 690), fill="#f0e3c0", outline="#8a6b2e", width=4)
        for y in range(340, 690, 22):
            d.ellipse((ax - 30, y, ax - 8, y + 22), fill="#ff9d1e")
            d.ellipse((ax + 8, y, ax + 30, y + 22), fill="#ffcf2e")
    d.chord((ax0 - 26, 210, ax1 + 26, 450), 180, 360, fill="#f0e3c0", outline="#8a6b2e", width=5)
    d.chord((ax0 + 30, 260, ax1 - 30, 450), 180, 360, fill="#2a1d3a")
    d.rounded_rectangle((ax0 + 40, 290, ax1 - 40, 350), 10, fill="#b8213a", outline="#ffcf2e", width=4)
    d.text(((ax0 + ax1) / 2, 320), "SHUBH VIVAH", font=_f("ariblk.ttf", 34), fill="#ffe08a", anchor="mm")
    for i in range(14):  # marigold garland hanging across the arch
        x = ax0 + 20 + i * (ax1 - ax0 - 40) / 13
        y = 360 + 30 * math.sin(math.pi * i / 13)
        d.ellipse((x - 10, y - 10, x + 10, y + 10), fill="#ff9d1e" if i % 2 else "#ffcf2e", outline="#b45f0c")
    # lawn, then the gravel drive in front where the cars stand
    d.rectangle((0, 620, LW, LH), fill="#1f3d22")
    for _ in range(500):
        x, y = rnd.randrange(LW), rnd.randrange(625, 760)
        d.line([(x, y), (x + rnd.randint(-3, 3), y - 8)], fill=(60, 110, 60, 160), width=2)
    d.rectangle((0, 760, LW, LH), fill="#5c5650")
    for _ in range(1400):
        x, y = rnd.randrange(LW), rnd.randrange(762, LH)
        d.ellipse((x, y, x + 4, y + 3), fill=rnd.choice([(130, 122, 112, 255), (70, 66, 60, 255), (150, 140, 128, 255)]))
    d.rectangle((0, 752, LW, 768), fill="#8f8a82")  # kerb
    for x in range(0, LW, 120):
        d.rectangle((x, 752, x + 60, 768), fill="#d8d3ca")
    d.ellipse((600, 700, 1700, 900), fill=(255, 190, 110, 18))  # warm spill from the tent
    return im


def bg_chhat():
    """Afternoon rooftop: parapet with a drain spout, clotheslines with drying clothes, a water tank on a stand, the
    stair-room (mumty) door to go back indoors, a neem tree leaning in from the neighbour's side, neighbouring roofs."""
    im = Image.new("RGB", (LW, LH))
    d = ImageDraw.Draw(im, "RGBA")
    rnd = random.Random(70)
    _grad(d, 0, 640, "#7fb4e6", "#d9ecf7")
    for cx, cy, w in ((300, 120, 220), (1200, 90, 300)):  # clouds
        for k in range(4):
            d.ellipse((cx + k * w / 5 - w / 3, cy - 30 + (k % 2) * 14, cx + k * w / 5 + w / 3, cy + 40), fill=(255, 255, 255, 200))
    # neighbouring houses with their own water tanks
    for x0, w, h, col in ((0, 380, 260, "#d8b48a"), (700, 420, 200, "#c9c2b0"), (1180, 360, 300, "#e0c6a0"), (1580, 360, 240, "#bfa98e")):
        d.rectangle((x0, 640 - h, x0 + w, 640), fill=col, outline="#7a6a58", width=4)
        d.rectangle((x0 + w - 60, 640 - h, x0 + w, 640), fill=(0, 0, 0, 30))
        for k in range(int(w // 120)):
            wx = x0 + 40 + k * 120
            d.rectangle((wx, 640 - h + 50, wx + 60, 640 - h + 120), fill="#5a6b7a", outline="#4a3a2a", width=4)
            d.rectangle((wx - 6, 640 - h + 44, wx + 66, 640 - h + 52), fill="#8a7a64")
        d.rectangle((x0 - 6, 640 - h - 18, x0 + w + 6, 640 - h), fill=_mix(col, "#000000", 0.18), outline="#6a5a48", width=3)
        tx = x0 + w // 2
        d.rounded_rectangle((tx - 40, 640 - h - 90, tx + 40, 640 - h - 18), 12, fill="#2b2b2b", outline="#111", width=4)
    # neem tree leaning in from the right
    d.polygon([(1900, 640), (1850, 640), (1720, 300), (1760, 290)], fill="#5a4030", outline="#2e2018")
    d.line([(1740, 330), (1600, 250)], fill="#5a4030", width=16)
    for _ in range(80):
        cx, cy = rnd.randint(1500, 1920), rnd.randint(140, 420)
        r = rnd.randint(28, 60)
        g = rnd.randint(70, 120)
        d.ellipse((cx - r, cy - r * 0.8, cx + r, cy + r * 0.8), fill=(40, g, 45, 255))
    for _ in range(60):
        cx, cy = rnd.randint(1500, 1920), rnd.randint(140, 400)
        d.ellipse((cx - 14, cy - 8, cx + 14, cy + 8), fill=(120, 170, 80, 200))
    # roof floor and parapet
    d.rectangle((0, 640, LW, LH), fill="#c8bba8")
    for y in (760, 900):
        d.line([(0, y), (LW, y)], fill="#b4a792", width=3)
    for k in range(-10, 11):
        d.line([(LW / 2 + k * 120, 680), (LW / 2 + k * 260, LH)], fill="#b9ac98", width=2)
    for _ in range(40):  # stains and patches
        x, y = rnd.randrange(LW), rnd.randrange(700, LH)
        d.ellipse((x, y, x + rnd.randint(40, 120), y + rnd.randint(10, 30)), fill=(120, 100, 80, 30))
    d.rectangle((0, 610, LW, 680), fill="#a99b87", outline="#6a5f52", width=4)  # parapet
    d.rectangle((0, 600, LW, 616), fill="#beb19c", outline="#6a5f52", width=3)  # coping
    d.rectangle((0, 664, LW, 680), fill=(0, 0, 0, 35))
    d.rectangle((1240, 640, 1290, 660), fill="#7a7a72", outline="#444", width=3)  # drain spout
    # stair room (mumty) with its door at the left
    d.rectangle((0, 300, 330, 690), fill="#d9ccb5", outline="#6a5f52", width=5)
    d.rectangle((270, 300, 330, 690), fill=(0, 0, 0, 40))
    d.rectangle((-10, 280, 350, 304), fill="#b8a98f", outline="#6a5f52", width=4)
    d.rectangle((90, 420, 230, 690), fill="#4f6d8a", outline="#2b3a4a", width=6)  # door
    for yy in (440, 560):
        d.rectangle((106, yy, 214, yy + 100), outline="#3b536b", width=4)
    d.ellipse((204, 552, 218, 566), fill="#d6b84a", outline="#6a5a20")
    d.rectangle((84, 690, 236, 704), fill="#9c8f7f")  # step
    # water tank on a stand
    for lx in (420, 560):
        d.rectangle((lx, 470, lx + 16, 680), fill="#6b6b66", outline="#333", width=3)
    d.line([(420, 560), (576, 640)], fill="#6b6b66", width=6)
    d.rounded_rectangle((390, 290, 610, 480), 26, fill="#2b2b2b", outline="#111", width=6)
    d.rounded_rectangle((400, 300, 450, 470), 20, fill=(255, 255, 255, 30))
    for y in (340, 400, 450):
        d.line([(394, y), (606, y)], fill="#1c1c1c", width=4)
    d.ellipse((450, 272, 550, 300), fill="#333", outline="#111", width=4)
    d.text((500, 370), "SINTEX", font=_f("ariblk.ttf", 26), fill="#d8d8d8", anchor="mm")
    # clotheslines: two lines between iron poles, clothes with pegs and folds
    for px in (680, 1860):
        d.rectangle((px - 6, 330, px + 6, 690), fill="#5b5b5b", outline="#2b2b2b", width=2)
    cloth = [("#e0584f", "shirt"), ("#f2d16b", "saree"), ("#5c86c8", "shirt"), ("#ffffff", "towel"), ("#9a5ac8", "saree"),
             ("#4caf7a", "shirt"), ("#f08ab8", "frock"), ("#d9d9d9", "towel")]
    for row, yl in enumerate((350, 420)):
        pts = [(680 + (1180) * i / 30, yl + 34 * math.sin(math.pi * i / 30)) for i in range(31)]
        d.line(pts, fill="#3a3a3a", width=3)
        for j in range(4):
            col, kind = cloth[row * 4 + j]
            i0 = 3 + j * 7 + row * 2
            x, y = pts[i0]
            w = 120 if kind != "saree" else 170
            shade = _mix(col, "#000000", 0.18)
            if kind == "shirt":
                d.polygon([(x, y), (x + w, y), (x + w + 22, y + 40), (x + w - 10, y + 50), (x + w - 10, y + 150),
                           (x + 10, y + 150), (x + 10, y + 50), (x - 22, y + 40)], fill=col, outline="#333")
                d.line([(x + w / 2, y), (x + w / 2, y + 150)], fill=shade, width=3)
                for b in range(4):
                    d.ellipse((x + w / 2 + 6, y + 20 + b * 30, x + w / 2 + 12, y + 26 + b * 30), fill="#eee")
            elif kind == "frock":
                d.polygon([(x + 20, y), (x + w - 20, y), (x + w - 10, y + 60), (x + w + 20, y + 140), (x - 20, y + 140), (x + 10, y + 60)], fill=col, outline="#333")
                d.line([(x + 10, y + 60), (x + w - 10, y + 60)], fill="#fff", width=5)
            elif kind == "saree":
                d.polygon([(x, y), (x + w, y), (x + w - 6, y + 220), (x + 6, y + 214)], fill=col, outline="#333")
                d.rectangle((x + 6, y + 190, x + w - 6, y + 214), fill="#c8952a")
                for k in range(1, 5):
                    d.line([(x + k * w / 5, y + 4), (x + k * w / 5 - 4, y + 210)], fill=shade, width=2)
            else:
                d.rectangle((x, y, x + w, y + 110), fill=col, outline="#333")
                d.rectangle((x, y + 90, x + w, y + 100), fill="#6aa6d8")
            for px in (x + 8, x + w - 8):  # pegs
                d.rectangle((px - 4, y - 10, px + 4, y + 10), fill="#e0a030", outline="#6a4a10")
    return im


# =========================================================================== props
def _limb(d, pts, w, col, s):
    """A furry limb: dark outline stroke under a fur stroke, rounded at the joints."""
    d.line(pts, fill="#1b1410", width=max(3, int((w + 6) * s)), joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = (w + 6) * s / 2
        d.ellipse((x - r, y - r, x + r, y + r), fill="#1b1410")
    d.line(pts, fill=col, width=max(2, int(w * s)), joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = w * s / 2
        d.ellipse((x - r, y - r, x + r, y + r), fill=col)


def monkey(d, cx, by, s, t, pose="sit", flip=False, food=False, look=1):
    """Rhesus macaque (cx, by = where it stands/sits). Brown-grey fur with a paler belly, pink face and ears, close-set
    eyes, long tail. pose: sit (on its haunches), walk (on all fours, tail up), threat (crouched forward on its hands,
    open mouth showing teeth, brows up). food=True: holds a biscuit packet. look=-1 turns the face the other way."""
    sx = -1 if flip else 1
    X = lambda u: cx + sx * u * s
    lw = max(2, int(4 * s))
    fur, dark, pale, face = "#8c7358", "#6b563f", "#c4ad8e", "#e39a8a"
    far = _mix(fur, "#000000", 0.22)
    sw = 6 * math.sin(t * 3 + cx)
    d.ellipse((X(-90) if sx > 0 else X(90), by - 10 * s, X(90) if sx > 0 else X(-90), by + 10 * s), fill=(0, 0, 0, 60))
    if pose == "walk":
        y = by - 4 * s * abs(math.sin(t * 6))
        _limb(d, [(X(-78), y - 128 * s), (X(-118), y - 190 * s), (X(-100 + sw), y - 246 * s)], 10, dark, s)  # tail up
        for lx, ph in ((-36, math.pi), (40, math.pi)):  # far legs
            st = 12 * s * math.sin(t * 6 + ph)
            _limb(d, [(X(lx), y - 110 * s), (X(lx) + sx * st, y - 8 * s)], 18, far, s)
        d.ellipse((min(X(-96), X(84)), y - 160 * s, max(X(-96), X(84)), y - 84 * s), fill=fur, outline="#1b1410", width=lw)
        d.chord((min(X(-64), X(60)), y - 126 * s, max(X(-64), X(60)), y - 86 * s), 10, 170, fill=pale)
        for lx, ph in ((-60, 0), (64, 0)):  # near legs over the body
            st = 12 * s * math.sin(t * 6 + ph)
            _limb(d, [(X(lx), y - 116 * s), (X(lx) + sx * st * 0.5, y - 60 * s), (X(lx) + sx * st, y - 8 * s)], 20, fur, s)
        hx, hy = X(100), y - 150 * s
    else:
        threat = pose == "threat"
        lean = 34 if threat else 0
        y = by
        _limb(d, [(X(-40), y - 24 * s), (X(-118), y - 14 * s), (X(-150 + sw), y - 76 * s)], 10, dark, s)  # tail
        d.ellipse((X(-62) if sx > 0 else X(62), y - 104 * s, X(62) if sx > 0 else X(-62), y), fill=_mix(fur, "#000000", 0.1), outline="#1b1410", width=lw)  # haunches
        bx = X(lean)
        top = y - (190 if threat else 212) * s
        # far arm behind the body
        if threat:
            _limb(d, [(bx + sx * 26 * s, top + 40 * s), (X(lean + 74), y - 70 * s), (X(lean + 86), y - 10 * s)], 17, far, s)
        elif food:
            _limb(d, [(bx + sx * 30 * s, top + 40 * s), (X(lean + 56), y - 120 * s)], 17, far, s)
        else:
            _limb(d, [(bx + sx * 32 * s, top + 40 * s), (X(lean + 44), y - 110 * s), (X(lean + 40), y - 50 * s)], 17, far, s)
        d.ellipse((bx - 52 * s, top, bx + 52 * s, y - 60 * s), fill=fur, outline="#1b1410", width=lw)  # torso
        d.ellipse((bx - 30 * s, top + 34 * s, bx + 30 * s, y - 78 * s), fill=pale)  # belly
        for fx in (-30, 40):  # feet
            d.ellipse((X(fx) - 24 * s, y - 18 * s, X(fx) + 24 * s, y + 2 * s), fill=dark, outline="#1b1410", width=max(1, lw - 1))
        if food:
            _limb(d, [(bx - sx * 36 * s, top + 40 * s), (X(lean + 6), y - 100 * s), (X(lean + 40), y - 112 * s)], 18, fur, s)
            biscuits(d, X(lean + 56), y - 92 * s, s * 0.55, t)
        elif threat:
            _limb(d, [(bx - sx * 30 * s, top + 40 * s), (X(lean + 50), y - 80 * s), (X(lean + 62), y - 10 * s)], 18, fur, s)
        else:
            _limb(d, [(bx - sx * 40 * s, top + 40 * s), (X(lean - 48), y - 110 * s), (X(lean - 30), y - 54 * s)], 18, fur, s)
        hx, hy = X(lean + (24 if threat else 8)), top - 18 * s
    # head: ears, fur crown, pink face
    hs = sx * look
    for ex in (-40, 40):
        d.ellipse((hx + ex * s - 14 * s, hy - 10 * s, hx + ex * s + 14 * s, hy + 18 * s), fill=face, outline="#1b1410", width=max(1, lw - 1))
    d.ellipse((hx - 44 * s, hy - 46 * s, hx + 44 * s, hy + 40 * s), fill=fur, outline="#1b1410", width=lw)
    d.arc((hx - 38 * s, hy - 42 * s, hx + 38 * s, hy + 30 * s), 210, 330, fill=pale, width=max(2, int(6 * s)))  # crown highlight
    fx_ = hx + hs * 6 * s
    d.ellipse((fx_ - 30 * s, hy - 22 * s, fx_ + 30 * s, hy + 38 * s), fill=face, outline="#1b1410", width=max(1, lw - 1))
    threat = pose == "threat"
    d.line([(fx_ - 22 * s, hy - 14 * s), (fx_ + 22 * s, hy - 14 * s)], fill=_mix(face, "#000000", 0.25), width=max(2, int(5 * s)))  # brow ridge
    for ex in (-11, 11):
        ex_ = fx_ + ex * s + hs * 2 * s
        if threat:
            d.ellipse((ex_ - 7 * s, hy - 10 * s, ex_ + 7 * s, hy + 4 * s), fill="#f6e7b0", outline="#1b1410", width=max(1, int(2 * s)))
            d.ellipse((ex_ - 3 * s, hy - 6 * s, ex_ + 3 * s, hy), fill="#111")
            d.line([(ex_ - 9 * s, hy - 22 * s if ex < 0 else hy - 14 * s), (ex_ + 9 * s, hy - 14 * s if ex < 0 else hy - 22 * s)], fill="#3a2414", width=max(2, int(4 * s)))
        else:
            d.ellipse((ex_ - 6 * s, hy - 8 * s, ex_ + 6 * s, hy + 4 * s), fill="#3a2414")
            d.ellipse((ex_ - 3 * s, hy - 6 * s, ex_ - 0.5 * s, hy - 3 * s), fill="white")
    d.ellipse((fx_ - 4 * s, hy + 8 * s, fx_ - 1 * s, hy + 12 * s), fill="#6a3a30")
    d.ellipse((fx_ + 1 * s, hy + 8 * s, fx_ + 4 * s, hy + 12 * s), fill="#6a3a30")
    if threat:
        d.ellipse((fx_ - 15 * s, hy + 15 * s, fx_ + 15 * s, hy + 35 * s), fill="#5a1616", outline="#1b1410", width=max(1, int(2 * s)))
        d.polygon([(fx_ - 10 * s, hy + 17 * s), (fx_ - 6 * s, hy + 27 * s), (fx_ - 2 * s, hy + 17 * s)], fill="white")
        d.polygon([(fx_ + 10 * s, hy + 17 * s), (fx_ + 6 * s, hy + 27 * s), (fx_ + 2 * s, hy + 17 * s)], fill="white")
    else:
        d.line([(fx_ - 7 * s, hy + 22 * s), (fx_ + 7 * s, hy + 22 * s)], fill="#5a2a20", width=max(1, int(2 * s)))


def biscuits(d, cx, by, s, t, torn=False):
    """Glucose-biscuit packet lying flat or held: crimped ends, label stripe, a biscuit peeking out when torn."""
    w, h = 150 * s, 56 * s
    x0, y0 = cx - w / 2, by - h
    d.rounded_rectangle((x0, y0, x0 + w, by), int(8 * s), fill="#f2c13a", outline="#6a4a10", width=max(1, int(3 * s)))
    for ex in (x0, x0 + w - 12 * s):
        for k in range(5):
            d.line([(ex, y0 + k * h / 5 + 4 * s), (ex + 12 * s, y0 + k * h / 5 + 4 * s)], fill="#b8861a", width=max(1, int(2 * s)))
    d.rectangle((x0 + 22 * s, y0 + 12 * s, x0 + w - 22 * s, by - 12 * s), fill="#d8322f")
    d.text((cx, by - h / 2), "GLUCO", font=_f("ariblk.ttf", 20 * s), fill="white", anchor="mm")
    if torn:
        d.ellipse((x0 + w - 30 * s, y0 - 14 * s, x0 + w + 16 * s, y0 + 30 * s), fill="#d9a35a", outline="#7a5020", width=max(1, int(2 * s)))


def keys(d, cx, cy, s, t, swing=True):
    """Car key on a steel ring (cx, cy = ring): black remote fob with lock/unlock buttons, short notched blade."""
    a = 0.25 * math.sin(t * 4) if swing else 0
    def R(u, v):
        return (cx + (u * math.cos(a) - v * math.sin(a)) * s, cy + (u * math.sin(a) + v * math.cos(a)) * s)
    d.ellipse((cx - 20 * s, cy - 20 * s, cx + 20 * s, cy + 20 * s), outline="#c9ced6", width=max(2, int(5 * s)))
    d.polygon([R(-28, 18), R(28, 18), R(32, 96), R(20, 108), R(-20, 108), R(-32, 96)], fill="#1d1f24", outline="#000")
    for k, col in enumerate(("#4a4d55", "#4a4d55", "#b8322f")):
        x, y = R(0, 40 + k * 22)
        d.ellipse((x - 9 * s, y - 7 * s, x + 9 * s, y + 7 * s), fill=col, outline="#000")
    d.polygon([R(-9, 108), R(9, 108), R(9, 150), R(4, 154), R(9, 160), R(9, 172), R(0, 182), R(-9, 172)], fill="#d6dbe2", outline="#5a5f66")
    d.line([R(0, 112), R(0, 172)], fill="#9aa0a8", width=max(1, int(2 * s)))


def usb_kiosk(d, cx, by, s, t, glow=True, cable=False):
    """'FREE MOBILE CHARGING' kiosk on a pole: steel box, header sign, six USB ports with LEDs, dangling unknown cables,
    a tiny sticker 'sponsored'. cable=True: a cable leads off to the right (into a phone)."""
    lw = max(2, int(4 * s))
    d.rectangle((cx - 14 * s, by - 380 * s, cx + 14 * s, by), fill="#5b6068", outline="#2a2d33", width=lw)
    d.ellipse((cx - 60 * s, by - 10 * s, cx + 60 * s, by + 8 * s), fill=(0, 0, 0, 70))
    x0, y0, x1, y1 = cx - 130 * s, by - 640 * s, cx + 130 * s, by - 360 * s
    d.rounded_rectangle((x0, y0, x1, y1), int(14 * s), fill="#c9ced6", outline="#2a2d33", width=lw)
    d.rectangle((x1 - 30 * s, y0 + 8 * s, x1 - 8 * s, y1 - 8 * s), fill=(0, 0, 0, 30))
    d.rounded_rectangle((x0 + 10 * s, y0 + 12 * s, x1 - 10 * s, y0 + 92 * s), int(8 * s), fill="#1f6fd0", outline="#13427c", width=max(1, lw - 1))
    d.text((cx, y0 + 38 * s), "FREE MOBILE", font=_f("ariblk.ttf", 28 * s), fill="white", anchor="mm")
    d.text((cx, y0 + 70 * s), "CHARGING", font=_f("ariblk.ttf", 28 * s), fill="#ffe25a", anchor="mm")
    for i in range(6):
        px = x0 + 46 * s + (i % 3) * 84 * s
        py = y0 + 130 * s + (i // 3) * 70 * s
        d.rounded_rectangle((px - 22 * s, py - 12 * s, px + 22 * s, py + 12 * s), int(4 * s), fill="#1a1c20", outline="#000")
        d.rectangle((px - 14 * s, py - 4 * s, px + 14 * s, py + 2 * s), fill="#4a4e56")
        on = glow and (int(t * 2 + i) % 3 != 0)
        d.ellipse((px + 26 * s, py - 6 * s, px + 36 * s, py + 4 * s), fill="#3cff6a" if on else "#1f5a2a")
    for i, col in enumerate(("#f2f2f2", "#222", "#f2f2f2")):  # cables someone left plugged in
        px = x0 + 46 * s + i * 84 * s
        py = y0 + 200 * s
        sway = 6 * s * math.sin(t * 2 + i)
        d.line([(px, py + 12 * s), (px + sway, py + 90 * s), (px + sway * 1.5, py + 150 * s)], fill=col, width=max(2, int(6 * s)), joint="curve")
        d.rectangle((px + sway * 1.5 - 7 * s, py + 150 * s, px + sway * 1.5 + 7 * s, py + 172 * s), fill="#888", outline="#333")
    if cable:
        px, py = x0 + 46 * s + 2 * 84 * s, y0 + 130 * s
        d.line([(px, py + 12 * s), (px + 80 * s, py + 260 * s), (px + 320 * s, py + 330 * s)], fill="#f2f2f2", width=max(2, int(7 * s)), joint="curve")
    d.rounded_rectangle((x0 + 20 * s, y1 - 40 * s, x0 + 130 * s, y1 - 14 * s), int(4 * s), fill="#f6f1e0", outline="#888")
    d.text((x0 + 75 * s, y1 - 27 * s), "SPONSORED", font=_f("arial.ttf", 14 * s), fill="#555", anchor="mm")


# ---- phone screens (big phone held up to camera, like gps)
def _bubble(d, x0, y0, x1, y1, s, col, txt, tcol="#111", size=24, mine=False):
    d.rounded_rectangle((x0, y0, x1, y1), int(16 * s), fill=col, outline=(0, 0, 0, 60), width=max(1, int(2 * s)))
    for i, line in enumerate(txt.split("\n")):
        d.text((x0 + 16 * s, y0 + 14 * s + i * (size + 8) * s), line, font=_f("ariblk.ttf", size * s), fill=tcol)


def phone(d, cx, cy, s, t, screen="chat", battery=None):
    """A big smartphone facing the viewer. screen = chat | app | withdraw | sebi | sms | bank | collect | trust | cab.
    Every number on it is fictional; amounts use 'Rs' (the font has no rupee sign)."""
    w, h = 520 * s, 900 * s
    d.rounded_rectangle((cx - w / 2 - 6 * s, cy - h / 2 - 6 * s, cx + w / 2 + 6 * s, cy + h / 2 + 6 * s), int(56 * s), fill="#3a3d44")
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(50 * s), fill="#111", outline="#000", width=max(2, int(6 * s)))
    x0, y0, x1, y1 = cx - w / 2 + 22 * s, cy - h / 2 + 60 * s, cx + w / 2 - 22 * s, cy + h / 2 - 50 * s
    W = x1 - x0
    mid = (x0 + x1) / 2
    bg = {"chat": "#e9dfd3", "app": "#0d1420", "withdraw": "#0d1420", "sebi": "#f6f7fb", "sms": "#f2f2f5", "bank": "#f4f6fb",
          "collect": "#f4f6fb", "trust": "#202634", "cab": "#e8eef2"}.get(screen, "#222")
    d.rectangle((x0, y0, x1, y1), fill=bg)
    d.ellipse((mid - 10 * s, cy - h / 2 + 24 * s, mid + 10 * s, cy - h / 2 + 44 * s), fill="#222")  # camera
    # status bar
    bat = battery if battery is not None else 78
    d.text((x0 + 14 * s, y0 + 6 * s), "22:31" if screen in ("trust", "cab") else "11:42", font=_f("ariblk.ttf", 18 * s), fill="#888")
    bcol = "#ff3b30" if bat <= 10 else "#3ccf5a"
    d.rectangle((x1 - 70 * s, y0 + 8 * s, x1 - 22 * s, y0 + 28 * s), outline="#888", width=max(1, int(2 * s)))
    d.rectangle((x1 - 68 * s, y0 + 10 * s, x1 - 68 * s + max(2 * s, 44 * s * bat / 100), y0 + 26 * s), fill=bcol)
    d.text((x1 - 76 * s, y0 + 6 * s), f"{bat}%", font=_f("ariblk.ttf", 18 * s), fill=bcol if bat <= 10 else "#888", anchor="ra")
    top = y0 + 40 * s
    F = lambda sz: _f("ariblk.ttf", sz * s)
    if screen == "chat":
        d.rectangle((x0, top, x1, top + 90 * s), fill="#1f7a5a")
        d.ellipse((x0 + 14 * s, top + 16 * s, x0 + 72 * s, top + 74 * s), fill="#f2c13a")
        d.text((x0 + 43 * s, top + 45 * s), "VIP", font=F(18), fill="#7a3a00", anchor="mm")
        d.text((x0 + 86 * s, top + 22 * s), "VIP PROFIT CLUB", font=F(24), fill="white")
        d.text((x0 + 86 * s, top + 54 * s), "214 members", font=_f("arial.ttf", 18 * s), fill="#cfe9df")
        yy = top + 110 * s
        _bubble(d, x0 + 14 * s, yy, x1 - 80 * s, yy + 90 * s, s, "white", "Sunita M.\nAaj Rs 3,20,000 PROFIT!", size=22)
        yy += 104 * s
        d.rounded_rectangle((x0 + 14 * s, yy, x1 - 80 * s, yy + 170 * s), int(16 * s), fill="white")
        d.rectangle((x0 + 28 * s, yy + 14 * s, x1 - 94 * s, yy + 156 * s), fill="#0d1420")
        pts = [(x0 + 36 * s + k * (W - 140 * s) / 9, yy + 140 * s - (k * k) * 1.4 * s - 10 * s * math.sin(k)) for k in range(10)]
        d.line(pts, fill="#3cff6a", width=max(2, int(5 * s)))
        d.text((x0 + 40 * s, yy + 20 * s), "+412%", font=F(26), fill="#3cff6a")
        yy += 184 * s
        _bubble(d, x0 + 14 * s, yy, x1 - 30 * s, yy + 124 * s, s, "#fff6c8", "ADMIN: GUARANTEED\n300% RETURN! Join\nGROWMAX PRO app", tcol="#7a1a1a", size=22)
        yy += 138 * s
        _bubble(d, x0 + 90 * s, yy, x1 - 14 * s, yy + 60 * s, s, "#d6f5c4", "Thank you sir!!", size=22)
    elif screen in ("app", "withdraw"):
        d.text((mid, top + 30 * s), "GROWMAX PRO", font=F(30), fill="#3cff6a", anchor="mm")
        d.text((mid, top + 64 * s), "'SEBI REGISTERED'", font=F(16), fill="#8aa0c0", anchor="mm")
        d.text((mid, top + 120 * s), "PORTFOLIO", font=F(18), fill="#8aa0c0", anchor="mm")
        d.text((mid, top + 170 * s), "Rs 1,04,800", font=F(48), fill="white", anchor="mm")
        d.rounded_rectangle((mid - 90 * s, top + 206 * s, mid + 90 * s, top + 244 * s), int(18 * s), fill="#164d2a")
        d.text((mid, top + 225 * s), "+ 949%", font=F(22), fill="#3cff6a", anchor="mm")
        gy0, gy1 = top + 270 * s, top + 520 * s
        for k in range(5):
            d.line([(x0 + 20 * s, gy0 + k * (gy1 - gy0) / 4), (x1 - 20 * s, gy0 + k * (gy1 - gy0) / 4)], fill="#1d2838", width=max(1, int(2 * s)))
        pts = [(x0 + 20 * s + k * (W - 40 * s) / 14, gy1 - (k / 14) ** 2 * (gy1 - gy0) * 0.95 + 12 * s * math.sin(k * 1.7)) for k in range(15)]
        d.polygon(pts + [(x1 - 20 * s, gy1), (x0 + 20 * s, gy1)], fill=(60, 255, 106, 40))
        d.line(pts, fill="#3cff6a", width=max(2, int(5 * s)))
        d.text((x0 + 24 * s, gy1 + 20 * s), "Invested: Rs 10,000", font=F(20), fill="#c8d4e6")
        d.rounded_rectangle((x0 + 30 * s, y1 - 110 * s, x1 - 30 * s, y1 - 40 * s), int(20 * s), fill="#2f7cf6")
        d.text((mid, y1 - 75 * s), "WITHDRAW", font=F(30), fill="white", anchor="mm")
        if screen == "withdraw":
            d.rectangle((x0, y0, x1, y1), fill=(0, 0, 0, 150))
            py0 = cy - 200 * s
            d.rounded_rectangle((x0 + 20 * s, py0, x1 - 20 * s, py0 + 420 * s), int(22 * s), fill="white", outline="#ff3b30", width=max(2, int(6 * s)))
            d.text((mid, py0 + 50 * s), "WITHDRAWAL", font=F(30), fill="#c0392b", anchor="mm")
            d.text((mid, py0 + 90 * s), "ON HOLD", font=F(30), fill="#c0392b", anchor="mm")
            d.text((mid, py0 + 150 * s), "Pay 20% 'TAX FEE'", font=F(22), fill="#222", anchor="mm")
            d.text((mid, py0 + 186 * s), "to unlock funds:", font=F(22), fill="#222", anchor="mm")
            d.text((mid, py0 + 246 * s), "Rs 20,960", font=F(44), fill="#111", anchor="mm")
            d.text((mid, py0 + 296 * s), "Offer ends in 09:59", font=F(18), fill="#ff3b30", anchor="mm")
            d.rounded_rectangle((x0 + 50 * s, py0 + 330 * s, x1 - 50 * s, py0 + 396 * s), int(18 * s), fill="#ff3b30")
            d.text((mid, py0 + 363 * s), "PAY NOW", font=F(28), fill="white", anchor="mm")
    elif screen == "sebi":
        d.rounded_rectangle((x0 + 14 * s, top, x1 - 14 * s, top + 50 * s), int(24 * s), fill="#e2e5ee")
        d.text((x0 + 36 * s, top + 25 * s), "sebi.gov.in", font=F(20), fill="#2a4a8a", anchor="lm")
        d.rectangle((x0, top + 66 * s, x1, top + 140 * s), fill="#1f3a6e")
        d.text((mid, top + 90 * s), "SEBI", font=F(28), fill="white", anchor="mm")
        d.text((mid, top + 122 * s), "Registered Intermediaries", font=_f("arial.ttf", 18 * s), fill="#d6e0f5", anchor="mm")
        d.text((x0 + 24 * s, top + 170 * s), "Search name / reg. no.", font=_f("arial.ttf", 18 * s), fill="#555")
        d.rounded_rectangle((x0 + 20 * s, top + 200 * s, x1 - 20 * s, top + 256 * s), int(8 * s), fill="white", outline="#888", width=max(1, int(2 * s)))
        d.text((x0 + 36 * s, top + 228 * s), "GROWMAX PRO", font=F(22), fill="#111", anchor="lm")
        d.rounded_rectangle((x0 + 20 * s, top + 290 * s, x1 - 20 * s, top + 470 * s), int(14 * s), fill="#fdecea", outline="#ff3b30", width=max(2, int(4 * s)))
        d.text((mid, top + 340 * s), "NO RECORD", font=F(36), fill="#c0392b", anchor="mm")
        d.text((mid, top + 390 * s), "FOUND", font=F(36), fill="#c0392b", anchor="mm")
        d.text((mid, top + 440 * s), "Not a registered entity", font=_f("arial.ttf", 18 * s), fill="#7a1a1a", anchor="mm")
        d.text((mid, y1 - 120 * s), "Invest only through", font=_f("arial.ttf", 20 * s), fill="#333", anchor="mm")
        d.text((mid, y1 - 90 * s), "SEBI-registered brokers", font=F(20), fill="#1f3a6e", anchor="mm")
    elif screen == "sms":
        d.rectangle((x0, top, x1, top + 80 * s), fill="#ffffff")
        d.text((x0 + 20 * s, top + 20 * s), "+91 98XXX X4210", font=F(24), fill="#111")
        d.text((x0 + 20 * s, top + 52 * s), "Mobile number", font=_f("arial.ttf", 16 * s), fill="#c0392b")
        yy = top + 120 * s
        _bubble(d, x0 + 14 * s, yy, x1 - 40 * s, yy + 230 * s, s, "#e3e6ee",
                "Rs 5,000.00 CREDITED\nto A/c XX4417 by\nUPI. Avl Bal:\nRs 17,340. -Bank", size=22)
        d.text((x0 + 20 * s, yy + 246 * s), "11:40", font=_f("arial.ttf", 16 * s), fill="#888")
        d.rounded_rectangle((x0 + 14 * s, yy + 300 * s, x1 - 14 * s, yy + 400 * s), int(14 * s), fill="#fff4d6", outline="#e0a030", width=max(2, int(3 * s)))
        d.text((mid, yy + 334 * s), "Bank SMS mobile", font=F(20), fill="#7a4a00", anchor="mm")
        d.text((mid, yy + 366 * s), "number se nahi aata", font=F(20), fill="#7a4a00", anchor="mm")
    elif screen in ("bank", "collect"):
        d.rectangle((x0, top, x1, top + 80 * s), fill="#1f4fa0")
        d.text((mid, top + 40 * s), "MY BANK", font=F(28), fill="white", anchor="mm")
        if screen == "bank":
            d.text((mid, top + 130 * s), "Available balance", font=_f("arial.ttf", 22 * s), fill="#555", anchor="mm")
            d.text((mid, top + 186 * s), "Rs 12,340.00", font=F(44), fill="#111", anchor="mm")
            d.text((x0 + 24 * s, top + 260 * s), "Today's transactions", font=F(20), fill="#1f4fa0")
            for k, (a, b, c) in enumerate((("Milk - UPI", "- Rs 60", "#c0392b"), ("Recharge", "- Rs 299", "#c0392b"))):
                yy = top + 300 * s + k * 70 * s
                d.rounded_rectangle((x0 + 14 * s, yy, x1 - 14 * s, yy + 58 * s), int(10 * s), fill="white", outline="#dde")
                d.text((x0 + 30 * s, yy + 29 * s), a, font=F(20), fill="#222", anchor="lm")
                d.text((x1 - 30 * s, yy + 29 * s), b, font=F(20), fill=c, anchor="rm")
            d.rounded_rectangle((x0 + 14 * s, top + 460 * s, x1 - 14 * s, top + 560 * s), int(14 * s), fill="#fdecea", outline="#ff3b30", width=max(2, int(4 * s)))
            d.text((mid, top + 494 * s), "NO CREDIT OF", font=F(26), fill="#c0392b", anchor="mm")
            d.text((mid, top + 530 * s), "Rs 5,000 TODAY", font=F(26), fill="#c0392b", anchor="mm")
        else:
            d.text((mid, top + 130 * s), "PAYMENT REQUEST", font=F(26), fill="#c0392b", anchor="mm")
            d.text((mid, top + 176 * s), "from 'Ramesh K'", font=_f("arial.ttf", 22 * s), fill="#333", anchor="mm")
            d.text((mid, top + 250 * s), "Rs 5,000", font=F(56), fill="#111", anchor="mm")
            d.text((mid, top + 310 * s), "'Galti se aaye paise", font=_f("arial.ttf", 20 * s), fill="#555", anchor="mm")
            d.text((mid, top + 338 * s), "wapas karein'", font=_f("arial.ttf", 20 * s), fill="#555", anchor="mm")
            d.rounded_rectangle((x0 + 20 * s, top + 390 * s, x1 - 20 * s, top + 470 * s), int(12 * s), fill="#fff4d6", outline="#e0a030", width=max(2, int(3 * s)))
            d.text((mid, top + 430 * s), "ENTER UPI PIN TO PAY", font=F(22), fill="#7a4a00", anchor="mm")
            for k in range(6):
                px = x0 + 60 * s + k * (W - 120 * s) / 5
                d.ellipse((px - 10 * s, top + 500 * s, px + 10 * s, top + 520 * s), outline="#333", width=max(1, int(3 * s)))
            d.rounded_rectangle((x0 + 30 * s, y1 - 100 * s, mid - 10 * s, y1 - 36 * s), int(16 * s), fill="#e2e5ee")
            d.text(((x0 + 30 * s + mid - 10 * s) / 2, y1 - 68 * s), "DECLINE", font=F(22), fill="#111", anchor="mm")
            d.rounded_rectangle((mid + 10 * s, y1 - 100 * s, x1 - 30 * s, y1 - 36 * s), int(16 * s), fill="#1f4fa0")
            d.text(((mid + 10 * s + x1 - 30 * s) / 2, y1 - 68 * s), "PAY", font=F(22), fill="white", anchor="mm")
    elif screen == "trust":
        for k in range(6):  # home-screen icons, dimmed
            ix = x0 + 50 * s + (k % 3) * 150 * s
            iy = top + 40 * s + (k // 3) * 140 * s
            d.rounded_rectangle((ix, iy, ix + 90 * s, iy + 90 * s), int(20 * s), fill=["#3b82f6", "#22c55e", "#f59e0b", "#ef4444", "#a855f7", "#14b8a6"][k])
        d.rectangle((x0, y0, x1, y1), fill=(0, 0, 0, 160))
        py0 = cy - 170 * s
        d.rounded_rectangle((x0 + 24 * s, py0, x1 - 24 * s, py0 + 380 * s), int(24 * s), fill="#f4f4f6")
        d.text((mid, py0 + 50 * s), "Trust this device?", font=F(26), fill="#111", anchor="mm")
        for i, line in enumerate(("Connected device wants", "access to your photos,", "files and data.")):
            d.text((mid, py0 + 104 * s + i * 32 * s), line, font=_f("arial.ttf", 21 * s), fill="#333", anchor="mm")
        d.text((mid, py0 + 214 * s), "USB: FILE TRANSFER", font=F(18), fill="#c0392b", anchor="mm")
        d.line([(x0 + 24 * s, py0 + 250 * s), (x1 - 24 * s, py0 + 250 * s)], fill="#ccc", width=max(1, int(2 * s)))
        d.text((mid, py0 + 284 * s), "DON'T TRUST", font=F(24), fill="#1f6fd0", anchor="mm")
        d.line([(x0 + 24 * s, py0 + 316 * s), (x1 - 24 * s, py0 + 316 * s)], fill="#ccc", width=max(1, int(2 * s)))
        d.text((mid, py0 + 348 * s), "TRUST", font=F(24), fill="#1f6fd0", anchor="mm")
    elif screen == "cab":
        rnd = random.Random(5)
        for k in range(12):  # map blocks
            bx, by_ = x0 + rnd.random() * W, top + rnd.random() * 420 * s
            d.rectangle((bx, by_, min(x1, bx + 90 * s), min(y1, by_ + 60 * s)), fill="#d3dbe2")
        d.line([(x0, top + 300 * s), (x1, top + 180 * s)], fill="#ffffff", width=max(4, int(20 * s)))
        d.line([(x0 + 160 * s, top), (x0 + 220 * s, top + 460 * s)], fill="#ffffff", width=max(4, int(20 * s)))
        d.line([(x0 + 60 * s, top + 290 * s), (x0 + 200 * s, top + 260 * s), (x0 + 210 * s, top + 120 * s)], fill="#2f7cf6", width=max(3, int(10 * s)))
        d.ellipse((x0 + 196 * s, top + 106 * s, x0 + 226 * s, top + 136 * s), fill="#111")
        d.rounded_rectangle((x0, top + 470 * s, x1, y1), int(20 * s), fill="white")
        d.text((mid, top + 520 * s), "CAB ARRIVING", font=F(30), fill="#111", anchor="mm")
        d.text((mid, top + 566 * s), "in 6 min", font=F(26), fill="#1f8a4c", anchor="mm")
        d.text((mid, top + 616 * s), "White sedan  DL 3C XX 4471", font=_f("arial.ttf", 18 * s), fill="#444", anchor="mm")
        d.text((mid, top + 650 * s), "Trip shared with Papa", font=_f("arial.ttf", 18 * s), fill="#1f6fd0", anchor="mm")
    d.rounded_rectangle((mid - 70 * s, y1 + 18 * s, mid + 70 * s, y1 + 26 * s), int(4 * s), fill="#555")  # home bar


def register(L):
    L._BG["g-station"] = bg_station
    L._BG["g-shaadi-lawn"] = bg_shaadi_lawn
    L._BG["g-chhat"] = bg_chhat
    L.LPROPS["g-monkey"] = monkey
    L.LPROPS["g-phone"] = phone
    L.LPROPS["g-usb-kiosk"] = usb_kiosk
    L.LPROPS["g-keys"] = keys
    L.LPROPS["g-biscuits"] = biscuits
