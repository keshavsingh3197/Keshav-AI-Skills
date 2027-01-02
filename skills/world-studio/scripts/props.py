"""Props and sets for the silent comedy series, drawn in world coordinates through a camera View.

World: y grows downwards, the floor line is at FLOOR. A prop's (x, y) is its bottom centre unless noted.
Each prop type is a function draw_<type>(v, p, t) where p holds its current (tweened) parameters. Add a prop by
adding a function and a DEFAULTS entry. Sets are drawn once at high resolution (set_<name>) and cropped per frame.
"""
import math
import random

from PIL import Image, ImageDraw, ImageFilter

OUT = (32, 24, 28)
FLOOR = 900


class View:
    """World -> frame pixels. k = frame pixels per world unit (zoom x supersample)."""

    def __init__(self, d, cx, cy, k, fw, fh):
        self.d, self.cx, self.cy, self.k, self.fw, self.fh = d, cx, cy, k, fw, fh

    def p(self, x, y):
        return ((x - self.cx) * self.k + self.fw / 2, (y - self.cy) * self.k + self.fh / 2)

    def w(self, n):
        return max(1, int(n * self.k))

    def poly(self, pts, fill, ow=3.0):
        self.d.polygon([self.p(*q) for q in pts], fill=fill, outline=OUT if ow else None, width=self.w(ow) if ow else 0)

    def rect(self, x0, y0, x1, y1, fill, ow=3.0, r=0):
        a, b = self.p(x0, y0), self.p(x1, y1)
        box = [min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])]
        if r:
            self.d.rounded_rectangle(box, int(r * self.k), fill=fill, outline=OUT if ow else None, width=self.w(ow) if ow else 0)
        else:
            self.d.rectangle(box, fill=fill, outline=OUT if ow else None, width=self.w(ow) if ow else 0)

    def ell(self, x, y, rx, ry, fill, ow=3.0):
        a, b = self.p(x - rx, y - ry), self.p(x + rx, y + ry)
        self.d.ellipse([a[0], a[1], b[0], b[1]], fill=fill, outline=OUT if ow else None, width=self.w(ow) if ow else 0)

    def line(self, pts, w, fill):
        self.d.line([self.p(*q) for q in pts], fill=fill, width=self.w(w), joint="curve")

    def text(self, x, y, s, font, fill, anchor="mm"):
        self.d.text(self.p(x, y), s, font=font, fill=fill, anchor=anchor)


def rot_pts(pts, cx, cy, a):
    c, s = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in pts]


