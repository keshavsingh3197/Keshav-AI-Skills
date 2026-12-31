"""Batch b assets (RK-42..46): Diwali lane, bank branch; motorbike, helmet, pothole, anar, agarbatti, desert cooler,
mosquitoes, phone screens, TV remote + coin cell, X-ray lightbox.

Backgrounds return a 1920x1080 RGB image (drawn through longform's anti-aliasing proxy, so only ImageDraw calls).
Props are fn(d, x, y, s, t, **opts) and draw with d (an ImageDraw-like object)."""
import math
import random

from PIL import Image, ImageDraw

LW, LH = 1920, 1080
O = "#111111"


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _mix(c1, c2, k):
    a, b = _hex(c1), _hex(c2)
    return "#%02x%02x%02x" % tuple(int(x + (y - x) * k) for x, y in zip(a, b))


def _grad(d, x0, y0, x1, y1, top, bottom):
    a, b = _hex(top), _hex(bottom)
    h = max(1, y1 - y0)
    for y in range(int(y0), int(y1)):
        k = (y - y0) / h
        d.line([(x0, y), (x1, y)], fill=tuple(int(p + (q - p) * k) for p, q in zip(a, b)), width=2)


def _soft(d, x0, y0, x1, y1, col, a):
    """A soft glow: stacked ellipses shrinking to the centre, so the edge fades instead of ending in a hard disc."""
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    n = 7
    for i in range(n):
        k = 1 - i / n
        d.ellipse((cx - rx * k, cy - ry * k, cx + rx * k, cy + ry * k), fill=tuple(col[:3]) + (max(1, int(a / n * 1.6)),))


