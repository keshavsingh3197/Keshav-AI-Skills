import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "वृकासुर"}] if not WIDE else [{"piece": "himalaya"}, {"piece": "clouds", "count": 2}]
KAIL = [{"piece": "kailash", "x": 0.5}, {"piece": "clouds", "count": 2}]
HIM = [{"piece": "himalaya"}, {"piece": "clouds", "count": 3}]
KEDAR = [{"piece": "himalaya"}, {"piece": "fire", "x": 0.62, "scale": 2}]
VAN = [{"piece": "hills"}, {"piece": "trees"}, {"piece": "sunrise", "x": 0.84, "y": 0.36}]
SHIV = lambda x=0.72, acts=None, facing="left", pose=None, **kw: c("shiva", "shiva", x, facing, {"pose": pose} if pose else None, acts, **kw)
ASUR = lambda x=0.3, acts=None, facing="right", pose=None, **kw: c("vrikasur", "rakshasa", x, facing, {"held": "none", **({"pose": pose} if pose else {})}, acts, **kw)
NARAD = lambda x=0.72, acts=None, facing="left", **kw: c("narad", "narad", x, facing, None, acts, **kw)
BATU = lambda x=0.68, acts=None, facing="left", **kw: c("batu", "prahlad", x, facing, {"color": "ochre"}, acts, **kw)
VISH = lambda x=0.72, acts=None, facing="left", pose=None, **kw: c("vishnu", "vishnu", x, facing, {"pose": pose} if pose else None, acts, **kw)
INDRA = lambda x=0.35, acts=None, facing="right", **kw: c("indra", "indra", x, facing, None, acts, **kw)

f.thumb("वृकासुर और महादेव")
f.shot(1, sky="kailash" if WIDE else "court", set=BOX, title={"hindi": "वृकासुर और महादेव"},
       cast=[ASUR(0.08, [a(1.4, "walk", to=0.22, dur=2.4)]), SHIV(0.4, [a(0.4, "walk", to=0.5, dur=2.6)], "right")],
       sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.4, 0.5, 0.04))
f.shot(2, sky="asur_hall", set=[{"piece": "asur_hall"}], cast=[ASUR(0.22, [a(0.4, "raise_arm"), a(4.2, "pound")])],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.3, 0.5, 0.05))
f.shot(3, sky="day", set=VAN, cast=[ASUR(0.3, [a(2.2, "raise_arm"), a(4.6, "point", dur=1.2)]), NARAD(0.72, [a(0.4, "enter_fade")])],
       transition="dissolve", camera=cam(0.5))
f.shot(4, sky="day", set=VAN, cast=[ASUR(0.3, [a(2.4, "nod")]), NARAD(0.72, [a(0.4, "raise_arm"), a(1.8, "point", dur=1.2)])], sfx=[{"t": 1.6, "kind": "bell"}], camera=cam(0.6))
f.shot(5, sky="snow", set=KEDAR, cast=[ASUR(0.4, [a(0.4, "offer"), a(3.0, "offer")], pose="sitg")], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 5.0}], camera=cam(0.45, 0.55, 0.05))
f.shot(6, sky="snow", set=KEDAR, cast=[ASUR(0.4, [a(0.4, "raise_arm"), a(2.6, "startle")], pose="sitg"), SHIV(0.66, [a(1.6, "enter_fade"), a(3.4, "bless")], pose="darshan")],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.6, 0.5, 0.05))
f.shot(7, sky="snow", set=HIM, cast=[ASUR(0.3, [a(0.4, "raise_arm"), a(2.6, "point", dur=1.4), a(4.6, "kneel", dur=1)]), SHIV(0.72)], camera=cam(0.4))
f.shot(8, sky="snow", set=HIM, cast=[ASUR(0.3, [a(2.6, "bow")]), SHIV(0.72, [a(0.4, "bless")], pose="darshan")], sfx=[{"t": 0.5, "kind": "bell"}], camera=cam(0.65, 0.5, 0.05))
f.shot(9, sky="dusk", set=HIM, cast=[ASUR(0.22, [a(0.4, "raise_arm"), a(2.2, "walk", to=0.42, dur=1.6)]), SHIV(0.7, [a(1.4, "turn"), a(4.2, "walk", to=0.92, dur=2.2)])],
       sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.5, 0.5, 0.05))