def box_pts(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


# ---------------------------------------------------------------- props
DEFAULTS = {
    "flour_bag": dict(w=90, h=115, fill=1.0, label=True),
    "stool": dict(h=140, w=120),
    "bowl": dict(r=70, fill=0.0, batter=(246, 222, 150)),
    "egg": dict(r=20, state="whole"),            # whole | cracked | yolk
    "egg_carton": dict(n=3),
    "mixer": dict(on=0.0, speed=1.0),
    "oven": dict(w=330, h=330, door=0.0, glow=0.0, cake=0.0),
    "cake": dict(w=150, h=60, frost=0.0, candles=0, lit=0.0, tin=True),
    "clock": dict(r=55, hour=3.0, minute=0.0),
    "calendar": dict(w=150, h=190),
    "door": dict(w=200, h=430, open=0.0),
    "spoon": dict(len=90),
    "sugar": dict(w=60, h=80),
    "blob": dict(r=26, color=(255, 214, 60)),     # egg yolk / batter blob (can be held on a head)
    "gift": dict(w=90, h=80, color=(70, 170, 240), ribbon=(255, 214, 60)),
    "party_hat": dict(h=70, color=(255, 90, 140)),
    "bulb": dict(r=40, on=1.0),                    # idea light bulb over a head
    # garden (S-002)
    "fence": dict(x0=700, x1=1760, h=240, paint=0.0, color=(70, 140, 225), old=(168, 146, 116), wet=0.0, loose=0.0,
                  loose_i=8),                      # paint 0..1 left to right, plank by plank, bottom up
    "paint_can": dict(w=74, h=84, lid=1.0, color=(70, 140, 225)),
    "lid": dict(r=40, color=(170, 176, 186)),
    "brush": dict(size=1.0, wet=0.0, color=(70, 140, 225)),   # (x, y) = grip; bristles point down
    "roller": dict(wet=0.0, color=(70, 140, 225)),            # (x, y) = grip; drum ahead of the holder
    "hammer": dict(),
    "hose": dict(tx=470, ty=700, kink=0.0),        # (x, y) = nozzle; tap on the house wall at (tx, ty)
    "bench": dict(w=260, h=110, paint=0.0, color=(70, 140, 225), old=(176, 128, 86), wet=0.0, print=0.0),
    "flower_pot": dict(r=34, color=(255, 110, 150)),
    "sprinkler": dict(on=0.0),
    # living room (S-003)
    "flat_box": dict(w=300, h=70, open=0.0),       # the big flat-pack box lying on the floor
    "wardrobe": dict(w=300, h=440, stage=0.0, doors=0.0, upside=0.0, color=(214, 170, 120)),
    "panel": dict(w=300, h=40, color=(214, 170, 120)),   # a loose board
    "drill": dict(on=0.0),
    "clothes": dict(n=6.0),                         # a pile of clothes (n = how many)
    "sofa": dict(w=420, h=200, color=(110, 150, 200)),
    "lamp": dict(on=1.0),
    "screw": dict(r=8),
    "hanger": dict(),
    # barber shop (S-004)
    "barber_chair": dict(lift=0.0, spin=0.0),       # lift 0..1 raises the seat; spin turns it (cos squash)
    "barber_pole": dict(h=260),
    "clippers": dict(on=0.0),
    "scissors": dict(snip=0.0),
    "spray": dict(),
    "cape": dict(color=(70, 130, 220)),             # draped from (x, y) = the neck of a seated customer
    "camera": dict(flash=0.0),                     # photographer's camera on a tripod
    "hand_mirror": dict(),
    # supermarket (S-005)
    "trolley": dict(n=0.0, flip=1, wob=0.0, items=""),   # items "bread,apple" (or n = how many of the default list); flip -1 = handle right
    "grocery": dict(kind="milk", s=1.0),            # one item: milk | bread | apple | cheese | eggs | can
    "can_tower": dict(rows=5, fall=0.0, spread=520), # pyramid of tins; fall 0..1 tumbles them across the floor
    "wet_sign": dict(tip=0.0),                      # yellow wet-floor sign (pictogram only); tip 0..1 knocks it over
    "checkout": dict(w=380, belt=0.0, ching=0.0),   # counter (draw in front of the cashier, z 1); belt moves, ching pops the till
    "shop_clock": dict(hour=7.0, minute=50.0),      # big wall clock above the aisles
    # snowy street (S-006)
    "snowman": dict(s=1.0, balls=3.0, nose=1.0, hat=1.0, arms=1.0, eyes=1.0, scarf=(220, 60, 60), hat_color=(40, 40, 48),
                    hold=0.0, tilt=0.0, smile=1.0, scarf_on=1.0),  # balls 0..3 stacked; hold 0..1 swings the right arm out sideways
    "snowball": dict(r=30.0, roll=0.0),             # (x, y) = bottom centre; roll turns the texture
    "carrot": dict(len=60),
    "sledge": dict(color=(200, 60, 50)),
    "medal": dict(r=34),                             # a gold medal on a ribbon (held by its ribbon top)
    "cocoa": dict(steam=1.0),
    # park picnic (S-007)
    "blanket": dict(w=300, color=(220, 70, 70), lift=0.0, wave=0.0),   # lift 0 = flat on the grass, 1 = flying sheet
    "basket": dict(lid=0.0),
    "deckchair": dict(fold=0.0, color=(60, 150, 220), flip=0.0),   # fold 0 = open chair, 1 = snapped shut flat
    "kite": dict(color=(250, 200, 50), hx=0.0, hy=0.0, slack=0.0, rel=0.0),   # string from the kite (x, y) to (hx, hy)
    "umbrella": dict(open=1.0, color=(230, 80, 120)),  # (x, y) = the handle's bottom
    "jam_jar": dict(lid=1.0),
    "rain_cloud": dict(w=260, rain=1.0, dark=1.0),     # (x, y) = the cloud centre; rain falls to the floor
    "sandwich": dict(),
    # laundromat (S-008)
    "washer": dict(door=0.0, spin=0.0, load=(240, 178, 52), full=0.0, foam=0.0, face=0.0, lamp=0.0),
    "jumper": dict(s=1.0, color=(240, 178, 52), stripe=(250, 236, 200), stain=0.0),
    "foam": dict(r=60.0),                            # a wobbling mountain of suds, (x, y) = bottom centre
    "detergent": dict(pour=0.0),                     # pour 0..1 tips the box and runs a stream of powder
    "sock": dict(color=(220, 60, 60)),
    "teddy": dict(wear=0.0),                         # a toy bear; wear 1 = in the tiny mustard jumper
    "stain": dict(r=26),
    # street + bus stop (S-009)
    "bus": dict(color=(240, 190, 50), door=0.0, sign="rocket", length=900),  # drawn in FRONT of the cast (z 1): windows
                                                                               # are open frames, so riders show through
    "bus_stop": dict(),
    "puddle": dict(r=90, splash=0.0),
    "brolly": dict(flip=0.0, color=(60, 110, 220)),  # umbrella that the wind turns inside out (flip 0..1)
    # gym (S-010)
    "treadmill": dict(belt=0.0, speed=0.0),          # belt = distance travelled (tween it), speed 0..1 lights the screen bars
    "barbell": dict(plates=1.0, w=360, bend=0.0),    # (x, y) = the middle of the bar; plates per side
    "gym_bench": dict(),
    "dumbbell": dict(),
    "plate": dict(r=40),
    # beach (S-011)
    "sandcastle": dict(stage=0.0, flag=0.0, scoop=0.0, flat=0.0),   # stage 0..3 towers; scoop 1 = an ice-cream dome on top
    "bucket": dict(color=(240, 90, 90), tip=0.0),
    "spade": dict(),
    "ice_cream": dict(scoops=3.0),
    "sun_cream": dict(squirt=0.0),                  # squirt 0..1 shoots a white jet from the nozzle (toward face direction)
    "wave": dict(h=0.0, w=700),                     # (x, y): front foot of the wave on the sand; h 0..1 = how tall
    "towel": dict(color=(80, 160, 230)),
    # baby sitting (S-012)
    "baby_bottle": dict(squirt=0.0, milk=0.8),       # squirt 0..1: a milk jet from the teat, towards face (flip -1 = back at the holder)
    "blocks": dict(n=6.0, fall=0.0),                 # a tower of n toy blocks; fall 0..1 = tumbling down and scattering to the right
    "rattle": dict(),
}


def draw_prop(v, kind, p, t):
    p = {k: tuple(x) if isinstance(x, list) else x for k, x in p.items()}   # JSON colours arrive as lists
    globals()["draw_" + kind](v, p, t)


def draw_flour_bag(v, p, t):
    x, y, w, h = p["x"], p["y"], p["w"] * p.get("scale", 1), p["h"] * p.get("scale", 1)
    sag = 1.0 - 0.35 * (1 - p["fill"])
    pts = [(x - w / 2, y), (x + w / 2, y), (x + w * 0.46, y - h * sag), (x + w * 0.2, y - h * sag - 12),
           (x - w * 0.2, y - h * sag - 8), (x - w * 0.46, y - h * sag)]
    pts = rot_pts(pts, x, y - h / 2, p.get("rot", 0))
    v.poly(pts, (240, 232, 214))
    if p.get("label", True):
        lab = rot_pts(box_pts(x - w * 0.34, y - h * sag * 0.72, x + w * 0.34, y - h * sag * 0.3), x, y - h / 2, p.get("rot", 0))
        v.poly(lab, (230, 90, 60), ow=2)
        # a wheat-ear icon instead of a word (no language needed)
        cx, cy = x, y - h * sag * 0.51
        for i in range(3):
            q = rot_pts([(cx - 6 + i * 6, cy - 12), (cx - 6 + i * 6, cy + 12)], x, y - h / 2, p.get("rot", 0))
            v.line(q, 3, (255, 236, 160))


def draw_stool(v, p, t):
    x, y, h, w = p["x"], p["y"], p["h"], p["w"]
    a = p.get("rot", 0)
    piv = (x + (w / 2 if a > 0 else -w / 2), y)  # tips over one leg
    for lx in (-0.38, 0.38):
        v.poly(rot_pts([(x + lx * w - 8, y), (x + lx * w + 8, y), (x + lx * w * 0.8 + 8, y - h), (x + lx * w * 0.8 - 8, y - h)],
                       *piv, a), (176, 112, 64))
    v.poly(rot_pts(box_pts(x - w * 0.36, y - h * 0.45, x + w * 0.36, y - h * 0.38), *piv, a), (150, 92, 52), ow=2)
    v.poly(rot_pts(box_pts(x - w / 2, y - h - 16, x + w / 2, y - h), *piv, a), (206, 140, 84))


def draw_bowl(v, p, t):
    x, y, r = p["x"], p["y"], p["r"]
    if p["fill"] > 0:
        v.ell(x, y - r * 0.62, r * 0.92, r * 0.18, p["batter"], ow=2)
    v.poly([(x - r, y - r * 0.62)] + [(x + r * math.cos(a), y - r * 0.62 + r * 0.62 * math.sin(a))
                                      for a in [i * math.pi / 16 for i in range(17)]], (120, 190, 230))
    v.line([(x - r, y - r * 0.62), (x + r, y - r * 0.62)], 4, OUT)
    v.line([(x - r * 0.6, y - r * 0.32), (x - r * 0.2, y - r * 0.12)], 5, (200, 236, 255))


def draw_egg(v, p, t):
    x, y, r = p["x"], p["y"], p["r"]
    st = p["state"]
    if st == "whole":
        pts = [(x + r * 0.78 * math.sin(a), y - r - r * (1.0 if math.cos(a) > 0 else 0.82) * math.cos(a))
               for a in [i * math.tau / 30 for i in range(30)]]
        v.poly(rot_pts(pts, x, y - r, p.get("rot", 0)), (252, 246, 236), ow=2.5)
    elif st == "cracked":
        for sx in (-1, 1):
            v.poly([(x + sx * 4, y - r), (x + sx * r * 0.9, y - r * 0.6), (x + sx * r * 0.7, y - r * 1.5),
                    (x + sx * 6, y - r * 1.6)], (252, 246, 236), ow=2.5)
    else:  # yolk splat
        v.ell(x, y - 6, r * 1.3, r * 0.5, (250, 250, 240), ow=2)
        v.ell(x, y - 9, r * 0.55, r * 0.35, (255, 196, 40), ow=2)


def draw_egg_carton(v, p, t):
    x, y = p["x"], p["y"]
    v.poly([(x - 75, y), (x + 75, y), (x + 82, y - 30), (x - 82, y - 30)], (200, 170, 130))
    for i in range(int(p["n"])):
        ex = x - 50 + i * 50
        v.ell(ex, y - 40, 16, 20, (252, 246, 236), ow=2.5)
    v.poly([(x - 82, y - 30), (x + 82, y - 30), (x + 75, y - 16), (x - 75, y - 16)], (214, 186, 146), ow=2)


def draw_mixer(v, p, t):
    x, y = p["x"], p["y"]   # y = bottom of the beaters
    a = p.get("rot", 0)
    sh = (math.sin(t * 60) * 4 * p["on"] * p["speed"], math.cos(t * 47) * 3 * p["on"] * p["speed"])
    x, y = x + sh[0], y + sh[1]
    for bx in (-12, 12):  # beaters, blur when spinning
        col = (180, 186, 196) if p["on"] < 0.5 else (200, 206, 214)
        v.line(rot_pts([(x + bx, y), (x + bx, y - 60)], x, y - 80, a), 5, OUT)
        v.ell(*rot_pts([(x + bx, y - 10)], x, y - 80, a)[0], 9 if p["on"] < 0.5 else 14, 12, col, ow=2)
    body = [(x - 45, y - 60), (x + 50, y - 60), (x + 60, y - 110), (x + 20, y - 128), (x - 55, y - 120)]
    v.poly(rot_pts(body, x, y - 80, a), (240, 90, 80))
    v.poly(rot_pts([(x - 30, y - 120), (x + 25, y - 126), (x + 15, y - 160), (x - 40, y - 150)], x, y - 80, a), (230, 230, 236))
    btn = rot_pts([(x + 30, y - 100)], x, y - 80, a)[0]
    v.ell(*btn, 9, 9, (90, 230, 120) if p["on"] > 0.5 else (60, 60, 70), ow=2)


def draw_oven(v, p, t):
    x, y, w, h = p["x"], p["y"], p["w"], p["h"]
    v.rect(x - w / 2, y - h, x + w / 2, y, (226, 228, 234), r=10)
    v.rect(x - w / 2, y - h, x + w / 2, y - h + 60, (196, 200, 210), r=8)
    for i in range(3):  # dials
        v.ell(x - w * 0.3 + i * w * 0.3, y - h + 30, 16, 16, (60, 64, 76), ow=2)
    ang = p.get("dial", 0.0)
    cx, cy = x + w * 0.3, y - h + 30
    v.line([(cx, cy), (cx + 14 * math.sin(ang), cy - 14 * math.cos(ang))], 4, (240, 240, 240))
    # inside (visible when the door opens) + cake growing
    ix0, iy0, ix1, iy1 = x - w * 0.42, y - h + 80, x + w * 0.42, y - 30
    glow = p["glow"]
    inside = tuple(int(40 + (255 - 40) * glow * k) for k in (1.0, 0.55, 0.2))
    v.rect(ix0, iy0, ix1, iy1, inside, r=6)
    if p["cake"] > 0:
        ch = 20 + 90 * min(1, p["cake"])
        v.rect(x - 70, iy1 - 14 - ch, x + 70, iy1 - 14, (214, 150, 80), r=12)
        v.rect(x - 80, iy1 - 24, x + 80, iy1 - 10, (120, 120, 130), ow=2)
    op = p["door"]  # door hinges at the bottom and falls open towards the viewer
    dh = (h - 90) * math.cos(op * math.pi / 2)
    top = y - 20 - dh
    v.rect(x - w / 2 + 10, top, x + w / 2 - 10, y - 20, (206, 210, 218), r=8)
    if op < 0.6:
        v.rect(x - w * 0.32, top + dh * 0.25, x + w * 0.32, top + dh * 0.75, tuple(int(c * (0.6 + 0.4 * glow)) for c in inside), r=6)
        v.rect(x - w * 0.3, top + 12, x + w * 0.3, top + 24, (150, 154, 164), r=6)


def draw_cake(v, p, t):
    x, y, w, h = p["x"], p["y"], p["w"] * p.get("sx", 1), p["h"] * p.get("sy", 1)
    if p.get("tin", True) and h < 80:
        v.rect(x - w / 2 - 8, y - 18, x + w / 2 + 8, y, (130, 130, 140))
    v.rect(x - w / 2, y - h, x + w / 2, y - (16 if p.get("tin", True) and h < 80 else 0), (214, 150, 80), r=min(20, w / 6))
    fr = p["frost"]
    if fr > 0:  # frosting top with drips + sprinkles
        v.rect(x - w / 2 - 4, y - h - 10, x + w / 2 + 4, y - h + h * 0.12 * fr + 10, (255, 236, 244), r=14)
        rng = random.Random(4)
        for i in range(int(8 * fr) + 2):
            dx = -w / 2 + (i + 0.5) * w / (int(8 * fr) + 2)
            v.ell(x + dx, y - h + h * 0.12 * fr + 12, 12, 16 + rng.uniform(0, 20) * fr, (255, 236, 244), ow=0)
        if fr > 0.6:
            for i in range(int(30 * w / 400)):
                sx_, sy_ = x + rng.uniform(-w / 2.3, w / 2.3), y - h + rng.uniform(-6, h * 0.1)
                v.rect(sx_, sy_, sx_ + 10, sy_ + 4, rng.choice([(255, 90, 120), (90, 200, 255), (255, 214, 60), (120, 220, 120)]),
                       ow=0)
        # layer stripe
        if h > 200:
            for k in (0.4, 0.7):
                v.rect(x - w / 2, y - h * k - 8, x + w / 2, y - h * k + 8, (255, 214, 226), ow=0)
    n = int(p["candles"])
    for i in range(n):
        cx = x - w * 0.35 + (i + 0.5) * w * 0.7 / max(n, 1)
        top = y - h - 10
        v.rect(cx - 6, top - 60, cx + 6, top, [(90, 200, 255), (255, 214, 60), (255, 90, 140), (120, 220, 120)][i % 4], ow=2)
        if p["lit"] > 0.05:
            fl = 1 + 0.15 * math.sin(t * 23 + i)
            v.ell(cx, top - 78, 9 * fl * p["lit"], 18 * fl * p["lit"], (255, 196, 40), ow=0)
            v.ell(cx, top - 74, 4 * p["lit"], 9 * p["lit"], (255, 250, 220), ow=0)


def draw_clock(v, p, t):
    x, y, r = p["x"], p["y"], p["r"]   # centre
    v.ell(x, y, r, r, (250, 248, 240), ow=4)
    for i in range(12):
        a = i * math.tau / 12
        v.line([(x + r * 0.78 * math.sin(a), y - r * 0.78 * math.cos(a)), (x + r * 0.9 * math.sin(a), y - r * 0.9 * math.cos(a))],
               3, OUT)
    hr, mn = p["hour"], p["minute"]
    ah, am = (hr % 12 + mn / 60) * math.tau / 12, mn * math.tau / 60
    v.line([(x, y), (x + r * 0.5 * math.sin(ah), y - r * 0.5 * math.cos(ah))], 6, OUT)
    v.line([(x, y), (x + r * 0.75 * math.sin(am), y - r * 0.75 * math.cos(am))], 4, OUT)
    v.ell(x, y, 5, 5, (220, 60, 60), ow=0)


def draw_calendar(v, p, t):
    x, y, w, h = p["x"], p["y"], p["w"], p["h"]   # top centre (hangs on a nail)
    v.rect(x - w / 2, y, x + w / 2, y + h, (252, 250, 246), r=6)
    v.rect(x - w / 2, y, x + w / 2, y + 36, (220, 70, 70), r=6)
    for r_ in range(4):
        for c in range(5):
            gx, gy = x - w / 2 + 16 + c * (w - 32) / 4.5, y + 56 + r_ * 32
            v.rect(gx, gy, gx + 14, gy + 14, (220, 220, 226), ow=0)
    cx, cy = x + 20, y + 56 + 2 * 32 + 7  # the circled day with a tiny cake
    v.ell(cx, cy, 24, 22, None, ow=4)
    v.d.ellipse([*v.p(cx - 24, cy - 22), *v.p(cx + 24, cy + 22)], outline=(220, 40, 40), width=v.w(4))


def draw_door(v, p, t):
    x, y, w, h = p["x"], p["y"], p["w"], p["h"]
    v.rect(x - w / 2 - 14, y - h - 14, x + w / 2 + 14, y, (120, 80, 50))
    v.rect(x - w / 2, y - h, x + w / 2, y, (40, 40, 52), ow=0)   # dark opening behind
    op = p["open"]
    dw = w * math.cos(op * math.pi / 2 * 0.9)
    v.rect(x - w / 2, y - h, x - w / 2 + dw, y, (176, 110, 64))
    if dw > 30:
        v.rect(x - w / 2 + dw * 0.15, y - h * 0.9, x - w / 2 + dw * 0.85, y - h * 0.55, (196, 128, 76), ow=2)
        v.rect(x - w / 2 + dw * 0.15, y - h * 0.45, x - w / 2 + dw * 0.85, y - h * 0.1, (196, 128, 76), ow=2)
        v.ell(x - w / 2 + dw * 0.85, y - h * 0.5, 10, 10, (240, 200, 80), ow=2)


def draw_spoon(v, p, t):
    x, y, L = p["x"], p["y"], p["len"]   # handle end at (x, y)
    a = p.get("rot", -0.3)
    tip = (x + L * math.sin(a), y + L * math.cos(a))
    v.line([(x, y), tip], 7, (190, 196, 206))
    v.ell(tip[0], tip[1], 12, 16, (200, 206, 216), ow=2)


def draw_sugar(v, p, t):
    x, y, w, h = p["x"], p["y"], p["w"], p["h"]
    v.rect(x - w / 2, y - h, x + w / 2, y, (250, 250, 252), r=10)
    v.rect(x - w / 2 - 4, y - h - 14, x + w / 2 + 4, y - h + 4, (90, 160, 230), r=6)
    for i in range(3):
        v.rect(x - 12 + i * 9, y - h * 0.55, x - 6 + i * 9, y - h * 0.55 + 6, (220, 220, 230), ow=0)


def draw_blob(v, p, t):
    x, y, r = p["x"], p["y"], p["r"]
    v.ell(x, y - r * 0.4, r * 1.2, r * 0.6, p["color"], ow=2)
    for i in range(3):
        v.ell(x - r * 0.8 + i * r * 0.8, y + r * 0.1 + (i % 2) * r * 0.3, r * 0.2, r * 0.35, p["color"], ow=0)


def draw_gift(v, p, t):
    x, y, w, h = p["x"], p["y"], p["w"], p["h"]
    v.rect(x - w / 2, y - h, x + w / 2, y, p["color"])
    v.rect(x - 9, y - h, x + 9, y, p["ribbon"], ow=0)
    v.ell(x - 18, y - h - 10, 18, 12, p["ribbon"], ow=2)
    v.ell(x + 18, y - h - 10, 18, 12, p["ribbon"], ow=2)


def draw_party_hat(v, p, t):
    x, y, h = p["x"], p["y"], p["h"]
    a = p.get("rot", 0)
    pts = rot_pts([(x - h * 0.36, y), (x + h * 0.36, y), (x, y - h)], x, y, a)
    v.poly(pts, p["color"])
    v.ell(*rot_pts([(x, y - h)], x, y, a)[0], 9, 9, (255, 236, 120), ow=2)


def draw_bulb(v, p, t):
    x, y, r = p["x"], p["y"], p["r"]
    if p["on"] > 0.5:
        for i in range(8):
            a = i * math.tau / 8 + 0.2
            v.line([(x + r * 1.3 * math.cos(a), y + r * 1.3 * math.sin(a)), (x + r * 1.7 * math.cos(a), y + r * 1.7 * math.sin(a))],
                   5, (255, 220, 60))
    v.ell(x, y, r, r, (255, 236, 120) if p["on"] > 0.5 else (230, 230, 230), ow=3)
    v.rect(x - r * 0.45, y + r * 0.8, x + r * 0.45, y + r * 1.3, (160, 160, 170))


# ---------------------------------------------------------------- sets
# ---------------------------------------------------------------- garden props (S-002)
def _mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def draw_fence(v, p, t):
    x0, x1, y, h = p["x0"], p["x1"], p.get("y", FLOOR), p["h"]
    pw, gap = 50, 12
    n = int((x1 - x0) // (pw + gap))
    paint, old, col = p["paint"], tuple(p["old"]), tuple(p["color"])
    rail = _mix(_mix(old, (0, 0, 0), 0.15), col, min(1, paint * 1.1))
    for ry in (0.28, 0.74):
        v.rect(x0 - 10, y - h * ry - 12, x1, y - h * ry + 12, rail)
    for i in range(n):
        px = x0 + i * (pw + gap) + pw / 2
        f = max(0.0, min(1.0, paint * n - i))
        a = p["loose"] if i == int(p["loose_i"]) else (0.08 if i == int(p["loose_i"]) and paint == 0 else 0.0)
        piv = (px, y - h + 24)
        shape = [(px - pw / 2, y), (px + pw / 2, y), (px + pw / 2, y - h), (px, y - h - 26), (px - pw / 2, y - h)]
        v.poly(rot_pts(shape, *piv, a), old)
        if f < 1:   # weathered: grain and cracks on the bare wood
            for gx in (-0.22, 0.12):
                v.line(rot_pts([(px + gx * pw, y - 20), (px + gx * pw + 4, y - h * 0.8)], *piv, a), 2, _mix(old, (0, 0, 0), 0.25))
        if f > 0:
            top = y - f * (h + 26)
            pts = [(px - pw / 2, y), (px + pw / 2, y), (px + pw / 2, max(top, y - h))]
            pts += [(px, top)] if top < y - h else [(px - pw / 2, max(top, y - h))]
            if top < y - h:
                pts = [(px - pw / 2, y), (px + pw / 2, y), (px + pw / 2, y - h), (px, top), (px - pw / 2, y - h)]
            else:
                pts = [(px - pw / 2, y), (px + pw / 2, y), (px + pw / 2, top), (px - pw / 2, top)]
            v.poly(rot_pts(pts, *piv, a), col)
            if p["wet"] > 0.05:
                v.line(rot_pts([(px - pw * 0.25, y - 18), (px - pw * 0.25, max(top, y - h) + 16)], *piv, a), 5,
                       (255, 255, 255, int(150 * p["wet"])))
        for ry in (0.28, 0.74):
            v.ell(*rot_pts([(px, y - h * ry)], *piv, a)[0], 4, 4, (90, 90, 100), ow=0)


def draw_paint_can(v, p, t):
    x, y, w, h = p["x"], p["y"], p["w"], p["h"]
    col = tuple(p["color"])
    v.rect(x - w / 2, y - h, x + w / 2, y, (196, 200, 210), r=6)
    v.rect(x - w / 2, y - h * 0.72, x + w / 2, y - h * 0.3, col, ow=2)
    v.poly([(x, y - h * 0.66), (x + 12, y - h * 0.46), (x, y - h * 0.38), (x - 12, y - h * 0.46)], (255, 255, 255), ow=0)
    v.ell(x, y - h, w / 2, w * 0.16, col if p["lid"] < 0.5 else (170, 176, 186))
    v.line([(x - w / 2 + 4, y - h + 6), (x - w / 2 + 4, y - h * 0.75)], 6, col)   # a drip down the side
    v.line([(x - w / 2, y - h + 4), (x - w * 0.1, y - h - 40), (x + w * 0.1, y - h - 40), (x + w / 2, y - h + 4)], 3, OUT)


def draw_lid(v, p, t):
    x, y, r = p["x"], p["y"], p["r"]
    ry = max(5, r * 0.32 * abs(math.cos(p.get("rot", 0) * 2)) + r * 0.08)
    v.ell(x, y - ry, r, ry, tuple(p["color"]))


def draw_brush(v, p, t):
    x, y, s = p["x"], p["y"], p["size"]
    a = p.get("rot", 0)
    hl = rot_pts([(x - 6 * s, y - 40 * s), (x + 6 * s, y - 40 * s), (x + 6 * s, y + 20 * s), (x - 6 * s, y + 20 * s)], x, y, a)
    v.poly(hl, (196, 120, 60), ow=2)
    v.poly(rot_pts(box_pts(x - 14 * s, y + 20 * s, x + 14 * s, y + 34 * s), x, y, a), (190, 196, 206), ow=2)
    br = _mix((230, 200, 140), tuple(p["color"]), p["wet"])
    v.poly(rot_pts([(x - 15 * s, y + 34 * s), (x + 15 * s, y + 34 * s), (x + 11 * s, y + 66 * s), (x - 11 * s, y + 66 * s)], x, y, a), br, ow=2)


def draw_roller(v, p, t):
    x, y = p["x"], p["y"]
    f = p.get("face", 1)
    dx, dy = x + f * 110, y - 70
    v.rect(x - 10, y - 10, x + 10, y + 40, (220, 70, 60), r=6, ow=2)
    v.line([(x, y), (x + f * 80, y - 20), (dx, dy + 55)], 7, (120, 124, 134))
    v.line([(dx, dy + 55), (dx, dy)], 7, (120, 124, 134))
    v.rect(dx - 20, dy - 60, dx + 20, dy + 60, _mix((240, 236, 226), tuple(p["color"]), p["wet"]), r=14)


def draw_hammer(v, p, t):
    x, y = p["x"], p["y"]
    a = p.get("rot", 0)
    v.poly(rot_pts(box_pts(x - 6, y - 70, x + 6, y + 20), x, y, a), (196, 130, 70), ow=2)
    v.poly(rot_pts(box_pts(x - 30, y - 92, x + 26, y - 66), x, y, a), (120, 124, 134))


def draw_hose(v, p, t):
    tx, ty, x, y = p["tx"], p["ty"], p["x"], p["y"]
    g, gd = (70, 170, 90), (40, 120, 60)
    v.rect(tx - 14, ty - 18, tx + 14, ty + 14, (190, 196, 206), r=4)                   # tap
    v.rect(tx - 26, ty - 34, tx + 26, ty - 24, (220, 70, 60), r=4, ow=2)
    cx = tx + 90
    v.line([(tx, ty + 14), (tx, FLOOR - 12), (cx - 40, FLOOR - 10)], 14, gd)
    for i in range(3):
        v.ell(cx, FLOOR - 14 - i * 6, 60 - i * 6, 16, None if False else g, ow=2)
    # hose from the coil to the nozzle, sagging onto the grass
    mx = (cx + x) / 2
    pts = []
    for i in range(21):
        k = i / 20
        bx = (1 - k) ** 2 * (cx + 40) + 2 * (1 - k) * k * mx + k * k * x
        by = (1 - k) ** 2 * (FLOOR - 12) + 2 * (1 - k) * k * (FLOOR + 10) + k * k * y
        pts.append((bx, min(by, FLOOR - 8) if k < 0.85 else by))
    v.line(pts, 14, gd)
    v.line(pts, 8, g)
    if p["kink"] > 0.5:
        kx, ky = pts[8]
        v.ell(kx, ky - 22, 22, 22, None, ow=0)
        v.d.ellipse([*v.p(kx - 22, ky - 44), *v.p(kx + 22, ky)], outline=gd, width=v.w(12))
    f = p.get("face", 1) * p.get("flip", 1)   # flip -1 = nozzle turned back at the holder (look-into-the-hose gag)
    v.poly(rot_pts(box_pts(x - 8, y - 9, x + 34, y + 9), x, y, 0 if f > 0 else math.pi), (240, 200, 60))


def draw_bench(v, p, t):
    x, y, w, h = p["x"], p["y"], p["w"], p["h"]
    c = _mix(tuple(p["old"]), tuple(p["color"]), p["paint"])
    for lx in (-0.4, 0.4):
        v.rect(x + lx * w - 9, y - h * 0.62, x + lx * w + 9, y, _mix(c, (0, 0, 0), 0.2))
    v.rect(x - w / 2, y - h * 0.66, x + w / 2, y - h * 0.56, c)                       # seat
    v.rect(x - w / 2, y - h, x + w / 2, y - h * 0.9, c)                                # back rest
    v.rect(x - w / 2 + 10, y - h * 0.9, x - w / 2 + 22, y - h * 0.66, c, ow=2)
    v.rect(x + w / 2 - 22, y - h * 0.9, x + w / 2 - 10, y - h * 0.66, c, ow=2)
    if p["print"] > 0.5:   # a bare patch where someone sat on wet paint
        v.rect(x - 50, y - h * 0.66, x + 50, y - h * 0.56, tuple(p["old"]), ow=0)
    if p["wet"] > 0.05:
        v.line([(x - w / 2 + 20, y - h * 0.64), (x + w / 2 - 20, y - h * 0.64)], 3, (255, 255, 255, int(170 * p["wet"])))


def draw_flower_pot(v, p, t):
    x, y, r = p["x"], p["y"], p["r"]
    a = p.get("rot", 0)
    piv = (x + (r if a > 0 else -r), y)
    for i, dx in enumerate((-0.5, 0, 0.5)):
        stem = rot_pts([(x + dx * r, y - r * 1.4), (x + dx * r * 1.3, y - r * 2.6)], *piv, a)
        v.line(stem, 4, (60, 150, 70))
        fx, fy = stem[1]
        for j in range(5):
            aa = j / 5 * math.tau
            v.ell(fx + math.cos(aa) * 10, fy + math.sin(aa) * 10, 9, 9, tuple(p["color"]), ow=1.5)
        v.ell(fx, fy, 7, 7, (255, 220, 80), ow=1.5)
    v.poly(rot_pts([(x - r, y - r * 1.5), (x + r, y - r * 1.5), (x + r * 0.7, y), (x - r * 0.7, y)], *piv, a), (206, 110, 70))


def draw_sprinkler(v, p, t):
    x, y = p["x"], p["y"]
    v.ell(x, y - 8, 30, 10, (90, 170, 90))
    v.rect(x - 5, y - 40, x + 5, y - 8, (190, 196, 206), ow=2)
    if p["on"] > 0.05:   # three jets fanning left and right, plenty of drops so it reads at phone size
        for j, base in enumerate((-0.9, 0.0, 0.9)):
            sweep = base + math.sin(t * 2.2 + j) * 0.35
            rng = random.Random(int(t * 30) + j * 101)
            for i in range(45):
                k = (i / 45 + t * 1.4 + j * 0.33) % 1
                a = -math.pi / 2 + sweep + rng.uniform(-0.08, 0.08)
                sp = 820 * p["on"]
                px = x + math.cos(a) * sp * k
                py = y - 40 + math.sin(a) * sp * 1.7 * k + 1100 * k * k
                r = 8 + 5 * k
                v.d.ellipse([*v.p(px - r, py - r), *v.p(px + r, py + r)], fill=(140, 200, 255, int(235 * (1 - k * 0.5))))


# ---------------------------------------------------------------- living room props (S-003)
def draw_flat_box(v, p, t):
    x, y, w, h = p["x"], p["y"], p["w"], p["h"]
    a = p.get("rot", 0)
    v.poly(rot_pts(box_pts(x - w / 2, y - h, x + w / 2, y), x, y - h / 2, a), (206, 160, 104))
    v.poly(rot_pts(box_pts(x - w * 0.3, y - h * 0.7, x - w * 0.05, y - h * 0.3), x, y - h / 2, a), (250, 250, 246), ow=2)
    for i in range(3):   # a wardrobe pictogram on the box
        v.line(rot_pts([(x - w * 0.27 + i * 18, y - h * 0.65), (x - w * 0.27 + i * 18, y - h * 0.35)], x, y - h / 2, a), 3, OUT)
    if p["open"] > 0.5:
        v.poly(rot_pts([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 - 20, y - h - 50), (x - w / 2 + 20, y - h - 50)], x, y - h / 2, a), (226, 180, 124))


def draw_panel(v, p, t):
    x, y, w, h = p["x"], p["y"], p["w"], p["h"]
    v.poly(rot_pts(box_pts(x - w / 2, y - h, x + w / 2, y), x, y - h / 2, p.get("rot", 0)), tuple(p["color"]))


def draw_wardrobe(v, p, t):
    """stage 0 hidden, 1 sides up, 2 + top and back, 3 + shelves, doors 0..1 shut, upside 1 = built upside down."""
    x, y, w, h = p["x"], p["y"], p["w"], p["h"]
    st, c = p["stage"], tuple(p["color"])
    if st < 0.5:
        return
    a = p.get("rot", 0) + (math.pi if p["upside"] > 0.5 else 0)
    cx, cy = x, y - h / 2
    R = lambda pts: rot_pts(pts, cx, cy, a)
    dark = _mix(c, (0, 0, 0), 0.25)
    if st >= 2:
        v.poly(R(box_pts(x - w / 2, y - h, x + w / 2, y)), _mix(c, (0, 0, 0), 0.4))      # back
        v.poly(R(box_pts(x - w / 2 - 10, y - h - 24, x + w / 2 + 10, y - h)), c)           # top with a crown
        v.poly(R(box_pts(x - w / 2 - 6, y - 22, x + w / 2 + 6, y)), dark)                  # plinth
        v.line(R([(x - w / 2 + 30, y - h * 0.82), (x + w / 2 - 30, y - h * 0.82)]), 6, (190, 196, 206))  # rail
    if st >= 3:
        v.poly(R(box_pts(x - w / 2 + 14, y - h * 0.32, x + w / 2 - 14, y - h * 0.29)), c, ow=2)
    for sx in (-1, 1):
        v.poly(R(box_pts(x + sx * w / 2 - 14, y - h, x + sx * w / 2 + 14, y)), c)
    d = p["doors"]
    if d > 0.02 and st >= 2:
        dw = (w / 2 - 14) * d
        v.poly(R(box_pts(x - w / 2 + 14, y - h + 6, x - w / 2 + 14 + dw, y - 26)), _mix(c, (255, 255, 255), 0.1))
        v.poly(R(box_pts(x + w / 2 - 14 - dw, y - h + 6, x + w / 2 - 14, y - 26)), _mix(c, (255, 255, 255), 0.1))
        if d > 0.9:
            for sx in (-1, 1):
                v.ell(*R([(x + sx * 16, y - h * 0.5)])[0], 7, 7, (240, 200, 80), ow=2)


def draw_drill(v, p, t):
    x, y = p["x"], p["y"]
    f = p.get("face", 1)
    a = p.get("rot", 0)
    v.poly(rot_pts([(x - 10, y), (x + 10, y), (x + 14, y - 60), (x - 8, y - 60)], x, y, a), (240, 120, 40))
    v.poly(rot_pts(box_pts(x - 16, y - 92, x + f * 70, y - 56), x, y, a), (240, 120, 40))
    tip = rot_pts([(x + f * 70, y - 74), (x + f * 110, y - 74)], x, y, a)
    v.line(tip, 6, (150, 154, 164))
    if p["on"] > 0.5:
        for i in range(3):
            k = (t * 12 + i / 3) % 1
            v.ell(tip[1][0] + f * 10, tip[1][1], 6 + 10 * k, 6 + 10 * k, None, ow=0)
            v.d.ellipse([*v.p(tip[1][0] - 14 - 8 * k, tip[1][1] - 14 - 8 * k), *v.p(tip[1][0] + 14 + 8 * k, tip[1][1] + 14 + 8 * k)],
                        outline=(255, 255, 255, int(200 * (1 - k))), width=v.w(3))


def draw_clothes(v, p, t):
    x, y, n = p["x"], p["y"], int(round(p["n"]))
    cols = [(220, 80, 80), (80, 150, 220), (240, 200, 70), (120, 190, 110), (190, 120, 210), (250, 250, 246), (90, 90, 110)]
    for i in range(n):
        w = 150 - i * 8
        yy = y - i * 22
        v.poly([(x - w / 2, yy), (x + w / 2, yy), (x + w / 2 - 12 + (i % 2) * 18, yy - 26), (x - w / 2 + 10, yy - 24)], cols[i % len(cols)], ow=2)
    if n:
        v.poly([(x - 20, y - n * 22 - 2), (x + 24, y - n * 22 - 6), (x + 30, y - n * 22 - 30), (x - 18, y - n * 22 - 24)], (255, 80, 120), ow=2)


def draw_sofa(v, p, t):
    x, y, w, h = p["x"], p["y"], p["w"], p["h"]
    c = tuple(p["color"])
    v.rect(x - w / 2, y - h, x + w / 2, y - h * 0.45, c, r=30)
    v.rect(x - w / 2 - 20, y - h * 0.6, x + w / 2 + 20, y - h * 0.12, _mix(c, (255, 255, 255), 0.12), r=24)
    for sx in (-1, 1):
        v.rect(x + sx * (w / 2 + 6) - 34, y - h * 0.75, x + sx * (w / 2 + 6) + 34, y - h * 0.12, _mix(c, (0, 0, 0), 0.1), r=24)
    for lx in (-0.42, 0.42):
        v.rect(x + lx * w - 10, y - h * 0.12, x + lx * w + 10, y, (120, 80, 50), ow=2)
    v.line([(x, y - h * 0.58), (x, y - h * 0.15)], 3, _mix(c, (0, 0, 0), 0.25))


def draw_lamp(v, p, t):
    x, y = p["x"], p["y"]
    v.ell(x, y - 6, 50, 12, (90, 90, 110))
    v.line([(x, y - 10), (x, y - 330)], 8, (90, 90, 110))
    v.poly([(x - 80, y - 320), (x + 80, y - 320), (x + 50, y - 420), (x - 50, y - 420)], (255, 230, 170))
    if p["on"] > 0.5:
        v.d.polygon([v.p(x - 80, y - 320), v.p(x + 80, y - 320), v.p(x + 170, y - 40), v.p(x - 170, y - 40)], fill=(255, 240, 180, 40))


def draw_screw(v, p, t):
    x, y, r = p["x"], p["y"], p["r"]
    v.ell(x, y - r, r, r, (190, 196, 206), ow=2)
    v.line([(x - r * 0.6, y - r), (x + r * 0.6, y - r)], 2, OUT)


def draw_hanger(v, p, t):
    x, y = p["x"], p["y"]
    v.line([(x, y), (x, y - 14)], 3, (150, 154, 164))
    v.line([(x - 60, y + 30), (x, y), (x + 60, y + 30), (x - 60, y + 30)], 4, (150, 154, 164))


# ---------------------------------------------------------------- barber shop props (S-004)
def draw_barber_chair(v, p, t):
    x, y = p["x"], p["y"]
    lift = p["lift"] * 120
    sq = abs(math.cos(p["spin"])) * 0.7 + 0.3
    v.ell(x, y - 8, 90, 16, (60, 60, 70))
    v.rect(x - 14, y - 130 - lift, x + 14, y - 10, (190, 196, 206))
    seat_y = y - 150 - lift
    v.rect(x - 95 * sq, seat_y - 20, x + 95 * sq, seat_y + 22, (180, 40, 50), r=12)
    v.rect(x - 85 * sq, seat_y - 210, x + 85 * sq, seat_y - 16, (200, 50, 60), r=20)
    v.rect(x - 40 * sq, seat_y - 250, x + 40 * sq, seat_y - 206, (200, 50, 60), r=14)     # head rest
    for sx in (-1, 1):
        v.rect(x + sx * 95 * sq - 12, seat_y - 80, x + sx * 95 * sq + 12, seat_y - 10, (190, 196, 206), r=6)
    v.rect(x + 40, y - 60, x + 120, y - 48, (190, 196, 206), r=4)                         # foot pump


def draw_barber_pole(v, p, t):
    x, y, h = p["x"], p["y"], p["h"]
    v.rect(x - 34, y - h - 30, x + 34, y - h, (190, 196, 206), r=10)
    v.rect(x - 28, y - h, x + 28, y, (250, 250, 250))
    off = (t * 60) % 60
    for i in range(-1, int(h / 30) + 2):   # the turning stripes
        yy = y - i * 30 + off - 30
        y0, y1 = max(y - h, yy - 40), min(y, yy)
        if y1 - y0 > 2:
            v.d.polygon([v.p(x - 28, min(y, max(y - h, yy))), v.p(x + 28, min(y, max(y - h, yy - 28))),
                         v.p(x + 28, min(y, max(y - h, yy - 40))), v.p(x - 28, min(y, max(y - h, yy - 12)))],
                        fill=(220, 50, 60) if i % 2 else (60, 110, 220))
    v.rect(x - 28, y - h, x + 28, y, None)
    v.rect(x - 34, y, x + 34, y + 20, (190, 196, 206), r=10)


def draw_clippers(v, p, t):
    x, y = p["x"], p["y"]
    jit = math.sin(t * 90) * 3 if p["on"] > 0.5 else 0
    a = p.get("rot", 0)
    v.poly(rot_pts(box_pts(x - 16 + jit, y - 80, x + 16 + jit, y + 10), x, y, a), (70, 70, 84))
    v.poly(rot_pts(box_pts(x - 20 + jit, y - 96, x + 20 + jit, y - 80), x, y, a), (190, 196, 206))
    if p["on"] > 0.5:
        for i in range(3):
            k = (t * 8 + i / 3) % 1
            v.line(rot_pts([(x - 40 - 20 * k, y - 100 - 10 * k), (x - 52 - 20 * k, y - 112 - 10 * k)], x, y, a), 3, OUT)


def draw_scissors(v, p, t):
    x, y = p["x"], p["y"]
    op = 0.35 * abs(math.sin(p["snip"] * math.pi * 2))
    for sgn in (-1, 1):
        a = sgn * op + p.get("rot", 0)
        blade = rot_pts([(x, y), (x + 8, y - 70), (x - 2, y - 72)], x, y, a)
        v.poly(blade, (200, 206, 216))
        ring = rot_pts([(x + sgn * 14, y + 18)], x, y, a)[0]
        v.ell(ring[0], ring[1], 12, 12, (230, 80, 120))


def draw_spray(v, p, t):
    x, y = p["x"], p["y"]
    v.rect(x - 18, y - 70, x + 18, y, (120, 200, 240), r=8)
    v.rect(x - 8, y - 92, x + 8, y - 70, (240, 240, 244), ow=2)
    v.rect(x - 4, y - 100, x + 26, y - 88, (240, 240, 244), ow=2)


def draw_cape(v, p, t):
    x, y = p["x"], p["y"]
    c = tuple(p["color"])
    sway = math.sin(t * 1.5) * 6
    v.poly([(x - 30, y), (x + 30, y), (x + 140 + sway, y + 230), (x - 140 + sway, y + 230)], c)
    for i in range(-2, 3):
        v.line([(x + i * 10, y + 10), (x + i * 50 + sway, y + 220)], 2, _mix(c, (0, 0, 0), 0.2))
    v.rect(x - 34, y - 8, x + 34, y + 8, (250, 250, 250), r=6)


def draw_camera(v, p, t):
    x, y = p["x"], p["y"]
    for dx in (-60, 0, 60):
        v.line([(x, y - 300), (x + dx, y)], 6, (60, 60, 70))
    v.rect(x - 60, y - 380, x + 60, y - 300, (50, 50, 60), r=10)
    v.ell(x + 0, y - 340, 30, 30, (120, 130, 150))
    v.ell(x + 0, y - 340, 16, 16, (30, 30, 40), ow=0)
    v.rect(x - 40, y - 400, x - 6, y - 380, (240, 240, 244))
    if p["flash"] > 0.05:
        v.ell(x - 23, y - 390, 60 * p["flash"], 60 * p["flash"], (255, 255, 230), ow=0)


def draw_hand_mirror(v, p, t):
    x, y = p["x"], p["y"]
    v.rect(x - 8, y - 10, x + 8, y + 60, (230, 80, 120), r=6)
    v.ell(x, y - 50, 44, 52, (230, 80, 120))
    v.ell(x, y - 50, 34, 42, (210, 236, 250), ow=2)
    v.line([(x - 14, y - 70), (x + 4, y - 30)], 5, (250, 255, 255))



# ---------------------------------------------------------------- supermarket props (S-005)
def _grocery(v, kind, x, y, s=1.0):
    """One item, bottom centre at (x, y)."""
    if kind == "milk":
        v.rect(x - 22 * s, y - 70 * s, x + 22 * s, y, (250, 250, 250))
        v.poly([(x - 22 * s, y - 70 * s), (x + 22 * s, y - 70 * s), (x, y - 92 * s)], (90, 160, 230))
        v.rect(x - 22 * s, y - 46 * s, x + 22 * s, y - 30 * s, (90, 160, 230), ow=0)
    elif kind == "bread":
        v.rect(x - 46 * s, y - 40 * s, x + 46 * s, y, (214, 150, 80), r=18 * s)
        for k in (-24, 0, 24):
            v.line([(x + k * s - 8 * s, y - 34 * s), (x + k * s + 8 * s, y - 24 * s)], 3, (170, 104, 50))
    elif kind == "apple":
        for k, c in ((-18, (220, 50, 50)), (18, (120, 190, 70)), (0, (230, 70, 60))):
            v.ell(x + k * s, y - 22 * s - (14 * s if k == 0 else 0), 22 * s, 21 * s, c)
        v.line([(x, y - 56 * s), (x + 4 * s, y - 68 * s)], 4, (110, 70, 40))
    elif kind == "cheese":
        v.poly([(x - 40 * s, y), (x + 40 * s, y), (x + 40 * s, y - 30 * s), (x - 40 * s, y - 50 * s)], (255, 210, 60))
        for hx, hy in ((-18, -24), (10, -14), (24, -30)):
            v.ell(x + hx * s, y + hy * s, 6 * s, 5 * s, (226, 170, 40), ow=0)
    elif kind == "eggs":
        v.rect(x - 50 * s, y - 26 * s, x + 50 * s, y, (200, 180, 150))
        for k in (-33, -11, 11, 33):
            v.ell(x + k * s, y - 28 * s, 11 * s, 13 * s, (250, 246, 236))
        v.rect(x - 50 * s, y - 24 * s, x + 50 * s, y, (200, 180, 150), ow=2)
    else:  # can
        v.rect(x - 20 * s, y - 50 * s, x + 20 * s, y, (220, 60, 60))
        v.rect(x - 20 * s, y - 36 * s, x + 20 * s, y - 16 * s, (250, 240, 220), ow=0)
        v.ell(x, y - 50 * s, 20 * s, 6 * s, (200, 206, 216))


ITEMS = ["milk", "bread", "apple", "cheese", "eggs", "can", "can", "apple"]


def draw_grocery(v, p, t):
    _grocery(v, p["kind"], p["x"], p["y"], p["s"])


def draw_trolley(v, p, t):
    x, y, f = p["x"], p["y"], p["flip"]
    wob = math.sin(t * 40) * 3 * p["wob"]
    by = y - 60
    # items peek over the basket's rim
    kinds = [k for k in str(p.get("items", "")).split(",") if k] or [ITEMS[i % len(ITEMS)] for i in range(int(round(p["n"])))]
    for i, kind in enumerate(kinds):
        ix = x - 70 * f + (i % 4) * 46 * f
        _grocery(v, kind, ix, by - 70 - (i // 4) * 30, 0.8)
    v.poly([(x - 110, by - 140), (x + 110, by - 140), (x + 90, by), (x - 90, by)], None, ow=4)
    for k in range(1, 6):
        xx = x - 110 + k * 220 / 6
        v.line([(xx, by - 140), (xx - (xx - x) * 0.18, by)], 2, (150, 156, 168))
    for yy in (by - 95, by - 48):
        v.line([(x - 104, yy), (x + 104, yy)], 2, (150, 156, 168))
    v.line([(x - 110, by - 140), (x + 110, by - 140)], 6, (170, 176, 188))
    hx = x - 110 * f
    v.line([(hx, by - 140), (hx - 40 * f, by - 190)], 6, (170, 176, 188))
    v.rect(hx - 40 * f - 14, by - 200, hx - 40 * f + 14, by - 180, (220, 60, 60), r=5)
    v.line([(x - 90, by), (x + 90, by)], 6, (170, 176, 188))
    for wx in (x - 70, x + 70):
        v.line([(wx, by), (wx, y - 18)], 5, (150, 156, 168))
        v.ell(wx + (wob if wx < x else 0), y - 14, 14, 14, (50, 50, 60))


def draw_can_tower(v, p, t):
    x, y, rows, k = p["x"], p["y"], int(p["rows"]), p["fall"]
    rng = random.Random(21)
    cw, chh = 46, 56
    for r_ in range(rows):
        cnt = rows - r_
        for i in range(cnt):
            hx = x + (i - (cnt - 1) / 2) * cw
            hy = y - r_ * chh
            tx = x + rng.uniform(-1, 1) * p["spread"]
            sp = rng.uniform(-6, 6)
            if k <= 0:
                cx_, cy_, a = hx, hy, 0.0
            else:
                kk = min(1.0, k * (1 + r_ * 0.15))
                cx_ = hx + (tx - hx) * kk
                cy_ = hy + (y - hy) * kk - math.sin(math.pi * kk) * (80 + r_ * 30)
                a = sp * kk
            pts = rot_pts(box_pts(cx_ - cw / 2 + 3, cy_ - chh + 4, cx_ + cw / 2 - 3, cy_), cx_, cy_ - chh / 2, a)
            v.poly(pts, (220, 60, 60) if (r_ + i) % 3 else (70, 140, 220))
            band = rot_pts(box_pts(cx_ - cw / 2 + 3, cy_ - chh + 18, cx_ + cw / 2 - 3, cy_ - 18), cx_, cy_ - chh / 2, a)
            v.poly(band, (250, 240, 220), ow=0)


def draw_wet_sign(v, p, t):
    x, y = p["x"], p["y"]
    a = p["tip"] * 1.45
    pts = [(x - 50, y), (x + 50, y), (x + 14, y - 170), (x - 14, y - 170)]
    v.poly(rot_pts(pts, x + 50, y, a), (255, 210, 40))
    # pictogram: a little figure slipping, plus a drop
    c = rot_pts([(x, y - 110)], x + 50, y, a)[0]
    v.ell(c[0], c[1] - 18, 9, 9, OUT, ow=0)
    v.line(rot_pts([(x, y - 98), (x - 4, y - 70), (x + 18, y - 56), (x - 22, y - 70)], x + 50, y, a), 5, OUT)
    dr = rot_pts([(x - 10, y - 36)], x + 50, y, a)[0]
    v.ell(dr[0], dr[1], 10, 12, (80, 150, 230), ow=0)


def draw_checkout(v, p, t):
    x, y, w = p["x"], p["y"], p["w"]
    top = y - 175                      # waist-high for the cashier behind it, so she stays in view
    v.rect(x - w / 2, top, x + w / 2, y, (70, 150, 110))
    v.rect(x - w / 2, top - 18, x + w / 2, top + 6, (60, 60, 70))
    off = (p["belt"] * 120) % 40
    for i in range(int(w / 40) + 1):
        xx = x - w / 2 + i * 40 + off
        if xx < x + w / 2:
            v.line([(xx, top - 16), (xx, top + 4)], 2, (110, 110, 120))
    v.rect(x - w / 2 + 30, top + 50, x + w / 2 - 30, top + 90, (250, 220, 80), ow=0)
    rx = x + w / 2 - 70
    v.rect(rx - 50, top - 90, rx + 50, top - 18, (90, 96, 110), r=10)
    v.rect(rx - 36, top - 78, rx + 36, top - 48, (160, 230, 190), ow=2)
    if p["ching"] > 0.02:
        v.rect(rx - 50, top - 18, rx + 50 + 50 * p["ching"], top + 10, (200, 206, 216))
        for i in range(3):
            v.ell(rx + 10 + i * 26, top - 4, 9, 9, (240, 200, 60))


def draw_shop_clock(v, p, t):
    draw_clock(v, dict(x=p["x"], y=p["y"], r=70, hour=p["hour"], minute=p["minute"]), t)


def set_supermarket(scale, W=2600, H=1080):
    """A bright corner shop: sliding glass doors (left), long shelves of goods, a fridge wall, the checkout (right)."""
    img = Image.new("RGB", (int(W * scale), int(H * scale)))
    d = ImageDraw.Draw(img)
    v = View(d, W / 2, H / 2, scale, img.width, img.height)
    _grad(img, (0, 0, img.width, int(FLOOR * scale)), (250, 246, 232), (236, 230, 212))
    v.rect(0, 0, W, 70, (230, 80, 70), ow=0)                                 # red ceiling band with lamps
    for x in range(140, W, 300):
        v.rect(x - 70, 70, x + 70, 86, (255, 250, 220), ow=2)
    # floor: big pale tiles
    for i, x in enumerate(range(0, W, 120)):
        for j, y in enumerate(range(FLOOR, H, 70)):
            v.rect(x, y, x + 120, y + 70, (232, 232, 236) if (i + j) % 2 else (214, 218, 226), ow=0)
    # sliding glass doors with the night outside
    v.rect(30, 300, 330, FLOOR, (180, 186, 196))
    for x0 in (44, 184):
        v.rect(x0, 314, x0 + 132, FLOOR, (40, 52, 96), ow=2)
        v.poly([(x0 + 20, 340), (x0 + 50, 340), (x0 + 10, 520), (x0 - 2, 520)], (70, 84, 130), ow=0)
    v.rect(30, 260, 330, 300, (60, 150, 110))
    # long shelving: four levels of colourful goods
    rng = random.Random(5)
    cols = [(230, 80, 70), (250, 200, 70), (90, 160, 230), (120, 190, 110), (240, 140, 60), (190, 120, 210),
            (250, 250, 250)]
    v.rect(420, 250, 1560, FLOOR, (200, 160, 120))
    for sy in (360, 500, 640, 780):
        v.rect(420, sy, 1560, sy + 16, (150, 110, 80))
        x = 436
        while x < 1540:
            w = rng.choice((30, 40, 50))
            h = rng.randint(50, 100)
            c = rng.choice(cols)
            if rng.random() < 0.3:
                v.ell(x + w / 2, sy - 22, w / 2, 22, c, ow=2)
            else:
                v.rect(x, sy - h, x + w, sy, c, ow=2, r=4)
                v.rect(x + 4, sy - h * 0.6, x + w - 4, sy - h * 0.4, (250, 246, 236), ow=0)
            x += w + 6
    v.rect(420, 250, 1560, 268, (150, 110, 80))
    # fridge wall: glass doors, bottles inside
    v.rect(1640, 220, 2060, FLOOR - 40, (200, 214, 226))
    for i in range(3):
        x0 = 1655 + i * 135
        v.rect(x0, 236, x0 + 125, FLOOR - 56, (214, 238, 250), ow=2)
        for sy in (400, 560, 720):
            v.line([(x0 + 6, sy), (x0 + 119, sy)], 3, (170, 186, 200))
            for k in range(4):
                c = cols[(i + k) % len(cols)]
                v.rect(x0 + 12 + k * 28, sy - 70, x0 + 32 + k * 28, sy, c, r=6, ow=2)
        v.rect(x0 + 104, 480, x0 + 112, 600, (150, 156, 168), ow=0)
    # far right: wall with a big picture of fruit (no words) behind the checkout
    v.rect(2160, 230, 2540, 520, (250, 250, 246))
    for k, c in enumerate([(230, 60, 60), (250, 200, 60), (120, 190, 70), (240, 140, 60)]):
        v.ell(2240 + k * 85, 390, 40, 40, c)
    img = img.filter(ImageFilter.SMOOTH)
    shade = Image.new("L", img.size, 0)
    ds = ImageDraw.Draw(shade)
    ds.rectangle([*v.p(0, FLOOR), *v.p(W, FLOOR + 24)], fill=60)
    shade = shade.filter(ImageFilter.GaussianBlur(12 * scale))
    img = Image.composite(Image.new("RGB", img.size, (40, 40, 50)), img, shade)
    return img



# ---------------------------------------------------------------- snowy street props (S-006)
SNOW = (250, 252, 255)
SNOW_SH = (214, 226, 242)


def draw_snowman(v, p, t):
    x, y, s = p["x"], p["y"], p["s"]
    n = p["balls"]
    rs = [70 * s, 52 * s, 38 * s]
    cy = y
    centres = []
    for i in range(3):
        k = max(0.0, min(1.0, n - i))
        if k <= 0:
            break
        r = rs[i] * (0.4 + 0.6 * k)
        c = (x, cy - r)
        centres.append((c, r))
        cy = cy - r * 1.75
    tilt = p.get("tilt", 0)
    for i, ((cx_, cy_), r) in enumerate(centres):
        cx_ += tilt * (y - cy_) * 0.3
        centres[i] = ((cx_, cy_), r)
        v.ell(cx_, cy_, r, r, SNOW, ow=3)
        v.ell(cx_ + r * 0.25, cy_ + r * 0.3, r * 0.6, r * 0.45, SNOW_SH, ow=0)
        if i == 1:
            for b in (-0.3, 0.1):
                v.ell(cx_, cy_ + b * r, 5 * s, 5 * s, OUT, ow=0)
    if len(centres) >= 2 and p["arms"] > 0.5:
        (cx_, cy_), r = centres[1]
        v.line([(cx_ - r * 0.9, cy_ - r * 0.1), (cx_ - r * 2.1, cy_ - r * 0.9)], 5, (110, 72, 40))
        v.line([(cx_ - r * 1.7, cy_ - r * 0.65), (cx_ - r * 1.9, cy_ - r * 1.1)], 4, (110, 72, 40))
        hk = p.get("hold", 0)
        ex, ey = cx_ + r * 2.1, cy_ - r * 0.9 * (1 - hk) + r * 0.1 * hk
        v.line([(cx_ + r * 0.9, cy_ - r * 0.1), (ex + r * 0.6 * hk, ey)], 5, (110, 72, 40))
    if len(centres) >= 2 and p.get("scarf_on", 1) > 0.5:
        (cx_, cy_), r = centres[1]
        sc = p["scarf"]
        v.rect(cx_ - r * 0.75, cy_ - r * 1.0, cx_ + r * 0.75, cy_ - r * 0.72, sc, r=6)
        v.rect(cx_ + r * 0.2, cy_ - r * 0.8, cx_ + r * 0.5, cy_ - r * 0.1, sc, r=4)
    if len(centres) == 3:
        (hx, hy), r = centres[2]
        if p["eyes"] > 0.5:
            for ex in (-0.35, 0.35):
                v.ell(hx + ex * r, hy - r * 0.15, 5 * s, 5 * s, OUT, ow=0)
            if p.get("smile", 1) > 0.5:
                for i in range(5):
                    a = math.pi * (0.25 + 0.5 * i / 4)
                    v.ell(hx + math.cos(a) * r * 0.5, hy + r * 0.05 + math.sin(a) * r * 0.45, 3 * s, 3 * s, OUT, ow=0)
        if p["nose"] > 0.5:
            v.poly([(hx, hy - r * 0.08), (hx, hy + r * 0.12), (hx + r * 0.75, hy + r * 0.04)], (245, 140, 40))
        if p["hat"] > 0.5:
            hc = p["hat_color"]
            v.rect(hx - r * 0.95, hy - r * 0.92, hx + r * 0.95, hy - r * 0.78, hc)
            v.rect(hx - r * 0.6, hy - r * 1.75, hx + r * 0.6, hy - r * 0.85, hc)
            v.rect(hx - r * 0.6, hy - r * 1.05, hx + r * 0.6, hy - r * 0.9, (220, 60, 60), ow=0)


def draw_snowball(v, p, t):
    x, y, r = p["x"], p["y"], p["r"]
    v.ell(x, y - r, r, r, SNOW, ow=3)
    v.ell(x + r * 0.2, y - r * 0.7, r * 0.65, r * 0.5, SNOW_SH, ow=0)
    for i in range(3):   # lumps that turn as it rolls
        a = p["roll"] + i * 2.1
        v.ell(x + math.cos(a) * r * 0.6, y - r + math.sin(a) * r * 0.6, r * 0.14, r * 0.1, SNOW_SH, ow=0)


def draw_carrot(v, p, t):
    x, y, L = p["x"], p["y"], p["len"]
    a = p.get("rot", 0)
    v.poly(rot_pts([(x, y - 8), (x, y + 8), (x + L, y)], x, y, a), (245, 140, 40))
    v.line(rot_pts([(x, y), (x - 14, y - 10)], x, y, a), 4, (90, 170, 80))
    v.line(rot_pts([(x, y), (x - 14, y + 8)], x, y, a), 4, (90, 170, 80))


def draw_sledge(v, p, t):
    x, y = p["x"], p["y"]
    c = p["color"]
    v.rect(x - 110, y - 50, x + 90, y - 30, c, r=6)
    for lx in (-80, 50):
        v.line([(x + lx, y - 32), (x + lx, y - 8)], 6, (90, 60, 40))
    v.line([(x - 120, y - 6), (x + 100, y - 6), (x + 130, y - 30)], 6, (120, 124, 134))
    v.line([(x - 110, y - 46), (x - 160, y - 70)], 3, (160, 110, 60))


def draw_medal(v, p, t):
    x, y, r = p["x"], p["y"], p["r"]
    v.poly([(x - 18, y), (x + 18, y), (x + 8, y + 50), (x - 8, y + 50)], (60, 110, 220))
    v.ell(x, y + 50 + r, r, r, (250, 200, 50), ow=3)
    v.ell(x, y + 50 + r, r * 0.6, r * 0.6, (255, 222, 100), ow=0)
    tw = 0.5 + 0.5 * math.sin(t * 6)
    v.ell(x - r * 0.4, y + 50 + r * 0.6, 5 * tw + 2, 5 * tw + 2, (255, 255, 240), ow=0)


def draw_cocoa(v, p, t):
    x, y = p["x"], p["y"]
    v.rect(x - 22, y - 50, x + 22, y, (240, 90, 80), r=6)
    v.d.arc([*v.p(x + 14, y - 40), *v.p(x + 40, y - 12)], 270, 90, fill=OUT, width=v.w(4))
    v.ell(x, y - 50, 20, 5, (120, 70, 40))
    if p["steam"] > 0.1:
        for i in range(2):
            k = (t * 0.8 + i * 0.5) % 1
            v.line([(x - 6 + i * 12, y - 60 - 40 * k), (x - 2 + i * 12 + math.sin(t * 4 + i) * 6, y - 80 - 40 * k)], 3,
                   (255, 255, 255))


def set_snow(scale, W=2600, H=1080):
    """A snowy street: Bodo's red-door house (left), a lamppost with an icicle, Ferro's grey house (right), snow everywhere."""
    img = Image.new("RGB", (int(W * scale), int(H * scale)))
    d = ImageDraw.Draw(img)
    v = View(d, W / 2, H / 2, scale, img.width, img.height)
    _grad(img, (0, 0, img.width, int(FLOOR * scale)), (170, 200, 236), (226, 236, 248))
    rng = random.Random(3)
    for _ in range(6):                     # far hills
        cx = rng.uniform(0, W)
        v.ell(cx, FLOOR - 60, rng.uniform(300, 500), rng.uniform(120, 200), (236, 242, 252), ow=0)
    for hx0, wall, roof, door in ((60, (236, 140, 110), (120, 70, 60), (200, 50, 50)),
                                  (1900, (170, 176, 190), (80, 84, 100), (60, 70, 90))):
        v.rect(hx0, 420, hx0 + 560, FLOOR, wall)
        v.poly([(hx0 - 40, 430), (hx0 + 600, 430), (hx0 + 280, 230)], roof)
        v.poly([(hx0 - 40, 430), (hx0 + 600, 430), (hx0 + 560, 400), (hx0 + 280, 260), (hx0, 400)], SNOW, ow=2)
        v.rect(hx0 + 60, 640, hx0 + 200, FLOOR, door)
        v.ell(hx0 + 180, 780, 8, 8, (240, 200, 80))
        for wx in (hx0 + 280, hx0 + 420):
            v.rect(wx, 520, wx + 110, 640, (255, 230, 150))
            v.line([(wx + 55, 520), (wx + 55, 640)], 4, OUT)
            v.line([(wx, 580), (wx + 110, 580)], 4, OUT)
            v.rect(wx - 6, 506, wx + 116, 522, SNOW, ow=2)
    # snowy pine trees in the middle distance
    for tx, th in ((780, 300), (900, 220), (1640, 280), (2560, 240)):
        for i in range(3):
            w = th * (0.5 - i * 0.12)
            yb = FLOOR - 40 - i * th * 0.25
            v.poly([(tx - w, yb), (tx + w, yb), (tx, yb - th * 0.45)], (60, 120, 90))
            v.poly([(tx - w * 0.5, yb - th * 0.22), (tx + w * 0.5, yb - th * 0.22), (tx, yb - th * 0.45)], SNOW, ow=0)
        v.rect(tx - 12, FLOOR - 40, tx + 12, FLOOR, (110, 72, 40))
    # lamppost with an icicle hanging from its arm
    lx = 1300
    v.rect(lx - 12, 300, lx + 12, FLOOR, (60, 64, 78))
    v.line([(lx, 300), (lx + 90, 300)], 10, (60, 64, 78))
    v.poly([(lx + 60, 300), (lx + 120, 300), (lx + 105, 350), (lx + 75, 350)], (255, 236, 160))
    v.rect(lx - 20, 288, lx + 20, 300, SNOW, ow=2)
    v.poly([(lx + 4, 312), (lx + 18, 312), (lx + 11, 400)], (200, 230, 250))     # the icicle on the post
    # a low snowy fence
    for fx in range(700, 1240, 60):
        v.rect(fx, FLOOR - 120, fx + 24, FLOOR, (180, 130, 90))
        v.ell(fx + 12, FLOOR - 120, 18, 10, SNOW, ow=0)
    v.rect(700, FLOOR - 90, 1240, FLOOR - 74, (160, 110, 70))
    # the snowy ground with soft drifts
    v.rect(0, FLOOR - 20, W, H, SNOW, ow=0)
    for i in range(14):
        cx = rng.uniform(0, W)
        v.ell(cx, FLOOR - 10, rng.uniform(120, 260), 30, SNOW, ow=0)
    for i in range(30):
        cx, cy = rng.uniform(0, W), rng.uniform(FLOOR + 20, H)
        v.ell(cx, cy, rng.uniform(40, 120), 8, SNOW_SH, ow=0)
    img = img.filter(ImageFilter.SMOOTH)
    return img



# ---------------------------------------------------------------- park picnic props (S-007)
def draw_blanket(v, p, t):
    x, y, w, c = p["x"], p["y"], p["w"], p["color"]
    lift = p["lift"]
    wave = p["wave"]
    if lift < 0.05:
        v.poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2 - 40, y - 40), (x - w / 2 + 40, y - 40)], c)
        for i in range(1, 5):
            xx = x - w / 2 + i * w / 5
            v.line([(xx, y), (xx + (x - xx) * 0.13, y - 40)], 3, (250, 250, 250))
        return
    # flying: a waving sheet, standing up from the bottom edge as it lifts
    n = 8
    pts_top, pts_bot = [], []
    for i in range(n + 1):
        u = i / n
        xx = x - w / 2 + u * w
        off = math.sin(t * 9 + u * 5) * 30 * (0.3 + wave)
        pts_top.append((xx, y - 40 - 160 * lift + off))
        pts_bot.append((xx, y - 40 * (1 - lift) + off * lift))
    v.poly(pts_top + pts_bot[::-1], c)
    for i in range(1, 5):
        a, b = pts_top[i * 2 - 1 if i * 2 - 1 <= n else n], pts_bot[i * 2 - 1 if i * 2 - 1 <= n else n]
        v.line([a, b], 3, (250, 250, 250))


