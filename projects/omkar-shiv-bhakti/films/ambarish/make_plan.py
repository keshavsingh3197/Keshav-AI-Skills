import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "अम्बरीष"}] if not WIDE else [{"piece": "hills"}, {"piece": "clouds", "count": 3}, {"piece": "sun", "hang": True, "x": 0.55, "y": 0.36}, {"piece": "shakti_bolt", "t0": 2.0, "t1": 3.4}]
PAL = [{"piece": "palace", "x": 0.82}, {"piece": "lamp", "x": 0.12}, {"piece": "flowers", "count": 10}]
LAKE = [{"piece": "hills"}, {"piece": "river", "y": 0.62}, {"piece": "banyan", "x": 0.88}]
AMB = lambda x=0.3, acts=None, facing="right", held="none", pose="stand", **kw: c("ambarish", "king", x, facing, {"color": "cream", "held": held, "pose": pose}, acts, **kw)
DUR = lambda x=0.7, acts=None, facing="left", **kw: c("durvasa", "sage", x, facing, {"color": "ochre", "held": "staff"}, acts, **kw)
VIP = lambda id_, x, acts=None, facing="left": c(id_, "sage", x, facing, {"color": "white", "held": "none"}, acts, scale=0.85)
BRAHMA = lambda x=0.7, acts=None, facing="left", **kw: c("brahma", "sage", x, facing, {"color": "terracotta", "headwear": "crown", "held": "scroll"}, acts, **kw)
VISHNU = lambda x=0.5, acts=None, pose="darshan", facing="right", **kw: c("vishnu", "vishnu", x, facing, {"pose": pose}, acts, **kw)

f.thumb("अम्बरीष और सुदर्शन")
f.shot(1, sky="court" if not WIDE else "dusk", set=BOX, title={"hindi": "अम्बरीष और सुदर्शन"},
       cast=[DUR(0.82, [a(0.4, "startle"), a(2.2, "walk", to=0.2, dur=4.0)])], sfx=[{"t": 0.3, "kind": "sitar"}, {"t": 2.0, "kind": "swish"}], camera=cam(0.45, 0.5, 0.04, "pan_left"))
f.shot(2, sky="dawn", set=PAL, cast=[AMB(0.4, [a(0.4, "bow"), a(2.6, "pranam")])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.45, 0.5, 0.05))
f.shot(3, sky="night", set=PAL + [{"piece": "stars"}], cast=[AMB(0.42, [a(0.4, "bow"), a(2.4, "close_eyes", dur=1.6), a(4.6, "raise_arm")], pose="sitg")],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 7}], camera=cam(0.45, 0.55, 0.05))
f.shot(4, sky="moonlit", set=[{"piece": "big_moon", "x": 0.75, "y": 0.25}, {"piece": "palace", "x": 0.82}, {"piece": "lamp", "x": 0.12}, {"piece": "stars"}],
       cast=[AMB(0.4, [a(0.4, "bow"), a(3.6, "raise_arm")], pose="sitg")], camera=cam(0.45, 0.55, 0.04))
f.shot(5, sky="sunrise", set=PAL + [{"piece": "sunrise", "x": 0.5, "y": 0.4}], cast=[AMB(0.35, [a(0.4, "raise_arm"), a(2.6, "pranam")]), VIP("vipra", 0.66, [a(1.6, "bless")])],
       transition="dissolve", camera=cam(0.5))