# =========================================================================== backgrounds
def bg_diwali_gali(dawn=False):
    """A narrow residential lane on Diwali night: two-storey houses on both sides with parapets lined with diyas, string
    lights, a toran over the door, a rangoli on the lane; distant fireworks. dawn=True: the morning after, lights off,
    firecracker paper littering the lane."""
    im = Image.new("RGB", (LW, LH), "#000")
    d = ImageDraw.Draw(im, "RGBA")
    if dawn:
        _grad(d, 0, 0, LW, 560, "#8fa6c4", "#e9c9a8")
    else:
        _grad(d, 0, 0, LW, 560, "#0b0820", "#3a1e4a")
        rnd = random.Random(7)
        for _ in range(70):
            x, y = rnd.uniform(0, LW), rnd.uniform(0, 380)
            r = rnd.choice((1.5, 2, 2.5))
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 240, rnd.randint(90, 200)))
        for fx, fy, col, rad in ((760, 150, (255, 200, 80), 110), (1180, 90, (120, 220, 255), 80), (980, 260, (255, 110, 160), 60)):
            _soft(d, fx - rad * 1.3, fy - rad * 1.3, fx + rad * 1.3, fy + rad * 1.3, col, 22)
            for k in range(28):
                a = k / 28 * 2 * math.pi
                r0, r1 = rad * 0.25, rad * (0.85 + 0.15 * math.sin(k * 3))
                d.line([(fx + r0 * math.cos(a), fy + r0 * math.sin(a)), (fx + r1 * math.cos(a), fy + r1 * math.sin(a))],
                       fill=col + (210,), width=3)
                d.ellipse((fx + r1 * math.cos(a) - 4, fy + r1 * math.sin(a) - 4, fx + r1 * math.cos(a) + 4, fy + r1 * math.sin(a) + 4),
                          fill=(255, 255, 230, 230))
    # lane floor in perspective (vanishing point at the centre)
    vx, vy = 960, 560
    road = "#8b8378" if dawn else "#3a3236"
    d.polygon([(0, LH), (LW, LH), (vx + 170, vy), (vx - 170, vy)], fill=road)
    for k in range(1, 9):  # paving joints
        y = vy + (LH - vy) * (k / 9) ** 1.6
        w = 170 + (960 - 170) * (y - vy) / (LH - vy)
        d.line([(vx - w, y), (vx + w, y)], fill=_mix(road, "#000000", 0.25), width=2)
    d.polygon([(0, LH), (300, LH), (vx - 150, vy), (vx - 170, vy)], fill=_mix(road, "#000000", 0.18))  # gutter shade left
    # far end of the lane: a small lit house and a temple spire
    d.rectangle((vx - 170, 360, vx + 170, vy), fill="#c9a878" if dawn else "#5a3a3a", outline=O, width=3)
    for wx in (vx - 110, vx + 50):
        d.rectangle((wx, 410, wx + 60, 470), fill="#5a6b80" if dawn else "#ffcf6a", outline=O, width=3)
    d.polygon([(vx - 30, 360), (vx, 270), (vx + 30, 360)], fill="#d88a3a" if dawn else "#a0522d", outline=O, width=3)
    d.line([(vx, 270), (vx, 245)], fill=O, width=3)
    d.polygon([(vx, 245), (vx + 26, 252), (vx, 259)], fill="#ff7a1a")

    def house(x0, x1, near, far, wall, side):
        """A house face between x0 and x1 on one side of the lane; near/far are its top y at the near edge and far edge."""
        sh = _mix(wall, "#000000", 0.35)
        top = [(x0, near), (x1, far)]
        bot_y0, bot_y1 = LH, vy + (LH - vy) * (abs(x1 - vx) / 960)
        d.polygon([(x0, near), (x1, far), (x1, bot_y1), (x0, bot_y0)], fill=wall, outline=O, width=4)
        # plaster texture
        rnd = random.Random(x0)
        for _ in range(60):
            px = rnd.uniform(min(x0, x1), max(x0, x1))
            ty = near + (far - near) * (px - x0) / (x1 - x0)
            by_ = bot_y0 + (bot_y1 - bot_y0) * (px - x0) / (x1 - x0)
            py = rnd.uniform(ty + 30, by_ - 30)
            d.line([(px, py), (px + rnd.uniform(-14, 14), py + rnd.uniform(-4, 4))], fill=_mix(wall, "#000000", 0.12), width=2)
        # parapet band
        pk = 34 * (abs(x0 - vx) / 960 + 0.4)
        d.polygon([(x0, near), (x1, far), (x1, far + pk * 0.45), (x0, near + pk)], fill=_mix(wall, "#ffffff", 0.25), outline=O, width=3)
        # floor slab line
        mid0, mid1 = near + (bot_y0 - near) * 0.45, far + (bot_y1 - far) * 0.45
        d.polygon([(x0, mid0), (x1, mid1), (x1, mid1 + pk * 0.4), (x0, mid0 + pk * 0.9)], fill=sh, outline=O, width=2)
        return mid0, mid1, pk

    def lerp(a, b, k):
        return a + (b - a) * k

    left_wall = "#d9b26f" if dawn else "#7a4e46"
    right_wall = "#b7c7a0" if dawn else "#4c5a6e"
    # left houses
    for x0, x1, n0, n1 in ((0, 430, 150, 260), (430, 790, 260, 345)):
        m0, m1, pk = house(x0, x1, n0, n1, left_wall if x0 == 0 else _mix(left_wall, "#ffffff", 0.12), "L")
        # windows (upper) and a door (lower)
        for k in (0.18, 0.6):
            wx0, wx1 = lerp(x0, x1, k), lerp(x0, x1, k + 0.22)
            ty0, ty1 = lerp(n0, n1, k) + (m0 - n0) * 0.35, lerp(n0, n1, k + 0.22) + (m1 - n1) * 0.35
            hgt = (m0 - n0) * 0.42 * (1 - k * 0.4)
            lit = "#8da0b5" if dawn else "#ffd27a"
            d.polygon([(wx0, ty0), (wx1, ty1), (wx1, ty1 + hgt * 0.85), (wx0, ty0 + hgt)], fill=lit, outline=O, width=4)
            d.line([((wx0 + wx1) / 2, (ty0 + ty1) / 2), ((wx0 + wx1) / 2, (ty0 + ty1) / 2 + hgt * 0.92)], fill=O, width=3)
            if not dawn:
                _soft(d, (wx0 + wx1) / 2 - 140, (ty0 + ty1) / 2 - 60, (wx0 + wx1) / 2 + 140, (ty0 + ty1) / 2 + hgt + 60, (255, 200, 90), 40)
        # door with a toran
        dx0, dx1 = lerp(x0, x1, 0.3), lerp(x0, x1, 0.55)
        dy0 = lerp(m0, m1, 0.3) + 60
        dy1 = lerp(m0, m1, 0.55) + 50
        bot0, bot1 = lerp(LH, vy + (LH - vy) * abs(x1 - vx) / 960, 0.3), lerp(LH, vy + (LH - vy) * abs(x1 - vx) / 960, 0.55)
        d.polygon([(dx0, dy0), (dx1, dy1), (dx1, bot1 - 10), (dx0, bot0 - 10)], fill="#6a3b1c", outline=O, width=4)
        d.polygon([(dx0 + 10, dy0 + 14), (dx1 - 8, dy1 + 12), (dx1 - 8, bot1 - 20), (dx0 + 10, bot0 - 20)], fill="#7d4825", outline=O, width=2)
        for i in range(9):  # mango leaves + marigold toran
            k = i / 8
            tx, ty = lerp(dx0, dx1, k), lerp(dy0, dy1, k) + 6 * math.sin(k * math.pi)
            d.polygon([(tx - 7, ty), (tx + 7, ty), (tx, ty + 30)], fill="#2f8a3a", outline=O, width=1)
            d.ellipse((tx - 8, ty - 6, tx + 8, ty + 10), fill="#ff9a1a", outline="#8a4a00", width=1)
        # diyas on the parapet
        for i in range(7):
            k = (i + 0.5) / 7
            px, py = lerp(x0, x1, k), lerp(n0, n1, k) - 2
            sz = 12 * (1.2 - k * 0.5) * (1.3 if x0 == 0 else 0.9)
            d.chord((px - sz, py - sz * 0.6, px + sz, py + sz * 0.8), 0, 180, fill="#b5541c", outline=O, width=2)
            if not dawn:
                _soft(d, px - sz * 3, py - sz * 4, px + sz * 3, py + sz, (255, 190, 80), 45)
                d.polygon([(px - sz * 0.35, py), (px, py - sz * 1.5), (px + sz * 0.35, py)], fill="#ffd34a")
                d.polygon([(px - sz * 0.15, py), (px, py - sz * 0.8), (px + sz * 0.15, py)], fill="#fff6d0")
    # right houses (mirror logic, simpler: two faces)
    for x0, x1, n0, n1 in ((LW, 1490, 170, 270), (1490, 1130, 270, 350)):
        m0, m1, pk = house(x0, x1, n0, n1, right_wall if x0 == LW else _mix(right_wall, "#ffffff", 0.12), "R")
        for k in (0.15, 0.55):
            wx0, wx1 = lerp(x0, x1, k), lerp(x0, x1, k + 0.25)
            ty0, ty1 = lerp(n0, n1, k) + (m0 - n0) * 0.3, lerp(n0, n1, k + 0.25) + (m1 - n1) * 0.3
            hgt = (m0 - n0) * 0.45 * (1 - k * 0.4)
            lit = "#8da0b5" if dawn else ("#ffcf6a" if k < 0.3 else "#ff9f6a")
            d.polygon([(wx0, ty0), (wx1, ty1), (wx1, ty1 + hgt * 0.85), (wx0, ty0 + hgt)], fill=lit, outline=O, width=4)
            for j in range(1, 4):  # grill
                gx = lerp(wx0, wx1, j / 4)
                gy = lerp(ty0, ty1, j / 4)
                d.line([(gx, gy), (gx, gy + hgt * (1 - 0.15 * j / 4))], fill="#2a2a2a", width=3)
            if not dawn:
                _soft(d, (wx0 + wx1) / 2 - 130, (ty0 + ty1) / 2 - 50, (wx0 + wx1) / 2 + 130, (ty0 + ty1) / 2 + hgt + 50, (255, 190, 90), 36)
        # shop shutter at street level on the near house, a step with diyas on the far one
        sx0, sx1 = lerp(x0, x1, 0.2), lerp(x0, x1, 0.7)
        sy0, sy1 = lerp(m0, m1, 0.2) + 70, lerp(m0, m1, 0.7) + 60
        bb0, bb1 = lerp(LH, vy + (LH - vy) * abs(x1 - vx) / 960, 0.2), lerp(LH, vy + (LH - vy) * abs(x1 - vx) / 960, 0.7)
        d.polygon([(sx0, sy0), (sx1, sy1), (sx1, bb1 - 14), (sx0, bb0 - 14)], fill="#8a8f96" if x0 == LW else "#6a3b1c", outline=O, width=4)
        if x0 == LW:
            for j in range(1, 14):
                k = j / 14
                d.line([(sx0, lerp(sy0, bb0 - 14, k)), (sx1, lerp(sy1, bb1 - 14, k))], fill="#6d7278", width=2)
        for i in range(6):
            k = (i + 0.5) / 6
            px, py = lerp(x0, x1, k), lerp(n0, n1, k) - 2
            sz = 11 * (1.2 - k * 0.5)
            d.chord((px - sz, py - sz * 0.6, px + sz, py + sz * 0.8), 0, 180, fill="#b5541c", outline=O, width=2)
            if not dawn:
                _soft(d, px - sz * 3, py - sz * 4, px + sz * 3, py + sz, (255, 190, 80), 45)
                d.polygon([(px - sz * 0.35, py), (px, py - sz * 1.5), (px + sz * 0.35, py)], fill="#ffd34a")
    # string lights across the lane (two catenaries)
    cols = [(255, 70, 70), (255, 200, 60), (80, 220, 120), (90, 170, 255), (255, 120, 220)]
    for (xa, ya), (xb, yb), sag in (((0, 330), (LW, 345), 120), ((300, 430), (1620, 440), 70)):
        pts = []
        for i in range(41):
            k = i / 40
            pts.append((lerp(xa, xb, k), lerp(ya, yb, k) + sag * math.sin(math.pi * k)))
        d.line(pts, fill="#151515", width=3)
        for i, (px, py) in enumerate(pts[1:-1:2]):
            c = cols[i % len(cols)]
            if not dawn:
                _soft(d, px - 26, py - 18, px + 26, py + 34, c, 70)
                d.ellipse((px - 7, py, px + 7, py + 16), fill=c + (255,), outline=O, width=1)
                d.ellipse((px - 3, py + 3, px + 1, py + 8), fill=(255, 255, 255, 200))
            else:
                d.ellipse((px - 7, py, px + 7, py + 16), fill=_mix("#%02x%02x%02x" % c, "#777777", 0.6), outline=O, width=1)
    # rangoli in front (perspective ellipse with petals)
    rx, ry = 960, 930
    d.ellipse((rx - 250, ry - 70, rx + 250, ry + 70), fill="#e8e0d0" if dawn else "#d9cfc0", outline="#8a7d6a", width=3)
    petals = ["#e63946", "#ffb703", "#2a9d8f", "#8e44ad", "#fb8500", "#3a86ff"]
    for k in range(12):
        a = k / 12 * 2 * math.pi
        px, py = rx + 160 * math.cos(a), ry + 44 * math.sin(a)
        d.ellipse((px - 46, py - 14, px + 46, py + 14), fill=petals[k % 6], outline=O, width=2)
    for r, c in ((120, "#ffb703"), (85, "#e63946"), (52, "#2a9d8f"), (24, "#ffffff")):
        d.ellipse((rx - r, ry - r * 0.28, rx + r, ry + r * 0.28), fill=c, outline=O, width=2)
    for k in range(8):  # diyas around the rangoli
        a = k / 8 * 2 * math.pi
        px, py = rx + 280 * math.cos(a), ry + 86 * math.sin(a)
        d.chord((px - 16, py - 9, px + 16, py + 13), 0, 180, fill="#b5541c", outline=O, width=2)
        if not dawn:
            _soft(d, px - 40, py - 50, px + 40, py + 14, (255, 190, 80), 50)
            d.polygon([(px - 5, py + 2), (px, py - 20), (px + 5, py + 2)], fill="#ffd34a")
    if dawn:  # firecracker litter
        rnd = random.Random(3)
        for _ in range(90):
            x = rnd.uniform(80, LW - 80)
            y = rnd.uniform(640, LH - 20)
            if (x - rx) ** 2 / 300 ** 2 + (y - ry) ** 2 / 90 ** 2 < 1:
                continue
            c = rnd.choice(["#c0392b", "#d35400", "#7f1d1d", "#e6c35c", "#555555"])
            w_ = rnd.uniform(6, 16)
            a = rnd.uniform(0, math.pi)
            d.polygon([(x, y), (x + w_ * math.cos(a), y + w_ * 0.4 * math.sin(a)), (x + w_ * math.cos(a) + 4, y + 6), (x + 3, y + 6)], fill=c)
        for _ in range(10):  # burnt sparkler wires
            x, y = rnd.uniform(200, LW - 200), rnd.uniform(700, LH - 30)
            d.line([(x, y), (x + rnd.uniform(40, 70), y + rnd.uniform(-10, 10))], fill="#3a3a3a", width=3)
    else:  # warm wash from the diyas and lights near the ground
        _soft(d, -200, 650, 900, 1250, (255, 170, 70), 22)
        _soft(d, 1100, 650, 2200, 1250, (255, 170, 70), 18)
    return im


