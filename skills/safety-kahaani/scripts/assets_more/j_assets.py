"""Batch j assets (RK-82..86): Diwali bedroom + ceiling fan + step ladder + switchboard, Goa beach, phone story / chat
screens, newspaper pile + padlock, railway platform + train coach, highway verge with crash barrier, highway seen from
behind (truck driver's view) and a warning triangle. All names start with "j-"."""
import math
import random

from PIL import Image, ImageDraw

LW, LH = 1920, 1080


def _grad(d, x0, y0, x1, y1, top, bottom):
    """Vertical gradient between two (r, g, b) colours."""
    h = max(1, y1 - y0)
    for i in range(int(h)):
        k = i / h
        c = tuple(int(top[j] + (bottom[j] - top[j]) * k) for j in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c, width=2)


def _rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _mix(c1, c2, k):
    a, b = _rgb(c1) if isinstance(c1, str) else c1, _rgb(c2) if isinstance(c2, str) else c2
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def register(L):
    E = L.E
    F = E.F

    # ============================================================== backgrounds
    def bg_bedroom(night=False):
        """Bedroom on Diwali-cleaning day: plastered wall with a wash of window light, ceiling band, double bed with a
        carved headboard, steel almirah, curtained window, half-open door with the switchboard beside it (low, at a
        child's reach), rangoli, a jhadu and a bucket waiting, fairy lights along the cornice."""
        im = Image.new("RGB", (LW, LH))
        d = ImageDraw.Draw(im, "RGBA")
        wall_t, wall_b = ((232, 214, 178), (214, 190, 150)) if not night else ((96, 84, 104), (78, 66, 88))
        _grad(d, 0, 0, LW, 790, wall_t, wall_b)
        d.rectangle((0, 0, LW, 54), fill=_mix(wall_t, (255, 255, 255), 0.35))  # ceiling band
        d.rectangle((0, 54, LW, 66), fill=_mix(wall_t, (0, 0, 0), 0.18))  # cornice
        d.line([(0, 66), (LW, 66)], fill=(0, 0, 0, 60), width=3)
        # fairy lights along the cornice
        for i, x in enumerate(range(20, LW, 46)):
            y = 84 + 10 * math.sin(x / 70)
            d.line([(x, y), (x + 46, 84 + 10 * math.sin((x + 46) / 70))], fill=(60, 50, 40), width=2)
            col = [(255, 210, 80), (255, 110, 90), (120, 220, 120), (110, 170, 255)][i % 4]
            d.ellipse((x - 6, y, x + 6, y + 14), fill=col, outline=(40, 30, 20))
        # window (right) with light pouring in
        wx0, wy0, wx1, wy1 = 1440, 170, 1800, 560
        sky = ((160, 210, 240), (210, 235, 250)) if not night else ((14, 22, 52), (30, 44, 90))
        _grad(d, wx0, wy0, wx1, wy1, *sky)
        if not night:
            for bx, bw, bh in ((1460, 90, 150), (1570, 70, 210), (1660, 120, 120)):
                d.rectangle((bx, wy1 - bh, bx + bw, wy1), fill=(196, 190, 176), outline=(140, 134, 120), width=3)
                for yy in range(wy1 - bh + 16, wy1 - 10, 30):
                    d.rectangle((bx + 12, yy, bx + 24, yy + 12), fill=(150, 170, 190))
            d.polygon([(wx0, wy1), (wx1, wy1), (wx1 - 380, 1000), (wx0 - 520, 1000)], fill=(255, 245, 200, 34))
        d.rectangle((wx0, wy0, wx1, wy1), outline=(70, 52, 36), width=14)
        d.line([((wx0 + wx1) / 2, wy0), ((wx0 + wx1) / 2, wy1)], fill=(70, 52, 36), width=10)
        for k in range(1, 6):  # grill bars
            d.line([(wx0, wy0 + k * 65), (wx1, wy0 + k * 65)], fill=(60, 60, 64), width=4)
        d.rectangle((wx0 - 30, wy1, wx1 + 30, wy1 + 22), fill=(190, 180, 166), outline=(90, 80, 70), width=3)  # sill
        d.rectangle((wx0 - 40, 140, wx1 + 40, 172), fill=(120, 40, 60))  # curtain rod/pelmet
        for cx0, cx1 in ((wx0 - 50, wx0 + 40), (wx1 - 40, wx1 + 50)):
            d.rectangle((cx0, 160, cx1, 600), fill=(168, 52, 78))
            for fx in range(int(cx0) + 14, int(cx1), 22):
                d.line([(fx, 165), (fx, 598)], fill=(130, 36, 58), width=4)
        # diya on the sill
        d.chord((1600, 556, 1650, 590), 0, 180, fill=(190, 100, 40), outline=(80, 40, 10), width=2)
        d.ellipse((1618, 540, 1632, 562), fill=(255, 200, 60))
        # steel almirah (far right corner)
        d.rectangle((1820, 260, 1920, 800), fill=(150, 156, 166), outline=(60, 64, 70), width=6)
        # half-open door (left)
        d.rectangle((60, 190, 400, 800), fill=(70, 50, 34))  # dark gap of the next room
        d.polygon([(60, 190), (250, 220), (250, 790), (60, 800)], fill=(132, 84, 46), outline=(40, 26, 14), width=6)
        d.polygon([(90, 250), (225, 268), (225, 480), (90, 470)], outline=(100, 62, 32), width=5)
        d.polygon([(90, 520), (225, 530), (225, 750), (90, 760)], outline=(100, 62, 32), width=5)
        d.ellipse((205, 500, 225, 520), fill=(214, 184, 74), outline=(40, 30, 10), width=2)
        d.rectangle((44, 176, 416, 196), fill=(92, 60, 34))  # frame top
        d.rectangle((400, 190, 418, 800), fill=(92, 60, 34))
        # toran over the door
        for k in range(14):
            x = 70 + k * 25
            d.polygon([(x, 198), (x + 22, 198), (x + 11, 226)], fill=(60, 150, 60) if k % 2 else (240, 150, 30))
        # wall calendar + photo
        d.rectangle((560, 210, 690, 380), fill=(246, 240, 226), outline=(60, 50, 40), width=4)
        d.rectangle((570, 220, 680, 290), fill=(220, 120, 60))
        d.text((625, 330), "NOV", font=F("ariblk.ttf", 30), fill=(160, 40, 40), anchor="mm")
        d.rectangle((1180, 240, 1320, 340), fill=(200, 164, 106), outline=(60, 40, 20), width=7)
        d.rectangle((1196, 256, 1304, 324), fill=(150, 180, 200))
        # skirting + floor tiles in perspective
        d.rectangle((0, 780, LW, 800), fill=(150, 126, 96))
        fl_t, fl_b = ((200, 186, 164), (170, 154, 132)) if not night else ((84, 74, 80), (64, 56, 62))
        _grad(d, 0, 800, LW, LH, fl_t, fl_b)
        for k in range(-12, 14):
            d.line([(960 + k * 130, 800), (960 + k * 330, LH)], fill=(0, 0, 0, 34), width=3)
        for y in (830, 875, 935, 1010):
            d.line([(0, y), (LW, y)], fill=(0, 0, 0, 34), width=3)
        # rangoli near the door
        rx, ry = 330, 960
        for r, c in ((120, (230, 60, 90)), (92, (250, 190, 40)), (64, (60, 160, 230)), (36, (250, 250, 250))):
            d.ellipse((rx - r * 1.6, ry - r * 0.45, rx + r * 1.6, ry + r * 0.45), fill=c)
        # bed: headboard, mattress, front panel, legs
        d.rounded_rectangle((600, 470, 1380, 720), 40, fill=(110, 66, 34), outline=(40, 22, 10), width=7)
        d.rounded_rectangle((640, 500, 1340, 700), 30, outline=(80, 46, 20), width=6)
        for kx in (760, 990, 1220):
            d.ellipse((kx - 40, 560, kx + 40, 640), outline=(80, 46, 20), width=5)
        d.rounded_rectangle((570, 690, 1410, 790), 26, fill=(236, 232, 222), outline=(60, 54, 46), width=6)  # mattress
        d.polygon([(570, 730), (1410, 730), (1420, 800), (560, 800)], fill=(70, 110, 170), outline=(30, 40, 70), width=5)  # bedsheet drape
        for kx in range(600, 1400, 70):
            d.ellipse((kx, 752, kx + 30, 770), fill=(240, 200, 80))
        d.ellipse((640, 676, 800, 720), fill=(250, 248, 240), outline=(80, 70, 60), width=4)  # pillows
        d.ellipse((1180, 676, 1340, 720), fill=(250, 248, 240), outline=(80, 70, 60), width=4)
        d.rectangle((560, 800, 1420, 900), fill=(120, 72, 36), outline=(40, 22, 10), width=7)  # front panel
        d.line([(580, 812), (1400, 812)], fill=(160, 104, 60), width=4)
        d.rectangle((560, 900, 610, 940), fill=(90, 52, 24), outline=(40, 22, 10), width=4)
        d.rectangle((1370, 900, 1420, 940), fill=(90, 52, 24), outline=(40, 22, 10), width=4)
        d.ellipse((520, 925, 1460, 975), fill=(0, 0, 0, 50))  # shadow under the bed
        # jhadu leaning on the almirah + bucket with a cloth
        d.line([(1700, 960), (1770, 640)], fill=(200, 160, 90), width=8)
        d.polygon([(1690, 940), (1720, 940), (1735, 1010), (1660, 1010)], fill=(190, 150, 80), outline=(100, 70, 30), width=3)
        d.polygon([(1520, 900), (1620, 900), (1608, 1010), (1532, 1010)], fill=(40, 120, 200), outline=(20, 50, 90), width=4)
        d.ellipse((1516, 890, 1624, 912), fill=(30, 90, 150), outline=(20, 50, 90), width=3)
        d.polygon([(1560, 896), (1600, 880), (1606, 950), (1580, 940)], fill=(220, 210, 190))
        if night:
            d.rectangle((0, 0, LW, LH), fill=(10, 14, 40, 40))
        return im

    def bg_goa(sunset=False):
        """A Goa beach: sky gradient, sea with wave lines and glints, wet and dry sand, two leaning coconut palms, a
        thatched shack with a sign and a striped umbrella with sunbeds."""
        im = Image.new("RGB", (LW, LH))
        d = ImageDraw.Draw(im, "RGBA")
        if sunset:
            _grad(d, 0, 0, LW, 520, (64, 44, 110), (250, 150, 90))
            d.ellipse((1180, 380, 1340, 540), fill=(255, 214, 120))
            sea_t, sea_b = (200, 120, 110), (60, 70, 120)
        else:
            _grad(d, 0, 0, LW, 520, (90, 170, 235), (196, 230, 250))
            for cx, cy in ((300, 140), (900, 90), (1500, 170)):
                for dx, r in ((-60, 46), (0, 64), (60, 50), (110, 36)):
                    d.ellipse((cx + dx - r, cy - r * 0.7, cx + dx + r, cy + r * 0.7), fill=(255, 255, 255, 220))
            sea_t, sea_b = (40, 140, 190), (40, 170, 200)
        _grad(d, 0, 520, LW, 720, sea_t, sea_b)
        rnd = random.Random(5)
        for _ in range(60):
            x, y = rnd.randint(0, LW), rnd.randint(530, 710)
            d.line([(x, y), (x + rnd.randint(20, 60), y)], fill=(255, 255, 255, 90), width=2)
        if sunset:
            for k in range(10):
                y = 530 + k * 18
                d.line([(1260 - 60 + k * 3, y), (1260 + 60 - k * 3, y)], fill=(255, 210, 130, 160), width=4)
        d.polygon([(0, 700), (LW, 690), (LW, 740), (0, 750)], fill=(250, 250, 250, 200))  # surf
        sand_t, sand_b = ((226, 200, 150), (240, 218, 170)) if not sunset else ((190, 140, 110), (214, 166, 126))
        d.polygon([(0, 740), (LW, 730), (LW, 790), (0, 800)], fill=_mix(sand_t, (120, 100, 80), 0.25))  # wet sand
        _grad(d, 0, 790, LW, LH, sand_t, sand_b)
        d.polygon([(0, 790), (LW, 782), (LW, 792), (0, 800)], fill=_mix(sand_t, (120, 100, 80), 0.25))
        for _ in range(140):
            x, y = rnd.randint(0, LW), rnd.randint(800, LH)
            d.ellipse((x, y, x + 4, y + 3), fill=(170, 140, 100, 120))
        # shack (left)
        d.rectangle((90, 520, 520, 800), fill=(150, 100, 58), outline=(60, 36, 18), width=6)
        for x in range(100, 520, 26):
            d.line([(x, 524), (x, 796)], fill=(120, 78, 42), width=3)
        d.polygon([(40, 540), (300, 380), (570, 540)], fill=(196, 160, 90), outline=(90, 66, 30), width=6)
        for k in range(14):
            x = 60 + k * 36
            d.line([(x, 540), (x + 12, 560)], fill=(150, 116, 60), width=4)
        d.rectangle((170, 600, 440, 680), fill=(30, 110, 140), outline=(250, 240, 210), width=5)
        d.text((305, 640), "SUNSET SHACK", font=F("ariblk.ttf", 30), fill=(255, 240, 200), anchor="mm")
        # umbrella + sunbeds (right)
        ux, uy = 1460, 600
        d.line([(ux, uy), (ux + 10, 860)], fill=(90, 70, 50), width=8)
        cols = [(230, 60, 60), (250, 250, 240)]
        for k in range(6):
            a0, a1 = math.pi + k * math.pi / 6, math.pi + (k + 1) * math.pi / 6
            d.polygon([(ux, uy - 40), (ux + 220 * math.cos(a0), uy + 60 + 80 * math.sin(a0) * 0.6),
                       (ux + 220 * math.cos(a1), uy + 60 + 80 * math.sin(a1) * 0.6)], fill=cols[k % 2], outline=(80, 30, 30), width=3)
        for bx in (1300, 1560):
            d.polygon([(bx, 880), (bx + 190, 880), (bx + 220, 840), (bx + 30, 840)], fill=(250, 250, 250), outline=(90, 90, 90), width=4)
            d.polygon([(bx + 150, 840), (bx + 220, 840), (bx + 250, 780), (bx + 190, 776)], fill=(60, 140, 200), outline=(30, 60, 90), width=4)
            d.line([(bx + 10, 880), (bx + 10, 910)], fill=(90, 90, 90), width=5)
            d.line([(bx + 180, 880), (bx + 180, 910)], fill=(90, 90, 90), width=5)
        # palms
        for base_x, lean, seed in ((700, 1, 1), (1800, -1, 2)):
            pts = [(base_x + lean * (60 * (k / 10) ** 2) * 3, 900 - k * 52) for k in range(11)]
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                d.line([(x0, y0), (x1, y1)], fill=(120, 86, 50), width=30)
                d.line([(x0 - 12, y0), (x0 + 12, y0 - 6)], fill=(90, 62, 34), width=4)
            tx, ty = pts[-1]
            for a in range(0, 360, 40):
                r = math.radians(a + seed * 13)
                ex, ey = tx + 230 * math.cos(r), ty + 90 * math.sin(r) + 70
                mx, my = (tx + ex) / 2, min(ty, ey) - 50
                leaf = [(tx, ty), (mx, my), (ex, ey), (mx, my + 30)]
                d.polygon(leaf, fill=(46, 130, 60) if not sunset else (30, 70, 50), outline=(20, 60, 30), width=3)
            for cxx in (-18, 10, 0):
                d.ellipse((tx + cxx - 16, ty + 10, tx + cxx + 16, ty + 42), fill=(110, 80, 30), outline=(50, 30, 10), width=2)
        return im

    def bg_platform(night=False, name=("चंदनपुर जं.", "CHANDANPUR JN.")):
        """Railway platform, camera on the near platform: far platform with a tin canopy on columns, station-name board,
        two tracks on ballast with sleepers, then our platform's edge, yellow safety line and paver tiles."""
        im = Image.new("RGB", (LW, LH))
        d = ImageDraw.Draw(im, "RGBA")
        if night:
            _grad(d, 0, 0, LW, 300, (12, 16, 40), (40, 46, 80))
        else:
            _grad(d, 0, 0, LW, 300, (150, 196, 230), (214, 228, 238))
        # far platform building + canopy
        d.rectangle((0, 170, LW, 470), fill=(190, 150, 110) if not night else (90, 70, 60))
        for x in range(40, LW, 260):
            d.rounded_rectangle((x, 250, x + 150, 440), 60, fill=(120, 80, 54) if not night else (40, 30, 26))
            d.rounded_rectangle((x + 14, 266, x + 136, 440), 52, fill=(80, 56, 40) if not night else (240, 200, 120))
        d.polygon([(0, 120), (LW, 120), (LW, 196), (0, 196)], fill=(150, 160, 168) if not night else (70, 74, 82))
        for x in range(0, LW, 40):
            d.line([(x, 122), (x, 194)], fill=(0, 0, 0, 40), width=2)
        d.rectangle((0, 190, LW, 204), fill=(110, 40, 40))
        for x in range(80, LW, 320):
            d.rectangle((x, 200, x + 22, 470), fill=(70, 80, 90), outline=(30, 30, 30), width=3)
        # station name board (yellow, black text: Hindi + English)
        d.rectangle((700, 214, 1220, 330), fill=(250, 210, 40), outline=(20, 20, 20), width=8)
        d.text((960, 248), name[0], font=F("Nirmala.ttc", 42), fill=(20, 20, 20), anchor="mm")
        d.text((960, 300), name[1], font=F("ariblk.ttf", 40), fill=(20, 20, 20), anchor="mm")
        d.line([(760, 330), (760, 470)], fill=(40, 40, 40), width=8)
        d.line([(1160, 330), (1160, 470)], fill=(40, 40, 40), width=8)
        # clock + lamps
        d.ellipse((1480, 230, 1560, 310), fill=(245, 245, 240), outline=(20, 20, 20), width=6)
        d.line([(1520, 270), (1520, 244)], fill=(20, 20, 20), width=5)
        d.line([(1520, 270), (1540, 280)], fill=(20, 20, 20), width=5)
        if night:
            for x in range(200, LW, 320):
                d.polygon([(x - 120, 470), (x + 120, 470), (x + 30, 206), (x - 30, 206)], fill=(255, 230, 160, 30))
        # far platform top + edge
        d.rectangle((0, 470, LW, 500), fill=(170, 166, 156) if not night else (80, 78, 76))
        d.rectangle((0, 494, LW, 504), fill=(240, 200, 40))
        d.rectangle((0, 504, LW, 530), fill=(120, 116, 108) if not night else (60, 58, 56))
        # ballast + two tracks
        _grad(d, 0, 530, LW, 760, (110, 104, 98) if not night else (50, 48, 48), (130, 122, 114) if not night else (60, 58, 56))
        rnd = random.Random(3)
        for _ in range(900):
            x, y = rnd.randint(0, LW), rnd.randint(532, 758)
            g = rnd.randint(70, 160) if not night else rnd.randint(30, 80)
            d.ellipse((x, y, x + 6, y + 4), fill=(g, g - 4, g - 8))
        for ty, sh in ((560, 14), (650, 20)):
            for x in range(-20, LW, 46):
                d.polygon([(x, ty), (x + 30, ty), (x + 38, ty + sh + 12), (x + 8, ty + sh + 12)], fill=(96, 84, 74) if not night else (44, 38, 34))
            for ry in (ty + 2, ty + sh + 4):
                d.rectangle((0, ry, LW, ry + 7), fill=(190, 190, 196) if not night else (120, 120, 126))
                d.line([(0, ry + 7), (LW, ry + 7)], fill=(60, 50, 44), width=3)
        # our platform: edge face, coping, yellow line, pavers
        d.rectangle((0, 742, LW, 770), fill=(150, 146, 136) if not night else (74, 72, 70))
        d.rectangle((0, 760, LW, 776), fill=(208, 204, 196) if not night else (110, 108, 104))  # white coping
        pt, pb = ((196, 186, 170), (172, 162, 146)) if not night else ((96, 92, 88), (76, 72, 70))
        _grad(d, 0, 776, LW, LH, pt, pb)
        d.rectangle((0, 800, LW, 828), fill=(244, 200, 30) if not night else (190, 156, 30))  # yellow safety line
        for x in range(0, LW, 22):
            for yy in (806, 818):
                d.ellipse((x + 6, yy - 3, x + 12, yy + 3), fill=(0, 0, 0, 40))
        for y in range(850, LH, 46):
            d.line([(0, y), (LW, y)], fill=(0, 0, 0, 30), width=2)
            off = 0 if (y // 46) % 2 else 60
            for x in range(off, LW, 120):
                d.line([(x, y), (x, y + 46)], fill=(0, 0, 0, 26), width=2)
        if night:
            d.rectangle((0, 0, LW, LH), fill=(8, 10, 30, 50))
        return im

    def bg_highway_verge(dusk=False):
        """Night highway seen from the grass verge: far trees, opposite carriageway with oncoming lights, shrub median,
        our two lanes with dashed lines and a yellow edge line, paved shoulder, a galvanised W-beam crash barrier on
        posts, and the grass verge (where people wait) with tufts and a kilometre stone."""
        im = Image.new("RGB", (LW, LH))
        d = ImageDraw.Draw(im, "RGBA")
        _grad(d, 0, 0, LW, 420, (4, 6, 16), (20, 28, 56) if not dusk else (70, 60, 90))
        rnd = random.Random(8)
        for _ in range(70):
            x, y = rnd.randint(0, LW), rnd.randint(0, 300)
            d.point((x, y), fill=(220, 220, 255))
        for i in range(30):  # tree line
            x, h = rnd.randint(-80, LW + 80), rnd.randint(90, 200)
            d.ellipse((x - h * 0.6, 420 - h, x + h * 0.6, 440), fill=(8, 12, 20))
        d.rectangle((0, 420, LW, 450), fill=(10, 14, 18))
        # opposite carriageway
        d.rectangle((0, 450, LW, 520), fill=(34, 36, 44))
        for x in range(0, LW, 160):
            d.rectangle((x, 482, x + 80, 487), fill=(150, 150, 150))
        for x in (260, 330, 1240, 1300):
            d.ellipse((x - 10, 474, x + 10, 490), fill=(255, 246, 210))
            d.ellipse((x - 40, 466, x + 40, 498), fill=(255, 246, 210, 30))
        # median with shrubs
        d.rectangle((0, 520, LW, 548), fill=(40, 42, 40))
        for x in range(-20, LW, 70):
            d.ellipse((x, 498, x + 80, 544), fill=(16, 34, 20), outline=(8, 18, 10), width=2)
        d.rectangle((0, 546, LW, 552), fill=(220, 200, 60))
        # our carriageway (two lanes)
        _grad(d, 0, 552, LW, 760, (40, 42, 52), (52, 54, 64))
        for x in range(0, LW, 240):
            d.rectangle((x, 648, x + 130, 656), fill=(210, 210, 210))
        for x in range(60, LW, 240):
            d.ellipse((x, 650, x + 12, 656), fill=(255, 140, 60))  # road studs
        d.rectangle((0, 738, LW, 746), fill=(230, 200, 50))  # yellow edge line
        # paved shoulder
        d.rectangle((0, 746, LW, 800), fill=(60, 60, 64))
        for _ in range(300):
            x, y = rnd.randint(0, LW), rnd.randint(748, 798)
            d.point((x, y), fill=(80, 80, 86))
        # grass verge
        _grad(d, 0, 800, LW, LH, (20, 34, 18), (28, 48, 24))
        for _ in range(500):
            x, y = rnd.randint(0, LW), rnd.randint(830, LH)
            h = rnd.randint(8, 22)
            d.line([(x, y), (x + rnd.randint(-5, 5), y - h)], fill=(40, 70, 34), width=2)
        # W-beam crash barrier: posts behind, beam with two ridges, reflectors
        for x in range(30, LW, 150):
            d.rectangle((x, 770, x + 16, 880), fill=(120, 126, 132), outline=(30, 30, 34), width=3)
            d.rectangle((x + 10, 772, x + 16, 880), fill=(80, 84, 90))
        d.rectangle((0, 786, LW, 840), fill=(170, 176, 182), outline=(40, 42, 46), width=4)
        d.rectangle((0, 796, LW, 808), fill=(210, 216, 222))
        d.rectangle((0, 818, LW, 830), fill=(120, 126, 132))
        for x in range(30, LW, 150):
            d.ellipse((x - 2, 806, x + 18, 820), fill=(70, 74, 80))  # bolts
            d.rectangle((x - 4, 790, x + 20, 800), fill=(255, 210, 60))  # amber reflector
        d.line([(0, 842), (LW, 842)], fill=(0, 0, 0, 90), width=6)
        # km stone on the verge
        d.rounded_rectangle((1690, 860, 1780, 950), 12, fill=(240, 240, 236), outline=(20, 20, 20), width=4)
        d.chord((1690, 826, 1780, 896), 180, 360, fill=(230, 160, 30), outline=(20, 20, 20), width=4)
        d.text((1735, 878), "NH 44", font=F("ariblk.ttf", 16), fill=(20, 20, 20), anchor="mm")
        d.text((1735, 916), "36", font=F("ariblk.ttf", 30), fill=(20, 20, 20), anchor="mm")
        return im

    def bg_highway_rear():
        """The highway at night from behind, at a truck driver's eye height: lanes converging to a vanishing point,
        dashed lane line, yellow edge line, crash barrier and verge on the left, median shrubs on the right, faint
        distant tail lights and a wash of our own headlights on the tarmac."""
        im = Image.new("RGB", (LW, LH))
        d = ImageDraw.Draw(im, "RGBA")
        vx, vy = 1020, 440
        _grad(d, 0, 0, LW, vy, (4, 6, 14), (22, 28, 52))
        rnd = random.Random(12)
        for _ in range(50):
            d.point((rnd.randint(0, LW), rnd.randint(0, 340)), fill=(210, 210, 240))
        for i in range(34):
            x, h = rnd.randint(-60, LW + 60), rnd.randint(40, 120)
            d.ellipse((x - h * 0.7, vy - h, x + h * 0.7, vy + 14), fill=(8, 12, 18))
        d.rectangle((0, vy, LW, LH), fill=(16, 26, 16))  # ground
        # road surface
        d.polygon([(vx - 30, vy), (vx + 40, vy), (LW + 500, LH), (-300, LH)], fill=(38, 40, 48))
        # median (right)
        d.polygon([(vx + 40, vy), (vx + 60, vy), (LW + 900, LH), (LW + 500, LH)], fill=(30, 36, 30))
        for k in range(12):
            f = (k / 12) ** 2
            x = vx + 52 + (LW + 700 - vx) * f
            y = vy + (LH - vy) * f
            r = 6 + 90 * f
            d.ellipse((x - r, y - r * 1.2, x + r, y + r * 0.3), fill=(14, 30, 18), outline=(6, 14, 8), width=2)
        # lane dashes (centre line between our two lanes)
        for k in range(14):
            f0, f1 = (k / 14) ** 2, ((k + 0.45) / 14) ** 2
            x0, y0 = vx + 5 + (960 - vx) * f0 * 1.0, vy + (LH - vy) * f0
            x1, y1 = vx + 5 + (960 - vx) * f1 * 1.0, vy + (LH - vy) * f1
            w0, w1 = 1 + 10 * f0, 1 + 10 * f1
            d.polygon([(x0 - w0, y0), (x0 + w0, y0), (x1 + w1, y1), (x1 - w1, y1)], fill=(210, 210, 210))
        # yellow edge lines
        d.line([(vx - 26, vy), (-200, LH)], fill=(220, 190, 50), width=10)
        d.line([(vx + 36, vy), (LW + 420, LH)], fill=(220, 190, 50), width=8)
        # left shoulder + barrier
        d.polygon([(vx - 30, vy), (vx - 26, vy), (-200, LH), (-700, LH)], fill=(48, 48, 52))
        for k in range(16):
            f = (k / 16) ** 2
            x = vx - 40 - (vx + 760) * f
            y = vy + (LH - vy) * f
            h = 4 + 140 * f
            d.rectangle((x - 1 - 6 * f, y - h, x + 1 + 6 * f, y), fill=(110, 116, 122))
            d.rectangle((x - 2 - 8 * f, y - h, x + 2 + 8 * f, y - h + 4 + 14 * f), fill=(255, 200, 60))
        top_pts, bot_pts = [], []
        for k in range(0, 17):
            f = (k / 16) ** 2
            x = vx - 40 - (vx + 760) * f
            y = vy + (LH - vy) * f - (4 + 140 * f)
            top_pts.append((x, y))
            bot_pts.append((x, y + 3 + 46 * f))
        d.polygon(top_pts + bot_pts[::-1], fill=(170, 176, 182), outline=(60, 62, 66))
        mid = [(x, y + (b - y) * 0.45) for (x, y), (_, b) in zip(top_pts, bot_pts)]
        d.line(mid, fill=(214, 220, 226), width=3)
        # distant tail lights
        for x in (vx - 8, vx + 6):
            d.ellipse((x - 3, vy + 6, x + 3, vy + 10), fill=(255, 60, 40))
        # our headlights' wash on the road
        for k in range(8):
            a = 10 + k * 3
            d.polygon([(560 - k * 40, LH), (1460 + k * 40, LH), (1100 - k * 20, 640 + k * 30), (900 + k * 20, 640 + k * 30)], fill=(255, 246, 210, a))
        return im

    L._BG["j-bedroom"] = bg_bedroom
    L._BG["j-bedroom-night"] = lambda: bg_bedroom(True)
    L._BG["j-goa"] = bg_goa
    L._BG["j-goa-sunset"] = lambda: bg_goa(True)
    L._BG["j-platform"] = bg_platform
    L._BG["j-platform-night"] = lambda: bg_platform(True)
    L._BG["j-ramgarh-night"] = lambda: bg_platform(True, ("रामगढ़", "RAMGARH"))
    L._BG["j-highway-verge"] = bg_highway_verge
    L._BG["j-highway-rear"] = bg_highway_rear

    def bg_coach(night=False):
        """Inside a sleeper coach, looking across one bay: lower berths facing each other (blue rexine), middle and
        upper berths with chains, the barred window with countryside rushing past, a wall fan, a reading light, the red
        alarm-chain handle with its warning plate, and the aisle floor."""
        im = Image.new("RGB", (LW, LH))
        d = ImageDraw.Draw(im, "RGBA")
        _grad(d, 0, 0, LW, 820, (196, 200, 190) if not night else (110, 112, 112), (176, 180, 170) if not night else (90, 92, 92))
        d.rectangle((0, 0, LW, 60), fill=(220, 222, 214) if not night else (130, 132, 130))
        # window with the outside rushing past
        wx0, wy0, wx1, wy1 = 640, 240, 1280, 600
        if night:
            _grad(d, wx0, wy0, wx1, wy1, (10, 14, 34), (24, 30, 60))
            for k in range(6):
                d.ellipse((wx0 + 60 + k * 100, 520, wx0 + 66 + k * 100, 526), fill=(255, 220, 140))
        else:
            _grad(d, wx0, wy0, wx1, wy1, (150, 200, 236), (210, 232, 244))
            d.rectangle((wx0, 470, wx1, wy1), fill=(110, 160, 80))
            for k in range(9):
                x = wx0 + 20 + k * 75
                d.ellipse((x - 40, 420, x + 40, 490), fill=(60, 120, 60))
            for k in range(14):  # speed streaks
                y = 480 + k * 8
                d.line([(wx0 + (k * 97) % 600, y), (wx0 + (k * 97) % 600 + 120, y)], fill=(230, 240, 220, 120), width=3)
        d.rectangle((wx0, wy0, wx1, wy1), outline=(80, 84, 90), width=16)
        for k in range(1, 8):
            d.line([(wx0, wy0 + k * 45), (wx1, wy0 + k * 45)], fill=(150, 154, 160), width=6)
        d.rectangle((wx0 - 30, wy1, wx1 + 30, wy1 + 26), fill=(120, 124, 130), outline=(60, 62, 66), width=3)
        # alarm chain handle + plate (above the window)
        d.rectangle((900, 150, 1020, 190), fill=(250, 250, 240), outline=(30, 30, 30), width=3)
        d.text((960, 170), "ALARM CHAIN", font=F("ariblk.ttf", 18), fill=(200, 30, 30), anchor="mm")
        d.rounded_rectangle((930, 196, 990, 222), 8, fill=(210, 30, 30), outline=(30, 30, 30), width=3)
        d.text((960, 120), "Bina karan kheenchna dandniya apraadh", font=F("arialbd.ttf", 18), fill=(60, 60, 60), anchor="mm")
        # wall fan + light
        d.ellipse((1400, 120, 1520, 240), fill=(90, 94, 100), outline=(30, 30, 30), width=4)
        for a in range(0, 360, 30):
            r = math.radians(a)
            d.line([(1460, 180), (1460 + 56 * math.cos(r), 180 + 56 * math.sin(r))], fill=(160, 164, 170), width=3)
        d.ellipse((1446, 166, 1474, 194), fill=(60, 62, 66))
        d.rounded_rectangle((420, 150, 520, 190), 10, fill=(240, 240, 220), outline=(40, 40, 40), width=3)
        # upper berths (left + right) with chains
        for x0, x1 in ((0, 560), (1360, LW)):
            d.rectangle((x0, 250, x1, 300), fill=(40, 80, 150), outline=(20, 30, 60), width=5)
            d.rectangle((x0, 296, x1, 312), fill=(120, 124, 130))
            d.rectangle((x0, 470, x1, 512), fill=(40, 80, 150), outline=(20, 30, 60), width=5)  # middle berth (folded down)
            d.rectangle((x0, 508, x1, 522), fill=(120, 124, 130))
            cx = x1 - 30 if x0 == 0 else x0 + 30
            for y in range(312, 470, 18):
                d.ellipse((cx - 6, y, cx + 6, y + 16), outline=(80, 80, 86), width=3)
        # lower berths
        for x0, x1 in ((0, 600), (1320, LW)):
            d.rounded_rectangle((x0 - 20, 560, x1, 780), 24, fill=(40, 90, 170), outline=(20, 30, 60), width=6)  # backrest
            d.rounded_rectangle((x0 - 20, 760, x1 + 20, 860), 20, fill=(50, 104, 190), outline=(20, 30, 60), width=6)  # seat
            d.line([(x0, 800), (x1, 800)], fill=(30, 70, 140), width=4)
            d.rectangle((x0, 860, x1, 960), fill=(90, 94, 100), outline=(40, 40, 44), width=4)
        # small table under the window
        d.rectangle((760, 640, 1160, 670), fill=(120, 124, 130), outline=(50, 50, 54), width=4)
        d.polygon([(900, 670), (1020, 670), (980, 760), (940, 760)], fill=(100, 104, 110))
        # aisle floor
        _grad(d, 0, 880, LW, LH, (110, 104, 96) if not night else (70, 66, 62), (90, 84, 76) if not night else (54, 50, 48))
        for x in range(-400, LW + 400, 140):
            d.line([(960 + (x - 960) * 0.4, 880), (x, LH)], fill=(0, 0, 0, 30), width=2)
        if night:
            d.rectangle((0, 0, LW, LH), fill=(10, 14, 40, 40))
        return im

    L._BG["j-coach"] = bg_coach
    L._BG["j-coach-night"] = lambda: bg_coach(True)

    # ============================================================== props
    def fan(d, cx, cy, s, t, speed=0.0, rod=90):
        """Ceiling fan seen slightly from below: canopy at the ceiling (cy), downrod, motor housing with a trim ring
        and three blades in perspective; speed > 0 spins the blades (with a blur disc when fast)."""
        lw = max(2, int(4 * s))
        d.rounded_rectangle((cx - 40 * s, cy, cx + 40 * s, cy + 24 * s), int(8 * s), fill=(236, 232, 224), outline="#222", width=lw)
        d.rectangle((cx - 8 * s, cy + 24 * s, cx + 8 * s, cy + rod * s), fill=(220, 216, 208), outline="#222", width=max(1, lw - 1))
        my = cy + rod * s + 20 * s
        ang = t * speed * 2 * math.pi
        if speed > 1.5:
            d.ellipse((cx - 330 * s, my - 46 * s, cx + 330 * s, my + 46 * s), fill=(220, 214, 200, 70), outline=(120, 110, 100, 90), width=lw)
        else:
            for k in range(3):
                a = ang + k * 2 * math.pi / 3
                ca, sa = math.cos(a), math.sin(a)
                ex, ey = cx + 320 * s * ca, my + 44 * s * sa
                px, py = -sa, ca * 0.14
                w0, w1 = 26 * s, 46 * s
                blade = [(cx + 60 * s * ca + px * w0, my + 8 * s * sa + py * w0 * 7), (ex + px * w1, ey + py * w1 * 7),
                         (ex - px * w1, ey - py * w1 * 7), (cx + 60 * s * ca - px * w0, my + 8 * s * sa - py * w0 * 7)]
                d.polygon(blade, fill=(240, 236, 228) if sa < 0 else (210, 204, 194), outline="#222", width=max(1, lw - 1))
        d.ellipse((cx - 70 * s, my - 30 * s, cx + 70 * s, my + 34 * s), fill=(236, 232, 224), outline="#222", width=lw)
        d.ellipse((cx - 70 * s, my - 4 * s, cx + 70 * s, my + 34 * s), fill=(206, 200, 190), outline="#222", width=lw)
        d.line([(cx - 62 * s, my + 4 * s), (cx + 62 * s, my + 4 * s)], fill=(190, 150, 80), width=max(2, int(5 * s)))  # trim
        d.ellipse((cx - 22 * s, my + 18 * s, cx + 22 * s, my + 40 * s), fill=(180, 174, 164), outline="#222", width=max(1, lw - 1))
        d.ellipse((cx - 50 * s, my - 22 * s, cx - 20 * s, my - 10 * s), fill=(255, 255, 255, 140))  # highlight

    def ladder(d, cx, by, s, t, steps=4, held=False):
        """Aluminium A-frame step ladder on the floor (front view): splayed rails, ribbed treads, a top platform with a
        tool tray, rubber feet, and the rear legs behind. by = floor line."""
        h = (110 + steps * 105) * s
        top = by - h
        lw = max(2, int(4 * s))
        alu, alu_d = (206, 212, 220), (150, 156, 166)
        for dx in (-70, 70):  # rear legs, darker
            d.polygon([(cx + dx * 0.6 * s - 7 * s, top + 30 * s), (cx + dx * 0.6 * s + 7 * s, top + 30 * s),
                       (cx + dx * 1.5 * s + 7 * s, by - 6 * s), (cx + dx * 1.5 * s - 7 * s, by - 6 * s)], fill=alu_d, outline="#222", width=max(1, lw - 1))
        rails = []
        for sx in (-1, 1):
            xt, xb = cx + sx * 80 * s, cx + sx * 120 * s
            rails.append((xt, xb))
            d.polygon([(xt - 10 * s, top), (xt + 10 * s, top), (xb + 12 * s, by - 10 * s), (xb - 12 * s, by - 10 * s)], fill=alu, outline="#222", width=lw)
            d.line([(xt + sx * -4 * s, top + 6 * s), (xb + sx * -4 * s, by - 14 * s)], fill=(255, 255, 255, 140), width=max(1, int(3 * s)))
            d.rounded_rectangle((xb - 18 * s, by - 16 * s, xb + 18 * s, by + 2 * s), int(5 * s), fill="#202020")  # rubber feet
        for k in range(1, steps + 1):
            f = k / (steps + 1)
            y = top + (by - top) * f
            xl = rails[0][0] + (rails[0][1] - rails[0][0]) * f
            xr = rails[1][0] + (rails[1][1] - rails[1][0]) * f
            d.rectangle((xl, y - 12 * s, xr, y + 12 * s), fill=(188, 194, 204), outline="#222", width=lw)
            for gx in range(int(xl + 10 * s), int(xr - 6 * s), max(4, int(14 * s))):
                d.line([(gx, y - 8 * s), (gx, y + 8 * s)], fill=(140, 146, 156), width=max(1, int(2 * s)))
        d.rounded_rectangle((cx - 100 * s, top - 26 * s, cx + 100 * s, top + 8 * s), int(6 * s), fill=(240, 120, 40), outline="#222", width=lw)  # top cap
        d.rectangle((cx - 60 * s, top - 20 * s, cx + 60 * s, top - 4 * s), fill=(200, 90, 30))
        d.ellipse((cx - 160 * s, by - 8 * s, cx + 160 * s, by + 14 * s), fill=(0, 0, 0, 60))

    def switchboard(d, cx, cy, s, t, on=True, label=True):
        """Modular switchboard: white plate with four rocker switches (the fan one marked), a fan regulator dial and a
        socket; on = fan switch position (red indicator when on)."""
        w, h = 300 * s, 170 * s
        lw = max(2, int(4 * s))
        d.rounded_rectangle((cx - w / 2 + 6 * s, cy - h / 2 + 8 * s, cx + w / 2 + 6 * s, cy + h / 2 + 8 * s), int(14 * s), fill=(0, 0, 0, 60))
        d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(14 * s), fill=(246, 246, 242), outline="#333", width=lw)
        d.rounded_rectangle((cx - w / 2 + 8 * s, cy - h / 2 + 8 * s, cx + w / 2 - 8 * s, cy - h / 2 + 22 * s), int(6 * s), fill=(255, 255, 255))
        for k in range(4):
            x = cx - w / 2 + 34 * s + k * 46 * s
            fanbtn = k == 1
            up = (on if fanbtn else k % 2 == 0)
            d.rounded_rectangle((x - 16 * s, cy - 50 * s, x + 16 * s, cy + 10 * s), int(5 * s), fill=(232, 232, 228), outline="#444", width=max(1, lw - 1))
            if up:
                d.rounded_rectangle((x - 13 * s, cy - 47 * s, x + 13 * s, cy - 20 * s), int(4 * s), fill=(214, 214, 210))
            else:
                d.rounded_rectangle((x - 13 * s, cy - 18 * s, x + 13 * s, cy + 7 * s), int(4 * s), fill=(214, 214, 210))
            if fanbtn:
                d.ellipse((x - 5 * s, cy - 62 * s, x + 5 * s, cy - 54 * s), fill=(255, 50, 40) if on else (90, 40, 40))
        rx = cx + w / 2 - 60 * s  # regulator
        d.ellipse((rx - 34 * s, cy - 54 * s, rx + 34 * s, cy + 14 * s), fill=(236, 236, 232), outline="#444", width=lw)
        a = math.radians(-120 + (150 if on else 0))
        d.line([(rx, cy - 20 * s), (rx + 24 * s * math.sin(a), cy - 20 * s - 24 * s * math.cos(a))], fill="#333", width=max(2, int(5 * s)))
        d.ellipse((cx - 28 * s, cy + 28 * s, cx + 28 * s, cy + 70 * s), fill=(236, 236, 232), outline="#444", width=max(1, lw - 1))  # socket
        for dx in (-10, 10):
            d.ellipse((cx + dx * s - 4 * s, cy + 40 * s, cx + dx * s + 4 * s, cy + 48 * s), fill="#333")
        d.ellipse((cx - 4 * s, cy + 54 * s, cx + 4 * s, cy + 62 * s), fill="#333")
        if label:
            d.text((cx - w / 2 + 80 * s, cy + 40 * s), "PANKHA", font=F("ariblk.ttf", max(8, int(22 * s))), fill=(200, 40, 40), anchor="mm")

    def _phone(d, cx, cy, s, w=520, h=920):
        W, H = w * s, h * s
        d.rounded_rectangle((cx - W / 2 + 10 * s, cy - H / 2 + 14 * s, cx + W / 2 + 10 * s, cy + H / 2 + 14 * s), int(56 * s), fill=(0, 0, 0, 90))
        d.rounded_rectangle((cx - W / 2, cy - H / 2, cx + W / 2, cy + H / 2), int(56 * s), fill="#151515", outline="#000", width=max(3, int(8 * s)))
        x0, y0, x1, y1 = cx - W / 2 + 20 * s, cy - H / 2 + 30 * s, cx + W / 2 - 20 * s, cy + H / 2 - 30 * s
        d.rounded_rectangle((cx - 40 * s, cy - H / 2 + 12 * s, cx + 40 * s, cy - H / 2 + 24 * s), int(6 * s), fill="#2a2a2a")
        return x0, y0, x1, y1

    def story_phone(d, cx, cy, s, t, lines=("GHAR KHAALI!", "7 DIN MASTI"), tag="GOA · LIVE", views=None, building=True, user="rahul.on.tour"):
        """A phone showing a public photo story: progress bars, round avatar + user name, a photo of the family in front
        of their building (name board readable), big sticker text, a location tag and a views counter."""
        x0, y0, x1, y1 = _phone(d, cx, cy, s)
        w = x1 - x0
        # photo: building + sky
        d.rectangle((x0, y0, x1, y1), fill=(120, 170, 220))
        if building:
            d.rectangle((x0 + 30 * s, y0 + 210 * s, x1 - 30 * s, y1 - 120 * s), fill=(214, 196, 160), outline=(90, 80, 60), width=max(2, int(4 * s)))
            for r in range(6):
                for c in range(4):
                    wx = x0 + 60 * s + c * (w - 120 * s) / 4
                    wy = y0 + 260 * s + r * 70 * s
                    d.rectangle((wx, wy, wx + 50 * s, wy + 40 * s), fill=(110, 140, 170), outline=(70, 70, 70), width=max(1, int(2 * s)))
            d.rectangle((x0 + 70 * s, y1 - 190 * s, x1 - 70 * s, y1 - 140 * s), fill=(30, 60, 120), outline="white", width=max(1, int(3 * s)))
            d.text(((x0 + x1) / 2, y1 - 165 * s), "SHANTI APTS · B-WING", font=F("ariblk.ttf", max(8, int(24 * s))), fill="white", anchor="mm")
        d.rectangle((x0, y1 - 120 * s, x1, y1), fill=(170, 160, 150))
        # progress bars + avatar
        for k in range(3):
            bx = x0 + 16 * s + k * (w - 32 * s) / 3
            d.rounded_rectangle((bx, y0 + 16 * s, bx + (w - 32 * s) / 3 - 8 * s, y0 + 24 * s), int(3 * s), fill=(255, 255, 255, 230 if k == 0 else 110))
        d.ellipse((x0 + 18 * s, y0 + 40 * s, x0 + 78 * s, y0 + 100 * s), fill=(230, 120, 60), outline=(255, 80, 160), width=max(2, int(5 * s)))
        d.text((x0 + 92 * s, y0 + 70 * s), user, font=F("ariblk.ttf", max(8, int(26 * s))), fill="white", anchor="lm", stroke_width=max(1, int(2 * s)), stroke_fill="#222")
        # big sticker text
        for i, ln in enumerate(lines):
            ty = y0 + 140 * s + i * 72 * s
            d.rounded_rectangle((x0 + 30 * s, ty - 30 * s, x1 - 30 * s, ty + 34 * s), int(14 * s), fill=(255, 255, 255, 235))
            d.text(((x0 + x1) / 2, ty + 2 * s), ln, font=F("impact.ttf", max(10, int(50 * s))), fill=(220, 40, 90) if i == 0 else (30, 30, 30), anchor="mm")
        if tag:
            ty = y1 - 60 * s
            d.rounded_rectangle((x0 + 30 * s, ty - 26 * s, x0 + 330 * s, ty + 26 * s), int(12 * s), fill=(255, 255, 255))
            d.ellipse((x0 + 44 * s, ty - 12 * s, x0 + 68 * s, ty + 12 * s), fill=(230, 50, 60))
            d.text((x0 + 80 * s, ty), tag, font=F("ariblk.ttf", max(8, int(24 * s))), fill=(30, 30, 30), anchor="lm")
        if views:
            d.text((x1 - 24 * s, y0 + 70 * s), views, font=F("ariblk.ttf", max(8, int(24 * s))), fill="white", anchor="rm", stroke_width=max(1, int(2 * s)), stroke_fill="#222")

    def chat_phone(d, cx, cy, s, t, screen="chat", tap=False):
        """A phone with a messaging app. screen: 'chat' (unknown number sends 'Shaadi_Card.apk'), 'perm' (an install
        asking to read and send SMS), 'sms' (OTP messages vanishing from the inbox), 'pdf' (a real card: an image)."""
        x0, y0, x1, y1 = _phone(d, cx, cy, s)
        w = x1 - x0
        f = lambda n: F("ariblk.ttf", max(8, int(n * s)))
        fa = lambda n: F("arialbd.ttf", max(8, int(n * s)))
        d.rectangle((x0, y0, x1, y1), fill=(236, 229, 221))
        if screen in ("chat", "pdf"):
            d.rectangle((x0, y0, x1, y0 + 110 * s), fill=(18, 120, 104))
            d.ellipse((x0 + 20 * s, y0 + 28 * s, x0 + 80 * s, y0 + 88 * s), fill=(180, 190, 196))
            name = "+91 98XXX X4417" if screen == "chat" else "Sharma Ji (Padosi)"
            d.text((x0 + 96 * s, y0 + 46 * s), name, font=f(26), fill="white", anchor="lm")
            d.text((x0 + 96 * s, y0 + 80 * s), "online", font=fa(20), fill=(210, 240, 230), anchor="lm")
            d.rounded_rectangle((x0 + 20 * s, y0 + 140 * s, x1 - 90 * s, y0 + 220 * s), int(16 * s), fill="white")
            d.text((x0 + 40 * s, y0 + 180 * s), "Shaadi mein zaroor aana!", font=fa(26), fill=(30, 30, 30), anchor="lm")
            by0 = y0 + 250 * s
            if screen == "chat":
                d.rounded_rectangle((x0 + 20 * s, by0, x1 - 60 * s, by0 + 230 * s), int(16 * s), fill="white", outline=(255, 70, 60) if tap and int(t * 3) % 2 else (255, 255, 255), width=max(2, int(6 * s)))
                d.rounded_rectangle((x0 + 40 * s, by0 + 24 * s, x0 + 140 * s, by0 + 124 * s), int(12 * s), fill=(120, 200, 90))
                d.text((x0 + 90 * s, by0 + 74 * s), "APK", font=f(30), fill="white", anchor="mm")
                d.text((x0 + 160 * s, by0 + 54 * s), "Shaadi_Card.apk", font=f(26), fill=(30, 30, 30), anchor="lm")
                d.text((x0 + 160 * s, by0 + 98 * s), "4.2 MB · APP", font=fa(22), fill=(110, 110, 110), anchor="lm")
                d.rounded_rectangle((x0 + 40 * s, by0 + 150 * s, x1 - 80 * s, by0 + 206 * s), int(12 * s), fill=(18, 120, 104))
                d.text(((x0 + x1 - 40 * s) / 2, by0 + 178 * s), "INSTALL KAREIN", font=f(26), fill="white", anchor="mm")
            else:
                d.rounded_rectangle((x0 + 20 * s, by0, x1 - 60 * s, by0 + 420 * s), int(16 * s), fill="white")
                d.rectangle((x0 + 36 * s, by0 + 16 * s, x1 - 76 * s, by0 + 330 * s), fill=(160, 30, 50))
                d.rectangle((x0 + 52 * s, by0 + 32 * s, x1 - 92 * s, by0 + 314 * s), outline=(240, 200, 90), width=max(2, int(5 * s)))
                d.text(((x0 + x1 - 40 * s) / 2, by0 + 110 * s), "शुभ विवाह", font=F("Nirmala.ttc", max(10, int(54 * s))), fill=(250, 220, 120), anchor="mm")
                d.text(((x0 + x1 - 40 * s) / 2, by0 + 190 * s), "Priya weds Amit", font=f(28), fill=(250, 240, 220), anchor="mm")
                d.text(((x0 + x1 - 40 * s) / 2, by0 + 250 * s), "12 Dec · 7 PM", font=fa(24), fill=(250, 240, 220), anchor="mm")
                d.text((x0 + 40 * s, by0 + 376 * s), "Card.jpg · PHOTO", font=fa(22), fill=(90, 90, 90), anchor="lm")
        elif screen == "perm":
            d.rectangle((x0, y0, x1, y1), fill=(60, 60, 64))
            d.rounded_rectangle((x0 + 24 * s, y0 + 220 * s, x1 - 24 * s, y0 + 700 * s), int(24 * s), fill=(250, 250, 250))
            d.rounded_rectangle((x0 + w / 2 - 40 * s, y0 + 250 * s, x0 + w / 2 + 40 * s, y0 + 330 * s), int(12 * s), fill=(120, 200, 90))
            d.text((x0 + w / 2, y0 + 290 * s), "APK", font=f(24), fill="white", anchor="mm")
            for i, ln in enumerate(("'Shaadi Card' ko", "SMS PADHNE aur", "BHEJNE ki", "anumati dein?")):
                d.text((x0 + w / 2, y0 + 380 * s + i * 44 * s), ln, font=f(28), fill=(200, 40, 40) if "SMS" in ln or "BHEJNE" in ln else (40, 40, 40), anchor="mm")
            d.rounded_rectangle((x0 + 50 * s, y0 + 590 * s, x0 + w / 2 - 14 * s, y0 + 660 * s), int(14 * s), fill=(220, 220, 220))
            d.text((x0 + w / 4 + 18 * s, y0 + 625 * s), "MANA", font=f(26), fill=(60, 60, 60), anchor="mm")
            d.rounded_rectangle((x0 + w / 2 + 14 * s, y0 + 590 * s, x1 - 50 * s, y0 + 660 * s), int(14 * s), fill=(18, 120, 104),
                                outline=(255, 200, 40) if tap else (18, 120, 104), width=max(2, int(6 * s)))
            d.text((x0 + 3 * w / 4 - 18 * s, y0 + 625 * s), "ALLOW", font=f(26), fill="white", anchor="mm")
        else:  # sms inbox, OTP messages fading away
            d.rectangle((x0, y0, x1, y0 + 110 * s), fill=(40, 90, 200))
            d.text((x0 + 30 * s, y0 + 60 * s), "Messages", font=f(32), fill="white", anchor="lm")
            msgs = [("BANK", "OTP 48xx21: Rs 24,999 ka..."), ("BANK", "OTP 90xx13: naya payee..."), ("UPI", "Rs 49,500 debit hua..."), ("Didi", "Shaam ko aa rahi hoon")]
            for i, (who, txt) in enumerate(msgs):
                yy = y0 + 140 * s + i * 150 * s
                fade = 0 if i == 3 else max(0.0, min(1.0, t * 0.8 - i * 0.6))
                a = int(255 * (1 - fade))
                d.rounded_rectangle((x0 + 20 * s, yy, x1 - 20 * s, yy + 126 * s), int(14 * s), fill=(255, 255, 255, a))
                d.text((x0 + 40 * s, yy + 36 * s), who, font=f(24), fill=(30, 30, 30, a), anchor="lm")
                d.text((x0 + 40 * s, yy + 84 * s), txt, font=fa(22), fill=(80, 80, 80, a), anchor="lm")
                if i < 3 and fade > 0.3:
                    d.rounded_rectangle((x1 - 190 * s, yy + 40 * s, x1 - 30 * s, yy + 86 * s), int(8 * s), fill=(220, 40, 40, int(255 * min(1, fade))))
                    d.text((x1 - 110 * s, yy + 63 * s), "GAAYAB", font=f(26), fill=(255, 255, 255, int(255 * min(1, fade))), anchor="mm")

    def papers(d, cx, by, s, t, n=7, milk=3):
        """Unpicked newspapers piled at a door (a few days' worth, some still rolled) and milk packets beside them."""
        lw = max(1, int(3 * s))
        rnd = random.Random(4)
        y = by
        for k in range(n):
            dx = rnd.uniform(-20, 20) * s
            if k % 3 == 2:
                d.rounded_rectangle((cx + dx - 90 * s, y - 34 * s, cx + dx + 90 * s, y), int(16 * s), fill=(226, 222, 210), outline="#333", width=lw)
                d.rectangle((cx + dx - 10 * s, y - 34 * s, cx + dx + 10 * s, y), fill=(200, 60, 60))  # rubber band
                y -= 30 * s
            else:
                d.polygon([(cx + dx - 110 * s, y), (cx + dx + 110 * s, y), (cx + dx + 104 * s, y - 16 * s), (cx + dx - 104 * s, y - 16 * s)], fill=(234, 230, 218), outline="#333", width=lw)
                for ly in range(3):
                    d.line([(cx + dx - 90 * s, y - 5 * s - ly * 3 * s), (cx + dx + 40 * s, y - 5 * s - ly * 3 * s)], fill=(140, 140, 140), width=max(1, int(1.5 * s)))
                y -= 15 * s
        for k in range(milk):
            mx = cx + 150 * s + k * 52 * s
            d.rounded_rectangle((mx - 24 * s, by - 70 * s, mx + 24 * s, by), int(10 * s), fill=(240, 244, 250), outline="#333", width=lw)
            d.rectangle((mx - 24 * s, by - 46 * s, mx + 24 * s, by - 26 * s), fill=(40, 110, 200))
        d.ellipse((cx - 130 * s, by - 6 * s, cx + 320 * s, by + 10 * s), fill=(0, 0, 0, 50))

    def padlock(d, cx, cy, s, t, broken=False):
        """A brass padlock on a door latch; broken=True: the shackle is cut and the lock hangs open, with scratches."""
        lw = max(2, int(5 * s))
        d.rounded_rectangle((cx - 120 * s, cy - 40 * s, cx + 60 * s, cy - 10 * s), int(6 * s), fill=(150, 150, 156), outline="#222", width=lw)  # hasp
        d.ellipse((cx + 30 * s, cy - 34 * s, cx + 50 * s, cy - 16 * s), fill=(90, 90, 96))
        if broken:
            d.arc((cx - 40 * s, cy - 20 * s, cx + 40 * s, cy + 80 * s), 200, 330, fill=(160, 160, 166), width=max(3, int(12 * s)))
            body = (cx - 60 * s, cy + 90 * s, cx + 40 * s, cy + 200 * s)
            for k in range(4):
                d.line([(cx - 110 * s + k * 18 * s, cy - 50 * s), (cx - 80 * s + k * 18 * s, cy + 0 * s)], fill=(230, 230, 230), width=max(1, int(2 * s)))
        else:
            d.arc((cx - 20 * s, cy - 50 * s, cx + 60 * s, cy + 40 * s), 180, 360, fill=(170, 170, 176), width=max(3, int(12 * s)))
            d.line([(cx - 20 * s, cy - 5 * s), (cx - 20 * s, cy + 30 * s)], fill=(170, 170, 176), width=max(3, int(12 * s)))
            d.line([(cx + 60 * s, cy - 5 * s), (cx + 60 * s, cy + 30 * s)], fill=(170, 170, 176), width=max(3, int(12 * s)))
            body = (cx - 30 * s, cy + 20 * s, cx + 70 * s, cy + 130 * s)
        d.rounded_rectangle(body, int(14 * s), fill=(206, 160, 50), outline="#222", width=lw)
        d.rectangle((body[0] + 10 * s, body[1] + 8 * s, body[0] + 22 * s, body[3] - 8 * s), fill=(240, 200, 90))
        kx, ky = (body[0] + body[2]) / 2, (body[1] + body[3]) / 2
        d.ellipse((kx - 10 * s, ky - 14 * s, kx + 10 * s, ky + 6 * s), fill="#222")
        d.polygon([(kx - 5 * s, ky), (kx + 5 * s, ky), (kx + 3 * s, ky + 24 * s), (kx - 3 * s, ky + 24 * s)], fill="#222")

    def train(d, x, by, s, t, n=3, colour="#1d4f91", part="all", doors=True, coach="S4"):
        """Sleeper-class coaches seen from the platform: blue body with a cream band, barred windows, doors at both ends
        (open ones show the dark vestibule), grab handles, a footstep, roof vents, coach number and a destination board.
        x = left end, by = platform edge (the body sits on it). part='front' draws only what sits in front of someone
        standing in a door (door sill, step, jambs); list it after that actor."""
        cw, ch = 1150 * s, 380 * s
        lw = max(2, int(4 * s))
        body = _rgb(colour)
        dark = _mix(body, (0, 0, 0), 0.35)
        light = _mix(body, (255, 255, 255), 0.25)
        bottom = by - 40 * s  # coach floor sits above the platform (footstep bridges the gap)
        top = bottom - ch
        for k in range(n):
            x0 = x + k * (cw + 26 * s)
            x1 = x0 + cw
            doors_x = (x0 + 30 * s, x1 - 150 * s)
            if part == "front":
                for dx in doors_x:
                    d.rectangle((dx - 6 * s, bottom - 40 * s, dx + 126 * s, bottom), fill=body, outline="#111", width=lw)
                    d.rectangle((dx - 10 * s, bottom, dx + 130 * s, bottom + 22 * s), fill=(70, 70, 74), outline="#111", width=lw)  # footstep
                    d.rectangle((dx - 14 * s, top + 70 * s, dx + 4 * s, bottom), fill=body, outline="#111", width=lw)
                    d.rectangle((dx + 116 * s, top + 70 * s, dx + 134 * s, bottom), fill=body, outline="#111", width=lw)
                    for hx in (dx - 2 * s, dx + 122 * s):
                        d.line([(hx, top + 140 * s), (hx, bottom - 60 * s)], fill=(210, 210, 214), width=max(2, int(6 * s)))
                continue
            # under-frame shadow + roof
            d.rectangle((x0 + 20 * s, bottom, x1 - 20 * s, by), fill=(30, 30, 34))
            d.rounded_rectangle((x0, top - 34 * s, x1, top + 30 * s), int(30 * s), fill=(120, 124, 130), outline="#111", width=lw)
            for vx in range(int(x0 + 120 * s), int(x1 - 100 * s), max(10, int(160 * s))):
                d.rounded_rectangle((vx, top - 50 * s, vx + 60 * s, top - 26 * s), int(8 * s), fill=(150, 154, 160), outline="#111", width=max(1, lw - 1))
            d.rectangle((x0, top, x1, bottom), fill=body, outline="#111", width=lw)
            d.rectangle((x0, top + 6 * s, x1, top + 20 * s), fill=light)
            d.rectangle((x0, top + 230 * s, x1, top + 262 * s), fill=(236, 220, 170))  # cream band
            d.rectangle((x0, bottom - 30 * s, x1, bottom), fill=dark)
            # windows (between the doors)
            wx = doors_x[0] + 170 * s
            while wx < doors_x[1] - 120 * s:
                d.rounded_rectangle((wx, top + 70 * s, wx + 100 * s, top + 200 * s), int(10 * s), fill=(24, 30, 40), outline="#111", width=lw)
                for bx in range(1, 5):
                    d.line([(wx, top + 70 * s + bx * 26 * s), (wx + 100 * s, top + 70 * s + bx * 26 * s)], fill=(170, 170, 176), width=max(1, int(3 * s)))
                d.line([(wx + 8 * s, top + 78 * s), (wx + 30 * s, top + 78 * s)], fill=(255, 255, 255, 120), width=max(1, int(3 * s)))
                wx += 140 * s
            # doors
            for dx in doors_x:
                if doors:
                    d.rectangle((dx, top + 60 * s, dx + 120 * s, bottom), fill=(20, 22, 26), outline="#111", width=lw)
                    d.rectangle((dx + 8 * s, top + 70 * s, dx + 112 * s, top + 120 * s), fill=(40, 44, 52))
                else:
                    d.rectangle((dx, top + 60 * s, dx + 120 * s, bottom), fill=_mix(body, (0, 0, 0), 0.12), outline="#111", width=lw)
                    d.rectangle((dx + 20 * s, top + 80 * s, dx + 100 * s, top + 160 * s), fill=(24, 30, 40), outline="#111", width=max(1, lw - 1))
                d.rectangle((dx - 10 * s, bottom, dx + 130 * s, bottom + 22 * s), fill=(70, 70, 74), outline="#111", width=lw)  # footstep
                for hx in (dx - 8 * s, dx + 128 * s):
                    d.line([(hx, top + 140 * s), (hx, bottom - 60 * s)], fill=(210, 210, 214), width=max(2, int(6 * s)))
            # labels
            d.text((doors_x[0] + 260 * s, top + 290 * s), coach if k == 1 else ("S3" if k == 0 else "S5"), font=F("ariblk.ttf", max(10, int(40 * s))), fill=(240, 240, 240), anchor="mm")
            d.rounded_rectangle((x0 + cw / 2 - 150 * s, top + 214 * s, x0 + cw / 2 + 150 * s, top + 240 * s), int(4 * s), fill=(250, 250, 240), outline="#111", width=max(1, lw - 1))
            d.text((x0 + cw / 2, top + 227 * s), "12951 · CHANDANPUR - MUMBAI", font=F("arialbd.ttf", max(8, int(16 * s))), fill=(20, 20, 20), anchor="mm")
            # gangway between coaches
            if k < n - 1:
                d.rectangle((x1, top + 30 * s, x1 + 26 * s, bottom - 10 * s), fill=(30, 30, 34), outline="#111", width=max(1, lw - 1))

    def triangle(d, cx, by, s, t, glow=True):
        """Folding red reflective warning triangle on its wire stand; glow=True: headlights make it shine."""
        lw = max(2, int(5 * s))
        h = 200 * s
        apex, bl, br = (cx, by - h - 20 * s), (cx - 115 * s, by - 20 * s), (cx + 115 * s, by - 20 * s)
        d.line([(cx - 90 * s, by), (cx - 30 * s, by - 20 * s)], fill=(60, 60, 64), width=max(2, int(5 * s)))  # stand
        d.line([(cx + 90 * s, by), (cx + 30 * s, by - 20 * s)], fill=(60, 60, 64), width=max(2, int(5 * s)))
        if glow:
            pulse = 0.75 + 0.25 * math.sin(t * 6)
            for r, a in ((260, 26), (180, 40), (120, 60)):
                rr = r * s
                d.ellipse((cx - rr, by - h / 2 - 20 * s - rr * 0.8, cx + rr, by - h / 2 - 20 * s + rr * 0.8), fill=(255, 60, 40, int(a * pulse)))
        d.polygon([apex, br, bl], fill=(230, 30, 30) if glow else (170, 30, 30), outline="#111", width=lw)
        inner = [(cx, by - h + 46 * s), (cx + 62 * s, by - 50 * s), (cx - 62 * s, by - 50 * s)]
        d.polygon(inner, fill=(30, 30, 30) if not glow else (120, 20, 20), outline=(255, 180, 160) if glow else "#111", width=max(1, int(3 * s)))
        d.line([apex, bl], fill=(255, 200, 190) if glow else (220, 90, 90), width=max(1, int(3 * s)))

    def stool_fallen(d, cx, by, s, t, colour="#2f7cf6"):
        """The blue plastic stool knocked over on its side: seat standing on edge, legs pointing sideways."""
        lw = max(2, int(4 * s))
        dk = _mix(colour, "#000000", 0.3)
        d.ellipse((cx - 110 * s, by - 10 * s, cx + 120 * s, by + 10 * s), fill=(0, 0, 0, 60))
        for y0, c in ((by - 92 * s, dk), (by - 22 * s, colour)):  # legs, back pair darker
            d.polygon([(cx - 50 * s, y0 - 10 * s), (cx + 90 * s, y0 - 16 * s), (cx + 90 * s, y0), (cx - 50 * s, y0 + 8 * s)], fill=c, outline="#111", width=lw)
        d.line([(cx + 30 * s, by - 100 * s), (cx + 30 * s, by - 20 * s)], fill=dk, width=max(3, int(10 * s)))  # brace
        d.polygon([(cx - 76 * s, by - 132 * s), (cx - 50 * s, by - 126 * s), (cx - 50 * s, by), (cx - 76 * s, by - 4 * s)], fill=colour, outline="#111", width=lw)  # seat on edge
        d.line([(cx - 70 * s, by - 124 * s), (cx - 70 * s, by - 10 * s)], fill=(255, 255, 255, 90), width=max(2, int(4 * s)))
        d.rounded_rectangle((cx - 72 * s, by - 80 * s, cx - 56 * s, by - 50 * s), int(4 * s), fill=dk)


    def blanket(d, cx, by, s, t, w=340, colour="#8c3b4a"):
        """A checked blanket laid over someone's legs on the floor (cx = middle, by = floor): soft hump, folds, border."""
        lw = max(2, int(4 * s))
        W = w * s
        dk = _mix(colour, "#000000", 0.3)
        pts = [(cx - W / 2, by)] + [(cx - W / 2 + W * k / 12, by - (70 + 18 * math.sin(k * 1.3)) * s * math.sin(math.pi * k / 12) ** 0.5) for k in range(1, 12)] + [(cx + W / 2, by)]
        d.ellipse((cx - W / 2 - 20 * s, by - 10 * s, cx + W / 2 + 20 * s, by + 12 * s), fill=(0, 0, 0, 60))
        d.polygon(pts, fill=colour, outline="#111", width=lw)
        for k in range(1, 6):  # checks
            x = cx - W / 2 + W * k / 6
            d.line([(x, by - 6 * s), (x + 8 * s, by - 70 * s)], fill=dk, width=max(2, int(5 * s)))
        d.line([(cx - W / 2 + 10 * s, by - 34 * s), (cx + W / 2 - 10 * s, by - 40 * s)], fill=dk, width=max(2, int(5 * s)))
        d.line([(cx - W / 2 + 6 * s, by - 10 * s), (cx + W / 2 - 6 * s, by - 10 * s)], fill=(240, 210, 120), width=max(2, int(6 * s)))
        d.line([(cx - W / 4, by - 60 * s), (cx, by - 74 * s)], fill=(255, 255, 255, 70), width=max(2, int(4 * s)))

    L.LPROPS["j-blanket"] = blanket
    L.LPROPS["j-stool-fallen"] = stool_fallen
    L.LPROPS["j-fan"] = fan
    L.LPROPS["j-ladder"] = ladder
    L.LPROPS["j-switch"] = switchboard
    L.LPROPS["j-story-phone"] = story_phone
    L.LPROPS["j-chat-phone"] = chat_phone
    L.LPROPS["j-papers"] = papers
    L.LPROPS["j-padlock"] = padlock
    L.LPROPS["j-train"] = train
    L.LPROPS["j-triangle"] = triangle
