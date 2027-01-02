"""Code-drawn racer characters for world-studio, side view, facing right, with a running cycle.

Every racer is an original flat cartoon drawn with PIL: no emoji fonts, no stock art, no licensed characters.
`sprite(rig, phase, height)` returns an RGBA image whose right edge is the racer's nose (the point that crosses
the finish line). Rigs are dicts built by `RIGS[name]()`; add a new animal or vehicle by adding a function.

Body plans:  quad  - four-legged runner (cats, dogs, antelopes, horses, elephants, bears)
             biped - two legs (human sprinter, ostrich)
"""
import math
import random

from PIL import Image, ImageDraw

OUT = (34, 28, 30)          # outline colour
W, H = 520, 360             # drawing canvas (supersampled), ground at GY
GY = 330
SS = 2                      # extra supersampling before the final resize


def _c(rgb, k):
    """Darker (k<1) or lighter (k>1) version of a colour."""
    if k <= 1:
        return tuple(int(v * k) for v in rgb)
    return tuple(int(v + (255 - v) * (k - 1)) for v in rgb)


class Pen:
    def __init__(self, d, s, ox=0, oy=0):
        self.d, self.s, self.ox, self.oy = d, s, ox, oy

    def p(self, x, y):
        return (self.ox + x * self.s, self.oy + y * self.s)

    def ell(self, cx, cy, rx, ry, fill, ow=4, rot=0):
        if rot:
            pts = [self.p(cx + rx * math.cos(a) * math.cos(rot) - ry * math.sin(a) * math.sin(rot),
                          cy + rx * math.cos(a) * math.sin(rot) + ry * math.sin(a) * math.cos(rot))
                   for a in [i * math.tau / 40 for i in range(40)]]
            self.d.polygon(pts, fill=fill, outline=OUT, width=int(ow * self.s))
        else:
            self.d.ellipse([self.p(cx - rx, cy - ry), self.p(cx + rx, cy + ry)], fill=fill, outline=OUT,
                           width=int(ow * self.s))

    def poly(self, pts, fill, ow=4):
        self.d.polygon([self.p(*q) for q in pts], fill=fill, outline=OUT if ow else None, width=int(ow * self.s))

    def limb(self, pts, w, fill, ow=4):
        """A thick rounded line through pts with an outline."""
        P = [self.p(*q) for q in pts]
        ws, os_ = w * self.s, (w + 2 * ow) * self.s
        for width, col in ((os_, OUT), (ws, fill)):
            self.d.line(P, fill=col, width=int(width), joint="curve")
            for q in (P[0], P[-1]):
                r = width / 2
                self.d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=col)

    def dot(self, x, y, r, fill):
        self.d.ellipse([self.p(x - r, y - r), self.p(x + r, y + r)], fill=fill)


def _leg(hx, hy, up, low, a1, a2):
    """Hip at (hx,hy); upper leg angle a1 from straight down (+ = forward), knee bend a2. Returns 3 points."""
    kx, ky = hx + up * math.sin(a1), hy + up * math.cos(a1)
    fx, fy = kx + low * math.sin(a1 + a2), ky + low * math.cos(a1 + a2)
    return [(hx, hy), (kx, ky), (fx, fy)]


