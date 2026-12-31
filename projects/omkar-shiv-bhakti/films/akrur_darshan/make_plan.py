import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "अक्रूर"}] if not WIDE else [{"piece": "river", "y": 0.6}, {"piece": "sunrise", "x": 0.6, "y": 0.4}, {"piece": "reeds"}]
YAMUNA = [{"piece": "river", "y": 0.6}, {"piece": "sunrise", "x": 0.84, "y": 0.36}, {"piece": "reeds"}]
GOKUL = [{"piece": "hills"}, {"piece": "trees"}, {"piece": "hut", "x": 0.86}]
ROAD = [{"piece": "hills"}, {"piece": "trees"}, {"piece": "sunrise", "x": 0.84, "y": 0.36}]
JAL = [{"piece": "waves"}, {"piece": "clouds", "count": 2}]
KSHIR = [{"piece": "milk_ocean", "y": 0.78}, {"piece": "clouds", "count": 3}]
AKRUR = lambda x=0.3, acts=None, facing="right", **kw: c("akrur", "man", x, facing, {"costume": "dhoti", "color": "cream", "beard": "full", "headwear": "turban", "held": "none"}, acts, **kw)
AKRUR_R = lambda x=0.5, acts=None, driver="none", **kw: c("akrur_rath" if driver == "none" else "akrur_rath_k", "man", x, "right",
                                                         {"costume": "dhoti", "color": "cream", "beard": "full", "headwear": "turban", "held": "none"}, acts,
                                                         rides="rath", mount_opts={"driver": driver}, **kw)
BAL_R = lambda x=0.5, acts=None, **kw: c("balaram_rath", "man", x, "right", {"costume": "dhoti", "color": "white", "headwear": "crown", "skin": "fair", "beard": "none", "held": "none"}, acts,
                                         rides="rath", mount_opts={"driver": "krishna"}, **kw)
BAL = lambda x=0.78, acts=None, facing="left", pose=None, **kw: c("balaram", "man", x, facing, {"costume": "dhoti", "color": "white", "headwear": "crown", "skin": "fair", "beard": "none",
                                                                                                "held": "none", **({"pose": pose} if pose else {})}, acts, **kw)
KRS = lambda x=0.55, acts=None, facing="left", pose=None, **kw: c("krishna", "krishna", x, facing, {"pose": pose} if pose else None, acts, **kw)
VISH = lambda x=0.5, acts=None, facing="left", pose="darshan", **kw: c("vishnu", "vishnu", x, facing, {"pose": pose}, acts, **kw)
KANS = lambda x=0.8, acts=None, facing="left", **kw: c("kans", "king", x, facing, {"color": "black", "headwear": "crown", "beard": "short", "held": "sword"}, acts, **kw)
DEV = lambda x=0.15, acts=None, facing="right", **kw: c("dev", "king", x, facing, {"color": "white", "headwear": "crown", "held": "none"}, acts, **kw)
RISHI = lambda x=0.85, acts=None, facing="left", **kw: c("rishi", "sage", x, facing, {"color": "cream", "held": "none"}, acts, **kw)
GOPI = lambda id_, x, color, acts=None, facing="right", **kw: c(id_, "woman", x, facing, {"color": color, "held": "none"}, acts, **kw)

f.thumb("अक्रूर जी के दर्शन")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "अक्रूर जी के दर्शन"},
       cast=[AKRUR(0.3, [a(0.4, "raise_arm"), a(3.0, "bow")])], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.35, 0.5, 0.04))
