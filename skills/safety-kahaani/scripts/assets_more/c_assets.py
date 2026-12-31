"""Batch c assets (RK-47..51): a utility corner with a cracked switchboard, a railway level crossing, a flooded lane,
and the props those stories need (DB box with MCBs, sparks, doormat, tea table with a tablecloth, kitchen sink with a
running tap, ice + butter bowl, cling film, scooter / motorcycle, a fluttering dupatta, a train, flood water, an open
manhole and a warning stick). Every name starts with "c-"."""
import math
import random

from PIL import Image, ImageDraw

O = "#111"
L = None  # the longform module, set by register()
LW, LH = 1920, 1080


def F(n):
    return L.E.F("ariblk.ttf", max(6, int(n)))


def _lerp(c1, c2, k):
    a = Image.new("RGB", (1, 1), c1).getpixel((0, 0))
    b = Image.new("RGB", (1, 1), c2).getpixel((0, 0))
    return "#%02x%02x%02x" % tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def _grad(d, y0, y1, top, bottom, x0=0, x1=LW):
    for y in range(int(y0), int(y1)):
        d.line([(x0, y), (x1, y)], fill=_lerp(top, bottom, (y - y0) / max(1, y1 - y0)))


def _rot(pts, ang, ox, oy):
    ca, sa = math.cos(ang), math.sin(ang)
    return [(ox + (x - ox) * ca - (y - oy) * sa, oy + (x - ox) * sa + (y - oy) * ca) for x, y in pts]


# =========================================================================== backgrounds
def bg_utility(night=False):
    """Utility corner of a flat: damp-stained wall over a tiled dado, a grilled window, a clothes line, a top-load washing
    machine whose cord runs to an old CRACKED switchboard (scorch mark, chipped corner with bare wire), a puddle on the
    floor below it, the grey DB box (MAIN / MCB) by the door."""
    N = (lambda a, b: b if night else a)
    im = Image.new("RGB", (LW, LH), N("#c9d4b8", "#48523f"))
    d = ImageDraw.Draw(im)
    wall_y = 770
    d.rectangle((0, 0, LW, 520), fill=N("#c9d4b8", "#48523f"))
    for r, y in enumerate(range(520, wall_y, 50)):  # dado tiles, offset rows
        off = 50 if r % 2 else 0
        for x in range(-100, LW, 100):
            d.rectangle((x + off, y, x + off + 98, y + 48), fill=N("#e6e2d4", "#5d5b52"), outline=N("#c3bda9", "#47463f"), width=2)
    d.rectangle((0, 514, LW, 524), fill=N("#a9a28b", "#3c3a33"), outline=O, width=2)  # dado cap
    rnd = random.Random(47)
    pts = []  # damp patch spreading from the ceiling down to the board
    for k in range(22):
        a = k / 22 * 2 * math.pi
        r = rnd.uniform(0.75, 1.0)
        pts.append((1125 + math.cos(a) * 190 * r, 190 + math.sin(a) * 170 * r))
    d.polygon(pts, fill=N("#b5c0a2", "#414a38"))
    pts2 = [(x * 0.7 + 1125 * 0.3, y * 0.7 + 190 * 0.3) for x, y in pts]
    d.polygon(pts2, fill=N("#a9b394", "#3b4333"))
    for k in range(5):  # drip streaks
        x = 1040 + k * 40
        d.line([(x, 300), (x + 4, 330 + rnd.randint(0, 50))], fill=N("#9da88a", "#363e2f"), width=6)
    # floor: grey mosaic with perspective joints
    d.rectangle((0, wall_y, LW, LH), fill=N("#9a958a", "#3d3b37"))
    for _ in range(1600):
        x, y = rnd.randrange(LW), rnd.randrange(wall_y, LH)
        c = rnd.choice(N(["#8b867b", "#aaa598", "#b8b2a4", "#7f7a70"], ["#35332f", "#46443f", "#2f2d2a", "#4c4a44"]))
        d.rectangle((x, y, x + 5, y + 4), fill=c)
    for x in range(-1200, LW + 1400, 160):
        d.line([(960 + (x - 960) * 0.55, wall_y), (x, LH)], fill=N("#86817a", "#302e2b"), width=3)
    for k, y in enumerate((800, 840, 895, 965, 1050)):
        d.line([(0, y), (LW, y)], fill=N("#86817a", "#302e2b"), width=3)
    # window with an Indian grill
    wx0, wy0, wx1, wy1 = 110, 150, 500, 500
    if night:
        _grad(d, wy0, wy1, "#0d1330", "#1d2a55", wx0, wx1)
    else:
        _grad(d, wy0, wy1, "#8fc7ec", "#dcefff", wx0, wx1)
        d.rectangle((wx0 + 30, 330, wx0 + 140, wy1), fill="#d9cdb2")
        d.rectangle((wx0 + 180, 280, wx0 + 300, wy1), fill="#c4b59a")
    d.rectangle((wx0, wy0, wx1, wy1), outline="#3b2a1a", width=16)
    for gx in range(wx0 + 45, wx1, 45):
        d.line([(gx, wy0), (gx, wy1)], fill="#2b2f36", width=5)
    for gy in (wy0 + 120, wy0 + 235):
        d.line([(wx0, gy), (wx1, gy)], fill="#2b2f36", width=5)
        for gx in range(wx0 + 22, wx1, 45):
            d.ellipse((gx - 12, gy - 12, gx + 12, gy + 12), outline="#2b2f36", width=4)
    # tube light
    d.rounded_rectangle((1300, 80, 1640, 108), 8, fill="#f4f4f4" if not night else "#fff7d6", outline=O, width=4)
    d.rectangle((1310, 108, 1630, 118), fill="#777", outline=O, width=2)
    # door
    d.rectangle((1530, 180, 1810, wall_y), fill="#5a3a22", outline=O, width=6)
    d.rectangle((1552, 200, 1788, wall_y), fill="#7a4a2a", outline=O, width=4)
    for py0, py1 in ((230, 450), (490, 740)):
        d.rectangle((1585, py0, 1755, py1), outline="#5a3a22", width=6)
        d.line([(1590, py0 + 6), (1750, py0 + 6)], fill="#946039", width=3)
    d.ellipse((1585, 470, 1611, 496), fill="#d8b04a", outline=O, width=3)
    # DB box (MAIN / MCB)
    d.rectangle((1318, 236, 1466, 416), fill="#6f777d")  # shadow
    d.rectangle((1310, 226, 1456, 406), fill=N("#a7afb5", "#596066"), outline=O, width=5)
    d.rectangle((1324, 240, 1442, 392), outline=N("#8d959b", "#4a5055"), width=3)
    d.rectangle((1330, 252, 1436, 280), fill="#f4f4f4", outline=O, width=2)
    d.text((1383, 266), "MAIN/MCB", font=F(15), fill="#222", anchor="mm")
    d.polygon([(1383, 300), (1413, 352), (1353, 352)], fill="#f2c230", outline=O)
    d.polygon([(1386, 312), (1374, 333), (1384, 333), (1378, 346), (1394, 326), (1384, 326)], fill=O)
    d.rectangle((1448, 300, 1458, 330), fill="#444", outline=O, width=2)  # latch
    d.line([(1383, 226), (1383, 0)], fill="#d9d9d9", width=14)  # conduit
    # clothes line with washing
    line = [(40, 120), (450, 150), (900, 132)]
    d.line(line, fill="#555", width=4)
    for (gx, colour, kind) in ((150, "#d24b4b", "shirt"), (330, "#f2f2f2", "towel"), (560, "#4b78d2", "shirt"), (760, "#f2b134", "frock")):
        gy = 128 + (gx < 450) * (gx - 40) * 0.07 + (gx >= 450) * (150 - (gx - 450) * 0.04)
        if kind == "shirt":
            d.polygon([(gx - 60, gy), (gx + 60, gy), (gx + 90, gy + 40), (gx + 60, gy + 60), (gx + 52, gy + 170), (gx - 52, gy + 170),
                       (gx - 60, gy + 60), (gx - 90, gy + 40)], fill=colour, outline=O, width=4)
            d.line([(gx, gy + 6), (gx, gy + 165)], fill=_lerp(colour, "#000000", 0.25), width=3)
        elif kind == "towel":
            d.rectangle((gx - 55, gy, gx + 55, gy + 190), fill=colour, outline=O, width=4)
            for yy in (gy + 160, gy + 172):
                d.line([(gx - 52, yy), (gx + 52, yy)], fill="#5aa0d8", width=5)
        else:
            d.polygon([(gx - 40, gy), (gx + 40, gy), (gx + 85, gy + 150), (gx - 85, gy + 150)], fill=colour, outline=O, width=4)
            d.line([(gx - 70, gy + 120), (gx + 70, gy + 120)], fill="#e04878", width=6)
        for px in (gx - 40, gx + 40):
            d.rectangle((px - 5, gy - 14, px + 5, gy + 10), fill="#2fa36b", outline=O, width=2)
    # top-load washing machine
    d.rounded_rectangle((566, 470, 886, 866), 18, fill="#e9ecef", outline=O, width=6)
    d.rectangle((830, 480, 878, 858), fill="#ccd2d8")  # shade side
    d.rounded_rectangle((566, 470, 886, 530), 14, fill="#c9d0d6", outline=O, width=5)  # control panel
    for kx in (620, 700):
        d.ellipse((kx - 18, 482, kx + 18, 518), fill="#f4f4f4", outline=O, width=3)
        d.line([(kx, 486), (kx, 500)], fill=O, width=4)
    d.rounded_rectangle((760, 488, 860, 512), 6, fill="#2a6f9c", outline=O, width=3)
    d.text((810, 500), "WASH", font=F(14), fill="white", anchor="mm")
    d.rounded_rectangle((580, 536, 872, 600), 10, fill="#5aa0d8", outline=O, width=4)  # lid
    d.line([(600, 552), (700, 552)], fill="#bfe0f7", width=5)
    d.rectangle((600, 640, 850, 660), fill="#d5dade", outline="#9aa2a8", width=2)
    d.text((725, 760), "SEMI-AUTO", font=F(20), fill="#8a939a", anchor="mm")
    d.line([(600, 866), (590, 900), (520, 905)], fill="#8a8f96", width=10)  # drain hose
    # cord from the machine up to the board's socket
    d.line([(886, 560), (930, 580), (960, 520), (1000, 470), (1176, 446)], fill="#222", width=7, joint="curve")
    # the cracked switchboard
    bx0, by0, bx1, by1 = 1000, 330, 1250, 500
    d.rectangle((bx0 + 8, by0 + 10, bx1 + 8, by1 + 10), fill=N("#9aa48a", "#363e2f"))  # shadow
    d.rounded_rectangle((bx0, by0, bx1, by1), 10, fill=N("#ece1c4", "#8e866f"), outline=O, width=6)
    for k in range(4):  # rocker switches (two on: lower half dark)
        sx = bx0 + 24 + k * 44
        d.rectangle((sx, by0 + 26, sx + 30, by0 + 82), fill="#f6f3ea", outline=O, width=3)
        on = k in (0, 2)
        d.rectangle((sx + 4, by0 + (54 if on else 30), sx + 26, by0 + (78 if on else 54)), fill="#c9c3b2")
        if on:
            d.rectangle((sx + 11, by0 + 88, sx + 19, by0 + 94), fill="#e04848")
    d.ellipse((1150, 404, 1226, 480), fill="#f6f3ea", outline=O, width=4)  # socket
    d.rounded_rectangle((1160, 418, 1216, 466), 10, fill="#222", outline=O, width=3)  # plug in it
    dd = ImageDraw.Draw(im, "RGBA")
    for k in range(6):  # scorch around the socket
        r = 70 - k * 9
        dd.ellipse((1188 - r, 430 - r * 0.8, 1188 + r, 430 + r * 0.8), fill=(60, 30, 10, 34))
    crack = [(bx0 + 8, by0 + 112), (1050, 400), (1078, 392), (1100, 420), (1132, 410), (1160, 440), (1200, 432), (bx1 - 6, 470)]
    d.line(crack, fill=O, width=5)
    d.line([(p[0], p[1] + 4) for p in crack], fill="#ffffff", width=2)
    d.line([(1100, 420), (1108, 460), (1126, 492)], fill=O, width=4)
    d.polygon([(bx1 - 4, by1 - 40), (bx1 + 2, by1 + 2), (bx1 - 46, by1 + 2)], fill="#2a2420", outline=O)  # chipped corner
    d.line([(bx1 - 18, by1 - 6), (bx1 + 14, by1 + 18)], fill="#d43c2f", width=6)  # bare wire
    d.line([(bx1 + 14, by1 + 18), (bx1 + 22, by1 + 24)], fill="#e3a04f", width=5)
    d.line([(1125, by0), (1125, 0)], fill="#e8e8e8", width=18)  # conduit up to the ceiling
    for cy in (90, 210):
        d.rectangle((1113, cy, 1137, cy + 12), fill="#bbb", outline=O, width=2)
    # puddle under the board
    for k, (a, col) in enumerate(((80, (140, 190, 220)), (60, (170, 210, 235)))):
        dd.ellipse((900 + k * 40, 830 + k * 10, 1290 - k * 40, 905 - k * 8), fill=col + (a,))
    dd.arc((960, 842, 1120, 880), 200, 300, fill=(255, 255, 255, 160), width=4)
    dd.arc((1160, 852, 1250, 885), 210, 290, fill=(255, 255, 255, 130), width=3)
    dd.ellipse((850, 900, 905, 915), fill=(160, 205, 230, 90))
    L._room_light(dd, wall_y, night=night, lamp=(1470, 140, 280) if night else None)
    return im