# ---------------------------------------------------------------- quadruped
def _quad(pen, r, ph):
    s = r["size"]
    bl, bh, leg = r["body_len"] * s, r["body_h"] * s, r["leg"] * s
    gait = math.tau * ph
    bob = r.get("bob", 8) * s * math.sin(2 * gait)
    flex = r.get("flex", 0.0) * math.sin(gait)          # spine stretch (cheetah, greyhound)
    cx, cy = W * 0.46, GY - leg * 0.98 - bh * 0.45 + bob
    sx, hx = cx + bl * (0.34 + flex * 0.08), cx - bl * (0.34 + flex * 0.08)
    up, low = leg * 0.52, leg * 0.56
    sw = r.get("swing", 0.75)
    col, belly, dark = r["color"], r.get("belly", _c(r["color"], 1.3)), _c(r["color"], 0.72)
    lw = r.get("leg_w", 16) * s

    def legs(far):
        k = 0.12 if far else 0.0
        c = dark if far else col
        # rotary gallop: rear pair then front pair, near/far slightly apart
        a = sw * math.sin(gait + k * math.tau)
        rear = _leg(hx, cy + bh * 0.15, up, low, -a, max(0, -a) * 0.9 + 0.15)
        b = sw * math.sin(gait + math.pi * 0.95 + k * math.tau)
        front = _leg(sx, cy + bh * 0.1, up, low, b, -max(0, b) * 0.9 - 0.1)
        for pts, th in ((rear, 2.0), (front, 1.5)):
            pen.limb(pts[1:], lw, c)
            pen.limb(pts[:2], lw * th, c)            # thicker thigh / upper arm

    # tail (behind everything)
    tl = r.get("tail", 90) * s
    tw = math.sin(gait * 1.0) * 0.35
    tpts = [(hx - bl * 0.12, cy - bh * 0.15)]
    for i in range(1, 6):
        t = i / 5
        tpts.append((tpts[0][0] - tl * t, tpts[0][1] - tl * 0.25 * t + math.sin(t * 2.5 + tw * 3) * tl * 0.18
                     + r.get("tail_droop", 0) * tl * t * t))
    pen.limb(tpts, r.get("tail_w", 7) * s, col)
    if r.get("tail_tip"):
        pen.dot(*tpts[-1], r.get("tail_w", 7) * s * 0.9, r["tail_tip"])
    legs(True)
    # mane behind head (lion)
    nx, ny = sx + bl * 0.18, cy - bh * 0.35
    hd = r.get("head", 30) * s
    neck_len = r.get("neck", 40) * s
    na = r.get("neck_ang", 0.65)                          # 0 = neck straight up, 1.57 = straight forward
    hxh, hyh = nx + neck_len * math.sin(na) * 0.95, ny - neck_len * math.cos(na) * 0.95 + bob * 0.2
    if r.get("mane"):
        pen.ell(hxh - hd * 0.35, hyh + hd * 0.15, hd * 1.55, hd * 1.6, r["mane"])
    # body
    pen.ell(cx, cy, bl * 0.56, bh * 0.5, col)
    pen.poly([(cx - bl * 0.45, cy + bh * 0.12), (cx + bl * 0.42, cy + bh * 0.12), (cx + bl * 0.3, cy + bh * 0.44),
              (cx - bl * 0.3, cy + bh * 0.44)], belly, ow=0)
    if r.get("stripe"):  # side band (springbok)
        pen.poly([(cx - bl * 0.48, cy + bh * 0.02), (cx + bl * 0.45, cy + bh * 0.02), (cx + bl * 0.42, cy + bh * 0.14),
                  (cx - bl * 0.46, cy + bh * 0.14)], r["stripe"], ow=0)
    rng = random.Random(r.get("seed", 1))
    for _ in range(r.get("spots", 0)):
        a, d = rng.uniform(0, math.tau), rng.uniform(0, 0.85)
        pen.dot(cx + math.cos(a) * bl * 0.5 * d, cy + math.sin(a) * bh * 0.38 * d - bh * 0.05, 4.2 * s, _c(col, 0.35))
    if r.get("rump"):  # white rump patch (pronghorn)
        pen.ell(hx - bl * 0.08, cy, bl * 0.12, bh * 0.3, r["rump"], ow=0)
    # body outline again so belly / spots sit inside a clean edge
    pen.ell(cx, cy, bl * 0.56, bh * 0.5, None)
    # neck + head
    pen.limb([(nx - bl * 0.08, ny + bh * 0.2), (hxh - hd * 0.3, hyh + hd * 0.2)], r.get("neck_w", 30) * s, col)
    if r.get("mane") and r.get("mane_front", True):
        pen.ell(hxh - hd * 0.2, hyh, hd * 1.2, hd * 1.25, r["mane"])
    if r.get("ear_big"):  # elephant ear
        pen.ell(hxh - hd * 0.6, hyh + hd * 0.25, hd * 0.75, hd * 1.0, _c(col, 0.88))
    pen.ell(hxh, hyh, hd, hd * 0.85, col)
    sn = r.get("snout", 0.9)
    pen.ell(hxh + hd * sn, hyh + hd * 0.28, hd * 0.62, hd * 0.45, r.get("muzzle", col))
    if r.get("trunk"):
        t0 = (hxh + hd * 0.9, hyh + hd * 0.3)
        sway = math.sin(gait) * 0.25
        pen.limb([t0, (t0[0] + hd * 0.6, t0[1] + hd * 0.9), (t0[0] + hd * (0.75 + sway), t0[1] + hd * 1.8)], hd * 0.42, col)
        pen.limb([(hxh + hd * 0.7, hyh + hd * 0.6), (hxh + hd * 1.35, hyh + hd * 0.9)], hd * 0.16, (250, 246, 232), ow=3)
    pen.dot(hxh + hd * (sn + 0.55), hyh + hd * 0.18, hd * 0.12, OUT)                          # nose
    pen.dot(hxh + hd * 0.32, hyh - hd * 0.22, hd * 0.16, (255, 255, 255))                     # eye white
    pen.dot(hxh + hd * 0.36, hyh - hd * 0.22, hd * 0.09, OUT)                                 # pupil
    if r.get("tear"):  # cheetah tear line
        pen.limb([(hxh + hd * 0.38, hyh - hd * 0.1), (hxh + hd * 0.6, hyh + hd * 0.55)], 3.2 * s, OUT, ow=0)
    for ex in (-0.35, -0.05):  # ears
        if r.get("ear_big"):
            break
        e = r.get("ear", "round")
        bx, by = hxh + hd * ex, hyh - hd * 0.7
        if e == "point":
            pen.poly([(bx - hd * 0.2, by + hd * 0.1), (bx + hd * 0.05, by - hd * 0.55), (bx + hd * 0.25, by + hd * 0.1)], col)
        elif e == "fold":
            pen.poly([(bx - hd * 0.2, by + hd * 0.05), (bx - hd * 0.55, by - hd * 0.05), (bx - hd * 0.1, by + hd * 0.25)], col)
        else:
            pen.ell(bx, by, hd * 0.22, hd * 0.22, col)
    h = r.get("horns")
    if h == "prong":
        bx, by = hxh - hd * 0.1, hyh - hd * 0.75
        pen.limb([(bx, by), (bx - hd * 0.05, by - hd * 0.7), (bx - hd * 0.3, by - hd * 0.95)], 6 * s, OUT, ow=0)
        pen.limb([(bx, by - hd * 0.35), (bx + hd * 0.25, by - hd * 0.5)], 5 * s, OUT, ow=0)
    elif h == "lyre":
        bx, by = hxh - hd * 0.05, hyh - hd * 0.75
        pen.limb([(bx, by), (bx - hd * 0.25, by - hd * 0.55), (bx - hd * 0.1, by - hd * 1.0), (bx - hd * 0.3, by - hd * 1.2)],
                 5 * s, OUT, ow=0)
    if r.get("face_mask"):  # white face blaze
        pen.ell(hxh + hd * 0.5, hyh + hd * 0.05, hd * 0.25, hd * 0.5, r["face_mask"], ow=0)
    legs(False)


