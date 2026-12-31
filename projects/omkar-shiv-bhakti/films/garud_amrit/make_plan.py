import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "गरुड़"}] if not WIDE else [{"piece": "hills"}, {"piece": "sunrise", "x": 0.2, "y": 0.42}, {"piece": "clouds", "count": 3}, {"piece": "birds", "count": 3}]
ASH = [{"piece": "hut", "x": 0.88}, {"piece": "hills"}, {"piece": "banyan", "x": 0.08}]
NAG = [{"piece": "patal"}]
VAIK = [{"piece": "clouds", "count": 4}, {"piece": "sunrise", "x": 0.55, "y": 0.4}, {"piece": "flowers", "count": 16}]
GAR = lambda x=0.6, acts=None, facing="left", fly=False, held="none", **kw: c("garuda", "garuda", x, facing, {"flap": fly, "held": held}, acts, **kw)
VINATA = lambda x=0.3, acts=None, facing="right", **kw: c("vinata", "woman", x, facing, {"color": "teal", "held": "none"}, acts, **kw)
KADRU = lambda x=0.7, acts=None, facing="left", **kw: c("kadru", "woman", x, facing, {"color": "oxblood", "held": "none"}, acts, **kw)
NAGA = lambda id_, x, acts=None, facing="left", **kw: c(id_, "snake", x, facing, None, acts, **kw)
VASUKI = lambda x=0.72, acts=None, facing="left", **kw: c("vasuki", "vasuki", x, facing, None, acts, **kw)
INDRA = lambda x=0.8, acts=None, facing="left", held=None, **kw: c("indra", "indra", x, facing, {"held": held} if held else None, acts, **kw)
DEVA = lambda id_, x, acts=None, facing="right": c(id_, "soldier", x, facing, {"side": "armoured"}, acts, scale=0.9)
VISHNU = lambda x=0.55, acts=None, pose="darshan", facing="left", **kw: c("vishnu", "vishnu", x, facing, {"pose": pose}, acts, **kw)

f.thumb("गरुड़ और अमृत")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "गरुड़ और अमृत"},
       cast=[GAR(0.1, [a(0.4, "fly", to=0.6, y=0.6, dur=4.2)], "right", fly=True, y=0.62, scale=0.7)], sfx=[{"t": 0.3, "kind": "sitar"}, {"t": 0.5, "kind": "swish"}], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="day", set=ASH, cast=[VINATA(0.25, [a(1.6, "pranam")]), c("kashyap", "sage", 0.5, "right", {"color": "cream", "held": "staff"}, [a(0.4, "bless")]), KADRU(0.72, [a(2.6, "pranam")])],
       transition="dissolve", camera=cam(0.5))
f.shot(3, sky="day", set=ASH, cast=[KADRU(0.15, [a(0.4, "raise_arm")], "right"), VASUKI(0.38, [a(1.0, "rear")], "right"), NAGA("naga2", 0.5, [a(1.6, "rear")], "right", scale=0.8),
       VINATA(0.63, [a(3.0, "offer")], "right"), GAR(0.82, [a(4.0, "bow")])], camera=cam(0.5))
f.shot(4, sky="dusk", set=[{"piece": "hills"}, {"piece": "clouds", "count": 3}], cast=[c("uchchaihshrava", "horse", 0.5, "right", {"color": "white"}, None, layer=1, scale=0.7),
       VINATA(0.25, [a(0.4, "startle"), a(3.0, "bow")]), KADRU(0.75, [a(1.4, "point", dur=1.2), a(4.2, "raise_arm")])], sfx=[{"t": 0.4, "kind": "conch_dark"}], camera=cam(0.5))
f.shot(5, sky="patal", set=NAG, cast=[GAR(0.32, [a(0.4, "raise_arm"), a(1.6, "speak", dur=2)], "right"), VASUKI(0.72, [a(3.4, "rear")])], camera=cam(0.45))
f.shot(6, sky="patal", set=NAG, cast=[VASUKI(0.72, [a(0.4, "rear")]), GAR(0.32, [a(2.2, "bow")], "right")], camera=cam(0.6))
f.shot(7, sky="dawn", set=ASH + [{"piece": "flowers", "count": 10}], cast=[VINATA(0.28, [a(0.4, "bless")]), GAR(0.55, [a(1.4, "bow"), a(3.0, "fly", to=1.2, y=0.3, dur=2.4)], "left")],
       sfx=[{"t": 3.0, "kind": "swish"}], camera=cam(0.45))
f.shot(8, sky="day", set=[{"piece": "himalaya"}, {"piece": "clouds", "count": 4}, {"piece": "dust"}], cast=[GAR(-0.1, [a(0.3, "fly", to=0.95, y=0.6, dur=4.4)], "right", fly=True, y=0.62, scale=0.75)],
       sfx=[{"t": 0.3, "kind": "storm_wind", "end": 4.5}], camera=cam(0.5, 0.45, 0.04, "pan_right"))
