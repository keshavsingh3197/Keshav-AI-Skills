"""Batch "e" assets (RK-57..61): school hall, sports ground, classroom, picnic park, store room, bathroom door +
bathroom (unsafe / made safe); props: steel trunk, beehive, bee swarm, inhaler, school bag, seizure (fits) actor.

Every background returns a 1920x1080 RGB image (longform anti-aliases it); every prop is fn(d, x, y, s, t, **opts)."""
import math
import random

from PIL import Image, ImageDraw

W, H = 1920, 1080


def _hex(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def _mix(c1, c2, k):
    a, b = _hex(c1), _hex(c2)
    return "#%02x%02x%02x" % tuple(int(x + (y - x) * k) for x, y in zip(a, b))


def _vgrad(d, x0, y0, x1, y1, top, bottom, step=4):
    for y in range(int(y0), int(y1), step):
        d.rectangle((x0, y, x1, min(y1, y + step)), fill=_mix(top, bottom, (y - y0) / max(1, y1 - y0)))


def _font(size):
    import engine as E
    return E.F("ariblk.ttf", size)


def _window(d, x0, y0, x1, y1, sky_top="#9fd3f2", sky_bot="#e2f3fb", frame="#f4f1ea", night=False):
    """A window with a sill, shaded reveal, sky gradient, a cross bar and a soft glass highlight."""
    d.rectangle((x0 - 14, y0 - 14, x1 + 14, y1 + 14), fill=_mix(frame, "#000000", 0.25))  # reveal shadow
    _vgrad(d, x0, y0, x1, y1, sky_top, sky_bot)
    if not night:
        d.polygon([(x0 + 20, y1 - 10), (x0 + (x1 - x0) * 0.45, y0 + 10), (x0 + (x1 - x0) * 0.6, y0 + 10), (x0 + 60, y1 - 10)], fill=_mix(sky_bot, "#ffffff", 0.5))
    d.rectangle((x0, y0, x1, y1), outline=frame, width=16)
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=frame, width=12)
    d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=frame, width=10)
    d.rectangle((x0 - 26, y1 + 8, x1 + 26, y1 + 30), fill=_mix(frame, "#000000", 0.1), outline="#555", width=3)  # sill
    d.rectangle((x0 - 26, y1 + 30, x1 + 26, y1 + 38), fill=_mix(frame, "#000000", 0.4))


def _tree(d, cx, base, h, col="#3f7d3a", trunk="#6b4a2f", seed=1):
    rnd = random.Random(seed)
    d.polygon([(cx - h * 0.06, base), (cx - h * 0.035, base - h * 0.5), (cx + h * 0.035, base - h * 0.5), (cx + h * 0.06, base)], fill=trunk)
    dark, light = _mix(col, "#000000", 0.25), _mix(col, "#ffffff", 0.18)
    for k in range(9):
        rx, ry = rnd.uniform(-0.3, 0.3) * h, rnd.uniform(-0.95, -0.45) * h
        r = rnd.uniform(0.18, 0.26) * h
        d.ellipse((cx + rx - r, base + ry - r, cx + rx + r, base + ry + r), fill=dark if k < 4 else col)
    for k in range(4):
        rx, ry = rnd.uniform(-0.25, 0.05) * h, rnd.uniform(-0.95, -0.7) * h
        r = rnd.uniform(0.08, 0.13) * h
        d.ellipse((cx + rx - r, base + ry - r, cx + rx + r, base + ry + r), fill=light)


def _bunting(d, x0, y0, x1, y1, sag=40, n=22, seed=2):
    cols = ["#e63946", "#f4a261", "#2a9d8f", "#ffd23f", "#457b9d", "#ff70a6"]
    pts = [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n + sag * math.sin(math.pi * i / n)) for i in range(n + 1)]
    d.line(pts, fill="#333", width=3)
    for i in range(n):
        (ax, ay), (bx, by) = pts[i], pts[i + 1]
        d.polygon([(ax + 3, ay), (bx - 3, by), ((ax + bx) / 2, (ay + by) / 2 + 42)], fill=cols[(i + seed) % len(cols)], outline="#333", width=2)


# =========================================================================== backgrounds
def bg_school_hall():
    """School annual-function hall: maroon curtains with folds, a lit wooden stage, banner, spot lights, hall floor."""
    im = Image.new("RGB", (W, H), "#d9c9a3")
    d = ImageDraw.Draw(im, "RGBA")
    _vgrad(d, 0, 0, W, 700, "#cdb98f", "#e6d7b2")  # hall wall
    d.rectangle((0, 520, W, 700), fill="#7a5233")  # wooden dado
    for x in range(0, W, 64):
        d.line([(x, 520), (x, 700)], fill="#6a4529", width=3)
    d.rectangle((0, 512, W, 524), fill="#5a3a22")
    # proscenium arch
    d.rectangle((250, 60, 1670, 640), fill="#3a2418")
    _vgrad(d, 290, 110, 1630, 600, "#2a1810", "#4a2a1a")  # back of stage (dark)
    # backdrop curtain (back, plain) with folds
    for i, x in enumerate(range(290, 1630, 40)):
        d.rectangle((x, 110, x + 40, 600), fill="#7d1f2a" if i % 2 else "#93283a")
        d.line([(x + 20, 110), (x + 20, 600)], fill=(255, 255, 255, 22), width=6)
    # side curtains, tied back
    for side in (-1, 1):
        cx = 290 if side < 0 else 1630
        for k in range(8):
            xa = cx - side * k * 26
            col = "#a3263a" if k % 2 else "#7a1726"
            d.polygon([(xa, 100), (xa - side * 26, 100), (xa - side * 26 + side * (60 - k * 6), 610), (xa + side * (60 - k * 6), 610)], fill=col)
        d.ellipse((cx - side * 150 - 22, 400, cx - side * 150 + 22, 430), fill="#e6b84a", outline="#7a5a10", width=3)  # tie-back
    # valance with scallops + gold fringe
    d.rectangle((250, 60, 1670, 130), fill="#8c1d2e")
    for x in range(250, 1670, 71):
        d.chord((x, 100, x + 71, 160), 0, 180, fill="#8c1d2e")
        d.arc((x, 100, x + 71, 160), 0, 180, fill="#e6b84a", width=6)
    # banner
    d.rounded_rectangle((640, 160, 1280, 250), 14, fill="#fff6dc", outline="#c79a2b", width=8)
    d.text((960, 205), "VAARSHIK UTSAV 2026", font=_font(46), fill="#9b1d2f", anchor="mm")
    for x in (600, 1320):
        d.regular_polygon((x, 205, 26), 5, fill="#ffd23f", outline="#a07810")
    # stage platform: top surface (lit) + front face with planks
    d.polygon([(250, 600), (1670, 600), (1740, 690), (180, 690)], fill="#b07a45")
    for k in range(1, 9):
        y = 600 + 90 * k / 9
        d.line([(250 - 70 * k / 9, y), (1670 + 70 * k / 9, y)], fill="#9c6a3a", width=2)
    d.rectangle((180, 690, 1740, 770), fill="#6e4426")
    for x in range(180, 1740, 120):
        d.line([(x, 690), (x, 770)], fill="#5a361e", width=4)
    d.rectangle((180, 686, 1740, 696), fill="#d9a55f")  # lit nosing
    for x in range(260, 1700, 190):  # marigold garland along the stage front
        d.arc((x, 680, x + 190, 760), 0, 180, fill="#f39c12", width=12)
        d.arc((x + 4, 686, x + 186, 752), 0, 180, fill="#e67e22", width=4)
    # stage lights on a truss
    d.rectangle((250, 36, 1670, 50), fill="#2b2b2b")
    for x in (420, 760, 1160, 1500):
        d.polygon([(x - 26, 50), (x + 26, 50), (x + 34, 96), (x - 34, 96)], fill="#1d1d1d", outline="#000", width=3)
        d.ellipse((x - 26, 86, x + 26, 104), fill="#fff3c4")
    # hall floor: terrazzo with perspective
    _vgrad(d, 0, 770, W, H, "#9a9c8f", "#7e8174")
    for x in range(-1200, W + 1200, 160):
        d.line([(960 + (x - 960) * 0.55, 770), (x, H)], fill=(60, 60, 50, 60), width=3)
    for y in (820, 890, 980):
        d.line([(0, y), (W, y)], fill=(60, 60, 50, 50), width=3)
    rnd = random.Random(5)
    for _ in range(260):
        x, y = rnd.randint(0, W), rnd.randint(780, H)
        d.ellipse((x, y, x + 5, y + 4), fill=(235, 235, 225, 70))
    # side windows
    _window(d, 40, 200, 200, 440)
    _window(d, 1720, 200, 1880, 440)
    d.rectangle((0, 770, W, 778), fill=(0, 0, 0, 60))
    return im


