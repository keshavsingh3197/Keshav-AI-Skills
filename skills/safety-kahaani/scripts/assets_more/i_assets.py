"""Batch i assets (RK-77..81): a teenager's study room, a classroom, a drawing room with a big window, a wedding-prep
room, a bank's pension counter; props for a phone chat / incoming call, a lighter, a long curtain that can catch fire,
an extension board (overloaded / ISI), a main switch board, an extinguisher, a pressure cooker and a steel sink."""
import math
import random

from PIL import Image, ImageDraw

import engine as E

W, H = 1920, 1080


# --------------------------------------------------------------------------- small helpers
def _mix(c1, c2, k):
    c1, c2 = c1.lstrip("#"), c2.lstrip("#")
    a = [int(c1[i:i + 2], 16) for i in (0, 2, 4)]
    b = [int(c2[i:i + 2], 16) for i in (0, 2, 4)]
    return "#%02x%02x%02x" % tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def _vgrad(d, box, top, bottom, steps=40):
    x0, y0, x1, y1 = box
    for i in range(steps):
        ya, yb = y0 + (y1 - y0) * i / steps, y0 + (y1 - y0) * (i + 1) / steps
        d.rectangle((x0, ya, x1, yb + 1), fill=_mix(top, bottom, i / (steps - 1)))


def _wall(d, top, bottom, floor_y=760, seed=1, speck=None):
    _vgrad(d, (0, 0, W, floor_y), top, bottom)
    if speck:
        rnd = random.Random(seed)
        for _ in range(70):
            x, y = rnd.randint(0, W), rnd.randint(0, floor_y - 20)
            r = rnd.randint(12, 40)
            d.ellipse((x, y, x + r * 2, y + r), fill=speck)


def _wood_floor(d, floor_y=760, base="#6b4a32", line="#583b27", hi="#7a573c"):
    _vgrad(d, (0, floor_y, W, H), _mix(base, "#000000", 0.18), base, 20)
    for i, y in enumerate((floor_y + 40, floor_y + 95, floor_y + 165, floor_y + 250)):
        d.line([(0, y), (W, y)], fill=line, width=3)
    for x in range(-600, W + 600, 170):
        d.line([(W / 2 + (x - W / 2) * 0.55, floor_y), (x, H)], fill=line, width=3)
    d.rectangle((0, floor_y - 18, W, floor_y), fill=hi)               # skirting
    d.line([(0, floor_y), (W, floor_y)], fill="#2a1d14", width=4)


def _shadow(d, cx, y, w, h=24, a=70):
    d.ellipse((cx - w / 2, y - h / 2, cx + w / 2, y + h / 2), fill=(0, 0, 0, a))


def _night_window(d, x0, y0, x1, y1, seed=4, moon=True, frame="#2b2018"):
    _vgrad(d, (x0, y0, x1, y1), "#070b1f", "#1d2b55", 20)
    rnd = random.Random(seed)
    for _ in range(28):
        bx = rnd.randint(int(x0), int(x1) - 60)
        bh = rnd.randint(60, int((y1 - y0) * 0.55))
        d.rectangle((bx, y1 - bh, bx + rnd.randint(40, 80), y1), fill="#141c38")
    for _ in range(50):
        x, y = rnd.randint(int(x0) + 6, int(x1) - 16), rnd.randint(int(y0 + (y1 - y0) * 0.45), int(y1) - 16)
        d.rectangle((x, y, x + 8, y + 11), fill=rnd.choice(["#f3d36b", "#d9b94c", "#6b7cc9", "#f3d36b"]))
    if moon:
        d.ellipse((x1 - 120, y0 + 30, x1 - 60, y0 + 90), fill="#eef1f8")
        d.ellipse((x1 - 104, y0 + 26, x1 - 52, y0 + 78), fill="#0b1229")
    d.rectangle((x0, y0, x1, y1), outline=frame, width=14)
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=frame, width=10)
    for gx in range(int(x0) + 40, int(x1), 48):                         # window grill
        d.line([(gx, y0 + 8), (gx, y1 - 8)], fill=(40, 30, 24, 160), width=3)
    d.rectangle((x0 - 20, y1, x1 + 20, y1 + 18), fill="#cfc4b0", outline="#5a4a38", width=3)  # sill


def _day_window(d, x0, y0, x1, y1, frame="#f1ece2"):
    _vgrad(d, (x0, y0, x1, y1), "#8cc8f0", "#d6eefa", 20)
    for bx, bh, c in ((x0 + 20, 150, "#c9c2b5"), (x0 + 130, 230, "#b8b2a6"), (x0 + 260, 120, "#d6cfc2"), (x0 + 330, 200, "#bfb8ab")):
        if bx + 90 < x1:
            d.rectangle((bx, y1 - bh, bx + 90, y1), fill=c, outline="#9a9488", width=2)
            for wy in range(int(y1 - bh + 14), int(y1 - 10), 30):
                d.rectangle((bx + 14, wy, bx + 34, wy + 14), fill="#8fb6cf")
                d.rectangle((bx + 54, wy, bx + 74, wy + 14), fill="#8fb6cf")
    d.ellipse((x0 + 40, y0 + 40, x0 + 140, y0 + 70), fill="#ffffff")
    d.rectangle((x0, y0, x1, y1), outline=frame, width=14)
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=frame, width=10)
    d.rectangle((x0 - 20, y1, x1 + 20, y1 + 18), fill="#e8e0d0", outline="#9a8a70", width=3)


def _switchboard(d, x, y, n=3, label=None):
    d.rounded_rectangle((x, y, x + 40 + n * 38, y + 90), 8, fill="#f4f2ec", outline="#6a6a6a", width=4)
    for k in range(n):
        d.rectangle((x + 20 + k * 38, y + 18, x + 44 + k * 38, y + 54), fill="#e4e2dc", outline="#333", width=2)
        d.rectangle((x + 24 + k * 38, y + 22, x + 40 + k * 38, y + 36), fill="#cfcac0")
    d.ellipse((x + 20, y + 62, x + 34, y + 76), fill="#333")
    if label:
        d.text((x + 20 + n * 19, y + 104), label, font=E.F("ariblk.ttf", 16), fill="#444", anchor="mt")


def _books(d, x, base, n, seed, hmin=60, hmax=110):
    rnd = random.Random(seed)
    cols = ["#b33a3a", "#2f6db3", "#3f8f5a", "#d8a23a", "#6a4c9c", "#c75b2a", "#2a7f86", "#8a8a8a"]
    for _ in range(n):
        w, h = rnd.randint(16, 28), rnd.randint(hmin, hmax)
        c = rnd.choice(cols)
        d.rectangle((x, base - h, x + w, base), fill=c, outline="#1b1b1b", width=2)
        d.line([(x + 4, base - h + 12), (x + w - 4, base - h + 12)], fill=_mix(c, "#ffffff", 0.4), width=2)
        x += w + 2
    return x