# ---------------------------------------------------------------- biped
def _biped(pen, r, ph):
    s = r["size"]
    gait = math.tau * ph
    leg = r["leg"] * s
    bob = 6 * s * abs(math.sin(gait))
    if r["kind"] == "human":
        hip = (W * 0.5, GY - leg * 1.0 - bob)
        torso = r["torso"] * s
        lean = 0.22
        sh = (hip[0] + torso * math.sin(lean), hip[1] - torso * math.cos(lean))
        skin, kit, kit2 = r["skin"], r["kit"], r.get("kit2", (250, 250, 250))
        up, low = leg * 0.5, leg * 0.53
        lw = 19 * s

        def leg_(phase, c):
            a = 0.85 * math.sin(phase)
            knee = 0.2 + 1.3 * max(0, -math.sin(phase + 0.6))
            pts = _leg(hip[0], hip[1], up, low, a, -knee)
            pen.limb(pts, lw, c)
            fx, fy = pts[2]
            pen.limb([(fx - 4 * s, fy), (fx + 16 * s, fy + 2 * s)], 10 * s, kit2)

        def arm(phase, c):
            a = -0.9 * math.sin(phase)
            ex, ey = sh[0] + 30 * s * math.sin(a), sh[1] + 30 * s * math.cos(a)
            hx_, hy_ = ex + 28 * s * math.sin(a + 1.5), ey + 28 * s * math.cos(a + 1.5)
            pen.limb([sh, (ex, ey), (hx_, hy_)], 15 * s, c)

        arm(gait + math.pi, _c(skin, 0.8))
        leg_(gait + math.pi, _c(skin, 0.8))
        pen.limb([hip, sh], 44 * s, kit)                                     # torso / vest
        pen.limb([(hip[0] - 6 * s, hip[1] + 4 * s), (hip[0] + 10 * s, hip[1] + 4 * s)], 30 * s, kit2)  # shorts
        hd = 19 * s
        hcx, hcy = sh[0] + 14 * s, sh[1] - 26 * s
        pen.limb([sh, (hcx - 4 * s, hcy + 10 * s)], 12 * s, skin)
        pen.ell(hcx, hcy, hd, hd * 1.05, skin)
        pen.poly([(hcx - hd, hcy - hd * 0.2), (hcx - hd * 0.6, hcy - hd * 1.05), (hcx + hd * 0.7, hcy - hd * 0.95),
                  (hcx + hd * 0.5, hcy - hd * 0.55), (hcx - hd * 0.2, hcy - hd * 0.5)], r.get("hair", (40, 30, 28)), ow=3)
        pen.dot(hcx + hd * 0.5, hcy - hd * 0.1, hd * 0.12, OUT)
        leg_(gait, skin)
        arm(gait, skin)
        return
    # ostrich
    col, neckc = r["color"], r.get("neck_c", (230, 170, 160))
    body = (W * 0.45, GY - leg * 1.02 - bob)
    up, low = leg * 0.45, leg * 0.6

    def leg_(phase, c):
        a = 0.8 * math.sin(phase)
        knee = 0.3 + 1.2 * max(0, -math.sin(phase + 0.5))
        pts = _leg(body[0] + 10 * s, body[1] + 20 * s, up, low, a, knee * 0.9 - 0.2)  # bird knee bends backward
        pen.limb(pts, 11 * s, c)
        fx, fy = pts[2]
        pen.limb([(fx - 6 * s, fy), (fx + 18 * s, fy)], 8 * s, c)

    leg_(gait + math.pi, _c(neckc, 0.75))
    for i, a in enumerate((-0.5, -0.1, 0.3)):  # tail plumes
        pen.ell(body[0] - 70 * s, body[1] - 18 * s + i * 14 * s, 28 * s, 14 * s, (250, 248, 240), rot=a)
    pen.ell(body[0], body[1], 80 * s, 50 * s, col)
    pen.ell(body[0] + 5 * s, body[1] - 5 * s, 55 * s, 26 * s, _c(col, 1.25), ow=0, rot=-0.15)  # wing
    sway = math.sin(gait * 2) * 6 * s
    top = (body[0] + 95 * s + sway, body[1] - 150 * s)
    pen.limb([(body[0] + 55 * s, body[1] - 15 * s), (body[0] + 85 * s, body[1] - 80 * s), top], 13 * s, neckc)
    pen.ell(top[0], top[1], 17 * s, 14 * s, neckc)
    pen.poly([(top[0] + 12 * s, top[1] - 4 * s), (top[0] + 34 * s, top[1] + 2 * s), (top[0] + 12 * s, top[1] + 7 * s)],
             (240, 200, 120), ow=3)
    pen.dot(top[0] + 4 * s, top[1] - 4 * s, 4 * s, OUT)
    leg_(gait, neckc)


