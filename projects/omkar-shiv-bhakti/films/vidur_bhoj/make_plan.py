import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "विदुर"}] if not WIDE else [{"piece": "palace", "x": 0.12}, {"piece": "lamp", "x": 0.9}, {"piece": "flowers", "count": 12}]
HASTI = [{"piece": "city_gate", "x": 0.84}, {"piece": "hills"}]
MAHAL = [{"piece": "palace", "x": 0.86}, {"piece": "throne", "x": 0.68}, {"piece": "lamp", "x": 0.12}, {"piece": "flowers", "count": 10, "x0": 0.4, "x1": 0.95}]
# Vidura's house in Hastinapura (CE 5.89.34 vesma vidurasya): a house, not a leaf hut
KUTI = [{"piece": "palace", "x": 0.86}, {"piece": "trees"}, {"piece": "flowers", "count": 8, "x0": 0.05, "x1": 0.6}]
KUTI_IN = [{"piece": "pillar", "x": 0.9}, {"piece": "lamp", "x": 0.1}, {"piece": "lamp", "x": 0.78}]
LIGHT = [{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "lotus_lake", "y": 0.78}, {"piece": "flowers", "count": 24}]
KR = lambda x=0.5, acts=None, facing="left", opts=None, **kw: c("krishna", "krishna", x, facing, {"held": "none", **(opts or {})}, acts, **kw)
KRD = lambda x=0.5, acts=None, **kw: c("krishna_d", "krishna", x, "right", {"pose": "darshan"}, acts, **{"scale": 1.1, **kw})
DUR = lambda x=0.72, acts=None, facing="left", **kw: c("duryodhan", "king", x, facing, {"color": "oxblood", "held": "none"}, acts, **kw)
VIDUR = lambda x=0.3, acts=None, facing="right", opts=None, **kw: c("vidur", "old_man", x, facing, {"color": "cream", "held": "staff", **(opts or {})}, acts, **kw)

f.thumb("विदुर जी का भोजन")
f.shot(1, sky="dusk", set=BOX, title={"hindi": "विदुर जी का भोजन"}, cast=[VIDUR(0.32, [a(0.4, "offer"), a(4.0, "pranam")], opts={"pose": "sitg", "held": "kalash"}),
       KR(0.52, [a(1.6, "nod"), a(4.4, "bless")], opts={"pose": "sitg"})], sfx=[{"t": 0.3, "kind": "bansuri", "end": 6.0}], camera=cam(0.42, 0.55, 0.04))