def bg_bank():
    """A bank branch hall: cream walls, counters with glass screens and numbered windows, a token display, notice
    posters (KYC only at the branch/official app; bank never asks OTP/PIN), chairs for the queue, glossy tiled floor."""
    im = Image.new("RGB", (LW, LH), "#efe6d2")
    d = ImageDraw.Draw(im, "RGBA")
    _grad(d, 0, 0, LW, 700, "#f3ecdc", "#e2d6bc")
    d.rectangle((0, 0, LW, 70), fill="#d9cdb3", outline=O, width=3)  # ceiling band
    for lx in (300, 760, 1220, 1680):  # ceiling lights
        d.rounded_rectangle((lx - 120, 72, lx + 120, 92), 6, fill="#fffbe6", outline="#8a8270", width=2)
        d.polygon([(lx - 120, 92), (lx + 120, 92), (lx + 260, 330), (lx - 260, 330)], fill=(255, 250, 220, 30))
    d.rectangle((0, 100, LW, 150), fill="#1f5f8b", outline=O, width=3)  # bank name fascia
    d.text((960, 125), "SAHYOG BANK  ·  SHAKHA: MODEL TOWN", font=_font("ariblk.ttf", 40), fill="white", anchor="mm")
    # back wall: posters
    for x0, head, col, rows in ((90, "SAAVDHAAN!", "#c0392b", ("CALL PE OTP / PIN NAHI", "KOI APP INSTALL NAHI")),
                                (1400, "KYC / RE-KYC", "#1f8b4c", ("SIRF BRANCH / ASLI APP", "FRAUD? TURANT 1930"))):
        d.rectangle((x0 + 8, 172, x0 + 438, 338), fill=(0, 0, 0, 40))
        d.rounded_rectangle((x0, 164, x0 + 430, 330), 10, fill="#fff8e8", outline=O, width=4)
        d.rectangle((x0, 164, x0 + 430, 214), fill=col, outline=O, width=4)
        d.text((x0 + 215, 189), head, font=_font("ariblk.ttf", 32), fill="white", anchor="mm")
        for i, ln in enumerate(rows):
            d.text((x0 + 215, 248 + i * 46), ln, font=_font("ariblk.ttf", 27), fill="#222", anchor="mm")
    # token display
    d.rounded_rectangle((780, 180, 1140, 300), 12, fill="#1a1a1a", outline=O, width=5)
    d.text((960, 215), "TOKEN", font=_font("ariblk.ttf", 30), fill="#ff6b3d", anchor="mm")
    d.text((960, 262), "042 → 3", font=_font("ariblk.ttf", 44), fill="#ffb43d", anchor="mm")
    # wall clock
    d.ellipse((620, 190, 720, 290), fill="white", outline=O, width=5)
    d.line([(670, 240), (670, 205)], fill=O, width=5)
    d.line([(670, 240), (700, 252)], fill=O, width=4)
    # counter run
    floor_y = 760
    d.rectangle((0, floor_y, LW, LH), fill="#c9bfae")
    for i in range(0, LW + 200, 160):  # floor tiles in light perspective
        d.line([(i, floor_y), (i - 200 + (i - 960) * 0.35, LH)], fill="#b3a893", width=2)
    for y in (820, 900, 1000):
        d.line([(0, y), (LW, y)], fill="#b3a893", width=2)
    d.polygon([(0, floor_y), (LW, floor_y), (LW, floor_y + 40), (0, floor_y + 40)], fill=(255, 255, 255, 40))  # shine
    d.rectangle((60, 520, 1860, 560), fill="#8a5a32", outline=O, width=4)  # counter top
    d.rectangle((80, 560, 1840, floor_y), fill="#a8744a", outline=O, width=4)  # counter front
    for i in range(6):
        x = 80 + i * 293
        d.rectangle((x + 14, 580, x + 279, floor_y - 20), fill="#b6825a", outline="#6e4524", width=3)
        d.line([(x + 30, 590), (x + 120, 590)], fill=(255, 255, 255, 70), width=4)
    for i in range(4):  # glass screens + window numbers
        x0 = 140 + i * 430
        d.rectangle((x0, 380, x0 + 360, 520), fill=(190, 225, 240, 120), outline="#6b7b86", width=5)
        d.line([(x0 + 40, 398), (x0 + 120, 398)], fill=(255, 255, 255, 140), width=6)
        d.line([(x0 + 40, 416), (x0 + 80, 416)], fill=(255, 255, 255, 110), width=4)
        d.rectangle((x0 + 130, 490, x0 + 230, 520), fill="#2a2a2a")  # speaking slot
        d.rounded_rectangle((x0 + 140, 346, x0 + 220, 382), 6, fill="#1f5f8b", outline=O, width=3)
        d.text((x0 + 180, 364), str(i + 1), font=_font("ariblk.ttf", 26), fill="white", anchor="mm")
        # papers / monitors behind the glass
        d.rectangle((x0 + 250, 420, x0 + 330, 480), fill="#2a2f36", outline=O, width=3)
        d.rectangle((x0 + 256, 426, x0 + 324, 470), fill="#5fa0d0")
    return im


def _font(name, size):
    import engine as E
    return E.F(name, size)


# =========================================================================== props
def bike(d, cx, by, s, t, flip=False, moving=False, lights=True, fallen=False, colour="#c0392b", legs=None, plate="HR 26 0000"):
    """A 125cc commuter motorbike in side view, facing right (flip faces left); by = ground line under the wheels.
    fallen=True lays it on its side on the road (wheels towards the camera-left), lights=True turns the headlamp on.
    legs: list of (hip_x, hip_y, colour) in frame pixels for riders sitting on it; draws each rider's near leg bent to
    the footpeg so actors with sit=True look astride (list the bike after the actors)."""
    sx = -1 if flip else 1
    bob = 2.5 * math.sin(t * 22) if moving else 0.0
    ang = math.radians(12) if fallen else 0.0
    sq = 0.42 if fallen else 1.0  # lying flat on the road, seen from a little above
    ca, sa = math.cos(ang), math.sin(ang)

    def P(x, y):  # local units (x forward, y up) -> frame
        rx, ry = x * ca - y * sa, (x * sa + y * ca) * sq
        return (cx + sx * rx * s, by - (ry + bob) * s)

    def poly(pts, fill, w=4):
        d.polygon([P(*p) for p in pts], fill=fill, outline=O, width=max(2, int(w * s)))

    def circ(x, y, r, fill, w=4, outline=O):
        px, py = P(x, y)
        d.ellipse((px - r * s, py - r * s * sq, px + r * s, py + r * s * sq), fill=fill, outline=outline, width=max(1, int(w * s)))

    def line(pts, fill, w):
        d.line([P(*p) for p in pts], fill=fill, width=max(1, int(w * s)))

    dark = _mix(colour, "#000000", 0.35)
    lite = _mix(colour, "#ffffff", 0.35)
    R = 74
    rw, fw = (-185, R), (195, R)
    # shadow
    d.ellipse((cx - 300 * s, by - (14 if not fallen else 60) * s, cx + 300 * s, by + 14 * s), fill=(0, 0, 0, 90))
    # wheels
    for wx, wy in (rw, fw):
        circ(wx, wy, R, "#1a1a1a", 5)
        circ(wx, wy, R - 14, "#2b2b2b", 2, "#3a3a3a")
        circ(wx, wy, R - 22, "#9aa0a6", 3)
        circ(wx, wy, R - 30, "#cfd4d8", 2)
        spin = t * (14 if moving else 0)
        for k in range(5):  # alloy spokes
            a = spin + k * 2 * math.pi / 5
            line([(wx + 12 * math.cos(a), wy + 12 * math.sin(a)), (wx + (R - 30) * math.cos(a), wy + (R - 30) * math.sin(a))], "#5a5f66", 7)
        circ(wx, wy, 13, "#7a7f86", 3)
    # rear shock + swingarm, chain cover
    line([(-185, 74), (-40, 110)], "#3a3a3a", 14)
    line([(-170, 92), (-120, 200)], "#c9c9c9", 9)
    poly([(-150, 82), (-40, 100), (-40, 122), (-150, 100)], "#2a2a2a", 3)
    # engine block
    poly([(-60, 92), (60, 92), (80, 150), (40, 200), (-70, 200), (-90, 150)], "#4a4f56")
    for k in range(4):
        line([(-50 + k * 28, 120), (-40 + k * 28, 190)], "#6a7078", 4)
    circ(-10, 130, 26, "#8a9098", 3)
    # exhaust
    poly([(-30, 92), (-250, 112), (-262, 128), (-245, 140), (-60, 118)], "#b9bfc6", 3)
    line([(-240, 116), (-120, 106)], "#ffffff", 3)
    # front fork + mudguards
    line([(195, 74), (130, 290)], "#c9cdd2", 12)
    poly([(150, 160), (235, 150), (270, 125), (240, 135), (150, 148)], dark, 3)
    poly([(-250, 140), (-120, 165), (-110, 150), (-240, 125)], dark, 3)
    # side panel / frame body, tank, seat
    poly([(-140, 200), (40, 200), (70, 250), (-30, 260), (-180, 236)], colour)
    poly([(-110, 210), (-20, 210), (0, 238), (-120, 232)], lite, 2)
    poly([(-236, 238), (-140, 200), (-40, 200), (-60, 150), (-160, 150), (-236, 200)], dark, 3)  # rear side cover under the seat
    poly([(-200, 226), (-120, 206), (-80, 206), (-96, 176), (-180, 180)], colour, 2)
    poly([(10, 250), (40, 300), (150, 296), (160, 262), (90, 226), (30, 228)], colour)  # tank
    line([(50, 290), (140, 286)], lite, 6)
    d.text(P(95, 260), "SPLENDID", font=_font("ariblk.ttf", max(8, int(15 * s))), fill="white", anchor="mm") if not fallen else None
    poly([(-240, 240), (-200, 270), (20, 270), (30, 250), (-180, 236)], "#1b1b1b")  # seat
    line([(-210, 262), (10, 262)], "#3a3a3a", 4)
    poly([(-262, 230), (-240, 260), (-228, 246), (-250, 222)], "#8a1a1a", 3)  # tail light
    # grab rail
    line([(-230, 246), (-200, 280), (-150, 280)], "#9aa0a6", 6)
    # handlebar, mirror, headlamp, speedo
    line([(130, 290), (120, 330), (80, 345)], "#2a2a2a", 9)
    line([(118, 330), (110, 400)], "#2a2a2a", 4)
    poly([(98, 396), (130, 410), (124, 428), (92, 414)], "#1b1b1b", 2)
    poly([(150, 262), (196, 258), (206, 300), (160, 316)], dark, 3)
    circ(196, 280, 24, "#fff6c8" if lights else "#c8c8c8", 4)
    circ(130, 318, 14, "#e8e8e8", 3)
    # footpegs
    circ(-20, 104, 9, "#1b1b1b", 2)
    circ(-160, 116, 8, "#1b1b1b", 2)
    # number plate
    px_, py_ = P(-262, 150)
    if not fallen:
        d.rectangle((px_ - (34 if sx > 0 else 2) * s, py_ - 14 * s, px_ + (2 if sx > 0 else 34) * s, py_ + 14 * s), fill="#fbfbf2", outline=O, width=max(1, int(2 * s)))
    if lights and not fallen:
        hx, hy = P(210, 280)
        for k, a in ((1.0, 26), (0.7, 30), (0.45, 36)):
            d.polygon([(hx, hy - 16 * s), (hx + sx * 560 * k * s, hy - 70 * k * s), (hx + sx * 560 * k * s, hy + 130 * k * s), (hx, hy + 16 * s)], fill=(255, 248, 200, a))
    if fallen:  # scrape marks and a broken indicator
        for k in range(4):
            x0 = cx - sx * (120 + k * 60) * s
            d.line([(x0, by + 6 * s + k * 3), (x0 - sx * 70 * s, by + 10 * s + k * 3)], fill=(30, 30, 30, 150), width=max(2, int(4 * s)))
        d.polygon([(cx + sx * 60 * s, by + 4 * s), (cx + sx * 80 * s, by - 4 * s), (cx + sx * 90 * s, by + 8 * s)], fill="#ff9a1a", outline=O)
    for hx, hy, col in (legs or []):  # riders' near legs: thigh forward along the seat, shin down to the footpeg
        kx, ky = hx + sx * 80 * s, hy + 22 * s
        fx, fy = kx - sx * 12 * s, P(0, 110)[1] + 18 * s
        circ_x, circ_y = fx, fy - 6 * s
        d.ellipse((circ_x - 9 * s, circ_y - 6 * s, circ_x + 9 * s, circ_y + 6 * s), fill="#1b1b1b")  # footpeg
        for (ax, ay), (bx_, by2), wd in (((hx, hy), (kx, ky), 46), ((kx, ky), (fx, fy - 18 * s), 38)):
            d.line([(ax, ay), (bx_, by2)], fill=O, width=int((wd + 8) * s))
            d.line([(ax, ay), (bx_, by2)], fill=col, width=int(wd * s))
        d.ellipse((kx - 26 * s, ky - 26 * s, kx + 26 * s, ky + 26 * s), fill=col, outline=O, width=max(2, int(4 * s)))
        d.ellipse((kx - 22 * s, ky - 22 * s, kx + 22 * s, ky + 22 * s), fill=col)
        d.line([(hx + sx * 20 * s, hy - 8 * s), (kx - sx * 10 * s, ky - 12 * s)], fill=(255, 255, 255, 50), width=max(2, int(5 * s)))
        d.rounded_rectangle((min(fx - sx * 18 * s, fx + sx * 48 * s), fy - 36 * s, max(fx - sx * 18 * s, fx + sx * 48 * s), fy - 8 * s), int(10 * s),
                            fill="#2c3442", outline=O, width=max(1, int(3 * s)))