# --------------------------------------------------------------------------- backgrounds
def bg_study_room():
    """Rahul's room at night: study desk under a cork board (exam time-table), table lamp, books, a bed on the right."""
    im = Image.new("RGB", (W, H), "#2c3542")
    d = ImageDraw.Draw(im, "RGBA")
    _wall(d, "#3a4a5c", "#465a6c", speck="#41536a", seed=7)
    _wood_floor(d, base="#5e4230")
    _night_window(d, 110, 150, 520, 540, seed=9)
    for cx, side in ((90, 1), (540, -1)):                                 # curtains, tied back
        d.polygon([(cx - 30, 120), (cx + 30, 120), (cx + 30 + 40 * side, 600), (cx - 30 + 40 * side, 600)], fill="#2d6f73")
        for k in range(3):
            fx = cx - 18 + k * 18
            d.line([(fx, 130), (fx + 40 * side, 590)], fill="#235659", width=4)
    d.rectangle((60, 112, 580, 126), fill="#8a6a48")
    # cork board with the time-table and sticky notes
    d.rectangle((700, 120, 1180, 430), fill="#c49a64", outline="#6b4a2a", width=12)
    rnd = random.Random(3)
    for _ in range(140):
        x, y = rnd.randint(714, 1166), rnd.randint(134, 416)
        d.point((x, y), fill="#a98250")
    d.rectangle((730, 150, 1010, 400), fill="#fbfbf6", outline="#9a9a9a", width=2)
    d.text((870, 168), "BOARD EXAMS", font=E.F("ariblk.ttf", 26), fill="#b3261e", anchor="mt")
    for i, (sub, day) in enumerate((("MATHS", "4 MAR"), ("SCIENCE", "8 MAR"), ("ENGLISH", "11 MAR"), ("S.ST", "15 MAR"), ("HINDI", "18 MAR"))):
        y = 212 + i * 36
        d.line([(742, y + 30), (998, y + 30)], fill="#d6d6d6", width=2)
        d.text((750, y), sub, font=E.F("arialbd.ttf", 22), fill="#222")
        d.text((990, y), day, font=E.F("arialbd.ttf", 22), fill="#2f5aa8", anchor="ra")
    for x, y, c, txt in ((1030, 150, "#ffe066", "95%!"), (1040, 260, "#9be7a0", "REVISE"), (1100, 340, "#ffb3c1", "SLEEP?")):
        d.polygon([(x, y), (x + 110, y + 6), (x + 104, y + 104), (x - 4, y + 98)], fill=c, outline=_mix(c, "#000000", 0.3))
        d.text((x + 52, y + 52), txt, font=E.F("ariblk.ttf", 20), fill="#333", anchor="mm")
    for px, py in ((760, 140), (1000, 142), (1060, 152), (1070, 262), (1130, 342)):
        d.ellipse((px - 7, py - 7, px + 7, py + 7), fill="#d7263d", outline="#7a1020", width=2)
    # wall shelf with books + a trophy
    d.rectangle((1240, 300, 1560, 318), fill="#8a6a48", outline="#4a3420", width=3)
    d.polygon([(1240, 318), (1560, 318), (1550, 330), (1250, 330)], fill="#5a4430")
    x = _books(d, 1256, 300, 9, 5)
    d.polygon([(x + 30, 300), (x + 70, 300), (x + 62, 284), (x + 38, 284)], fill="#c9a227")
    d.ellipse((x + 28, 232, x + 72, 284), fill="#e1b93a", outline="#8a6a10", width=3)
    # desk
    d.rectangle((640, 590, 1240, 618), fill="#9a7048", outline="#3b2a1a", width=5)
    d.rectangle((650, 618, 1230, 640), fill="#7a5636")
    for lx in (660, 1200):
        d.rectangle((lx, 640, lx + 26, 862), fill="#6e4c30", outline="#3b2a1a", width=4)
    d.rectangle((960, 640, 1190, 760), fill="#7d5838", outline="#3b2a1a", width=4)   # drawer unit
    for dy in (650, 705):
        d.rectangle((972, dy, 1178, dy + 46), outline="#4a3420", width=3)
        d.rounded_rectangle((1050, dy + 18, 1100, dy + 28), 4, fill="#c9b27a")
    _shadow(d, 940, 866, 700, 30, 60)
    # on the desk: lamp, books, notebook, mug, pen stand
    d.polygon([(1120, 590), (1180, 590), (1166, 578), (1134, 578)], fill="#2b2b2b")
    d.line([(1150, 578), (1110, 470), (1060, 430)], fill="#2b2b2b", width=8)
    d.polygon([(1030, 410), (1100, 440), (1080, 480), (1010, 446)], fill="#2f7cf6", outline="#173e7a")
    d.ellipse((1022, 446, 1062, 470), fill="#fff3c4")
    _books(d, 680, 590, 5, 11, 40, 70)
    d.polygon([(820, 588), (960, 588), (980, 572), (840, 572)], fill="#fbfbf6", outline="#9a9a9a")  # open notebook
    d.line([(900, 572), (890, 588)], fill="#9a9a9a", width=2)
    d.rounded_rectangle((990, 548, 1026, 590), 6, fill="#d94f4f", outline="#5a1a1a", width=3)
    d.arc((1018, 556, 1040, 578), -90, 90, fill="#5a1a1a", width=4)
    d.rectangle((1060, 556, 1086, 590), fill="#555", outline="#222", width=2)
    for k, c in enumerate(("#d7263d", "#2f7cf6", "#222")):
        d.line([(1066 + k * 7, 556), (1062 + k * 9, 530)], fill=c, width=4)
    # bed on the right
    d.rounded_rectangle((1440, 640, 1960, 880), 14, fill="#6e4c30", outline="#3b2a1a", width=6)
    d.rounded_rectangle((1440, 560, 1960, 690), 30, fill="#3d6fb0", outline="#1e3a63", width=5)
    for k in range(6):
        d.line([(1470 + k * 80, 570), (1500 + k * 80, 680)], fill="#35619b", width=4)
    d.rounded_rectangle((1640, 520, 1860, 600), 30, fill="#efe6cf", outline="#8a7d60", width=4)
    d.rectangle((1430, 440, 1460, 880), fill="#5a3e28", outline="#3b2a1a", width=4)   # headboard post
    # wall clock: 1:40
    d.ellipse((1260, 120, 1360, 220), fill="#f4efe2", outline="#1b1b1b", width=7)
    for a_deg, ln, wd in ((1 * 30 + 20 - 90, 30, 7), (40 * 6 - 90, 42, 5)):
        a = math.radians(a_deg)
        d.line([(1310, 170), (1310 + ln * math.cos(a), 170 + ln * math.sin(a))], fill="#1b1b1b", width=wd)
    _switchboard(d, 1600, 380, 3)
    return im


def bg_classroom():
    """A school classroom by day: green chalkboard (pre-board notice), teacher's table, two rows of benches,
    sunlit windows on the left, a 'Baat Karo' wellbeing poster with the Tele-MANAS number."""
    im = Image.new("RGB", (W, H), "#d9cfb6")
    d = ImageDraw.Draw(im, "RGBA")
    _wall(d, "#e6dcc0", "#d8cba8", speck="#ddd2b6", seed=12)
    d.rectangle((0, 520, W, 760), fill="#9fb59a")                         # dado paint
    d.line([(0, 520), (W, 520)], fill="#6f8a6a", width=6)
    _wood_floor(d, base="#8a7458", line="#76624a", hi="#6f8a6a")
    for x0 in (40, 330):                                                  # windows
        _day_window(d, x0, 140, x0 + 240, 470, frame="#5f7d58")
    d.polygon([(70, 470), (300, 470), (420, 760), (130, 760)], fill=(255, 250, 220, 60))   # sun patches
    d.polygon([(360, 470), (590, 470), (720, 760), (430, 760)], fill=(255, 250, 220, 60))
    # chalkboard
    d.rectangle((700, 110, 1500, 470), fill="#5a3e28")
    d.rectangle((716, 126, 1484, 454), fill="#24493a")
    rnd = random.Random(2)
    for _ in range(40):
        x, y = rnd.randint(730, 1460), rnd.randint(140, 440)
        d.line([(x, y), (x + rnd.randint(30, 90), y + rnd.randint(-4, 4))], fill="#2f5848", width=6)
    d.text((1100, 150), "PRE-BOARDS: SOMVAR SE", font=E.F("ariblk.ttf", 40), fill="#f2f2ea", anchor="mt")
    d.text((760, 230), "MATHS  -  CH 1 TO 8", font=E.F("arialbd.ttf", 34), fill="#e8e8dc")
    d.text((760, 290), "SCIENCE  -  PRACTICAL FILE", font=E.F("arialbd.ttf", 34), fill="#e8e8dc")
    d.text((760, 360), "Date: 21 Feb", font=E.F("arialbd.ttf", 30), fill="#f3d36b")
    d.rectangle((700, 466, 1500, 482), fill="#6e4c30")
    for cx, c in ((900, "#f2f2ea"), (950, "#f3d36b")):
        d.rounded_rectangle((cx, 458, cx + 34, 468), 4, fill=c)
    # poster
    d.rectangle((1580, 140, 1840, 470), fill="#fff7e0", outline="#c75b2a", width=8)
    d.rectangle((1580, 140, 1840, 210), fill="#c75b2a")
    d.text((1710, 175), "BAAT KARO", font=E.F("ariblk.ttf", 34), fill="white", anchor="mm")
    d.ellipse((1660, 230, 1760, 330), fill="#ffd23f", outline="#8a6a10", width=4)
    d.arc((1684, 254, 1736, 306), 20, 160, fill="#333", width=5)
    d.ellipse((1688, 260, 1700, 272), fill="#333")
    d.ellipse((1720, 260, 1732, 272), fill="#333")
    d.text((1710, 350), "MANN BHAARI HAI?", font=E.F("arialbd.ttf", 22), fill="#333", anchor="mt")
    d.text((1710, 384), "TELE-MANAS", font=E.F("ariblk.ttf", 26), fill="#2f5aa8", anchor="mt")
    d.text((1710, 418), "14416", font=E.F("ariblk.ttf", 34), fill="#b3261e", anchor="mt")
    # wall clock
    d.ellipse((595, 170, 675, 250), fill="#f4efe2", outline="#1b1b1b", width=6)
    d.line([(635, 210), (635, 182)], fill="#1b1b1b", width=5)
    d.line([(635, 210), (655, 218)], fill="#1b1b1b", width=6)
    # teacher's table
    d.rectangle((1200, 600, 1560, 624), fill="#8a5a36", outline="#3b2a1a", width=4)
    d.rectangle((1214, 624, 1546, 760), fill="#7a4e2e", outline="#3b2a1a", width=4)
    d.rectangle((1240, 570, 1330, 600), fill="#e9e4d4", outline="#777", width=2)          # register
    d.rectangle((1250, 560, 1320, 572), fill="#2f6db3")
    _shadow(d, 1380, 764, 400, 24, 60)
    # two benches far back (left half, perspective-small)
    for bx in (140, 520):
        d.rectangle((bx, 640, bx + 300, 662), fill="#7a5636", outline="#3b2a1a", width=4)
        d.rectangle((bx + 10, 662, bx + 290, 700), fill="#6a4a2e", outline="#3b2a1a", width=3)
        for lx in (bx + 16, bx + 270):
            d.rectangle((lx, 700, lx + 14, 790), fill="#4a4a4a")
        d.rectangle((bx + 20, 720, bx + 280, 734), fill="#7a5636", outline="#3b2a1a", width=2)
        _shadow(d, bx + 150, 794, 320, 20, 55)
    # ceiling fan
    d.line([(1100, 0), (1100, 40)], fill="#444", width=6)
    d.ellipse((1080, 36, 1120, 60), fill="#777")
    d.polygon([(1100, 48), (960, 40), (960, 56)], fill="#9a9a9a")
    d.polygon([(1100, 48), (1240, 40), (1240, 56)], fill="#9a9a9a")
    return im


