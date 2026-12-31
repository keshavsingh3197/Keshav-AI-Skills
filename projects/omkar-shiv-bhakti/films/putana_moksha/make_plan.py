import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "पूतना मोक्ष"}] if not WIDE else [{"piece": "sunrise", "x": 0.4, "y": 0.42}, {"piece": "hut", "x": 0.1}, {"piece": "flowers", "count": 16, "x0": 0.05, "x1": 0.6}]
GOKUL = [{"piece": "hut", "x": 0.86}, {"piece": "trees"}, {"piece": "flowers", "count": 8, "x0": 0.05, "x1": 0.6}]
HOME = [{"piece": "hut", "x": 0.86}, {"piece": "lamp", "x": 0.1}, {"piece": "hills"}]
LIGHT = [{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "hills"}, {"piece": "clouds", "count": 3}, {"piece": "flowers", "count": 26}]
DARSHAN = [{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 28}, {"piece": "hills"}]

KANSA = lambda x=0.72, acts=None, facing="left", **kw: c("kansa", "king", x, facing, {"color": "black", "headwear": "crown", "beard": "short", "held": "sword"}, acts, **kw)
PUT = lambda x=0.35, acts=None, facing="right", **kw: c("putana", "woman", x, facing, {"color": "sage", "held": "none"}, acts, **kw)
RAKS = lambda x=0.5, acts=None, facing="right", **kw: c("putana_r", "rakshasa", x, facing, None, acts, **kw)
BABY = lambda x=0.5, acts=None, facing="left", **kw: c("baby", "krishna", x, facing, {"held": "none"}, acts, **{"scale": 0.45, **kw})
CARRY = lambda x, acts=None, **kw: c("baby", "krishna", x, "left", {"held": "none"}, acts, **{"y": 0.6, "scale": 0.32, **kw})
KAN = lambda x=0.6, acts=None, facing="left", **kw: c("kanha", "krishna", x, facing, {"held": "none"}, acts, **{"scale": 0.78, **kw})
KAND = lambda acts=None, **kw: c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, acts, **{"scale": 0.9, **kw})
YASH = lambda x=0.6, acts=None, facing="left", **kw: c("yashoda", "yashoda", x, facing, None, acts, **kw)
ROH = lambda x=0.78, acts=None, facing="left", **kw: c("rohini", "woman", x, facing, {"color": "ochre"}, acts, **kw)
GOPI = lambda i, x, color, acts=None, facing="right", **kw: c(i, "woman", x, facing, {"color": color, "held": "none"}, acts, **kw)
NAND = lambda x=0.2, acts=None, facing="right", **kw: c("nand", "villager", x, facing, {"costume": "robe", "headwear": "turban", "beard": "full", "color": "cream", "held": "staff"}, acts, **kw)

f.thumb("पूतना मोक्ष")
f.shot(1, sky="dawn", set=BOX, title={"hindi": "पूतना मोक्ष"}, cast=[PUT(0.22, [a(0.6, "enter_fade"), a(3.6, "bow")]), BABY(0.42, [a(1.2, "bless"), a(4.2, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.36, 0.5, 0.04))
f.shot(2, sky="asur_hall", set=[{"piece": "asur_hall"}], cast=[RAKS(0.24, [a(1.8, "bow")], scale=0.9), KANSA(0.74, [a(0.4, "raise_arm"), a(2.4, "point", dur=1.4), a(4.2, "raise_arm")])],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.55, 0.5, 0.05))
f.shot(3, sky="dusk", set=[{"piece": "hills"}, {"piece": "trees"}, {"piece": "smoke"}], cast=[RAKS(0.45, [a(0.3, "exit_fade")]), PUT(0.45, [a(1.0, "enter_fade"), a(3.0, "raise_arm")])],
       transition="dissolve", sfx=[{"t": 0.6, "kind": "slit_riser"}], camera=cam(0.45, 0.5, 0.05))
f.shot(4, sky="day", set=GOKUL, cast=[PUT(-0.1, [a(0.3, "walk", to=0.5, dur=2.6), a(3.2, "offer")])], transition="glide", sfx=[{"t": 0.3, "kind": "ghungroo"}],
       camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(5, sky="day", set=HOME, cast=[PUT(0.3, [a(0.4, "offer"), a(3.6, "offer")]), YASH(0.58, [a(1.2, "startle")]), ROH(0.74, [a(1.8, "startle"), a(4.2, "pranam")])],
       camera=cam(0.5))
f.shot(6, sky="day", set=HOME, cast=[PUT(0.4, [a(0.4, "offer"), a(2.8, "raise_arm")]), CARRY(0.38, [a(0.6, "enter_fade")]), YASH(0.66, [a(1.6, "nod")])], camera=cam(0.45, 0.55, 0.05))
f.shot(7, sky="ember", set=HOME + [{"piece": "smoke"}], cast=[PUT(0.45, [a(0.4, "offer"), a(3.4, "raise_arm")]), CARRY(0.43)],
       sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.45, 0.5, 0.06, "push"))
# 8 the Lord knew all: seeing her come, he had already closed his eyes
f.shot(8, sky="dusk", set=HOME, cast=[c("baby", "krishna", 0.64, "left", {"held": "none", "eyes": "closed"}, [a(4.4, "bless")], scale=0.45),
       PUT(0.08, [a(0.4, "walk", to=0.42, dur=3.2), a(5.8, "offer")])],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "bansuri", "end": 6.0}], camera=cam(0.55, 0.5, 0.06))