def bg_sports_ground():
    """School sports day: blue sky, school block with sign, bunting, a striped shamiana, red running track on grass."""
    im = Image.new("RGB", (W, H), "#8fd0ff")
    d = ImageDraw.Draw(im, "RGBA")
    _vgrad(d, 0, 0, W, 520, "#5fb2f0", "#cfeaf9")
    for cx, cy, r in ((300, 120, 60), (380, 110, 75), (460, 130, 55), (1400, 90, 50), (1470, 80, 68), (1540, 100, 50)):
        d.ellipse((cx - r, cy - r * 0.6, cx + r, cy + r * 0.6), fill=(255, 255, 255, 210))
    for i, x in enumerate(range(-60, W + 100, 150)):  # far trees
        _tree(d, x, 520, 220 + (i * 37) % 70, col="#4f8f47", seed=i)
    # school block
    d.rectangle((520, 250, 1400, 520), fill="#efe2c4", outline="#7a6a50", width=6)
    d.rectangle((520, 250, 1400, 280), fill="#b5523b")
    d.rectangle((520, 380, 1400, 396), fill="#b5523b")
    for r, y in enumerate((300, 410)):
        for x in range(560, 1380, 110):
            d.rectangle((x, y, x + 70, y + 60), fill="#6d9bb8", outline="#7a3a2a", width=5)
            d.line([(x + 35, y), (x + 35, y + 60)], fill="#7a3a2a", width=3)
    d.rounded_rectangle((760, 196, 1160, 252), 8, fill="#1e4f7a", outline="#f4f1ea", width=5)
    d.text((960, 224), "SARVODAYA VIDYALAYA", font=_font(25), fill="white", anchor="mm")
    d.rectangle((900, 440, 1020, 520), fill="#6b4226", outline="#3a2414", width=5)  # main door
    # boundary wall
    d.rectangle((0, 500, W, 560), fill="#d8cbb0")
    for x in range(0, W, 90):
        d.rectangle((x, 500, x + 88, 512), fill="#c4b493")
        d.line([(x, 512), (x, 560)], fill="#bfae8c", width=2)
    d.rectangle((0, 552, W, 560), fill=(0, 0, 0, 40))
    _bunting(d, 0, 330, 520, 360, sag=50, n=10, seed=1)
    _bunting(d, 1400, 360, W, 320, sag=50, n=10, seed=3)
    # grass
    _vgrad(d, 0, 560, W, H, "#7bbf5a", "#4f9a3e")
    for y in range(570, H, 70):
        d.rectangle((0, y, W, y + 35), fill=(255, 255, 255, 14))
    # running track (perspective band)
    d.polygon([(0, 700), (W, 700), (W, 930), (0, 930)], fill="#c0533b")
    for k, y in enumerate((700, 746, 794, 843, 893, 930)):
        d.line([(0, y), (W, y)], fill="#f5f0e6", width=5 if k in (0, 5) else 4)
    for k, y in enumerate((723, 770, 818, 868, 911)):
        d.text((1820, y), str(k + 1), font=_font(26), fill="#f5f0e6", anchor="mm")
    d.line([(1750, 700), (1790, 930)], fill="#f5f0e6", width=10)  # finish line
    rnd = random.Random(9)
    for _ in range(500):
        x, y = rnd.randint(0, W), rnd.randint(702, 928)
        d.point((x, y), fill=(120, 50, 30, 140))
    # shamiana (striped tent) on the left
    d.polygon([(30, 450), (420, 450), (470, 520), (-20, 520)], fill="#f4f1ea")
    for i in range(8):
        xa, xb = -20 + i * 61, -20 + (i + 1) * 61
        if i % 2 == 0:
            d.polygon([(30 + i * 49, 450), (30 + (i + 1) * 49, 450), (xb, 520), (xa, 520)], fill="#d7263d")
    for x in range(-20, 480, 40):
        d.chord((x, 505, x + 40, 540), 0, 180, fill="#d7263d")
    for x in (10, 440):
        d.rectangle((x, 520, x + 10, 690), fill="#8a8a8a")
    d.rectangle((60, 600, 400, 640), fill="#f4f1ea", outline="#888", width=4)  # table with cloth
    for x, c in ((120, "#ffd23f"), (200, "#c0c0c0"), (280, "#cd7f32")):
        d.polygon([(x, 600), (x + 30, 600), (x + 22, 570), (x + 8, 570)], fill=c, outline="#555", width=2)  # trophies
        d.ellipse((x - 2, 548, x + 32, 578), fill=c, outline="#555", width=2)
    d.rounded_rectangle((1500, 600, 1880, 660), 10, fill="#ffd23f", outline="#7a5a10", width=5)
    d.text((1690, 630), "KHEL DIWAS", font=_font(36), fill="#7a1d1d", anchor="mm")
    for x in (1520, 1860):
        d.rectangle((x, 660, x + 10, 700), fill="#6b4a2f")
    return im