def draw_basket(v, p, t):
    x, y = p["x"], p["y"]
    v.poly([(x - 70, y), (x + 70, y), (x + 84, y - 80), (x - 84, y - 80)], (200, 150, 80))
    for k in (-40, 0, 40):
        v.line([(x + k - 6, y), (x + k * 1.2 - 6, y - 80)], 3, (160, 110, 50))
    v.d.arc([*v.p(x - 60, y - 150), *v.p(x + 60, y - 40)], 180, 360, fill=OUT, width=v.w(8))
    lid = p["lid"]
    v.poly(rot_pts([(x - 88, y - 80), (x + 88, y - 80), (x + 88, y - 94), (x - 88, y - 94)], x - 88, y - 87, -lid * 1.6),
           (220, 70, 70))


def draw_deckchair(v, p, t):
    x, y, f, c = p["x"], p["y"], p["fold"], p["color"]
    m = -1 if p.get("flip") else 1          # flip 1 = the back leans to the right (for a sitter facing left)
    X = lambda dx: x + m * dx
    # open: an A-frame leaning back with a striped sling; fold: everything flattens to a pile on the ground
    h = 220 * (1 - f) + 30 * f
    back = (X(-70 - 50 * f), y - h)
    v.line([(X(80), y), back], 8, (170, 120, 70))
    v.line([(X(-80), y), (X(40 + 40 * f), y - h * 0.55)], 8, (170, 120, 70))
    sling = [(X(30), y - h * 0.45), back, (back[0] + m * 30, back[1] + 10), (X(50), y - h * 0.35)]
    v.poly(sling, c)
    v.line([(X(40), y - h * 0.4), (back[0] + m * 15, back[1] + 5)], 4, (250, 250, 250))