def bg_drawing_room(evening=True):
    """A family drawing room: big window on the right (curtains are a prop: i-curtain), sofa, centre table and rug,
    TV unit, the main door on the left (to close behind you when you get out)."""
    im = Image.new("RGB", (W, H), "#6a4f44")
    d = ImageDraw.Draw(im, "RGBA")
    _wall(d, "#c79a6e" if evening else "#e5c9a0", "#b5875c" if evening else "#d9b88a", speck="#be9166" if evening else "#dec092", seed=21)
    _wood_floor(d, base="#6b4a32")
    # main door, left
    d.rectangle((80, 200, 400, 776), fill="#5a3a22", outline="#2a1a10", width=10)
    d.rectangle((60, 180, 420, 212), fill="#4a2e1a")
    for y0, y1 in ((240, 460), (500, 740)):
        d.rectangle((120, y0, 360, y1), outline="#45301c", width=6)
        d.rectangle((132, y0 + 12, 348, y1 - 12), outline="#6b4a2e", width=2)
    d.rounded_rectangle((330, 480, 350, 540), 6, fill="#d8b84a", outline="#6a5010", width=2)
    d.text((240, 216), "ॐ", font=E.F("Nirmala.ttc", 34), fill="#e7d19a", anchor="mt")
    # window (right): curtains come from the i-curtain prop
    if evening:
        _vgrad(d, (1180, 150, 1680, 600), "#f2a35a", "#f6d38a", 20)
        d.ellipse((1500, 420, 1600, 520), fill="#ffe3a0")
        for bx, bh in ((1190, 140), (1290, 200), (1420, 110), (1560, 170)):
            d.rectangle((bx, 600 - bh, bx + 100, 600), fill="#8a6a68")
        d.rectangle((1180, 150, 1680, 600), outline="#f1ece2", width=14)
        d.line([(1430, 150), (1430, 600)], fill="#f1ece2", width=10)
        d.rectangle((1160, 600, 1700, 618), fill="#e8e0d0", outline="#9a8a70", width=3)
    else:
        _day_window(d, 1180, 150, 1680, 600)
    d.rectangle((1100, 104, 1760, 118), fill="#c9a227", outline="#6a5010", width=2)  # curtain rod
    for fx in (1100, 1760):
        d.ellipse((fx - 14, 98, fx + 14, 124), fill="#c9a227", outline="#6a5010", width=2)
    # family photo + wall lamp
    d.rectangle((560, 210, 760, 350), fill="#e8d6b0", outline="#5a3a22", width=10)
    for k, (c, fx) in enumerate((("#8c4659", 610), ("#2f6db3", 660), ("#d8a23a", 710))):
        d.ellipse((fx - 18, 260, fx + 18, 296), fill="#a86a3e")
        d.rectangle((fx - 22, 296, fx + 22, 340), fill=c)
    d.rectangle((880, 260, 900, 300), fill="#6a5010")
    d.polygon([(860, 300), (920, 300), (930, 340), (850, 340)], fill="#f7e2b0", outline="#a88a50")
    # TV unit, centre-back
    d.rectangle((780, 600, 1100, 700), fill="#4a3426", outline="#22160e", width=5)
    d.rectangle((800, 620, 940, 680), outline="#6e5038", width=3)
    d.rectangle((960, 620, 1080, 680), outline="#6e5038", width=3)
    d.rectangle((800, 430, 1080, 590), fill="#111", outline="#333", width=6)
    d.line([(820, 450), (900, 450)], fill="#2a2a2a", width=4)
    d.rectangle((920, 590, 960, 600), fill="#222")
    # sofa, left-centre
    d.rounded_rectangle((440, 640, 760, 830), 30, fill="#7a3b4c", outline="#3a1a22", width=6)
    d.rounded_rectangle((440, 580, 760, 680), 34, fill="#8c4659", outline="#3a1a22", width=6)
    d.rounded_rectangle((470, 640, 600, 690), 14, fill="#d8a23a")                  # cushion
    _shadow(d, 600, 834, 360, 24, 70)
    # rug + centre table
    d.ellipse((560, 860, 1260, 1000), fill="#9c3d3d", outline="#6a2626", width=6)
    d.ellipse((620, 880, 1200, 980), outline="#d8a23a", width=4)
    d.rectangle((760, 800, 1060, 820), fill="#8a5a36", outline="#3b2a1a", width=4)
    for lx in (774, 1030):
        d.rectangle((lx, 820, lx + 16, 900), fill="#6a4426")
    d.ellipse((850, 780, 900, 802), fill="#e9e4d4", outline="#777", width=2)        # bowl
    return im