def helmet(d, cx, by, s, t, colour="#1f5f8b", strap="buckled", scratched=False, isi=True):
    """A full-face ISI helmet resting on the road in profile, visor towards the right; strap='buckled' shows the
    clicked buckle under the chin, 'open' the strap ends hanging loose. scratched=True adds crash scuffs."""
    w, h = 130 * s, 108 * s
    lw = max(3, int(5 * s))
    top = by - 2 * h
    d.ellipse((cx - w * 1.1, by - 10 * s, cx + w * 1.1, by + 12 * s), fill=(0, 0, 0, 90))
    box = (cx - w, top, cx + w, by + h * 0.35)
    d.chord(box, 145, 395, fill=colour, outline=O, width=lw)  # shell with a flat, slightly tilted rim
    d.chord((cx - w * 0.82, top + h * 0.12, cx + w * 0.5, by - h * 0.6), 190, 290, fill=_mix(colour, "#ffffff", 0.35))  # sheen
    d.polygon([(cx + w * 0.05, by - h * 1.25), (cx + w * 0.93, by - h * 1.12), (cx + w * 0.97, by - h * 0.62), (cx + w * 0.12, by - h * 0.62)],
              fill="#1d2833", outline=O, width=max(2, int(4 * s)))  # visor opening
    d.line([(cx + w * 0.22, by - h * 1.12), (cx + w * 0.7, by - h * 1.04)], fill=(255, 255, 255, 120), width=max(2, int(5 * s)))
    d.arc((cx - w * 0.95, top + h * 0.1, cx + w * 0.95, by + h * 0.25), 150, 200, fill="#1b1b1b", width=max(3, int(9 * s)))  # rubber trim
    for k in range(3):  # vents
        vx = cx - w * 0.2 + k * 26 * s
        d.line([(vx, top + h * 0.18), (vx + 10 * s, top + h * 0.12)], fill=_mix(colour, "#000000", 0.4), width=max(2, int(4 * s)))
    if isi:
        d.rounded_rectangle((cx - w * 0.6, by - h * 1.05, cx - w * 0.18, by - h * 0.8), int(5 * s), fill="#f4f4f4", outline=O, width=max(1, int(2 * s)))
        d.text((cx - w * 0.39, by - h * 0.925), "ISI", font=_font("ariblk.ttf", max(8, int(20 * s))), fill="#1f5f8b", anchor="mm")
    if strap == "buckled":
        d.line([(cx - w * 0.5, by - 6 * s), (cx + w * 0.5, by - 6 * s)], fill="#222", width=max(3, int(8 * s)))
        d.rounded_rectangle((cx - 16 * s, by - 14 * s, cx + 16 * s, by + 2 * s), int(4 * s), fill="#bbb", outline=O, width=2)
    else:
        d.line([(cx - w * 0.5, by - 4 * s), (cx - w * 1.1, by + 6 * s), (cx - w * 1.5, by + 2 * s)], fill="#222", width=max(3, int(8 * s)), joint="curve")
        d.line([(cx + w * 0.4, by - 4 * s), (cx + w * 1.2, by + 8 * s)], fill="#222", width=max(3, int(8 * s)))
        d.rounded_rectangle((cx + w * 1.15, by, cx + w * 1.4, by + 16 * s), int(4 * s), fill="#bbb", outline=O, width=2)
    if scratched:
        for k in range(5):
            x0 = cx - w * 0.75 + k * 20 * s
            d.line([(x0, top + h * 0.5 + k * 7 * s), (x0 + 36 * s, top + h * 0.68 + k * 7 * s)], fill="#dfe6ea", width=max(2, int(3 * s)))


def pothole(d, cx, cy, s, t, w=320, water=True):
    """A deep pothole in the asphalt seen at a low angle: broken rim, dark inside, a puddle that glints."""
    rx, ry = w / 2 * s, w / 7 * s
    rnd = random.Random(int(cx))
    rim = []
    for k in range(28):
        a = k / 28 * 2 * math.pi
        f = 1 + 0.07 * math.sin(k * 1.7 + cx) + rnd.uniform(-0.03, 0.03)
        rim.append((cx + rx * f * math.cos(a), cy + ry * f * math.sin(a)))
    outer = [(cx + (x - cx) * 1.15, cy + (y - cy) * 1.25) for x, y in rim]
    d.polygon(outer, fill="#5a5552")
    d.polygon(rim, fill="#141414", outline="#2a2a2a")
    d.chord((cx - rx * 0.95, cy - ry * 0.9, cx + rx * 0.95, cy + ry * 0.9), 180, 360, fill="#262626")  # far wall
    if water:
        d.ellipse((cx - rx * 0.7, cy - ry * 0.1, cx + rx * 0.75, cy + ry * 0.75), fill=(60, 80, 100, 230))
        g = 0.5 + 0.5 * math.sin(t * 2)
        d.line([(cx - rx * 0.3, cy + ry * 0.3), (cx + rx * 0.2, cy + ry * 0.25)], fill=(210, 225, 240, int(120 + 100 * g)), width=max(2, int(4 * s)))
    for k in range(6):  # crumbs of asphalt
        a = rnd.uniform(0, 2 * math.pi)
        x, y = cx + rx * 1.3 * math.cos(a), cy + ry * 1.5 * math.sin(a)
        d.polygon([(x, y), (x + 10 * s, y + 3 * s), (x + 4 * s, y + 8 * s)], fill="#3a3a3a")