f.shot(9, sky="dusk", set=[{"piece": "clouds", "count": 3}, {"piece": "fire", "x": 0.55, "scale": 2.2}, {"piece": "sun", "hang": True, "x": 0.55, "y": 0.28}],
       cast=[DEVA("deva1", 0.12, [a(0.4, "plant")]), DEVA("deva2", 0.3, [a(1.2, "plant")]), INDRA(0.82, [a(2.6, "raise_arm"), a(5.4, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.5))
f.shot(10, sky="dusk", set=[{"piece": "hills"}, {"piece": "river", "y": 0.62}, {"piece": "fire", "x": 0.75, "scale": 1.6}, {"piece": "smoke"}, {"piece": "rain", "lightning": False}],
       cast=[GAR(0.05, [a(0.3, "fly", to=0.6, y=0.58, dur=3.6)], "right", fly=True, y=0.6, scale=0.7)], sfx=[{"t": 0.3, "kind": "swish"}], camera=cam(0.55, 0.45, 0.04))
f.shot(11, sky="storm", set=[{"piece": "clouds", "count": 3}, {"piece": "sun", "hang": True, "x": 0.5, "y": 0.45, "scale": 2.2}, {"piece": "smoke"}],
       cast=[GAR(0.05, [a(0.3, "fly", to=0.95, y=0.6, dur=4.4)], "right", fly=True, y=0.6, scale=0.4)], sfx=[{"t": 0.3, "kind": "swish"}, {"t": 2.0, "kind": "slit_riser"}],
       camera=cam(0.5, 0.42, 0.05))
f.shot(12, sky="sunset", set=[{"piece": "clouds", "count": 4}, {"piece": "hills"}, {"piece": "birds", "count": 3}],
       cast=[GAR(0.1, [a(0.4, "fly", to=0.45, y=0.6, dur=3.2), a(4.4, "fly", to=0.8, y=0.58, dur=2.8)], "right", fly=True, held="kalash", y=0.62, scale=0.7)],
       sfx=[{"t": 0.3, "kind": "bansuri", "end": 6}], camera=cam(0.45, 0.45, 0.03, "pan_right"))
f.shot(13, sky="vaikuntha", set=VAIK, cast=[VISHNU(0.58, [a(0.4, "enter_fade"), a(2.6, "bless")], scale=0.9), GAR(0.2, [a(1.6, "pranam")], "right", held="kalash")],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.55, 0.42, 0.05))
f.shot(14, sky="vaikuntha", set=VAIK, cast=[VISHNU(0.58, [a(0.4, "bless"), a(4.4, "bless")], scale=0.9), GAR(0.2, [a(2.0, "bow")], "right", held="kalash")],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.55, 0.42, 0.05), thumb=True)
f.shot(15, sky="vaikuntha", set=VAIK, cast=[GAR(0.22, [a(0.4, "speak", dur=1.2), a(1.6, "fly", to=0.36, y=0.4, dur=1.6), a(3.6, "speak", dur=2), a(5.4, "raise_arm")], "right", fly=True, held="kalash", scale=0.72),
             VISHNU(0.64, [a(3.0, "nod"), a(6.0, "bless")], "stand", scale=0.9)],
       sfx=[{"t": 1.6, "kind": "swish"}], camera=cam(0.48, 0.42, 0.04))
f.shot(16, sky="vaikuntha", set=VAIK + [{"piece": "banner", "x": 0.86}], cast=[VISHNU(0.58, [a(0.4, "bless"), a(4.4, "bless")], scale=0.9), GAR(0.2, [a(1.6, "bow")], "right", held="kalash")],
       sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.42, 0.05))
f.shot(17, sky="day", set=ASH, cast=[VINATA(0.14, [a(3.6, "raise_arm")]), GAR(0.36, [a(0.4, "offer"), a(5.6, "bow")], "right", held="kalash"), VASUKI(0.72, [a(1.6, "rear")])], sfx=[{"t": 3.6, "kind": "bell"}], camera=cam(0.45))
f.shot(18, sky="day", set=[{"piece": "hills"}, {"piece": "reeds"}, {"piece": "clouds", "count": 3}],
       cast=[INDRA(0.6, [a(0.4, "enter_fade"), a(3.6, "exit_fade")], held="kalash"), NAGA("naga1", 0.2, [a(1.4, "rear")], "right", scale=0.8)], camera=cam(0.5))
f.shot(19, sky="sunrise", set=[{"piece": "sunrise", "x": 0.46, "y": 0.38}, {"piece": "hills"}, {"piece": "flowers", "count": 24}],
       cast=[VINATA(0.26, [a(1.6, "bless")]), GAR(0.66, [a(0.4, "bow"), a(3.6, "pranam")], "left")], transition="dissolve", camera=cam(0.5))
f.shot(20, sky="vaikuntha", set=VAIK, cast=[VISHNU(0.58, [a(0.4, "bless")], scale=0.9), GAR(0.2, [a(0.6, "pranam")], "right")], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.42, 0.04))
f.save("Garud Amrit")