def bg_wedding_room():
    """A crowded room on the night before a wedding: marigold strings and fairy lights, gift boxes, a lehenga on a hanger,
    trunks, and a low wall socket on the right where everything is plugged in."""
    im = Image.new("RGB", (W, H), "#3a2a3e")
    d = ImageDraw.Draw(im, "RGBA")
    _wall(d, "#6d4a6a", "#7d5876", speck="#734f6f", seed=31)
    _wood_floor(d, base="#5a4030")
    # window, night
    _night_window(d, 150, 170, 520, 520, seed=13, moon=False)
    # marigold strings hanging from the ceiling
    rnd = random.Random(8)
    for sx in range(40, W, 110):
        n = rnd.randint(5, 9)
        for k in range(n):
            y = 10 + k * 26
            c = "#f29a1f" if (k + sx // 110) % 2 else "#f7c531"
            d.ellipse((sx - 13, y, sx + 13, y + 26), fill=c, outline=_mix(c, "#000000", 0.35), width=2)
        d.polygon([(sx - 10, 10 + n * 26), (sx + 10, 10 + n * 26), (sx, 10 + n * 26 + 22)], fill="#3f8f5a")
    # fairy lights swag
    for sw in range(0, W, 480):
        pts = [(sw + k * 24, 300 + 50 * math.sin(math.pi * k / 20)) for k in range(21)]
        d.line(pts, fill="#2a2a2a", width=2)
        for k, (px, py) in enumerate(pts[::2]):
            c = ["#ffd23f", "#ff6b6b", "#7fd1ff", "#9be7a0"][k % 4]
            d.ellipse((px - 6, py, px + 6, py + 12), fill=c)
    # lehenga on a hanger, centre wall
    d.line([(980, 330), (980, 360)], fill="#888", width=4)
    d.arc((960, 316, 1000, 346), 180, 360, fill="#888", width=4)
    d.line([(920, 380), (1040, 380)], fill="#8a6a48", width=8)
    d.polygon([(940, 380), (1020, 380), (1030, 470), (930, 470)], fill="#b3263a", outline="#5a1020")
    d.polygon([(930, 470), (1030, 470), (1110, 700), (850, 700)], fill="#c7304a", outline="#5a1020")
    for k in range(8):
        d.line([(940 + k * 12, 474), (870 + k * 33, 696)], fill="#a3203a", width=3)
    d.line([(856, 680), (1104, 680)], fill="#e1b93a", width=10)
    for k in range(10):
        d.ellipse((880 + k * 23, 520 + (k % 3) * 40, 888 + k * 23, 528 + (k % 3) * 40), fill="#f3d36b")
    # gift boxes stacked, left
    for (x, y, w, h, c, rb) in ((560, 700, 200, 110, "#2f6db3", "#ffd23f"), (590, 610, 150, 90, "#d7263d", "#f2f2ea"),
                                (620, 540, 100, 70, "#3f8f5a", "#ffd23f"), (300, 720, 180, 90, "#c75b2a", "#f2f2ea")):
        d.rectangle((x, y, x + w, y + h), fill=c, outline=_mix(c, "#000000", 0.45), width=4)
        d.rectangle((x + w / 2 - 8, y, x + w / 2 + 8, y + h), fill=rb)
        d.rectangle((x, y + h / 2 - 7, x + w, y + h / 2 + 7), fill=rb)
        d.polygon([(x + w / 2, y), (x + w / 2 - 26, y - 20), (x + w / 2 - 22, y + 2)], fill=rb)
        d.polygon([(x + w / 2, y), (x + w / 2 + 26, y - 20), (x + w / 2 + 22, y + 2)], fill=rb)
    _shadow(d, 520, 814, 520, 26, 70)
    # steel trunk, right
    d.rectangle((1500, 660, 1860, 812), fill="#7d8790", outline="#2a2e33", width=6)
    d.rectangle((1500, 660, 1860, 690), fill="#929ca5", outline="#2a2e33", width=4)
    for x in (1560, 1800):
        d.rectangle((x - 8, 690, x + 8, 812), fill="#5f6870")
    d.rounded_rectangle((1660, 700, 1700, 730), 6, fill="#c9a227", outline="#6a5010", width=2)
    d.text((1680, 760), "SHARMA", font=E.F("ariblk.ttf", 28), fill="#e8e8e8", anchor="mm")
    _shadow(d, 1680, 816, 380, 24, 70)
    # low wall socket board (right) where the extension board is plugged in
    d.rounded_rectangle((1300, 610, 1440, 700), 8, fill="#f4f2ec", outline="#6a6a6a", width=4)
    d.ellipse((1318, 628, 1366, 676), fill="#e4e2dc", outline="#333", width=3)
    for hx, hy in ((1334, 642), (1350, 642), (1342, 662)):
        d.ellipse((hx - 4, hy - 4, hx + 4, hy + 4), fill="#222")
    d.rectangle((1388, 630, 1418, 676), fill="#e4e2dc", outline="#333", width=2)
    d.text((1370, 712), "5A", font=E.F("ariblk.ttf", 18), fill="#ddd", anchor="mt")
    _switchboard(d, 1170, 360, 4)
    return im


def bg_bank():
    """A bank branch by day: pension counter behind glass with the Jeevan Pramaan sign and a fingerprint device,
    token display, an RBI-style awareness poster ('Bank kabhi OTP nahi maangta'), waiting chairs."""
    im = Image.new("RGB", (W, H), "#d9dde0")
    d = ImageDraw.Draw(im, "RGBA")
    _wall(d, "#e8ecef", "#d7dde2", speck=None)
    d.rectangle((0, 0, W, 70), fill="#1f4e8c")                            # fascia
    d.text((960, 36), "NAGAR BANK  ·  PENSION SECTION", font=E.F("ariblk.ttf", 38), fill="white", anchor="mm")
    _vgrad(d, (0, 760, W, H), "#a9b0b6", "#c4cace", 16)                   # tiled floor
    for x in range(-800, W + 800, 160):
        d.line([(W / 2 + (x - W / 2) * 0.55, 760), (x, H)], fill="#9aa1a8", width=3)
    for y in (800, 860, 950):
        d.line([(0, y), (W, y)], fill="#9aa1a8", width=3)
    d.rectangle((0, 742, W, 760), fill="#8a939b")
    # counter + glass
    d.rectangle((560, 560, 1500, 760), fill="#8a5a36", outline="#3b2a1a", width=6)
    d.rectangle((560, 540, 1500, 566), fill="#b07a4c", outline="#3b2a1a", width=4)
    for x in (560, 873, 1186, 1500):
        d.rectangle((x - 6, 200, x + 6, 540), fill="#9aa7b2")
    d.rectangle((560, 196, 1500, 210), fill="#9aa7b2")
    for x0 in (566, 879, 1192):
        d.rectangle((x0, 210, x0 + 302, 540), fill=(200, 230, 245, 70))
        d.line([(x0 + 30, 230), (x0 + 120, 320)], fill=(255, 255, 255, 140), width=6)
        d.rounded_rectangle((x0 + 100, 500, x0 + 200, 540), 10, fill="#cfd8de", outline="#8a96a0", width=2)
    for i, (txt, c) in enumerate((("JEEVAN PRAMAAN", "#b3261e"), ("PASSBOOK", "#2f5aa8"), ("CASH", "#3f8f5a"))):
        x = 717 + i * 313
        d.rounded_rectangle((x - 140, 130, x + 140, 186), 8, fill=c)
        d.text((x, 158), txt, font=E.F("ariblk.ttf", 26), fill="white", anchor="mm")
    d.text((717, 240), "LIFE CERTIFICATE", font=E.F("arialbd.ttf", 22), fill="#2b3a48", anchor="mt")
    # fingerprint device on the counter (left window)
    d.rounded_rectangle((660, 500, 760, 540), 10, fill="#2b2b2b", outline="#111", width=3)
    d.rounded_rectangle((690, 506, 730, 530), 6, fill="#4fc36a")
    # token display
    d.rectangle((1580, 140, 1840, 260), fill="#111", outline="#555", width=6)
    d.text((1710, 170), "TOKEN", font=E.F("ariblk.ttf", 26), fill="#ff4d3a", anchor="mm")
    d.text((1710, 222), "023  →  1", font=E.F("ariblk.ttf", 40), fill="#ff4d3a", anchor="mm")
    # awareness poster
    d.rectangle((100, 140, 440, 520), fill="#fff7e0", outline="#1f4e8c", width=8)
    d.rectangle((100, 140, 440, 220), fill="#1f4e8c")
    d.text((270, 180), "SAAVDHAAN!", font=E.F("ariblk.ttf", 36), fill="white", anchor="mm")
    for i, ln in enumerate(("BANK / PENSION OFFICE", "KABHI OTP, PIN, AADHAAR", "NUMBER NAHI MAANGTA", "", "FRAUD? CALL 1930")):
        d.text((270, 250 + i * 46), ln, font=E.F("arialbd.ttf", 20 if i < 4 else 28), fill="#b3261e" if i == 4 else "#222", anchor="mt")
    # waiting chairs
    for cx in (220, 330, 1640, 1750):
        d.rectangle((cx - 45, 660, cx + 45, 680), fill="#2f6db3", outline="#173e7a", width=3)
        d.rectangle((cx - 45, 590, cx + 45, 660), fill="#3a7fc8", outline="#173e7a", width=3)
        d.line([(cx - 38, 680), (cx - 38, 742)], fill="#555", width=6)
        d.line([(cx + 38, 680), (cx + 38, 742)], fill="#555", width=6)
    # potted plant
    d.polygon([(1530, 742), (1580, 742), (1590, 680), (1520, 680)], fill="#b5653a", outline="#5a2a10")
    for a in range(-60, 70, 20):
        r = math.radians(a - 90)
        d.ellipse((1555 + 80 * math.cos(r) - 20, 640 + 80 * math.sin(r) - 12, 1555 + 80 * math.cos(r) + 20, 640 + 80 * math.sin(r) + 12), fill="#3f8f5a")
        d.line([(1555, 680), (1555 + 70 * math.cos(r), 640 + 70 * math.sin(r))], fill="#2f6f45", width=4)
    return im


# --------------------------------------------------------------------------- props
def phone_chat(d, cx, cy, s, t, name="Aman", msgs=(), status="online", time="1:40 AM"):
    """A big phone showing a chat: msgs = [(text, mine)]; newest last. Bubbles stack from the top. Text in Latin."""
    w, h = 520 * s, 900 * s
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(54 * s), fill="#141414", outline="#000", width=8)
    x0, y0, x1, y1 = cx - w / 2 + 22 * s, cy - h / 2 + 60 * s, cx + w / 2 - 22 * s, cy + h / 2 - 60 * s
    d.rectangle((x0, y0, x1, y1), fill="#ece5dd")
    d.rectangle((x0, y0, x1, y0 + 110 * s), fill="#1f6f5c")
    d.ellipse((x0 + 18 * s, y0 + 20 * s, x0 + 88 * s, y0 + 90 * s), fill="#b07444", outline="#e8e8e8", width=3)
    d.text((x0 + 106 * s, y0 + 24 * s), name, font=E.F("arialbd.ttf", int(38 * s)), fill="white")
    d.text((x0 + 106 * s, y0 + 70 * s), status, font=E.F("arial.ttf", int(26 * s)), fill="#cfe9e1")
    d.text((x1 - 16 * s, y0 + 36 * s), time, font=E.F("arial.ttf", int(26 * s)), fill="#cfe9e1", anchor="ra")
    y = y0 + 140 * s
    f = E.F("arialbd.ttf", int(30 * s))
    for text, mine in msgs:
        words, lines, cur = text.split(), [], ""
        for wd in words:
            nxt = (cur + " " + wd).strip()
            if len(nxt) > 22 and cur:
                lines.append(cur)
                cur = wd
            else:
                cur = nxt
        lines.append(cur)
        bw = max(len(l) for l in lines) * 17 * s + 40 * s
        bh = len(lines) * 40 * s + 24 * s
        bx0 = x1 - 16 * s - bw if mine else x0 + 16 * s
        d.rounded_rectangle((bx0, y, bx0 + bw, y + bh), int(18 * s), fill="#d9fdd3" if mine else "#ffffff", outline="#c9c2b8", width=2)
        for k, l in enumerate(lines):
            d.text((bx0 + 20 * s, y + 12 * s + k * 40 * s), l, font=f, fill="#1b1b1b")
        y += bh + 18 * s
    d.rounded_rectangle((x0 + 14 * s, y1 - 76 * s, x1 - 14 * s, y1 - 16 * s), int(30 * s), fill="white", outline="#c9c2b8", width=2)
    d.text((x0 + 40 * s, y1 - 46 * s), "Message", font=E.F("arial.ttf", int(28 * s)), fill="#9a9a9a", anchor="lm")