f.shot(6, sky="day", set=PAL, cast=[DUR(1.1, [a(0.3, "walk", to=0.66, dur=2.2)]), AMB(0.3, [a(2.6, "bow")])], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.shot(7, upto="ऋषि", sky="day", set=PAL, cast=[AMB(0.3, [a(0.4, "offer")]), DUR(0.66, [a(1.6, "nod")])], camera=cam(0.45))
f.shot(7, sky="day", set=LAKE, cast=[DUR(0.15, [a(0.3, "walk", to=0.55, dur=2.6)], "right")], transition="dissolve", camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(8, sky="sunset", set=PAL, cast=[AMB(0.3, [a(0.4, "walk", to=0.52, dur=1.6), a(2.4, "turn")]), VIP("vipra", 0.15, [a(3.0, "point", dur=1)], "right")], camera=cam(0.5))
f.shot(9, sky="sunset", set=PAL, cast=[VIP("vipra", 0.68, [a(0.4, "raise_arm"), a(1.4, "speak", dur=1.6)]), AMB(0.32, [a(2.6, "offer"), a(4.4, "bow")], held="kalash")], camera=cam(0.45))
f.shot(10, sky="storm", set=[{"piece": "palace", "x": 0.85}, {"piece": "fire", "x": 0.5, "scale": 2.2}, {"piece": "smoke"}, {"piece": "lightning", "at": [2.2]}],
       cast=[DUR(1.1, [a(0.3, "walk", to=0.76, dur=1.6), a(2.2, "raise_arm")]), AMB(0.22, [a(4.4, "pranam")])],
       sfx=[{"t": 2.2, "kind": "conch_dark"}, {"t": 2.2, "kind": "thunder"}], camera=cam(0.5))
f.shot(11, sky="storm", set=[{"piece": "palace", "x": 0.85}, {"piece": "fire", "x": 0.5, "scale": 2.2}, {"piece": "smoke"}], cast=[AMB(0.22, [a(0.4, "pranam"), a(2.6, "bow")]), DUR(0.76)],
       camera=cam(0.3, 0.55, 0.06))
f.shot(12, sky="storm", set=[{"piece": "palace", "x": 0.85}, {"piece": "sun", "hang": True, "x": 0.5, "y": 0.32}, {"piece": "smoke"}, {"piece": "lightning", "at": [0.5]}],
       cast=[AMB(0.22, [a(1.0, "pranam")]), DUR(0.76, [a(0.6, "startle"), a(4.2, "raise_arm")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.42, 0.05))
f.shot(13, sky="dusk", set=[{"piece": "hills"}, {"piece": "dust"}, {"piece": "sun", "hang": True, "x": 0.88, "y": 0.34}, {"piece": "shakti_bolt", "t0": 0.6, "t1": 2.4}],
       cast=[DUR(0.85, [a(0.3, "walk", to=0.05, dur=4.4)])], sfx=[{"t": 0.4, "kind": "swish"}], camera=cam(0.45, 0.5, 0.03, "pan_left"))
f.shot(14, upto="फिर", sky="dawn", set=[{"piece": "clouds", "count": 4}, {"piece": "sunrise", "x": 0.7, "y": 0.4}, {"piece": "flowers", "count": 10}],
       cast=[DUR(0.15, [a(0.2, "walk", to=0.32, dur=1.2), a(1.6, "pranam")], "right"), BRAHMA(0.7, [a(2.2, "raise_arm")])], camera=cam(0.5))
f.shot(14, sky="kailash", set=[{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3}],
       cast=[DUR(0.1, [a(0.2, "walk", to=0.25, dur=1.2), a(1.6, "bow")], "right"), c("shiva", "shiva", 0.75, "left", None, [a(2.4, "bless")])], transition="dissolve", camera=cam(0.5))
f.shot(15, sky="vaikuntha", set=[{"piece": "milk_ocean", "y": 0.62}, {"piece": "clouds", "count": 3}],
       cast=[VISHNU(0.55, [a(0.4, "bless")], scale=0.9), DUR(0.0, [a(0.6, "walk", to=0.2, dur=1.6), a(3.0, "bow")], "right")],
       sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(16, sky="vaikuntha", set=[{"piece": "milk_ocean", "y": 0.62}, {"piece": "clouds", "count": 3}],
       cast=[VISHNU(0.55, [a(0.4, "bless"), a(4.2, "bless")], scale=0.9), DUR(0.2, [a(2.0, "bow")], "right")], camera=cam(0.55, 0.42, 0.05))
f.shot(17, sky="vaikuntha", set=[{"piece": "milk_ocean", "y": 0.62}, {"piece": "clouds", "count": 3}],
       cast=[VISHNU(0.6, [a(0.4, "raise_arm"), a(1.4, "point", dur=1.2)], "stand", "left", scale=0.9), DUR(0.3, [a(1.8, "nod"), a(2.8, "walk", to=-0.2, dur=1.6)])], camera=cam(0.5))
f.shot(18, sky="day", set=PAL, cast=[DUR(1.1, [a(0.3, "walk", to=0.6, dur=1.8), a(2.4, "kneel", dur=1), a(3.6, "bow")]), AMB(0.3, [a(4.4, "raise_arm")])], camera=cam(0.45))
f.shot(19, sky="day", set=PAL + [{"piece": "sun", "hang": True, "x": 0.5, "y": 0.28}], cast=[AMB(0.3, [a(0.4, "raise_arm"), a(2.0, "pranam"), a(4.6, "bow")]), DUR(0.72, [a(3.4, "pranam")])],
       sfx=[{"t": 0.4, "kind": "drone_tanpura", "end": 6}], camera=cam(0.45, 0.45, 0.05))
f.shot(20, sky="sunset", set=PAL + [{"piece": "flowers", "count": 16}], cast=[AMB(0.3, [a(0.4, "offer"), a(4.6, "bow")], held="kalash"), DUR(0.68, [a(2.0, "bless")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "sarangi", "end": 5}], camera=cam(0.45))
f.shot(21, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "palace", "x": 0.85}, {"piece": "flowers", "count": 24}],
       cast=[AMB(0.27, [a(0.4, "bow"), a(2.4, "pranam")]), DUR(0.7, [a(1.4, "bless")])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(22, sky="vaikuntha", set=[{"piece": "milk_ocean", "y": 0.62}, {"piece": "flowers", "count": 20}], cast=[VISHNU(0.5, [a(0.4, "bless")], scale=0.9)],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.42, 0.04))
f.save("Ambarish")