f.shot(2, sky="asur_hall", set=[{"piece": "asur_hall"}], cast=[AKRUR(0.22, [a(4.2, "bow")]), KANS(0.8, [a(0.4, "raise_arm"), a(2.2, "point", dur=1.4)])],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.6, 0.5, 0.05))
f.shot(3, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.36}, {"piece": "flowers", "count": 14}, {"piece": "hills"}],
       cast=[AKRUR(0.5, [a(0.4, "raise_arm"), a(2.8, "pranam")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5, 0.5, 0.05))
f.shot(4, sky="dawn", set=ROAD, cast=[AKRUR_R(-0.5, [a(0.4, "walk", to=0.5, dur=3.2), a(4.2, "raise_arm")])], sfx=[{"t": 0.3, "kind": "tabla"}],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(5, sky="day", set=GOKUL + [{"piece": "dust", "x": 0.6, "y": 0.722, "at": 1.4}], cast=[AKRUR(0.25, [a(0.4, "walk", to=0.4, dur=1.6), a(2.4, "point", dur=1.4)])],
       camera=cam(0.5, 0.55, 0.05))
f.shot(6, sky="day", set=GOKUL + [{"piece": "dust", "x": 0.52, "y": 0.722, "at": 2.0}, {"piece": "flowers", "count": 10}],
       cast=[AKRUR(0.4, [a(0.4, "kneel", dur=1.0), a(1.8, "bow")])], camera=cam(0.45, 0.6, 0.06))
f.shot(7, sky="day", set=GOKUL + [{"piece": "flowers", "count": 14}],
       cast=[AKRUR(0.25, [a(2.6, "raise_arm")]), KRS(0.62, [a(0.4, "walk", to=0.47, dur=1.6), a(2.4, "bless")]), BAL(0.8, [a(0.8, "walk", to=0.68, dur=1.6)])],
       sfx=[{"t": 0.4, "kind": "bansuri"}], camera=cam(0.45))
f.shot(8, sky="sunrise", set=ROAD, cast=[AKRUR_R(0.36, [a(0.4, "walk", to=0.6, dur=3.6), a(4.2, "raise_arm")], driver="krishna")], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(9, sky="dawn", set=GOKUL, cast=[AKRUR_R(0.45, [a(0.4, "walk", to=0.7, dur=3.6)], driver="krishna"),
       GOPI("gopi1", 0.06, "oxblood", [a(1.0, "raise_arm")]), GOPI("gopi2", 0.22, "teal", [a(1.8, "walk", to=0.3, dur=1.6)])],
       sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.35, 0.5, 0.04))
f.shot(10, sky="dawn", set=YAMUNA, cast=[AKRUR(0.36, [a(0.4, "walk", to=0.2, dur=1.8), a(3.2, "bow")], "left"), BAL_R(0.6)], transition="dissolve", camera=cam(0.35))
f.shot(11, sky="teal", set=JAL, cast=[AKRUR(0.16, [a(2.4, "startle"), a(4.6, "raise_arm")]), KRS(0.46, [a(0.4, "enter_fade")], "left", pose="sitg"),
       BAL(0.7, [a(0.6, "enter_fade")], pose="sitg")], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.55, 0.05))
f.shot(12, sky="dawn", set=YAMUNA, cast=[AKRUR(0.16, [a(0.4, "startle")]), BAL_R(0.58, [a(2.0, "raise_arm")])], camera=cam(0.5))
f.shot(13, sky="kshir", set=KSHIR + [{"piece": "flowers", "count": 16}],
       cast=[c("shesha", "sheshnag5", 0.46, "left", None, [a(0.4, "enter_fade")], y=0.86, scale=0.9, layer=0), VISH(0.46, [a(0.8, "enter_fade"), a(4.2, "bless")], pose="recline", y=0.7)],
       transition="slit", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.55, 0.05))
f.shot(14, sky="kshir", set=KSHIR + [{"piece": "flowers", "count": 22}],
       cast=[DEV(0.15, [a(0.4, "bow")]), VISH(0.5, [a(2.2, "bless")]), RISHI(0.85, [a(1.2, "bow"), a(4.2, "raise_arm")])], sfx=[{"t": 0.3, "kind": "bell"}],
       camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(15, sky="kshir", set=KSHIR + [{"piece": "flowers", "count": 22}], cast=[AKRUR(0.28, [a(0.4, "raise_arm"), a(2.4, "pranam"), a(4.4, "bow")]), VISH(0.68, [a(3.0, "bless")])],
       camera=cam(0.4, 0.5, 0.05))
f.shot(16, sky="sunrise", set=YAMUNA, cast=[AKRUR(-0.1, [a(0.4, "walk", to=0.16, dur=1.8), a(3.2, "pranam")]), BAL_R(0.58, [a(2.4, "bless")])], transition="dissolve",
       camera=cam(0.5))
f.shot(17, sky="sunrise", set=YAMUNA, cast=[AKRUR(0.3, [a(2.6, "nod")]), KRS(0.66, [a(0.4, "raise_arm")])], sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.55))
f.shot(18, upto="मैंने", sky="sunrise", set=YAMUNA, cast=[AKRUR(0.3, [a(0.4, "raise_arm"), a(3.0, "offer")]), KRS(0.66, [a(1.8, "nod")])], camera=cam(0.4))
f.shot(18, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.36}, {"piece": "flowers", "count": 24}, {"piece": "clouds", "count": 2}],
       cast=[KRS(0.5, [a(0.3, "bless")], pose="darshan")], transition="dissolve", sfx=[{"t": 0.2, "kind": "bell"}], camera=cam(0.5, 0.45, 0.05))
f.shot(19, sky="sunrise", set=YAMUNA + [{"piece": "flowers", "count": 20}], cast=[AKRUR(0.28, [a(0.4, "bow")]), KRS(0.64, [a(1.6, "bless")], pose="darshan")],
       camera=cam(0.5))
f.shot(20, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 30}, {"piece": "hills"}],
       cast=[AKRUR(0.22, [a(0.4, "pranam")]), KRS(0.5, [a(0.4, "bless")], pose="darshan"), BAL(0.78, [a(0.6, "bless")])], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.save("Akrur Darshan")
