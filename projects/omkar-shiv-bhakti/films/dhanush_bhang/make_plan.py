import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "धनुष भंग"}] if not WIDE else [{"piece": "palace", "x": 0.82}, {"piece": "flowers", "count": 14}, {"piece": "lamp", "x": 0.12}]
SABHA = [{"piece": "palace", "x": 0.5}, {"piece": "lamp", "x": 0.1}, {"piece": "lamp", "x": 0.9}]
RAM = lambda x=0.5, acts=None, facing="right", **kw: c("ram", "ram", x, facing, None, acts, **kw)
LAK = lambda x=0.2, acts=None, facing="right", **kw: c("lakshman", "lakshman", x, facing, None, acts, **kw)
SITA = lambda x=0.7, acts=None, facing="left", opts=None, **kw: c("sita", "sita", x, facing, opts, acts, **kw)
JANAK = lambda x=0.8, acts=None, facing="left", **kw: c("janak", "king", x, facing, {"color": "cream", "held": "none"}, acts, **kw)
VM = lambda x=0.15, acts=None, facing="right", **kw: c("vishvamitra", "sage", x, facing, None, acts, **kw)
K = lambda i, x, col, acts=None, facing="left", **kw: c(i, "king", x, facing, {"color": col}, acts, **{"scale": 0.9, **kw})

f.thumb("धनुष भंग")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "धनुष भंग"}, cast=[RAM(0.4, [a(0.6, "draw_bow", dur=1.6), a(2.6, "raise_arm")])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="dawn", set=SABHA + [{"piece": "flowers", "count": 14}], cast=[JANAK(0.3, [a(0.4, "raise_arm")], "right"), SITA(0.65, [a(1.6, "pranam")])], sfx=[{"t": 0.3, "kind": "dhol"}], camera=cam(0.5))
f.shot(3, sky="dawn", set=SABHA, cast=[JANAK(0.3, [a(0.4, "point", dur=1.6), a(2.6, "offer")], "right"), SITA(0.65, [a(1.4, "close_eyes", dur=1)])], camera=cam(0.5))
f.shot(4, sky="day", set=SABHA + [{"piece": "banner"}], cast=[K("k1", 1.0, "oxblood", [a(0.3, "walk", to=0.75, dur=2)]), K("k2", 1.2, "teal", [a(0.6, "walk", to=0.55, dur=2.2)]),
       K("k3", 1.4, "ochre", [a(0.9, "walk", to=0.35, dur=2.4)])], sfx=[{"t": 0.3, "kind": "war_horn"}], camera=cam(0.5))
f.shot(5, sky="day", set=SABHA, cast=[K("k1", 0.45, "oxblood", [a(0.4, "raise_arm"), a(2.0, "startle")], "right"), K("k2", 0.75, "teal", [a(3.0, "nod")])], sfx=[{"t": 2.0, "kind": "thud"}], camera=cam(0.5))
f.shot(6, sky="day", set=SABHA + [{"piece": "dust"}], cast=[K("k1", 0.3, "oxblood", [a(0.4, "raise_arm"), a(2.4, "startle")], "right"), K("k2", 0.5, "teal", [a(0.5, "raise_arm"), a(2.6, "startle")]),
       K("k3", 0.7, "ochre", [a(0.6, "raise_arm"), a(2.8, "startle")])], sfx=[{"t": 2.4, "kind": "thud"}], camera=cam(0.5, 0.5, 0.04, "pull"))
f.shot(7, sky="dusk", set=SABHA, cast=[JANAK(0.5, [a(0.4, "raise_arm"), a(2.6, "close_eyes", dur=1)], "right")], sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.5, 0.45, 0.06, "push"))
f.shot(8, sky="dusk", set=SABHA, cast=[LAK(0.35, [a(0.4, "startle"), a(1.6, "raise_arm")]), RAM(0.55, [a(3.0, "nod")], "left")], sfx=[{"t": 0.4, "kind": "drums_low"}], camera=cam(0.45))
f.shot(9, sky="dusk", set=SABHA, cast=[VM(0.25, [a(0.4, "point", dur=1.6), a(2.6, "bless")]), RAM(0.55, [a(1.6, "turn")], "left")], camera=cam(0.45))
f.shot(10, sky="dusk", set=SABHA, cast=[VM(0.25, [a(2.2, "bless")]), RAM(0.45, [a(0.4, "bow")], "left")], camera=cam(0.4))
f.shot(11, sky="dusk", set=[{"piece": "lamp", "x": 0.2}, {"piece": "flowers", "count": 10}], cast=[SITA(0.55, [a(0.4, "pranam"), a(2.4, "close_eyes", dur=1.2)])], sfx=[{"t": 0.3, "kind": "bell"}],
       camera=cam(0.55, 0.45, 0.06, "push"))
f.shot(12, sky="dusk", set=SABHA, cast=[RAM(0.2, [a(0.4, "walk", to=0.5, dur=2.4)])], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(13, sky="dusk", set=SABHA, cast=[RAM(0.5, [a(0.3, "raise_arm"), a(1.4, "draw_bow", dur=2)])], sfx=[{"t": 1.4, "kind": "rope_creak"}], camera=cam(0.5, 0.45, 0.06, "push"))
f.shot(14, sky="storm", set=SABHA + [{"piece": "lightning", "at": [0.8]}, {"piece": "flowers", "count": 20}], cast=[RAM(0.5, [a(0.4, "release"), a(1.8, "raise_arm")])],
       transition="slit", sfx=[{"t": 0.6, "kind": "strike"}, {"t": 0.8, "kind": "thunder"}], camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(15, sky="dawn", set=SABHA + [{"piece": "flowers", "count": 30}, {"piece": "clouds", "count": 3}], cast=[RAM(0.5, [a(0.4, "bless")]), LAK(0.2, [a(1.4, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "dhol"}, {"t": 0.5, "kind": "conch"}], camera=cam(0.5))
f.shot(16, sky="dawn", set=SABHA + [{"piece": "flowers", "count": 20}], cast=[SITA(1.0, [a(0.3, "walk", to=0.7, dur=2.4)], opts={"held": "padma"}),
       c("sakhi", "woman", 1.2, "left", {"color": "teal"}, [a(0.5, "walk", to=0.88, dur=2.4)], scale=0.9), RAM(0.35)], camera=cam(0.55))
f.shot(17, sky="dawn", set=SABHA + [{"piece": "flowers", "count": 24}], cast=[SITA(0.6, [a(0.4, "offer"), a(2.6, "pranam")]), RAM(0.42, [a(1.6, "nod")])], sfx=[{"t": 0.6, "kind": "bell"}],
       camera=cam(0.5, 0.45, 0.06, "push"))
f.shot(18, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 26}], cast=[RAM(0.42, [a(0.4, "bless")]), SITA(0.6, [a(1.6, "pranam")])],
       transition="dissolve", camera=cam(0.5))
f.shot(19, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 28}],
       cast=[VM(0.15, [a(0.4, "raise_arm")]), RAM(0.42, [a(1.2, "bless")]), SITA(0.6, [a(1.8, "pranam")]), JANAK(0.85, [a(2.4, "pranam")])], camera=cam(0.5))
f.shot(20, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 30}],
       cast=[VM(0.15, [a(0.4, "bow")]), RAM(0.42), SITA(0.6), JANAK(0.85, [a(0.5, "bow")])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Dhanush Bhang")