def phone_call(d, cx, cy, s, t, name="PENSION OFFICE", number="+91 89xxx xx417", note="Unknown number", ended=False):
    """A big phone with an incoming call (pulsing green / red buttons) or, ended=True, a 'call ended' screen."""
    w, h = 520 * s, 900 * s
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(54 * s), fill="#141414", outline="#000", width=8)
    x0, y0, x1, y1 = cx - w / 2 + 22 * s, cy - h / 2 + 60 * s, cx + w / 2 - 22 * s, cy + h / 2 - 60 * s
    _vgrad(d, (x0, y0, x1, y1), "#20304f", "#0e1526", 24)
    mx = (x0 + x1) / 2
    d.text((mx, y0 + 60 * s), "CALL ENDED" if ended else "INCOMING CALL", font=E.F("arialbd.ttf", int(28 * s)), fill="#9fb3d9", anchor="mm")
    d.ellipse((mx - 80 * s, y0 + 110 * s, mx + 80 * s, y0 + 270 * s), fill="#3a4a6a", outline="#6a7a9a", width=4)
    d.ellipse((mx - 30 * s, y0 + 140 * s, mx + 30 * s, y0 + 200 * s), fill="#8a9aba")
    d.chord((mx - 60 * s, y0 + 200 * s, mx + 60 * s, y0 + 300 * s), 180, 360, fill="#8a9aba")
    d.text((mx, y0 + 320 * s), name, font=E.F("ariblk.ttf", int(40 * s)), fill="white", anchor="mm")
    d.text((mx, y0 + 372 * s), number, font=E.F("arialbd.ttf", int(30 * s)), fill="#cfd8ea", anchor="mm")
    if note:
        d.rounded_rectangle((mx - 170 * s, y0 + 404 * s, mx + 170 * s, y0 + 450 * s), int(20 * s), fill="#6a2a2a")
        d.text((mx, y0 + 427 * s), note, font=E.F("arialbd.ttf", int(24 * s)), fill="#ffd0d0", anchor="mm")
    if ended:
        d.text((mx, y1 - 140 * s), "00:47", font=E.F("ariblk.ttf", int(44 * s)), fill="#9fb3d9", anchor="mm")
        return
    p = 1 + 0.08 * math.sin(t * 6)
    for bx, c in ((x0 + 110 * s, "#e03b3b"), (x1 - 110 * s, "#2fb35a")):
        r = 56 * s * (p if c == "#2fb35a" else 1)
        d.ellipse((bx - r, y1 - 170 * s - r, bx + r, y1 - 170 * s + r), fill=c, outline="#111", width=3)
        d.arc((bx - 26 * s, y1 - 190 * s, bx + 26 * s, y1 - 150 * s), 200, 340, fill="white", width=int(9 * s) or 1)


def lighter(d, cx, by, s, t, flame=False, colour="#d7263d", rot=0):
    """A cheap plastic gas lighter standing on its base (flame=True: a small flickering flame at the top)."""
    w, h = 44 * s, 120 * s
    d.rounded_rectangle((cx - w / 2, by - h, cx + w / 2, by), int(10 * s), fill=colour, outline="#1b1b1b", width=max(2, int(3 * s)))
    d.rectangle((cx - w / 2 + 6 * s, by - h + 10 * s, cx - w / 2 + 12 * s, by - 10 * s), fill=_mix(colour, "#ffffff", 0.45))
    d.rectangle((cx - w / 2, by - h - 24 * s, cx + w / 2, by - h), fill="#b9bec4", outline="#1b1b1b", width=max(2, int(3 * s)))
    for k in range(3):
        d.line([(cx - w / 2 + 6 * s, by - h - 18 * s + k * 7 * s), (cx + w / 2 - 6 * s, by - h - 18 * s + k * 7 * s)], fill="#7a8088", width=max(1, int(2 * s)))
    d.ellipse((cx - 14 * s, by - h - 40 * s, cx + 6 * s, by - h - 20 * s), fill="#555", outline="#1b1b1b", width=max(1, int(2 * s)))
    if flame:
        f = 1 + 0.15 * math.sin(t * 17) + 0.08 * math.sin(t * 29)
        fy = by - h - 26 * s
        d.ellipse((cx + 2 * s - 40 * s, fy - 90 * s * f, cx + 2 * s + 40 * s, fy + 10 * s), fill=(255, 160, 40, 60))
        d.polygon([(cx - 12 * s, fy), (cx + 2 * s + 3 * s * math.sin(t * 11), fy - 62 * s * f), (cx + 16 * s, fy)], fill=(255, 150, 30, 235))
        d.polygon([(cx - 6 * s, fy), (cx + 2 * s, fy - 34 * s * f), (cx + 10 * s, fy)], fill=(255, 240, 160, 245))
        d.ellipse((cx - 5 * s, fy - 10 * s, cx + 9 * s, fy + 2 * s), fill=(90, 150, 255, 200))


def curtain(d, cx, by, s, t, w=260, h=640, colour="#d8a23a", fire=0.0, burnt=0.0, side=1):
    """A long pleated curtain hanging from the rod (top at by - h). fire 0..1 = flames climbing from the hem;
    burnt 0..1 = charred, eaten-away hem afterwards. side=1/-1 decides where the light comes from."""
    w, h = w * s, h * s
    x0, x1, top = cx - w / 2, cx + w / 2, by - h
    dark, light = _mix(colour, "#000000", 0.28), _mix(colour, "#ffffff", 0.22)
    folds = 7
    hem = by - burnt * h * 0.55
    d.rectangle((x0, top, x1, hem), fill=colour)
    for k in range(folds):
        fx = x0 + w * (k + 0.5) / folds
        sway = 6 * s * math.sin(t * 1.3 + k)
        d.polygon([(fx - w / folds * 0.18, top), (fx + w / folds * 0.18, top), (fx + w / folds * 0.26 + sway, hem), (fx - w / folds * 0.26 + sway, hem)],
                  fill=dark if side > 0 else light)
        d.line([(fx + w / folds * 0.42 * side, top), (fx + w / folds * 0.48 * side + sway, hem)], fill=light if side > 0 else dark, width=max(2, int(4 * s)))
    for k in range(folds + 1):                                            # rings on the rod
        rx = x0 + w * k / folds
        d.ellipse((rx - 9 * s, top - 14 * s, rx + 9 * s, top + 4 * s), outline="#8a6a10", width=max(2, int(3 * s)))
    d.rectangle((x0, top, x1, top + 16 * s), fill=dark)
    if burnt > 0:                                                         # ragged charred edge
        rnd = random.Random(5)
        pts = [(x0, hem)]
        for k in range(13):
            pts.append((x0 + w * k / 12, hem + rnd.uniform(-30, 40) * s))
        pts.append((x1, hem))
        d.polygon(pts + [(x1, hem - 60 * s), (x0, hem - 60 * s)], fill="#2a1a12")
        d.line(pts, fill="#ff7a2a", width=max(2, int(3 * s)))
    if fire > 0:
        fh = h * min(1.0, fire)
        d.rectangle((x0, by - fh * 0.85, x1, by), fill=(40, 22, 14, 210))  # charring behind the flames
        n = 9
        for k in range(n):
            ph = t * (6 + k * 0.7) + k * 1.9
            fx = x0 + w * (k + 0.5) / n
            fl = fh * (0.75 + 0.25 * math.sin(ph)) + 40 * s * math.sin(ph * 2.1)
            ww = w / n * 0.85
            d.polygon([(fx - ww, by), (fx + 18 * s * math.sin(ph), by - fl), (fx + ww, by)], fill=(255, 110 + 10 * (k % 5), 30, 225))
            d.polygon([(fx - ww * 0.5, by), (fx + 8 * s * math.sin(ph), by - fl * 0.6), (fx + ww * 0.5, by)], fill=(255, 225, 110, 235))
        d.ellipse((cx - w, by - fh * 1.2, cx + w, by + 60 * s), fill=(255, 140, 40, 50))
        for k in range(5):                                                # embers
            ph = (t * 0.8 + k / 5) % 1.0
            ex = cx + (k - 2) * w * 0.3 + 20 * s * math.sin(t * 3 + k)
            ey = by - fh - 120 * s * ph
            d.ellipse((ex - 4 * s, ey - 4 * s, ex + 4 * s, ey + 4 * s), fill=(255, 200, 80, int(230 * (1 - ph))))