def anar(d, cx, by, s, t, state="idle"):
    """A flower-pot (anar) firework on the ground: clay-red paper cone with gold bands and a green fuse.
    state: idle | lit (golden fountain) | dud (fuse ember glowing, thin smoke: looks dead, is not) | burst (sudden
    tall eruption) | wet (soaked, a puddle around it)."""
    h, w = 120 * s, 60 * s
    if state == "wet":
        d.ellipse((cx - 130 * s, by - 18 * s, cx + 130 * s, by + 22 * s), fill=(80, 120, 150, 170))
    else:
        d.ellipse((cx - 70 * s, by - 10 * s, cx + 70 * s, by + 10 * s), fill=(0, 0, 0, 80))
    body = "#6e3a2a" if state == "wet" else "#c0392b"
    d.polygon([(cx - w, by), (cx + w, by), (cx + w * 0.32, by - h), (cx - w * 0.32, by - h)], fill=body, outline=O, width=max(2, int(4 * s)))
    for k in (0.25, 0.6):
        y = by - h * k
        hw = w - (w - w * 0.32) * k
        d.line([(cx - hw, y), (cx + hw, y)], fill="#e6c35c" if state != "wet" else "#8a7a4a", width=max(2, int(8 * s)))
    d.polygon([(cx - w * 0.85, by - 4 * s), (cx - w * 0.55, by - h * 0.9), (cx - w * 0.42, by - h * 0.9), (cx - w * 0.65, by - 4 * s)],
              fill=(255, 255, 255, 50))
    d.ellipse((cx - w * 0.34, by - h - 8 * s, cx + w * 0.34, by - h + 8 * s), fill="#3a2a20", outline=O, width=max(1, int(3 * s)))
    d.line([(cx, by - h), (cx + 6 * s, by - h - 26 * s)], fill="#2f8a3a", width=max(2, int(5 * s)))  # fuse stub
    top = (cx, by - h - 4 * s)
    if state == "dud":
        g = 0.6 + 0.4 * math.sin(t * 9)
        d.ellipse((cx - 22 * s, by - h - 30 * s, cx + 22 * s, by - h + 8 * s), fill=(255, 120, 40, int(60 * g)))
        d.ellipse((cx + 1 * s, by - h - 30 * s, cx + 11 * s, by - h - 20 * s), fill=(255, int(150 + 80 * g), 60, 255))
        for k in range(6):  # thin rising smoke
            ph = (t * 0.35 + k / 6) % 1.0
            x = cx + 6 * s + 26 * s * math.sin(ph * 7 + k)
            y = by - h - 30 * s - ph * 260 * s
            r = (8 + 26 * ph) * s
            d.ellipse((x - r, y - r, x + r, y + r), fill=(200, 200, 205, int(110 * (1 - ph))))
    elif state in ("lit", "burst"):
        tall = 620 if state == "burst" else 360
        _soft(d, cx - tall * 0.9 * s, by - tall * 1.05 * s, cx + tall * 0.9 * s, by + 40 * s, (255, 190, 70), 40)
        _soft(d, cx - tall * 0.5 * s, by - tall * 0.8 * s, cx + tall * 0.5 * s, by - h * 0.3, (255, 220, 120), 45)
        rnd = random.Random(1)
        for i in range(150 if state == "burst" else 100):
            sp, ph0, a0 = rnd.uniform(0.7, 1.0), rnd.random(), rnd.uniform(-0.55, 0.55)
            ph = (t * (1.6 if state == "burst" else 1.2) * sp + ph0) % 1.0
            vx, vy = math.sin(a0) * tall * 0.75, tall * 2.0
            x = top[0] + vx * ph * s
            y = top[1] - (vy * ph - 1.0 * tall * 1.6 * ph * ph) * s
            r = (5 - 3 * ph) * s
            col = (255, 250, 210) if ph < 0.35 else (255, 200, 80) if ph < 0.7 else (255, 130, 40)
            d.ellipse((x - r, y - r, x + r, y + r), fill=col + (int(255 * (1 - ph * 0.7)),))
            if i % 3 == 0:
                d.line([(x, y), (x - vx * 0.03 * s, y + 16 * s)], fill=col + (150,), width=max(1, int(2 * s)))
        d.polygon([(top[0] - 14 * s, top[1]), (top[0], top[1] - 90 * s), (top[0] + 14 * s, top[1])], fill=(255, 255, 230, 240))
    elif state == "wet":
        for k in range(4):
            x = cx - 40 * s + k * 26 * s
            d.ellipse((x - 4 * s, by - h * 0.5 + k * 9 * s, x + 4 * s, by - h * 0.5 + k * 9 * s + 10 * s), fill=(170, 210, 240, 220))


def agarbatti(d, cx, cy, s, t, ang=-30, length=260, lit=True):
    """A long incense stick held out at arm's length (cx, cy = the end in the hand), glowing tip and a smoke curl."""
    a = math.radians(ang)
    tx, ty = cx + math.cos(a) * length * s, cy + math.sin(a) * length * s
    d.line([(cx, cy), (tx, ty)], fill="#7a4a24", width=max(2, int(6 * s)))
    mx, my = cx + math.cos(a) * length * 0.35 * s, cy + math.sin(a) * length * 0.35 * s
    d.line([(mx, my), (tx, ty)], fill="#3a2a1a", width=max(3, int(9 * s)))
    if lit:
        g = 0.7 + 0.3 * math.sin(t * 8)
        d.ellipse((tx - 18 * s, ty - 18 * s, tx + 18 * s, ty + 18 * s), fill=(255, 120, 40, int(90 * g)))
        d.ellipse((tx - 6 * s, ty - 6 * s, tx + 6 * s, ty + 6 * s), fill=(255, int(170 + 60 * g), 80, 255))
        pts = [(tx + 14 * s * math.sin(t * 2 + k * 0.6), ty - k * 14 * s) for k in range(10)]
        d.line(pts, fill=(220, 220, 225, 120), width=max(1, int(3 * s)))


def cooler(d, cx, by, s, t, open=False, larvae=False, clean=False):
    """A big Indian desert cooler on its iron stand, seen from the front: cream body, louvres at the top, khus-pad
    grilles on the sides, the water tank at the bottom. open=True removes the tank cover to show the water inside;
    larvae=True fills it with wriggling mosquito larvae (clean=True shows it emptied, scrubbed and dry)."""
    W, H = 460 * s, 560 * s
    x0, x1 = cx - W / 2, cx + W / 2
    top = by - 80 * s - H
    body, shade = "#e7dcc0", "#bfb293"
    lw = max(3, int(5 * s))
    d.ellipse((cx - W * 0.62, by - 14 * s, cx + W * 0.62, by + 14 * s), fill=(0, 0, 0, 80))
    for lx in (x0 + 20 * s, x1 - 40 * s):  # stand legs
        d.rectangle((lx, by - 80 * s, lx + 20 * s, by), fill="#3a3a3a", outline=O, width=max(2, int(3 * s)))
    d.rectangle((x0 + 10 * s, by - 70 * s, x1 - 10 * s, by - 58 * s), fill="#4a4a4a", outline=O, width=max(2, int(3 * s)))
    d.polygon([(x1, top), (x1 + 70 * s, top - 40 * s), (x1 + 70 * s, by - 120 * s), (x1, by - 80 * s)], fill=shade, outline=O, width=lw)  # side
    for k in range(7):  # side khus grille
        y = top + 30 * s + k * 52 * s
        d.line([(x1 + 8 * s, y - 2 * s), (x1 + 62 * s, y - 34 * s)], fill="#8a7d5a", width=max(2, int(4 * s)))
    d.polygon([(x0, top), (x0 + 70 * s, top - 40 * s), (x1 + 70 * s, top - 40 * s), (x1, top)], fill=_mix(body, "#ffffff", 0.3), outline=O, width=lw)  # lid
    d.rounded_rectangle((x0, top, x1, by - 80 * s), int(14 * s), fill=body, outline=O, width=lw)
    d.line([(x0 + 18 * s, top + 16 * s), (x0 + 18 * s, by - 100 * s)], fill=(255, 255, 255, 120), width=max(2, int(6 * s)))
    # louvres
    lx0, lx1, ly0 = x0 + 40 * s, x1 - 40 * s, top + 40 * s
    d.rectangle((lx0, ly0, lx1, ly0 + 230 * s), fill="#2a2a2a", outline=O, width=lw)
    for k in range(9):
        y = ly0 + 12 * s + k * 24 * s
        d.polygon([(lx0 + 6 * s, y), (lx1 - 6 * s, y), (lx1 - 6 * s, y + 14 * s), (lx0 + 6 * s, y + 8 * s)], fill="#d8cfb6", outline="#6e6650")
    # knobs + brand
    d.text((cx, ly0 + 262 * s), "THANDA KING", font=_font("ariblk.ttf", max(8, int(24 * s))), fill="#1f5f8b", anchor="mm")
    for k, c in enumerate(("#2a2a2a", "#c0392b")):
        kx = cx - 40 * s + k * 80 * s
        d.ellipse((kx - 16 * s, ly0 + 286 * s, kx + 16 * s, ly0 + 318 * s), fill=c, outline=O, width=max(2, int(3 * s)))
    # tank band
    ty0, ty1 = by - 80 * s - 160 * s, by - 90 * s
    if not open:
        d.rectangle((x0 + 10 * s, ty0, x1 - 10 * s, ty1), fill=shade, outline=O, width=lw)
        d.text((cx, (ty0 + ty1) / 2), "PAANI", font=_font("ariblk.ttf", max(8, int(22 * s))), fill="#6e6650", anchor="mm")
    else:
        d.rectangle((x0 + 10 * s, ty0, x1 - 10 * s, ty1), fill="#5a5040", outline=O, width=lw)
        if clean:
            d.rectangle((x0 + 22 * s, ty0 + 14 * s, x1 - 22 * s, ty1 - 10 * s), fill="#cfc6ae")
            for k in range(5):
                d.arc((x0 + (40 + k * 70) * s, ty0 + 30 * s, x0 + (110 + k * 70) * s, ty1), 200, 340, fill=(255, 255, 255, 150), width=max(2, int(4 * s)))
        else:
            wl = ty0 + 30 * s
            d.rectangle((x0 + 22 * s, wl, x1 - 22 * s, ty1 - 10 * s), fill="#6f8a6a" if larvae else "#6a8fa8")
            pts = [(x0 + 22 * s + k * 20 * s, wl + 3 * s * math.sin(t * 3 + k)) for k in range(int((W - 44 * s) / (20 * s)) + 1)]
            d.line(pts, fill=(220, 235, 240, 200), width=max(2, int(3 * s)))
            d.line([(x0 + 22 * s, ty0 + 52 * s), (x1 - 22 * s, ty0 + 52 * s)], fill=(60, 70, 50, 120), width=max(2, int(5 * s)))  # dirty ring
            if larvae:
                rnd = random.Random(4)
                for i in range(26):
                    lx = rnd.uniform(x0 + 40 * s, x1 - 40 * s)
                    ly = rnd.uniform(wl + 8 * s, ty1 - 20 * s)
                    ph = t * 6 + i
                    ly += 6 * s * math.sin(ph * 0.5)
                    wig = 6 * s * math.sin(ph)
                    d.line([(lx, ly), (lx + wig, ly + 8 * s), (lx - wig * 0.6, ly + 16 * s)], fill="#1c1c14", width=max(2, int(3 * s)))
                    d.ellipse((lx - 3.5 * s, ly - 4 * s, lx + 3.5 * s, ly + 3 * s), fill="#1c1c14")
        # pump
        d.rectangle((x1 - 90 * s, ty0 + 40 * s, x1 - 50 * s, ty1 - 14 * s), fill="#2a2a2a", outline=O, width=max(2, int(3 * s)))
        d.line([(x1 - 70 * s, ty0 + 40 * s), (x1 - 70 * s, ty0 - 20 * s)], fill="#1f8b4c", width=max(2, int(6 * s)))


