import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
KAIL = [{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3}]
BOX = [{"piece": "katha_box", "at": 0.5, "name": "किरात अर्जुन"}] if not WIDE else [{"piece": "himalaya"}, {"piece": "trees"}]
VAN = [{"piece": "himalaya"}, {"piece": "trees"}]
TAPAS = [{"piece": "himalaya"}]
ALTAR = lambda x=0.42, at=None: {"piece": "shivling", "x": x, "scale": 1.0, "y": 0.8, "offering": True, **({"at": at} if at is not None else {})}
ARR = lambda x0, y0, x1, y1, t0, t1: {"piece": "shakti_bolt", "x0": x0, "y0": y0, "x1": x1, "y1": y1, "t0": t0, "t1": t1}
ARJ = lambda x=0.3, acts=None, facing="right", held="dhanush", **kw: c("arjun", "arjun", x, facing, {"held": held}, acts, **kw)
KIRAT = lambda x=0.7, acts=None, facing="left", garland=False, held="dhanush", **kw: c("kirata", "kirata_shiva", x, facing, {"held": held, **({"garland": "head"} if garland else {})}, acts, **kw)
KIRATI = lambda x=0.86, acts=None, facing="left", **kw: c("parvati", "parvati", x, facing, None, acts, **{"scale": 0.92, **kw})
SHIVA = lambda x=0.68, acts=None, facing="left", **kw: c("shiva", "shiva", x, facing, {"pose": "darshan"}, acts, **kw)
PAR = lambda x=0.86, acts=None, facing="left", **kw: c("parvati", "parvati", x, facing, None, acts, **{"scale": 0.92, **kw})
RISHI = lambda i, x, acts=None, facing="right": c(i, "sage", x, facing, None, acts, scale=0.9)
BOAR = lambda x=0.75, acts=None, facing="left", **kw: c("muka", "boar", x, facing, None, acts, **{"scale": 1.0, **kw})

f.thumb("किरात अर्जुन")
f.shot(1, sky="kailash" if WIDE else "court", set=BOX, title={"hindi": "किरात अर्जुन"},
       cast=[KIRAT(0.5, [a(0.4, "walk", to=0.42, dur=1.6), a(3.4, "raise_arm")], "left"), ARJ(0.18, [a(1.6, "pranam"), a(4.2, "bow")])],
       sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.35, 0.5, 0.04))
f.shot(2, sky="day", set=[{"piece": "hills"}, {"piece": "himalaya"}], cast=[ARJ(0.05, [a(0.3, "walk", to=0.5, dur=3.0), a(3.8, "raise_arm")])],
       transition="dissolve", camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(3, sky="snow", set=TAPAS + [{"piece": "stars"}], cast=[ARJ(0.45, [a(0.4, "kneel", dur=1), a(1.8, "bow"), a(4.4, "raise_arm")], held="none")],
       sfx=[{"t": 0.3, "kind": "drone_tanpura"}], camera=cam(0.45, 0.55, 0.06))
f.shot(4, sky="kailash", set=KAIL, cast=[RISHI("r1", 0.08, [a(0.3, "walk", to=0.24, dur=1.6)]), RISHI("r2", -0.06, [a(0.5, "walk", to=0.4, dur=1.8), a(3.0, "bow")]),
       SHIVA(0.72, [a(2.0, "nod"), a(3.8, "bless")])], camera=cam(0.5))
f.shot(5, sky="day", set=VAN, cast=[KIRAT(0.62, [a(0.4, "enter_fade"), a(3.6, "walk", to=0.55, dur=1.4)]), KIRATI(0.8, [a(0.8, "enter_fade")])],
       sfx=[{"t": 0.4, "kind": "dhol"}], camera=cam(0.65))
f.shot(6, sky="dusk", set=VAN + [{"piece": "dust"}], cast=[BOAR(1.15, [a(0.3, "walk", to=0.6, dur=2.0)]), ARJ(0.25, [a(1.6, "startle"), a(4.2, "draw_bow", dur=1.2)])],
       sfx=[{"t": 0.3, "kind": "battle_low"}], camera=cam(0.5))
f.shot(7, sky="dusk", set=VAN + [ARR(0.3, 0.5, 0.55, 0.66, 1.6, 2.2), ARR(0.92, 0.45, 0.6, 0.66, 1.6, 2.2)],
       cast=[ARJ(0.22, [a(0.3, "draw_bow", dur=1), a(1.6, "release"), a(4.0, "raise_arm")]), BOAR(0.58), KIRAT(0.9, [a(0.3, "draw_bow", dur=1), a(1.6, "release")])],
       sfx=[{"t": 1.6, "kind": "swish"}, {"t": 2.2, "kind": "strike"}], camera=cam(0.55))
f.shot(8, sky="dusk", set=VAN + [{"piece": "smoke", "x": 0.58}], cast=[BOAR(0.58, [a(0.3, "fall"), a(2.4, "exit_fade")]), ARJ(0.22, [a(1.4, "walk", to=0.32, dur=1.2)]),
       KIRAT(0.88)], sfx=[{"t": 0.3, "kind": "thud"}], camera=cam(0.55))
f.shot(9, sky="dusk", set=VAN, cast=[ARJ(0.32, [a(0.4, "point", dur=1.4), a(2.4, "raise_arm")]), KIRAT(0.66, [a(1.0, "walk", to=0.6, dur=1.2)]), KIRATI(0.84)],
       camera=cam(0.5))
f.shot(10, sky="dusk", set=VAN, cast=[ARJ(0.32, [a(4.0, "startle")]), KIRAT(0.6, [a(0.4, "raise_arm"), a(1.8, "point", dur=1.4)]), KIRATI(0.84, [a(2.4, "nod")])],
       camera=cam(0.55))
f.shot(11, sky="storm", set=VAN + [ARR(0.28, 0.5, 0.64, 0.5, 0.9, 1.4), ARR(0.28, 0.48, 0.64, 0.55, 3.3, 3.8)],
       cast=[ARJ(0.24, [a(0.3, "draw_bow", dur=0.6), a(0.9, "release"), a(2.4, "draw_bow", dur=0.8), a(3.3, "release"), a(5.0, "startle")]), KIRAT(0.66, [a(1.6, "nod"), a(4.2, "raise_arm")])],
       sfx=[{"t": 0.9, "kind": "swish"}, {"t": 3.3, "kind": "swish"}], camera=cam(0.45))
f.shot(12, sky="storm", set=VAN, cast=[ARJ(0.2, [a(0.4, "walk", to=0.4, dur=1.4), a(2.2, "raise_arm"), a(5.0, "startle")]), KIRAT(0.62, [a(2.8, "raise_arm"), a(4.2, "walk", to=0.56, dur=1)])],
       sfx=[{"t": 2.8, "kind": "wood_clack"}], camera=cam(0.45))
f.shot(13, upto="मूर्छित", sky="dusk", set=VAN + [{"piece": "dust"}], cast=[ARJ(0.28, [a(0.3, "walk", to=0.43, dur=1.0), a(1.6, "startle"), a(2.6, "kneel", dur=0.8)], held="none"),
       KIRAT(0.6, [a(0.3, "walk", to=0.55, dur=1.0), a(1.4, "strike")], held="none")], sfx=[{"t": 1.6, "kind": "thud"}], camera=cam(0.48))
f.shot(13, sky="dusk", set=VAN + [{"piece": "dust"}], cast=[c("arjun", "arjun", 0.38, "right", {"held": "none", "pose": "lie"}), KIRAT(0.64, [a(0.8, "raise_arm"), a(2.6, "nod")], held="none")],
       transition="dissolve", sfx=[{"t": 0.1, "kind": "thud"}], camera=cam(0.48, 0.6, 0.06))
f.shot(14, sky="dusk", set=VAN + [ALTAR(0.56), {"piece": "flowers", "count": 10}],
       cast=[ARJ(0.36, [a(0.4, "offer"), a(2.6, "bow"), a(5.2, "offer")], held="none")], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.48, 0.55, 0.05))