def draw_kite(v, p, t):
    x, y, c = p["x"], p["y"], p["color"]
    sw = math.sin(t * 3) * 0.12
    pts = rot_pts([(x, y - 70), (x + 50, y), (x, y + 90), (x - 50, y)], x, y, sw)
    v.poly(pts, c)
    v.line([pts[0], pts[2]], 3, OUT)
    v.line([pts[1], pts[3]], 3, OUT)
    tail = [(pts[2][0] + math.sin(t * 5 + i) * 14, pts[2][1] + i * 26) for i in range(6)]
    v.line(tail, 3, OUT)
    for i, (tx, ty) in enumerate(tail[1:]):
        v.poly([(tx - 8, ty - 6), (tx + 8, ty + 6), (tx - 8, ty + 6), (tx + 8, ty - 6)],
               ((220, 60, 60), (60, 110, 220))[i % 2], ow=0)
    hx, hy = p["hx"], p["hy"]
    if p.get("rel"):          # string end given relative to the kite (a kite held up in the air by a hand)
        hx, hy = x + hx * p.get("face", 1), y + hy
    if hx or hy:
        mx, my = (x + hx) / 2, (y + hy) / 2 + 60 + 120 * p["slack"]
        v.line([(x, y + 10), (mx, my), (hx, hy)], 2, (80, 80, 90))


