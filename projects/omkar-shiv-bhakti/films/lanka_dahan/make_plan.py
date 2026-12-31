import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
FIRE = lambda x, s=2.0: {"piece": "fire", "x": x, "scale": s}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "लंका दहन"}] if not WIDE else [{"piece": "lanka", "x": 0.3, "scale": 0.6}, FIRE(0.2), FIRE(0.42), {"piece": "smoke"}]
HALL = [{"piece": "lanka_hall"}, {"piece": "lanka_throne", "x": 0.8}, {"piece": "torches"}]
VATIKA = [{"piece": "stars"}, {"piece": "big_moon", "x": 0.15, "y": 0.2}, {"piece": "banyan", "x": 0.62}, {"piece": "flowers", "count": 12}]
GROVE = [{"piece": "trees"}, {"piece": "banyan", "x": 0.75}, {"piece": "flowers", "count": 10}]
BURN = [{"piece": "lanka", "x": 0.5, "scale": 0.8}, FIRE(0.2), FIRE(0.5, 2.2), FIRE(0.8), {"piece": "smoke"}]
HAN = lambda x=0.35, acts=None, facing="right", opts=None, **kw: c("hanuman", "hanuman", x, facing, opts, acts, **kw)
HAN_F = lambda x, acts=None, facing="right": c("hanuman", "hanuman", x, facing, {"pose": "fly"}, acts, y=0.6)
SITA = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("sita", "sita", x, facing, {"pose": "sit", **(opts or {})}, acts, **kw)
RAVAN = lambda x=0.8, acts=None, facing="left", **kw: c("ravan", "ravan", x, facing, {"pose": "sit"}, acts, **{"scale": 0.9, **kw})
MEGH = lambda x=0.2, acts=None, facing="right", opts=None, **kw: c("meghnad", "meghnad", x, facing, {"held": "shakti", **(opts or {})}, acts, **kw)
VIBH = lambda x=0.55, acts=None, facing="right", **kw: c("vibhishan", "king", x, facing, {"color": "teal", "held": "none"}, acts, **kw)
RAK = lambda id_, x, acts=None, facing="left", **kw: c(id_, "rakshasa", x, facing, None, acts, **kw)

f.thumb("लंका दहन")
f.shot(1, sky="ember", set=BOX, title={"hindi": "लंका दहन"}, cast=[HAN_F(0.05, [a(0.4, "fly", to=0.3, y=0.6, dur=3), a(4.2, "fly", to=0.5, y=0.6, dur=2.6)])],
       sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.35, 0.5, 0.04))
f.shot(2, sky="day", set=GROVE, cast=[SITA(0.15, None, opts={"held": "none"}), HAN(0.45, [a(0.4, "pound"), a(2.0, "walk", to=0.6, dur=1.6), a(4.2, "pound")])],
       sfx=[{"t": 0.5, "kind": "thud"}, {"t": 4.3, "kind": "thud"}], camera=cam(0.5))
# 3: Ravana's warriors, Akshakumara among them, come and are slain by Hanuman (they fall and fade: no gore)
f.shot(3, sky="day", set=GROVE, cast=[HAN(0.3, [a(0.3, "raise_arm"), a(1.3, "walk", to=0.42, dur=0.5), a(1.9, "strike"), a(3.2, "strike"), a(3.9, "walk", to=0.6, dur=0.6), a(4.7, "strike"), a(6.3, "raise_arm")]),
       RAK("r1", 1.05, [a(0.2, "walk", to=0.56, dur=1.3), a(2.1, "fall"), a(3.4, "exit_fade")]),
       RAK("r2", 1.2, [a(0.4, "walk", to=0.7, dur=1.4), a(3.4, "fall"), a(4.4, "exit_fade")]),
       RAK("akshakumar", 1.35, [a(1.4, "walk", to=0.84, dur=1.6), a(3.6, "walk", to=0.76, dur=0.8), a(4.9, "fall"), a(6.2, "exit_fade")], scale=0.88)],
       sfx=[{"t": 2.1, "kind": "thud"}, {"t": 3.4, "kind": "thud"}, {"t": 4.9, "kind": "thud"}], camera=cam(0.55))
