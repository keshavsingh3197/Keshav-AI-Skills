"""Toon rig for the silent comedy series: original cartoon characters with jointed bendy limbs, squash and stretch,
an expressive face (brows, eyes, pupils, mouth, blush, sweat) and procedural walk / run / tiptoe / sneak cycles.

Everything is drawn with PIL on a 2x supersampled sprite, then scaled down: smooth edges, bold outlines, flat colours
with one shade tone, the face style of safety-kahaani (big round eyes) but a full skeleton built for physical acting.

    state = dict(pose=POSES["shock"], expr=EXPRS["surprised"], facing=1, cycle=None, phase=0, sx=1, sy=1, rot=0, t=0)
    img, anchor, joints = draw(CHARS["bodo"], state, height_px)

`joints` gives the hand, head and feet positions (relative to the anchor = point between the feet) so props can be held.
Characters are data (CHARS); poses (POSES) and expressions (EXPRS) are dicts that blend with `mix`.
"""
import math

from PIL import Image, ImageDraw

OUT = (32, 24, 28)
SS = 2

# ---------------------------------------------------------------- characters (original designs)
CHARS = {
    # Bodo: round, curious, clumsy and proud. Green pom-pom beanie, mustard jumper, navy trousers, red sneakers.
    "bodo": dict(skin=(244, 196, 160), skin_sh=(222, 166, 130), hat=(46, 160, 110), hat2=(250, 246, 236),
                 top=(240, 178, 52), top_sh=(214, 148, 32), stripe=(250, 236, 200), legs=(52, 62, 112),
                 shoes=(214, 52, 52), sole=(250, 246, 236), hair=(120, 72, 44), body_w=0.34, head_r=0.19,
                 nose=(236, 140, 120), cheek=(255, 150, 150), build="round"),
    # Lulu: the neighbour's girl, small, quick and very honest. Purple dress, two puffs of hair, yellow shoes.
    "lulu": dict(skin=(150, 98, 70), skin_sh=(126, 80, 56), hat=None, hair=(40, 26, 22), puffs=True,
                 top=(150, 92, 210), top_sh=(122, 70, 180), stripe=(255, 220, 90), legs=(150, 98, 70),
                 shoes=(255, 200, 40), sole=(250, 246, 236), body_w=0.30, head_r=0.21, dress=True,
                 nose=(124, 74, 52), cheek=(220, 110, 110), build="small"),
    # Mr. Ferro: the tall neighbour, neat and easily annoyed. Grey suit, red tie, tidy moustache, glasses.
    "ferro": dict(skin=(232, 190, 150), skin_sh=(206, 160, 120), hat=None, hair=(70, 70, 76), moustache=True,
                  glasses=True, top=(96, 104, 120), top_sh=(76, 84, 100), tie=(200, 40, 50), stripe=None,
                  legs=(72, 78, 92), shoes=(40, 32, 30), sole=(90, 80, 74), body_w=0.27, head_r=0.15,
                  nose=(214, 140, 110), cheek=(240, 150, 140), build="tall"),
    # Mira: the barber. Calm, quick hands, a big hair bun with a comb stuck in it, striped barber tunic.
    "mira": dict(skin=(196, 138, 98), skin_sh=(170, 114, 80), hat=None, hair=(60, 34, 30), bun=True,
                 top=(250, 250, 250), top_sh=(220, 224, 232), stripe=(70, 130, 220), legs=(40, 44, 60),
                 shoes=(250, 250, 250), sole=(90, 90, 100), body_w=0.30, head_r=0.17,
                 nose=(170, 106, 76), cheek=(230, 120, 120), build="tall"),
    # Pip: the neighbours' baby Bodo looks after. Big round head, one curl, sunny onesie, a dummy (pacifier) colour on the cheeks.
    "pip": dict(skin=(246, 206, 176), skin_sh=(224, 180, 150), hat=None, hair=(170, 110, 60), tuft=True,
                top=(255, 214, 90), top_sh=(236, 186, 60), stripe=(120, 200, 240), legs=(255, 214, 90),
                shoes=(255, 214, 90), sole=(236, 186, 60), body_w=0.40, head_r=0.26,
                nose=(236, 160, 130), cheek=(255, 150, 150), build="baby"),
    # Sunny: the night cashier. Round, unhurried, sharp eyes, fast hands. Green shop polo with a yellow stripe, glasses.
    "sunny": dict(skin=(120, 80, 60), skin_sh=(98, 64, 48), hat=None, hair=(24, 20, 22), glasses=True,
                  top=(60, 150, 110), top_sh=(44, 124, 90), stripe=(250, 210, 70), legs=(50, 50, 62),
                  shoes=(240, 240, 240), sole=(90, 90, 100), body_w=0.36, head_r=0.19,
                  nose=(96, 60, 44), cheek=(200, 100, 100), build="round"),
    # Otto: the bus driver. Big, calm, always on time; navy cap-hat, light-blue shirt, a kind moustache.
    "otto": dict(skin=(226, 170, 130), skin_sh=(200, 144, 106), hat=(40, 60, 120), hat2=(40, 60, 120), hair=(90, 70, 60),
                 moustache=True, top=(150, 196, 236), top_sh=(120, 170, 214), stripe=(40, 60, 120), legs=(40, 60, 120),
                 shoes=(40, 32, 30), sole=(90, 80, 74), body_w=0.38, head_r=0.19, nose=(206, 130, 100),
                 cheek=(240, 140, 130), build="round"),
}