def bg_crossing(dusk=False):
    """Railway level crossing seen from the road: fields and a tree line, an electrified track running across the
    picture (ballast, sleepers, two rails, OHE masts and wires), the road crossing it on a concrete deck, a far-side
    boom already down, the gateman's cabin (gumti) with its bell and red lamp on the left, a yellow warning board with
    the gate number and the emergency number on the right. The near boom is the 'barrier' prop (x 600, base 780, 1.25)."""
    N = (lambda a, b: b if dusk else a)
    im = Image.new("RGB", (LW, LH), "#9fd0f0")
    d = ImageDraw.Draw(im)
    _grad(d, 0, 570, N("#8cc6ec", "#2e2a55"), N("#e6f3f8", "#f39a5a"))
    if dusk:
        d.ellipse((1460, 430, 1580, 550), fill="#ffd27a")
    L._trees(d, 585, N("#5f8a4a", "#2a3326"), 50, n=22, hmin=50, hmax=120)
    d.rectangle((0, 570, LW, LH), fill=N("#86b25a", "#4a5636"))
    rnd = random.Random(50)
    for y in range(590, LH, 26):  # field furrows
        d.line([(0, y), (LW, y + 10)], fill=N("#78a24f", "#414c30"), width=3)
    # far road to the horizon
    d.polygon([(905, 570), (1015, 570), (1210, 604), (710, 604)], fill=N("#5c5f66", "#34363c"))
    # ballast bed
    d.polygon([(0, 596), (LW, 596), (LW, 706), (0, 706)], fill=N("#8a8072", "#4f4a43"))
    for _ in range(2600):
        x, y = rnd.randrange(LW), rnd.randrange(598, 704)
        d.ellipse((x, y, x + 5, y + 4), fill=rnd.choice(N(["#9b9183", "#776e62", "#a8a092"], ["#5b554d", "#433f39", "#625c53"])))
    # level-crossing deck (concrete panels) where the road crosses
    d.polygon([(712, 604), (1208, 604), (1236, 706), (684, 706)], fill=N("#a7a399", "#5e5b55"), outline=O)
    for k in range(1, 6):
        x0 = 712 + (1208 - 712) * k / 6
        x1 = 684 + (1236 - 684) * k / 6
        d.line([(x0, 604), (x1, 706)], fill=N("#8f8b82", "#4c4a45"), width=3)
    for x in range(-20, LW, 64):  # sleepers (hidden under the deck)
        if 690 < x < 1230:
            continue
        d.polygon([(x, 612), (x + 40, 612), (x + 48, 692), (x - 8, 692)], fill=N("#b9b2a6", "#6a655e"), outline="#555")
    for ry, w in ((624, 8), (676, 11)):  # rails
        d.line([(0, ry), (LW, ry)], fill="#55595f", width=w + 4)
        d.line([(0, ry - w // 2), (LW, ry - w // 2)], fill=N("#e2e6ea", "#c9b49a"), width=3)
    # OHE masts and wires
    for mx in (110, 520, 1420, 1830):
        d.rectangle((mx - 9, 290, mx + 9, 600), fill=N("#7d858c", "#3e4247"), outline=O, width=3)
        for yy in range(300, 600, 30):
            d.line([(mx - 9, yy), (mx + 9, yy + 30)], fill=N("#5d656c", "#2e3236"), width=2)
        d.line([(mx, 300), (mx + 120, 300)], fill=N("#5d656c", "#2e3236"), width=6)
        d.line([(mx + 120, 300), (mx + 120, 330)], fill=N("#5d656c", "#2e3236"), width=4)
        d.rectangle((mx - 4, 300, mx + 30, 312), fill="#8a5a3a", outline=O, width=2)  # insulator
    d.line([(0, 296), (LW, 296)], fill="#2a2a2a", width=3)  # catenary
    d.line([(0, 330), (LW, 330)], fill="#2a2a2a", width=3)  # contact wire
    for x in range(40, LW, 90):
        d.line([(x, 296), (x, 330)], fill="#3a3a3a", width=1)
    # near road
    d.polygon([(684, 706), (1236, 706), (1580, LH), (340, LH)], fill=N("#55585e", "#2c2e33"))
    for _ in range(900):
        x, y = rnd.randrange(340, 1580), rnd.randrange(708, LH)
        d.point((x, y), fill=N("#64676d", "#36383d"))
    for k in range(5):  # centre dashes toward the crossing
        y0 = 730 + k * 72
        w0 = 6 + k * 3
        d.polygon([(960 - w0, y0), (960 + w0, y0), (960 + w0 + 2, y0 + 40), (960 - w0 - 2, y0 + 40)], fill=N("#f2f2f2", "#a9a9a9"))
    d.polygon([(640, 838), (1280, 838), (1290, 852), (628, 852)], fill=N("#f4f4f4", "#b0b0b0"))  # STOP line
    for k in range(14):  # rumble strip
        x0 = 560 + k * 58
        d.polygon([(x0, 930), (x0 + 30, 930), (x0 + 32, 946), (x0 + 2, 946)], fill="#f1c40f" if k % 2 == 0 else "#1b1b1b")
    d.text((960, 990), "RUKO", font=F(64), fill=N("#e9e9e9", "#9a9a9a"), anchor="mm")
    # far-side boom (static, down)
    d.rectangle((1240, 470, 1270, 600), fill="#f2c230", outline=O, width=3)
    d.line([(1255, 500), (880, 512)], fill=O, width=16)
    d.line([(1255, 500), (880, 512)], fill="#f5f5f5", width=10)
    for k in range(0, 8, 2):
        a0, a1 = k / 8, (k + 1) / 8
        d.line([(1255 - 375 * a0, 500 + 12 * a0), (1255 - 375 * a1, 500 + 12 * a1)], fill="#d32f2f", width=10)
    # gateman cabin (gumti)
    gx0, gx1, gtop, gbase = 150, 440, 520, 800
    d.polygon([(gx0 + 16, gbase), (gx1 + 30, gbase), (gx1 + 60, gbase + 24), (gx0 + 30, gbase + 24)], fill=N("#5f8040", "#333c26"))  # shadow
    d.rectangle((gx0, gtop, gx1, gbase), fill=N("#efe8d6", "#9e9785"), outline=O, width=6)
    d.rectangle((gx1 - 60, gtop, gx1, gbase), fill=N("#d8d0bb", "#857f6f"))  # shade side
    d.rectangle((gx0, gbase - 60, gx1, gbase), fill="#f1c40f", outline=O, width=4)
    for x in range(gx0, gx1, 40):
        d.polygon([(x, gbase - 60), (x + 20, gbase - 60), (x + 40, gbase), (x + 20, gbase)], fill="#1b1b1b")
    d.rectangle((gx0 - 24, gtop - 30, gx1 + 24, gtop), fill="#8a5a3a", outline=O, width=5)  # roof slab
    d.rectangle((gx0 + 30, gtop + 60, gx0 + 150, gtop + 160), fill=N("#9fd0f0", "#ffd98a"), outline="#3b2a1a", width=8)
    for gy in (gtop + 85, gtop + 110, gtop + 135):
        d.line([(gx0 + 30, gy), (gx0 + 150, gy)], fill="#3b2a1a", width=3)
    d.rectangle((gx0 + 190, gtop + 60, gx0 + 260, gbase - 60), fill="#4a6a8a", outline=O, width=5)  # door
    d.rectangle((gx0 + 10, gtop - 82, gx1 - 10, gtop - 36), fill="#1b5e9e", outline=O, width=4)
    d.text(((gx0 + gx1) / 2, gtop - 59), "LC GATE 47", font=F(26), fill="white", anchor="mm")
    d.line([(gx1, gtop + 40), (gx1 + 40, gtop + 40)], fill="#333", width=6)  # bell bracket
    d.chord((gx1 + 20, gtop + 40, gx1 + 64, gtop + 92), 180, 360, fill="#c8962a", outline=O, width=3)
    d.rectangle((gx1 + 20, gtop + 64, gx1 + 64, gtop + 70), fill="#c8962a", outline=O, width=2)
    # red lamp post by the cabin
    d.rectangle((488, 470, 500, 800), fill="#3a3d44", outline=O, width=2)
    d.rounded_rectangle((470, 430, 518, 480), 8, fill="#222", outline=O, width=3)
    d.ellipse((480, 440, 508, 468), fill="#ff3b30")
    if dusk:
        dd = ImageDraw.Draw(im, "RGBA")
        dd.rectangle((0, 0, LW, LH), fill=(20, 10, 40, 40))
    return im


def fg_crossing_board(dusk=False):
    """Foreground for c-crossing (list it after the train and before the actors): the yellow warning board with the
    gate number and the emergency number on the right verge, and a level-crossing triangle sign on the left verge."""
    im = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pole = "#666" if not dusk else "#4a4a4a"
    d.rectangle((1596, 560, 1612, 860), fill=pole, outline=O, width=2)
    d.rectangle((1734, 560, 1750, 860), fill=pole, outline=O, width=2)
    d.rectangle((1470, 400, 1880, 640), fill="#f2c230" if not dusk else "#c9a12a", outline=O, width=7)
    d.rectangle((1484, 414, 1866, 626), outline=O, width=3)
    d.text((1675, 450), "SAVDHAN!", font=F(44), fill="#c0392b", anchor="mm")
    d.text((1675, 505), "RAIL FAATAK BAND HO", font=F(26), fill=O, anchor="mm")
    d.text((1675, 540), "TO PAAR MAT KAREIN", font=F(26), fill=O, anchor="mm")
    d.rectangle((1500, 566, 1850, 612), fill="#c0392b", outline=O, width=3)
    d.text((1675, 589), "EMERGENCY: 139 · GATE 47", font=F(24), fill="white", anchor="mm")
    d.rectangle((224, 860, 238, 1070), fill=pole, outline=O, width=2)
    d.polygon([(231, 740), (311, 876), (151, 876)], fill="white", outline="#c0392b", width=13)
    d.rectangle((196, 836, 266, 845), fill=O)
    for k in range(4):
        d.line([(202 + k * 20, 830), (202 + k * 20, 850)], fill=O, width=5)
    return im


def bg_lane_flood():
    """Monsoon lane after a cloudburst: overcast sky, a row of small houses and shops (grilled windows, a blue tarpaulin
    tea stall, KIRANA board, a SCHOOL arrow), sagging wires, muddy flood water filling the lane with ripples, house
    reflections and floating litter. Use the 'c-floodwater' prop after the actors to sink their legs in it."""
    im = Image.new("RGB", (LW, LH), "#8d97a1")
    d = ImageDraw.Draw(im)
    _grad(d, 0, 420, "#5e6873", "#a3acb4")
    rnd = random.Random(51)
    for _ in range(18):  # heavy clouds
        x, y, r = rnd.randrange(-100, LW + 100), rnd.randrange(-40, 160), rnd.randrange(90, 200)
        d.ellipse((x - r * 1.6, y - r * 0.6, x + r * 1.6, y + r * 0.6), fill=rnd.choice(["#56606b", "#646e79", "#4c5560"]))
    houses = [(0, 300, "#e5c9b8", 2), (300, 560, "#e9dc9b", 3), (560, 800, "#b9d3e0", 2), (800, 1120, "#d8b4c8", 3),
              (1120, 1380, "#cfe0b6", 2), (1380, 1660, "#efd2a4", 3), (1660, 1920, "#c9c4e6", 2)]
    base = 640
    for i, (x0, x1, col, floors) in enumerate(houses):
        top = base - floors * 150 - rnd.randint(0, 30)
        d.rectangle((x0, top, x1, base), fill=col, outline=O, width=5)
        d.rectangle((x1 - 34, top, x1, base), fill=_lerp(col, "#000000", 0.12))  # shade edge
        d.rectangle((x0 - 6, top - 22, x1 + 6, top + 2), fill=_lerp(col, "#ffffff", 0.2), outline=O, width=4)  # parapet
        for _ in range(4):  # rain stains
            sx = rnd.randrange(x0 + 10, x1 - 20)
            d.line([(sx, top + 4), (sx + 2, top + rnd.randint(60, 160))], fill=_lerp(col, "#000000", 0.18), width=8)
        for f in range(floors):
            fy = base - (f + 1) * 150
            if f == 0:
                if i in (1, 4):  # shop shutter
                    d.rectangle((x0 + 30, fy + 40, x1 - 50, base), fill="#8e959c", outline=O, width=4)
                    for yy in range(fy + 50, base, 12):
                        d.line([(x0 + 34, yy), (x1 - 54, yy)], fill="#737a81", width=2)
                else:
                    dx = x0 + 40
                    d.rectangle((dx, fy + 30, dx + 80, base), fill="#6b4a2e", outline=O, width=4)  # door
                    d.rectangle((dx + 120, fy + 40, dx + 200, fy + 110), fill="#2f3b4a", outline=O, width=4)
                    for gx in range(dx + 136, dx + 200, 16):
                        d.line([(gx, fy + 40), (gx, fy + 110)], fill="#1d1d1d", width=3)
                continue
            for wx in range(x0 + 40, x1 - 80, 110):
                d.rectangle((wx, fy + 30, wx + 70, fy + 100), fill="#33414f", outline=O, width=4)
                for gx in range(wx + 14, wx + 70, 14):
                    d.line([(gx, fy + 30), (gx, fy + 100)], fill="#1d1d1d", width=2)
                d.rectangle((wx - 6, fy + 100, wx + 76, fy + 108), fill="#9a9a9a", outline=O, width=2)
            if f == 1 and i % 2 == 0:  # balcony rail
                d.rectangle((x0 + 20, fy + 112, x1 - 50, fy + 120), fill="#444", outline=O, width=2)
                for bx in range(x0 + 24, x1 - 50, 18):
                    d.line([(bx, fy + 120), (bx, fy + 150)], fill="#444", width=3)
    # tea stall with a blue tarpaulin
    d.polygon([(600, 470), (790, 470), (820, 520), (570, 520)], fill="#2f6fd6", outline=O)
    for x in range(590, 810, 34):
        d.line([(x, 472), (x - 6, 518)], fill="#2558ad", width=3)
    d.rectangle((600, 520, 790, 600), fill="#7a5533", outline=O, width=4)
    d.text((695, 560), "CHAI", font=F(28), fill="#f2c230", anchor="mm")
    d.rectangle((330, 452, 520, 490), fill="#c0392b", outline=O, width=3)
    d.text((425, 471), "KIRANA", font=F(24), fill="white", anchor="mm")
    d.rectangle((1418, 380, 1424, 640), fill="#555")
    d.polygon([(1380, 380), (1560, 380), (1590, 410), (1560, 440), (1380, 440)], fill="#1e7d4a", outline=O)
    d.text((1475, 410), "SCHOOL", font=F(26), fill="white", anchor="mm")
    # electric pole + sagging wires
    d.rectangle((1180, 200, 1196, 640), fill="#8d8d8d", outline=O, width=3)
    d.rectangle((1130, 220, 1246, 234), fill="#555", outline=O, width=2)
    for k, (yy, sag) in enumerate(((228, 40), (240, 60), (250, 30))):
        d.line([(0, yy + 20), (600, yy + sag + 20), (1188, yy)], fill="#1a1a1a", width=3, joint="curve")
        d.line([(1188, yy), (1600, yy + sag), (LW, yy + 10)], fill="#1a1a1a", width=3, joint="curve")
    # flood water
    water_top = 640
    d.rectangle((0, water_top, LW, LH), fill="#6e6c58")
    dd = ImageDraw.Draw(im, "RGBA")
    for i, (x0, x1, col, floors) in enumerate(houses):  # wobbly reflections
        c = Image.new("RGB", (1, 1), col).getpixel((0, 0))
        for y in range(water_top + 4, water_top + 200, 10):
            wob = 8 * math.sin(y / 9 + i)
            dd.rectangle((x0 + wob, y, x1 + wob, y + 6), fill=c + (int(60 * (1 - (y - water_top) / 200)),))
    for k in range(70):  # ripples
        x, y = rnd.randrange(0, LW), rnd.randrange(water_top + 20, LH)
        w = 30 + (y - water_top) * 0.25
        dd.arc((x - w, y - w * 0.12, x + w, y + w * 0.12), 190, 350, fill=(205, 200, 170, 120), width=3)
    for k in range(8):  # floating litter: leaves and a bottle
        x, y = rnd.randrange(60, LW - 60), rnd.randrange(water_top + 30, LH - 40)
        if k == 3:
            dd.rounded_rectangle((x - 30, y - 8, x + 30, y + 8), 6, fill=(120, 200, 230, 220), outline=O, width=2)
            dd.rectangle((x + 30, y - 4, x + 40, y + 4), fill=(40, 90, 200, 230))
        else:
            dd.ellipse((x - 14, y - 6, x + 14, y + 6), fill=(70, 120, 50, 220), outline=(30, 50, 20, 255), width=2)
    dd.rectangle((0, water_top, LW, water_top + 6), fill=(220, 215, 185, 120))
    return im


# =========================================================================== props
def spark(d, cx, cy, s, t, k=1.0):
    """Blue-white electric arcing at a cracked board / bare wire, flickering every few frames."""
    tick = int(t * 12)
    rnd = random.Random(tick)
    strong = tick % 3 != 2
    for r, a in ((90, 40), (60, 70), (34, 110)):
        rr = r * s * k * (1.0 if strong else 0.6)
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(160, 210, 255, a))
    for _ in range(7 if strong else 3):
        ang = rnd.uniform(0, 2 * math.pi)
        pts, x, y = [(cx, cy)], cx, cy
        for seg in range(3):
            ln = rnd.uniform(18, 34) * s * k
            ang += rnd.uniform(-0.7, 0.7)
            x, y = x + ln * math.cos(ang), y + ln * math.sin(ang)
            pts.append((x, y))
        d.line(pts, fill=(170, 215, 255, 255), width=max(2, int(7 * s)))
        d.line(pts, fill=(255, 255, 255, 255), width=max(1, int(3 * s)))
    d.ellipse((cx - 10 * s, cy - 10 * s, cx + 10 * s, cy + 10 * s), fill=(255, 255, 255, 255))


def mcb_box(d, cx, cy, s, t, ext=0.0, rccb=False):
    """Close-up of the DB box with its door open: a red MAIN switch and four MCBs; ext 0 = ON, 1 = OFF (pass a tuple
    such as (0, 1) to see the switch flicked down during the scene). rccb=True adds an 'RCCB 30mA' module with a test
    button, and then ext moves the RCCB (it trips) instead of MAIN."""
    lw = max(2, int(5 * s))
    W, H = 520 * s, 330 * s
    x0, y0, x1, y1 = cx - W / 2, cy - H / 2, cx + W / 2, cy + H / 2
    d.polygon([(x0, y0), (x0 - 120 * s, y0 + 30 * s), (x0 - 120 * s, y1 - 30 * s), (x0, y1)], fill="#8f979d", outline=O, width=lw)  # open door
    d.line([(x0 - 100 * s, cy - 20 * s), (x0 - 100 * s, cy + 20 * s)], fill="#555", width=lw * 2)
    d.rectangle((x0 + 12 * s, y0 + 14 * s, x1 + 12 * s, y1 + 14 * s), fill=(0, 0, 0, 70))
    d.rectangle((x0, y0, x1, y1), fill="#a7afb5", outline=O, width=lw)
    d.rectangle((x0 + 22 * s, y0 + 22 * s, x1 - 22 * s, y1 - 22 * s), fill="#4f565c", outline=O, width=max(1, lw // 2))
    d.rectangle((x0 + 22 * s, cy - 8 * s, x1 - 22 * s, cy + 8 * s), fill="#b9c0c6")  # DIN rail
    mods = [("MAIN", 2, "#d32f2f")] + ([("RCCB", 2, "#2a2a2a")] if rccb else []) + [("", 1, "#2a2a2a")] * (4 if not rccb else 2)
    unit = (W - 60 * s) / sum(m[1] for m in mods)
    x = x0 + 30 * s
    k = max(0.0, min(1.0, ext))
    for name, wdt, tog in mods:
        mx0, mx1 = x + 3 * s, x + wdt * unit - 3 * s
        my0, my1 = cy - 100 * s, cy + 100 * s
        d.rectangle((mx0, my0, mx1, my1), fill="#f2f2ee", outline=O, width=max(1, lw // 2))
        mid = (mx0 + mx1) / 2
        d.rectangle((mid - 18 * s, cy - 50 * s, mid + 18 * s, cy + 50 * s), fill="#cfcfc8", outline=O, width=max(1, lw // 2))
        flick = k if name == ("RCCB" if rccb else "MAIN") else 0.0  # the main switch goes down by hand; an RCCB trips by itself
        ty = cy - 46 * s + flick * 52 * s
        d.rectangle((mid - 15 * s, ty, mid + 15 * s, ty + 40 * s), fill=tog, outline=O, width=max(1, lw // 2))
        d.text((mid, my0 + 16 * s), name or "MCB", font=F(15 * s), fill="#222", anchor="mm")
        on = flick < 0.5
        d.text((mid, my1 - 18 * s), "ON" if on else "OFF", font=F(16 * s), fill="#1e8e3e" if on else "#c0392b", anchor="mm")
        if name == "RCCB":
            d.ellipse((mx1 - 30 * s, cy + 52 * s, mx1 - 8 * s, cy + 74 * s), fill="#f2c230", outline=O, width=max(1, lw // 2))
            d.text((mx1 - 19 * s, cy + 63 * s), "T", font=F(12 * s), fill=O, anchor="mm")
            d.text((mid, cy + 64 * s), "30mA", font=F(13 * s), fill="#222", anchor="mm")
        x += wdt * unit
    d.rectangle((x0 + 40 * s, y0 - 46 * s, x1 - 40 * s, y0 - 8 * s), fill="#f4f4f4", outline=O, width=max(1, lw // 2))
    d.text((cx, y0 - 27 * s), "MAIN SWITCH / MCB", font=F(22 * s), fill="#c0392b", anchor="mm")


def doormat(d, cx, cy, s, t):
    """A dry coir doormat lying on the floor (a safe, dry place to stand)."""
    w, h = 190 * s, 40 * s
    d.polygon([(cx - w + 30 * s, cy - h), (cx + w - 30 * s, cy - h), (cx + w, cy + h), (cx - w, cy + h)], fill="#a5713c", outline=O, width=max(2, int(4 * s)))
    d.polygon([(cx - w + 52 * s, cy - h + 10 * s), (cx + w - 52 * s, cy - h + 10 * s), (cx + w - 22 * s, cy + h - 10 * s), (cx - w + 22 * s, cy + h - 10 * s)],
              fill="#c08a4e", outline="#7a4f25", width=max(1, int(3 * s)))
    for k in range(-8, 9):
        d.line([(cx + k * 18 * s, cy - h + 12 * s), (cx + k * 21 * s, cy + h - 12 * s)], fill="#9a6633", width=max(1, int(2 * s)))


def _cup(d, x, y, s, ang=0.0, tea=True):
    """Tea cup + saucer with its base centre at (x, y), rotated by ang (radians) around the base."""
    body = [(x - 26 * s, y - 44 * s), (x + 26 * s, y - 44 * s), (x + 19 * s, y), (x - 19 * s, y)]
    lw = max(1, int(3 * s))
    if not ang:
        d.ellipse((x - 44 * s, y - 6 * s, x + 44 * s, y + 8 * s), fill="#f4f4f4", outline=O, width=lw)
    d.polygon(_rot(body, ang, x, y), fill="#f7f7f7", outline=O, width=lw)
    d.line(_rot([(x - 23 * s, y - 32 * s), (x + 23 * s, y - 32 * s)], ang, x, y), fill="#3d6fb6", width=max(2, int(5 * s)))
    if not ang:
        d.arc((x + 18 * s, y - 38 * s, x + 44 * s, y - 12 * s), 270, 90, fill=O, width=max(2, int(5 * s)))
    if tea and not ang:
        d.ellipse((x - 24 * s, y - 50 * s, x + 24 * s, y - 38 * s), fill="#a8642a", outline=O, width=lw)


def _steam(d, x, y, s, t, n=3):
    for k in range(n):
        ph = t * 2.0 + k * 2.1
        pts = [(x + (k - 1) * 12 * s + 8 * s * math.sin(ph + j * 0.9), y - j * 14 * s - (t * 30 % 14) * s) for j in range(6)]
        d.line(pts, fill=(255, 255, 255, 150), width=max(2, int(4 * s)))


def tea_table(d, cx, by, s, t, ext=0.0, spill=False, w=600, cloth=True):
    """Low centre table with a lace-edged printed tablecloth: kettle, biscuits and two hot cups of tea. ext 0..1 (or a
    tuple to animate) = how far a small hand has dragged the cloth's left corner down; spill=True tips the near cup and
    pours tea over the edge with steam (a toddler standing at the left edge is where it lands). cloth=False: the safe
    version, bare table with round mats and the cups pushed to the middle."""
    lw = max(2, int(5 * s))
    top = by - 290 * s
    hw = w / 2 * s
    k = max(0.0, min(1.0, ext))
    for lx in (cx - hw + 24 * s, cx + hw - 54 * s):  # legs
        d.rectangle((lx, top + 30 * s, lx + 30 * s, by), fill="#6e4524", outline=O, width=lw)
    d.rectangle((cx - hw + 60 * s, by - 70 * s, cx + hw - 60 * s, by - 56 * s), fill="#5a381d", outline=O, width=max(1, lw // 2))  # stretcher
    d.rectangle((cx - hw, top, cx + hw, top + 30 * s), fill="#8a5a32", outline=O, width=lw)
    if not cloth:
        for j, mx in enumerate((cx - 70 * s, cx + 70 * s)):
            d.ellipse((mx - 50 * s, top - 10 * s, mx + 50 * s, top + 8 * s), fill="#3f8f4a" if j else "#c0392b", outline=O, width=max(1, lw // 2))
            _cup(d, mx, top - 2 * s, s)
            _steam(d, mx, top - 54 * s, s, t)
        return
    dx = -k * 110 * s
    cloth_top = [(cx - hw - 20 * s + dx, top - 8 * s), (cx + hw + 20 * s + dx * 0.4, top - 8 * s)]
    drop = 70 * s
    corner = 90 * s + k * 120 * s  # the left corner hangs lower as it is pulled
    poly = [cloth_top[0], cloth_top[1], (cloth_top[1][0], top + drop), (cx + dx * 0.6, top + drop + 6 * s),
            (cloth_top[0][0] + 40 * s, top + drop + 10 * s), (cloth_top[0][0] - 10 * s, top + corner)]
    d.polygon(poly, fill="#f6e3b4", outline=O, width=lw)
    rnd = random.Random(48)
    for _ in range(26):  # flower print
        fx = rnd.uniform(cloth_top[0][0] + 10 * s, cloth_top[1][0] - 10 * s)
        fy = rnd.uniform(top + 4 * s, top + drop - 8 * s)
        d.ellipse((fx - 6 * s, fy - 6 * s, fx + 6 * s, fy + 6 * s), fill=rnd.choice(["#d24b4b", "#e07a3a", "#3f8f4a"]))
    edge = [(poly[2][0], poly[2][1]), poly[3], poly[4], poly[5]]
    for (ax, ay), (bx, bb) in zip(edge, edge[1:]):  # lace scallops along the hem
        n = max(2, int(math.hypot(bx - ax, bb - ay) / (22 * s)))
        for j in range(n):
            px, py = ax + (bx - ax) * (j + 0.5) / n, ay + (bb - ay) * (j + 0.5) / n
            d.ellipse((px - 10 * s, py - 4 * s, px + 10 * s, py + 12 * s), fill="#ffffff", outline="#999", width=1)
    d.line(poly[:2], fill="#c9a86a", width=max(2, lw))
    # kettle
    kx = cx + hw * 0.45 + dx * 0.4
    d.ellipse((kx - 55 * s, top - 110 * s, kx + 55 * s, top - 8 * s), fill="#c8ccd2", outline=O, width=lw)
    d.ellipse((kx - 22 * s, top - 128 * s, kx + 22 * s, top - 104 * s), fill="#aab0b8", outline=O, width=max(1, lw // 2))
    d.polygon([(kx - 50 * s, top - 70 * s), (kx - 95 * s, top - 100 * s), (kx - 88 * s, top - 90 * s), (kx - 48 * s, top - 50 * s)], fill="#c8ccd2", outline=O)
    d.arc((kx + 30 * s, top - 100 * s, kx + 80 * s, top - 40 * s), 270, 90, fill=O, width=max(2, int(7 * s)))
    d.line([(kx - 30 * s, top - 86 * s), (kx - 10 * s, top - 96 * s)], fill="white", width=max(2, int(5 * s)))
    # biscuit plate
    px = cx + dx * 0.6
    d.ellipse((px - 60 * s, top - 18 * s, px + 60 * s, top + 4 * s), fill="#eeeeee", outline=O, width=max(1, lw // 2))
    for j in range(3):
        d.ellipse((px - 40 * s + j * 26 * s, top - 26 * s, px - 10 * s + j * 26 * s, top - 6 * s), fill="#d9a55a", outline="#8a5a20", width=1)
    # cups
    _cup(d, cx - hw * 0.25 + dx * 0.6, top - 4 * s, s)
    _steam(d, cx - hw * 0.25 + dx * 0.6, top - 56 * s, s, t)
    cx2 = cloth_top[0][0] + 50 * s
    if spill:
        _cup(d, cx2 - 10 * s, top + 18 * s, s, ang=-1.9, tea=False)
        lip = (cx2 - 60 * s, top + 30 * s)
        flow = [lip, (lip[0] - 18 * s, lip[1] + 60 * s), (lip[0] - 22 * s, lip[1] + 140 * s), (lip[0] - 20 * s, by - 160 * s)]
        d.line(flow, fill="#8a4f1c", width=max(3, int(18 * s)))
        d.line(flow, fill="#b8783a", width=max(2, int(8 * s)))
        for j in range(5):
            yy = lip[1] + ((t * 400 + j * 70) % (by - 160 * s - lip[1]))
            d.ellipse((lip[0] - 34 * s, yy, lip[0] - 22 * s, yy + 12 * s), fill="#a8642a")
        _steam(d, lip[0] - 20 * s, lip[1] + 60 * s, s, t, n=4)
    else:
        _cup(d, cx2, top - 4 * s, s)
        _steam(d, cx2, top - 56 * s, s, t)


def sink(d, cx, by, s, t, on=True):
    """Kitchen counter with a steel sink and a gooseneck tap; on=True runs a steady stream of water into the basin."""
    lw = max(2, int(5 * s))
    top = by - 340 * s
    d.rectangle((cx - 270 * s, top + 26 * s, cx + 270 * s, by), fill="#8a6a48", outline=O, width=lw)
    for k in (-1, 1):
        d.rectangle((cx + k * 135 * s - 120 * s, top + 50 * s, cx + k * 135 * s + 120 * s, by - 20 * s), fill="#9a7a56", outline=O, width=max(1, lw // 2))
        d.rectangle((cx + k * 30 * s - 6 * s, top + 160 * s, cx + k * 30 * s + 6 * s, top + 220 * s), fill="#c9ced6", outline=O, width=1)
    d.rectangle((cx - 290 * s, top, cx + 290 * s, top + 28 * s), fill="#3c3c44", outline=O, width=lw)
    rnd = random.Random(7)
    for _ in range(60):
        x = rnd.uniform(cx - 285 * s, cx + 285 * s)
        y = rnd.uniform(top + 4 * s, top + 24 * s)
        d.point((x, y), fill=rnd.choice(["#6a6a74", "#25252b", "#8a8a94"]))
    d.rectangle((cx - 190 * s, top - 6 * s, cx + 150 * s, top + 6 * s), fill="#d4d8dd", outline=O, width=max(1, lw // 2))  # sink rim
    d.rectangle((cx + 92 * s, top - 170 * s, cx + 112 * s, top), fill="#c9ced6", outline=O, width=max(1, lw // 2))  # tap pillar
    d.arc((cx - 40 * s, top - 230 * s, cx + 112 * s, top - 110 * s), 180, 360, fill=O, width=max(3, int(26 * s)))
    d.arc((cx - 40 * s, top - 230 * s, cx + 112 * s, top - 110 * s), 180, 360, fill="#c9ced6", width=max(2, int(16 * s)))
    d.rectangle((cx - 46 * s, top - 172 * s, cx - 22 * s, top - 150 * s), fill="#c9ced6", outline=O, width=max(1, lw // 2))
    d.ellipse((cx + 112 * s, top - 120 * s, cx + 150 * s, top - 96 * s), fill="#2f7cf6", outline=O, width=max(1, lw // 2))  # knob
    if on:
        sx0, sx1, sy0, sy1 = cx - 42 * s, cx - 26 * s, top - 150 * s, top
        d.rectangle((sx0, sy0, sx1, sy1), fill=(150, 205, 240, 210))
        for j in range(4):
            yy = sy0 + ((t * 600 + j * 40) % (sy1 - sy0))
            d.line([(sx0 + 4 * s, yy), (sx0 + 4 * s, min(sy1, yy + 18 * s))], fill=(255, 255, 255, 230), width=max(1, int(3 * s)))
        for j in range(6):
            a = j / 6 * math.pi + t * 3
            d.ellipse((cx - 34 * s + 30 * s * math.cos(a) - 4 * s, top - 10 * s - 10 * s * abs(math.sin(a)) - 4 * s,
                       cx - 34 * s + 30 * s * math.cos(a) + 4 * s, top - 10 * s - 10 * s * abs(math.sin(a)) + 4 * s), fill=(190, 225, 250, 220))


def ice_butter(d, cx, cy, s, t):
    """A steel bowl of ice cubes and a slab of butter in its paper: what Dadi reaches for (the wrong first aid)."""
    lw = max(2, int(4 * s))
    d.chord((cx - 80 * s, cy - 50 * s, cx + 80 * s, cy + 50 * s), 0, 180, fill="#c8ccd2", outline=O, width=lw)
    d.ellipse((cx - 80 * s, cy - 14 * s, cx + 80 * s, cy + 14 * s), fill="#e9f6fb", outline=O, width=lw)
    for j, (ox, oy) in enumerate(((-45, -24), (-10, -32), (24, -22), (-28, -6), (10, -10), (44, -6))):
        x, y = cx + ox * s, cy + oy * s
        d.rounded_rectangle((x - 17 * s, y - 15 * s, x + 17 * s, y + 15 * s), int(5 * s), fill="#cdeefa", outline="#5aa0c8", width=max(1, lw // 2))
        d.line([(x - 9 * s, y - 8 * s), (x + 3 * s, y - 8 * s)], fill="white", width=max(1, int(3 * s)))
    d.line([(cx - 62 * s, cy + 22 * s), (cx - 20 * s, cy + 36 * s)], fill="white", width=max(1, int(4 * s)))
    bx = cx + 130 * s
    d.polygon([(bx - 52 * s, cy - 10 * s), (bx + 52 * s, cy - 10 * s), (bx + 60 * s, cy + 30 * s), (bx - 60 * s, cy + 30 * s)], fill="#f2f2f2", outline=O, width=lw)
    d.polygon([(bx - 44 * s, cy - 34 * s), (bx + 44 * s, cy - 34 * s), (bx + 52 * s, cy - 10 * s), (bx - 52 * s, cy - 10 * s)], fill="#f4d35e", outline=O, width=lw)
    d.text((bx, cy + 10 * s), "MAKHAN", font=F(18 * s), fill="#c0392b", anchor="mm")


def clingfilm(d, cx, cy, s, t):
    """A box of cling film with a clear sheet pulled out (for covering a cooled burn loosely)."""
    lw = max(2, int(4 * s))
    d.rectangle((cx - 120 * s, cy - 22 * s, cx + 120 * s, cy + 22 * s), fill="#2f7cf6", outline=O, width=lw)
    d.rectangle((cx - 120 * s, cy - 22 * s, cx + 120 * s, cy - 10 * s), fill="#1f5fc6", outline=O, width=max(1, lw // 2))
    d.text((cx, cy + 6 * s), "CLING FILM", font=F(18 * s), fill="white", anchor="mm")
    d.polygon([(cx - 110 * s, cy - 22 * s), (cx + 110 * s, cy - 22 * s), (cx + 130 * s, cy - 110 * s), (cx - 90 * s, cy - 120 * s)],
              fill=(230, 245, 255, 110), outline=(150, 180, 200, 200))
    d.line([(cx - 70 * s, cy - 90 * s), (cx + 40 * s, cy - 84 * s)], fill=(255, 255, 255, 200), width=max(1, int(3 * s)))


def _wheel(d, x, y, r, s, t, spin, lw):
    d.ellipse((x - r, y - r, x + r, y + r), fill="#1c1c1c", outline=O, width=lw)
    d.ellipse((x - r * 0.62, y - r * 0.62, x + r * 0.62, y + r * 0.62), fill="#9aa1a8", outline=O, width=max(1, lw // 2))
    d.ellipse((x - r * 0.22, y - r * 0.22, x + r * 0.22, y + r * 0.22), fill="#d9dde1", outline=O, width=max(1, lw // 2))
    for j in range(5):
        a = spin + j * 2 * math.pi / 5
        hx, hy = x + r * 0.42 * math.cos(a), y + r * 0.42 * math.sin(a)
        d.ellipse((hx - r * 0.09, hy - r * 0.09, hx + r * 0.09, hy + r * 0.09), fill="#555b62")


def scooter(d, cx, by, s, t, part="all", kind="scooter", moving=False, flip=False, guard=True, colour="#2e8bc0"):
    """Side view of a scooter (kind='scooter') or a motorcycle (kind='bike'), facing right (flip=True faces left).
    cx = middle between the wheels, by = ground. Riders sit with {'sit': True}: seat top is 330*s above ground; a rider
    at actor scale a sits with face y = by - 330*s - 700*a. part='back' draws the body and seat (list it BEFORE the
    riders), part='front' the leg shield / handlebar (list it AFTER them); 'all' draws both. guard=True shows the saree
    guard over the rear wheel (scooter)."""
    dr = -1 if flip else 1
    lw = max(2, int(5 * s))
    bob = 2 * s * math.sin(t * 20) if moving else 0.0

    def P(x, y):
        return (cx + dr * x * s, by - y * s + (bob if y > 120 else 0))
    spin = (t * 14 if moving else 0.0) * dr
    dark = _lerp(colour, "#000000", 0.3)
    light = _lerp(colour, "#ffffff", 0.35)
    bike = kind == "bike"
    rr = 95 if bike else 82
    rx, fx = (-235, 255) if bike else (-215, 240)
    if part in ("all", "back"):
        d.ellipse((cx - 330 * s, by - 16 * s, cx + 330 * s, by + 16 * s), fill=(0, 0, 0, 70))
        if moving:
            for j in range(5):
                yy = by - (60 + j * 55) * s
                x0 = cx - dr * (380 + (t * 900 + j * 90) % 200) * s
                d.line([(x0, yy), (x0 - dr * 160 * s, yy)], fill=(255, 255, 255, 120), width=max(2, int(5 * s)))
        _wheel(d, *P(rx, rr), rr * s, s, t, spin, lw)
        if bike:
            d.polygon([P(-300, 120), P(-120, 130), P(-110, 150), P(-300, 142)], fill="#c9cdd2", outline=O, width=lw)  # exhaust
            d.polygon([P(-60, 120), P(120, 120), P(140, 250), P(-40, 260)], fill="#6d737a", outline=O, width=lw)  # engine
            for j in range(5):
                d.line([P(-40, 150 + j * 20), P(120, 150 + j * 20)], fill="#4a4f55", width=max(1, lw // 2))
            d.line([P(rx, rr), P(-40, 200)], fill="#333", width=max(3, int(14 * s)))  # swing arm
            d.polygon([P(-330, 250), P(-200, 300), P(-60, 300), P(-80, 250)], fill=colour, outline=O, width=lw)  # side panel
            gx, gy = P(rx, rr)
            R = (rr + 16) * s
            d.arc((gx - R, gy - R, gx + R, gy + R), 200, 340, fill=colour, width=max(3, int(14 * s)))  # rear fender
            d.polygon([P(-290, 300), P(-270, 335), P(20, 345), P(40, 310)], fill="#1d1d1d", outline=O, width=lw)  # seat
            d.polygon([P(0, 310), P(30, 380), P(180, 385), P(210, 330), P(150, 300)], fill=colour, outline=O, width=lw)  # tank
            d.line([P(40, 365), P(160, 368)], fill=light, width=max(2, int(6 * s)))
            d.ellipse((P(-350, 270)[0] - 14 * s, P(-350, 270)[1] - 10 * s, P(-350, 270)[0] + 14 * s, P(-350, 270)[1] + 10 * s), fill="#e03030", outline=O, width=max(1, lw // 2))
        else:
            d.polygon([P(-320, 120), P(-150, 112), P(-140, 132), P(-320, 140)], fill="#c9cdd2", outline=O, width=lw)  # silencer
            body = [P(-338, 150), P(-366, 196), P(-368, 232), P(-344, 266), P(-296, 292), P(-220, 306), P(40, 306), P(66, 292),
                    P(80, 262), P(84, 200), P(80, 150), P(50, 124), P(-40, 112), P(-150, 110), P(-262, 118)]
            d.polygon(body, fill=colour, outline=O, width=lw)
            d.polygon([P(-338, 150), P(-262, 124), P(-150, 116), P(-40, 118), P(50, 130), P(78, 156), P(80, 180), P(-20, 170),
                       P(-200, 172), P(-352, 186)], fill=dark)  # shade on the lower body
            d.line([P(-340, 236), P(-300, 270), P(-200, 286), P(20, 288)], fill=light, width=max(2, int(7 * s)), joint="curve")
            d.line([P(-120, 200), P(-120, 290)], fill=dark, width=max(1, int(3 * s)))  # side panel seam
            d.ellipse((P(-60, 180)[0] - 10 * s, P(-60, 180)[1] - 10 * s, P(-60, 180)[0] + 10 * s, P(-60, 180)[1] + 10 * s), fill="#2a2a2a", outline=O, width=1)  # key
            d.ellipse((P(-345, 225)[0] - 14 * s, P(-345, 225)[1] - 16 * s, P(-345, 225)[0] + 14 * s, P(-345, 225)[1] + 16 * s), fill="#e03030", outline=O, width=max(1, lw // 2))
            d.rectangle((P(-352, 195)[0] - 4 * s, P(-352, 195)[1] - 10 * s, P(-352, 195)[0] + 4 * s, P(-352, 195)[1] + 10 * s), fill="#f4f4f4")
            if guard:  # saree guard: chrome hoop over the back of the rear wheel with three bars
                gx, gy = P(rx, rr)
                R = (rr + 22) * s
                a0, a1 = (180, 300) if dr > 0 else (240, 360)
                d.arc((gx - R, gy - R, gx + R, gy + R), a0, a1, fill=O, width=max(3, int(12 * s)))
                d.arc((gx - R, gy - R, gx + R, gy + R), a0, a1, fill="#d4d8dd", width=max(2, int(7 * s)))
                for a in (200, 240, 280):
                    aa = math.radians(a if dr > 0 else 540 - a)
                    d.line([(gx + R * math.cos(aa), gy + R * math.sin(aa)), (gx + 0.35 * R * math.cos(aa), gy + 0.35 * R * math.sin(aa))],
                           fill="#d4d8dd", width=max(2, int(6 * s)))
                d.line([P(rx - rr - 22, rr), P(rx - 40, 40)], fill="#d4d8dd", width=max(2, int(7 * s)))
            d.polygon([P(-280, 305), P(-255, 335), P(30, 337), P(62, 308)], fill="#1d1d1d", outline=O, width=lw)  # seat
            d.line([P(-250, 322), P(30, 324)], fill="#444", width=max(1, int(3 * s)))
            d.polygon([P(40, 100), P(175, 100), P(175, 122), P(40, 122)], fill="#3a3a3a", outline=O, width=lw)  # floorboard
            for j in range(4):
                d.line([P(55 + j * 30, 104), P(55 + j * 30, 118)], fill="#666", width=max(1, int(3 * s)))
    if part in ("all", "front"):
        if bike:
            d.line([P(fx, rr), P(185, 420)], fill="#c9cdd2", width=max(3, int(16 * s)))  # fork
            _wheel(d, *P(fx, rr), rr * s, s, t, spin, lw)
            gx, gy = P(fx, rr)
            R = (rr + 12) * s
            d.arc((gx - R, gy - R, gx + R, gy + R), 200, 340, fill=colour, width=max(3, int(14 * s)))  # front fender
            hx, hy = P(235, 395)
            d.ellipse((hx - 34 * s, hy - 34 * s, hx + 34 * s, hy + 34 * s), fill="#c9cdd2", outline=O, width=lw)
            d.ellipse((hx - 22 * s, hy - 22 * s, hx + 22 * s, hy + 22 * s), fill="#fff3c4", outline=O, width=max(1, lw // 2))
            d.line([P(180, 440), P(150, 470), P(90, 482)], fill="#333", width=max(3, int(12 * s)))
            d.line([P(110, 480), P(70, 484)], fill="#111", width=max(3, int(16 * s)))
        else:
            d.line([P(205, 330), P(fx, rr)], fill="#555", width=max(3, int(14 * s)))  # fork
            _wheel(d, *P(fx, rr), rr * s, s, t, spin, lw)
            fxx, fyy = P(fx, rr)
            R = (rr + 14) * s
            d.chord((fxx - R, fyy - R, fxx + R, fyy + R), 195, 345, fill=colour, outline=O, width=lw)
            shield = [P(150, 100), P(206, 100), P(250, 230), P(268, 380), P(258, 450), P(226, 470), P(206, 440), P(214, 380),
                      P(204, 260)]
            d.polygon(shield, fill=colour, outline=O, width=lw)
            d.polygon([P(206, 100), P(250, 230), P(268, 380), P(258, 450), P(244, 446), P(250, 380), P(234, 236), P(192, 110)], fill=dark)
            d.line([P(170, 120), P(214, 260), P(226, 400)], fill=light, width=max(2, int(6 * s)), joint="curve")
            d.polygon([P(232, 150), P(262, 150), P(268, 176), P(240, 178)], fill="#f2a900", outline=O, width=max(1, lw // 2))  # indicator
            d.polygon([P(196, 440), P(250, 470), P(245, 500), P(180, 498), P(170, 470)], fill=dark, outline=O, width=lw)  # handle cowl
            hx, hy = P(240, 482)
            d.ellipse((hx - 18 * s, hy - 16 * s, hx + 18 * s, hy + 16 * s), fill="#fff3c4", outline=O, width=max(1, lw // 2))
            d.line([P(185, 494), P(95, 502)], fill="#2a2a2a", width=max(3, int(10 * s)))  # handlebar back to the rider
            d.line([P(120, 500), P(80, 504)], fill="#111", width=max(3, int(16 * s)))  # grip
            d.line([P(200, 500), P(190, 570)], fill="#333", width=max(2, int(5 * s)))  # mirror stem
            mx, my = P(190, 580)
            d.ellipse((mx - 20 * s, my - 14 * s, mx + 20 * s, my + 14 * s), fill="#9fc9e8", outline=O, width=max(1, lw // 2))


def scooter_rear(d, cx, by, s, t, kind="scooter", colour="#2e8bc0", plate="DL 3S 4721"):
    """Two-wheeler seen from behind (waiting at a gate, riders with {'back': True, 'sit': True}): fat rear tyre, rounded
    rear body (scooter) or slim fender + silencer (kind='bike'), tail lamp, number plate, seat, and the handlebar with
    mirrors further away. List it BEFORE the riders. Seat top = by - 330*s, as in the side view."""
    lw = max(2, int(5 * s))
    dark = _lerp(colour, "#000000", 0.3)
    light = _lerp(colour, "#ffffff", 0.35)
    d.ellipse((cx - 170 * s, by - 18 * s, cx + 170 * s, by + 14 * s), fill=(0, 0, 0, 80))
    d.line([(cx - 200 * s, by - 500 * s), (cx + 200 * s, by - 500 * s)], fill="#2a2a2a", width=max(3, int(12 * s)))  # handlebar
    for sx in (-1, 1):
        d.line([(cx + sx * 200 * s, by - 500 * s), (cx + sx * 236 * s, by - 500 * s)], fill="#111", width=max(3, int(20 * s)))  # grips
        d.line([(cx + sx * 160 * s, by - 500 * s), (cx + sx * 190 * s, by - 590 * s)], fill="#333", width=max(2, int(5 * s)))
        d.ellipse((cx + sx * 190 * s - 26 * s, by - 616 * s, cx + sx * 190 * s + 26 * s, by - 576 * s), fill="#9fc9e8", outline=O, width=max(1, lw // 2))
    d.rounded_rectangle((cx - 30 * s, by - 190 * s, cx + 30 * s, by), int(26 * s), fill="#1c1c1c", outline=O, width=lw)  # tyre
    for k in range(5):
        yy = by - 170 * s + k * 34 * s
        d.line([(cx - 22 * s, yy), (cx + 22 * s, yy + 8 * s)], fill="#333", width=max(1, int(3 * s)))
    if kind == "bike":
        d.polygon([(cx + 28 * s, by - 170 * s), (cx + 78 * s, by - 176 * s), (cx + 86 * s, by - 136 * s), (cx + 34 * s, by - 130 * s)], fill="#c9cdd2", outline=O, width=lw)  # silencer
        d.ellipse((cx + 60 * s, by - 168 * s, cx + 84 * s, by - 140 * s), fill="#333", outline=O, width=1)
        d.chord((cx - 70 * s, by - 290 * s, cx + 70 * s, by - 130 * s), 180, 360, fill=colour, outline=O, width=lw)  # fender
        d.rounded_rectangle((cx - 120 * s, by - 340 * s, cx + 120 * s, by - 300 * s), int(14 * s), fill="#1d1d1d", outline=O, width=lw)  # seat
        d.rounded_rectangle((cx - 46 * s, by - 300 * s, cx + 46 * s, by - 268 * s), int(8 * s), fill="#e03030", outline=O, width=max(1, lw // 2))
        py = by - 250 * s
    else:
        d.polygon([(cx - 120 * s, by - 150 * s), (cx - 150 * s, by - 230 * s), (cx - 140 * s, by - 300 * s), (cx - 100 * s, by - 330 * s),
                   (cx + 100 * s, by - 330 * s), (cx + 140 * s, by - 300 * s), (cx + 150 * s, by - 230 * s), (cx + 120 * s, by - 150 * s),
                   (cx + 40 * s, by - 130 * s), (cx - 40 * s, by - 130 * s)], fill=colour, outline=O, width=lw)
        d.polygon([(cx - 120 * s, by - 150 * s), (cx - 146 * s, by - 210 * s), (cx + 146 * s, by - 210 * s), (cx + 120 * s, by - 150 * s),
                   (cx + 40 * s, by - 132 * s), (cx - 40 * s, by - 132 * s)], fill=dark)
        d.line([(cx - 120 * s, by - 300 * s), (cx + 120 * s, by - 300 * s)], fill=light, width=max(2, int(6 * s)))
        d.rounded_rectangle((cx - 110 * s, by - 350 * s, cx + 110 * s, by - 322 * s), int(14 * s), fill="#1d1d1d", outline=O, width=lw)  # seat
        d.rounded_rectangle((cx - 90 * s, by - 290 * s, cx + 90 * s, by - 262 * s), int(10 * s), fill="#e03030", outline=O, width=max(1, lw // 2))
        for sx in (-1, 1):
            d.rounded_rectangle((cx + sx * 120 * s - 16 * s, by - 286 * s, cx + sx * 120 * s + 16 * s, by - 266 * s), int(5 * s), fill="#f2a900", outline=O, width=1)
        py = by - 240 * s
    d.rectangle((cx - 70 * s, py, cx + 70 * s, py + 38 * s), fill="#f4f4f4", outline=O, width=max(1, lw // 2))
    d.text((cx, py + 19 * s), plate, font=F(17 * s), fill=O, anchor="mm")


def dupatta_flow(d, x, y, s, t, tx=0.0, ty=0.0, ext=1.0, colour="#e8549a", caught=False):
    """A loose dupatta streaming back from a pillion rider's shoulder (x, y) toward (tx, ty), fluttering; ext 0..1 (or a
    tuple) moves its free end from short to all the way at (tx, ty). caught=True: pulled taut and wound around the hub."""
    k = max(0.0, min(1.0, ext))
    e = 0.45 + 0.55 * k
    ex, ey = x + (tx - x) * e, y + (ty - y) * e
    n = 16
    ln = math.hypot(ex - x, ey - y) or 1
    nx, ny = -(ey - y) / ln, (ex - x) / ln
    pts = []
    for j in range(n + 1):
        u = j / n
        amp = 0 if caught else 26 * s * u * math.sin(u * 7 - t * 14)
        sag = (14 if caught else 40) * s * math.sin(u * math.pi)
        pts.append((x + (ex - x) * u + nx * amp, y + (ey - y) * u + ny * amp + sag))
    left, right = [], []
    for j, (px, py) in enumerate(pts):
        w = (24 - 6 * j / n) * s
        left.append((px + nx * w, py + ny * w))
        right.append((px - nx * w, py - ny * w))
    d.polygon(left + right[::-1], fill=colour, outline=O, width=max(2, int(4 * s)))
    d.line(left, fill=_lerp(colour, "#ffd23f", 0.6), width=max(2, int(6 * s)))  # zari border
    d.line(pts, fill=_lerp(colour, "#000000", 0.25), width=max(1, int(3 * s)))  # fold
    if caught:
        for j in range(3):
            r = (30 + j * 10) * s
            d.ellipse((ex - r, ey - r, ex + r, ey + r), outline=colour, width=max(3, int(12 * s)))
    else:
        fx, fy = pts[-1]
        for j in range(-3, 4):
            d.line([(fx + nx * j * 4 * s, fy + ny * j * 4 * s), (fx + nx * j * 4 * s + (ex - x) / ln * 18 * s, fy + ny * j * 4 * s + (ey - y) / ln * 18 * s)],
                   fill=colour, width=max(1, int(3 * s)))


def train(d, x, by, s, t, dir=-1, n=4, moving=True):
    """Indian electric train side view: a red-and-white locomotive (cab, windscreen, headlight, pilot, two 3-axle bogies,
    pantograph up to the wire) pulling n red coaches with window rows and doors. x = the nose, by = rail top, dir = -1
    runs left (coaches trail to the right). Slide it with the prop's move=(dx, 0, a, b)."""
    lw = max(2, int(5 * s))
    b = -dir  # coaches extend this way from the nose

    def X(u):
        return x + b * u * s
    body_b, body_t = by - 62 * s, by - 290 * s
    # coaches
    for c in range(n):
        u0 = 580 + c * 640
        u1 = u0 + 620
        xa, xb = sorted((X(u0), X(u1)))
        d.rectangle((xa, body_t + 20 * s, xb, body_b), fill="#9e2b25", outline=O, width=lw)
        d.rectangle((xa, body_t + 20 * s, xb, body_t + 44 * s), fill="#7d7f84", outline=O, width=max(1, lw // 2))  # roof
        d.rectangle((xa, body_b - 50 * s, xb, body_b - 30 * s), fill="#d9d4c8")
        for w in range(8):
            wx = xa + (70 + w * 62) * s
            d.rounded_rectangle((wx, body_t + 80 * s, wx + 44 * s, body_t + 140 * s), int(6 * s), fill="#1e2c40", outline="#d9d4c8", width=max(1, int(3 * s)))
        for dxu in (14, 574):
            dx0 = xa + dxu * s
            d.rectangle((dx0, body_t + 70 * s, dx0 + 34 * s, body_b - 6 * s), fill="#7e221d", outline=O, width=max(1, lw // 2))
        for bu in (110, 510):
            bx = xa + bu * s
            d.rectangle((bx - 70 * s, body_b, bx + 70 * s, body_b + 22 * s), fill="#2b2b2b", outline=O, width=max(1, lw // 2))
            for wu in (-40, 40):
                wx = bx + wu * s
                d.ellipse((wx - 26 * s, by - 52 * s, wx + 26 * s, by), fill="#3a3a3a", outline=O, width=max(1, lw // 2))
        ga, gb = sorted((X(u1), X(u1 + 20)))
        d.rectangle((ga, body_t + 50 * s, gb, body_b - 10 * s), fill="#1a1a1a")
    # locomotive
    la, lb = sorted((X(0), X(560)))
    nose = X(0)
    d.polygon([(X(40), body_t), (X(560), body_t), (X(560), body_b), (X(0), body_b), (X(0), body_t + 90 * s)], fill="#c0392b", outline=O, width=lw)
    d.polygon([(X(14), body_b - 120 * s), (X(560), body_b - 120 * s), (X(560), body_b - 80 * s), (X(4), body_b - 80 * s)], fill="#f4efe6")
    d.polygon([(X(44), body_t + 18 * s), (X(150), body_t + 18 * s), (X(150), body_t + 100 * s), (X(14), body_t + 100 * s)], fill="#1e2c40", outline="#f4efe6", width=max(1, int(4 * s)))
    d.line([(X(60), body_t + 32 * s), (X(110), body_t + 32 * s)], fill=(255, 255, 255, 160), width=max(1, int(5 * s)))
    for w in range(4):  # louvres
        wa, wb = sorted((X(230 + w * 80), X(280 + w * 80)))
        d.rectangle((wa, body_t + 40 * s, wb, body_t + 90 * s), fill="#6e7378", outline=O, width=max(1, lw // 2))
        for j in range(4):
            d.line([(wa + 3 * s, body_t + (50 + j * 10) * s), (wb - 3 * s, body_t + (50 + j * 10) * s)], fill="#4a4e52", width=max(1, int(2 * s)))
    d.ellipse((nose - 16 * s + b * 22 * s, body_t + 6 * s, nose + 16 * s + b * 22 * s, body_t + 34 * s), fill="#fff6c8", outline=O, width=max(1, lw // 2))
    for my in (body_b - 40 * s,):
        d.ellipse((nose + b * 8 * s - 9 * s, my - 9 * s, nose + b * 8 * s + 9 * s, my + 9 * s), fill="#ffe08a", outline=O, width=1)
    d.rectangle((la, body_t - 16 * s, lb, body_t), fill="#7d7f84", outline=O, width=max(1, lw // 2))  # roof
    px = X(400)
    d.line([(px - 40 * s, body_t - 16 * s), (px, by - 342 * s), (px + 40 * s, body_t - 16 * s)], fill="#333", width=max(2, int(5 * s)))
    d.line([(px - 30 * s, by - 342 * s), (px + 30 * s, by - 342 * s)], fill="#333", width=max(2, int(6 * s)))
    d.polygon([(X(0), body_b), (X(-26), by - 8 * s), (X(80), by - 8 * s), (X(80), body_b)], fill="#f2c230", outline=O, width=lw)  # pilot
    for j in range(3):
        d.line([(X(-14 + j * 26), body_b + 6 * s), (X(-2 + j * 26), by - 12 * s)], fill=O, width=max(2, int(6 * s)))
    for bu in (150, 420):
        bx = X(bu)
        d.rectangle((bx - 110 * s, body_b, bx + 110 * s, body_b + 24 * s), fill="#2b2b2b", outline=O, width=max(1, lw // 2))
        for wu in (-70, 0, 70):
            wx = bx + wu * s
            d.ellipse((wx - 28 * s, by - 56 * s, wx + 28 * s, by), fill="#3a3a3a", outline=O, width=max(1, lw // 2))
            d.ellipse((wx - 8 * s, by - 36 * s, wx + 8 * s, by - 20 * s), fill="#8a8a8a")
    if moving:
        for j in range(6):
            yy = body_t + (40 + j * 40) * s
            x0 = nose + b * ((t * 1500 + j * 260) % 2400) * s
            d.line([(x0, yy), (x0 + b * 220 * s, yy)], fill=(255, 255, 255, 90), width=max(2, int(4 * s)))


def floodwater(d, x, y, s, t, x0=0, x1=LW, alpha=215):
    """Muddy flood water from level y down (list it after the actors to sink their legs); matches c-lane-flood."""
    pts = [(xx, y + 7 * math.sin(xx / 70 + t * 2.4) + 3 * math.sin(xx / 23 - t * 4)) for xx in range(int(x0), int(x1) + 40, 40)]
    d.polygon(pts + [(x1, LH), (x0, LH)], fill=(110, 108, 86, alpha))
    d.line(pts, fill=(215, 210, 180, 200), width=4)
    rnd = random.Random(int(y))
    for _ in range(14):
        rx, ry = rnd.uniform(x0, x1), rnd.uniform(y + 30, LH - 10)
        w = 26 + (ry - y) * 0.2
        ph = (t * 0.6 + rnd.random()) % 1.0
        d.arc((rx - w * (0.6 + ph * 0.6), ry - 6, rx + w * (0.6 + ph * 0.6), ry + 6), 190, 350, fill=(225, 220, 190, int(150 * (1 - ph))), width=3)


def manhole(d, cx, cy, s, t, mode="swirl", lid=True):
    """An open manhole in a flooded lane. mode='swirl': only a slow whirlpool in the muddy water gives it away (leaves
    circling, a darker middle, the tilted iron lid's edge poking up); mode='hole': water drained enough to see the
    gaping round hole with a broken concrete rim and water pouring in."""
    lw = max(2, int(4 * s))
    if mode == "hole":
        d.ellipse((cx - 150 * s, cy - 50 * s, cx + 150 * s, cy + 50 * s), fill="#8b8577", outline=O, width=lw)
        d.ellipse((cx - 110 * s, cy - 34 * s, cx + 110 * s, cy + 34 * s), fill="#0c0c0c", outline=O, width=lw)
        for j in range(3):
            yy = cy - 10 * s + j * 14 * s
            d.line([(cx - 40 * s, yy), (cx + 40 * s, yy)], fill="#5a3a22", width=max(1, int(4 * s)))
        for a in range(0, 360, 45):
            aa = math.radians(a)
            px, py = cx + 112 * s * math.cos(aa), cy + 35 * s * math.sin(aa)
            if math.sin(aa) < 0.2:
                ph = (t * 3 + a / 45) % 1.0
                d.line([(px, py), (px * 0.85 + cx * 0.15, py + 12 * s + ph * 10 * s)], fill=(160, 200, 225, 220), width=max(2, int(7 * s)))
        d.polygon([(cx + 140 * s, cy - 20 * s), (cx + 190 * s, cy - 40 * s), (cx + 200 * s, cy + 6 * s), (cx + 150 * s, cy + 20 * s)], fill="#9a9488", outline=O)
    else:
        for j, (rx, a) in enumerate(((160, 60), (120, 90), (80, 130), (40, 170))):
            d.ellipse((cx - rx * s, cy - rx * 0.3 * s, cx + rx * s, cy + rx * 0.3 * s), fill=(40, 38, 28, a))
        for j in range(10):
            a = t * (2.6 + j * 0.15) + j * 0.63
            r = (30 + j * 13) * s
            d.arc((cx - r, cy - r * 0.3, cx + r, cy + r * 0.3), math.degrees(a) % 360, (math.degrees(a) + 70) % 360,
                  fill=(225, 220, 190, 170), width=max(2, int(4 * s)))
        for j in range(3):
            a = t * 2.2 + j * 2.1
            r = (60 + j * 30) * s
            lx, ly = cx + r * math.cos(a), cy + r * 0.3 * math.sin(a)
            d.ellipse((lx - 12 * s, ly - 5 * s, lx + 12 * s, ly + 5 * s), fill=(70, 120, 50, 230), outline=O, width=1)
        if lid:
            d.chord((cx + 90 * s, cy - 70 * s, cx + 230 * s, cy + 10 * s), 180, 360, fill="#3a3a3a", outline=O, width=lw)
            for j in range(4):
                xx = cx + (110 + j * 30) * s
                d.line([(xx, cy - 30 * s - 20 * s * math.sin((j + 0.5) / 4 * math.pi)), (xx, cy - 30 * s)], fill="#555", width=max(1, int(3 * s)))


def warn_stick(d, cx, by, s, t):
    """A bamboo stick planted in an open manhole with a red cloth tied at the top: the neighbours' warning."""
    lw = max(2, int(4 * s))
    d.line([(cx, by), (cx + 12 * s, by - 380 * s)], fill=O, width=max(3, int(18 * s)))
    d.line([(cx, by), (cx + 12 * s, by - 380 * s)], fill="#c8a04a", width=max(2, int(11 * s)))
    for k in range(1, 5):
        yy = by - k * 80 * s
        d.line([(cx - 6 * s + k * 2.4 * s, yy), (cx + 8 * s + k * 2.4 * s, yy)], fill="#8a6a2a", width=max(1, int(4 * s)))
    wave = 10 * s * math.sin(t * 6)
    top = by - 370 * s
    d.polygon([(cx + 12 * s, top), (cx + 130 * s, top + 16 * s + wave), (cx + 120 * s, top + 70 * s + wave), (cx + 10 * s, top + 64 * s)],
              fill="#d32f2f", outline=O, width=lw)
    d.line([(cx + 30 * s, top + 24 * s), (cx + 110 * s, top + 34 * s + wave)], fill="#ff6a5a", width=max(1, int(4 * s)))


def register(Lmod):
    global L
    L = Lmod
    L._BG.update({"c-utility": bg_utility, "c-utility-night": lambda: bg_utility(True),
                  "c-crossing": bg_crossing, "c-crossing-dusk": lambda: bg_crossing(True),
                  "c-lane-flood": bg_lane_flood})
    L._FG.update({"c-crossing-board": fg_crossing_board, "c-crossing-board-dusk": lambda: fg_crossing_board(True)})
    L.LPROPS.update({"c-spark": spark, "c-mcb": mcb_box, "c-mat": doormat, "c-tea-table": tea_table, "c-sink": sink,
                     "c-ice-butter": ice_butter, "c-clingfilm": clingfilm, "c-scooter": scooter, "c-scooter-rear": scooter_rear, "c-dupatta-flow": dupatta_flow,
                     "c-train": train, "c-floodwater": floodwater, "c-manhole": manhole, "c-warn-stick": warn_stick})