def bg_classroom(board=("AAJ KHEL DIWAS", "SAB GROUND PAR!", "31 DEC")):
    """Empty classroom (everyone is at the ground): green board with chalk, windows, benches with school bags."""
    im = Image.new("RGB", (W, H), "#cfe1e6")
    d = ImageDraw.Draw(im, "RGBA")
    _vgrad(d, 0, 0, W, 760, "#bcd6dd", "#d8e7ea")
    d.rectangle((0, 600, W, 760), fill="#7d9ea6")  # oil-paint dado
    d.rectangle((0, 594, W, 604), fill="#5f7f87")
    # blackboard
    d.rectangle((560, 130, 1360, 470), fill="#6b4a2f")
    _vgrad(d, 580, 150, 1340, 450, "#2f5a44", "#264a38")
    d.text((960, 220), board[0], font=_font(48), fill=(240, 240, 230, 230), anchor="mm")
    d.text((960, 300), board[1], font=_font(40), fill=(240, 240, 230, 210), anchor="mm")
    d.text((960, 380), board[2], font=_font(34), fill=(240, 240, 230, 160), anchor="mm")
    d.rectangle((560, 466, 1360, 482), fill="#8a6a45")  # chalk ledge
    d.rectangle((1240, 456, 1300, 470), fill="#f4f1ea")  # duster
    _window(d, 80, 170, 400, 470)
    _window(d, 1520, 170, 1840, 470)
    d.ellipse((900, 30, 1020, 60), fill="#8a8a8a")  # ceiling fan
    for a in (0, 120, 240):
        r = math.radians(a)
        d.polygon([(960, 45), (960 + 200 * math.cos(r) - 20 * math.sin(r), 45 + 30 * math.sin(r)), (960 + 200 * math.cos(r) + 20 * math.sin(r), 50 + 30 * math.sin(r))], fill="#a0a0a0", outline="#555")
    # floor
    _vgrad(d, 0, 760, W, H, "#a39782", "#8a7e68")
    for x in range(-1000, W + 1000, 180):
        d.line([(960 + (x - 960) * 0.5, 760), (x, H)], fill=(70, 60, 45, 60), width=3)
    # benches (back row), with bags
    bag_cols = ["#e85d75", "#3f7cc9", "#f2a93b", "#6c4ab6", "#2a9d8f"]
    for i, x in enumerate((60, 420, 1500)):
        d.rectangle((x, 640, x + 340, 676), fill="#8a5a32", outline="#3a2414", width=4)  # desk top
        d.rectangle((x, 676, x + 340, 700), fill="#6e4524")
        for lx in (x + 16, x + 310):
            d.rectangle((lx, 700, lx + 14, 790), fill="#3a3a3a")
        bx = x + 90
        c = bag_cols[i]
        d.rounded_rectangle((bx, 560, bx + 110, 650), 22, fill=c, outline="#222", width=4)
        d.rounded_rectangle((bx + 18, 600, bx + 92, 646), 12, fill=_mix(c, "#000000", 0.2), outline="#222", width=3)
        d.arc((bx + 30, 540, bx + 80, 580), 180, 360, fill="#222", width=6)
    d.rectangle((0, 756, W, 764), fill=(0, 0, 0, 50))
    return im


def bg_picnic_park():
    """Sunday picnic in a city park: big shady tree on the left, mown lawn, flower bed, a lake, a durrie on the grass."""
    im = Image.new("RGB", (W, H), "#a6dcf5")
    d = ImageDraw.Draw(im, "RGBA")
    _vgrad(d, 0, 0, W, 560, "#6cbcec", "#d7f0fb")
    d.ellipse((1640, 60, 1760, 180), fill="#fff4c2")
    for cx, cy, r in ((700, 110, 70), (790, 95, 85), (880, 120, 60)):
        d.ellipse((cx - r, cy - r * 0.6, cx + r, cy + r * 0.6), fill=(255, 255, 255, 220))
    # skyline far away
    rnd = random.Random(3)
    for x in range(700, W, 70):
        h = rnd.randint(60, 170)
        d.rectangle((x, 520 - h, x + 60, 520), fill="#a9bccb")
    for i, x in enumerate(range(600, W + 100, 120)):
        _tree(d, x, 560, 160 + (i * 29) % 60, col="#5d9b50", seed=40 + i)
    # lake on the right
    d.polygon([(1200, 600), (W, 590), (W, 700), (1260, 690)], fill="#5aa7c9")
    for y in (620, 645, 670):
        d.line([(1300, y), (1800, y - 4)], fill=(255, 255, 255, 90), width=3)
    # lawn
    _vgrad(d, 0, 560, W, H, "#8ccc5e", "#5aa043")
    for k in range(10):
        if k % 2 == 0:
            d.polygon([(k * 220 - 200, H), ((k + 1) * 220 - 200, H), (700 + (k + 1) * 60, 560), (700 + k * 60, 560)], fill=(255, 255, 255, 14))
    # footpath
    d.polygon([(1500, H), (1760, H), (1300, 600), (1240, 600)], fill="#d9c7a0")
    d.line([(1500, H), (1240, 600)], fill="#b8a47c", width=4)
    d.line([(1760, H), (1300, 600)], fill="#b8a47c", width=4)
    # flower bed
    d.ellipse((1560, 700, 1900, 790), fill="#4e8a36", outline="#3a6a28", width=4)
    for _ in range(40):
        x, y = rnd.randint(1590, 1870), rnd.randint(710, 770)
        c = rnd.choice(["#ff595e", "#ffca3a", "#ff70a6", "#ffffff"])
        d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=c)
    # big tree (left): trunk with bark shading, a long low branch reaching right (the hive hangs here)
    d.polygon([(130, 1000), (330, 1000), (290, 640), (300, 300), (190, 300), (180, 640)], fill="#6b4a2f")
    d.polygon([(250, 1000), (330, 1000), (290, 640), (300, 300), (262, 300), (262, 640)], fill="#56391f")  # shade side
    for y in range(360, 980, 70):
        d.arc((180, y, 300, y + 40), 200, 340, fill="#4a3018", width=4)
    d.polygon([(280, 330), (720, 250), (760, 262), (300, 380)], fill="#6b4a2f")  # branch
    d.line([(300, 372), (750, 262)], fill="#4a3018", width=6)
    d.polygon([(200, 360), (40, 250), (30, 270), (190, 400)], fill="#5e4026")
    dark, mid, light = "#2f6b2f", "#3e8a3a", "#5aa84a"
    for cx, cy, r, c in ((240, 170, 210, dark), (60, 230, 170, dark), (470, 160, 190, dark), (680, 210, 150, mid),
                         (330, 90, 170, mid), (130, 120, 150, mid), (560, 80, 140, mid), (300, 200, 120, light),
                         (520, 210, 100, light), (160, 220, 90, light)):
        d.ellipse((cx - r, cy - r * 0.8, cx + r, cy + r * 0.8), fill=c)
    d.ellipse((60, 960, 560, 1040), fill=(0, 0, 0, 50))  # tree shadow pool
    # durrie (striped picnic mat) + basket
    d.polygon([(560, 880), (1180, 880), (1260, 1010), (480, 1010)], fill="#c0392b")
    for k in range(1, 8):
        t = k / 8
        d.line([(560 + 620 * t - 80 * (t - 0.5) * 0, 880), (480 + 780 * t, 1010)], fill="#f1c40f", width=6)
    d.line([(540, 912), (1200, 912)], fill="#2c3e50", width=8)
    d.line([(510, 975), (1230, 975)], fill="#2c3e50", width=8)
    d.rounded_rectangle((1150, 860, 1270, 930), 14, fill="#c8964f", outline="#6a4a20", width=4)  # basket
    for x in range(1160, 1270, 18):
        d.line([(x, 864), (x, 926)], fill="#a87a3a", width=3)
    d.arc((1170, 810, 1250, 900), 180, 360, fill="#6a4a20", width=8)
    return im


