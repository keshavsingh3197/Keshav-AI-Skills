import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "नारद मोह"}] if not WIDE else [{"piece": "himalaya"}, {"piece": "clouds", "count": 3}]
HIM = [{"piece": "himalaya"}, {"piece": "clouds", "count": 3}]
CAVE = [{"piece": "himalaya"}, {"piece": "mist"}]
KAIL = [{"piece": "kailash", "x": 0.5}, {"piece": "clouds", "count": 2}]
VAIK = [{"piece": "clouds", "count": 4}, {"piece": "sunrise", "x": 0.55, "y": 0.4}, {"piece": "flowers", "count": 16}]
CITY = [{"piece": "palace", "x": 0.84}, {"piece": "city_gate", "x": 0.14}, {"piece": "flowers", "count": 12}, {"piece": "banner", "x": 0.5}]
SABHA = [{"piece": "palace", "x": 0.86}, {"piece": "throne", "x": 0.62}, {"piece": "flowers", "count": 14}]
SABHA2 = [{"piece": "throne", "x": 0.92}, {"piece": "banner", "x": 0.12}, {"piece": "flowers", "count": 14}]
LAKE = [{"piece": "hills"}, {"piece": "trees"}, {"piece": "lotus_lake", "y": 0.8}]
SHESH = lambda acts=None: c("shesha", "sheshnag5", 0.46, "left", None, acts, y=0.86, scale=0.9, layer=0)
NARAD = lambda x=0.3, acts=None, facing="right", opts=None, **kw: c("narad", "narad", x, facing, opts, acts, **kw)
KAMA = lambda x=0.3, acts=None, facing="right", **kw: c("kama", "kamdev", x, facing, None, acts, **kw)
INDRA = lambda x=0.3, acts=None, facing="right", **kw: c("indra", "indra", x, facing, None, acts, **kw)
SHIV = lambda x=0.7, acts=None, facing="left", **kw: c("shiva", "shiva", x, facing, {"pose": "darshan"}, acts, **kw)
VISH = lambda x=0.65, acts=None, facing="left", pose="darshan", **kw: c("vishnu", "vishnu", x, facing, {"pose": pose}, acts, **kw)
KUMARI = lambda x=0.6, acts=None, facing="left", **kw: c("kumari", "queen", x, facing, {"color": "teal", "held": "none"}, acts, **kw)
GANA = lambda id_, x, acts=None, facing="right", color="black", **kw: c(id_, "man", x, facing, {"color": color, "headwear": "jata", "held": "none"}, acts, **{"scale": 0.9, **kw})
RAJA = lambda id_, x, color, acts=None, facing="right", **kw: c(id_, "king", x, facing, {"color": color, "held": "none"}, acts, **{"scale": 0.88, **kw})

f.thumb("नारद मोह")
f.shot(1, sky="snow", set=BOX, title={"hindi": "नारद मोह"},
       cast=[NARAD(0.12, [a(0.4, "walk", to=0.34, dur=2.6), a(4.2, "raise_arm")])], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.35, 0.5, 0.04))
f.shot(2, sky="cave", set=CAVE, cast=[NARAD(0.5, [a(0.4, "bow"), a(2.0, "close_eyes", dur=1.6), a(4.2, "bless")], opts={"pose": "sitg"})],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.5}], camera=cam(0.5, 0.55, 0.05))
f.shot(3, sky="day", set=[{"piece": "clouds", "count": 4}, {"piece": "sunrise", "x": 0.5, "y": 0.36}],
       cast=[INDRA(0.3, [a(0.4, "raise_arm"), a(1.8, "point", dur=1.2)]), KAMA(0.68, [a(2.2, "bow"), a(4.2, "walk", to=1.15, dur=1.8)], "left")],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.5))
f.shot(4, sky="cave", set=CAVE + [{"piece": "flowers", "count": 16}],
       cast=[KAMA(0.2, [a(0.4, "draw_bow"), a(1.6, "release"), a(3.0, "startle")]), NARAD(0.64, [a(2.4, "bless")], "left", opts={"pose": "sitg"})],
       sfx=[{"t": 1.6, "kind": "swish"}], camera=cam(0.45, 0.55, 0.04))