f.shot(15, sky="dusk", set=VAN + [{"piece": "flowers", "count": 12}], cast=[ARJ(0.28, [a(0.4, "turn"), a(1.4, "startle")], held="none"),
       KIRAT(0.62, [a(2.6, "raise_arm")], garland=True, held="none"), KIRATI(0.82)], camera=cam(0.6, 0.45, 0.06))
f.shot(16, sky="dusk", set=VAN + [{"piece": "flowers", "count": 16}], cast=[ARJ(0.3, [a(0.4, "walk", to=0.44, dur=1.2), a(2.0, "kneel", dur=1), a(3.4, "bow")], held="none"),
       KIRAT(0.64, [a(4.2, "offer")], garland=True, held="none"), KIRATI(0.84)], camera=cam(0.55))
f.shot(17, sky="kailash", set=TAPAS + [{"piece": "crack_light", "x": 0.64, "y": 0.72, "at": 0.4}, {"piece": "flowers", "count": 20}],
       cast=[SHIVA(0.64, [a(0.6, "enter_fade"), a(2.0, "bless"), a(4.0, "walk", to=0.56, dur=1.0), a(5.4, "raise_arm")]), PAR(0.86, [a(1.0, "enter_fade"), a(3.0, "bless")]),
             ARJ(0.3, [a(1.6, "pranam"), a(3.6, "walk", to=0.44, dur=1.2), a(5.4, "raise_arm")], held="none")],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.52, 0.5, 0.06), thumb=True)
# 18: the Pashupata first; Gandiva comes back only at the end of the line, so Arjun holds nothing through all of 18
f.shot(18, upto="दिया", sky="kailash", set=TAPAS + [ARR(0.6, 0.45, 0.36, 0.55, 1.4, 2.4), {"piece": "crack_light", "x": 0.36, "y": 0.72, "at": 2.4}],
       cast=[SHIVA(0.62, [a(0.4, "bless"), a(1.2, "offer")]), PAR(0.86), ARJ(0.34, [a(0.4, "kneel", dur=0.8), a(2.4, "raise_arm")], held="none")],
       sfx=[{"t": 1.4, "kind": "slit_riser"}, {"t": 2.4, "kind": "bell"}], camera=cam(0.48, 0.5, 0.05))
f.shot(18, sky="kailash", set=TAPAS, cast=[SHIVA(0.62, [a(0.3, "offer"), a(1.8, "bless")]), PAR(0.86), ARJ(0.36, [a(0.3, "stand"), a(0.9, "pranam"), a(2.2, "bow")], held="none")],
       camera=cam(0.5, 0.5, 0.04))
f.shot(19, sky="sunrise", set=[{"piece": "sunrise", "x": 0.85, "y": 0.4}, {"piece": "himalaya"}, {"piece": "flowers", "count": 24}],
       cast=[SHIVA(0.6, [a(0.4, "bless"), a(4.2, "bless")]), ARJ(0.32, [a(1.6, "pranam"), a(3.0, "bow")])], transition="dissolve", camera=cam(0.5))
f.shot(20, sky="kailash", set=KAIL + [{"piece": "flowers", "count": 28}], cast=[SHIVA(0.5, [a(0.4, "bless")])], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45))
f.save("Kirat Arjun")