def bg_store_room():
    """Dim store room (kabaad ka kamra): one bulb, damp plaster, steel racks with cartons, rolled gaddas, an old unused
    fridge in the corner, cement floor."""
    im = Image.new("RGB", (W, H), "#5a5046")
    d = ImageDraw.Draw(im, "RGBA")
    _vgrad(d, 0, 0, W, 780, "#6d6152", "#574c40")
    rnd = random.Random(11)
    for _ in range(18):  # damp patches
        x, y = rnd.randint(0, W), rnd.randint(0, 700)
        r = rnd.randint(40, 120)
        d.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), fill=(60, 50, 40, 40))
    for _ in range(6):  # cracks
        x, y = rnd.randint(100, W - 100), rnd.randint(50, 500)
        pts = [(x, y)]
        for k in range(5):
            x, y = x + rnd.randint(-30, 30), y + rnd.randint(20, 50)
            pts.append((x, y))
        d.line(pts, fill=(40, 32, 25, 150), width=3)
    # small high window with grill
    d.rectangle((860, 70, 1060, 190), fill="#26303f", outline="#3a3026", width=10)
    for x in range(880, 1060, 30):
        d.line([(x, 70), (x, 190)], fill="#2a2a2a", width=5)
    # steel rack (left) with cartons
    for x in (60, 520):
        d.rectangle((x, 220, x + 12, 800), fill="#8d9196")
    for y in (300, 470, 640):
        d.rectangle((60, y, 532, y + 16), fill="#a3a7ac", outline="#555", width=3)
    for (x0, y1, w, h, c) in ((80, 300, 170, 110, "#b08a5a"), (260, 300, 120, 70, "#c49a62"), (390, 300, 120, 130, "#a57d4e"),
                              (90, 470, 200, 120, "#b89464"), (300, 470, 210, 90, "#9e7848"),
                              (80, 640, 140, 100, "#c49a62"), (230, 640, 280, 140, "#a8834f")):
        d.rectangle((x0, y1 - h, x0 + w, y1), fill=c, outline="#4a3420", width=4)
        d.rectangle((x0 + w - 18, y1 - h, x0 + w, y1), fill=(0, 0, 0, 40))
        d.line([(x0 + w / 2, y1 - h), (x0 + w / 2, y1 - h + 30)], fill="#d8c090", width=8)  # tape
    # rolled gaddas
    for k, c in enumerate(("#c0392b", "#2e86c1")):
        y = 760 - k * 70
        d.rounded_rectangle((620, y - 64, 900, y), 32, fill=c, outline="#222", width=4)
        d.ellipse((860, y - 64, 920, y), fill=_mix(c, "#ffffff", 0.3), outline="#222", width=4)
        d.arc((872, y - 52, 908, y - 12), 0, 300, fill="#222", width=3)
    # old fridge (right corner), door shut, rusted edges, a sticker
    d.rounded_rectangle((1600, 300, 1860, 800), 30, fill="#d8d2c4", outline="#3a3a3a", width=6)
    d.rectangle((1840, 320, 1860, 790), fill="#b8b2a4")
    d.line([(1610, 450), (1850, 450)], fill="#6a6a6a", width=5)
    d.rounded_rectangle((1620, 360, 1636, 430), 6, fill="#8a8a8a")
    d.rounded_rectangle((1620, 480, 1636, 600), 6, fill="#8a8a8a")
    for _ in range(14):
        x, y = rnd.randint(1610, 1850), rnd.choice([rnd.randint(300, 330), rnd.randint(770, 800)])
        d.ellipse((x, y, x + 18, y + 10), fill=(140, 80, 40, 160))
    d.rounded_rectangle((1700, 520, 1790, 570), 8, fill="#f4d35e", outline="#555", width=3)
    d.text((1745, 545), "KELVIN", font=_font(18), fill="#7a1d1d", anchor="mm")
    # bulb + wire
    d.line([(1220, 0), (1220, 110)], fill="#222", width=4)
    d.ellipse((1196, 104, 1244, 160), fill="#ffe9a8", outline="#7a6a3a", width=3)
    # floor
    _vgrad(d, 0, 780, W, H, "#6f6a60", "#4f4a42")
    for _ in range(300):
        x, y = rnd.randint(0, W), rnd.randint(785, H)
        d.point((x, y), fill=(40, 38, 34, 160))
    d.rectangle((0, 776, W, 786), fill=(0, 0, 0, 70))
    return im