f.shot(9, sky="storm", set=HOME + [{"piece": "lightning", "at": [1.4]}], cast=[PUT(0.45, [a(0.4, "startle"), a(2.4, "stagger"), a(4.2, "startle")]), CARRY(0.43)],
       sfx=[{"t": 1.4, "kind": "thunder"}], camera=cam(0.45, 0.5, 0.05))
f.shot(10, sky="storm", set=[{"piece": "hills"}, {"piece": "hut", "x": 0.12}], cast=[PUT(0.45, [a(0.3, "startle"), a(1.6, "stagger"), a(3.4, "startle")]), CARRY(0.43)],
       sfx=[{"t": 0.3, "kind": "storm_wind"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(11, sky="storm", set=[{"piece": "hills"}, {"piece": "trees"}, {"piece": "lightning", "at": [0.8, 2.6]}, {"piece": "dust", "x": 0.5, "y": 0.722, "at": 3.4}],
       cast=[RAKS(0.5, [a(0.3, "enter_fade"), a(1.6, "startle"), a(3.2, "exit_fade")], scale=1.5)],
       sfx=[{"t": 0.8, "kind": "thunder"}, {"t": 3.4, "kind": "thud"}], camera=cam(0.5, 0.45, 0.04))
f.shot(12, sky="day", set=GOKUL + [{"piece": "dust"}], cast=[GOPI("g1", -0.1, "ochre", [a(0.3, "walk", to=0.3, dur=2.0), a(3.2, "offer")]),
       GOPI("g2", -0.25, "indigo", [a(0.5, "walk", to=0.16, dur=2.0), a(4.2, "raise_arm")]), BABY(0.5, [a(2.2, "raise_arm")])],
       transition="dissolve", camera=cam(0.4))
f.shot(13, sky="day", set=HOME + [{"piece": "dust", "x": 0.4, "y": 0.722, "at": 0.8}], cast=[GOPI("g1", 0.18, "ochre", [a(0.4, "offer"), a(3.0, "offer")]), GOPI("g2", 0.32, "indigo", [a(1.4, "offer"), a(4.4, "pranam")]), BABY(0.5, [a(2.2, "nod")]),
       c("cow1", "cow", 0.72, "left", {"coat": "white"}, [a(4.2, "bow")], scale=0.65)], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.45))
f.shot(14, sky="dusk", set=HOME, cast=[YASH(0.34, [a(0.4, "pranam"), a(1.6, "bow"), a(4.6, "raise_arm")], "right"), BABY(0.56, [a(3.0, "bless")])],
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.0}], camera=cam(0.45, 0.55, 0.05))
f.shot(15, sky="dusk", set=[{"piece": "bonfire", "x": 0.55, "scale": 2.0}, {"piece": "smoke"}, {"piece": "lamp", "x": 0.88}, {"piece": "flowers", "count": 30}, {"piece": "hills"}],
       cast=[NAND(0.22, [a(0.4, "walk", to=0.3, dur=1.2), a(2.0, "startle"), a(4.2, "raise_arm")]), GOPI("g1", 0.12, "ochre", [a(2.8, "offer")])],
       transition="glide", camera=cam(0.45))
f.shot(16, sky="lotus", set=LIGHT, cast=[BABY(0.5, [a(0.4, "bless"), a(3.0, "raise_arm")], scale=0.6)], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.5, 0.05))
f.shot(17, sky="lotus", set=LIGHT, cast=[PUT(0.26, [a(0.4, "enter_fade"), a(2.2, "pranam"), a(3.6, "bow")]), KAN(0.62, [a(1.2, "bless"), a(4.6, "raise_arm")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.45, 0.5, 0.05), thumb=True)
f.shot(18, sky="sunset", set=GOKUL + [{"piece": "lamp", "x": 0.46}], cast=[GOPI("g3", 0.26, "white", [a(0.4, "offer"), a(2.8, "pranam"), a(4.2, "bow")]),
       KAN(0.64, [a(1.8, "bless"), a(5.6, "raise_arm")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "bansuri", "end": 6.0}], camera=cam(0.45))
f.shot(19, sky="dawn", set=DARSHAN, cast=[KAND([a(0.3, "enter_fade"), a(2.6, "bless")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5, 0.42))
f.shot(20, sky="dawn", set=DARSHAN, cast=[YASH(0.2, [a(0.4, "pranam")], "right"), KAND([a(0.3, "bless")]), GOPI("g3", 0.8, "white", [a(0.6, "pranam")], "left")],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.04))
f.save("Putana Moksha")