# proportions (fraction of the character's height); "tall" builds get longer legs and a smaller head
BUILD = {
    "round": dict(thigh=0.14, shin=0.13, torso=0.29, upper=0.13, fore=0.12, hand=0.042, neck=0.02),
    "small": dict(thigh=0.13, shin=0.12, torso=0.25, upper=0.12, fore=0.11, hand=0.04, neck=0.02),
    "tall": dict(thigh=0.19, shin=0.19, torso=0.31, upper=0.17, fore=0.16, hand=0.036, neck=0.03),
    "baby": dict(thigh=0.09, shin=0.08, torso=0.24, upper=0.10, fore=0.09, hand=0.045, neck=0.01),
}

# ---------------------------------------------------------------- poses
# angles in radians; 0 = hanging straight down, + = towards the facing direction (forward/up).
# l_* = arm/leg nearer the camera's left when facing right (the "back" limb), r_* = the front limb.
J = ("lean", "head", "l_sh", "l_el", "r_sh", "r_el", "l_hip", "l_kn", "r_hip", "r_kn", "crouch")
BASE = dict(lean=0.0, head=0.0, l_sh=0.15, l_el=0.15, r_sh=-0.15, r_el=0.15, l_hip=0.04, l_kn=0.0, r_hip=-0.04,
            r_kn=0.0, crouch=0.0)


def P(**kw):
    p = dict(BASE)
    p.update(kw)
    return p


POSES = {
    "stand": P(),
    "proud": P(lean=-0.06, head=-0.1, l_sh=-0.5, l_el=-1.9, r_sh=0.5, r_el=1.9),            # hands on hips
    "wave": P(r_sh=2.6, r_el=0.5, head=0.1),
    "think": P(head=0.18, r_sh=1.0, r_el=2.3, l_sh=0.6, l_el=1.6),                       # hand to chin
    "shrug": P(l_sh=0.9, l_el=-1.4, r_sh=0.9, r_el=-1.4, head=0.15),
    "shock": P(lean=-0.22, head=-0.15, l_sh=2.5, l_el=0.4, r_sh=2.7, r_el=0.4, l_hip=-0.15, r_hip=0.25),
    "reach_up": P(lean=0.04, head=-0.35, r_sh=3.0, r_el=0.05, l_sh=0.4, l_el=0.2, l_hip=0.0, r_hip=0.0),
    "reach_far": P(lean=0.28, head=-0.1, r_sh=1.6, r_el=0.05, l_sh=-0.5, l_el=0.3, l_hip=-0.35, r_hip=0.2),
    "crouch": P(lean=0.35, head=-0.2, crouch=0.10, l_hip=1.0, l_kn=1.9, r_hip=0.9, r_kn=1.8, l_sh=0.7, r_sh=0.9,
                l_el=0.6, r_el=0.6),
    "carry": P(lean=-0.08, l_sh=1.25, l_el=0.5, r_sh=1.35, r_el=0.5),                      # both arms forward
    "hold_up": P(lean=-0.05, head=-0.2, l_sh=2.6, l_el=0.6, r_sh=2.6, r_el=0.6),           # object over the head
    "push": P(lean=0.35, l_sh=1.5, l_el=0.2, r_sh=1.6, r_el=0.2, l_hip=-0.4, r_hip=0.35, r_kn=0.4),
    "point": P(r_sh=1.55, r_el=0.0, head=0.05),
    "facepalm": P(head=0.3, lean=0.1, r_sh=1.6, r_el=2.6),
    "stir": P(lean=0.12, r_sh=0.9, r_el=1.2, l_sh=0.9, l_el=1.6),                            # bowl held, spoon going
    "duck": P(lean=0.4, head=0.3, crouch=0.06, l_sh=2.4, l_el=2.2, r_sh=2.5, r_el=2.2, l_hip=0.6, l_kn=1.2,
              r_hip=0.5, r_kn=1.1),
    "peek": P(lean=0.35, head=0.2, l_sh=0.4, r_sh=0.3, l_hip=-0.25, r_hip=0.2),
    "blow": P(lean=0.3, head=0.25, l_sh=-0.4, l_el=0.3, r_sh=-0.4, r_el=0.3),
    "clap": P(l_sh=1.3, l_el=1.0, r_sh=1.4, r_el=0.9),
    "cheer": P(head=-0.2, l_sh=2.9, l_el=0.2, r_sh=2.9, r_el=0.2, l_hip=-0.1, r_hip=0.1),
    "flex": P(lean=-0.04, head=-0.1, l_sh=1.45, l_el=1.45, r_sh=1.75, r_el=1.35, l_hip=-0.12, r_hip=0.12),  # show the muscles
    "lift": P(lean=0.0, head=-0.25, l_sh=3.0, l_el=0.0, r_sh=3.0, r_el=0.0, crouch=0.06, l_hip=-0.15, r_hip=0.15),
    "sit_floor": P(crouch=0.20, lean=-0.05, l_hip=1.5, l_kn=0.15, r_hip=1.45, r_kn=0.1, l_sh=0.4, r_sh=0.7, l_el=0.3),
    "sit_chair": P(crouch=0.13, l_hip=1.5, l_kn=1.5, r_hip=1.5, r_kn=1.5),
    "lie_back": P(lean=0.0, head=0.0, l_sh=0.5, r_sh=-0.4, l_hip=0.2, r_hip=-0.1),   # used with rot = -pi/2
    "dizzy": P(lean=-0.05, head=0.25, l_sh=0.9, l_el=0.8, r_sh=0.6, r_el=1.1, l_hip=-0.2, r_hip=0.25, r_kn=0.3),
    "tiptoe_pose": P(lean=0.18, head=0.05, l_sh=0.9, l_el=1.9, r_sh=1.1, r_el=1.9, crouch=0.02),
    "jump_tuck": P(crouch=0.03, l_hip=1.4, l_kn=2.2, r_hip=1.3, r_kn=2.1, l_sh=2.6, r_sh=2.7, head=-0.2),
    "dive": P(lean=1.1, head=-0.5, l_sh=2.9, l_el=0.1, r_sh=3.0, r_el=0.1, l_hip=-0.6, r_hip=-0.4, r_kn=0.5),
    "sneeze_in": P(lean=-0.3, head=-0.45, l_sh=0.6, r_sh=0.6),
    "sneeze_out": P(lean=0.4, head=0.3, l_sh=-0.3, r_sh=-0.3),
    "hug_self": P(l_sh=1.1, l_el=2.3, r_sh=1.0, r_el=2.4, head=0.15),
    "present": P(lean=0.05, l_sh=1.2, l_el=0.6, r_sh=1.3, r_el=0.6, head=-0.05),
    "taste": P(head=0.1, r_sh=1.4, r_el=2.4),
    "hands_mouth": P(head=0.1, l_sh=1.3, l_el=2.5, r_sh=1.3, r_el=2.5),
}