def bg_bath_door():
    """Night hallway outside the bathroom: pale door shut, a strip of light under it, frosted vent at the top, a
    switch board, a calendar, a dark night-lamp socket, tiled floor."""
    im = Image.new("RGB", (W, H), "#3d4660")
    d = ImageDraw.Draw(im, "RGBA")
    _vgrad(d, 0, 0, W, 790, "#46506c", "#38405a")
    d.rectangle((0, 700, W, 790), fill="#2f3650")  # skirting band
    # door frame + door
    d.rectangle((740, 150, 1180, 800), fill="#2a2a30")
    d.rectangle((760, 170, 1160, 790), fill="#c9d6dc", outline="#1d1d22", width=6)
    for y0, y1 in ((210, 420), (460, 760)):  # panels
        d.rectangle((800, y0, 1120, y1), outline="#9fb0b8", width=5)
    d.rectangle((800, 190, 1120, 250), fill="#e8f0d8", outline="#7a8a90", width=4)  # frosted vent, lit from inside
    for x in range(810, 1120, 26):
        d.line([(x, 192), (x, 248)], fill=(255, 255, 255, 110), width=4)
    d.ellipse((1100, 470, 1130, 500), fill="#d9b84a", outline="#6a5a20", width=3)  # knob
    d.rounded_rectangle((1060, 560, 1080, 610), 4, fill="#8a8a8a")  # bolt plate (latched from inside)
    d.rectangle((760, 784, 1160, 796), fill="#fff3c4")  # light under the door
    d.polygon([(760, 796), (1160, 796), (1260, 870), (660, 870)], fill=(255, 240, 190, 60))
    d.rounded_rectangle((850, 100, 1070, 140), 8, fill="#e7ecef", outline="#555", width=3)
    d.text((960, 120), "BATHROOM", font=_font(24), fill="#2b3a4a", anchor="mm")
    # switch board
    d.rounded_rectangle((1240, 400, 1400, 520), 10, fill="#ececec", outline="#444", width=4)
    for k in range(3):
        d.rectangle((1262 + k * 46, 428, 1292 + k * 46, 470), fill="#dcdcdc" if k else "#f05a4a", outline="#333", width=2)
    d.ellipse((1300, 480, 1330, 506), fill="#ddd", outline="#333", width=2)
    # night-lamp socket, nothing plugged (dark)
    d.rounded_rectangle((600, 560, 680, 640), 8, fill="#dcdcdc", outline="#444", width=3)
    d.ellipse((622, 580, 658, 616), fill="#bdbdbd", outline="#333", width=2)
    # calendar + photo frame
    d.rectangle((300, 260, 520, 520), fill="#f4f1ea", outline="#555", width=4)
    d.rectangle((300, 260, 520, 330), fill="#c0392b")
    d.text((410, 295), "DEC", font=_font(34), fill="white", anchor="mm")
    for r in range(4):
        for c in range(5):
            d.rectangle((318 + c * 40, 350 + r * 40, 348 + c * 40, 380 + r * 40), outline="#bbb", width=2)
    d.ellipse((404, 236, 416, 248), fill="#333")
    d.rectangle((1460, 250, 1700, 430), fill="#8a6a45", outline="#3a2a1a", width=6)
    _vgrad(d, 1480, 270, 1680, 410, "#9fc5e8", "#c8a070")
    # floor
    _vgrad(d, 0, 790, W, H, "#5d6478", "#474d60")
    for k in range(-12, 14):
        d.line([(960 + k * 90, 790), (960 + k * 260, H)], fill=(30, 34, 46, 120), width=3)
    for y in (830, 900, 1000):
        d.line([(0, y), (W, y)], fill=(30, 34, 46, 110), width=3)
    d.rounded_rectangle((820, 880, 1100, 940), 12, fill="#8a5a3a", outline="#4a2a1a", width=4)  # doormat
    return im


def bg_bathroom_e(safe=False):
    """Inside the bathroom at night. safe=False: shiny wet floor, a fallen soap, no grab bar, a bolt on the door.
    safe=True: anti-skid mat, two grab bars, a glowing night lamp, a lock that opens from outside, a call bell."""
    im = Image.new("RGB", (W, H), "#cfe3e8")
    d = ImageDraw.Draw(im, "RGBA")
    for y in range(0, 760, 96):  # wall tiles with a darker band
        for x in range(0, W, 96):
            c = "#d7eaee" if y != 384 else "#6fa8b8"
            d.rectangle((x, y, x + 94, y + 94), fill=c, outline="#b2cdd4", width=2)
    d.rectangle((0, 0, W, 760), fill=(20, 30, 60, 50))  # night
    # door (left), open inward, with its bolt
    d.rectangle((40, 140, 330, 770), fill="#2a2a30")
    d.polygon([(60, 160), (250, 190), (250, 760), (60, 770)], fill="#c9d6dc", outline="#1d1d22", width=6)
    d.rounded_rectangle((210, 440, 240, 470), 6, fill="#8a8a8a", outline="#333", width=2)
    if safe:
        d.ellipse((205, 400, 245, 440), fill="#d9b84a", outline="#6a5a20", width=3)
        d.rounded_rectangle((60, 92, 330, 130), 8, fill="#2e7d5b")
        d.text((195, 111), "BAAHAR SE KHULNE WALA LOCK", font=_font(14), fill="white", anchor="mm")
    # window (small, high)
    d.rectangle((520, 110, 720, 270), fill="#1f2a44", outline="#666", width=8)
    d.line([(620, 110), (620, 270)], fill="#666", width=5)
    # geyser
    d.rounded_rectangle((1000, 120, 1180, 330), 30, fill="#f2f2f2", outline="#555", width=5)
    d.ellipse((1070, 280, 1110, 310), fill="#e74c3c" if not safe else "#7a7a7a")
    d.line([(1050, 330), (1050, 420)], fill="#9aa0a6", width=10)
    # tap + mirror + shelf
    d.line([(1050, 420), (1110, 420)], fill="#b0b6bc", width=12)
    d.rounded_rectangle((1100, 414, 1130, 450), 6, fill="#b0b6bc", outline="#555", width=2)
    d.rounded_rectangle((1380, 160, 1640, 420), 18, fill="#9fc0cc", outline="#666", width=8)
    d.line([(1420, 200), (1500, 380)], fill=(255, 255, 255, 120), width=10)
    d.rectangle((1360, 440, 1660, 456), fill="#f4f4f4", outline="#777", width=3)
    d.rounded_rectangle((1400, 410, 1440, 440), 6, fill="#3a7bd5")  # shampoo
    # western toilet (right)
    d.rounded_rectangle((1680, 500, 1800, 640), 14, fill="#fbfbfb", outline="#666", width=5)  # cistern
    d.ellipse((1640, 620, 1860, 700), fill="#fbfbfb", outline="#666", width=5)
    d.polygon([(1670, 670), (1830, 670), (1800, 770), (1700, 770)], fill="#f0f0f0", outline="#666", width=5)
    # floor
    _vgrad(d, 0, 760, W, H, "#9bb5bc", "#7f99a0")
    for x in range(-600, W + 600, 130):
        d.line([(960 + (x - 960) * 0.45, 760), (x, H)], fill=(80, 100, 108, 140), width=3)
    for y in (800, 860, 950):
        d.line([(0, y), (W, y)], fill=(80, 100, 108, 120), width=3)
    if not safe:
        for (x, y, w) in ((520, 860, 300), (980, 930, 380), (1320, 820, 220)):  # wet shine
            d.ellipse((x, y, x + w, y + w * 0.18), fill=(255, 255, 255, 70))
            d.ellipse((x + w * 0.2, y + 6, x + w * 0.6, y + w * 0.1), fill=(255, 255, 255, 90))
        d.rounded_rectangle((1240, 990, 1310, 1024), 14, fill="#f6d6e6", outline="#a06080", width=3)  # soap on the floor
    else:
        d.rounded_rectangle((520, 860, 1360, 990), 26, fill="#2f6f8f", outline="#1d4a60", width=6)  # anti-skid mat
        for x in range(550, 1340, 34):
            for y in range(880, 980, 30):
                d.ellipse((x, y, x + 14, y + 12), fill="#245a75")
        d.text((940, 925), "ANTI-SKID", font=_font(30), fill=(255, 255, 255, 150), anchor="mm")
        for (x0, y0, x1, y1) in ((1470, 540, 1640, 540), (1240, 520, 1240, 700)):  # grab bars (horizontal + vertical)
            d.line([(x0, y0), (x1, y1)], fill="#c9ced3", width=22)
            d.line([(x0, y0), (x1, y1)], fill="#eef1f4", width=8)
            for px, py in ((x0, y0), (x1, y1)):
                d.ellipse((px - 18, py - 18, px + 18, py + 18), fill="#aab0b6", outline="#555", width=3)
        d.rounded_rectangle((420, 520, 480, 580), 10, fill="#f4f4f4", outline="#555", width=3)  # night lamp
        d.ellipse((432, 532, 468, 568), fill="#ffe08a")
        d.ellipse((330, 430, 570, 670), fill=(255, 224, 138, 50))
        d.rounded_rectangle((1440, 600, 1520, 660), 10, fill="#f4f4f4", outline="#555", width=3)  # call bell
        d.ellipse((1462, 612, 1498, 648), fill="#e74c3c", outline="#7a1d1d", width=2)
        d.text((1480, 680), "GHANTI", font=_font(18), fill="#2b3a4a", anchor="mm")
    return im