def draw_umbrella(v, p, t):
    x, y, o, c = p["x"], p["y"], p["open"], p["color"]
    top = y - 220
    v.line([(x, y), (x, top)], 6, (90, 60, 40))
    v.d.arc([*v.p(x - 30, y - 30), *v.p(x, y + 10)], 0, 180, fill=OUT, width=v.w(6))
    w = 40 + 170 * o
    hh = 40 + 60 * o
    v.d.chord([*v.p(x - w, top - hh), *v.p(x + w, top + hh)], 180, 360, fill=c, outline=OUT, width=v.w(3))
    for k in (-0.5, 0, 0.5):
        v.line([(x, top - hh), (x + k * w, top)], 2, _mix(c, (0, 0, 0), 0.25))


def draw_jam_jar(v, p, t):
    x, y = p["x"], p["y"]
    a = p.get("rot", 0)
    v.poly(rot_pts(box_pts(x - 30, y - 70, x + 30, y), x, y - 35, a), (230, 230, 240))
    v.poly(rot_pts(box_pts(x - 26, y - 60, x + 26, y - 4), x, y - 35, a), (200, 40, 70), ow=0)
    if p["lid"] > 0.5:
        v.poly(rot_pts(box_pts(x - 34, y - 86, x + 34, y - 70), x, y - 35, a), (240, 200, 60))


def draw_rain_cloud(v, p, t):
    x, y, w = p["x"], p["y"], p["w"]
    col = _mix((250, 250, 252), (110, 116, 136), p["dark"])
    if p["rain"] > 0.05:
        rng = random.Random(4)
        for i in range(int(18 * p["rain"] * max(1.0, w / 260))):
            rx = x + rng.uniform(-w * 0.45, w * 0.45)
            ry = y + ((rng.uniform(0, 1) + t * 1.8) % 1) * (FLOOR - y)
            v.line([(rx, ry), (rx - 4, ry + 26)], 3, (110, 160, 230))
    for dx, dy, r in ((-0.3, 0.1, 0.28), (0.0, -0.1, 0.36), (0.3, 0.08, 0.3), (0.12, 0.16, 0.26), (-0.12, 0.16, 0.26)):
        v.ell(x + dx * w, y + dy * w, r * w, r * w * 0.8, col, ow=2)


def draw_sandwich(v, p, t):
    x, y = p["x"], p["y"]
    v.poly([(x - 40, y), (x + 40, y), (x, y - 50)], (240, 210, 150))
    v.poly([(x - 34, y - 6), (x + 34, y - 6), (x, y - 40)], (120, 190, 90), ow=0)
    v.poly([(x - 28, y - 12), (x + 28, y - 12), (x, y - 36)], (250, 230, 190))


def set_park(scale, W=2600, H=1080):
    """A sunny park: rolling hills, big round trees, a pond, a path, a bench, flowers."""
    img = Image.new("RGB", (int(W * scale), int(H * scale)))
    d = ImageDraw.Draw(img)
    v = View(d, W / 2, H / 2, scale, img.width, img.height)
    _grad(img, (0, 0, img.width, int(FLOOR * scale)), (130, 196, 246), (206, 236, 252))
    rng = random.Random(11)
    for cx, cy, r in ((400, 160, 70), (1300, 120, 90), (2200, 180, 60)):
        for dx, rr in ((-0.8, 0.7), (0, 1.0), (0.8, 0.75)):
            v.ell(cx + dx * r, cy, r * rr, r * rr * 0.7, (255, 255, 255), ow=0)
    for i in range(5):
        cx = i * 650 + rng.uniform(-100, 100)
        v.ell(cx, FLOOR - 40, rng.uniform(420, 600), rng.uniform(160, 240), (140, 200, 110), ow=0)
    v.rect(0, FLOOR - 60, W, H, (120, 190, 90), ow=0)
    # pond (right)
    v.ell(2150, FLOOR + 80, 360, 70, (90, 160, 220), ow=3)
    v.ell(2080, FLOOR + 70, 120, 16, (170, 210, 240), ow=0)
    # path
    v.poly([(0, H), (W, H), (W, FLOOR + 110), (0, FLOOR + 140)], (220, 200, 160), ow=0)
    # trees
    for tx, r in ((320, 200), (1180, 230), (2500, 190)):
        v.rect(tx - 26, FLOOR - 340, tx + 26, FLOOR - 20, (120, 80, 50))
        v.line([(tx, FLOOR - 260), (tx + 90, FLOOR - 340)], 14, (120, 80, 50))
        for dx, dy, rr in ((-0.5, 0.1, 0.65), (0.5, 0.1, 0.65), (0, -0.35, 0.75), (0, 0.15, 0.7)):
            v.ell(tx + dx * r, FLOOR - 420 + dy * r, rr * r, rr * r * 0.85, (70, 150, 80))
        for i in range(6):
            v.ell(tx + rng.uniform(-r * 0.8, r * 0.8), FLOOR - 420 + rng.uniform(-r * 0.4, r * 0.4), 10, 10,
                  (230, 80, 70), ow=2)
    # a park bench
    v.rect(1600, FLOOR - 150, 1900, FLOOR - 125, (150, 100, 60))
    v.rect(1600, FLOOR - 210, 1900, FLOOR - 185, (150, 100, 60))
    for lx in (1625, 1875):
        v.rect(lx - 8, FLOOR - 210, lx + 8, FLOOR - 20, (70, 74, 86))
    # flowers in the grass
    for i in range(40):
        fx, fy = rng.uniform(0, W), rng.uniform(FLOOR - 30, FLOOR + 60)
        c = rng.choice([(250, 220, 60), (250, 250, 250), (240, 120, 160)])
        v.ell(fx, fy, 7, 7, c, ow=0)
    img = img.filter(ImageFilter.SMOOTH)
    return img



# ---------------------------------------------------------------- laundromat props (S-008)
def draw_washer(v, p, t):
    x, y = p["x"], p["y"]
    w, h = 230, 270
    v.rect(x - w / 2, y - h, x + w / 2, y, (240, 242, 246), r=14)
    v.rect(x - w / 2, y - h, x + w / 2, y - h + 50, (210, 216, 226), r=14)
    v.ell(x - 60, y - h + 25, 16, 16, (160, 170, 186))
    v.ell(x + 60, y - h + 25, 9, 9, (230, 60, 60) if p["lamp"] > 0.5 else (120, 200, 120), ow=2)
    cx, cy, r = x, y - 125, 78
    v.ell(cx, cy, r + 14, r + 14, (190, 196, 206))
    v.ell(cx, cy, r, r, (40, 52, 80), ow=2)
    a0 = p["spin"]
    if p["full"] > 0.5:
        lc = p["load"]
        for i in range(4):
            a = a0 + i * math.pi / 2
            v.ell(cx + math.cos(a) * r * 0.45, cy + math.sin(a) * r * 0.45, r * 0.32, r * 0.24, lc, ow=2)
    if p["face"] > 0.5:   # someone spinning in there: a little round face going round and round
        fx, fy = cx + math.cos(a0) * r * 0.3, cy + math.sin(a0) * r * 0.3
        v.ell(fx, fy, 34, 34, (244, 196, 160), ow=2)
        v.d.chord([*v.p(fx - 36, fy - 40), *v.p(fx + 36, fy + 20)], int(math.degrees(a0)) + 180,
                  int(math.degrees(a0)) + 360, fill=(46, 160, 110), outline=OUT, width=v.w(2))
        for k in (-1, 1):
            ex = fx + math.cos(a0 + k * 0.6 + math.pi / 2) * 12
            ey = fy + math.sin(a0 + k * 0.6 + math.pi / 2) * 12
            v.ell(ex, ey, 6, 6, (250, 250, 250), ow=2)
    if p["foam"] > 0.02:
        rng = random.Random(8)
        for i in range(int(14 * p["foam"])):
            a, rr = rng.uniform(0, math.tau), rng.uniform(0, r * 0.8)
            v.ell(cx + math.cos(a) * rr, cy + math.sin(a) * rr, 16, 16, (250, 252, 255), ow=1)
    d = p["door"]
    if d > 0.02:   # the door ring swings open to the left, seen edge-on as it opens
        dx = cx - (r + 14) * d * 1.2
        v.ell(dx, cy, (r + 14) * (1 - 0.7 * d), r + 14, (200, 206, 216), ow=3)
        v.ell(dx, cy, (r - 4) * (1 - 0.7 * d), r - 4, (180, 214, 236), ow=2)
    else:
        v.ell(cx, cy, r - 4, r - 4, None, ow=4)
        v.line([(cx - 40, cy - 40), (cx - 10, cy - 60)], 6, (220, 236, 250))


def _jumper(v, x, y, s, c, stripe):
    """A jumper laid flat, (x, y) = its bottom centre."""
    w, h = 120 * s, 120 * s
    pts = [(x - w / 2, y), (x + w / 2, y), (x + w / 2, y - h * 0.7), (x + w * 0.95, y - h * 0.35),
           (x + w * 1.05, y - h * 0.55), (x + w * 0.6, y - h), (x + w * 0.15, y - h), (x, y - h * 0.9),
           (x - w * 0.15, y - h), (x - w * 0.6, y - h), (x - w * 1.05, y - h * 0.55), (x - w * 0.95, y - h * 0.35),
           (x - w / 2, y - h * 0.7)]
    v.poly(pts, c)
    if stripe:
        v.rect(x - w / 2, y - h * 0.45, x + w / 2, y - h * 0.35, stripe, ow=0)


def draw_jumper(v, p, t):
    _jumper(v, p["x"], p["y"], p["s"], p["color"], p["stripe"])
    if p["stain"] > 0.5:
        v.ell(p["x"] + 12 * p["s"], p["y"] - 70 * p["s"], 18 * p["s"], 14 * p["s"], (210, 40, 40), ow=0)


def draw_foam(v, p, t):
    x, y, r = p["x"], p["y"], p["r"]
    rng = random.Random(15)
    for i in range(int(10 + r / 12)):
        a = rng.uniform(math.pi, math.tau)
        rr = rng.uniform(0.2, 1.0) * r
        bx = x + math.cos(a) * rr * 1.1
        by = y + math.sin(a) * rr * 0.9
        br = rng.uniform(0.25, 0.45) * r * (1 + 0.06 * math.sin(t * 5 + i))
        v.ell(bx, min(by, y - br * 0.6), br, br * 0.85, (250, 252, 255), ow=2)
    for i in range(6):
        a = rng.uniform(math.pi, math.tau)
        v.ell(x + math.cos(a) * r * 0.6, y + math.sin(a) * r * 0.5, 8, 8, (200, 226, 250), ow=0)


def draw_detergent(v, p, t):
    x, y, k = p["x"], p["y"], p["pour"]
    a = -k * 1.9
    v.poly(rot_pts(box_pts(x - 40, y - 110, x + 40, y), x, y - 55, a), (90, 160, 230))
    v.poly(rot_pts(box_pts(x - 30, y - 80, x + 30, y - 40), x, y - 55, a), (250, 250, 250), ow=0)
    for bx_, by_, br in ((-8, -64, 9), (8, -54, 7), (0, -46, 5)):
        c = rot_pts([(x + bx_, y + by_)], x, y - 55, a)[0]
        v.ell(c[0], c[1], br, br, (120, 190, 240), ow=0)
    if k > 0.5:
        mouth = rot_pts([(x - 30, y - 110)], x, y - 55, a)[0]
        for i in range(10):
            yy = mouth[1] + i * 22 + (t * 200) % 22
            v.ell(mouth[0] + math.sin(i) * 4, yy, 6, 6, (250, 250, 250), ow=0)


def draw_sock(v, p, t):
    x, y, c = p["x"], p["y"], p["color"]
    a = p.get("rot", 0)
    v.poly(rot_pts([(x - 14, y - 70), (x + 14, y - 70), (x + 14, y - 14), (x + 46, y - 10), (x + 46, y + 8),
                    (x - 14, y + 8)], x, y, a), c)
    v.poly(rot_pts(box_pts(x - 14, y - 70, x + 14, y - 58), x, y, a), (250, 250, 250), ow=0)


def draw_teddy(v, p, t):
    x, y = p["x"], p["y"]
    br = (176, 120, 74)
    for ex in (-34, 34):
        v.ell(x + ex, y - 150, 16, 16, br)
    v.ell(x, y - 120, 40, 36, br)
    v.ell(x, y - 108, 16, 12, (230, 200, 160), ow=0)
    v.ell(x, y - 114, 6, 5, OUT, ow=0)
    for ex in (-14, 14):
        v.ell(x + ex, y - 130, 5, 5, OUT, ow=0)
    v.ell(x, y - 45, 40, 46, br)
    for lx in (-26, 26):
        v.ell(x + lx, y - 8, 18, 12, br)
    if p["wear"] > 0.5:
        _jumper(v, x, y - 12, 0.62, (240, 178, 52), (250, 236, 200))
    else:
        for ax in (-46, 46):
            v.ell(x + ax, y - 60, 12, 24, br)