def mosquito(d, cx, cy, s, t, n=5, spread=220, seed=2):
    """A few Aedes mosquitoes (black with white stripes) buzzing around cx, cy."""
    rnd = random.Random(seed)
    for i in range(n):
        ox, oy = rnd.uniform(-spread, spread), rnd.uniform(-spread * 0.5, spread * 0.5)
        ph = rnd.uniform(0, 6)
        x = cx + ox * s + 40 * s * math.sin(t * 2.3 + ph)
        y = cy + oy * s + 26 * s * math.sin(t * 3.1 + ph * 1.7)
        k = s * 1.4
        flap = abs(math.sin(t * 40 + ph))
        d.ellipse((x - 22 * k, y - 18 * k * flap - 4 * k, x + 2 * k, y - 2 * k), fill=(220, 230, 240, 150), outline=(80, 80, 90, 160))
        d.ellipse((x - 2 * k, y - 18 * k * flap - 4 * k, x + 22 * k, y - 2 * k), fill=(220, 230, 240, 150), outline=(80, 80, 90, 160))
        for j in range(3):  # striped legs
            lx = x - 8 * k + j * 8 * k
            d.line([(lx, y + 2 * k), (lx - 10 * k + j * 10 * k, y + 22 * k)], fill="#111", width=max(1, int(2 * k)))
            d.ellipse((lx - 6 * k + j * 6 * k - 1.5 * k, y + 12 * k - 1.5 * k, lx - 6 * k + j * 6 * k + 1.5 * k, y + 12 * k + 1.5 * k), fill="white")
        d.ellipse((x - 14 * k, y - 4 * k, x + 10 * k, y + 5 * k), fill="#141414")
        for j in range(3):
            bx = x - 10 * k + j * 7 * k
            d.line([(bx, y - 3 * k), (bx, y + 4 * k)], fill="white", width=max(1, int(1.6 * k)))
        d.ellipse((x + 8 * k, y - 5 * k, x + 16 * k, y + 3 * k), fill="#141414")
        d.line([(x + 16 * k, y), (x + 28 * k, y + 6 * k)], fill="#141414", width=max(1, int(2 * k)))