# seated versions: the same arms and head, legs bent on a chair (use while sitting: "sit_present", "sit_shock", ...)
for _n in ("present", "shock", "think", "hands_mouth", "cheer", "proud", "wave", "point", "hug_self", "shrug", "facepalm",
           "clap", "reach_up", "hold_up"):
    POSES["sit_" + _n] = dict(POSES[_n], crouch=0.13, l_hip=1.5, l_kn=1.5, r_hip=1.5, r_kn=1.5, lean=min(0.1, POSES[_n]["lean"]))

# ---------------------------------------------------------------- expressions
E0 = dict(brow=0.0, brow_y=0.0, brow_skew=0.0, open=1.0, px=0.0, py=0.0, pupil=1.0, mouth="smile", mopen=0.0,
          blush=0.0, sweat=0.0, eye="normal")


def X(**kw):
    e = dict(E0)
    e.update(kw)
    return e


EXPRS = {
    "neutral": X(mouth="flat"),
    "happy": X(mouth="smile", brow_y=-0.1),
    "grin": X(mouth="grin", mopen=0.6, brow_y=-0.15, blush=0.4),
    "proud": X(mouth="smile", open=0.55, brow_y=-0.25, brow=-0.15),
    "surprised": X(mouth="o", mopen=0.7, brow_y=-0.6, pupil=0.7),
    "shock": X(mouth="scream", mopen=1.0, brow_y=-0.8, pupil=0.45, open=1.15),
    "worried": X(mouth="wavy", brow=0.45, brow_y=-0.2, sweat=1.0),
    "sad": X(mouth="frown", brow=0.55, py=0.3, open=0.85),
    "angry": X(mouth="frown", brow=-0.6, brow_y=0.15, open=0.8, blush=0.5),
    "sly": X(mouth="smirk", brow_skew=0.5, open=0.6, px=0.6),
    "focused": X(mouth="flat", brow=-0.3, open=0.6, py=0.2),
    "dizzy": X(mouth="wavy", eye="spiral"),
    "sleepy": X(mouth="flat", open=0.25, brow_y=0.1),
    "disgust": X(mouth="wavy", brow=-0.4, open=0.5, brow_skew=-0.3),
    "eyes_shut": X(mouth="smile", open=0.0),
    "blissful": X(mouth="grin", mopen=0.3, open=0.0, blush=0.7),
    "puff": X(mouth="puff", mopen=0.0, brow_y=-0.3, open=1.0),
    "look_up": X(mouth="o", mopen=0.3, py=-0.8, brow_y=-0.4),
    "look_down": X(mouth="flat", py=0.8),
    "side_eye": X(mouth="flat", px=1.0, open=0.7, brow=-0.1),
    "taste": X(mouth="o", mopen=0.25, open=0.0, brow_y=-0.2),
    "yuck": X(mouth="tongue", mopen=0.6, open=0.3, brow=-0.3, brow_skew=0.4),
}


def mix(a, b, k):
    """Blend two pose or expression dicts (strings switch at the half-way point)."""
    out = {}
    for key in a:
        va, vb = a[key], b.get(key, a[key])
        out[key] = va + (vb - va) * k if isinstance(va, (int, float)) and isinstance(vb, (int, float)) else (va if k < 0.5 else vb)
    return out