def draw_stain(v, p, t):
    x, y, r = p["x"], p["y"], p["r"]
    v.ell(x, y, r, r * 0.8, (210, 40, 40), ow=0)
    v.ell(x + r * 0.9, y + r * 0.5, r * 0.3, r * 0.25, (210, 40, 40), ow=0)
    v.ell(x - r * 0.7, y + r * 0.7, r * 0.22, r * 0.2, (210, 40, 40), ow=0)


def set_laundromat(scale, W=2600, H=1080):
    """A bright laundromat: a row of washers along the back wall, a window, a folding table, a bench, no words."""
    img = Image.new("RGB", (int(W * scale), int(H * scale)))
    d = ImageDraw.Draw(img)
    v = View(d, W / 2, H / 2, scale, img.width, img.height)
    _grad(img, (0, 0, img.width, int(FLOOR * scale)), (200, 232, 236), (180, 218, 226))
    v.rect(0, FLOOR - 300, W, FLOOR, (246, 246, 240), ow=0)
    for x in range(0, W, 60):
        v.line([(x, FLOOR - 300), (x, FLOOR)], 2, (220, 224, 222))
    for y in range(FLOOR - 300, FLOOR, 60):
        v.line([(0, y), (W, y)], 2, (220, 224, 222))
    v.rect(0, FLOOR - 312, W, FLOOR - 298, (240, 120, 160), ow=0)
    for i, x in enumerate(range(0, W, 100)):
        v.rect(x, FLOOR, x + 100, H, (236, 230, 220) if i % 2 else (222, 214, 204), ow=0)
    # window with rain clouds outside, a door at the far left
    v.rect(40, 360, 270, FLOOR, (240, 120, 160))
    v.rect(60, 380, 250, 640, (200, 230, 250), ow=2)
    v.ell(240, 680, 10, 10, (240, 200, 80))
    v.rect(360, 180, 820, 480, (250, 250, 250))
    v.rect(376, 196, 804, 464, (170, 206, 236), ow=2)
    for cx, cy in ((470, 260), (690, 300)):
        for dx, r in ((-40, 36), (0, 50), (44, 38)):
            v.ell(cx + dx, cy, r, r * 0.7, (236, 240, 248), ow=0)
    # a row of smaller background washers along the back wall
    for x in range(900, 2000, 170):
        v.rect(x, FLOOR - 420, x + 150, FLOOR - 250, (226, 230, 236), r=10)
        v.ell(x + 75, FLOOR - 325, 50, 50, (190, 196, 206))
        v.ell(x + 75, FLOOR - 325, 38, 38, (120, 150, 190), ow=2)
    v.rect(880, FLOOR - 250, 2020, FLOOR - 236, (170, 176, 188))
    # bubbles poster and a sock poster (pictures only)
    v.rect(2100, 200, 2300, 420, (250, 250, 246))
    for bx, by, br in ((2160, 300, 40), (2230, 260, 26), (2240, 350, 34)):
        v.ell(bx, by, br, br, (190, 226, 250), ow=2)
    v.rect(2340, 200, 2540, 420, (250, 250, 246))
    v.poly([(2420, 250), (2460, 250), (2460, 350), (2500, 355), (2500, 385), (2420, 385)], (220, 60, 60))
    # folding table (right)
    v.rect(2080, FLOOR - 230, 2520, FLOOR - 205, (250, 250, 250))
    for lx in (2110, 2490):
        v.rect(lx - 8, FLOOR - 205, lx + 8, FLOOR, (150, 156, 168), ow=2)
    for i, c in enumerate([(120, 170, 230), (250, 250, 250), (240, 140, 160)]):
        v.rect(2140 + i * 120, FLOOR - 270 + 0, 2240 + i * 120, FLOOR - 230, c, r=6)
    img = img.filter(ImageFilter.SMOOTH)
    shade = Image.new("L", img.size, 0)
    ds = ImageDraw.Draw(shade)
    ds.rectangle([*v.p(0, FLOOR), *v.p(W, FLOOR + 24)], fill=60)
    shade = shade.filter(ImageFilter.GaussianBlur(12 * scale))
    img = Image.composite(Image.new("RGB", img.size, (40, 40, 50)), img, shade)
    return img



# ---------------------------------------------------------------- street + bus stop props (S-009)
def _sign_pic(v, kind, x, y, k=1.0):
    if kind == "rocket":     # the toy shop line
        v.poly([(x, y - 26 * k), (x + 12 * k, y + 6 * k), (x - 12 * k, y + 6 * k)], (230, 60, 60))
        v.rect(x - 12 * k, y + 6 * k, x + 12 * k, y + 24 * k, (240, 240, 244))
        v.poly([(x - 12 * k, y + 14 * k), (x - 24 * k, y + 28 * k), (x - 12 * k, y + 24 * k)], (60, 110, 220))
        v.poly([(x + 12 * k, y + 14 * k), (x + 24 * k, y + 28 * k), (x + 12 * k, y + 24 * k)], (60, 110, 220))
    else:                    # palm tree: the beach line (the wrong bus)
        v.rect(x - 3 * k, y - 10 * k, x + 3 * k, y + 26 * k, (140, 90, 50), ow=0)
        for a in (-2.6, -2.0, -1.2, -0.5):
            v.line([(x, y - 10 * k), (x + math.cos(a) * 26 * k, y - 10 * k + math.sin(a) * 14 * k + 10 * k)], 6,
                   (60, 160, 80))
        v.ell(x, y + 26 * k, 26 * k, 6 * k, (250, 220, 140), ow=0)


def draw_bus(v, p, t):
    x, y, L, c = p["x"], p["y"], p["length"], p["color"]
    x0, x1 = x - L / 2, x + L / 2
    top, wtop, wbot = y - 450, y - 390, y - 220
    dark = _mix(c, (0, 0, 0), 0.25)
    # window frames only (riders behind show through the glass), body below and roof above
    v.rect(x0, top, x1, wtop, c, r=30)
    v.rect(x0, wbot, x1, y - 50, c)
    v.rect(x0, wbot - 4, x1, wbot + 8, dark, ow=0)
    door_x0, door_x1 = x1 - 300, x1 - 170
    pillars = [x0, x0 + 150, x0 + 300, x0 + 450, door_x0 - 20, door_x0, door_x1, door_x1 + 10, x1 - 14]
    for px in pillars:
        v.rect(px, wtop, px + 20, wbot, c, ow=2)
    for wx0 in (x0 + 20, x0 + 170, x0 + 320, x0 + 470):   # seat backs at the bottom of each window
        v.rect(wx0 + 20, wbot - 36, wx0 + 70, wbot, (180, 60, 70), r=8)
    v.rect(x0, wtop, x1, wbot, None, ow=4)
    # the door: two panels sliding apart
    o = p["door"]
    pw = (door_x1 - door_x0) / 2
    for side in (0, 1):
        px0 = door_x0 + side * pw + (-1 if side == 0 else 1) * pw * 0.9 * o
        v.rect(px0, wtop, px0 + pw, y - 50, _mix(c, (255, 255, 255), 0.25))
        v.rect(px0 + 10, wtop + 14, px0 + pw - 10, y - 140, None, ow=2)
    if o < 0.05:
        v.line([(door_x0 + pw, wtop), (door_x0 + pw, y - 50)], 4, OUT)
    # front: windscreen frame, lights, destination sign
    v.rect(x1 - 30, top + 20, x1 + 10, y - 50, c, r=10)
    v.ell(x1 - 6, y - 110, 16, 16, (255, 244, 180))
    v.rect(x1 - 160, top + 8, x1 - 30, top + 62, (30, 30, 40), r=8)
    _sign_pic(v, p["sign"], x1 - 95, top + 32, 0.9)
    v.rect(x0 + 10, y - 50, x1 - 10, y - 6, (50, 50, 60), ow=0)      # chassis skirt: hides riders' feet
    v.rect(x0, y - 70, x1, y - 50, dark, ow=0)
    for wx in (x0 + 160, x1 - 180):   # wheels turn as the bus moves
        v.ell(wx, y - 40, 50, 50, (40, 40, 48))
        v.ell(wx, y - 40, 22, 22, (190, 196, 206))
        a = x / 50
        v.line([(wx + math.cos(a) * 20, y - 40 + math.sin(a) * 20), (wx - math.cos(a) * 20, y - 40 - math.sin(a) * 20)],
               4, OUT)


def draw_bus_stop(v, p, t):
    x, y = p["x"], p["y"]
    v.rect(x - 220, y - 340, x + 220, y - 316, (90, 96, 110))
    for px in (x - 210, x + 200):
        v.rect(px, y - 316, px + 12, y, (90, 96, 110))
    v.rect(x - 200, y - 316, x + 200, y - 120, (210, 236, 250), ow=2)
    v.rect(x - 160, y - 120, x + 160, y - 100, (150, 100, 60))
    for lx in (x - 140, x + 140):
        v.rect(lx - 6, y - 100, lx + 6, y, (90, 96, 110), ow=0)
    # the stop's pole and round sign: a bus picture, no words
    v.rect(x + 260, y - 420, x + 272, y, (120, 124, 134))
    v.ell(x + 266, y - 440, 44, 44, (60, 150, 110))
    v.rect(x + 240, y - 456, x + 292, y - 426, (250, 250, 250), r=6)
    for wx in (x + 252, x + 280):
        v.ell(wx, y - 424, 6, 6, OUT, ow=0)


def draw_puddle(v, p, t):
    x, y, r = p["x"], p["y"], p["r"]
    v.ell(x, y + 10, r, r * 0.22, (120, 170, 220), ow=2)
    v.ell(x - r * 0.3, y + 6, r * 0.3, r * 0.06, (190, 220, 246), ow=0)
    if p["splash"] > 0.02:
        k = p["splash"]
        for i in range(8):
            a = math.pi + (i + 0.5) / 8 * math.pi
            v.ell(x + math.cos(a) * r * (0.5 + k), y + math.sin(a) * 80 * math.sin(k * math.pi), 10, 12,
                  (120, 170, 220), ow=0)


def draw_brolly(v, p, t):
    x, y, f, c = p["x"], p["y"], p["flip"], p["color"]
    top = y - 220
    v.line([(x, y), (x, top)], 6, (90, 60, 40))
    v.d.arc([*v.p(x - 30, y - 30), *v.p(x, y + 10)], 0, 180, fill=OUT, width=v.w(6))
    w, hh = 200, 90 * (1 - 2 * f)          # flip turns the dome into a bowl: inside out
    if abs(hh) < 8:
        hh = 8
    if hh > 0:
        v.d.chord([*v.p(x - w, top - hh), *v.p(x + w, top + hh)], 180, 360, fill=c, outline=OUT, width=v.w(3))
    else:
        v.d.chord([*v.p(x - w * 0.8, top + hh), *v.p(x + w * 0.8, top - hh)], 0, 180, fill=c, outline=OUT,
                  width=v.w(3))
        for k in (-0.6, 0, 0.6):
            v.line([(x, top), (x + k * w * 0.8, top - hh * 0.9)], 3, (90, 60, 40))


def set_street(scale, W=2600, H=1080):
    """A town street at 7:55: Bodo's front door (left), shops with pictures (no words), pavement, kerb and road."""
    img = Image.new("RGB", (int(W * scale), int(H * scale)))
    d = ImageDraw.Draw(img)
    v = View(d, W / 2, H / 2, scale, img.width, img.height)
    _grad(img, (0, 0, img.width, int(FLOOR * scale)), (176, 200, 230), (220, 228, 240))
    rng = random.Random(17)
    # far skyline
    for i in range(14):
        bx = i * 200 + rng.uniform(-30, 30)
        bh = rng.uniform(180, 340)
        v.rect(bx, FLOOR - 260 - bh, bx + 170, FLOOR - 200, (196, 204, 222), ow=0)
    fronts = [(0, 520, (236, 150, 120), "door"), (520, 980, (120, 170, 200), "cafe"), (980, 1500, (240, 210, 140), "toys"),
              (1500, 2060, (180, 150, 200), "flowers"), (2060, 2600, (150, 196, 160), "bakery")]
    for x0, x1, col, kind in fronts:
        v.rect(x0, 300, x1, FLOOR - 60, col)
        v.rect(x0, 300, x1, 330, _mix(col, (0, 0, 0), 0.2), ow=0)
        for wx in range(int(x0) + 40, int(x1) - 100, 150):     # upstairs windows
            v.rect(wx, 360, wx + 90, 450, (220, 236, 250), ow=2)
        if kind == "door":
            v.rect(140, 560, 300, FLOOR - 60, (200, 50, 50))
            v.ell(280, 720, 8, 8, (240, 200, 80))
            v.rect(120, 540, 320, 560, (90, 60, 40), ow=0)
            continue
        v.rect(x0 + 40, 520, x1 - 40, FLOOR - 90, (210, 232, 246), ow=3)    # shop window
        stripes = [(230, 70, 70), (250, 250, 250)]
        for i, sx in enumerate(range(int(x0) + 30, int(x1) - 30, 50)):     # awning
            v.poly([(sx, 470), (sx + 50, 470), (sx + 50, 510), (sx, 510)], stripes[i % 2], ow=1)
        cx = (x0 + x1) / 2
        if kind == "cafe":
            for k in (-80, 80):
                v.rect(cx + k - 30, 680, cx + k + 30, 740, (250, 250, 250), r=10)
                v.ell(cx + k, 690, 26, 8, (120, 70, 40), ow=0)
        elif kind == "toys":
            _sign_pic(v, "rocket", cx - 100, 650, 2.0)
            v.ell(cx + 80, 690, 50, 50, (230, 60, 60))
            v.ell(cx + 80, 690, 50, 14, (250, 250, 250), ow=0)
        elif kind == "flowers":
            for k in range(5):
                fx = cx - 160 + k * 80
                v.line([(fx, 760), (fx, 680)], 5, (80, 150, 80))
                v.ell(fx, 670, 22, 22, [(240, 100, 140), (250, 210, 60), (200, 120, 230)][k % 3])
        else:
            for k in range(3):
                v.rect(cx - 150 + k * 110, 690, cx - 70 + k * 110, 740, (214, 150, 80), r=16)
    # pavement, kerb, road
    v.rect(0, FLOOR - 60, W, FLOOR + 40, (200, 200, 206), ow=0)
    for x in range(0, W, 120):
        v.line([(x, FLOOR - 60), (x - 30, FLOOR + 40)], 2, (180, 180, 188))
    v.rect(0, FLOOR + 40, W, FLOOR + 56, (160, 160, 168), ow=0)
    v.rect(0, FLOOR + 56, W, H, (80, 84, 96), ow=0)
    for x in range(0, W, 220):
        v.rect(x, FLOOR + 120, x + 120, FLOOR + 132, (240, 240, 240), ow=0)
    img = img.filter(ImageFilter.SMOOTH)
    return img



# ---------------------------------------------------------------- gym props (S-010)
def draw_treadmill(v, p, t):
    x, y = p["x"], p["y"]
    v.poly([(x - 220, y - 10), (x + 180, y - 10), (x + 200, y - 50), (x - 200, y - 50)], (60, 64, 76))
    off = (p["belt"] * 40) % 40
    for i in range(10):
        xx = x - 190 + i * 40 + off
        if xx < x + 180:
            v.line([(xx, y - 46), (xx - 4, y - 14)], 2, (100, 104, 116))
    v.rect(x + 150, y - 300, x + 170, y - 40, (150, 156, 168), ow=2)
    v.rect(x + 90, y - 340, x + 230, y - 280, (50, 54, 66), r=10)
    for i in range(5):
        lit = p["speed"] * 5 > i
        v.rect(x + 104 + i * 24, y - 300 - i * 6, x + 120 + i * 24, y - 292, (240, 80, 60) if lit and i > 2 else
               ((120, 220, 120) if lit else (90, 94, 106)), ow=0)
    v.line([(x + 160, y - 230), (x - 60, y - 230)], 8, (150, 156, 168))


def draw_barbell(v, p, t):
    x, y, w = p["x"], p["y"], p["w"]
    a = p.get("rot", 0)
    b = p["bend"] * 30
    v.line(rot_pts([(x - w / 2, y + b), (x, y), (x + w / 2, y + b)], x, y, a), 8, (180, 186, 198))
    n = int(round(p["plates"]))
    for side in (-1, 1):
        for i in range(n):
            px = x + side * (w / 2 - 20 - i * 22)
            c = rot_pts([(px, y + b)], x, y, a)[0]
            r = 56 - i * 3
            v.rect(c[0] - 9, c[1] - r, c[0] + 9, c[1] + r, (50, 54, 66) if i % 2 == 0 else (200, 50, 60), r=6)


def draw_gym_bench(v, p, t):
    x, y = p["x"], p["y"]
    v.rect(x - 170, y - 120, x + 170, y - 90, (40, 44, 56), r=10)
    for lx in (x - 140, x + 140):
        v.rect(lx - 10, y - 90, lx + 10, y, (150, 156, 168), ow=2)
    for rx in (x - 190, x + 190):        # the rack posts the bar rests on
        v.rect(rx - 8, y - 330, rx + 8, y, (150, 156, 168), ow=2)
        v.rect(rx - 20, y - 300, rx + 8, y - 290, (150, 156, 168), ow=2)


def draw_dumbbell(v, p, t):
    x, y = p["x"], p["y"]
    v.line([(x - 26, y), (x + 26, y)], 6, (180, 186, 198))
    for sx in (-1, 1):
        v.rect(x + sx * 26 - 8, y - 16, x + sx * 26 + 8, y + 16, (50, 54, 66), r=4)


def draw_plate(v, p, t):
    x, y, r = p["x"], p["y"], p["r"]
    v.ell(x, y - r, r, r, (50, 54, 66))
    v.ell(x, y - r, r * 0.25, r * 0.25, (180, 186, 198))


