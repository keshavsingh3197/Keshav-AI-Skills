import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "श्रवण कुमार"}] if not WIDE else [{"piece": "palace", "x": 0.6}, {"piece": "stars"}, {"piece": "lamp", "x": 0.92}]
PAL = [{"piece": "palace", "x": 0.6}, {"piece": "lamp", "x": 0.92}, {"piece": "stars"}]
FOREST = [{"piece": "hills"}, {"piece": "trees"}]
SARAYU = [{"piece": "river"}, {"piece": "reeds"}, {"piece": "trees"}, {"piece": "rain"}, {"piece": "clouds", "count": 2}]
ASHRAM = [{"piece": "parnakuti", "x": 0.85}, {"piece": "hills"}, {"piece": "trees"}]
DAS = lambda x=0.5, acts=None, facing="left", **kw: c("dasharatha", "king", x, facing, {"color": "cream", "held": "none", "beard": "full"}, acts, **kw)
KAUS = lambda x=0.75, acts=None, facing="left", **kw: c("kaushalya", "queen", x, facing, {"color": "teal"}, acts, **kw)
YD = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("yuva_dasharatha", "king", x, facing, {"color": "indigo", "held": "dhanush", "beard": "short", **(opts or {})}, acts, **kw)
SHR = lambda x=0.5, acts=None, facing="right", opts=None, **kw: c("shravan", "man", x, facing, {"color": "ochre", "beard": "none", "held": "kalash", **(opts or {})}, acts, **kw)
PITA = lambda x=0.6, acts=None, facing="left", opts=None, **kw: c("pita", "oldman", x, facing, {"pose": "sit", "eyes": "closed", **(opts or {})}, acts, **kw)
MATA = lambda x=0.75, acts=None, facing="left", opts=None, **kw: c("mata", "woman", x, facing, {"color": "cream", "pose": "sit", "eyes": "closed", **(opts or {})}, acts, **kw)

f.thumb("श्रवण कुमार")
f.shot(1, sky="court" if not WIDE else "moonlit", set=BOX, title={"hindi": "श्रवण कुमार", "x": 0.24, "y": 0.14},
       cast=[DAS(0.58, [a(0.4, "raise_arm"), a(3.4, "bow")]), KAUS(0.78, [a(1.6, "pranam")])], camera=cam(0.6, 0.5, 0.04))
f.shot(2, sky="moonlit", set=PAL, cast=[DAS(0.42, [a(0.4, "raise_arm"), a(1.6, "speak", dur=2), a(4.2, "offer")], "right"), KAUS(0.66, [a(2.8, "bow")])],
       sfx=[{"t": 0.3, "kind": "sarangi"}], transition="dissolve", camera=cam(0.5))
f.shot(3, sky="dusk", set=FOREST + [{"piece": "birds", "count": 3, "x0": 0.6, "x1": 0.95, "y": 0.25}],
       cast=[YD(0.4, [a(0.4, "draw_bow", dur=1.4), a(2.0, "release"), a(4.0, "raise_arm")])], sfx=[{"t": 2.0, "kind": "swish"}], camera=cam(0.45))