def ext_board(d, cx, by, s, t, plugs=4, smoke=0.0, sparks=False, scorch=0.0, isi=False, daisy=False, cords=True, flame=False):
    """A floor extension board. Cheap (white, thin, no mark) or isi=True (grey, heavy, ISI mark, fuse, switch light).
    plugs = how many plugs are jammed in (big heater/iron plugs first); scorch 0..1 browns and melts the left end;
    smoke 0..1 rises from it; sparks=True flickers sparks; daisy=True adds a second board plugged into the first."""
    L, Hh = 420 * s, 86 * s
    x0, x1, y0 = cx - L / 2, cx + L / 2, by - Hh
    body = "#6d7378" if isi else "#f1efe8"
    _shadow(d, cx, by + 4 * s, L * 1.05, 26 * s, 80)
    d.rounded_rectangle((x0, y0, x1, by), int(18 * s), fill=body, outline="#1b1b1b", width=max(2, int(4 * s)))
    d.rounded_rectangle((x0 + 8 * s, y0 + 6 * s, x1 - 8 * s, y0 + 22 * s), int(8 * s), fill=_mix(body, "#ffffff", 0.35))
    # switch + light
    lit = isi or int(t * 2) % 2 == 0
    d.rounded_rectangle((x1 - 70 * s, y0 + 20 * s, x1 - 20 * s, by - 20 * s), int(8 * s), fill="#d7263d" if lit else "#7a1a24", outline="#1b1b1b", width=2)
    n = 4
    for k in range(n):
        sx = x0 + 50 * s + k * 82 * s
        d.ellipse((sx - 28 * s, y0 + 16 * s, sx + 28 * s, by - 12 * s), fill=_mix(body, "#000000", 0.08), outline="#555", width=2)
        for hx, hy in ((-10, -6), (10, -6), (0, 12)):
            d.ellipse((sx + hx * s - 5 * s, (y0 + by) / 2 + hy * s - 5 * s, sx + hx * s + 5 * s, (y0 + by) / 2 + hy * s + 5 * s), fill="#222")
    if isi:
        d.rectangle((x1 - 130 * s, y0 + 26 * s, x1 - 84 * s, by - 26 * s), fill="#f1efe8", outline="#1b1b1b", width=2)
        d.text((x1 - 107 * s, (y0 + by) / 2), "ISI", font=E.F("ariblk.ttf", max(8, int(18 * s))), fill="#1b1b1b", anchor="mm")
    plug_cols = ["#2b2b2b", "#f1efe8", "#2b2b2b", "#d8d8d8", "#2b2b2b"]
    cord_ends = [(x0 - 260 * s, by - 10 * s), (x0 - 160 * s, by + 30 * s), (cx - 40 * s, by + 120 * s), (cx + 160 * s, by + 120 * s), (x1 + 120 * s, by + 60 * s)]
    for k in range(min(plugs, n)):
        sx = x0 + 50 * s + k * 82 * s
        big = k < 2
        pw, ph = (46 if big else 34) * s, (70 if big else 52) * s
        d.rounded_rectangle((sx - pw / 2, y0 - ph + 26 * s, sx + pw / 2, y0 + 30 * s), int(10 * s), fill=plug_cols[k], outline="#111", width=2)
        if cords:
            ex, ey = cord_ends[k]
            d.line([(sx, y0 - ph + 26 * s), (sx - 30 * s, y0 - ph - 20 * s), ((sx + ex) / 2, y0 - 40 * s), (ex, ey)],
                   fill="#1b1b1b" if plug_cols[k] == "#2b2b2b" else "#e8e6e0", width=max(3, int(7 * s)), joint="curve")
    # mains lead to the wall (to the right)
    d.line([(x1, (y0 + by) / 2), (x1 + 120 * s, by - 20 * s), (x1 + 260 * s, by - 120 * s)], fill="#e8e6e0" if not isi else "#2b2b2b", width=max(3, int(8 * s)), joint="curve")
    if daisy:                                                             # second board chained into socket 4
        d.rounded_rectangle((x1 + 40 * s, by - 60 * s, x1 + 300 * s, by + 4 * s), int(12 * s), fill="#f1efe8", outline="#1b1b1b", width=3)
        for k in range(3):
            sx = x1 + 80 * s + k * 70 * s
            d.ellipse((sx - 20 * s, by - 48 * s, sx + 20 * s, by - 8 * s), fill="#e4e2dc", outline="#555", width=2)
            d.rounded_rectangle((sx - 15 * s, by - 100 * s, sx + 15 * s, by - 30 * s), int(8 * s), fill="#2b2b2b", outline="#111", width=2)
            d.line([(sx, by - 100 * s), (sx + 20 * s, by - 160 * s)], fill="#1b1b1b", width=max(3, int(5 * s)))
    if scorch > 0:
        d.ellipse((x0 + 10 * s, y0 - 6 * s, x0 + (10 + 170 * scorch) * s, by + 6 * s), fill=(70, 40, 20, int(200 * min(1, scorch))))
        d.ellipse((x0 + 40 * s, y0 + 14 * s, x0 + (40 + 90 * scorch) * s, by - 10 * s), fill=(30, 18, 10, int(230 * min(1, scorch))))
        d.polygon([(x0 + 20 * s, by), (x0 + 60 * s, by + 22 * s * scorch), (x0 + 110 * s, by)], fill=(70, 40, 20, 220))  # melt drip
    if smoke > 0:
        for i in range(8):
            ph = (t * 0.32 + i / 8) % 1.0
            sx = x0 + 70 * s + 30 * s * math.sin(t * 1.7 + i) + 40 * s * ph
            sy = y0 - 20 * s - 380 * s * ph
            r = (24 + 70 * ph) * s
            g = int(90 + 60 * ph)
            g = int(60 + 70 * ph)
            d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(g, g, g + 6, int(215 * smoke * (1 - ph))))
    if flame:                                                             # small flames on the melted end
        for k in range(5):
            ph = t * (6 + k) + k * 1.7
            fx = x0 + 30 * s + k * 26 * s
            fl = (60 + 25 * math.sin(ph) + 12 * math.sin(ph * 2.3)) * s
            d.polygon([(fx - 16 * s, y0 + 10 * s), (fx + 5 * s * math.sin(ph), y0 + 10 * s - fl), (fx + 16 * s, y0 + 10 * s)], fill=(255, 120 + 18 * k, 30, 230))
            d.polygon([(fx - 8 * s, y0 + 10 * s), (fx, y0 + 10 * s - fl * 0.55), (fx + 8 * s, y0 + 10 * s)], fill=(255, 230, 120, 240))
    if sparks:
        rnd = random.Random(int(t * 12))
        if rnd.random() < 0.7:
            ox, oy = x0 + 60 * s, y0 + 10 * s
            d.ellipse((ox - 40 * s, oy - 40 * s, ox + 40 * s, oy + 40 * s), fill=(255, 240, 160, 110))
            for _ in range(10):
                a = rnd.uniform(math.pi, 2 * math.pi)
                ln = rnd.uniform(30, 90) * s
                d.line([(ox, oy), (ox + ln * math.cos(a), oy + ln * math.sin(a))], fill=(255, 230, 120, 255), width=max(2, int(4 * s)))


