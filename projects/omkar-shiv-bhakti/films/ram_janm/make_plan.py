import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "श्री राम जन्म"}] if not WIDE else [{"piece": "sunrise", "x": 0.42, "y": 0.4}, {"piece": "palace", "x": 0.12}, {"piece": "flowers", "count": 16, "x0": 0.05, "x1": 0.6}]
MAHAL = [{"piece": "palace", "x": 0.86}, {"piece": "lamp", "x": 0.1}, {"piece": "flowers", "count": 8, "x0": 0.05, "x1": 0.6}]
YAJNA = [{"piece": "bonfire", "x": 0.5, "scale": 2.0}, {"piece": "smoke"}, {"piece": "trees"}, {"piece": "flowers", "count": 10}]
KSHIR = [{"piece": "milk_ocean", "y": 0.78}, {"piece": "clouds", "count": 3}]
GLOW = [{"piece": "sunrise", "x": 0.6, "y": 0.42}, {"piece": "lamp", "x": 0.1}, {"piece": "flowers", "count": 20}]
UTSAV = [{"piece": "palace", "x": 0.5}, {"piece": "banner", "x": 0.12}, {"piece": "banner", "x": 0.88}, {"piece": "lamp", "x": 0.25}, {"piece": "lamp", "x": 0.75}, {"piece": "flowers", "count": 18}]
DARSHAN = [{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 28}, {"piece": "hills"}]

DAS = lambda x=0.3, acts=None, facing="right", opts=None, **kw: c("dasharath", "king", x, facing, {"color": "cream", "held": "none", "beard": "full", **(opts or {})}, acts, **kw)
KAU = lambda x=0.3, acts=None, facing="right", opts=None, **kw: c("kaushalya", "queen", x, facing, {"color": "cream", "held": "none", **(opts or {})}, acts, **kw)
KAI = lambda x=0.5, acts=None, facing="right", **kw: c("kaikeyi", "queen", x, facing, {"color": "teal", "held": "none"}, acts, **kw)
SUM = lambda x=0.7, acts=None, facing="right", **kw: c("sumitra", "queen", x, facing, {"color": "ochre", "held": "none"}, acts, **kw)
RISHI = lambda x=0.25, acts=None, facing="right", opts=None, **kw: c("shringi", "sage", x, facing, {"color": "ochre", "headwear": "jata", "held": "none", **(opts or {})}, acts, **kw)
DEVA = lambda i, x, acts=None, facing="right", **kw: c(i, "king", x, facing, {"color": "white", "headwear": "crown", "held": "none"}, acts, **{"scale": 0.9, **kw})
VISH = lambda x=0.6, acts=None, facing="left", **kw: c("vishnu", "vishnu", x, facing, {"pose": "darshan"}, acts, **{"scale": 0.95, **kw})
INDRA = lambda x, acts=None, facing="right", **kw: c("indra", "indra", x, facing, None, acts, **{"scale": 0.9, **kw})
PURUSH = lambda x=0.5, acts=None, facing="left", **kw: c("divya", "king", x, facing, {"color": "white", "headwear": "crown", "held": "kalash", "beard": "short"}, acts, **kw)
BABY = lambda x=0.5, acts=None, facing="left", **kw: c("bal_ram", "ram", x, facing, {"held": "none"}, acts, **{"scale": 0.42, **kw})
CHILD = lambda i, x, color, acts=None, facing="left", **kw: c(i, "child", x, facing, {"color": color, "held": "none"}, acts, **{"scale": 0.6, **kw})
RAMD = lambda acts=None: c("ram_d", "ram", 0.5, "right", {"held": "none", "pose": "darshan"}, acts, scale=1.0)
NAGRIK = lambda x, acts=None, facing="right", **kw: c("nagrik", "villager", x, facing, {"color": "ochre"}, acts, **kw)
NARI = lambda x, acts=None, facing="left", **kw: c("nari", "woman", x, facing, {"color": "oxblood", "held": "lamp"}, acts, **kw)