f.shot(2, sky="day", set=HASTI, cast=[KR(-0.1, [a(0.4, "walk", to=0.45, dur=3.0), a(4.2, "raise_arm")], "right")], transition="glide",
       sfx=[{"t": 0.3, "kind": "tabla"}], camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(3, sky="day", set=HASTI + [{"piece": "flowers", "count": 20}], cast=[KR(0.3, [a(0.4, "bless")], "right"),
       c("praja", "villager", 0.52, "left", {"color": "terracotta", "held": "none"}, [a(1.0, "bow")]), c("nagari", "woman", 0.7, "left", {"color": "ochre", "headwear": "veil", "held": "lamp"}, [a(1.8, "offer")])],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.shot(4, sky="dusk", set=MAHAL, cast=[DUR(0.42, [a(0.4, "offer"), a(3.0, "raise_arm")], "right")], transition="glide", sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.5))
f.shot(5, sky="dusk", set=MAHAL, cast=[KR(0.28, [a(0.6, "raise_arm"), a(3.0, "nod")], "right"), DUR(0.58, [a(1.6, "offer")])], camera=cam(0.4))
f.shot(6, sky="dusk", set=MAHAL, cast=[KR(0.28, [a(0.4, "speak", dur=2), a(2.6, "raise_arm")], "right"), DUR(0.58, [a(4.4, "nod")])], transition="dissolve", camera=cam(0.35, 0.5, 0.05))
f.shot(7, sky="dusk", set=MAHAL, cast=[KR(0.28, [a(0.4, "point", dur=1.2), a(3.0, "raise_arm")], "right"), DUR(0.58, [a(2.0, "startle")])], camera=cam(0.5))
f.shot(8, sky="sunset", set=KUTI, cast=[KR(0.05, [a(0.4, "walk", to=0.55, dur=3.2), a(4.0, "pranam")], "right")], transition="glide",
       sfx=[{"t": 0.3, "kind": "bansuri", "end": 5.0}], camera=cam(0.45, 0.5, 0.03, "pan_right"))
BHISHMA = lambda x, acts=None, facing="right", **kw: c("bhishma", "old_man", x, facing, {"color": "ochre", "held": "none"}, acts, **kw)
DRONA = lambda x, acts=None, facing="right", **kw: c("drona", "sage", x, facing, {"color": "terracotta", "held": "dhanush"}, acts, **kw)
KRIPA = lambda x, acts=None, facing="right", **kw: c("kripa", "sage", x, facing, {"color": "teal", "held": "none"}, acts, **kw)
VIPRA = lambda id_, x, acts=None, facing="left": c(id_, "sage", x, facing, {"color": "cream", "held": "none"}, acts, scale=0.9)
f.shot(9, sky="day", set=KUTI, cast=[KR(0.66, [a(4.6, "nod")], "left"), BHISHMA(-0.1, [a(0.3, "walk", to=0.4, dur=2.2), a(3.4, "offer")]), DRONA(-0.24, [a(0.5, "walk", to=0.26, dur=2.2), a(3.8, "point", dur=1.2)]),
       KRIPA(-0.38, [a(0.7, "walk", to=0.12, dur=2.2), a(4.2, "offer")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.45))
f.shot(10, sky="day", set=KUTI, cast=[KR(0.66, [a(0.4, "speak", dur=1.6), a(1.0, "raise_arm"), a(2.6, "bless")], "left"), BHISHMA(0.4, [a(2.2, "bow"), a(3.6, "walk", to=-0.15, dur=2.0)], "left"),
       DRONA(0.26, [a(2.4, "bow"), a(3.8, "walk", to=-0.3, dur=2.0)], "left"), KRIPA(0.12, [a(2.6, "bow"), a(4.0, "walk", to=-0.45, dur=2.0)], "left")], camera=cam(0.5))
f.shot(11, sky="day", set=KUTI_IN + [{"piece": "flowers", "count": 12}], cast=[VIDUR(0.34, [a(0.4, "pranam"), a(1.8, "offer"), a(3.6, "raise_arm"), a(5.4, "bow")], opts={"held": "lamp"}),
       KR(0.62, [a(4.4, "bless")], opts={"pose": "sitg"})], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.48, 0.55, 0.05))
f.shot(12, sky="day", set=KUTI_IN + [{"piece": "flowers", "count": 18, "x0": 0.42, "x1": 0.8}], cast=[VIDUR(-0.1, [a(0.3, "walk", to=0.36, dur=2.0), a(2.6, "offer"), a(4.0, "offer"), a(5.6, "pranam")], opts={"held": "kalash"}),
       KR(0.62, [a(4.6, "nod")], opts={"pose": "sitg"})], transition="dissolve", camera=cam(0.48, 0.55, 0.05))
f.shot(13, sky="day", set=KUTI, cast=[KR(0.3, [a(0.4, "offer"), a(3.2, "offer")], "right", opts={"held": "kalash"}), VIPRA("vipra1", 0.56, [a(1.4, "bow"), a(4.4, "bless")]),
       VIPRA("vipra2", 0.72, [a(2.0, "bow"), a(4.8, "bless")])], transition="dissolve", camera=cam(0.45))
f.shot(14, sky="day", set=KUTI_IN, cast=[VIDUR(0.36, [a(0.4, "speak", dur=2.2), a(1.2, "raise_arm"), a(3.8, "pranam")], opts={"pose": "sitg", "held": "kalash"}),
       KR(0.62, [a(2.6, "nod"), a(4.6, "bless")], opts={"pose": "sitg"})], camera=cam(0.5, 0.55, 0.05))
f.shot(15, sky="sunset", set=KUTI_IN + [{"piece": "flowers", "count": 22}], cast=[VIDUR(0.36, [a(0.4, "offer"), a(4.6, "pranam")], opts={"pose": "sitg", "held": "kalash"}),
       KR(0.62, [a(1.6, "raise_arm"), a(3.4, "bless")], opts={"pose": "sitg"})], transition="slit", sfx=[{"t": 0.3, "kind": "bansuri", "end": 6.4}], camera=cam(0.48, 0.5, 0.05), thumb=True)
f.shot(16, sky="lotus", set=LIGHT, cast=[KRD(0.5, [a(0.4, "enter_fade"), a(3.0, "bless")])], sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.42, 0.04))
f.shot(17, sky="lotus", set=LIGHT, cast=[VIDUR(0.2, [a(0.4, "offer"), a(4.2, "bow")], opts={"held": "padma"}), KRD(0.5, [a(2.4, "bless"), a(6.4, "raise_arm")]),
       c("nagari", "woman", 0.8, "left", {"color": "ochre", "headwear": "veil", "held": "kalash"}, [a(1.2, "offer"), a(5.4, "pranam")])], transition="dissolve", sfx=[{"t": 2.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04))
f.shot(18, sky="sunrise", set=KUTI, cast=[VIDUR(0.3, [a(0.4, "pranam"), a(2.6, "bow")], opts={"held": "none"}), KR(0.58, [a(1.0, "bless")], "left")], transition="glide", camera=cam(0.5))
f.shot(19, sky="lotus", set=LIGHT, cast=[KRD(0.5, [a(0.3, "bless")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.42, 0.04))
f.save("Vidur ji ka Bhojan")