def set_gym(scale, W=2600, H=1080):
    """A bright gym: a long mirror wall, weight rack with plates, motivational pictures (no words), rubber floor."""
    img = Image.new("RGB", (int(W * scale), int(H * scale)))
    d = ImageDraw.Draw(img)
    v = View(d, W / 2, H / 2, scale, img.width, img.height)
    _grad(img, (0, 0, img.width, int(FLOOR * scale)), (236, 238, 244), (214, 218, 228))
    v.rect(0, 0, W, 60, (40, 44, 56), ow=0)
    for x in range(160, W, 320):
        v.rect(x - 80, 60, x + 80, 76, (255, 250, 220), ow=2)
    v.rect(0, FLOOR - 120, W, FLOOR, (60, 150, 220), ow=0)     # blue lower wall band
    # the mirror wall
    v.rect(760, 170, 1840, FLOOR - 120, (190, 196, 206))
    v.rect(778, 188, 1822, FLOOR - 138, (214, 232, 244), ow=2)
    for x0 in (900, 1300, 1650):
        v.poly([(x0, 210), (x0 + 70, 210), (x0 - 90, FLOOR - 160), (x0 - 160, FLOOR - 160)], (232, 244, 252), ow=0)
    # weight rack with plates (left)
    v.rect(250, 420, 620, 440, (90, 96, 110))
    v.rect(250, 600, 620, 620, (90, 96, 110))
    for lx in (260, 600):
        v.rect(lx, 420, lx + 14, FLOOR, (90, 96, 110), ow=2)
    for i in range(5):
        v.ell(300 + i * 70, 420 - 40, 34, 40, (50, 54, 66))
        v.ell(300 + i * 70, 600 - 50, 44, 50, (200, 50, 60) if i % 2 else (50, 54, 66))
    # pictures: a flexing arm and a dumbbell (no words)
    v.rect(2000, 220, 2200, 420, (250, 250, 246))
    v.poly([(2050, 380), (2080, 300), (2120, 290), (2150, 320), (2130, 340), (2100, 330), (2090, 380)], (240, 190, 150))
    v.rect(2260, 220, 2460, 420, (250, 250, 246))
    v.line([(2300, 320), (2420, 320)], 10, (150, 156, 168))
    for sx in (2300, 2420):
        v.rect(sx - 14, 280, sx + 14, 360, (50, 54, 66), r=6)
    # rubber floor tiles
    v.rect(0, FLOOR, W, H, (70, 74, 86), ow=0)
    for x in range(0, W, 160):
        v.line([(x, FLOOR), (x - 40, H)], 2, (56, 60, 72))
    img = img.filter(ImageFilter.SMOOTH)
    return img



# ---------------------------------------------------------------- beach props (S-011)
SAND = (240, 214, 150)
SAND_SH = (220, 190, 120)


def draw_sandcastle(v, p, t):
    x, y = p["x"], p["y"]
    fl = p["flat"]
    sy = 1 - 0.8 * fl
    st = p["stage"]
    towers = [(-80, 70, 1), (80, 70, 2), (0, 110, 3)]
    v.poly([(x - 140, y), (x + 140, y), (x + 120, y - 40 * sy), (x - 120, y - 40 * sy)], SAND)
    for tx, th, need in towers:
        k = max(0.0, min(1.0, st - need + 1))
        if k <= 0:
            continue
        h = th * k * sy
        v.rect(x + tx - 36, y - 40 * sy - h, x + tx + 36, y - 40 * sy, SAND)
        for i in range(3):
            v.rect(x + tx - 36 + i * 28, y - 40 * sy - h - 14 * sy, x + tx - 22 + i * 28, y - 40 * sy - h, SAND)
        v.ell(x + tx, y - 40 * sy - h * 0.5, 9, 12 * sy, SAND_SH, ow=0)
    if st >= 3 and fl < 0.5:
        top = y - 40 - 110
        if p["flag"] > 0.5:
            v.line([(x, top - 14), (x, top - 90)], 4, (110, 72, 40))
            v.poly([(x, top - 90), (x + 50, top - 76), (x, top - 62)], (230, 60, 60))
        if p["scoop"] > 0.5:
            v.ell(x, top - 30, 40, 30, (250, 180, 200))
            v.ell(x - 10, top - 44, 8, 6, (255, 220, 230), ow=0)


def draw_bucket(v, p, t):
    x, y = p["x"], p["y"]
    a = p["tip"] * math.pi
    pts = rot_pts([(x - 40, y - 80), (x + 40, y - 80), (x + 30, y), (x - 30, y)], x, y - 40, a)
    v.poly(pts, p["color"])
    v.line(rot_pts([(x - 40, y - 80), (x, y - 120), (x + 40, y - 80)], x, y - 40, a), 3, OUT)


def draw_spade(v, p, t):
    x, y = p["x"], p["y"]
    a = p.get("rot", 0)
    v.line(rot_pts([(x, y), (x, y - 110)], x, y, a), 6, (240, 200, 60))
    v.poly(rot_pts([(x - 22, y), (x + 22, y), (x + 16, y + 40), (x - 16, y + 40)], x, y, a), (60, 150, 230))


def draw_ice_cream(v, p, t):
    x, y = p["x"], p["y"]
    v.poly([(x - 20, y - 40), (x + 20, y - 40), (x, y + 30)], (220, 170, 100))
    cols = [(250, 180, 200), (250, 240, 200), (140, 90, 60)]
    for i in range(int(round(p["scoops"]))):
        wob = math.sin(t * 6 + i) * 3 * i
        v.ell(x + wob, y - 52 - i * 30, 26, 22, cols[i % 3])


def draw_sun_cream(v, p, t):
    x, y = p["x"], p["y"]
    f = p.get("face", 1)
    v.rect(x - 18, y - 80, x + 18, y, (250, 220, 80), r=8)
    v.rect(x - 8, y - 96, x + 8, y - 80, (240, 110, 60), ow=2)
    v.ell(x, y - 40, 10, 10, (240, 110, 60), ow=0)
    if p["squirt"] > 0.05:
        L = 260 * p["squirt"]
        for i in range(14):
            k = i / 13
            r = 9 + 7 * k
            v.ell(x + f * L * k, y - 100 - 60 * math.sin(k * math.pi * 0.6), r, r * 0.8, (252, 252, 252), ow=1)


def draw_wave(v, p, t):
    """A cartoon breaker rolling towards +x: a tall back, a crest that curls forward over a hollow face, foam on the lip."""
    x, y, h, w = p["x"], p["y"], p["h"], p["w"]
    if h < 0.02:
        return
    H_ = 640 * h
    wob = math.sin(t * 7) * 8 * h
    cx, cy = x - 0.22 * w, y - H_                      # crest
    lip = (x + 0.12 * w + wob, y - H_ * 0.62)          # tip of the curl, hanging out in front
    back = [(x - w, y)]
    for i in range(1, 9):                              # long back slope up to the crest
        u = i / 8
        back.append((x - w + u * (cx - x + w), y - H_ * (u ** 1.6)))
    curl = [(cx + 0.12 * w, cy + 0.04 * H_), (x + 0.1 * w + wob, y - H_ * 0.85), lip]
    face = [(x - 0.02 * w, y - H_ * 0.6), (x - 0.08 * w, y - H_ * 0.35), (x - 0.02 * w, y - H_ * 0.1), (x, y)]
    v.poly(back + curl + face, (70, 160, 220))
    v.poly([(x - 0.08 * w, y - H_ * 0.55), (x - 0.13 * w, y - H_ * 0.35), (x - 0.06 * w, y - H_ * 0.12), (x - 0.02 * w, y - H_ * 0.4)],
           (40, 120, 190), ow=0)                       # darker hollow under the curl
    for i in range(8):                                 # foam riding the crest and the lip
        u = i / 7
        fx = cx - 0.12 * w + u * (lip[0] - cx + 0.12 * w)
        fy = cy + (lip[1] - cy) * (u ** 2) - math.sin(u * math.pi) * 0.06 * H_
        r = 16 + 10 * math.sin(t * 9 + i)
        v.ell(fx, fy, r * 1.4, r, (250, 252, 255), ow=0)
    for i in range(6):                                 # spray at the foot
        v.ell(x - 20 + i * 18, y - 8 - (i % 2) * 14, 24, 12, (250, 252, 255), ow=0)


def draw_towel(v, p, t):
    x, y, c = p["x"], p["y"], p["color"]
    v.poly([(x - 150, y), (x + 150, y), (x + 120, y - 34), (x - 120, y - 34)], c)
    for k in (-60, 0, 60):
        v.line([(x + k, y), (x + k * 0.8, y - 34)], 6, (250, 250, 250))


def set_beach(scale, W=2600, H=1080):
    """A sunny beach: the sea on the LEFT (waves come from there), sand, a parasol, rocks, a lifeguard hut (right)."""
    img = Image.new("RGB", (int(W * scale), int(H * scale)))
    d = ImageDraw.Draw(img)
    v = View(d, W / 2, H / 2, scale, img.width, img.height)
    _grad(img, (0, 0, img.width, int(FLOOR * scale)), (110, 190, 245), (200, 236, 252))
    v.ell(2200, 170, 80, 80, (255, 222, 90), ow=0)
    for cx, cy in ((600, 150), (1500, 110)):
        for dx, r in ((-50, 40), (0, 55), (50, 42)):
            v.ell(cx + dx, cy, r, r * 0.65, (255, 255, 255), ow=0)
    # sea band across the back, foam line, then sand; the sea also reaches in from the far left
    v.rect(0, FLOOR - 260, W, FLOOR - 150, (60, 150, 215), ow=0)
    for x in range(0, W, 140):
        v.ell(x + 70, FLOOR - 150, 70, 10, (240, 248, 255), ow=0)
    v.rect(0, FLOOR - 150, W, H, SAND, ow=0)
    v.poly([(0, FLOOR - 150), (380, FLOOR - 150), (240, FLOOR + 40), (0, FLOOR + 80)], (80, 170, 225), ow=0)
    v.line([(380, FLOOR - 150), (240, FLOOR + 40), (0, FLOOR + 80)], 10, (240, 248, 255))
    rng = random.Random(23)
    for i in range(60):
        v.ell(rng.uniform(300, W), rng.uniform(FLOOR - 120, H), 3, 2, SAND_SH, ow=0)
    # parasol and rocks
    PX = 2080
    v.line([(PX + 30, FLOOR - 10), (PX, FLOOR - 330)], 8, (250, 250, 250))
    v.d.chord([*v.p(PX - 160, FLOOR - 410), *v.p(PX + 160, FLOOR - 250)], 180, 360, fill=(240, 90, 90), outline=OUT, width=v.w(3))
    for k in (-1, 0, 1):
        v.line([(PX, FLOOR - 410), (PX + k * 120, FLOOR - 330)], 3, (200, 60, 60))
    for rx, rr in ((2450, 90), (2560, 60)):
        v.ell(rx, FLOOR - 20, rr, rr * 0.6, (150, 146, 150))
    # lifeguard hut
    v.rect(2240, 380, 2420, 560, (250, 250, 246))
    v.poly([(2220, 380), (2440, 380), (2330, 320)], (230, 60, 60))
    for lx in (2260, 2400):
        v.line([(lx, 560), (lx, FLOOR - 40)], 8, (150, 110, 70))
    img = img.filter(ImageFilter.SMOOTH)
    return img



# ---------------------------------------------------------------- baby sitting props (S-012)
BLOCK_COLS = [(230, 70, 70), (70, 150, 230), (250, 200, 60), (90, 190, 110), (180, 100, 220), (250, 140, 60)]


def draw_baby_bottle(v, p, t):
    x, y = p["x"], p["y"]
    f = p.get("face", 1) * p.get("flip", 1)
    v.rect(x - 16, y - 70, x + 16, y, (240, 246, 252), r=8)
    v.rect(x - 14, y - 70 * p["milk"], x + 14, y - 2, (252, 252, 246), r=6, ow=0)
    v.rect(x - 18, y - 82, x + 18, y - 68, (120, 200, 240), r=4)
    v.ell(x, y - 92, 9, 12, (240, 196, 120))
    if p["squirt"] > 0.05:
        L = 220 * p["squirt"]
        for i in range(10):
            k = i / 9
            r = 6 + 4 * k
            v.ell(x + f * L * k, y - 100 - 50 * math.sin(k * math.pi * 0.7), r, r, (252, 252, 246), ow=1)


def draw_blocks(v, p, t):
    x, y, n, fl = p["x"], p["y"], int(round(p["n"])), p["fall"]
    s = 56
    for i in range(n):
        # each block flies a little further right and lower as the tower falls, spinning
        k = min(1.0, max(0.0, fl * 1.6 - i * 0.08))
        bx = x + k * (80 + i * 70) + math.sin(i * 2.3) * 20 * k
        by = (y - s * i - s / 2) * (1 - k) + (y - s / 2) * k - math.sin(k * math.pi) * (60 + i * 20)
        a = k * (1.5 + i * 0.7)
        c = BLOCK_COLS[i % len(BLOCK_COLS)]
        pts = rot_pts([(bx - s / 2, by - s / 2), (bx + s / 2, by - s / 2), (bx + s / 2, by + s / 2), (bx - s / 2, by + s / 2)], bx, by, a)
        v.poly(pts, c)
        v.ell(bx, by, 10, 10, _mix(c, (255, 255, 255), 0.4), ow=0)


def draw_rattle(v, p, t):
    x, y = p["x"], p["y"]
    v.line([(x, y), (x, y - 50)], 6, (240, 120, 160))
    v.ell(x, y - 66, 22, 22, (250, 210, 80))
    v.ell(x - 6, y - 72, 6, 6, (255, 240, 180), ow=0)


def set_barber(scale, W=2600, H=1080):
    """A bright barber shop: door + window (left), a long mirror wall with shelves, a waiting bench, style posters."""
    img = Image.new("RGB", (int(W * scale), int(H * scale)))
    d = ImageDraw.Draw(img)
    v = View(d, W / 2, H / 2, scale, img.width, img.height)
    _grad(img, (0, 0, img.width, int(FLOOR * scale)), (226, 244, 238), (204, 230, 222))
    v.rect(0, FLOOR - 260, W, FLOOR, (250, 250, 246), ow=0)                     # tiled lower wall
    for x in range(0, W, 52):
        v.line([(x, FLOOR - 260), (x, FLOOR)], 2, (220, 226, 226))
    for y in range(FLOOR - 260, FLOOR, 52):
        v.line([(0, y), (W, y)], 2, (220, 226, 226))
    v.rect(0, FLOOR - 270, W, FLOOR - 258, (60, 110, 220), ow=0)
    # checker floor
    for i, x in enumerate(range(0, W, 90)):
        for j, y in enumerate(range(FLOOR, H, 60)):
            v.rect(x, y, x + 90, y + 60, (40, 40, 48) if (i + j) % 2 else (240, 240, 240), ow=0)
    # door with glass and a window to the street
    v.rect(40, 380, 290, FLOOR, (90, 140, 200))
    v.rect(70, 410, 260, 640, (190, 226, 250), ow=2)
    v.ell(250, 680, 10, 10, (240, 200, 80))
    v.rect(360, 250, 760, 560, (250, 250, 246))
    v.rect(375, 265, 745, 545, (170, 216, 246), ow=2)
    for bx, bh in ((390, 120), (460, 180), (540, 90), (610, 150), (680, 110)):     # street buildings outside
        v.rect(bx, 545 - bh, bx + 60, 545, (200, 196, 210), ow=0)
    v.poly([(360, 250), (760, 250), (730, 200), (390, 200)], (220, 60, 70))       # awning
    for i in range(6):
        v.poly([(390 + i * 57, 200), (447 + i * 57, 200), (447 + i * 57, 250), (390 + i * 57, 250)],
               (220, 60, 70) if i % 2 else (250, 250, 250))
    # long mirror wall with shelves of bottles
    v.rect(980, 180, 2000, 600, (190, 200, 210))
    v.rect(1000, 200, 1980, 580, (214, 236, 246), ow=2)
    for x0 in (1100, 1500, 1800):
        v.poly([(x0, 220), (x0 + 60, 220), (x0 - 80, 560), (x0 - 140, 560)], (236, 248, 252), ow=0)
    v.rect(980, 610, 2000, 628, (150, 100, 60))
    rng = random.Random(9)
    for x in range(1000, 1980, 46):
        h = rng.randint(40, 80)
        c = rng.choice([(90, 170, 230), (240, 120, 120), (120, 200, 120), (250, 200, 80), (190, 130, 220)])
        v.rect(x, 610 - h, x + 28, 610, c, r=6)
        v.rect(x + 8, 610 - h - 14, x + 20, 610 - h, (240, 240, 244), ow=2)
    # style posters: faces with different hair, no words
    for i, (px, style) in enumerate(((2120, 0), (2300, 1), (2480, 2))):
        v.rect(px - 70, 240, px + 70, 420, (250, 250, 246))
        v.ell(px, 340, 40, 46, (240, 196, 160))
        if style == 0:
            v.poly([(px - 40, 330), (px + 40, 330), (px + 30, 290), (px - 30, 290)], (60, 40, 30))
        elif style == 1:
            for k in range(5):
                v.poly([(px - 36 + k * 18, 310), (px - 27 + k * 18, 270), (px - 18 + k * 18, 310)], (200, 140, 40))
        else:
            v.ell(px, 300, 46, 22, (150, 80, 160))
        v.ell(px - 14, 345, 5, 5, OUT, ow=0)
        v.ell(px + 14, 345, 5, 5, OUT, ow=0)
    # waiting bench and a plant
    v.rect(2080, FLOOR - 150, 2560, FLOOR - 120, (150, 100, 60))
    for lx in (2110, 2530):
        v.rect(lx - 10, FLOOR - 120, lx + 10, FLOOR, (120, 80, 50))
    v.poly([(860, FLOOR), (920, FLOOR), (930, FLOOR - 80), (850, FLOOR - 80)], (206, 110, 70))
    for a in (-0.6, -0.2, 0.2, 0.6):
        v.ell(890 + math.sin(a) * 70, FLOOR - 150 - math.cos(a) * 30, 22, 60, (70, 150, 80))
    img = img.filter(ImageFilter.SMOOTH)
    shade = Image.new("L", img.size, 0)
    ds = ImageDraw.Draw(shade)
    ds.rectangle([*v.p(0, FLOOR), *v.p(W, FLOOR + 24)], fill=60)
    ds.rectangle([*v.p(980, 628), *v.p(2000, 650)], fill=50)
    shade = shade.filter(ImageFilter.GaussianBlur(12 * scale))
    img = Image.composite(Image.new("RGB", img.size, (40, 40, 50)), img, shade)
    return img