f.shot(4, sky="night", set=SARAYU, cast=[YD(0.05, [a(0.4, "walk", to=0.4, dur=3), a(3.8, "raise_arm")])], camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(5, sky="day", set=ASHRAM, cast=[SHR(0.2, [a(0.4, "walk", to=0.5, dur=2.4), a(3.4, "bow")])], transition="dissolve", camera=cam(0.5))
f.shot(6, sky="day", set=ASHRAM, cast=[PITA(0.52), MATA(0.68), SHR(0.32, [a(0.4, "bow"), a(3.0, "offer")])], camera=cam(0.5))
f.shot(7, sky="dawn", set=FOREST + [{"piece": "sunrise", "x": 0.8, "y": 0.4}],
       cast=[SHR(0.85, [a(0.4, "walk", to=0.6, dur=1.8), a(2.6, "offer"), a(4.6, "bow")], "left"), PITA(0.26, None, "right"), MATA(0.4, None, "right")],
       sfx=[{"t": 0.3, "kind": "tabla"}], camera=cam(0.45, 0.5, 0.03))
f.shot(8, sky="night", set=SARAYU, cast=[SHR(0.15, [a(0.4, "walk", to=0.55, dur=2.6), a(3.4, "kneel", dur=1)])], camera=cam(0.5))
f.shot(9, sky="night", set=SARAYU, cast=[SHR(0.7, [a(0.4, "kneel", dur=1)]), YD(0.2, [a(2.4, "startle"), a(3.8, "point", dur=1.2)])], camera=cam(0.4))
f.shot(10, sky="night", set=SARAYU, cast=[YD(0.4, [a(0.4, "draw_bow", dur=1.2), a(1.8, "release"), a(4.2, "startle")])],
       sfx=[{"t": 1.8, "kind": "swish"}, {"t": 4.0, "kind": "sarangi"}], camera=cam(0.45, 0.5, 0.05))
f.shot(11, sky="night", set=SARAYU[:3] + [{"piece": "ground_mist"}], cast=[YD(0.05, [a(0.4, "walk", to=0.38, dur=2.4), a(3.2, "kneel", dur=1), a(4.6, "bow")]),
       SHR(0.66, None, opts={"pose": "lie"})], camera=cam(0.55))
f.shot(12, sky="night", set=SARAYU[:3] + [{"piece": "ground_mist"}], cast=[YD(0.4, [a(0.4, "bow"), a(2.0, "kneel", dur=1), a(4.4, "offer")]), SHR(0.66, None, opts={"pose": "lie"})],
       camera=cam(0.55, 0.6, 0.05))
f.shot(13, sky="moonlit", set=SARAYU[:3] + [{"piece": "ground_mist"}], cast=[YD(0.4, [a(0.3, "walk", to=0.48, dur=0.8), a(1.2, "kneel", dur=0.8), a(2.0, "raise_arm"), a(2.9, "lower_arm"), a(4.8, "bow")]),
       SHR(0.66, [a(3.6, "close_eyes", dur=1.0)], opts={"pose": "lie"})],  # 13: Dasharatha draws out the arrow, then the boy dies
       sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.6, 0.6, 0.06, "push"))
f.shot(14, sky="moonlit", set=ASHRAM, cast=[YD(0.05, [a(0.4, "walk", to=0.42, dur=2.6), a(4.2, "offer")], opts={"held": "kalash"}), PITA(0.62), MATA(0.76)],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(15, sky="moonlit", set=ASHRAM, cast=[YD(0.42, [a(1.6, "bow")], opts={"held": "kalash"}), PITA(0.62, [a(0.4, "startle")]), MATA(0.76, [a(1.0, "raise_arm")])],
       camera=cam(0.6))
f.shot(16, sky="dawn", set=[{"piece": "stars"}, {"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 18}],
       cast=[SHR(0.5, [a(0.4, "enter_fade"), a(1.6, "raise_arm"), a(3.0, "fly", to=0.5, y=0.55, dur=2.2)], opts={"held": "none", "color": "white"})],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05, "rise"), thumb=True)
f.shot(17, sky="night", set=ASHRAM + [{"piece": "ground_mist"}], cast=[PITA(0.62, [a(0.4, "raise_arm"), a(2.4, "point", dur=1.4), a(4.2, "raise_arm")]), MATA(0.76),
       YD(0.38, [a(1.2, "bow")], opts={"held": "kalash"})], sfx=[{"t": 0.4, "kind": "conch_dark"}], camera=cam(0.55))
f.shot(18, sky="moonlit", set=PAL, cast=[DAS(0.42, [a(0.4, "bow")], "right"), KAUS(0.66, [a(1.4, "raise_arm")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "sarangi"}],
       camera=cam(0.5, 0.5, 0.05))
f.shot(19, sky="sunrise", set=[{"piece": "sunrise", "x": 0.84, "y": 0.4}, {"piece": "hills"}, {"piece": "flowers", "count": 20}],
       cast=[PITA(0.5), MATA(0.64), SHR(0.26, [a(0.4, "bow")], opts={"held": "none"})], transition="dissolve", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.shot(20, sky="sunrise", set=[{"piece": "sunrise", "x": 0.84, "y": 0.4}, {"piece": "hills"}, {"piece": "flowers", "count": 24}],
       cast=[PITA(0.5, [a(1.6, "bless")]), MATA(0.64), SHR(0.26, [a(0.4, "offer")])], camera=cam(0.5))
f.shot(21, sky="sunrise", set=[{"piece": "sunrise", "x": 0.84, "y": 0.4}, {"piece": "hills"}, {"piece": "flowers", "count": 30}],
       cast=[PITA(0.5), MATA(0.64), SHR(0.26, [a(0.4, "bow")], opts={"held": "none"})], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Shravan Kumar")