def phone(d, cx, cy, s, t, mode="call", name="", sub="", lines=(), label="INCOMING CALL"):
    """A smartphone held up to camera showing one screen.
    mode: call (incoming/ongoing call: name, sub = number/timer) | install (an app page with INSTALL) |
    allow (a permission box: allow full control?) | code (a 9-digit access code to read out) | remote (screen being
    controlled: red border, a cursor moving over a banking app) | sms (message list; lines = [(sender, text), ...]) |
    blocked (number blocked + reported) | report (a fraud-report helpline screen)."""
    F = _font
    w, h = 470 * s, 880 * s
    d.rounded_rectangle((cx - w / 2 + 10 * s, cy - h / 2 + 14 * s, cx + w / 2 + 10 * s, cy + h / 2 + 14 * s), int(50 * s), fill=(0, 0, 0, 90))
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(50 * s), fill="#0d0d10", outline="#3a3a40", width=max(3, int(8 * s)))
    x0, y0, x1, y1 = cx - w / 2 + 18 * s, cy - h / 2 + 60 * s, cx + w / 2 - 18 * s, cy + h / 2 - 50 * s
    d.rounded_rectangle((cx - 50 * s, cy - h / 2 + 18 * s, cx + 50 * s, cy - h / 2 + 38 * s), int(10 * s), fill="#000")
    mid = (x0 + x1) / 2
    big, med, sm = int(54 * s), int(34 * s), int(26 * s)
    if mode == "call":
        d.rectangle((x0, y0, x1, y1), fill="#1b2638")
        d.text((mid, y0 + 70 * s), label, font=F("ariblk.ttf", sm), fill="#9fb3cc", anchor="mm")
        d.ellipse((mid - 90 * s, y0 + 120 * s, mid + 90 * s, y0 + 300 * s), fill="#3a4c66", outline="#9fb3cc", width=max(2, int(4 * s)))
        d.ellipse((mid - 34 * s, y0 + 150 * s, mid + 34 * s, y0 + 218 * s), fill="#9fb3cc")
        d.chord((mid - 64 * s, y0 + 220 * s, mid + 64 * s, y0 + 330 * s), 180, 360, fill="#9fb3cc")
        for i, ln in enumerate((name or "UNKNOWN").split("\n")):
            d.text((mid, y0 + 360 * s + i * 50 * s), ln, font=F("ariblk.ttf", int(40 * s)), fill="white", anchor="mm")
        d.text((mid, y0 + 470 * s), sub, font=F("ariblk.ttf", sm), fill="#ffcf6a", anchor="mm")
        pulse = 1 + 0.08 * math.sin(t * 6)
        for bx, col in ((mid - 110 * s, "#e74c3c"), (mid + 110 * s, "#2ecc71")):
            r = 46 * s * pulse
            d.ellipse((bx - r, y1 - 130 * s - r, bx + r, y1 - 130 * s + r), fill=col, outline=O, width=max(2, int(3 * s)))
            d.arc((bx - 22 * s, y1 - 150 * s, bx + 22 * s, y1 - 110 * s), 200, 340, fill="white", width=max(3, int(8 * s)))
    elif mode == "install":
        d.rectangle((x0, y0, x1, y1), fill="#f4f6f8")
        d.rounded_rectangle((x0 + 30 * s, y0 + 50 * s, x0 + 170 * s, y0 + 190 * s), int(28 * s), fill="#e74c3c", outline=O, width=max(2, int(3 * s)))
        d.polygon([(x0 + 70 * s, y0 + 90 * s), (x0 + 140 * s, y0 + 120 * s), (x0 + 70 * s, y0 + 150 * s)], fill="white")
        d.text((x0 + 190 * s, y0 + 95 * s), name or "QUICK SUPPORT", font=F("ariblk.ttf", int(30 * s)), fill="#111", anchor="lm")
        d.text((x0 + 190 * s, y0 + 140 * s), sub or "Remote Control", font=F("ariblk.ttf", int(22 * s)), fill="#555", anchor="lm")
        d.rounded_rectangle((x0 + 30 * s, y0 + 240 * s, x1 - 30 * s, y0 + 320 * s), int(20 * s), fill="#1f8b4c")
        d.text((mid, y0 + 280 * s), "INSTALL", font=F("ariblk.ttf", med), fill="white", anchor="mm")
        for i, ln in enumerate(lines or ("Control this phone", "from anywhere", "Screen share · Full access")):
            d.text((x0 + 36 * s, y0 + 390 * s + i * 50 * s), "• " + ln, font=F("ariblk.ttf", sm), fill="#333", anchor="lm")
        d.rounded_rectangle((x0 + 20 * s, y1 - 170 * s, x1 - 20 * s, y1 - 40 * s), int(16 * s), fill="#fdecea", outline="#e74c3c", width=max(2, int(3 * s)))
        d.text((mid, y1 - 125 * s), "Is app se doosra aadmi", font=F("ariblk.ttf", int(22 * s)), fill="#c0392b", anchor="mm")
        d.text((mid, y1 - 85 * s), "aapka phone chala sakta hai", font=F("ariblk.ttf", int(22 * s)), fill="#c0392b", anchor="mm")
    elif mode == "allow":
        d.rectangle((x0, y0, x1, y1), fill="#3a3f47")
        d.rounded_rectangle((x0 + 20 * s, y0 + 180 * s, x1 - 20 * s, y0 + 560 * s), int(20 * s), fill="#fbfbfb", outline=O, width=max(2, int(3 * s)))
        d.text((mid, y0 + 240 * s), "ALLOW", font=F("ariblk.ttf", int(40 * s)), fill="#111", anchor="mm")
        for i, ln in enumerate(lines or ("FULL CONTROL", "of this phone?", "See screen · Tap · Type")):
            d.text((mid, y0 + 300 * s + i * 46 * s), ln, font=F("ariblk.ttf", int(28 * s) if i else med), fill="#c0392b" if i == 0 else "#333", anchor="mm")
        for k, (lab, col) in enumerate((("DENY", "#7f8c8d"), ("ALLOW", "#2f7cf6"))):
            bx0 = x0 + 40 * s + k * (x1 - x0 - 80 * s) / 2
            d.rounded_rectangle((bx0 + 6 * s, y0 + 470 * s, bx0 + (x1 - x0 - 80 * s) / 2 - 6 * s, y0 + 535 * s), int(14 * s), fill=col)
            d.text((bx0 + (x1 - x0 - 80 * s) / 4, y0 + 502 * s), lab, font=F("ariblk.ttf", int(28 * s)), fill="white", anchor="mm")
    elif mode == "code":
        d.rectangle((x0, y0, x1, y1), fill="#f4f6f8")
        d.rectangle((x0, y0, x1, y0 + 110 * s), fill="#e74c3c")
        d.text((mid, y0 + 55 * s), name or "QUICK SUPPORT", font=F("ariblk.ttf", int(30 * s)), fill="white", anchor="mm")
        d.text((mid, y0 + 200 * s), "YOUR ID", font=F("ariblk.ttf", sm), fill="#555", anchor="mm")
        d.text((mid, y0 + 270 * s), sub or "482 913 507", font=F("ariblk.ttf", int(48 * s)), fill="#111", anchor="mm")
        d.text((mid, y0 + 360 * s), "Share this ID to let", font=F("ariblk.ttf", int(24 * s)), fill="#333", anchor="mm")
        d.text((mid, y0 + 400 * s), "someone CONTROL", font=F("ariblk.ttf", int(24 * s)), fill="#c0392b", anchor="mm")
        d.text((mid, y0 + 440 * s), "your phone", font=F("ariblk.ttf", int(24 * s)), fill="#333", anchor="mm")
        g = int(t * 2) % 2
        d.rounded_rectangle((x0 + 50 * s, y1 - 160 * s, x1 - 50 * s, y1 - 80 * s), int(18 * s), fill="#2f7cf6" if g else "#1c4fa8")
        d.text((mid, y1 - 120 * s), "WAITING...", font=F("ariblk.ttf", int(28 * s)), fill="white", anchor="mm")
    elif mode == "remote":
        d.rectangle((x0, y0, x1, y1), fill="#eef1f5")
        d.rectangle((x0, y0, x1, y0 + 100 * s), fill="#1f5f8b")
        d.text((mid, y0 + 50 * s), "MY BANK", font=F("ariblk.ttf", int(34 * s)), fill="white", anchor="mm")
        labels = ("SEND", "UPI", "BALANCE", "CARDS", "LOAN", "PIN")
        for i, lab in enumerate(labels):
            gx = x0 + 40 * s + (i % 2) * (x1 - x0 - 80 * s) / 2
            gy = y0 + 140 * s + (i // 2) * 150 * s
            d.rounded_rectangle((gx + 8 * s, gy, gx + (x1 - x0 - 80 * s) / 2 - 8 * s, gy + 120 * s), int(16 * s), fill="white", outline="#9fb3cc", width=max(2, int(3 * s)))
            d.text((gx + (x1 - x0 - 80 * s) / 4, gy + 60 * s), lab, font=F("ariblk.ttf", int(26 * s)), fill="#1f5f8b", anchor="mm")
        blink = int(t * 3) % 2 == 0
        d.rectangle((x0, y0, x1, y1), outline="#e74c3c" if blink else "#a52a1f", width=max(4, int(12 * s)))
        d.rounded_rectangle((x0 + 20 * s, y1 - 120 * s, x1 - 20 * s, y1 - 40 * s), int(14 * s), fill="#e74c3c")
        d.text((mid, y1 - 80 * s), "SCREEN CONTROLLED", font=F("ariblk.ttf", int(26 * s)), fill="white", anchor="mm")
        ph = (t * 0.4) % 1.0  # cursor drifting by itself towards SEND
        px = x1 - 60 * s - (x1 - x0 - 160 * s) * ph
        py = y1 - 200 * s - (y1 - y0 - 400 * s) * ph
        d.polygon([(px, py), (px + 34 * s, py + 30 * s), (px + 16 * s, py + 32 * s), (px + 24 * s, py + 54 * s), (px + 14 * s, py + 58 * s),
                   (px + 6 * s, py + 36 * s), (px - 6 * s, py + 46 * s)], fill="white", outline=O, width=max(2, int(3 * s)))
    elif mode == "sms":
        d.rectangle((x0, y0, x1, y1), fill="#f4f6f8")
        d.rectangle((x0, y0, x1, y0 + 90 * s), fill="#2a2f36")
        d.text((mid, y0 + 45 * s), name or "MESSAGES", font=F("ariblk.ttf", int(30 * s)), fill="white", anchor="mm")
        yy = y0 + 120 * s
        for snd, txt in (lines or (("AD-KYCUPD", "KYC expires TONIGHT. Update: bit.ly/kyc-upd8"),)):
            red = any(k in txt.upper() for k in ("DEBITED", "TONIGHT", "BLOCK", "OTP"))
            import textwrap
            rows = textwrap.wrap(txt, 21)[:4]
            hh = (60 + 36 * len(rows)) * s
            d.rounded_rectangle((x0 + 20 * s, yy, x1 - 20 * s, yy + hh), int(18 * s), fill="#fdecea" if red else "white", outline="#c0392b" if red else "#9fb3cc", width=max(2, int(3 * s)))
            d.text((x0 + 40 * s, yy + 30 * s), snd, font=F("ariblk.ttf", int(24 * s)), fill="#c0392b" if red else "#1f5f8b", anchor="lm")
            for j, r in enumerate(rows):
                d.text((x0 + 40 * s, yy + 70 * s + j * 36 * s), r, font=F("ariblk.ttf", int(22 * s)), fill="#222", anchor="lm")
            yy += hh + 24 * s
    elif mode == "blocked":
        d.rectangle((x0, y0, x1, y1), fill="#f4f6f8")
        d.ellipse((mid - 110 * s, y0 + 120 * s, mid + 110 * s, y0 + 340 * s), outline="#e74c3c", width=max(4, int(16 * s)))
        d.line([(mid - 76 * s, y0 + 306 * s), (mid + 76 * s, y0 + 154 * s)], fill="#e74c3c", width=max(4, int(16 * s)))
        d.text((mid, y0 + 410 * s), name or "NUMBER BLOCKED", font=F("ariblk.ttf", int(34 * s)), fill="#111", anchor="mm")
        d.text((mid, y0 + 470 * s), sub or "+ REPORTED", font=F("ariblk.ttf", int(28 * s)), fill="#1f8b4c", anchor="mm")
    elif mode == "report":
        d.rectangle((x0, y0, x1, y1), fill="#f4f6f8")
        d.rectangle((x0, y0, x1, y0 + 110 * s), fill="#1f3a5f")
        d.text((mid, y0 + 55 * s), name or "REPORT FRAUD", font=F("ariblk.ttf", int(32 * s)), fill="white", anchor="mm")
        for i, ln in enumerate(lines or ("PAISE KATE? CALL 1930", "cybercrime.gov.in", "FRAUD CALL / SMS?", "Sanchar Saathi: CHAKSHU")):
            d.rounded_rectangle((x0 + 20 * s, y0 + 150 * s + i * 120 * s, x1 - 20 * s, y0 + 250 * s + i * 120 * s), int(16 * s), fill="white", outline="#9fb3cc", width=max(2, int(3 * s)))
            d.text((mid, y0 + 200 * s + i * 120 * s), ln, font=F("ariblk.ttf", int(25 * s)), fill="#1f3a5f", anchor="mm")
    d.rounded_rectangle((cx - 70 * s, cy + h / 2 - 30 * s, cx + 70 * s, cy + h / 2 - 22 * s), int(4 * s), fill="#888")


def remote(d, cx, cy, s, t, open=True, cell=True, taped=False):
    """A slim TV remote lying on a table (top view, horizontal), its round coin-cell compartment at the right end;
    open=True shows the empty slot, cell=True puts the shiny coin cell beside it, taped=True straps the cover shut."""
    L_, W_ = 520 * s, 120 * s
    x0, x1, y0, y1 = cx - L_ / 2, cx + L_ / 2, cy - W_ / 2, cy + W_ / 2
    d.rounded_rectangle((x0 + 10 * s, y0 + 14 * s, x1 + 10 * s, y1 + 14 * s), int(50 * s), fill=(0, 0, 0, 80))
    d.rounded_rectangle((x0, y0, x1, y1), int(50 * s), fill="#2a2d33", outline=O, width=max(3, int(5 * s)))
    d.line([(x0 + 50 * s, y0 + 16 * s), (x1 - 60 * s, y0 + 16 * s)], fill=(255, 255, 255, 60), width=max(2, int(5 * s)))
    d.ellipse((x0 + 40 * s, cy - 22 * s, x0 + 84 * s, cy + 22 * s), fill="#e74c3c", outline=O, width=max(2, int(3 * s)))  # power
    for i in range(3):
        for j in range(2):
            bx, by_ = x0 + 140 * s + i * 60 * s, cy - 28 * s + j * 56 * s
            d.rounded_rectangle((bx - 20 * s, by_ - 16 * s, bx + 20 * s, by_ + 16 * s), int(8 * s), fill="#4a4f58", outline=O, width=max(1, int(2 * s)))
    d.ellipse((x0 + 330 * s - 42 * s, cy - 42 * s, x0 + 330 * s + 42 * s, cy + 42 * s), fill="#4a4f58", outline=O, width=max(2, int(3 * s)))
    d.ellipse((x0 + 330 * s - 16 * s, cy - 16 * s, x0 + 330 * s + 16 * s, cy + 16 * s), fill="#6a707a", outline=O, width=max(1, int(2 * s)))
    hx = x1 - 70 * s
    if open:
        d.ellipse((hx - 40 * s, cy - 40 * s, hx + 40 * s, cy + 40 * s), fill="#0f0f12", outline="#6a707a", width=max(2, int(4 * s)))
        d.line([(hx - 18 * s, cy - 18 * s), (hx + 18 * s, cy + 18 * s)], fill="#c9a24a", width=max(2, int(5 * s)))  # contact spring
        d.ellipse((hx + 50 * s, cy + 40 * s, hx + 120 * s, cy + 110 * s), fill="#2a2d33", outline=O, width=max(2, int(4 * s)))  # loose cover
        d.line([(hx + 64 * s, cy + 75 * s), (hx + 106 * s, cy + 75 * s)], fill="#6a707a", width=max(2, int(5 * s)))
    else:
        d.ellipse((hx - 40 * s, cy - 40 * s, hx + 40 * s, cy + 40 * s), fill="#33373e", outline=O, width=max(2, int(4 * s)))
        d.line([(hx - 20 * s, cy), (hx + 20 * s, cy)], fill="#6a707a", width=max(2, int(6 * s)))
    if taped:
        for k in (-1, 1):
            d.polygon([(hx - 70 * s + k * 10 * s, y0 - 24 * s), (hx - 20 * s + k * 10 * s, y0 - 24 * s), (hx + 40 * s + k * 10 * s, y1 + 24 * s), (hx - 10 * s + k * 10 * s, y1 + 24 * s)],
                      fill=(240, 220, 160, 210), outline=(150, 130, 80, 220))
    if cell:
        coin_cell(d, x1 + 120 * s, cy - 30 * s, s * 0.9, t)


def coin_cell(d, cx, cy, s, t, label="3V"):
    """A shiny lithium coin cell (button battery) seen from above, with a sparkle."""
    r = 52 * s
    d.ellipse((cx - r + 6 * s, cy - r + 10 * s, cx + r + 6 * s, cy + r + 10 * s), fill=(0, 0, 0, 90))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill="#b9c0c8", outline=O, width=max(2, int(4 * s)))
    d.ellipse((cx - r * 0.82, cy - r * 0.82, cx + r * 0.82, cy + r * 0.82), fill="#dfe4ea", outline="#8a9099", width=max(1, int(2 * s)))
    d.chord((cx - r * 0.8, cy - r * 0.8, cx + r * 0.8, cy + r * 0.8), 200, 290, fill="#f6f8fa")
    d.text((cx, cy - 6 * s), "+", font=_font("ariblk.ttf", max(8, int(30 * s))), fill="#555", anchor="mm")
    d.text((cx, cy + 22 * s), label, font=_font("ariblk.ttf", max(6, int(16 * s))), fill="#555", anchor="mm")
    g = 0.5 + 0.5 * math.sin(t * 5)
    sx_, sy_ = cx + r * 0.45, cy - r * 0.5
    d.line([(sx_ - 14 * s * g, sy_), (sx_ + 14 * s * g, sy_)], fill=(255, 255, 255, 230), width=max(1, int(3 * s)))
    d.line([(sx_, sy_ - 14 * s * g), (sx_, sy_ + 14 * s * g)], fill=(255, 255, 255, 230), width=max(1, int(3 * s)))