# =========================================================================== props
def trunk(d, cx, by, s, t, open=0.0, latch=True, knock=False, colour="#2f5d8a"):
    """Old steel sandook (3/4 view), by = floor line. open 0..1 lifts the lid on its back hinge; latch=True shows the
    hasp dropped over the staple (shut from outside); knock=True makes it jolt now and then (someone inside)."""
    jx = 0.0
    if knock and (t * 1.7) % 1.0 < 0.18:
        jx = 4 * s * math.sin(t * 70)
    cx += jx
    w, h, dp = 520 * s, 260 * s, 120 * s  # width, body height, depth (drawn as an up-right offset)
    dk, lt = _mix(colour, "#000000", 0.35), _mix(colour, "#ffffff", 0.18)
    lw = max(2, int(5 * s))
    x0, x1, top = cx - w / 2, cx + w / 2, by - h
    d.ellipse((x0 - 20 * s, by - 18 * s, x1 + dp + 20 * s, by + 18 * s), fill=(0, 0, 0, 70))  # floor shadow
    d.polygon([(x1, top), (x1 + dp * 0.6, top - dp * 0.5), (x1 + dp * 0.6, by - dp * 0.5), (x1, by)], fill=dk, outline="#111", width=lw)  # side
    d.rectangle((x0, top, x1, by), fill=colour, outline="#111", width=lw)  # front
    for k in (0.33, 0.66):  # pressed ribs
        y = top + h * k
        d.line([(x0 + 8 * s, y), (x1 - 8 * s, y)], fill=dk, width=max(2, int(6 * s)))
        d.line([(x0 + 8 * s, y + 6 * s), (x1 - 8 * s, y + 6 * s)], fill=lt, width=max(1, int(3 * s)))
    for xx in (x0, x1 - 26 * s):  # corner strips
        d.rectangle((xx, top, xx + 26 * s, by), fill="#b8922e", outline="#111", width=max(1, lw - 2))
    d.rounded_rectangle((x1 + dp * 0.2, top + h * 0.35, x1 + dp * 0.45, top + h * 0.5), int(6 * s), fill="#888", outline="#111", width=2)  # side handle
    # lid: closed = flat box on top; open = rotated up about the back hinge
    lh = 50 * s
    if open <= 0.02:
        d.polygon([(x0, top), (x0 + dp * 0.6, top - dp * 0.5), (x1 + dp * 0.6, top - dp * 0.5), (x1, top)], fill=lt, outline="#111", width=lw)
        d.rectangle((x0 - 6 * s, top - lh * 0.2, x1 + 6 * s, top + lh * 0.6), fill=_mix(colour, "#ffffff", 0.08), outline="#111", width=lw)
    else:
        d.polygon([(x0, top), (x0 + dp * 0.6, top - dp * 0.5), (x1 + dp * 0.6, top - dp * 0.5), (x1, top)], fill="#141414", outline="#111", width=lw)  # dark inside
        a = math.radians(95 * min(1.0, open))
        hx, hy = dp * 0.6, -dp * 0.5  # hinge offset (back edge)
        lift = dp * 1.25 * math.sin(a)
        d.polygon([(x0 + hx, top + hy), (x1 + hx, top + hy), (x1 + hx * (1 - math.cos(a)), top + hy - lift),
                   (x0 + hx * (1 - math.cos(a)), top + hy - lift)], fill=dk, outline="#111", width=lw)
        d.line([(x0 + hx * (1 - math.cos(a)), top + hy - lift), (x1 + hx * (1 - math.cos(a)), top + hy - lift)], fill=lt, width=lw)
    # hasp + staple (the latch that drops by itself)
    hx0 = cx - 22 * s
    d.rounded_rectangle((hx0 + 8 * s, top + 40 * s, hx0 + 36 * s, top + 62 * s), int(4 * s), fill="#c9a227", outline="#111", width=2)  # staple
    if latch and open <= 0.02:
        d.rounded_rectangle((hx0, top - 6 * s, hx0 + 44 * s, top + 78 * s), int(8 * s), fill="#d9b23a", outline="#111", width=lw)
        d.rounded_rectangle((hx0 + 12 * s, top + 40 * s, hx0 + 32 * s, top + 62 * s), int(4 * s), fill="#3a3a3a")
    elif open <= 0.02:
        d.rounded_rectangle((hx0 - 4 * s, top - 70 * s, hx0 + 40 * s, top + 6 * s), int(8 * s), fill="#d9b23a", outline="#111", width=lw)


