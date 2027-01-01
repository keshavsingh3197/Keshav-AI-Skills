"""Batch "a" assets (RK-37..41): function hall, May-noon maidan, night gali, teen bedroom; stray dog, bicycle, stumps,
power bank, phone screen, ambulance. register(L) adds them to longform's _BG / LPROPS."""
import math
import random

from PIL import Image, ImageDraw

LW, LH = 1920, 1080


def register(L):
    E = L.E
    mix = L._mix

    def F(name, size):
        return E.F(name, max(6, int(size)))

    def vgrad(d, y0, y1, top, bottom, x0=0, x1=LW):
        a = [int(top[i:i + 2], 16) for i in (1, 3, 5)]
        b = [int(bottom[i:i + 2], 16) for i in (1, 3, 5)]
        n = max(1, y1 - y0)
        for y in range(y0, y1, 2):
            k = (y - y0) / n
            d.rectangle((x0, y, x1, y + 2), fill=tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3)))

    # ------------------------------------------------------------------ backgrounds
    def bg_shaadi_hall():
        """Evening family function under a striped shamiana: marigold garlands, fairy lights, a decorated stage with a
        couple's sofa, round tables with white cloths, folding chairs, red carpet floor."""
        im = Image.new("RGB", (LW, LH), "#3a1a22")
        d = ImageDraw.Draw(im, "RGBA")
        # tent walls: alternating maroon / saffron panels with shading at the folds
        for k, x in enumerate(range(0, LW, 120)):
            col = "#8e1f2f" if k % 2 == 0 else "#e0912b"
            d.rectangle((x, 0, x + 120, 800), fill=col)
            d.rectangle((x + 84, 0, x + 120, 800), fill=(0, 0, 0, 40))  # fold shade
            d.rectangle((x, 0, x + 14, 800), fill=(255, 255, 255, 25))  # fold light
        # canopy scallops
        d.rectangle((0, 0, LW, 70), fill="#6e1424")
        for x in range(0, LW, 96):
            d.chord((x - 4, 30, x + 100, 130), 0, 180, fill="#e0912b", outline="#4a0d18", width=3)
            d.ellipse((x + 40, 112, x + 56, 128), fill="#f2c94c", outline="#4a0d18", width=2)
        # stage at the back
        d.rectangle((560, 250, 1360, 700), fill="#f3e6c8", outline="#3b2a1a", width=6)
        for k in range(9):  # flower strings on the stage backdrop
            x = 600 + k * 90
            for j in range(10):
                y = 270 + j * 40
                d.ellipse((x - 12, y - 12, x + 12, y + 12), fill="#f39c12" if (j + k) % 2 else "#f7d046", outline="#a85d00", width=2)
        d.chord((760, 330, 1160, 650), 180, 360, fill="#c0392b", outline="#3b2a1a", width=5)  # arch
        d.rounded_rectangle((800, 500, 1120, 660), 30, fill="#b03a5b", outline="#2a1a1a", width=6)  # couple sofa
        d.rounded_rectangle((780, 560, 860, 680), 20, fill="#9a2e4d", outline="#2a1a1a", width=5)
        d.rounded_rectangle((1060, 560, 1140, 680), 20, fill="#9a2e4d", outline="#2a1a1a", width=5)
        d.line((820, 520, 1100, 520), fill=(255, 220, 160, 90), width=6)
        d.rectangle((520, 690, 1400, 740), fill="#6b4a2e", outline="#2a1a1a", width=5)  # stage platform
        d.rectangle((520, 690, 1400, 700), fill=(255, 255, 255, 40))
        d.text((960, 718), "SHUBH VIVAH", font=F("impact.ttf", 40), fill="#f2c94c", anchor="mm")
        d.text((960, 716), "SHUBH VIVAH", font=F("impact.ttf", 40), fill="#f2c94c", anchor="mm")
        # garlands draped across the canopy
        for k in range(4):
            y0 = 150 + k * 18
            pts = [(x, y0 + 60 * abs(math.sin(x / 240 * math.pi))) for x in range(0, LW + 20, 24)]
            for j, (x, y) in enumerate(pts):
                d.ellipse((x - 10, y - 10, x + 10, y + 10), fill="#f39c12" if j % 2 else "#e74c3c", outline="#7a3b00", width=1)
        rnd = random.Random(37)
        for x in [x for x in range(30, LW, 64) if x < 530 or x > 1390]:  # fairy light drops (not over the stage)
            for j in range(rnd.randint(4, 8)):
                y = 210 + j * 44
                c = rnd.choice([(255, 230, 120), (255, 160, 90), (255, 250, 220)])
                d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=c + (40,))
                d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=c + (255,))
            d.line((x, 200, x, 210 + 7 * 44), fill=(40, 20, 20, 120), width=1)
        # floor: red carpet with a lighter aisle and a contact shadow
        d.rectangle((0, 800, LW, LH), fill="#7a1e26")
        d.polygon([(860, 800), (1060, 800), (1300, LH), (620, LH)], fill="#9b2a33")
        d.line((860, 800, 620, LH), fill="#e3b448", width=6)
        d.line((1060, 800, 1300, LH), fill="#e3b448", width=6)
        for k in range(6):
            d.rectangle((0, 800 + k * 8, LW, 808 + k * 8), fill=(0, 0, 0, int(70 * (1 - k / 6))))
        # round tables with cloth and steel jugs, at the sides
        for tx in (230, 1690):
            d.ellipse((tx - 200, 850, tx + 200, 900), fill=(0, 0, 0, 80))
            d.polygon([(tx - 180, 760), (tx + 180, 760), (tx + 200, 880), (tx - 200, 880)], fill="#f4f1ea", outline="#3b2a1a")
            d.polygon([(tx + 60, 760), (tx + 180, 760), (tx + 200, 880), (tx + 70, 880)], fill=(0, 0, 0, 30))
            d.ellipse((tx - 180, 740, tx + 180, 780), fill="#fbf8f1", outline="#3b2a1a", width=4)
            for jx in (-90, 40):
                d.rounded_rectangle((tx + jx, 690, tx + jx + 46, 760), 10, fill="#c9cdd2", outline="#333", width=3)
                d.line((tx + jx + 10, 700, tx + jx + 10, 750), fill=(255, 255, 255, 140), width=4)
            for k in range(3):  # gold chair backs behind
                cx = tx - 150 + k * 150
                d.rounded_rectangle((cx - 34, 650, cx + 34, 760), 14, fill="#d4a83a", outline="#5a4010", width=4)
                d.rounded_rectangle((cx - 22, 664, cx + 22, 740), 10, fill="#b03a5b")
        return im

    def bg_maidan(evening=False):
        """Dusty colony cricket maidan at May noon: white-hot sky, a blazing sun with glare, heat haze, a neem tree with a
        pool of shade on the left, a painted boundary wall, flat-roofed houses and a water tank beyond, cracked dry earth."""
        im = Image.new("RGB", (LW, LH), "#f4e3b0")
        d = ImageDraw.Draw(im, "RGBA")
        vgrad(d, 0, 640, "#f7f1d8" if not evening else "#f0b070", "#f2d690" if not evening else "#f7d8a0")
        sx, sy = 1500, 150
        for k in range(14):  # sun glare rings
            r = 60 + k * 34
            d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(255, 250, 220, 22))
        d.ellipse((sx - 70, sy - 70, sx + 70, sy + 70), fill="#fffbe8")
        for a in range(0, 360, 30):
            ra = math.radians(a + 8)
            d.line((sx + 95 * math.cos(ra), sy + 95 * math.sin(ra), sx + 150 * math.cos(ra), sy + 150 * math.sin(ra)), fill=(255, 245, 200, 160), width=8)
        # houses beyond the wall
        rnd = random.Random(38)
        x = -40
        while x < LW:
            w, h = rnd.randint(180, 320), rnd.randint(150, 300)
            col = rnd.choice(["#e8c9a0", "#d9b48a", "#f0d9b8", "#cfa88a", "#e3c3c3"])
            d.rectangle((x, 560 - h, x + w, 560), fill=col, outline="#6a5040", width=3)
            d.rectangle((x + w - 40, 560 - h, x + w, 560), fill=(0, 0, 0, 30))
            d.rectangle((x - 6, 560 - h - 14, x + w + 6, 560 - h), fill=mix(col, "#000000", 0.15), outline="#6a5040", width=2)
            for wx in range(x + 30, x + w - 50, 80):
                d.rectangle((wx, 560 - h + 40, wx + 40, 560 - h + 90), fill="#5a6a78", outline="#3a3030", width=3)
                d.rectangle((wx - 4, 560 - h + 90, wx + 44, 560 - h + 98), fill="#8a7060")
            x += w + rnd.randint(10, 40)
        d.rounded_rectangle((1180, 250, 1300, 330), 10, fill="#2a2a2a", outline="#111", width=3)  # water tank
        d.text((1240, 290), "SINTEX", font=F("ariblk.ttf", 20), fill="#ddd", anchor="mm")
        # boundary wall with painted stumps
        d.rectangle((0, 560, LW, 660), fill="#e9dcc2", outline="#6a5a48", width=4)
        d.rectangle((0, 560, LW, 574), fill="#c9b89a")
        for px in range(0, LW, 240):
            d.rectangle((px, 556, px + 30, 664), fill="#d8c8a8", outline="#6a5a48", width=3)
        for k in range(3):
            d.rectangle((420 + k * 30, 585, 434 + k * 30, 650), fill="#c0392b")
        d.text((700, 616), "NO CRICKET 12-4", font=F("ariblk.ttf", 30), fill="#2c5aa0", anchor="mm")
        d.rectangle((0, 650, LW, 664), fill=(0, 0, 0, 40))
        # dusty ground
        d.rectangle((0, 664, LW, LH), fill="#d6b07a")
        for k in range(10):
            d.rectangle((0, 664 + k * 42, LW, 706 + k * 42), fill=(120, 80, 40, 3 + k))
        for _ in range(70):  # cracks / pebbles
            x0, y0 = rnd.randint(0, LW), rnd.randint(700, LH)
            if rnd.random() < 0.5:
                d.line((x0, y0, x0 + rnd.randint(-40, 40), y0 + rnd.randint(4, 18)), fill=(120, 80, 40, 120), width=2)
            else:
                d.ellipse((x0, y0, x0 + 10, y0 + 6), fill="#b08a58")
        d.polygon([(860, 700), (1060, 700), (1110, LH), (810, LH)], fill=(230, 200, 150, 120))  # worn pitch
        # neem tree with a shade pool
        d.ellipse((-160, 760, 560, 900), fill=(40, 60, 30, 110))
        d.polygon([(160, 780), (200, 780), (210, 420), (150, 420)], fill="#5a3d26", outline="#2a1a10")
        d.line((180, 520, 300, 380), fill="#5a3d26", width=26)
        d.line((175, 480, 60, 360), fill="#5a3d26", width=22)
        for cx, cy, r, col in ((40, 300, 190, "#3d6b2f"), (330, 290, 200, "#4a7d36"), (180, 200, 220, "#3f7232"),
                               (430, 380, 150, "#4a7d36"), (-40, 400, 140, "#3d6b2f")):
            d.ellipse((cx - r, cy - r * 0.8, cx + r, cy + r * 0.8), fill=col, outline="#24401c", width=3)
            d.ellipse((cx - r * 0.6, cy - r * 0.7, cx + r * 0.3, cy), fill=(255, 255, 200, 30))
        # heat haze shimmer lines
        for k in range(16):
            y = 600 + k * 8
            pts = [(x, y + 3 * math.sin(x / 40 + k)) for x in range(500, LW, 30)]
            d.line(pts, fill=(255, 255, 255, 18), width=3)
        return im

    def bg_gali_raat():
        """Narrow colony gali at night, one sodium streetlight: two-storey houses on both sides with shutters and gates,
        a parked scooter, a heap of rubbish by the wall, wires overhead, the lane running into the dark."""
        im = Image.new("RGB", (LW, LH), "#0c1020")
        d = ImageDraw.Draw(im, "RGBA")
        vgrad(d, 0, 520, "#050816", "#1a2140")
        d.ellipse((1640, 70, 1720, 150), fill="#e8e6d0")
        d.ellipse((1660, 80, 1720, 140), fill="#d6d3bc")
        vx, vy = 980, 520  # vanishing point
        # road
        d.polygon([(0, LH), (LW, LH), (vx + 110, vy), (vx - 110, vy)], fill="#2a2b31")
        d.polygon([(0, LH), (300, LH), (vx - 100, vy), (vx - 110, vy)], fill="#34343a")  # left drain edge
        d.polygon([(LW, LH), (LW - 300, LH), (vx + 100, vy), (vx + 110, vy)], fill="#34343a")
        for k in range(9):  # road texture
            y = vy + (LH - vy) * (k / 9) ** 1.6
            d.line((0, y, LW, y), fill=(0, 0, 0, 25), width=2)
        # houses left / right as perspective facades
        rnd = random.Random(39)
        for side in (-1, 1):
            for k in range(5):
                f0, f1 = 1 - k * 0.2, 1 - (k + 1) * 0.2
                xa = vx + side * (110 + (LW / 2 + 60) * f0 ** 1.4)
                xb = vx + side * (110 + (LW / 2 + 60) * f1 ** 1.4)
                ha = 60 + 700 * f0 ** 1.4
                hb = 60 + 700 * f1 ** 1.4
                ya, yb = vy + (LH - vy) * f0 ** 1.4, vy + (LH - vy) * f1 ** 1.4
                col = rnd.choice(["#4a4058", "#3f4a5a", "#56485a", "#3c4650"])
                d.polygon([(xa, ya), (xb, yb), (xb, yb - hb), (xa, ya - ha)], fill=col, outline="#111")
                d.polygon([(xa, ya - ha), (xb, yb - hb), (xb, yb - hb - 14 * f1), (xa, ya - ha - 20 * f0)], fill=mix(col, "#000000", 0.3))
                # shutter / gate on the ground floor
                ma, mb = xa + (xb - xa) * 0.18, xa + (xb - xa) * 0.82
                ta = ya - ha * 0.38
                d.polygon([(ma, ya - 4), (mb, yb + (ya - yb) * 0.18 - 4), (mb, yb + (ya - yb) * 0.18 - (hb + (ha - hb) * 0.18) * 0.38),
                           (ma, ta)], fill="#5d636b", outline="#1a1a1a")
                # a window upstairs, some lit
                lit = rnd.random() < 0.45
                wa, wb = xa + (xb - xa) * 0.3, xa + (xb - xa) * 0.7
                d.polygon([(wa, ya - ha * 0.78), (wb, yb + (ya - yb) * 0.3 - (hb + (ha - hb) * 0.3) * 0.78),
                           (wb, yb + (ya - yb) * 0.3 - (hb + (ha - hb) * 0.3) * 0.55), (wa, ya - ha * 0.55)],
                          fill="#f2c76a" if lit else "#151a2a", outline="#111")
        # overhead wires
        for k in range(4):
            d.line([(0, 120 + k * 30), (vx, vy - 260 + k * 14), (LW, 90 + k * 34)], fill="#0a0a0a", width=3)
        # streetlight on the right with a cone of light
        px, py = 1460, 980
        d.polygon([(px - 40, 340), (px + 40 - 300, 340), (px - 520, LH), (px + 420, LH)], fill=(255, 190, 90, 30))
        d.ellipse((px - 620, 900, px + 420, 1080 + 120), fill=(255, 190, 90, 40))
        d.rectangle((px - 10, 320, px + 10, py), fill="#3a3a3a", outline="#111", width=2)
        d.line((px, 330, px - 140, 310), fill="#3a3a3a", width=10)
        d.rounded_rectangle((px - 200, 300, px - 110, 330), 8, fill="#222", outline="#111", width=2)
        d.ellipse((px - 190, 318, px - 120, 340), fill="#ffd27a")
        # rubbish heap by the left wall
        for k in range(14):
            x, y = 240 + rnd.randint(-120, 160), 960 + rnd.randint(-40, 30)
            d.ellipse((x - 40, y - 26, x + 40, y + 26), fill=rnd.choice(["#2f3a2c", "#4a3d2e", "#3a3a48", "#5a2e2e"]), outline="#111", width=2)
        # parked scooter silhouette on the right
        sx, sy = 1660, 990
        d.ellipse((sx - 140, sy - 40, sx - 60, sy + 40), fill="#111", outline="#444", width=4)
        d.ellipse((sx + 60, sy - 40, sx + 140, sy + 40), fill="#111", outline="#444", width=4)
        d.polygon([(sx - 130, sy - 40), (sx + 80, sy - 40), (sx + 130, sy - 90), (sx + 60, sy - 150), (sx - 100, sy - 110)], fill="#7a2a2a", outline="#111")
        d.rounded_rectangle((sx - 110, sy - 130, sx + 20, sy - 100), 12, fill="#222")
        d.line((sx + 100, sy - 110, sx + 130, sy - 200), fill="#333", width=10)
        d.line((sx + 100, sy - 200, sx + 170, sy - 200), fill="#222", width=8)
        for k in range(10):  # darkness at the far end
            d.ellipse((vx - 200 + k * 10, vy - 220 + k * 8, vx + 200 - k * 10, vy + 120 - k * 8), fill=(0, 0, 0, 14))
        return im

    def bg_kamra_raat(fire=False):
        """A teenager's bedroom at night: bed with a blue checked bedsheet and pillow, a socket board just above the
        headboard, bedside table with a lamp, study desk, posters, window with the moon. fire=True: an orange flicker."""
        im = Image.new("RGB", (LW, LH), "#2a3350")
        d = ImageDraw.Draw(im, "RGBA")
        d.rectangle((0, 0, LW, 840), fill="#3a4870")  # wall
        for x in range(0, LW, 60):  # faint wallpaper stripe
            d.rectangle((x, 0, x + 30, 840), fill=(255, 255, 255, 6))
        d.rectangle((0, 840, LW, LH), fill="#5a4234")  # wooden floor
        for y in range(860, LH, 46):
            d.line((0, y, LW, y), fill=(0, 0, 0, 50), width=3)
        rnd = random.Random(41)
        for y in range(840, LH, 46):
            for x in range(rnd.randint(-200, 0), LW, 300):
                d.line((x, y, x, y + 46), fill=(0, 0, 0, 40), width=3)
        # window with the moon and city lights
        wb = (1380, 160, 1760, 520)
        d.rectangle(wb, fill="#0e1430", outline="#d9d2c4", width=16)
        d.ellipse((1600, 200, 1680, 280), fill="#f0eed8")
        for _ in range(30):
            x, y = rnd.randint(1400, 1740), rnd.randint(380, 500)
            d.rectangle((x, y, x + 6, y + 8), fill=rnd.choice(["#f2d16b", "#ffe9a8", "#8fb7ff"]))
        d.line((1570, 160, 1570, 520), fill="#d9d2c4", width=10)
        L._window_dress(d, wb, curtain="#5a6a9a")
        # posters
        d.rectangle((140, 170, 360, 450), fill="#d84a3a", outline="#111", width=5)
        d.ellipse((190, 230, 310, 350), fill="#f2c94c", outline="#111", width=4)
        d.text((250, 400), "CRICKET", font=F("impact.ttf", 40), fill="white", anchor="mm")
        d.rectangle((400, 200, 560, 400), fill="#2e8b6a", outline="#111", width=5)
        d.polygon([(420, 380), (480, 250), (540, 380)], fill="#f4f1ea")
        # study desk with books and a lamp, left
        d.rectangle((90, 640, 470, 670), fill="#7a5a3a", outline="#111", width=4)
        d.rectangle((110, 670, 130, 860), fill="#5a3d26")
        d.rectangle((430, 670, 450, 860), fill="#5a3d26")
        for k, col in enumerate(["#c0392b", "#2471a3", "#27ae60", "#f39c12"]):
            d.rectangle((140 + k * 30, 560, 166 + k * 30, 640), fill=col, outline="#111", width=2)
        d.line((380, 640, 360, 560), fill="#222", width=6)
        d.polygon([(330, 560), (400, 560), (380, 520), (350, 520)], fill="#3a3a3a", outline="#111")
        L._room_light(d, 840, night=True, lamp=(1260, 560, 260))
        # socket board above the bedside table (the danger point), drawn after the room light
        L._switchboard(d, 1180, 470, n=3)
        d.ellipse((1205, 520, 1225, 540), fill="#ff4a3a")  # power indicator
        # bed: headboard, mattress, checked sheet, pillow
        d.ellipse((560, 880, 1300, 960), fill=(0, 0, 0, 90))
        d.rounded_rectangle((560, 520, 620, 900), 14, fill="#6b4a2e", outline="#111", width=5)  # headboard (left)
        d.rectangle((580, 700, 1300, 880), fill="#6b4a2e", outline="#111", width=5)  # frame
        d.rounded_rectangle((600, 660, 1290, 760), 24, fill="#e9ecf4", outline="#111", width=5)  # mattress
        d.rounded_rectangle((640, 650, 1290, 790), 26, fill="#3a6ab0", outline="#111", width=5)  # bedsheet
        for x in range(660, 1290, 56):
            d.line((x, 654, x - 10, 786), fill=(255, 255, 255, 50), width=4)
        for y in range(670, 790, 40):
            d.line((644, y, 1286, y), fill=(255, 255, 255, 40), width=4)
        d.polygon([(640, 790), (1290, 790), (1280, 840), (650, 840)], fill="#2c5390", outline="#111")  # sheet overhang
        # bedside table with a lamp, right of the bed
        d.rectangle((1320, 660, 1500, 860), fill="#7a5a3a", outline="#111", width=5)
        d.rectangle((1440, 660, 1500, 860), fill=(0, 0, 0, 40))
        d.rectangle((1340, 700, 1480, 760), outline="#3b2a1a", width=4)
        d.ellipse((1400, 722, 1420, 742), fill="#d8b84a")
        d.rectangle((1395, 590, 1425, 660), fill="#c9a24a", outline="#111", width=3)
        d.polygon([(1350, 590), (1470, 590), (1440, 520), (1380, 520)], fill="#f2e2b0", outline="#111")
        for k in range(6):
            d.ellipse((1410 - 140 + k * 20, 540 - 90 + k * 14, 1410 + 140 - k * 20, 600 + 60 - k * 10), fill=(255, 220, 150, 10))
        if fire:
            for k in range(8):
                d.ellipse((700 - k * 40, 520 - k * 30, 1100 + k * 40, 900 + k * 20), fill=(255, 120, 40, 10))
        return im

    L._BG["a-shaadi-hall"] = bg_shaadi_hall
    L._BG["a-maidan"] = bg_maidan
    L._BG["a-maidan-shaam"] = lambda: bg_maidan(True)
    L._BG["a-gali-raat"] = bg_gali_raat
    L._BG["a-kamra-raat"] = bg_kamra_raat
    L._BG["a-kamra-aag"] = lambda: bg_kamra_raat(True)

    # ------------------------------------------------------------------ props
    def dog(d, cx, by, s, t, colour="#a8763e", angry=True, run=False, flip=False, bark=False):
        """Adult street dog (cx, by = feet): lean deep-chested body with a tucked belly, long jointed legs, upright ears,
        long muzzle; angry=True bares teeth with hackles up; run=True strides the legs; bark=True flashes a bark mark."""
        sx = -1 if flip else 1
        X = lambda u: cx + sx * u * s
        lw = max(2, int(4 * s))
        fur = colour
        dark = mix(colour, "#000000", 0.35)
        pale = mix(colour, "#ffffff", 0.45)
        ph = t * (16 if run else 0)
        bob = (6 * abs(math.sin(ph)) if run else 0) * s
        y = by - bob
        d.ellipse((X(-110) if sx > 0 else X(130), by - 10 * s, X(130) if sx > 0 else X(-110), by + 12 * s), fill=(0, 0, 0, 70))
        tail_up = -30 if angry else -10
        d.line([(X(-95), y - 150 * s), (X(-130), y - 170 * s + tail_up * s), (X(-140), y - 210 * s + tail_up * s)], fill=dark,
               width=max(3, int(14 * s)), joint="curve")
        for k, (lx, p) in enumerate(((-80, 0), (-55, math.pi), (60, math.pi), (85, 0))):  # jointed legs
            far = k in (1, 2)
            hind = lx < 0
            col = dark if far else fur
            sw = 22 * math.sin(ph + p) if run else 0
            if hind:  # thigh forward, hock back, paw
                pts = [(X(lx), y - 140 * s), (X(lx + 16 + sw * 0.4), y - 92 * s), (X(lx - 8 + sw * 0.8), y - 44 * s), (X(lx + sw), by - 8 * s)]
                wid = [30, 20, 15]
            else:  # straight foreleg with a wrist
                pts = [(X(lx), y - 130 * s), (X(lx + sw * 0.5), y - 70 * s), (X(lx + 4 + sw * 0.9), y - 30 * s), (X(lx + sw), by - 8 * s)]
                wid = [24, 17, 14]
            for j in range(3):
                d.line([pts[j], pts[j + 1]], fill="#111", width=max(4, int((wid[j] + 6) * s)))
            for j in range(3):
                d.line([pts[j], pts[j + 1]], fill=col, width=max(3, int(wid[j] * s)))
                d.ellipse((pts[j + 1][0] - wid[min(j + 1, 2)] * s / 2, pts[j + 1][1] - wid[min(j + 1, 2)] * s / 2,
                           pts[j + 1][0] + wid[min(j + 1, 2)] * s / 2, pts[j + 1][1] + wid[min(j + 1, 2)] * s / 2), fill=col)
            paw = pts[-1]
            d.ellipse((paw[0] - 14 * s + sx * 6 * s, paw[1] - 9 * s, paw[0] + 14 * s + sx * 6 * s, paw[1] + 8 * s), fill=col, outline="#111", width=lw)
        body = [(X(-110), y - 170 * s), (X(40), y - 186 * s), (X(100), y - 176 * s), (X(108), y - 120 * s),
                (X(60), y - 104 * s), (X(-20), y - 118 * s), (X(-100), y - 120 * s)]
        d.polygon(body, fill=fur, outline="#111", width=lw)
        d.polygon([(X(-20), y - 120 * s), (X(60), y - 106 * s), (X(100), y - 124 * s), (X(40), y - 140 * s)], fill=pale)  # chest/belly
        d.polygon([(X(-110), y - 170 * s), (X(40), y - 186 * s), (X(40), y - 172 * s), (X(-104), y - 156 * s)], fill=(0, 0, 0, 50))  # back shade
        if angry:
            for k in range(9):  # raised hackles: short fur tufts along the shoulders
                hx0 = X(-40 + k * 10)
                yb = y - 176 * s - k * 1.2 * s
                d.line([(hx0, yb), (hx0 + sx * 5 * s, yb - 14 * s)], fill=dark, width=max(2, int(6 * s)))
        hx, hy = X(118), y - 196 * s  # head
        d.polygon([(X(84), y - 172 * s), (X(104), y - 120 * s), (X(132), y - 150 * s), (X(126), y - 200 * s)], fill=fur, outline="#111", width=lw)  # neck
        d.ellipse((hx - 36 * s, hy - 34 * s, hx + 36 * s, hy + 34 * s), fill=fur, outline="#111", width=lw)
        mz = [(hx + sx * 14 * s, hy - 6 * s), (hx + sx * 74 * s, hy + 4 * s), (hx + sx * 78 * s, hy + 22 * s), (hx + sx * 16 * s, hy + 30 * s)]
        d.polygon(mz, fill=pale, outline="#111", width=lw)
        d.ellipse((hx + sx * 70 * s - 10 * s, hy - 2 * s, hx + sx * 70 * s + 10 * s, hy + 14 * s), fill="#111")  # nose
        back = -14 if angry else 0
        for ex in (-22, 2):  # pointed ears (pinned back when angry)
            e = hx + sx * ex * s
            d.polygon([(e - 12 * s, hy - 24 * s), (e + 12 * s, hy - 28 * s), (e + sx * (back - 4) * s, hy - 70 * s - back * s)], fill=dark, outline="#111", width=max(1, int(3 * s)))
        ex, ey = hx + sx * 14 * s, hy - 10 * s
        d.ellipse((ex - 8 * s, ey - 7 * s, ex + 8 * s, ey + 7 * s), fill="#f2d16b" if angry else "#111", outline="#111", width=max(1, int(2 * s)))
        d.ellipse((ex - 3 * s, ey - 5 * s, ex + 3 * s, ey + 5 * s), fill="#111")
        if angry:
            d.line([(ex - sx * 12 * s, ey - 16 * s), (ex + sx * 12 * s, ey - 6 * s)], fill="#111", width=max(2, int(5 * s)))
            jaw = 10 * s * (0.5 + 0.5 * math.sin(t * 22)) if bark else 4 * s
            d.polygon([(hx + sx * 22 * s, hy + 22 * s), (hx + sx * 74 * s, hy + 18 * s), (hx + sx * 70 * s, hy + 30 * s + jaw), (hx + sx * 20 * s, hy + 34 * s + jaw)], fill="#7a1e2a", outline="#111")
            for k in range(5):
                tx = hx + sx * (28 + k * 10) * s
                d.polygon([(tx - 4 * s, hy + 21 * s), (tx + 4 * s, hy + 21 * s), (tx, hy + 30 * s)], fill="white")
        if bark and int(t * 5) % 2 == 0:
            bx, bby = hx + sx * 110 * s, hy - 10 * s
            for k in range(3):
                a = math.radians(-30 + k * 30)
                d.line([(bx + sx * 12 * s * math.cos(a), bby + 12 * s * math.sin(a)), (bx + sx * 42 * s * math.cos(a), bby + 42 * s * math.sin(a))], fill="#ffffff", width=max(2, int(5 * s)))

    def cycle(d, cx, by, s, t, flip=False, moving=False, colour="#1f5fae", fallen=False):
        """Gents' bicycle side view (cx, by = ground under the middle): spoked wheels, diamond frame, saddle, handlebar,
        chain ring, carrier. fallen=True: lying on its side on the ground."""
        sx = -1 if flip else 1
        lw = max(2, int(4 * s))
        if fallen:
            d.ellipse((cx - 240 * s, by - 30 * s, cx + 240 * s, by + 14 * s), fill=(0, 0, 0, 70))
            for wx in (-150, 150):
                d.ellipse((cx + wx * s - 110 * s, by - 34 * s, cx + wx * s + 110 * s, by + 4 * s), outline="#111", width=max(3, int(12 * s)))
                d.ellipse((cx + wx * s - 100 * s, by - 28 * s, cx + wx * s + 100 * s, by - 2 * s), outline="#555", width=max(1, int(3 * s)))
            d.line([(cx - 150 * s, by - 16 * s), (cx, by - 40 * s), (cx + 150 * s, by - 16 * s), (cx - 20 * s, by - 26 * s), (cx - 150 * s, by - 16 * s)], fill=colour, width=max(3, int(12 * s)))
            d.line([(cx + 150 * s, by - 16 * s), (cx + 190 * s, by - 70 * s)], fill="#333", width=max(3, int(8 * s)))
            return
        X = lambda u: cx + sx * u * s
        r = 110 * s
        rot = t * 10 if moving else 0
        for wx in (-150, 150):
            c = (X(wx), by - r)
            d.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), outline="#111", width=max(3, int(14 * s)))
            d.ellipse((c[0] - r + 8 * s, c[1] - r + 8 * s, c[0] + r - 8 * s, c[1] + r - 8 * s), outline="#9aa0a6", width=max(1, int(4 * s)))
            for k in range(12):
                a = rot + k * math.pi / 6
                d.line([c, (c[0] + (r - 10 * s) * math.cos(a), c[1] + (r - 10 * s) * math.sin(a))], fill="#c9cdd2", width=max(1, int(2 * s)))
            d.ellipse((c[0] - 10 * s, c[1] - 10 * s, c[0] + 10 * s, c[1] + 10 * s), fill="#888", outline="#111", width=2)
        rear, front = (X(-150), by - r), (X(150), by - r)
        crank = (X(-10), by - r + 6 * s)
        seat = (X(-60), by - r - 150 * s)
        head = (X(110), by - r - 150 * s)
        for a, b in ((rear, crank), (rear, seat), (seat, crank), (seat, head), (crank, head)):
            d.line([a, b], fill="#111", width=max(4, int(16 * s)))
            d.line([a, b], fill=colour, width=max(3, int(11 * s)))
        d.line([head, front], fill="#111", width=max(4, int(14 * s)))
        d.line([head, front], fill="#9aa0a6", width=max(3, int(9 * s)))
        d.line([(X(110), by - r - 150 * s), (X(100), by - r - 200 * s), (X(60), by - r - 210 * s)], fill="#222", width=max(3, int(10 * s)), joint="curve")  # handlebar
        d.rounded_rectangle((min(X(40), X(80)), by - r - 220 * s, max(X(40), X(80)), by - r - 200 * s), int(6 * s), fill="#111")
        d.line([(X(-60), by - r - 150 * s), (X(-66), by - r - 176 * s)], fill="#333", width=max(3, int(8 * s)))
        d.polygon([(X(-110), by - r - 186 * s), (X(-30), by - r - 180 * s), (X(-40), by - r - 168 * s), (X(-104), by - r - 172 * s)], fill="#2a2a2a", outline="#111")  # saddle
        d.line([(X(-150), by - r - 70 * s), (X(-210), by - r - 70 * s), (X(-150), by - r)], fill="#555", width=max(2, int(6 * s)))  # carrier
        d.ellipse((crank[0] - 24 * s, crank[1] - 24 * s, crank[0] + 24 * s, crank[1] + 24 * s), fill="#666", outline="#111", width=lw)
        d.line([(crank[0], crank[1] - 24 * s), (rear[0], rear[1] - 8 * s)], fill="#333", width=max(1, int(3 * s)))
        d.line([(crank[0], crank[1] + 24 * s), (rear[0], rear[1] + 8 * s)], fill="#333", width=max(1, int(3 * s)))
        pa = rot * 0.6
        d.line([crank, (crank[0] + 40 * s * math.cos(pa), crank[1] + 40 * s * math.sin(pa))], fill="#222", width=max(2, int(6 * s)))
        d.ellipse((X(170) - 10 * s, by - r - 160 * s, X(170) + 10 * s, by - r - 140 * s), fill="#f2d16b", outline="#111", width=2)  # lamp

    def stumps(d, cx, by, s, t, bat=True, fallen=False):
        """Three wooden stumps with bails (cx, by = ground), and a taped bat leaning on them; fallen=True knocks them over."""
        lw = max(2, int(3 * s))
        d.ellipse((cx - 70 * s, by - 8 * s, cx + 90 * s, by + 10 * s), fill=(0, 0, 0, 60))
        for k in (-1, 0, 1):
            x = cx + k * 26 * s
            if fallen:
                d.rounded_rectangle((x - 80 * s, by - 16 * s, x + 80 * s, by - 4 * s), int(5 * s), fill="#e8d2a0", outline="#111", width=lw)
                continue
            d.rounded_rectangle((x - 7 * s, by - 180 * s, x + 7 * s, by), int(5 * s), fill="#e8d2a0", outline="#111", width=lw)
            d.line((x + 3 * s, by - 176 * s, x + 3 * s, by - 6 * s), fill=(0, 0, 0, 50), width=max(1, int(3 * s)))
        if not fallen:
            for k in (-0.5, 0.5):
                x = cx + k * 26 * s
                d.rounded_rectangle((x - 14 * s, by - 190 * s, x + 14 * s, by - 182 * s), int(3 * s), fill="#c9a86a", outline="#111", width=max(1, int(2 * s)))
        if bat:
            bx = cx + 110 * s
            d.polygon([(bx - 18 * s, by), (bx + 18 * s, by), (bx + 28 * s, by - 160 * s), (bx - 6 * s, by - 164 * s)], fill="#e3c58a", outline="#111")
            d.line((bx + 6 * s, by - 8 * s, bx + 14 * s, by - 156 * s), fill=(0, 0, 0, 50), width=max(1, int(4 * s)))
            d.line((bx + 11 * s, by - 162 * s, bx + 24 * s, by - 250 * s), fill="#111", width=max(3, int(14 * s)))
            d.line((bx + 11 * s, by - 162 * s, bx + 24 * s, by - 250 * s), fill="#2b2b2b", width=max(2, int(10 * s)))  # grip tape
            for k in range(5):
                gy = by - 172 * s - k * 16 * s
                d.line((bx + 6 * s + k * 2 * s, gy, bx + 20 * s + k * 2 * s, gy - 4 * s), fill="#555", width=max(1, int(2 * s)))
            d.ellipse((bx - 60 * s, by - 18 * s, bx - 38 * s, by + 4 * s), fill="#c0392b", outline="#111", width=max(1, int(2 * s)))  # tennis-taped ball
            d.arc((bx - 60 * s, by - 18 * s, bx - 38 * s, by + 4 * s), 200, 340, fill="white", width=max(1, int(2 * s)))

    def powerbank(d, cx, cy, s, t, swell=0.0, smoke=0.0, glow=False, x1=None, y1=None, phone=True):
        """A power bank charging a phone on the bed (cx, cy = centre). swell 0..1 puffs the case up and splits the seam;
        smoke 0..1 lets grey smoke curl up; glow=True adds a red-orange glow at the split; x1, y1 = socket the cable runs to."""
        lw = max(2, int(4 * s))
        w, h = 150 * s, 70 * s
        puff = swell * 26 * s
        if x1 is not None:
            pts = [(cx + w / 2, cy), (cx + w / 2 + 60 * s, cy + 30 * s), ((cx + x1) / 2, (cy + y1) / 2 + 80 * s), (x1, y1)]
            d.line(pts, fill="#111", width=max(3, int(9 * s)), joint="curve")
            d.line(pts, fill="#e8e8e8", width=max(2, int(5 * s)), joint="curve")
            d.rounded_rectangle((x1 - 14 * s, y1 - 18 * s, x1 + 14 * s, y1 + 18 * s), int(4 * s), fill="#eeeeee", outline="#111", width=max(1, int(3 * s)))
        if phone:  # phone face-down next to it with its cable
            px = cx - w / 2 - 150 * s
            d.line([(cx - w / 2, cy + 6 * s), (px + 60 * s, cy + 30 * s)], fill="#111", width=max(2, int(6 * s)))
            d.rounded_rectangle((px - 60 * s, cy - 18 * s, px + 70 * s, cy + 42 * s), int(14 * s), fill="#22262e", outline="#111", width=lw)
            d.rectangle((px - 40 * s, cy - 8 * s, px - 10 * s, cy + 8 * s), fill="#3a3f4a")
        d.ellipse((cx - w / 2 - 6 * s, cy + h / 2 - 8 * s, cx + w / 2 + 6 * s, cy + h / 2 + 14 * s), fill=(0, 0, 0, 80))
        d.rounded_rectangle((cx - w / 2, cy - h / 2 - puff, cx + w / 2, cy + h / 2), int(16 * s + puff * 0.6), fill="#30343c", outline="#111", width=lw)
        d.rounded_rectangle((cx - w / 2 + 8 * s, cy - h / 2 - puff + 6 * s, cx + w / 2 - 8 * s, cy - h / 2 - puff + 18 * s), int(6 * s), fill=(255, 255, 255, 40))
        for k in range(4):  # charge LEDs
            on = k < 3 if swell < 0.5 else (int(t * 6) % 2 == 0 and k == 0)
            d.ellipse((cx - 40 * s + k * 22 * s, cy + 14 * s, cx - 28 * s + k * 22 * s, cy + 26 * s), fill="#4cd964" if on else "#555")
        if swell > 0.3:  # bulge and split seam
            d.line([(cx - w / 2 + 14 * s, cy - 2 * s), (cx - 10 * s, cy + 4 * s), (cx + 20 * s, cy - 6 * s), (cx + w / 2 - 12 * s, cy + 2 * s)], fill="#111", width=max(2, int(4 * s)))
            d.text((cx, cy - h / 2 - puff - 26 * s), "SOOJ GAYA", font=F("ariblk.ttf", 20 * s), fill="#ffcf5a", anchor="mm")
        if glow:
            fl = 0.7 + 0.3 * math.sin(t * 17)
            for k in range(6):
                r = (30 + k * 18) * s
                d.ellipse((cx - r, cy - r * 0.6, cx + r, cy + r * 0.6), fill=(255, 110, 40, int(30 * fl)))
            d.ellipse((cx - 16 * s, cy - 8 * s, cx + 16 * s, cy + 8 * s), fill=(255, 220, 120, int(230 * fl)))
        if smoke > 0:
            for i in range(int(10 * smoke) + 2):
                ph = (t * 0.6 + i / 8) % 1
                r = (16 + 50 * ph) * s
                x = cx + (20 * math.sin(t * 2 + i) + 30 * ph * math.sin(i)) * s
                y = cy - h / 2 - 20 * s - ph * 300 * s
                g = 110 + int(40 * ph)
                d.ellipse((x - r, y - r, x + r, y + r), fill=(g, g, g + 4, int(150 * (1 - ph) * min(1.0, smoke + 0.3))))

    def phone_screen(d, cx, cy, s, t, mode="call", name="COURIER", lines=None, warn=None):
        """A big phone (like the gps prop) showing a call, an SMS or an app screen. lines = text lines on the screen;
        warn = red strip at the bottom. mode 'call' shows accept/decline buttons."""
        w, h = 520 * s, 900 * s
        d.rounded_rectangle((cx - w / 2 + 10 * s, cy - h / 2 + 14 * s, cx + w / 2 + 10 * s, cy + h / 2 + 14 * s), int(50 * s), fill=(0, 0, 0, 90))
        d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(50 * s), fill="#111", outline="#000", width=max(3, int(8 * s)))
        x0, y0, x1, y1 = cx - w / 2 + 24 * s, cy - h / 2 + 70 * s, cx + w / 2 - 24 * s, cy + h / 2 - 70 * s
        d.rounded_rectangle((cx - 50 * s, cy - h / 2 + 26 * s, cx + 50 * s, cy - h / 2 + 44 * s), int(9 * s), fill="#2a2a2a")
        mid = (x0 + x1) / 2
        if mode == "call":
            d.rectangle((x0, y0, x1, y1), fill="#1b2a44")
            d.ellipse((mid - 80 * s, y0 + 90 * s, mid + 80 * s, y0 + 250 * s), fill="#3a5a8a", outline="#8fb7ff", width=max(2, int(5 * s)))
            d.text((mid, y0 + 170 * s), "?", font=F("impact.ttf", 110 * s), fill="white", anchor="mm")
            d.text((mid, y0 + 310 * s), name, font=F("ariblk.ttf", 40 * s), fill="white", anchor="mm")
            d.text((mid, y0 + 360 * s), "+91 7xxxx xxx21", font=F("arial.ttf", 30 * s), fill="#b8c8e0", anchor="mm")
            ring = int(t * 3) % 2 == 0
            for bx, col in ((x0 + 110 * s, "#e74c3c"), (x1 - 110 * s, "#2ecc71")):
                r = (52 + (8 if ring and col == "#2ecc71" else 0)) * s
                d.ellipse((bx - r, y1 - 170 * s - r, bx + r, y1 - 170 * s + r), fill=col, outline="#111", width=max(2, int(4 * s)))
        else:
            d.rectangle((x0, y0, x1, y1), fill="#f2f4f7" if mode == "sms" else "#fff6e8")
            d.rectangle((x0, y0, x1, y0 + 90 * s), fill="#2f6fd1" if mode == "sms" else "#d35400")
            d.text((mid, y0 + 45 * s), name, font=F("ariblk.ttf", 34 * s), fill="white", anchor="mm")
            yy = y0 + 130 * s
            for ln in (lines or []):
                big = ln.startswith("#")
                txt = ln.lstrip("#")
                if big:
                    d.rounded_rectangle((x0 + 30 * s, yy - 10 * s, x1 - 30 * s, yy + 80 * s), int(14 * s), fill="#fde2e2", outline="#c0392b", width=max(2, int(4 * s)))
                    d.text((mid, yy + 35 * s), txt, font=F("impact.ttf", 64 * s), fill="#c0392b", anchor="mm")
                    yy += 110 * s
                else:
                    d.text((mid, yy + 20 * s), txt, font=F("ariblk.ttf", 30 * s), fill="#222", anchor="mm")
                    yy += 56 * s
        if warn:
            d.rounded_rectangle((x0 + 10 * s, y1 - 110 * s if mode != "call" else y0 + 420 * s, x1 - 10 * s,
                                 y1 - 20 * s if mode != "call" else y0 + 510 * s), int(18 * s), fill="#c0392b")
            d.text((mid, y1 - 65 * s if mode != "call" else y0 + 465 * s), warn, font=F("ariblk.ttf", 28 * s), fill="white", anchor="mm")

    def ambulance(d, cx, by, s, t, flip=False, lights=True, moving=False):
        """108 ambulance van, side view (cx, by = ground): white body with a red band, '108' and a star of life, rooftop
        light bar flashing red/blue, sliding side door, wheels with hubs."""
        sx = -1 if flip else 1
        X = lambda u: cx + sx * u * s
        lw = max(2, int(5 * s))
        bob = (3 * math.sin(t * 9) if moving else 0) * s
        y = by + bob
        d.ellipse((X(-330) if sx > 0 else X(330), by - 16 * s, X(330) if sx > 0 else X(-330), by + 16 * s), fill=(0, 0, 0, 90))
        body = [(X(-320), y - 60 * s), (X(-320), y - 330 * s), (X(160), y - 330 * s), (X(250), y - 220 * s),
                (X(320), y - 200 * s), (X(320), y - 60 * s)]
        d.polygon(body, fill="#f6f6f2", outline="#111", width=lw)
        d.polygon([(X(-320), y - 120 * s), (X(320), y - 120 * s), (X(320), y - 60 * s), (X(-320), y - 60 * s)], fill=(0, 0, 0, 30))
        d.polygon([(X(-320), y - 200 * s), (X(320), y - 200 * s), (X(320), y - 170 * s), (X(-320), y - 170 * s)], fill="#d32f2f")  # band
        d.polygon([(X(170), y - 316 * s), (X(240), y - 226 * s), (X(170), y - 226 * s)], fill="#7fb2d8", outline="#111", width=max(1, int(3 * s)))  # windscreen
        d.polygon([(X(60), y - 310 * s), (X(150), y - 310 * s), (X(150), y - 226 * s), (X(60), y - 226 * s)], fill="#7fb2d8", outline="#111", width=max(1, int(3 * s)))
        d.line([(X(-60), y - 320 * s), (X(-60), y - 64 * s)], fill="#555", width=max(1, int(3 * s)))  # side door
        d.line([(X(40), y - 320 * s), (X(40), y - 64 * s)], fill="#555", width=max(1, int(3 * s)))
        d.text(((X(-200) + X(-200)) / 2, y - 260 * s), "108", font=F("impact.ttf", 80 * s), fill="#d32f2f", anchor="mm")
        d.text((X(-200), y - 145 * s), "AMBULANCE", font=F("ariblk.ttf", 26 * s), fill="#1f4e8c", anchor="mm")
        scx, scy = X(-20), y - 260 * s  # star of life
        for a in (0, 60, 120):
            ra = math.radians(a)
            d.line([(scx - 34 * s * math.sin(ra), scy - 34 * s * math.cos(ra)), (scx + 34 * s * math.sin(ra), scy + 34 * s * math.cos(ra))], fill="#1f6fd1", width=max(3, int(16 * s)))
        d.rectangle((X(300) - 10 * s, y - 150 * s, X(300) + 10 * s, y - 120 * s), fill="#f2d16b", outline="#111", width=2)  # headlamp
        flash = int(t * 6) % 2 == 0
        for k, (lx, col) in enumerate(((-120, "#e53935"), (-40, "#1e6fe0"))):
            on = lights and ((k == 0) == flash)
            d.rounded_rectangle((min(X(lx), X(lx + 70)), y - 360 * s, max(X(lx), X(lx + 70)), y - 330 * s), int(8 * s), fill=col if on else mix(col, "#000000", 0.5), outline="#111", width=max(1, int(3 * s)))
            if on:
                gx = (X(lx) + X(lx + 70)) / 2
                d.ellipse((gx - 90 * s, y - 420 * s, gx + 90 * s, y - 270 * s), fill=(255, 80, 80, 50) if k == 0 else (80, 140, 255, 50))
        rot = t * 12 if moving else 0
        for wx in (-210, 200):
            c = (X(wx), y - 52 * s)
            d.ellipse((c[0] - 56 * s, c[1] - 56 * s, c[0] + 56 * s, c[1] + 56 * s), fill="#1b1b1b", outline="#111", width=lw)
            d.ellipse((c[0] - 26 * s, c[1] - 26 * s, c[0] + 26 * s, c[1] + 26 * s), fill="#b8bcc2", outline="#111", width=max(1, int(3 * s)))
            for k in range(5):
                a = rot + k * 2 * math.pi / 5
                d.line([c, (c[0] + 22 * s * math.cos(a), c[1] + 22 * s * math.sin(a))], fill="#777", width=max(1, int(3 * s)))

    L.LPROPS["a-dog"] = dog
    L.LPROPS["a-cycle"] = cycle
    L.LPROPS["a-stumps"] = stumps
    L.LPROPS["a-powerbank"] = powerbank
    L.LPROPS["a-phone"] = phone_screen
    L.LPROPS["a-ambulance"] = ambulance

    def droop(d, cx, cy, s, t, style="dadi", talk=False, eye=True, smile=False):
        """Stroke face overlay, placed on an actor's face centre with the actor's scale (use the actor's "still": True so
        the head does not sway off it): one corner of the mouth sags, one eyelid hangs low. talk=True moves the mouth on
        one side only (slurred speech)."""
        st = E.STYLES[style]
        skin = st["skin"]
        lw = max(3, int(6 * s))
        P = lambda x, y: (cx + x * s, cy + y * s)
        d.ellipse((*P(-50, 72), *P(50, 140)), fill=skin)  # hide the engine's mouth
        o = (abs(math.sin(t * 9)) * 14 + 4) if talk else 0
        # lopsided mouth: straight on the left, dragged down on the right
        if smile:  # half a smile: the left corner lifts, the right corner hangs
            d.chord((*P(-44, 70), *P(4, 118)), 0, 180, fill="#5a1f1f", outline="#1b1b1b", width=lw)
            d.line([P(-2, 106), P(18, 116), P(38, 134)], fill="#1b1b1b", width=lw, joint="curve")
        else:
            d.line([P(-34, 100), P(-6, 102), P(18, 112), P(38, 132)], fill="#1b1b1b", width=lw, joint="curve")
        if o:
            d.polygon([P(-30, 100), P(-6, 102 + o * 0.3), P(16, 110 + o), P(-6, 104 + o)], fill="#5a1f1f", outline="#1b1b1b")
        if eye:  # heavy eyelid over her left eye (viewer's right)
            d.chord((*P(15, -48), *P(95, 48)), 180, 360, fill=skin)
            d.line([P(17, 2), P(93, 8)], fill="#1b1b1b", width=lw)
            if st.get("glasses"):
                d.ellipse((*P(5, -54), *P(105, 54)), outline="#3a2a1a", width=lw)

    L.LPROPS["a-droop"] = droop

    # ------------------------------------------------------------------ mobile shop (RK-41)
    def bg_mobile_dukaan():
        """A small market mobile-accessories shop seen from the customer side: tube light, a backlit sign, slatwall with
        hanging chargers, cables and earphones, shelves of phone boxes, a poster, tiled floor (counter is an fg)."""
        im = Image.new("RGB", (LW, LH), "#d9d4c7")
        d = ImageDraw.Draw(im, "RGBA")
        vgrad(d, 0, 820, "#e9e4d6", "#cfc8b6")
        d.rectangle((0, 0, LW, 140), fill="#c0392b")  # backlit sign band
        d.rectangle((0, 0, LW, 40), fill="#8e2a20")
        d.rectangle((0, 132, LW, 144), fill="#7a1e16")
        d.text((1300, 92), "MOBILE · ACCESSORIES", font=F("ariblk.ttf", 40), fill="#fff3d6", anchor="mm")
        d.rounded_rectangle((820, 150, 1100, 172), 10, fill="#f6f2dc", outline="#777", width=3)  # tube light
        for k in range(6):
            d.ellipse((700 - k * 40, 120 - k * 14, 1220 + k * 40, 220 + k * 30), fill=(255, 250, 220, 7))
        # slatwall on the left with hanging products
        d.rectangle((60, 200, 760, 760), fill="#b8a888", outline="#5a4a38", width=5)
        for y in range(220, 760, 34):
            d.line((64, y, 756, y), fill=(0, 0, 0, 40), width=3)
        rnd = random.Random(411)
        for row, y in enumerate((260, 420, 580)):
            for k in range(6):
                x = 110 + k * 110
                d.line((x, y - 20, x, y + 6), fill="#555", width=4)  # hook
                col = rnd.choice(["#2f6fd1", "#e04848", "#27ae60", "#222222", "#f39c12", "#8e44ad"])
                d.rounded_rectangle((x - 40, y, x + 40, y + 120), 8, fill="#f4f6f8", outline="#333", width=3)  # blister card
                d.rectangle((x - 40, y, x + 40, y + 26), fill=col)
                if row == 0:  # coiled cables
                    d.ellipse((x - 24, y + 40, x + 24, y + 96), outline=col, width=6)
                elif row == 1:  # chargers
                    d.rounded_rectangle((x - 20, y + 40, x + 20, y + 96), 6, fill="#fafafa", outline="#333", width=3)
                    d.rectangle((x - 8, y + 30, x - 2, y + 42), fill="#888")
                    d.rectangle((x + 2, y + 30, x + 8, y + 42), fill="#888")
                else:  # earphones
                    d.arc((x - 26, y + 36, x + 26, y + 100), 200, 340, fill="#333", width=4)
                    d.ellipse((x - 30, y + 70, x - 16, y + 84), fill="#333")
                    d.ellipse((x + 16, y + 70, x + 30, y + 84), fill="#333")
        # shelves of phone boxes on the right
        for y in (260, 430, 600):
            d.rectangle((1180, y + 110, 1860, y + 130), fill="#7a5a3a", outline="#3b2a1a", width=3)
            d.rectangle((1180, y + 130, 1860, y + 140), fill=(0, 0, 0, 50))
            x = 1200
            while x < 1820:
                w = rnd.randint(70, 110)
                h = rnd.randint(70, 105)
                col = rnd.choice(["#f4f4f4", "#1f1f1f", "#2f6fd1", "#d35400", "#16a085"])
                d.rectangle((x, y + 110 - h, x + w, y + 110), fill=col, outline="#333", width=3)
                d.rectangle((x + w - 16, y + 110 - h, x + w, y + 110), fill=(0, 0, 0, 40))
                d.rounded_rectangle((x + w / 2 - 14, y + 110 - h + 14, x + w / 2 + 14, y + 110 - h + 60), 6, outline="#999", width=2)
                x += w + 10
        # poster: the safety tip in the shop (BIS mark)
        d.rectangle((820, 260, 1100, 620), fill="#fdf6e3", outline="#3b2a1a", width=6)
        d.rectangle((820, 260, 1100, 330), fill="#1f4e8c")
        d.text((960, 295), "ASLI CHARGER", font=F("impact.ttf", 44), fill="white", anchor="mm")
        d.rounded_rectangle((880, 360, 1040, 470), 12, outline="#1f4e8c", width=6)
        d.text((960, 400), "BIS", font=F("impact.ttf", 50), fill="#1f4e8c", anchor="mm")
        d.text((960, 448), "R-41xxxxxx", font=F("ariblk.ttf", 20), fill="#1f4e8c", anchor="mm")
        d.text((960, 520), "Mark dekho,", font=F("ariblk.ttf", 26), fill="#222", anchor="mm")
        d.text((960, 560), "tab kharido", font=F("ariblk.ttf", 26), fill="#222", anchor="mm")
        # floor
        d.rectangle((0, 820, LW, LH), fill="#bfb6a2")
        for x in range(-400, LW + 400, 160):
            d.line((x, 820, 960 + (x - 960) * 1.8, LH), fill=(0, 0, 0, 40), width=3)
        for y in (860, 920, 1000):
            d.line((0, y, LW, y), fill=(0, 0, 0, 40), width=3)
        for k in range(6):
            d.rectangle((0, 820 + k * 8, LW, 828 + k * 8), fill=(0, 0, 0, int(60 * (1 - k / 6))))
        return im

    def fg_counter():
        """Glass display counter across the lower frame: wooden frame, glass top with a glint, phones and power banks on
        display inside, price tags; the shopkeeper stands behind it."""
        im = Image.new("RGBA", (LW, LH), (0, 0, 0, 0))
        d = ImageDraw.Draw(im, "RGBA")
        x0, x1, y0 = 760, 1560, 780
        d.rectangle((x0, y0, x1, LH), fill=(90, 62, 40, 255), outline=(30, 20, 10, 255), width=6)
        d.rectangle((x0 + 24, y0 + 40, x1 - 24, y0 + 220), fill=(190, 220, 230, 200), outline=(30, 20, 10, 255), width=4)  # glass
        for k in range(5):  # products inside
            px = x0 + 80 + k * 150
            d.rounded_rectangle((px, y0 + 120, px + 70, y0 + 200), 10, fill=(40, 44, 52, 255), outline=(10, 10, 10, 255), width=3)
            d.rectangle((px + 8, y0 + 130, px + 62, y0 + 186), fill=(80, 140, 220, 255) if k % 2 else (60, 60, 70, 255))
            d.rectangle((px + 10, y0 + 204, px + 60, y0 + 216), fill=(255, 230, 120, 255))  # price tag
        d.polygon([(x0 + 60, y0 + 40), (x0 + 120, y0 + 40), (x0 + 60, y0 + 140)], fill=(255, 255, 255, 70))  # glint
        d.rectangle((x0 - 10, y0 - 14, x1 + 10, y0 + 10), fill=(120, 86, 56, 255), outline=(30, 20, 10, 255), width=4)  # top rail
        d.line((x0, y0 - 10, x1, y0 - 10), fill=(255, 255, 255, 70), width=3)
        d.rectangle((x1 - 120, y0, x1, LH), fill=(0, 0, 0, 50))  # shade side
        return im

    L._BG["a-mobile-dukaan"] = bg_mobile_dukaan
    L._FG["a-counter"] = fg_counter