# ---------------------------------------------------------------- cycles
def cycle_pose(pose, kind, ph):
    """Override legs/arms (and add bob) for a locomotion cycle at phase ph (0..1). Returns (pose, bob)."""
    if not kind:
        return pose, 0.0
    p = dict(pose)
    w = math.tau * ph
    s = math.sin(w)
    if kind == "walk":
        p.update(l_hip=0.45 * s, r_hip=-0.45 * s, l_kn=0.55 * max(0, -math.sin(w + 0.9)) + 0.05,
                 r_kn=0.55 * max(0, math.sin(w + 0.9)) + 0.05)
        if pose.get("_free_arms", True):
            p.update(l_sh=-0.35 * s, r_sh=0.35 * s, l_el=0.35, r_el=0.35)
        p["lean"] = pose["lean"] + 0.04
        return p, 0.025 * abs(math.cos(w))
    if kind == "run":
        p.update(l_hip=0.85 * s, r_hip=-0.85 * s, l_kn=1.5 * max(0, -math.sin(w + 0.7)) + 0.2,
                 r_kn=1.5 * max(0, math.sin(w + 0.7)) + 0.2, l_sh=-0.9 * s, r_sh=0.9 * s, l_el=1.4, r_el=1.4)
        p["lean"] = pose["lean"] + 0.22
        return p, 0.05 * abs(math.cos(w))
    if kind == "tiptoe":
        p.update(l_hip=0.35 * s + 0.15, r_hip=-0.35 * s + 0.15, l_kn=0.9 * max(0, -s) + 0.2, r_kn=0.9 * max(0, s) + 0.2,
                 l_sh=0.9, l_el=1.9, r_sh=1.1, r_el=1.9)
        p["lean"] = pose["lean"] + 0.18
        return p, 0.03 * abs(math.cos(w)) - 0.012
    if kind == "sneak":
        p.update(l_hip=0.5 * s + 0.3, r_hip=-0.5 * s + 0.3, l_kn=1.0 + 0.4 * max(0, -s), r_kn=1.0 + 0.4 * max(0, s),
                 crouch=0.06, l_sh=0.6 + 0.3 * s, r_sh=0.8 - 0.3 * s, l_el=1.6, r_el=1.6)
        p["lean"] = pose["lean"] + 0.3
        return p, 0.015 * abs(math.cos(w))
    if kind == "wobble":  # balancing on something unsteady
        p.update(l_sh=1.6 + 0.6 * s, r_sh=1.6 - 0.6 * s, l_el=0.2, r_el=0.2)
        p["lean"] = pose["lean"] + 0.18 * s
        return p, 0.0
    return p, 0.0


# ---------------------------------------------------------------- drawing helpers
def _shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c)


