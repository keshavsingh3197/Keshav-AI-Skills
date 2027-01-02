"""Visual themes for race videos. Each theme draws: a full background, a wide scenery strip (scrolls slowly behind the
track for a sense of speed) and the lane band. Rotate themes between episodes so no two races look alike; add a theme
by adding a class with the same three methods and an entry in THEMES.
"""
import math
import random

from PIL import Image, ImageDraw


def _grad(w, h, top, bottom):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        k = y / max(1, h - 1)
        d.line([(0, y), (w, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(top, bottom)))
    return img


class Savanna:
    name = "savanna"
    sky = ((255, 170, 90), (255, 222, 160))
    ground = (196, 150, 86)
    lane = ((205, 156, 92), (190, 142, 80))
    line = (250, 236, 210)

    def background(self, w, h, head_y1, ty0, ty1):
        img = _grad(w, h, *self.sky)
        d = ImageDraw.Draw(img)
        d.ellipse([w * 0.62, 40, w * 0.62 + 260, 300], fill=(255, 236, 170))           # sun
        d.rectangle([0, ty1, w, h], fill=self.ground)
        rng = random.Random(4)
        for _ in range(220):                                                               # grass tufts below track
            x, y = rng.uniform(0, w), rng.uniform(ty1 + 10, h)
            d.line([(x, y), (x + rng.uniform(-6, 6), y - rng.uniform(8, 20))], fill=(150, 118, 60), width=3)
        return img

    def scenery(self, w, h, rng):
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        pts = [(0, h)] + [(x, h * 0.55 + math.sin(x / 260) * 22 + math.sin(x / 90) * 8) for x in range(0, w + 20, 20)] + [(w, h)]
        d.polygon(pts, fill=(214, 160, 96))
        for i in range(int(w / 260)):                                                      # acacia trees
            x = i * 260 + rng.uniform(0, 160)
            base = h * 0.62 + rng.uniform(-6, 10)
            s = rng.uniform(0.7, 1.2)
            d.line([(x, base), (x + 6 * s, base - 70 * s)], fill=(80, 50, 30), width=int(8 * s))
            d.ellipse([x - 60 * s, base - 95 * s, x + 75 * s, base - 62 * s], fill=(96, 112, 46))
        pts = [(0, h)] + [(x, h * 0.82 + math.sin(x / 120 + 1) * 6) for x in range(0, w + 20, 20)] + [(w, h)]
        d.polygon(pts, fill=(178, 132, 72))
        return img

    def lanes(self, w, h, n):
        img = Image.new("RGB", (w, int(h)))
        d = ImageDraw.Draw(img)
        lh = h / n
        for i in range(n):
            d.rectangle([0, i * lh, w, (i + 1) * lh], fill=self.lane[i % 2])
        rng = random.Random(9)
        for _ in range(500):  # pebbles / texture
            x, y = rng.uniform(0, w), rng.uniform(0, h)
            d.ellipse([x, y, x + 4, y + 3], fill=(170, 124, 70))
        for i in range(n + 1):
            d.line([(0, i * lh), (w, i * lh)], fill=self.line, width=4)
        return img


class Stadium(Savanna):
    name = "stadium"
    sky = ((40, 90, 200), (140, 200, 255))
    ground = (60, 150, 70)
    lane = ((196, 70, 56), (184, 62, 50))
    line = (255, 255, 255)

    def background(self, w, h, head_y1, ty0, ty1):
        img = _grad(w, h, *self.sky)
        d = ImageDraw.Draw(img)
        d.rectangle([0, ty1, w, h], fill=self.ground)
        for i in range(0, w, 120):                                                         # grass stripes
            d.rectangle([i, ty1, i + 60, h], fill=(70, 162, 80))
        for x in (120, w - 120):                                                           # floodlights
            d.line([(x, 0), (x, 120)], fill=(60, 60, 70), width=10)
            d.rectangle([x - 50, 0, x + 50, 40], fill=(250, 250, 220))
        return img

    def scenery(self, w, h, rng):
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rectangle([0, h * 0.25, w, h], fill=(50, 56, 80))                                # stands
        cols = [(250, 90, 90), (90, 160, 250), (250, 220, 90), (240, 240, 240), (120, 220, 120), (255, 150, 60)]
        for row in range(6):
            y = h * 0.3 + row * (h * 0.11)
            for x in range(0, w, 22):
                c = rng.choice(cols)
                d.ellipse([x + rng.uniform(0, 8), y, x + 14 + rng.uniform(0, 8), y + 14], fill=c)   # crowd heads
        d.rectangle([0, h * 0.92, w, h], fill=(30, 30, 40))
        return img


class Night(Savanna):
    name = "night"
    sky = ((10, 12, 40), (60, 40, 110))
    ground = (24, 30, 50)
    lane = ((40, 44, 70), (34, 38, 62))
    line = (120, 240, 255)

    def background(self, w, h, head_y1, ty0, ty1):
        img = _grad(w, h, *self.sky)
        d = ImageDraw.Draw(img)
        rng = random.Random(2)
        for _ in range(160):
            x, y = rng.uniform(0, w), rng.uniform(0, ty0)
            r = rng.choice((1, 1, 2, 3))
            d.ellipse([x, y, x + r, y + r], fill=(255, 255, 240))
        d.ellipse([w * 0.7, 60, w * 0.7 + 150, 210], fill=(240, 240, 220))
        d.rectangle([0, ty1, w, h], fill=self.ground)
        return img

    def scenery(self, w, h, rng):
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        x = 0
        while x < w:                                                                       # city skyline
            bw, bh = rng.uniform(50, 120), rng.uniform(h * 0.3, h * 0.9)
            d.rectangle([x, h - bh, x + bw, h], fill=(26, 28, 56))
            for wy in range(int(h - bh + 10), h - 10, 22):
                for wx in range(int(x + 8), int(x + bw - 10), 18):
                    if rng.random() < 0.35:
                        d.rectangle([wx, wy, wx + 8, wy + 10], fill=(255, 220, 120))
            x += bw + rng.uniform(4, 20)
        return img


THEMES = {c.name: c for c in (Savanna, Stadium, Night)}


def get(name):
    return THEMES.get(name, Savanna)()