# ---------------------------------------------------------------- rigs
RIGS = {
    "cheetah": lambda: dict(vis=0.9, plan="quad", neck_ang=1.25, size=1.0, body_len=230, body_h=72, leg=118, color=(232, 178, 82), belly=(250, 236, 205),
                            spots=26, tear=True, tail=120, tail_w=8, tail_tip=(40, 32, 30), flex=1.0, swing=0.95, head=30,
                            snout=0.55, muzzle=(248, 232, 200), ear="round", leg_w=15, seed=3, cycle_m=6.8),
    "pronghorn": lambda: dict(plan="quad", neck_ang=0.7, size=0.95, body_len=200, body_h=80, leg=125, color=(196, 128, 70), belly=(250, 246, 236),
                              rump=(250, 246, 236), horns="prong", tail=20, tail_w=8, head=26, snout=0.95, ear="point",
                              leg_w=12, swing=0.8, neck=46, neck_w=22, face_mask=(250, 246, 236), cycle_m=6.0),
    "springbok": lambda: dict(plan="quad", neck_ang=0.7, size=0.9, body_len=195, body_h=76, leg=122, color=(200, 140, 80), belly=(252, 248, 240),
                              stripe=(110, 62, 40), horns="lyre", tail=26, tail_w=6, tail_tip=(40, 32, 30), head=25, snout=0.95,
                              ear="point", leg_w=11, swing=0.8, neck=44, neck_w=20, face_mask=(252, 248, 240), cycle_m=5.8),
    "greyhound": lambda: dict(vis=0.72, plan="quad", neck_ang=1.05, size=0.8, body_len=210, body_h=64, leg=120, color=(150, 152, 160), belly=(196, 198, 205),
                              tail=110, tail_w=6, tail_droop=0.6, flex=0.9, swing=0.95, head=24, snout=1.25, ear="fold",
                              leg_w=12, neck=40, neck_w=20, cycle_m=5.2),
    "lion": lambda: dict(vis=1.0, plan="quad", neck_ang=1.0, size=1.05, body_len=230, body_h=88, leg=110, color=(214, 160, 82), belly=(236, 200, 140),
                         mane=(150, 82, 38), tail=110, tail_w=8, tail_tip=(120, 64, 30), head=30, snout=0.6,
                         muzzle=(240, 214, 170), ear="round", leg_w=18, swing=0.8, flex=0.4, cycle_m=4.6),
    "horse": lambda: dict(vis=1.1, plan="quad", neck_ang=0.75, size=1.1, body_len=230, body_h=92, leg=130, color=(126, 74, 44), belly=(140, 84, 52),
                          tail=80, tail_w=16, tail_droop=0.8, head=28, snout=1.3, ear="point", leg_w=16, swing=0.75,
                          neck=60, neck_w=32, mane=None, face_mask=(245, 240, 230), cycle_m=7.0),
    "elephant": lambda: dict(vis=1.25, plan="quad", neck_ang=1.1, size=1.25, body_len=210, body_h=130, leg=92, color=(150, 150, 158), belly=(165, 165, 172),
                             tail=50, tail_w=6, head=46, snout=0.5, trunk=True, ear_big=True, leg_w=34, swing=0.42, bob=4,
                             neck=18, neck_w=56, cycle_m=2.4),
    "bear": lambda: dict(vis=1.0, plan="quad", neck_ang=1.2, size=1.1, body_len=220, body_h=104, leg=96, color=(116, 78, 50), belly=(128, 88, 58),
                         tail=14, tail_w=10, head=34, snout=0.8, muzzle=(170, 130, 96), ear="round", leg_w=26, swing=0.6,
                         neck=24, neck_w=46, cycle_m=3.6),
    "human": lambda: dict(vis=1.0, plan="biped", kind="human", size=1.0, leg=150, torso=78, skin=(176, 120, 84), kit=(230, 60, 60),
                          kit2=(30, 40, 70), cycle_m=4.8),
    "ostrich": lambda: dict(vis=1.15, plan="biped", kind="ostrich", size=1.0, leg=150, color=(44, 40, 42), neck_c=(222, 168, 150),
                            cycle_m=8.0),
}