def soot(d, cx, cy, s, t):
    """A burnt wall socket: sooty black plume climbing the wall above it, melted dark socket holes."""
    for k in range(7):
        r = (30 + 14 * k) * s
        yy = cy - 20 * s - k * 26 * s
        d.ellipse((cx - r * 0.7, yy - r * 0.6, cx + r * 0.7, yy + r * 0.6), fill=(20, 16, 14, max(20, 120 - 14 * k)))
    d.rounded_rectangle((cx - 70 * s, cy - 45 * s, cx + 70 * s, cy + 45 * s), int(8 * s), fill=(60, 52, 46, 230), outline="#1b1b1b", width=max(2, int(3 * s)))
    d.ellipse((cx - 52 * s, cy - 27 * s, cx - 4 * s, cy + 21 * s), fill="#2a2420", outline="#111", width=2)
    for hx, hy in ((-36, -13), (-20, -13), (-28, 7)):
        d.ellipse((cx + (hx - 5) * s, cy + (hy - 5) * s, cx + (hx + 5) * s, cy + (hy + 5) * s), fill="#000")
    d.polygon([(cx - 60 * s, cy + 45 * s), (cx - 40 * s, cy + 70 * s), (cx - 20 * s, cy + 45 * s)], fill=(40, 30, 24, 230))
    d.line([(cx + 10 * s, cy + 45 * s), (cx + 30 * s, cy + 120 * s), (cx + 10 * s, cy + 190 * s)], fill="#1b1b1b", width=max(3, int(6 * s)))


def main_switch(d, cx, cy, s, t, off=False, label="MAIN"):
    """A wall distribution board (MCB box) with its door open: a big main switch and six MCBs; off=True flips them down."""
    w, h = 300 * s, 240 * s
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(12 * s), fill="#d9dcdf", outline="#2a2e33", width=max(2, int(5 * s)))
    d.rectangle((cx - w / 2 + 16 * s, cy - h / 2 + 50 * s, cx + w / 2 - 16 * s, cy + h / 2 - 24 * s), fill="#2a2e33")
    d.text((cx, cy - h / 2 + 26 * s), "MCB / " + label, font=E.F("ariblk.ttf", max(8, int(22 * s))), fill="#2a2e33", anchor="mm")
    xs = [cx - w / 2 + 50 * s + k * 34 * s for k in range(7)]
    for k, x in enumerate(xs):
        main = k == 0
        bw = (52 if main else 28) * s
        xx = x + (12 * s if main else 30 * s)
        d.rectangle((xx - bw / 2, cy - 40 * s, xx + bw / 2, cy + 70 * s), fill="#f4f4f0", outline="#111", width=2)
        ly = cy + (26 if off else -16) * s
        d.rectangle((xx - bw / 2 + 5 * s, ly, xx + bw / 2 - 5 * s, ly + 26 * s), fill="#d7263d" if main else "#2b2b2b")
    d.text((xs[0] + 12 * s, cy + 84 * s), "OFF" if off else "ON", font=E.F("ariblk.ttf", max(8, int(18 * s))), fill="#ffd23f", anchor="mm")
    d.polygon([(cx + w / 2, cy - h / 2), (cx + w / 2 + 60 * s, cy - h / 2 + 20 * s), (cx + w / 2 + 60 * s, cy + h / 2 + 20 * s), (cx + w / 2, cy + h / 2)],
              fill="#bfc3c7", outline="#2a2e33")                          # open door


def extinguisher(d, cx, by, s, t, kind="ABC DRY POWDER"):
    """A red fire extinguisher with gauge, black hose and a white label (kind = 'ABC DRY POWDER' or 'CO2')."""
    w, h = 110 * s, 330 * s
    _shadow(d, cx, by, w * 1.3, 22 * s, 80)
    d.rounded_rectangle((cx - w / 2, by - h, cx + w / 2, by), int(50 * s), fill="#c8241c", outline="#5a0e0a", width=max(2, int(4 * s)))
    d.rounded_rectangle((cx - w / 2 + 12 * s, by - h + 30 * s, cx - w / 2 + 28 * s, by - 30 * s), int(8 * s), fill="#e86a5a")
    d.rectangle((cx - w / 2 + 8 * s, by - h * 0.62, cx + w / 2 - 8 * s, by - h * 0.3), fill="#f4f2ec", outline="#5a0e0a", width=2)
    words = kind.split()
    for i, wd in enumerate(words[:3]):
        d.text((cx, by - h * 0.58 + i * 26 * s), wd, font=E.F("ariblk.ttf", max(8, int(20 * s))), fill="#1b1b1b", anchor="mt")
    d.rectangle((cx - 18 * s, by - h - 40 * s, cx + 18 * s, by - h + 6 * s), fill="#2b2b2b")
    d.polygon([(cx - 10 * s, by - h - 40 * s), (cx + 60 * s, by - h - 56 * s), (cx + 60 * s, by - h - 44 * s), (cx, by - h - 30 * s)], fill="#1b1b1b")
    d.ellipse((cx - 44 * s, by - h - 34 * s, cx - 12 * s, by - h - 2 * s), fill="#f4f4f0", outline="#111", width=2)
    d.line([(cx - 28 * s, by - h - 18 * s), (cx - 20 * s, by - h - 26 * s)], fill="#3f8f5a", width=max(1, int(3 * s)))
    d.line([(cx + 18 * s, by - h - 20 * s), (cx + 70 * s, by - h + 40 * s), (cx + 64 * s, by - h * 0.4)], fill="#1b1b1b", width=max(3, int(10 * s)), joint="curve")
    d.rounded_rectangle((cx + 56 * s, by - h * 0.4, cx + 76 * s, by - h * 0.4 + 46 * s), int(6 * s), fill="#2b2b2b")