f.thumb("श्री राम जन्म")
f.shot(1, sky="dawn", set=BOX, title={"hindi": "श्री राम जन्म"},
       cast=[KAU(0.26, [a(0.4, "offer"), a(3.8, "pranam")]), BABY(0.44, [a(0.6, "enter_fade"), a(3.2, "raise_arm")])], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.38, 0.5, 0.04))
f.shot(2, sky="dusk", set=MAHAL, cast=[DAS(0.4, [a(0.4, "raise_arm"), a(3.4, "bow")], "right"), KAU(0.62, [a(2.0, "pranam")], "left")],
       transition="glide", sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.5))
f.shot(3, sky="day", set=[{"piece": "ashram"}, {"piece": "trees"}, {"piece": "flowers", "count": 10}],
       cast=[DAS(0.05, [a(0.4, "walk", to=0.34, dur=2.2), a(3.2, "bow")]), c("vasishtha", "sage", 0.7, "left", {"color": "cream", "held": "staff"}, [a(2.2, "bless")])],
       transition="dissolve", camera=cam(0.5))
f.shot(4, sky="dusk", set=YAJNA, cast=[RISHI(0.24, [a(0.4, "offer"), a(2.4, "throw"), a(4.4, "offer")], opts={"pose": "sitg"}),
       DAS(0.76, [a(1.2, "pranam"), a(3.2, "offer")], "left", opts={"pose": "sitg"})], sfx=[{"t": 0.3, "kind": "conch"}, {"t": 2.4, "kind": "bell"}], camera=cam(0.5, 0.55, 0.04))
f.shot(5, upto="और", sky="kshir", set=KSHIR + [{"piece": "flowers", "count": 12}],
       cast=[c("brahma", "brahma", -0.1, "right", None, [a(0.4, "walk", to=0.34, dur=2.4), a(3.6, "raise_arm"), a(6.0, "bow")]),
             INDRA(-0.3, [a(0.6, "walk", to=0.1, dur=2.4), a(4.4, "bow")]), DEVA("deva2", 1.1, [a(0.6, "walk", to=0.6, dur=2.4), a(4.8, "raise_arm")], "left")],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.45, 0.5, 0.04))
f.shot(5, sky="kshir", set=KSHIR + [{"piece": "flowers", "count": 16}],
       cast=[c("brahma", "brahma", 0.34, "right", None, [a(1.4, "pranam")]), INDRA(0.1, [a(1.0, "bow")]),
             VISH(0.68, [a(0.2, "enter_fade"), a(2.2, "bless")])], transition="dissolve", sfx=[{"t": 0.2, "kind": "conch"}], camera=cam(0.5, 0.45, 0.04))
f.shot(6, sky="kshir", set=KSHIR + [{"piece": "flowers", "count": 16}],
       cast=[c("brahma", "brahma", 0.34, "right", None, [a(1.6, "bow")]), INDRA(0.1, [a(2.2, "pranam")]),
       VISH(0.68, [a(0.4, "bless"), a(4.2, "raise_arm")])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04))
f.shot(7, sky="dusk", set=YAJNA, cast=[RISHI(0.2, [a(1.6, "startle"), a(3.6, "pranam")]), PURUSH(0.5, [a(0.4, "enter_rise"), a(3.0, "bless")], layer=0),
       DAS(0.8, [a(1.4, "startle")], "left")], transition="dissolve", sfx=[{"t": 0.4, "kind": "slit_riser"}], camera=cam(0.5, 0.5, 0.05))
f.shot(8, sky="dusk", set=YAJNA, cast=[PURUSH(0.5, [a(0.4, "offer"), a(3.2, "bless")], layer=0), DAS(0.78, [a(1.6, "bow")], "left")], camera=cam(0.55, 0.5, 0.06, "push"))
f.shot(9, sky="day", set=MAHAL, cast=[DAS(0.18, [a(0.4, "offer"), a(2.0, "offer"), a(3.6, "offer")], opts={"held": "kalash"}), KAU(0.4, [a(0.8, "pranam")], "left"),
       KAI(0.56, [a(2.2, "pranam")], "left"), SUM(0.72, [a(3.8, "pranam")], "left")], transition="dissolve", camera=cam(0.45))