def sprite(rig, phase, height):
    """RGBA sprite of `rig` at running phase 0..1, scaled so the canvas is `height` px tall, trimmed to the drawing.
    Returns (image, nose_x) where nose_x is the rightmost drawn pixel column (the finish-line point)."""
    big = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    pen = Pen(ImageDraw.Draw(big), SS)
    (_quad if rig["plan"] == "quad" else _biped)(pen, rig, phase % 1.0)
    k = height / H
    img = big.resize((max(1, int(W * k)), max(1, int(H * k))), Image.LANCZOS)
    bbox = img.getbbox() or (0, 0, img.width, img.height)
    return img, bbox[2]


def cycle(rig, height, frames=16):
    """Pre-drawn running cycle: list of (image, nose_x)."""
    return [sprite(rig, i / frames, height) for i in range(frames)]


if __name__ == "__main__":  # contact sheet of every rig: python racers.py out.png
    import sys
    names = list(RIGS)
    sheet = Image.new("RGB", (4 * 360, ((len(names) + 3) // 4) * 2 * 260), (236, 226, 200))
    for i, n in enumerate(names):
        for j, ph in enumerate((0.0, 0.5)):
            im, _ = sprite(RIGS[n](), ph, 250)
            x, y = (i % 4) * 360, ((i // 4) * 2 + j) * 260
            sheet.paste(im, (x, y), im)
            ImageDraw.Draw(sheet).text((x + 8, y + 6), f"{n} {ph}", fill=(0, 0, 0))
    sheet.save(sys.argv[1] if len(sys.argv) > 1 else "racers_sheet.png")