f.shot(5, sky="snow", set=HIM, cast=[NARAD(0.45, [a(0.4, "raise_arm"), a(2.4, "nod"), a(4.2, "raise_arm")])], transition="dissolve", camera=cam(0.45, 0.45, 0.05))
f.shot(6, upto="विष्णु", sky="kailash", set=KAIL, cast=[NARAD(0.3, [a(0.4, "raise_arm"), a(1.6, "point", dur=1.2)]), SHIV(0.7, [a(2.2, "nod")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.shot(6, sky="kshir", set=[{"piece": "milk_ocean", "y": 0.8}, {"piece": "clouds", "count": 2}],
       cast=[SHESH(), VISH(0.46, [a(1.4, "nod")], pose="recline", y=0.7), NARAD(0.25, [a(0.3, "raise_arm")])], transition="glide", camera=cam(0.45))
f.shot(7, sky="kshir", set=[{"piece": "milk_ocean", "y": 0.8}, {"piece": "clouds", "count": 2}],
       cast=[SHESH(), VISH(0.46, [a(0.4, "bless"), a(4.2, "bless")], pose="recline", y=0.7)], sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.55, 0.05))
f.shot(8, sky="day", set=CITY, cast=[NARAD(0.1, [a(0.4, "walk", to=0.3, dur=2.4), a(3.2, "startle")]), KUMARI(0.62, [a(4.2, "enter_fade")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.45))
f.shot(9, sky="day", set=CITY, cast=[NARAD(0.3, [a(0.4, "startle"), a(2.4, "raise_arm")]), KUMARI(0.62, [a(4.2, "offer")], "left")], camera=cam(0.5))
f.shot(10, sky="day", set=CITY, cast=[NARAD(0.3, [a(0.4, "raise_arm"), a(3.6, "bow")]), VISH(0.66, [a(1.6, "enter_fade"), a(3.0, "nod")])],
       transition="glide", camera=cam(0.5))
f.shot(11, sky="vaikuntha", set=VAIK, cast=[NARAD(0.3, [a(2.4, "bow")]), VISH(0.64, [a(0.4, "bless"), a(4.2, "bless")])], sfx=[{"t": 0.4, "kind": "bell"}],
       camera=cam(0.6, 0.45, 0.05))
f.shot(12, sky="day", set=SABHA, cast=[GANA("gana1", 0.14, [a(0.4, "raise_arm"), a(2.0, "point", dur=1.2), a(4.2, "raise_arm")]),
       GANA("gana2", 0.28, [a(1.0, "nod"), a(3.0, "raise_arm")], color="indigo"), NARAD(0.47, [a(2.6, "startle")], "left", opts={"face": "monkey"})],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "tabla"}], camera=cam(0.4))
f.shot(13, sky="day", set=SABHA2, cast=[VISH(0.74, [a(0.4, "enter_fade"), a(4.2, "bless")], scale=0.95), KUMARI(0.3, [a(0.6, "walk", to=0.48, dur=1.4), a(2.2, "offer")], "right")],
       sfx=[{"t": 2.0, "kind": "bell"}], camera=cam(0.55))
f.shot(14, sky="lotus", set=LAKE, cast=[NARAD(0.45, [a(0.4, "bow"), a(3.0, "startle")], opts={"face": "monkey"})],
       transition="dissolve", sfx=[{"t": 3.0, "kind": "swish"}], camera=cam(0.45, 0.45, 0.06))
f.shot(15, sky="dusk", set=VAIK, cast=[NARAD(0.3, [a(0.4, "raise_arm"), a(2.2, "point", dur=1.6), a(4.2, "raise_arm"), a(8.0, "raise_arm")], opts={"face": "monkey"}),
       VISH(0.66, [a(6.0, "nod")])], sfx=[{"t": 0.4, "kind": "thunder"}], camera=cam(0.4, 0.5, 0.05))
f.shot(16, sky="vaikuntha", set=VAIK, cast=[VISH(0.62, [a(0.4, "bless"), a(4.2, "bless")]), NARAD(0.3, [a(3.0, "enter_fade")])],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.55, 0.45, 0.05))
f.shot(17, sky="vaikuntha", set=VAIK, cast=[VISH(0.62, [a(2.6, "bless")]), NARAD(0.34, [a(0.4, "bow"), a(4.4, "bow")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.5, 0.06), thumb=True)
f.shot(18, sky="sunrise", set=VAIK, cast=[VISH(0.6, [a(0.4, "bless"), a(4.2, "bless")]), NARAD(0.3, [a(2.2, "raise_arm")])], camera=cam(0.5, 0.45, 0.04))
f.shot(19, sky="vaikuntha", set=VAIK + [{"piece": "flowers", "count": 24}], cast=[VISH(0.5, [a(0.4, "bless"), a(4.0, "bless")], scale=1.05)],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.04))
f.save("Narad Moh")