def set_living(scale, W=2600, H=1080):
    """Bodo's cosy living room: front door (left), sofa and lamp, a big window with the evening sky, bookshelf, rug."""
    img = Image.new("RGB", (int(W * scale), int(H * scale)))
    d = ImageDraw.Draw(img)
    v = View(d, W / 2, H / 2, scale, img.width, img.height)
    _grad(img, (0, 0, img.width, int(FLOOR * scale)), (206, 226, 214), (184, 210, 196))
    for x in range(0, W, 120):                       # wallpaper: soft diamonds
        for y in range(40, FLOOR - 140, 120):
            v.poly([(x + 60, y - 18), (x + 78, y), (x + 60, y + 18), (x + 42, y)], (196, 218, 204), ow=0)
    v.rect(0, FLOOR - 26, W, FLOOR, (250, 250, 246), ow=0)        # skirting board
    # wooden floor boards
    _grad(img, (0, int(FLOOR * scale), img.width, img.height), (196, 140, 92), (160, 108, 66))
    for y in range(FLOOR + 30, H, 46):
        v.line([(0, y), (W, y)], 2, (150, 100, 60))
        off = (y // 46 % 3) * 140
        for x in range(off, W, 420):
            v.line([(x, y - 46), (x, y)], 2, (150, 100, 60))
    v.ell(1300, 990, 620, 70, (190, 90, 90), ow=2)              # rug
    v.ell(1300, 990, 560, 56, (220, 130, 110), ow=0)
    v.ell(1300, 990, 470, 40, (190, 90, 90), ow=0)
    # big window with an evening sky and moon
    v.rect(980, 170, 1620, 600, (250, 250, 246))
    _grad(img, (int(1000 * scale), int(190 * scale), int(1600 * scale), int(580 * scale)), (60, 70, 140), (240, 150, 120))
    v.ell(1460, 280, 46, 46, (255, 250, 220), ow=0)
    v.ell(1480, 268, 40, 40, (72, 78, 146), ow=0)
    for sx, sy in ((1080, 240), (1180, 300), (1300, 220), (1560, 380), (1120, 400)):
        v.ell(sx, sy, 4, 4, (255, 255, 230), ow=0)
    v.poly([(1000, 520), (1160, 440), (1320, 500), (1460, 430), (1600, 500), (1600, 580), (1000, 580)], (60, 60, 90), ow=0)
    v.line([(1300, 190), (1300, 580)], 10, (250, 250, 246))
    v.line([(1000, 385), (1600, 385)], 10, (250, 250, 246))
    v.rect(980, 170, 1620, 600, None)
    for cx0, cx1 in ((920, 1010), (1590, 1680)):     # curtains
        v.poly([(cx0, 140), (cx1, 140), (cx1 - 10, 640), (cx0 + 10, 650)], (230, 170, 80))
    v.rect(900, 130, 1700, 146, (150, 100, 60))
    # bookshelf (right) and pictures
    v.rect(2150, 260, 2470, FLOOR, (150, 100, 60))
    rng = random.Random(5)
    for sh in range(4):
        y0 = 290 + sh * 150
        v.rect(2170, y0 + 120, 2450, y0 + 132, (120, 80, 50))
        x = 2180
        while x < 2430:
            bw = rng.randint(18, 34)
            bh = rng.randint(80, 116)
            v.rect(x, y0 + 120 - bh, x + bw, y0 + 120, rng.choice([(220, 80, 80), (80, 150, 220), (240, 200, 70), (120, 190, 110), (190, 120, 210)]), ow=2)
            x += bw + 3
    for fx_, fy, fw, fh, c in ((470, 260, 160, 120, (250, 210, 120)), (700, 300, 110, 150, (150, 200, 240)), (1880, 280, 150, 110, (240, 160, 160))):
        v.rect(fx_, fy, fx_ + fw, fy + fh, (120, 80, 50))
        v.rect(fx_ + 10, fy + 10, fx_ + fw - 10, fy + fh - 10, c, ow=2)
        v.ell(fx_ + fw / 2, fy + fh * 0.6, fw * 0.25, fh * 0.15, (110, 170, 110), ow=0)
    # a pot plant
    v.poly([(2560, FLOOR), (2620, FLOOR), (2630, FLOOR - 80), (2550, FLOOR - 80)], (206, 110, 70))
    for a in (-0.6, -0.2, 0.2, 0.6):
        v.ell(2590 + math.sin(a) * 70, FLOOR - 150 - math.cos(a) * 30, 22, 60, (70, 150, 80))
    img = img.filter(ImageFilter.SMOOTH)
    shade = Image.new("L", img.size, 0)
    ds = ImageDraw.Draw(shade)
    ds.rectangle([*v.p(0, FLOOR), *v.p(W, FLOOR + 24)], fill=60)
    shade = shade.filter(ImageFilter.GaussianBlur(12 * scale))
    img = Image.composite(Image.new("RGB", img.size, (60, 30, 20)), img, shade)
    return img


def set_garden(scale, W=2600, H=1080):
    """A sunny garden: Bodo's house (left), his tired old fence (a prop), the neighbour's spotless house and white fence (right)."""
    img = Image.new("RGB", (int(W * scale), int(H * scale)))
    d = ImageDraw.Draw(img)
    v = View(d, W / 2, H / 2, scale, img.width, img.height)
    _grad(img, (0, 0, img.width, int(760 * scale)), (120, 196, 250), (214, 238, 255))
    v.ell(1180, 130, 70, 70, (255, 226, 90), ow=0)
    for i in range(12):
        a = i / 12 * math.tau
        v.line([(1180 + math.cos(a) * 90, 130 + math.sin(a) * 90), (1180 + math.cos(a) * 120, 130 + math.sin(a) * 120)], 6, (255, 226, 90))
    for cx, cy, s in ((760, 150, 1.0), (1600, 90, 0.8), (1950, 210, 0.7), (300, 70, 0.6)):
        for dx, dy, r in ((-70, 10, 50), (0, -15, 70), (75, 8, 55), (0, 25, 60)):
            v.ell(cx + dx * s, cy + dy * s, r * s, r * s * 0.8, (255, 255, 255), ow=0)
    v.poly([(0, 760)] + [(x, 640 - 60 * math.sin(x / 380) - 30 * math.sin(x / 150)) for x in range(0, W + 1, 40)] + [(W, 760)],
           (150, 206, 130), ow=0)
    v.rect(0, 700, W, 860, (124, 190, 110), ow=0)
    # trees behind the fences
    for tx, r in ((700, 150), (1560, 120), (1930, 170)):
        v.rect(tx - 18, 520, tx + 18, 800, (130, 86, 56))
        for dx, dy, rr in ((-r * 0.5, 0, r * 0.7), (r * 0.5, -10, r * 0.7), (0, -r * 0.5, r * 0.8)):
            v.ell(tx + dx, 470 + dy, rr, rr * 0.9, (80, 160, 80))
    # hedge behind Bodo's fence
    v.rect(560, 640, 1880, 860, (70, 140, 70), ow=0)
    for x in range(560, 1880, 70):
        v.ell(x + 35, 645, 45, 30, (80, 156, 80), ow=0)
    # Bodo's house: warm siding, a window with curtains, roof eaves
    v.rect(0, 210, 580, FLOOR, (250, 222, 160))
    for y in range(240, FLOOR, 34):
        v.line([(0, y), (580, y)], 2, (226, 192, 130))
    v.poly([(-40, 230), (620, 230), (520, 110), (-40, 110)], (196, 86, 70))
    v.rect(330, 340, 520, 540, (250, 250, 246))
    v.rect(342, 352, 508, 528, (170, 220, 250), ow=2)
    v.line([(425, 352), (425, 528)], 6, (250, 250, 246))
    v.poly([(342, 352), (390, 352), (360, 528), (342, 528)], (240, 120, 110), ow=2)
    v.rect(320, 540, 530, 556, (230, 230, 226))
    v.rect(80, FLOOR - 16, 330, FLOOR, (180, 180, 186))       # door step
    # the neighbour's spotless house and white fence
    v.rect(2040, 250, W + 20, FLOOR, (236, 242, 250))
    for y in range(280, FLOOR, 30):
        v.line([(2040, y), (W + 20, y)], 2, (212, 222, 236))
    v.poly([(2000, 270), (W + 40, 270), (W + 40, 130), (2140, 130)], (70, 96, 150))
    for wx in (2140, 2400):
        v.rect(wx, 380, wx + 150, 540, (250, 250, 246))
        v.rect(wx + 10, 390, wx + 140, 530, (170, 220, 250), ow=2)
        v.rect(wx - 10, 540, wx + 160, 580, (170, 110, 80))
        for i in range(6):
            v.ell(wx + 5 + i * 28, 534, 14, 14, ((255, 110, 150), (255, 214, 60))[i % 2], ow=1.5)
    for tx in (1980, W - 40):           # topiary balls
        v.rect(tx - 8, 760, tx + 8, 860, (130, 86, 56))
        v.ell(tx, 720, 70, 70, (60, 150, 70))
    fx0 = 1880
    v.rect(fx0, FLOOR - 240 * 0.74 - 12, W + 10, FLOOR - 240 * 0.74 + 12, (250, 250, 250))
    v.rect(fx0, FLOOR - 240 * 0.28 - 12, W + 10, FLOOR - 240 * 0.28 + 12, (250, 250, 250))
    for x in range(fx0, W, 62):
        px = x + 25
        v.poly([(px - 25, FLOOR), (px + 25, FLOOR), (px + 25, FLOOR - 240), (px, FLOOR - 266), (px - 25, FLOOR - 240)], (255, 255, 255))
        v.line([(px - 12, FLOOR - 30), (px - 12, FLOOR - 200)], 4, (230, 236, 246))
    # lawn with mowing stripes, a stone path to the door, flowers along the fences
    _grad(img, (0, int(860 * scale), img.width, img.height), (116, 196, 96), (84, 160, 70))
    for i, x in enumerate(range(0, W, 160)):
        if i % 2:
            v.rect(x, 870, x + 160, H, (106, 186, 90), ow=0)
    for i, (sx, sy) in enumerate(((210, 940), (250, 1000), (200, 1055))):
        v.ell(sx, sy, 70 - i * 4, 22, (206, 200, 190), ow=2)
    rng = random.Random(8)
    for x in range(600, W, 46):
        if 1840 < x < 1890:
            continue
        v.line([(x, FLOOR + 4), (x + 4, FLOOR - 30)], 4, (60, 150, 70))
        v.ell(x + 4, FLOOR - 34, 9, 9, rng.choice([(255, 110, 150), (255, 214, 60), (190, 130, 255), (255, 255, 255)]), ow=1.5)
    for _ in range(140):
        gx, gy = rng.uniform(0, W), rng.uniform(910, H)
        v.line([(gx, gy), (gx + rng.uniform(-6, 6), gy - 16)], 3, (70, 150, 60))
    img = img.filter(ImageFilter.SMOOTH)
    shade = Image.new("L", img.size, 0)
    ds = ImageDraw.Draw(shade)
    ds.rectangle([*v.p(560, FLOOR - 6), *v.p(W, FLOOR + 26)], fill=70)
    ds.rectangle([*v.p(0, FLOOR - 4), *v.p(580, FLOOR + 22)], fill=60)
    shade = shade.filter(ImageFilter.GaussianBlur(12 * scale))
    img = Image.composite(Image.new("RGB", img.size, (30, 60, 20)), img, shade)
    return img


def _grad(img, box, top, bottom):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    for y in range(int(y0), int(y1)):
        k = (y - y0) / max(1, y1 - y0)
        d.line([(x0, y), (x1, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(top, bottom)))


def set_kitchen(scale, W=2600, H=1080):
    """The kitchen: door (left), fridge, window, calendar wall, counter with shelf, space for the oven (right)."""
    img = Image.new("RGB", (int(W * scale), int(H * scale)))
    d = ImageDraw.Draw(img)
    v = View(d, W / 2, H / 2, scale, img.width, img.height)
    _grad(img, (0, 0, img.width, int(FLOOR * scale)), (255, 236, 210), (250, 214, 176))
    rng = random.Random(3)
    for x in range(0, W, 60):  # wallpaper: soft vertical stripes with small dots
        v.rect(x, 0, x + 26, FLOOR - 120, (252, 226, 196), ow=0)
        for y in range(40, FLOOR - 150, 90):
            v.ell(x + 43, y + (x // 60 % 2) * 45, 4, 4, (240, 196, 160), ow=0)
    v.rect(0, FLOOR - 120, W, FLOOR, (226, 150, 110), ow=0)                 # wainscot
    v.line([(0, FLOOR - 120), (W, FLOOR - 120)], 6, (190, 116, 80))
    # floor: checker tiles with a soft fade
    for i, x in enumerate(range(-60, W + 60, 90)):
        for j, y in enumerate(range(FLOOR, H, 60)):
            col = (236, 228, 214) if (i + j) % 2 == 0 else (196, 120, 96)
            v.poly([(x + j * 14, y), (x + 90 + j * 14, y), (x + 90 + (j + 1) * 14, y + 60), (x + (j + 1) * 14, y + 60)], col, ow=0)
    v.line([(0, FLOOR), (W, FLOOR)], 5, (140, 86, 60))
    # window with sky, sun, a tree and curtains
    wx0, wy0, wx1, wy1 = 1080, 150, 1420, 470
    v.rect(wx0 - 14, wy0 - 14, wx1 + 14, wy1 + 14, (250, 250, 246))
    _grad(img, (int(v.p(wx0, 0)[0]), int(v.p(0, wy0)[1]), int(v.p(wx1, 0)[0]), int(v.p(0, wy1)[1])), (120, 190, 250), (200, 236, 255))
    v.ell(wx1 - 70, wy0 + 70, 40, 40, (255, 236, 150), ow=0)
    v.ell(wx0 + 90, wy1 - 40, 110, 70, (110, 190, 110), ow=0)
    v.ell(wx0 + 220, wy1 - 20, 90, 50, (90, 170, 96), ow=0)
    v.line([((wx0 + wx1) / 2, wy0), ((wx0 + wx1) / 2, wy1)], 10, (250, 250, 246))
    v.line([(wx0, (wy0 + wy1) / 2), (wx1, (wy0 + wy1) / 2)], 10, (250, 250, 246))
    for sx in (-1, 1):
        cx = wx0 - 30 if sx < 0 else wx1 + 30
        v.poly([(cx - 40, wy0 - 40), (cx + 40, wy0 - 40), (cx + 30 * sx, wy1 + 40), (cx - 45 * sx, wy1 + 40)], (240, 110, 110))
    v.rect(wx0 - 90, wy0 - 52, wx1 + 90, wy0 - 36, (176, 110, 64), r=6)
    # fridge
    v.rect(330, FLOOR - 520, 560, FLOOR, (226, 240, 248), r=22)
    v.line([(330, FLOOR - 330), (560, FLOOR - 330)], 4, OUT)
    v.rect(520, FLOOR - 480, 534, FLOOR - 370, (170, 180, 190), r=6)
    v.rect(520, FLOOR - 300, 534, FLOOR - 160, (170, 180, 190), r=6)
    for i, c in enumerate([(255, 90, 120), (90, 200, 255), (255, 214, 60)]):   # magnets / a child's drawing
        v.rect(370 + i * 40, FLOOR - 470 + (i % 2) * 20, 400 + i * 40, FLOOR - 440 + (i % 2) * 20, c, r=6, ow=2)
    v.rect(420, FLOOR - 420, 500, FLOOR - 350, (252, 250, 246), ow=2)
    v.ell(460, FLOOR - 395, 14, 14, (255, 196, 40), ow=0)
    # counter + backsplash + shelf
    cx0, cx1, top = 780, 1900, 700
    for x in range(cx0, cx1, 40):
        for y in range(top - 130, top, 40):
            v.rect(x + 2, y + 2, x + 38, y + 38, (236, 246, 250) if (x // 40 + y // 40) % 2 else (214, 236, 244), ow=0)
    v.rect(cx0 - 20, top, cx1 + 20, top + 26, (176, 120, 80))
    v.rect(cx0, top + 26, cx1, FLOOR, (110, 170, 160))
    for i in range(5):
        x = cx0 + 20 + i * (cx1 - cx0 - 40) / 5
        v.rect(x + 8, top + 50, x + (cx1 - cx0 - 40) / 5 - 8, FLOOR - 20, (124, 186, 176), r=8)
        v.rect(x + (cx1 - cx0 - 40) / 10 - 20, top + 80, x + (cx1 - cx0 - 40) / 10 + 20, top + 92, (230, 230, 236), r=4, ow=2)
    v.rect(1450, 418, 1780, 432, (176, 120, 80))                                # high shelf
    for bx in (1480, 1750):
        v.poly([(bx - 8, 432), (bx + 8, 432), (bx + 2, 470), (bx - 2, 470)], (150, 92, 52), ow=2)
    for i, c in enumerate([(240, 120, 80), (90, 160, 230)]):                    # jars on the shelf
        v.rect(1690 + i * 40, 360, 1722 + i * 40, 418, c, r=6)
    # a plant and a picture frame
    v.rect(2420, 260, 2560, 380, (250, 250, 246))
    v.rect(2432, 272, 2548, 368, (160, 210, 240), ow=2)
    v.ell(2490, 340, 40, 20, (110, 190, 110), ow=0)
    img = img.filter(ImageFilter.SMOOTH)
    # soft shadow under the counter top and a warm vignette
    shade = Image.new("L", img.size, 0)
    ds = ImageDraw.Draw(shade)
    ds.rectangle([*v.p(cx0, top + 26), *v.p(cx1, top + 60)], fill=70)
    ds.rectangle([*v.p(0, FLOOR), *v.p(W, FLOOR + 30)], fill=60)
    shade = shade.filter(ImageFilter.GaussianBlur(12 * scale))
    img = Image.composite(Image.new("RGB", img.size, (60, 30, 20)), img, shade)
    return img


SETS = {"kitchen": set_kitchen, "garden": set_garden, "living": set_living, "barber": set_barber, "supermarket": set_supermarket, "snow": set_snow, "park": set_park, "laundromat": set_laundromat, "street": set_street, "gym": set_gym, "beach": set_beach}