f.shot(4, sky="dusk", set=[{"piece": "trees"}, {"piece": "hills"}, {"piece": "shakti_bolt", "t0": 1.1, "t1": 2.4}],
       cast=[MEGH(0.18, [a(0.4, "raise_arm"), a(1.0, "throw")]), HAN(0.8, [a(2.4, "startle")], "left")], sfx=[{"t": 1.0, "kind": "swish"}, {"t": 2.4, "kind": "thunder"}],
       camera=cam(0.5))
f.shot(5, sky="dusk", set=[{"piece": "trees"}, {"piece": "hills"}, {"piece": "chains", "x": 0.52, "y": 0.32}, {"piece": "chains", "x": 0.73, "y": 0.32}], cast=[MEGH(0.2, [a(2.6, "raise_arm")], opts={"held": "none"}),
       HAN(0.62, [a(0.4, "bow"), a(1.8, "close_eyes", dur=1.4), a(4.2, "bow")], "left", opts={"eyes": "open"})], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.6, 0.5, 0.05, "push"))
f.shot(6, sky="asur_hall", set=HALL, cast=[RAK("r1", -0.3, [a(0.3, "walk", to=0.1, dur=2.4)], "right"), HAN(-0.1, [a(0.4, "walk", to=0.32, dur=2.4)]), RAVAN(0.8, [a(3.2, "raise_arm")])],
       transition="glide", sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.5))
f.shot(7, sky="asur_hall", set=HALL, cast=[HAN(0.32, [a(0.4, "raise_arm"), a(1.4, "speak", dur=2), a(3.8, "point", dur=1.2)]), RAVAN(0.8, [a(2.6, "turn")])], camera=cam(0.4))
f.shot(8, sky="asur_hall", set=HALL, cast=[HAN(0.32, [a(0.4, "offer"), a(1.6, "speak", dur=2), a(4.2, "raise_arm")]), RAVAN(0.8)], camera=cam(0.45))
f.shot(9, sky="asur_hall", set=HALL, cast=[HAN(0.32), RAVAN(0.8, [a(0.4, "raise_arm"), a(1.6, "point", dur=1.4), a(4.2, "raise_arm")]),
       RAK("r1", -0.15, [a(2.4, "walk", to=0.1, dur=1.4)], "right")], sfx=[{"t": 0.4, "kind": "conch_dark"}], camera=cam(0.7))
f.shot(10, sky="asur_hall", set=HALL, cast=[HAN(0.22), VIBH(0.45, [a(0.4, "offer"), a(1.6, "speak", dur=2), a(4.2, "raise_arm")]), RAVAN(0.8, [a(3.0, "turn")])],
       camera=cam(0.5))
f.shot(11, sky="asur_hall", set=HALL, cast=[HAN(0.32), RAVAN(0.8, [a(0.4, "raise_arm"), a(1.8, "point", dur=1.4), a(4.4, "raise_arm")])], sfx=[{"t": 0.4, "kind": "drums_low"}],
       camera=cam(0.65, 0.5, 0.05, "push"))
f.shot(12, sky="night", set=[{"piece": "palace", "x": 0.88}, {"piece": "torches"}, FIRE(0.38, 1.4)], cast=[RAK("r1", 0.16, [a(0.4, "offer"), a(4.2, "raise_arm")], "right"),
       HAN(0.58, [a(2.6, "nod")]), RAK("r2", 0.82, [a(1.6, "raise_arm"), a(3.4, "startle")])], camera=cam(0.45))