f.shot(10, sky="dusk", set=HIM, cast=[ASUR(0.05, [a(0.6, "walk", to=0.3, dur=3.4), a(4.6, "walk", to=0.62, dur=2.4)]), SHIV(0.55, [a(0.4, "walk", to=0.8, dur=3.4), a(4.4, "walk", to=1.4, dur=2.2)], "right")],
       sfx=[{"t": 0.3, "kind": "storm_wind"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(11, sky="day", set=[{"piece": "clouds", "count": 4}, {"piece": "sunrise", "x": 0.5, "y": 0.36}],
       cast=[INDRA(0.35, [a(0.4, "raise_arm")]), NARAD(0.68, [a(1.8, "bow")])], transition="dissolve", camera=cam(0.5))
f.shot(12, sky="kshir", set=[{"piece": "milk_ocean", "y": 0.78}, {"piece": "clouds", "count": 2}],
       cast=[SHIV(0.1, [a(0.4, "walk", to=0.32, dur=2.0)], "right"), VISH(0.72, [a(3.0, "bless")])], transition="glide", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.shot(13, sky="dawn", set=VAN, cast=[ASUR(0.3, [a(2.8, "startle")]), BATU(0.6, [a(0.4, "enter_fade"), a(4.2, "pranam")])], transition="dissolve",
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.6, 0.55, 0.05))
f.shot(14, sky="dawn", set=VAN, cast=[ASUR(0.3, [a(3.0, "nod")]), BATU(0.6, [a(0.4, "offer")])], camera=cam(0.5, 0.55, 0.05))
f.shot(15, sky="dawn", set=VAN, cast=[ASUR(0.3, [a(0.4, "speak", dur=2), a(1.0, "raise_arm")]), BATU(0.6, [a(3.0, "raise_arm"), a(4.4, "nod")])], camera=cam(0.45, 0.55, 0.05))
f.shot(16, sky="dusk", set=VAN, cast=[ASUR(0.3, [a(2.8, "nod")]), BATU(0.6, [a(0.4, "raise_arm")])], camera=cam(0.6, 0.55, 0.05))
f.shot(17, sky="dusk", set=[{"piece": "hills"}, {"piece": "clouds", "count": 2, "dark": True}, {"piece": "lightning", "at": [1.6]}],
       cast=[ASUR(0.42, [a(0.4, "raise_arm"), a(1.7, "startle"), a(2.0, "fall")]), BATU(0.7, [a(4.2, "bless")])], transition="slit",
       sfx=[{"t": 1.6, "kind": "thunder"}], camera=cam(0.4, 0.5, 0.06))
f.shot(18, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.36}, {"piece": "flowers", "count": 32}, {"piece": "clouds", "count": 3}],
       cast=[SHIV(0.25, None, "right"), VISH(0.6, [a(0.4, "enter_fade"), a(3.0, "bless")], pose="darshan"), c("rishi_g", "sage", 0.86, "left", None, [a(2.2, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5), thumb=True)
f.shot(19, upto="उसका", sky="kailash", set=KAIL, cast=[SHIV(0.5, [a(0.4, "bless")], pose="darshan")], transition="dissolve", sfx=[{"t": 0.3, "kind": "bell"}],
       camera=cam(0.5, 0.45, 0.05))
f.shot(19, sky="kailash", set=KAIL, cast=[SHIV(0.5, [a(0.3, "bless")], pose="meditate")], transition="dissolve", camera=cam(0.5, 0.5, 0.05))
f.shot(20, sky="kailash", set=KAIL + [{"piece": "flowers", "count": 26}], cast=[SHIV(0.5, [a(0.4, "bless")], pose="darshan")], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.save("Vrikasur")