def hive(d, cx, cy, s, t, n=8, angry=False):
    """A wild honeycomb hanging under a branch at (cx, cy): layered drop with cells, worker bees crawling and circling.
    angry=True: many more bees flying wide and fast."""
    w, h = 72 * s, 220 * s
    d.line([(cx, cy - 10 * s), (cx, cy + 12 * s)], fill="#4a3018", width=max(2, int(8 * s)))
    d.ellipse((cx - w, cy, cx + w, cy + h), fill="#8a5a1e", outline="#3a2408", width=max(2, int(4 * s)))
    for k in range(6):  # bands
        y = cy + h * (0.15 + k * 0.13)
        d.arc((cx - w * 0.95, y - 20 * s, cx + w * 0.95, y + 30 * s), 10, 170, fill="#6a4214", width=max(2, int(5 * s)))
    rnd = random.Random(7)
    for _ in range(30):  # cells / crawling bees on the comb
        a, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(0, 0.8)
        x, y = cx + math.cos(a) * w * r, cy + h / 2 + math.sin(a) * h / 2 * r
        d.ellipse((x - 6 * s, y - 4 * s, x + 6 * s, y + 4 * s), fill="#e0a52a", outline="#3a2408", width=1)
    d.ellipse((cx - w * 0.5, cy + h * 0.15, cx - w * 0.1, cy + h * 0.45), fill=(255, 220, 140, 60))  # sheen
    bees(d, cx, cy + h / 2, s, t, n=n * (4 if angry else 1), r=380 if angry else 170, speed=2.4 if angry else 1.0)


def bees(d, cx, cy, s, t, n=10, r=200, speed=1.0, seed=3):
    """Bees flying round (cx, cy) inside radius r: striped bodies, flickering wings."""
    rnd = random.Random(seed)
    for i in range(n):
        ph, rr, w = rnd.uniform(0, 6.3), rnd.uniform(0.3, 1.0) * r * s, rnd.uniform(1.5, 3.2) * speed
        ex = rnd.uniform(0.6, 1.3)
        x = cx + math.cos(t * w + ph) * rr * ex + 6 * s * math.sin(t * 23 + i)
        y = cy + math.sin(t * w * 1.3 + ph) * rr * 0.6
        bs = 16 * s
        flap = abs(math.sin(t * 60 + i))
        d.ellipse((x - bs * 0.4, y - bs * (0.9 + 0.4 * flap), x + bs * 0.4, y - bs * 0.1), fill=(235, 245, 255, 200), outline="#555", width=1)
        d.ellipse((x - bs * 0.7, y - bs * 0.42, x + bs * 0.7, y + bs * 0.42), fill="#f2c12e", outline="#111", width=max(1, int(2 * s)))
        d.line([(x - bs * 0.15, y - bs * 0.4), (x - bs * 0.15, y + bs * 0.4)], fill="#111", width=max(1, int(4 * s)))
        d.line([(x + bs * 0.3, y - bs * 0.35), (x + bs * 0.3, y + bs * 0.35)], fill="#111", width=max(1, int(4 * s)))


def inhaler(d, cx, cy, s, t, spacer=False):
    """Blue reliever inhaler (L-shaped, grey canister on top); spacer=True adds a clear spacer tube on its mouthpiece."""
    lw = max(2, int(4 * s))
    if spacer:
        d.rounded_rectangle((cx - 300 * s, cy - 50 * s, cx - 40 * s, cy + 50 * s), int(45 * s), fill=(210, 235, 250, 150), outline="#5a7a8a", width=lw)
        d.line([(cx - 280 * s, cy - 30 * s), (cx - 70 * s, cy - 30 * s)], fill=(255, 255, 255, 170), width=max(2, int(6 * s)))
        d.rounded_rectangle((cx - 330 * s, cy - 24 * s, cx - 290 * s, cy + 24 * s), int(8 * s), fill="#5a7a8a", outline="#333", width=2)
    d.rounded_rectangle((cx - 60 * s, cy - 26 * s, cx + 30 * s, cy + 26 * s), int(10 * s), fill="#2f7fd1", outline="#111", width=lw)  # mouthpiece
    d.rounded_rectangle((cx - 10 * s, cy - 160 * s, cx + 50 * s, cy + 26 * s), int(14 * s), fill="#2f7fd1", outline="#111", width=lw)  # body
    d.rounded_rectangle((cx - 2 * s, cy - 210 * s, cx + 42 * s, cy - 140 * s), int(10 * s), fill="#b9bec4", outline="#111", width=lw)  # canister
    d.line([(cx + 6 * s, cy - 140 * s), (cx + 6 * s, cy + 10 * s)], fill=(255, 255, 255, 120), width=max(2, int(5 * s)))


def schoolbag(d, cx, by, s, t, colour="#e85d75", open=False):
    """A kid's backpack standing on the floor (by = floor); open=True shows the zip open with a blue inhaler peeking."""
    lw = max(2, int(4 * s))
    dk = _mix(colour, "#000000", 0.25)
    d.ellipse((cx - 120 * s, by - 14 * s, cx + 120 * s, by + 14 * s), fill=(0, 0, 0, 60))
    d.arc((cx - 60 * s, by - 330 * s, cx + 60 * s, by - 230 * s), 180, 360, fill="#222", width=max(3, int(10 * s)))
    d.rounded_rectangle((cx - 110 * s, by - 290 * s, cx + 110 * s, by), int(50 * s), fill=colour, outline="#111", width=lw)
    d.rounded_rectangle((cx - 80 * s, by - 140 * s, cx + 80 * s, by - 20 * s), int(26 * s), fill=dk, outline="#111", width=lw)
    d.line([(cx - 70 * s, by - 140 * s), (cx + 70 * s, by - 140 * s)], fill="#ddd", width=max(2, int(4 * s)))
    d.line([(cx - 90 * s, by - 250 * s), (cx - 60 * s, by - 60 * s)], fill=(255, 255, 255, 80), width=max(2, int(6 * s)))
    if open:
        d.polygon([(cx - 95 * s, by - 250 * s), (cx + 95 * s, by - 250 * s), (cx + 80 * s, by - 215 * s), (cx - 80 * s, by - 215 * s)], fill="#1a1a1a")
        inhaler(d, cx + 20 * s, by - 260 * s, s * 0.45, t)


