import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "अशोक वाटिका"}] if not WIDE else [{"piece": "stars"}, {"piece": "big_moon", "x": 0.2, "y": 0.2}, {"piece": "banyan", "x": 0.75}]
VATIKA = [{"piece": "stars"}, {"piece": "big_moon", "x": 0.15, "y": 0.2}, {"piece": "banyan", "x": 0.62}, {"piece": "flowers", "count": 12}]
HAN = lambda x=0.6, acts=None, facing="left", opts=None, **kw: c("hanuman", "hanuman", x, facing, opts, acts, **kw)
HAN_S = lambda x=0.64, acts=None, opts=None: c("hanuman_s", "hanuman", x, "left", {"held": "none", **(opts or {})}, acts, y=0.4, scale=0.38)
SITA = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("sita", "sita", x, facing, {"pose": "sit", **(opts or {})}, acts, **kw)
RAVAN = lambda x=0.75, acts=None, facing="left", **kw: c("ravan", "ravan", x, facing, None, acts, **{"scale": 0.9, **kw})
VIBH = lambda x=0.68, acts=None, facing="left", **kw: c("vibhishan", "king", x, facing, {"color": "teal", "held": "none"}, acts, **kw)

f.thumb("अशोक वाटिका")
f.shot(1, sky="court" if not WIDE else "night", set=BOX, title={"hindi": "अशोक वाटिका"}, cast=[HAN(0.2, [a(0.4, "fly", to=0.45, y=0.42, dur=2.6)], "right", opts={"pose": "fly"})], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="sea", set=[{"piece": "river"}, {"piece": "lanka", "x": 0.86, "scale": 0.45}, {"piece": "clouds", "count": 3}],
       cast=[HAN(0.05, [a(0.3, "fly", to=0.7, y=0.38, dur=4.2)], "right", opts={"pose": "fly"})], sfx=[{"t": 0.3, "kind": "swish"}], camera=cam(0.5, 0.45, 0.03, "pan_right"))
f.shot(3, sky="night", set=[{"piece": "lanka", "x": 0.5, "scale": 0.7}, {"piece": "torches"}], cast=[HAN(0.2, [a(0.3, "walk", to=0.75, dur=4)], "right", opts={"held": "none"}, scale=0.4)],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(4, sky="night", set=[{"piece": "palace", "x": 0.82}, {"piece": "lamp", "x": 0.6}, {"piece": "stars"}], cast=[HAN(0.3, [a(0.4, "point", dur=1.4), a(2.2, "startle")], "right"), VIBH(0.62, [a(3.0, "walk", to=0.55, dur=1.4)])],
       camera=cam(0.5))
f.shot(5, sky="night", set=[{"piece": "palace", "x": 0.85}, {"piece": "stars"}], cast=[HAN(0.3, [a(1.8, "pranam")], "right"), VIBH(0.6, [a(0.4, "point", dur=1.6), a(3.4, "bless")])], camera=cam(0.45))
f.shot(6, sky="moonlit", set=VATIKA, cast=[SITA(0.45, [a(0.4, "close_eyes", dur=1.6), a(2.6, "bow")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "sarangi"}],
       camera=cam(0.45, 0.6, 0.06, "push"))
f.shot(7, sky="moonlit", set=VATIKA, cast=[SITA(0.4), HAN_S(0.64, [a(0.4, "enter_fade"), a(2.4, "nod"), a(3.8, "bow")])], camera=cam(0.6, 0.45, 0.06, "push"))
f.shot(8, sky="night", set=VATIKA + [{"piece": "torches"}], cast=[SITA(0.35, [a(2.6, "close_eyes", dur=1)]), RAVAN(1.15, [a(0.3, "walk", to=0.86, dur=2), a(2.6, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.5))
f.shot(9, sky="night", set=VATIKA, cast=[SITA(0.35, [a(0.4, "offer"), a(2.4, "raise_arm")]), RAVAN(0.86, [a(1.6, "startle")])], camera=cam(0.5))
f.shot(10, sky="night", set=VATIKA, cast=[RAVAN(0.86, [a(0.4, "exit_fade")]), SITA(0.4, [a(1.6, "raise_arm"), a(3.4, "close_eyes", dur=1)])], sfx=[{"t": 1.6, "kind": "sarangi"}], camera=cam(0.45, 0.55, 0.05))
f.shot(11, sky="moonlit", set=VATIKA, cast=[SITA(0.4), HAN_S(0.64, [a(0.4, "nod"), a(1.4, "drop_ring", to=0.5, dur=1.2), a(3.6, "bow")], opts={"held": "ring"})], camera=cam(0.55, 0.55, 0.05))
f.shot(12, sky="moonlit", set=VATIKA + [{"piece": "ring", "x": 0.5, "y": 0.84, "scale": 0.3}], cast=[SITA(0.4, [a(0.4, "startle"), a(2.2, "offer")])], sfx=[{"t": 0.4, "kind": "bell"}],
       camera=cam(0.45, 0.6, 0.07, "push"))
f.shot(13, sky="moonlit", set=VATIKA, cast=[SITA(0.4, [a(2.0, "turn")]), HAN_S(0.64, [a(0.4, "raise_arm"), a(1.4, "speak", dur=2.4), a(3.8, "bow")])], sfx=[{"t": 0.4, "kind": "bansuri"}],
       camera=cam(0.55))
f.shot(14, sky="moonlit", set=VATIKA, cast=[SITA(0.4, [a(0.4, "raise_arm"), a(1.4, "speak", dur=2)]), HAN_S(0.64, [a(3.6, "bow")])], camera=cam(0.5))
f.shot(15, sky="moonlit", set=VATIKA + [{"piece": "flowers", "count": 16}], cast=[SITA(0.38), HAN(0.85, [a(0.4, "walk", to=0.62, dur=1.6), a(2.4, "kneel", dur=1), a(3.6, "speak", dur=1.6)], scale=0.62)],
       transition="slit", sfx=[{"t": 0.4, "kind": "slit_riser"}, {"t": 2.4, "kind": "bell"}], camera=cam(0.5, 0.55, 0.05), thumb=True)
f.shot(16, sky="moonlit", set=VATIKA, cast=[SITA(0.38, [a(0.4, "close_eyes", dur=1.4), a(2.4, "bless")]), HAN(0.62, [a(1.4, "bow")], scale=0.62)], camera=cam(0.5, 0.55, 0.06, "push"))
f.shot(17, sky="dawn", set=VATIKA[2:], cast=[SITA(0.38, [a(0.4, "bless")]), HAN(0.62, [a(1.2, "kneel", dur=1), a(3.4, "bow")], scale=0.62)], transition="dissolve", camera=cam(0.5))
f.shot(18, sky="dawn", set=VATIKA[2:] + [{"piece": "flowers", "count": 22}], cast=[SITA(0.38, [a(0.4, "bless"), a(3.8, "bless")]), HAN(0.62, [a(1.6, "pranam")], scale=0.62)],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.5, 0.05, "push"))
f.shot(19, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 26}], cast=[HAN(0.5, [a(0.4, "raise_arm"), a(3.2, "bless")])], sfx=[{"t": 0.3, "kind": "conch"}],
       camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(20, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 30}], cast=[HAN(0.5, [a(0.4, "bow")])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Ashok Vatika")