f.shot(13, sky="moonlit", set=VATIKA + [FIRE(0.82, 1.2)], cast=[SITA(0.4, [a(0.4, "offer"), a(1.8, "close_eyes", dur=1.4), a(4.2, "offer")], opts={"held": "none"})],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "sarangi"}], camera=cam(0.5, 0.55, 0.05, "push"))
f.shot(14, sky="night", set=[{"piece": "palace", "x": 0.88}, {"piece": "torches"}, FIRE(0.38, 1.6), {"piece": "flowers", "count": 14}],
       cast=[HAN(0.58, [a(0.4, "raise_arm"), a(2.2, "nod"), a(4.2, "bless")])], transition="slit", sfx=[{"t": 0.4, "kind": "slit_riser"}, {"t": 2.2, "kind": "bell"}],
       camera=cam(0.55, 0.55, 0.05, "push"))
f.shot(15, upto="और", sky="ember", set=[{"piece": "palace", "x": 0.85}, {"piece": "chains", "x": 0.35, "y": 0.32}, {"piece": "chains", "x": 0.56, "y": 0.32}, {"piece": "torches"}], cast=[HAN(0.45, [a(0.3, "raise_arm")], scale=0.45)],
       sfx=[{"t": 0.4, "kind": "swish"}], camera=cam(0.45, 0.5, 0.05, "push"))
f.shot(15, sky="ember", set=[{"piece": "palace", "x": 0.3}, {"piece": "palace", "x": 0.78}, FIRE(0.3), FIRE(0.78)],
       cast=[HAN_F(0.0, [a(0.3, "fly", to=0.45, y=0.6, dur=2), a(2.6, "fly", to=0.95, y=0.6, dur=2)])], sfx=[{"t": 0.3, "kind": "swish"}],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(16, sky="fire", set=BURN, cast=[HAN_F(0.05, [a(0.3, "fly", to=0.55, y=0.6, dur=3.6)])], sfx=[{"t": 0.3, "kind": "storm_wind"}], camera=cam(0.5, 0.5, 0.04, "pan_right"), thumb=True)
f.shot(17, upto="माता", sky="night", set=[{"piece": "palace", "x": 0.68}, {"piece": "lamp", "x": 0.45}, FIRE(0.12, 1.5), {"piece": "smoke"}],
       cast=[VIBH(0.3, [a(0.4, "offer")], "right")], camera=cam(0.5))
f.shot(17, sky="moonlit", set=VATIKA, cast=[SITA(0.4, [a(0.3, "bless")], opts={"held": "none"})], transition="dissolve", camera=cam(0.45, 0.55, 0.05, "push"))
f.shot(18, upto="माता", sky="sea", set=[{"piece": "sea"}, {"piece": "lanka", "x": 0.88, "scale": 0.4}, {"piece": "clouds", "count": 3}],
       cast=[HAN_F(0.75, [a(0.3, "fly", to=0.4, y=0.6, dur=2.6)], "left")], sfx=[{"t": 0.3, "kind": "swish"}], camera=cam(0.5, 0.5, 0.03, "pan_left"))
f.shot(18, sky="moonlit", set=VATIKA + [{"piece": "flowers", "count": 16}], cast=[SITA(0.3, [a(2.4, "bless")], opts={"held": "none"}),
       HAN(0.85, [a(0.3, "walk", to=0.5, dur=1.4), a(1.6, "bow")], "left", scale=0.62)], camera=cam(0.5, 0.55, 0.05))
f.shot(19, sky="dawn", set=[{"piece": "sea"}, {"piece": "lanka", "x": 0.88, "scale": 0.4}, {"piece": "sunrise", "x": 0.2, "y": 0.4}],
       cast=[HAN_F(0.85, [a(0.3, "fly", to=0.55, y=0.6, dur=3.4), a(4.2, "fly", to=0.15, y=0.6, dur=3)], "left")], sfx=[{"t": 0.4, "kind": "conch"}],
       camera=cam(0.5, 0.5, 0.03, "pan_left"))
f.shot(20, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 26}], cast=[HAN(0.5, [a(0.4, "raise_arm"), a(3.4, "bless")])],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(21, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 30}], cast=[HAN(0.5, [a(0.4, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.save("Lanka Dahan")