def fits(d, x, y, s, t, style="sunny", mood="pain", rot=90, jerk=7, look=(1, 0), opts=None):
    """A lying actor in a seizure: the whole body jolts and the arms flick between poses. x, y = the actor's anchor
    (as for a rot actor). jerk=0 gives a lying, still actor (after the fit). Draws on the frame directly."""
    img = getattr(d, "_image", None)
    if img is None or not hasattr(img, "paste"):
        raise AttributeError("fits draws on the frame image")  # draw_prop then retries with a plain ImageDraw
    import engine as E
    import longform as L
    aa = L.AA
    o = dict(opts or {})
    if jerk:
        o["pose"] = ("stop", "clutch", "rest", "open")[int(t * 9) % 4]
        o["still"] = True
        x += jerk * math.sin(t * 43)
        y += jerk * math.cos(t * 37)
        rot = rot + 3 * math.sin(t * 31)
    talk = False  # mouth moves while this actor's voice speaks: find the scene being drawn up the call stack
    import sys as _sys
    f = _sys._getframe(1)
    while f is not None:
        sc = f.f_locals.get("sc")
        if isinstance(sc, dict) and "voice" in sc:
            try:
                talk = E.talking(sc, t, E.STYLES[style]["voice"])
            except Exception:
                talk = False
            break
        f = f.f_back
    size = int(2200 * s)  # roomy: a lying body reaches ~1000*s from its anchor
    layer = Image.new("RGBA", (size * aa, size * aa), (0, 0, 0, 0))
    E.person(ImageDraw.Draw(layer), style, size / 2 * aa, size / 2 * aa, s * aa, t, talk, look, mood, o)
    layer = layer.rotate(rot, resample=Image.BICUBIC, center=(size / 2 * aa, size / 2 * aa)).reduce(aa)
    img.paste(layer, (int(x - size / 2), int(y - size / 2)), layer)


def blanket(d, cx, cy, s, t, w=460, h=130, colour="#7b4fa0"):
    """A quilted blanket laid over a lying person (cx, cy = its middle): soft lumpy edge, stitched squares, a fold."""
    rnd = random.Random(4)
    hw, hh = w * s / 2, h * s / 2
    lw = max(2, int(4 * s))
    top = [(cx - hw + k * 2 * hw / 10, cy - hh + rnd.uniform(-8, 8) * s - 14 * s * math.sin(math.pi * k / 10)) for k in range(11)]
    bot = [(cx + hw - k * 2 * hw / 10, cy + hh + rnd.uniform(-4, 4) * s) for k in range(11)]
    d.polygon(top + bot, fill=colour, outline="#111", width=lw)
    dk, lt = _mix(colour, "#000000", 0.3), _mix(colour, "#ffffff", 0.25)
    for k in range(1, 6):
        x = cx - hw + k * 2 * hw / 6
        d.line([(x, cy - hh + 6 * s), (x, cy + hh - 4 * s)], fill=dk, width=max(1, int(3 * s)))
    d.line([(cx - hw + 6 * s, cy), (cx + hw - 6 * s, cy)], fill=dk, width=max(1, int(3 * s)))
    d.line([(cx - hw + 20 * s, cy - hh + 10 * s), (cx + hw - 20 * s, cy - hh + 4 * s)], fill=lt, width=max(2, int(6 * s)))
    d.polygon([(cx - hw, cy - hh), (cx - hw + 40 * s, cy - hh + 6 * s), (cx - hw + 34 * s, cy + hh), (cx - hw, cy + hh)], fill=lt, outline="#111", width=lw)  # fold


def bench(d, cx, by, s, t, w=420, colour="#8a5a32"):
    """A low wooden bench seen from the front (by = floor). List it AFTER a sitting actor (sit=True, hem at
    by - 110*s): the seat plank and the front apron hide where the legs would be."""
    lw = max(2, int(4 * s))
    hw = w * s / 2
    dk, lt = _mix(colour, "#000000", 0.3), _mix(colour, "#ffffff", 0.2)
    d.ellipse((cx - hw - 10 * s, by - 10 * s, cx + hw + 10 * s, by + 12 * s), fill=(0, 0, 0, 60))
    for lx in (cx - hw + 14 * s, cx + hw - 40 * s):
        d.rectangle((lx, by - 100 * s, lx + 26 * s, by), fill=dk, outline="#111", width=lw)
    d.rectangle((cx - hw + 10 * s, by - 96 * s, cx + hw - 10 * s, by - 56 * s), fill=colour, outline="#111", width=lw)  # apron
    d.rectangle((cx - hw, by - 124 * s, cx + hw, by - 96 * s), fill=lt, outline="#111", width=lw)  # seat plank (front edge)
    d.line([(cx - hw + 8 * s, by - 116 * s), (cx + hw - 8 * s, by - 116 * s)], fill=(255, 255, 255, 90), width=max(1, int(3 * s)))
    for k in (0.3, 0.7):
        d.line([(cx - hw + w * s * k, by - 92 * s), (cx - hw + w * s * k + 30 * s, by - 60 * s)], fill=dk, width=max(1, int(2 * s)))


def register(L):
    L._BG["e-school-hall"] = bg_school_hall
    L._BG["e-sports-ground"] = bg_sports_ground
    L._BG["e-classroom"] = bg_classroom
    L._BG["e-classroom-science"] = lambda: bg_classroom(("SCIENCE: PATH 9", "TISSUE AUR KOSHIKA", "GRIHKAARYA: PRASHN 1-5"))
    L._BG["e-picnic-park"] = bg_picnic_park
    L._BG["e-store-room"] = bg_store_room
    L._BG["e-bath-door"] = bg_bath_door
    L._BG["e-bathroom-night"] = lambda: bg_bathroom_e(False)
    L._BG["e-bathroom-safe"] = lambda: bg_bathroom_e(True)
    L.LPROPS["e-trunk"] = trunk
    L.LPROPS["e-hive"] = hive
    L.LPROPS["e-bees"] = bees
    L.LPROPS["e-inhaler"] = inhaler
    L.LPROPS["e-schoolbag"] = schoolbag
    L.LPROPS["e-fits"] = fits
    L.LPROPS["e-blanket"] = blanket
    L.LPROPS["e-bench"] = bench