def cell_pack(d, cx, cy, s, t, locked=False):
    """A blister card of spare coin cells; locked=True puts it inside a small steel box with a padlock."""
    if locked:
        d.rounded_rectangle((cx - 170 * s, cy - 110 * s, cx + 170 * s, cy + 110 * s), int(14 * s), fill="#9aa0a6", outline=O, width=max(3, int(5 * s)))
        d.rectangle((cx - 170 * s, cy - 110 * s, cx + 170 * s, cy - 70 * s), fill="#80868c", outline=O, width=max(2, int(4 * s)))
        d.arc((cx - 34 * s, cy - 40 * s, cx + 34 * s, cy + 30 * s), 180, 360, fill="#555", width=max(3, int(10 * s)))
        d.rounded_rectangle((cx - 44 * s, cy - 6 * s, cx + 44 * s, cy + 66 * s), int(8 * s), fill="#e0b020", outline=O, width=max(2, int(4 * s)))
        d.ellipse((cx - 8 * s, cy + 16 * s, cx + 8 * s, cy + 32 * s), fill="#3a2a00")
        return
    d.rounded_rectangle((cx - 150 * s, cy - 90 * s, cx + 150 * s, cy + 90 * s), int(10 * s), fill="#f2c230", outline=O, width=max(2, int(4 * s)))
    d.text((cx, cy - 60 * s), "CR2032 · 5 PCS", font=_font("ariblk.ttf", max(6, int(20 * s))), fill="#111", anchor="mm")
    for k in range(5):
        x = cx - 110 * s + k * 55 * s
        d.ellipse((x - 24 * s, cy - 24 * s, x + 24 * s, cy + 24 * s), fill=(220, 230, 240, 160), outline="#777", width=max(1, int(2 * s)))
        d.ellipse((x - 18 * s, cy - 18 * s, x + 18 * s, cy + 18 * s), fill="#c9d0d8", outline="#8a9099", width=max(1, int(2 * s)))
    d.text((cx, cy + 62 * s), "BACHCHON SE DOOR", font=_font("ariblk.ttf", max(6, int(18 * s))), fill="#c0392b", anchor="mm")


def xray(d, cx, cy, s, t):
    """An X-ray viewing box on the wall: a small child's neck and chest film with a round coin cell lodged in the food
    pipe, showing the battery's tell-tale double ring (halo)."""
    W, H = 420 * s, 520 * s
    d.rounded_rectangle((cx - W / 2 - 20 * s, cy - H / 2 - 20 * s, cx + W / 2 + 20 * s, cy + H / 2 + 40 * s), int(14 * s), fill="#d9dde2", outline=O, width=max(3, int(5 * s)))
    d.rectangle((cx - W / 2, cy - H / 2, cx + W / 2, cy + H / 2), fill="#e8f2ff")
    d.rectangle((cx - W / 2 + 14 * s, cy - H / 2 + 14 * s, cx + W / 2 - 14 * s, cy + H / 2 - 14 * s), fill="#1a1d24")
    # soft tissue outline: neck + shoulders + chest
    d.polygon([(cx - 50 * s, cy - H / 2 + 14 * s), (cx + 50 * s, cy - H / 2 + 14 * s), (cx + 56 * s, cy - 120 * s), (cx + 180 * s, cy - 70 * s),
               (cx + 190 * s, cy + H / 2 - 14 * s), (cx - 190 * s, cy + H / 2 - 14 * s), (cx - 180 * s, cy - 70 * s), (cx - 56 * s, cy - 120 * s)],
              fill=(70, 80, 95, 255))
    d.ellipse((cx - 150 * s, cy - 40 * s, cx - 20 * s, cy + 200 * s), fill=(30, 34, 44, 255))  # lungs
    d.ellipse((cx + 20 * s, cy - 40 * s, cx + 150 * s, cy + 200 * s), fill=(30, 34, 44, 255))
    for k in range(6):  # ribs
        y = cy - 30 * s + k * 38 * s
        d.arc((cx - 170 * s, y - 20 * s, cx - 10 * s, y + 40 * s), 200, 330, fill=(190, 200, 210, 220), width=max(2, int(6 * s)))
        d.arc((cx + 10 * s, y - 20 * s, cx + 170 * s, y + 40 * s), 210, 340, fill=(190, 200, 210, 220), width=max(2, int(6 * s)))
    for k in range(11):  # spine
        y = cy - H / 2 + 24 * s + k * 44 * s
        d.rounded_rectangle((cx - 16 * s, y, cx + 16 * s, y + 34 * s), int(6 * s), fill=(200, 210, 220, 230))
    d.line([(cx - 160 * s, cy - 92 * s), (cx - 30 * s, cy - 70 * s)], fill=(210, 220, 228, 230), width=max(3, int(9 * s)))  # collar bones
    d.line([(cx + 160 * s, cy - 92 * s), (cx + 30 * s, cy - 70 * s)], fill=(210, 220, 228, 230), width=max(3, int(9 * s)))
    # the coin cell: bright disc with a double ring
    bx, by_ = cx, cy - 104 * s
    d.ellipse((bx - 40 * s, by_ - 40 * s, bx + 40 * s, by_ + 40 * s), fill=(250, 252, 255, 255))
    d.ellipse((bx - 28 * s, by_ - 28 * s, bx + 28 * s, by_ + 28 * s), outline=(150, 160, 170, 255), width=max(2, int(5 * s)))
    g = 0.5 + 0.5 * math.sin(t * 4)
    d.ellipse((bx - 70 * s, by_ - 70 * s, bx + 70 * s, by_ + 70 * s), outline=(255, 70, 60, int(140 + 110 * g)), width=max(3, int(7 * s)))
    d.text((cx, cy + H / 2 + 18 * s), "X-RAY · GALA / CHHAATI", font=_font("ariblk.ttf", max(6, int(18 * s))), fill="#333", anchor="mm")


def register(L):
    L._BG["b-diwali-gali"] = bg_diwali_gali
    L._BG["b-diwali-subah"] = lambda: bg_diwali_gali(True)
    L._BG["b-bank"] = bg_bank
    L.LPROPS.update({"b-bike": bike, "b-helmet": helmet, "b-pothole": pothole, "b-anar": anar, "b-agarbatti": agarbatti,
                     "b-cooler": cooler, "b-mosquito": mosquito, "b-phone": phone, "b-remote": remote, "b-coincell": coin_cell,
                     "b-cellpack": cell_pack, "b-xray": xray})