f.shot(10, sky="day", set=[{"piece": "sun", "x": 0.5, "y": 0.2}, {"piece": "palace", "x": 0.82}, {"piece": "banner", "x": 0.14}, {"piece": "birds", "count": 4}, {"piece": "flowers", "count": 12}],
       cast=[KAU(0.4, [a(0.6, "bow"), a(3.4, "offer")], opts={"pose": "sitg"})], sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 5.0}], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(11, sky="lotus", set=GLOW, cast=[KAU(0.3, [a(0.6, "startle"), a(3.2, "bow")])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.45, 0.5, 0.05))
f.shot(12, sky="day", set=MAHAL, cast=[KAI(0.14, [a(0.4, "offer")]), CHILD("bharat", 0.25, "teal", [a(1.0, "raise_arm")], "left"),
       SUM(0.5, [a(2.2, "offer")]), CHILD("lakshman_b", 0.61, "cream", [a(3.0, "raise_arm")]), CHILD("shatrughna", 0.71, "ochre", [a(4.2, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.45))
f.shot(13, sky="lotus", set=GLOW, cast=[KAU(0.28, [a(1.6, "startle"), a(4.2, "bow")]), VISH(0.62, [a(0.4, "enter_fade"), a(5.4, "bless")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(14, sky="lotus", set=GLOW, cast=[KAU(0.28, [a(0.4, "pranam"), a(1.6, "bow"), a(4.6, "raise_arm")]), VISH(0.62, [a(3.0, "bless")])], camera=cam(0.45, 0.5, 0.05))
f.shot(15, sky="lotus", set=GLOW, cast=[KAU(0.28, [a(2.6, "offer")]), VISH(0.62, [a(0.3, "exit_fade")]), BABY(0.56, [a(1.2, "enter_fade"), a(3.8, "raise_arm")])],
       transition="dissolve", sfx=[{"t": 1.2, "kind": "bell"}], camera=cam(0.45, 0.55, 0.05))
f.shot(16, sky="dusk", set=[p for p in UTSAV if p["piece"] != "lamp"], cast=[NAGRIK(0.2, [a(0.4, "raise_arm"), a(3.4, "raise_arm")]), NARI(0.8, [a(1.2, "offer"), a(4.0, "bow")])],
       transition="glide", sfx=[{"t": 0.3, "kind": "dhol"}], camera=cam(0.5))
f.shot(17, sky="day", set=[{"piece": "palace", "x": 0.5}, {"piece": "clouds", "count": 4}, {"piece": "flowers", "count": 36}],
       cast=[INDRA(0.2, [a(0.4, "throw"), a(3.0, "throw")], y=0.6, scale=0.7), DEVA("deva2", 0.8, [a(1.2, "throw"), a(3.6, "bless")], "left", y=0.6, scale=0.7)],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(18, sky="lotus", set=GLOW, cast=[KAU(0.3, [a(0.4, "offer"), a(3.2, "pranam")], opts={"pose": "sitg"}), BABY(0.5, [a(1.2, "bless")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "drone_harmonium", "end": 5.0}], camera=cam(0.42, 0.55, 0.05))
f.shot(19, sky="sunrise", set=DARSHAN, cast=[DAS(0.2, [a(0.4, "bow"), a(4.4, "pranam")]), BABY(0.5, [a(1.6, "bless"), a(4.2, "raise_arm")]), KAU(0.8, [a(0.8, "pranam"), a(3.0, "bow")], "left")], camera=cam(0.5, 0.5, 0.04))
f.shot(20, sky="sunrise", set=DARSHAN, cast=[RAMD([a(0.3, "bless")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.42, 0.04))
f.save("Shri Ram Janm")