class Pen:
    def __init__(self, d, H, ox, oy, f, sx, sy, rot, ow):
        self.d, self.H, self.ox, self.oy, self.f = d, H, ox, oy, f
        self.sx, self.sy, self.rc, self.rs, self.ow = sx, sy, math.cos(rot), math.sin(rot), ow

    def p(self, x, y):
        """local (x right-when-facing, y up negative), unit = height -> sprite pixels."""
        x, y = x * self.f * self.sx, y * self.sy
        x, y = x * self.rc - y * self.rs, x * self.rs + y * self.rc
        return (self.ox + x * self.H, self.oy + y * self.H)

    def poly(self, pts, fill, ow=1.0):
        self.d.polygon([self.p(*q) for q in pts], fill=fill, outline=OUT if ow else None,
                       width=max(1, int(self.ow * ow)) if ow else 0)

    def circle(self, x, y, r, fill, ow=1.0):
        cx, cy = self.p(x, y)
        R = r * self.H * (self.sx + self.sy) / 2
        self.d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=fill, outline=OUT if ow else None,
                       width=max(1, int(self.ow * ow)) if ow else 0)

    def ellipse(self, x, y, rx, ry, fill, ow=1.0, n=36):
        pts = [(x + rx * math.cos(a), y + ry * math.sin(a)) for a in [i * math.tau / n for i in range(n)]]
        self.poly(pts, fill, ow)

    def limb(self, pts, w, fill, ow=1.0):
        P_ = [self.p(*q) for q in pts]
        W = w * self.H * (self.sx + self.sy) / 2
        for width, col in (((W + 2 * self.ow * ow), OUT), (W, fill)):
            if width <= 0:
                continue
            self.d.line(P_, fill=col, width=max(1, int(width)), joint="curve")
            for q in P_:
                r = width / 2
                self.d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=col)

    def line(self, pts, w, fill):
        self.d.line([self.p(*q) for q in pts], fill=fill, width=max(1, int(w * self.H)), joint="curve")

    def arc(self, x, y, rx, ry, a0, a1, w, fill, n=20):
        pts = [(x + rx * math.cos(a0 + (a1 - a0) * i / n), y + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
        self.line(pts, w, fill)


def _seg(x, y, length, ang):
    """End of a segment from (x,y) with angle ang (0 = down, + = forward)."""
    return x + length * math.sin(ang), y + length * math.cos(ang)


def skeleton(ch, pose, bob=0.0):
    """Joint positions in local units (facing right, y up negative, feet at y=0)."""
    b = BUILD[ch["build"]]
    leg = b["thigh"] + b["shin"]
    hip = (0.0, -(leg + 0.02) + pose["crouch"] - bob)
    lean = pose["lean"]
    tl = b["torso"]
    sh = (hip[0] + tl * math.sin(lean), hip[1] - tl * math.cos(lean))
    neck = (sh[0] + b["neck"] * math.sin(lean), sh[1] - b["neck"] * math.cos(lean))
    hr = ch["head_r"]
    ha = lean + pose["head"]
    head = (neck[0] + hr * 0.85 * math.sin(ha), neck[1] - hr * 0.85 * math.cos(ha))
    J_ = dict(hip=hip, sh=sh, neck=neck, head=head, head_ang=ha)
    bw = ch["body_w"]
    for side, dx in (("l", -0.6), ("r", 0.6)):
        # shoulders sit on the torso's upper corners (front-facing torso, profile limbs)
        s0 = (sh[0] + dx * bw * 0.42 * math.cos(lean), sh[1] + 0.03 + dx * bw * 0.42 * math.sin(lean))
        a = pose[side + "_sh"] + lean
        e = _seg(*s0, b["upper"], a)
        h = _seg(*e, b["fore"], a + pose[side + "_el"])
        J_[side + "_arm"] = (s0, e, h)
        h0 = (hip[0] + dx * bw * 0.22, hip[1])
        k = _seg(*h0, b["thigh"], pose[side + "_hip"])
        f = _seg(*k, b["shin"], pose[side + "_hip"] - pose[side + "_kn"])
        J_[side + "_leg"] = (h0, k, f)
    return J_


# ---------------------------------------------------------------- the character
def _face(pen, ch, J_, ex, t, blink):
    hx, hy = J_["head"]
    hr = ch["head_r"]
    ha = J_["head_ang"]
    # face features slide toward the facing side (3/4 look) and tilt with the head
    fx = hx + hr * 0.18 * math.cos(ha)
    fy = hy + hr * 0.18 * math.sin(ha)

    def R(dx, dy):  # rotate a face offset by head tilt
        return fx + dx * math.cos(ha) - dy * math.sin(ha), fy + dx * math.sin(ha) + dy * math.cos(ha)

    eo = ex["open"] * (0.08 if blink else 1.0)
    er = hr * 0.3
    for side in (-1, 1):
        cx, cy = R(side * hr * 0.35, -hr * 0.08)
        if ex["eye"] == "spiral":
            pen.circle(cx, cy, er, (255, 255, 255))
            for i in range(3):
                pen.arc(cx, cy, er * (0.25 + 0.25 * i), er * (0.25 + 0.25 * i), t * 8 + i, t * 8 + i + 4.5, 0.006, OUT)
            continue
        if eo < 0.15:  # closed: a happy curve
            pen.arc(cx, cy + er * 0.1, er * 0.8, er * 0.5, math.pi * 1.1, math.pi * 1.9, 0.009, OUT)
        else:
            pen.ellipse(cx, cy, er * 0.85, er * min(1.2, eo), (255, 255, 255))
            pr = er * 0.42 * ex["pupil"]
            px = cx + ex["px"] * er * 0.35
            py = cy + ex["py"] * er * 0.4 * min(1, eo)
            pen.circle(px, py, pr, OUT, ow=0)
            pen.circle(px + pr * 0.35, py - pr * 0.35, pr * 0.32, (255, 255, 255), ow=0)
            if eo < 1.0:  # upper lid
                top = cy - er * min(1.2, eo)
                pen.poly([(cx - er * 0.95, top - er * 0.3), (cx + er * 0.95, top - er * 0.3), (cx + er * 0.95, top + er * 0.1),
                          (cx - er * 0.95, top + er * 0.1)], ch["skin"], ow=0)
        # brows
        by = cy - er * 1.35 + ex["brow_y"] * er * 0.6 - (ex["brow_skew"] * er * 0.5 if side > 0 else 0)
        tilt = ex["brow"] * side
        pen.line([(cx - er * 0.7, by + tilt * er * 0.5), (cx + er * 0.7, by - tilt * er * 0.5)], 0.016, ch.get("hair", OUT))
    if ch.get("glasses"):
        for side in (-1, 1):
            cx, cy = R(side * hr * 0.33, -hr * 0.12)
            pen.arc(cx, cy, er * 1.05, er * 1.05, 0, math.tau, 0.008, OUT)
        pen.line([R(-hr * 0.1, -hr * 0.14), R(hr * 0.1, -hr * 0.14)], 0.008, OUT)
    # nose
    nx, ny = R(hr * 0.02, hr * 0.12)
    pen.ellipse(nx, ny, hr * 0.13, hr * 0.11, ch["nose"], ow=0.7)
    if ch.get("moustache"):
        mx, my = R(0, hr * 0.27)
        pen.ellipse(mx - hr * 0.13, my, hr * 0.15, hr * 0.06, ch["hair"], ow=0.6)
        pen.ellipse(mx + hr * 0.13, my, hr * 0.15, hr * 0.06, ch["hair"], ow=0.6)
    if ex["blush"] > 0.05:
        for side in (-1, 1):
            cx, cy = R(side * hr * 0.55, hr * 0.2)
            c = tuple(int(a + (b - a) * min(1, ex["blush"])) for a, b in zip(ch["skin"], ch["cheek"]))
            pen.ellipse(cx, cy, hr * 0.14, hr * 0.08, c, ow=0)
    # mouth
    mx, my = R(0, hr * 0.42)
    m, mo = ex["mouth"], ex["mopen"]
    w = hr * 0.34
    if m == "smile":
        pen.arc(mx, my - hr * 0.06, w, hr * 0.12, 0.2, math.pi - 0.2, 0.012, OUT)
    elif m == "flat":
        pen.line([(mx - w * 0.6, my), (mx + w * 0.6, my)], 0.012, OUT)
    elif m == "frown":
        pen.arc(mx, my + hr * 0.1, w * 0.8, hr * 0.1, math.pi + 0.3, math.tau - 0.3, 0.012, OUT)
    elif m == "smirk":
        pen.line([(mx - w * 0.5, my), (mx + w * 0.3, my - hr * 0.02), (mx + w * 0.7, my - hr * 0.09)], 0.012, OUT)
    elif m == "wavy":
        pen.line([(mx - w * 0.7 + i * w * 0.35, my + (hr * 0.03 if i % 2 else -hr * 0.03)) for i in range(5)], 0.011, OUT)
    elif m == "puff":  # cheeks full of air
        for side in (-1, 1):
            pen.circle(mx + side * hr * 0.36, my - hr * 0.08, hr * 0.17, ch["skin"], ow=0.7)
        pen.circle(mx, my, hr * 0.05, OUT, ow=0)
    else:  # open shapes: o, scream, grin, tongue
        ry = hr * (0.06 + 0.2 * mo) if m != "grin" else hr * (0.08 + 0.12 * mo)
        rx = w * (0.45 if m == "o" else 0.8 if m == "scream" else 0.9)
        if m == "grin":
            pen.poly([(mx - rx, my - hr * 0.05)] + [(mx + rx * math.cos(a), my - hr * 0.05 + ry * 1.6 * math.sin(a))
                                                    for a in [i * math.pi / 14 for i in range(15)]], (120, 30, 40))
            pen.poly([(mx - rx * 0.8, my - hr * 0.04), (mx + rx * 0.8, my - hr * 0.04), (mx + rx * 0.7, my + hr * 0.02),
                      (mx - rx * 0.7, my + hr * 0.02)], (255, 255, 255), ow=0)
        else:
            pen.ellipse(mx, my, rx, ry, (120, 30, 40))
            if m in ("scream", "tongue"):
                pen.ellipse(mx + (rx * 0.2 if m == "tongue" else 0), my + ry * 0.5, rx * 0.55, ry * 0.45, (230, 100, 110), ow=0)
    if ex["sweat"] > 0.1:
        sx_, sy_ = R(hr * 0.85, -hr * 0.45 + (t * 0.6 % 0.3) * hr)
        pen.poly([(sx_, sy_ - hr * 0.16), (sx_ + hr * 0.08, sy_), (sx_, sy_ + hr * 0.06), (sx_ - hr * 0.08, sy_)], (150, 210, 255),
                 ow=0.6)


def _head(pen, ch, J_, ex, t, blink, cover=None, hatoff=False, hairdo=None):
    hx, hy = J_["head"]
    hr = ch["head_r"]
    ha = J_["head_ang"]
    if hatoff:   # the beanie comes off: draw the hair underneath instead
        ch = dict(ch, hat=None)
    if ch.get("bun"):
        bx, by = hx + hr * 0.1 * math.sin(ha), hy - hr * 1.15
        pen.circle(bx, by, hr * 0.5, ch["hair"])
        pen.line([(bx - hr * 0.5, by - hr * 0.3), (bx + hr * 0.6, by - hr * 0.55)], 0.012, (230, 80, 120))   # comb
    if ch.get("puffs"):
        for side in (-1, 1):
            pen.circle(hx + side * hr * 0.95 * math.cos(ha), hy - hr * 0.55 + side * hr * 0.9 * math.sin(ha), hr * 0.42, ch["hair"])
    pen.circle(hx, hy, hr, ch["skin"])
    # ears
    for side in (-1, 1):
        ex_, ey_ = hx + side * hr * 0.98 * math.cos(ha), hy + side * hr * 0.98 * math.sin(ha) + hr * 0.05
        pen.ellipse(ex_, ey_, hr * 0.14, hr * 0.18, ch["skin"], ow=0.8)
    pen.circle(hx, hy, hr, ch["skin"])
    if ch.get("hat"):  # beanie with fold and pom-pom, sitting above the brows
        c, sn = math.cos(ha), math.sin(ha)

        def HR(dx, dy):
            return hx + dx * c - dy * sn, hy + dx * sn + dy * c
        cut = -hr * 0.52
        dome = [HR(hr * 1.04 * math.cos(a), cut - hr * 0.62 * math.sin(a) - hr * 0.05) for a in
                [i * math.pi / 18 for i in range(19)]]
        pen.poly(dome, ch["hat"])
        pen.limb([HR(-hr * 1.02, cut), HR(hr * 1.02, cut)], 0.05, _shade(ch["hat"], 0.82))
        for i in range(-3, 4):  # knit ribs on the fold
            pen.line([HR(i * hr * 0.28, cut - hr * 0.1), HR(i * hr * 0.28, cut + hr * 0.1)], 0.005, _shade(ch["hat"], 0.6))
        top = HR(0, cut - hr * 0.72)
        pen.circle(top[0], top[1], hr * 0.2, ch["hat2"])
    else:
        # hair: top cap (and a tuft)
        pts = [(hx + hr * 1.0 * math.cos(a + ha), hy + hr * 1.0 * math.sin(a + ha)) for a in
               [math.pi * 1.08 + i * math.pi * 0.84 / 12 for i in range(13)]]
        pts += [(hx + hr * 0.5 * math.cos(ha) - hr * 0.55 * math.sin(ha) * -1, hy - hr * 0.5)]
        if ch.get("tuft"):   # a baby: no hair cap, just one little curl on top
            c, sn = math.cos(ha), math.sin(ha)
            R = lambda dx, dy: (hx + dx * c - dy * sn, hy + dx * sn + dy * c)
            pen.line([R(hr * 0.02 * math.cos(a) * (1 + a), -hr * 0.98 - hr * 0.04 * (1 + a) * math.sin(a))
                      for a in [i * 0.5 for i in range(14)]], 0.012, ch["hair"])
        elif hairdo != "bald":
            pen.poly(pts, ch["hair"])
            if hatoff and hairdo in (None, "mop"):   # Bodo's hair is a wild mop under the beanie
                for i in range(7):
                    a = math.pi * 1.1 + i * math.pi * 0.8 / 6 + ha
                    pen.circle(hx + hr * 0.95 * math.cos(a), hy + hr * 0.95 * math.sin(a), hr * 0.24, ch["hair"])
            if hairdo == "stripe":   # a shaved stripe from front to back
                c, sn = math.cos(ha), math.sin(ha)
                pen.poly([(hx + dx * c - dy * sn, hy + dx * sn + dy * c) for dx, dy in
                          ((-hr * 0.14, -hr * 1.0), (hr * 0.14, -hr * 1.0), (hr * 0.16, -hr * 0.45), (-hr * 0.16, -hr * 0.45))],
                         ch["skin"], ow=0)
            if hairdo == "spiky_neat":   # neatly combed with a side parting
                c, sn = math.cos(ha), math.sin(ha)
                pen.line([(hx + dx * c - dy * sn, hy + dx * sn + dy * c) for dx, dy in ((-hr * 0.3, -hr * 0.98), (-hr * 0.2, -hr * 0.55))],
                         0.008, _shade(ch["hair"], 0.6))
            if hairdo == "spiky":   # the trendy result
                for i in range(6):
                    a = math.pi * 1.15 + i * math.pi * 0.7 / 5 + ha
                    tip = (hx + hr * 1.45 * math.cos(a), hy + hr * 1.45 * math.sin(a))
                    b1 = (hx + hr * 0.9 * math.cos(a - 0.18), hy + hr * 0.9 * math.sin(a - 0.18))
                    b2 = (hx + hr * 0.9 * math.cos(a + 0.18), hy + hr * 0.9 * math.sin(a + 0.18))
                    pen.poly([b1, tip, b2], ch["hair"])
    _face(pen, ch, J_, ex, t, blink)
    if cover:  # flour / batter on the face: a translucent-looking patch drawn over the skin
        pen.ellipse(hx, hy + hr * 0.1, hr * 0.92, hr * 0.8, cover, ow=0)
        _face_cover_eyes(pen, ch, J_, ex, blink)


def _face_cover_eyes(pen, ch, J_, ex, blink):
    """Eyes blinking out of a covered face (the classic flour-face gag)."""
    hx, hy = J_["head"]
    hr = ch["head_r"]
    ha = J_["head_ang"]
    fx = hx + hr * 0.18 * math.cos(ha)
    for side in (-1, 1):
        cx, cy = fx + side * hr * 0.33, hy - hr * 0.12
        er = hr * 0.27
        if blink:
            pen.line([(cx - er * 0.7, cy), (cx + er * 0.7, cy)], 0.01, OUT)
        else:
            pen.ellipse(cx, cy, er * 0.85, er, (255, 255, 255))
            pen.circle(cx + ex["px"] * er * 0.3, cy, er * 0.4, OUT, ow=0)


def _body(pen, ch, J_):
    hip, sh = J_["hip"], J_["sh"]
    bw = ch["body_w"]
    lean = math.atan2(sh[0] - hip[0], hip[1] - sh[1])
    c, s = math.cos(lean), math.sin(lean)

    def T(u, v):  # u across, v up from hip (torso space)
        return hip[0] + u * c + v * s, hip[1] + u * s - v * c

    tl = math.hypot(sh[0] - hip[0], sh[1] - hip[1])
    if ch.get("dress"):
        shape = [(-bw * 0.35, tl + 0.01), (bw * 0.35, tl + 0.01), (bw * 0.62, -0.06), (-bw * 0.62, -0.06)]
    elif ch["build"] == "round":
        shape = [(-bw * 0.36, tl + 0.02)] + [(bw * 0.5 * math.cos(a), tl * 0.45 + tl * 0.55 * math.sin(a) * -1)
                                              for a in [math.pi + i * math.pi / 12 for i in range(13)][::-1]][:0] + \
                [(bw * 0.36, tl + 0.02), (bw * 0.52, tl * 0.45), (bw * 0.48, 0.0), (bw * 0.3, -0.04), (-bw * 0.3, -0.04),
                 (-bw * 0.48, 0.0), (-bw * 0.52, tl * 0.45)]
    else:
        shape = [(-bw * 0.42, tl + 0.02), (bw * 0.42, tl + 0.02), (bw * 0.36, 0.0), (-bw * 0.36, 0.0)]
    pen.poly([T(*q) for q in shape], ch["top"])
    # shade on the back side
    pen.poly([T(*q) for q in [(-bw * 0.34, tl), (-bw * 0.2, tl), (-bw * 0.28, 0.02), (-bw * 0.44, 0.02)]], ch["top_sh"], ow=0)
    if ch.get("stripe") and not ch.get("dress"):
        pen.limb([T(-bw * 0.47, tl * 0.38), T(bw * 0.47, tl * 0.38)], 0.025, ch["stripe"], ow=0)
    if ch.get("dress"):
        pen.limb([T(-bw * 0.55, 0.02), T(bw * 0.55, 0.02)], 0.022, ch["stripe"], ow=0)
    if ch.get("tie"):
        pen.poly([T(*q) for q in [(0, tl), (bw * 0.08, tl * 0.75), (0, tl * 0.35), (-bw * 0.08, tl * 0.75)]], ch["tie"], ow=0.7)
        pen.poly([T(*q) for q in [(-bw * 0.16, tl + 0.01), (0, tl * 0.8), (bw * 0.16, tl + 0.01)]], (250, 250, 250), ow=0.7)
    pen.poly([T(*q) for q in shape], None)


def _leg(pen, ch, L, front):
    h0, k, f = L
    col = ch["legs"] if front else _shade(ch["legs"], 0.82)
    pen.limb([h0, k, f], 0.075 if ch["build"] != "tall" else 0.06, col)
    # shoe: rounded, toe forward
    pen.ellipse(f[0] + 0.035, f[1] + 0.005, 0.07, 0.035, ch["shoes"] if front else _shade(ch["shoes"], 0.85))
    pen.limb([(f[0] - 0.02, f[1] + 0.03), (f[0] + 0.09, f[1] + 0.03)], 0.012, ch["sole"], ow=0)


def _arm(pen, ch, A, front):
    s0, e, h = A
    col = ch["top"] if front else ch["top_sh"]
    pen.limb([s0, e, h], 0.07 if ch["build"] != "tall" else 0.058, col)
    pen.circle(h[0], h[1], BUILD[ch["build"]]["hand"], ch["skin"])


def draw(ch, st, H):
    """Draw character `ch` in state `st` at `H` px tall. Returns (RGBA image, (ax, ay) anchor = feet point in the
    image, joints in image pixels)."""
    pose, bob = cycle_pose(st["pose"], st.get("cycle"), st.get("phase", 0.0))
    J_ = skeleton(ch, pose, bob)
    W = int(H * 1.9 * SS)
    Ht = int(H * 1.7 * SS)
    img = Image.new("RGBA", (W, Ht), (0, 0, 0, 0))
    ox, oy = W / 2, Ht * 0.78
    pen = Pen(ImageDraw.Draw(img), H * SS, ox, oy, st.get("facing", 1), st.get("sx", 1.0), st.get("sy", 1.0),
              st.get("rot", 0.0), max(2, H * SS * 0.0085))
    t = st.get("t", 0.0)
    blink = st.get("blink", False)
    _arm(pen, ch, J_["l_arm"], False)
    _leg(pen, ch, J_["l_leg"], False)
    _body(pen, ch, J_)
    _leg(pen, ch, J_["r_leg"], True)
    _head(pen, ch, J_, st["expr"], t, blink, st.get("cover"), st.get("hatoff", False), st.get("hairdo"))
    _arm(pen, ch, J_["r_arm"], True)
    small = img.resize((W // SS, Ht // SS), Image.LANCZOS)
    joints = {k: pen.p(*v) for k, v in (("l_hand", J_["l_arm"][2]), ("r_hand", J_["r_arm"][2]), ("head", J_["head"]),
                                        ("hip", J_["hip"]), ("l_foot", J_["l_leg"][2]), ("r_foot", J_["r_leg"][2]))}
    joints = {k: (v[0] / SS - ox / SS, v[1] / SS - oy / SS) for k, v in joints.items()}
    return small, (ox / SS, oy / SS), joints


if __name__ == "__main__":  # sheet of every pose and expression: python toon.py sheet.png [char]
    import sys
    name = sys.argv[2] if len(sys.argv) > 2 else "bodo"
    names = list(POSES)
    exps = list(EXPRS)
    cols = 8
    cell = 300
    rows = (len(names) + cols - 1) // cols + (len(exps) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell, rows * cell), (238, 232, 220))
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(names):
        im, (ax, ay), _ = draw(CHARS[name], dict(pose=POSES[n], expr=EXPRS["happy"], facing=1, t=0.3), 230)
        x, y = (i % cols) * cell + cell // 2, (i // cols) * cell + cell - 30
        sheet.paste(im, (int(x - ax), int(y - ay)), im)
        d.text((x - cell // 2 + 6, y - cell + 34), n, fill=(0, 0, 0))
    base = ((len(names) + cols - 1) // cols) * cell
    for i, n in enumerate(exps):
        im, (ax, ay), _ = draw(CHARS[name], dict(pose=POSES["stand"], expr=EXPRS[n], facing=1, t=0.3), 230)
        x, y = (i % cols) * cell + cell // 2, base + (i // cols) * cell + cell - 30
        sheet.paste(im, (int(x - ax), int(y - ay)), im)
        d.text((x - cell // 2 + 6, y - cell + 34), n, fill=(0, 0, 0))
    sheet.save(sys.argv[1] if len(sys.argv) > 1 else "toon_sheet.png")