def cooker(d, cx, by, s, t, blocked=False, hiss=0.0, whistle=False, isi=True, open_lid=False, valve_blow=False):
    """An aluminium pressure cooker on the stove. blocked=True cakes the vent with dal (no steam at all);
    hiss 0..1 = steam squeezing out at the lid rim; whistle=True = a proper jet from the weight; isi = ISI sticker."""
    bw, bh = 300 * s, 210 * s
    body_top = by - bh
    _shadow(d, cx, by, bw * 1.1, 24 * s, 70)
    d.rounded_rectangle((cx - bw / 2, body_top, cx + bw / 2, by), int(36 * s), fill="#b8bdc2", outline="#3a3f44", width=max(2, int(5 * s)))
    d.rounded_rectangle((cx - bw / 2 + 18 * s, body_top + 20 * s, cx - bw / 2 + 46 * s, by - 20 * s), int(12 * s), fill="#dfe3e6")
    d.rounded_rectangle((cx + bw / 2 - 40 * s, body_top + 20 * s, cx + bw / 2 - 16 * s, by - 20 * s), int(10 * s), fill="#9aa0a6")
    if isi:
        d.rounded_rectangle((cx - 40 * s, body_top + 70 * s, cx + 40 * s, body_top + 120 * s), int(8 * s), fill="#f4f2ec", outline="#3a3f44", width=2)
        d.text((cx, body_top + 95 * s), "ISI", font=E.F("ariblk.ttf", max(8, int(26 * s))), fill="#1b1b1b", anchor="mm")
    # body handle (left)
    d.rectangle((cx - bw / 2 - 30 * s, body_top + 14 * s, cx - bw / 2 + 12 * s, body_top + 40 * s), fill="#8a9096", outline="#3a3f44", width=2)  # bracket
    d.rounded_rectangle((cx - bw / 2 - 180 * s, body_top + 10 * s, cx - bw / 2 - 24 * s, body_top + 44 * s), int(16 * s), fill="#1b1b1b", outline="#000", width=2)
    d.line([(cx - bw / 2 - 168 * s, body_top + 18 * s), (cx - bw / 2 - 40 * s, body_top + 18 * s)], fill="#4a4a4a", width=max(2, int(4 * s)))
    lid_y = body_top - (60 * s if open_lid else 0)
    # lid + rim
    d.rounded_rectangle((cx - bw / 2 - 8 * s, lid_y - 18 * s, cx + bw / 2 + 8 * s, lid_y + 10 * s), int(10 * s), fill="#a9aeb3", outline="#3a3f44", width=max(2, int(4 * s)))
    d.chord((cx - bw / 2 + 10 * s, lid_y - 70 * s, cx + bw / 2 - 10 * s, lid_y + 30 * s), 180, 360, fill="#c4c9ce", outline="#3a3f44", width=max(2, int(4 * s)))
    d.rectangle((cx - bw / 2 - 10 * s, lid_y - 34 * s, cx - bw / 2 + 50 * s, lid_y - 14 * s), fill="#8a9096", outline="#3a3f44", width=2)  # bracket
    d.rounded_rectangle((cx - bw / 2 - 150 * s, lid_y - 40 * s, cx - bw / 2, lid_y - 10 * s), int(14 * s), fill="#1b1b1b", outline="#000", width=2)
    d.line([(cx - bw / 2 - 138 * s, lid_y - 33 * s), (cx - bw / 2 - 14 * s, lid_y - 33 * s)], fill="#4a4a4a", width=max(2, int(4 * s)))
    # safety valve (small red plug) + vent pipe with the weight (whistle)
    d.ellipse((cx + 50 * s, lid_y - 52 * s, cx + 78 * s, lid_y - 30 * s), fill="#d7263d", outline="#5a0e0a", width=2)
    d.rectangle((cx - 8 * s, lid_y - 78 * s, cx + 8 * s, lid_y - 50 * s), fill="#8a9096", outline="#3a3f44", width=2)
    jump = (6 * s * abs(math.sin(t * 14))) if whistle else 0
    d.rounded_rectangle((cx - 22 * s, lid_y - 116 * s - jump, cx + 22 * s, lid_y - 74 * s - jump), int(10 * s), fill="#6a7076", outline="#2a2e33", width=2)
    d.ellipse((cx - 10 * s, lid_y - 128 * s - jump, cx + 10 * s, lid_y - 110 * s - jump), fill="#6a7076", outline="#2a2e33", width=2)
    if blocked:                                                           # dried dal crust around the vent
        for k, (ox, oy, r) in enumerate(((-18, -66, 14), (14, -60, 12), (0, -54, 16), (-6, -80, 9), (24, -74, 8))):
            d.ellipse((cx + ox * s - r * s, lid_y + oy * s - r * s, cx + ox * s + r * s, lid_y + oy * s + r * s), fill="#d9a63a" if k % 2 else "#c4902a")
        for k in range(3):                                                # dal dribbled down the side
            dx = cx - 60 * s + k * 50 * s
            d.line([(dx, lid_y + 8 * s), (dx + 4 * s, lid_y + (40 + 25 * k) * s)], fill="#d9a63a", width=max(3, int(9 * s)))
    if hiss > 0:
        for side in (-1, 1):
            for i in range(4):
                ph = (t * 1.6 + i / 4) % 1.0
                sx = cx + side * (bw / 2 + 10 * s + 90 * s * ph)
                sy = lid_y - 4 * s - 30 * s * ph
                r = (10 + 30 * ph) * s
                d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(240, 240, 240, int(170 * hiss * (1 - ph))))
    if valve_blow:                                                        # safety valve venting: a hard jet from the red plug
        vx, vy = cx + 64 * s, lid_y - 52 * s
        for i in range(9):
            ph = (t * 2.2 + i / 9) % 1.0
            sx = vx + 90 * s * ph + 10 * s * math.sin(t * 9 + i)
            sy = vy - 260 * s * ph
            r = (8 + 36 * ph) * s
            d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(248, 248, 248, int(230 * (1 - ph))))
    if open_lid and whistle:                                              # forced open: hot dal spraying out
        rnd = random.Random(int(t * 10))
        for _ in range(16):
            a = rnd.uniform(math.pi * 1.1, math.pi * 1.9)
            ln = rnd.uniform(60, 260) * s
            px, py = cx + ln * math.cos(a), body_top - 10 * s + ln * math.sin(a)
            r = rnd.uniform(6, 16) * s
            d.ellipse((px - r, py - r, px + r, py + r), fill=rnd.choice(["#e0a83a", "#d4952a", "#f0c050"]))
    if whistle:
        for i in range(7):
            ph = (t * 1.2 + i / 7) % 1.0
            sy = lid_y - 130 * s - 300 * s * ph
            sx = cx + 30 * s * math.sin(t * 2 + i) * ph
            r = (14 + 50 * ph) * s
            d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(245, 245, 245, int(200 * (1 - ph))))


def sink(d, cx, by, s, t, on=True, counter=False):
    """A steel kitchen sink set in the platform (by = platform top) with a tap; on=True runs a stream of cool water.
    counter=True also draws a granite slab and cabinet front around it (for close-ups on a blurred background)."""
    w = 340 * s
    if counter:
        d.rectangle((cx - w * 1.6, by - 8 * s, cx + w * 1.6, by + 40 * s), fill="#3c3c44", outline="#111", width=max(2, int(5 * s)))
        d.line([(cx - w * 1.6, by - 2 * s), (cx + w * 1.6, by - 2 * s)], fill="#6a6a74", width=max(2, int(4 * s)))
        d.rectangle((cx - w * 1.6, by + 40 * s, cx + w * 1.6, by + 420 * s), fill="#8a6a48", outline="#111", width=max(2, int(5 * s)))
        for k in range(4):
            x0 = cx - w * 1.6 + 20 * s + k * (w * 3.2 - 40 * s) / 4
            d.rectangle((x0, by + 70 * s, x0 + (w * 3.2 - 40 * s) / 4 - 16 * s, by + 400 * s), outline="#5a4430", width=max(2, int(4 * s)))
            d.rounded_rectangle((x0 + 30 * s, by + 200 * s, x0 + 44 * s, by + 270 * s), int(6 * s), fill="#d8d8d8", outline="#555", width=2)
    d.rectangle((cx - w / 2, by - 6 * s, cx + w / 2, by + 10 * s), fill="#c9ced3", outline="#5a6066", width=max(2, int(4 * s)))
    d.rectangle((cx - w / 2 + 20 * s, by + 10 * s, cx + w / 2 - 20 * s, by + 120 * s), fill="#8f969c", outline="#5a6066", width=max(2, int(3 * s)))
    d.line([(cx - w / 2 + 20 * s, by + 14 * s), (cx + w / 2 - 20 * s, by + 14 * s)], fill="#dfe3e6", width=max(2, int(4 * s)))
    tx = cx + w / 2 - 60 * s
    d.rectangle((tx - 12 * s, by - 150 * s, tx + 12 * s, by - 6 * s), fill="#c9ced3", outline="#5a6066", width=2)
    d.line([(tx, by - 150 * s), (tx - 20 * s, by - 186 * s), (tx - 100 * s, by - 186 * s), (tx - 110 * s, by - 160 * s)], fill="#c9ced3", width=max(4, int(22 * s)), joint="curve")
    d.ellipse((tx - 4 * s, by - 120 * s, tx + 28 * s, by - 96 * s), fill="#3f7fd1", outline="#1b3f6a", width=2)
    if on:
        sx = tx - 110 * s
        d.rectangle((sx - 9 * s, by - 160 * s, sx + 9 * s, by + 60 * s), fill=(150, 200, 255, 190))
        for k in range(6):
            yy = by - 150 * s + ((t * 520 * s + k * 40 * s) % (200 * s))
            d.line([(sx - 5 * s, yy), (sx - 5 * s, yy + 14 * s)], fill=(235, 248, 255, 230), width=max(1, int(3 * s)))
        for k in range(4):
            ph = (t * 2 + k / 4) % 1.0
            d.ellipse((sx - 40 * s * ph - 6 * s, by + 50 * s - 20 * s * ph, sx - 40 * s * ph + 6 * s, by + 62 * s - 20 * s * ph), fill=(200, 230, 255, int(220 * (1 - ph))))
            d.ellipse((sx + 40 * s * ph - 6 * s, by + 50 * s - 20 * s * ph, sx + 40 * s * ph + 6 * s, by + 62 * s - 20 * s * ph), fill=(200, 230, 255, int(220 * (1 - ph))))


def register(L):
    L._BG["i-study-room"] = bg_study_room
    L._BG["i-classroom"] = bg_classroom
    L._BG["i-drawing-room"] = lambda: bg_drawing_room(True)
    L._BG["i-drawing-day"] = lambda: bg_drawing_room(False)
    L._BG["i-wedding-room"] = bg_wedding_room
    L._BG["i-bank"] = bg_bank
    L.LPROPS["i-chat"] = phone_chat
    L.LPROPS["i-call"] = phone_call
    L.LPROPS["i-lighter"] = lighter
    L.LPROPS["i-curtain"] = curtain
    L.LPROPS["i-board"] = ext_board
    L.LPROPS["i-mcb"] = main_switch
    L.LPROPS["i-soot"] = soot
    L.LPROPS["i-extinguisher"] = extinguisher
    L.LPROPS["i-cooker"] = cooker
    L.LPROPS["i-sink"] = sink
