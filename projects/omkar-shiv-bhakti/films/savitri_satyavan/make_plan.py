import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "सावित्री"}] if not WIDE else [{"piece": "banyan", "x": 0.78}, {"piece": "hills"}, {"piece": "sunrise", "x": 0.2, "y": 0.4}]
FOREST = [{"piece": "banyan", "x": 0.78}, {"piece": "hills"}, {"piece": "trees"}]
ASHRAM = [{"piece": "hut", "x": 0.85}, {"piece": "hills"}, {"piece": "lamp", "x": 0.12}]
PAL = [{"piece": "palace", "x": 0.82}, {"piece": "flowers", "count": 10}]
SAV = lambda x=0.45, acts=None, facing="right", opts=None, **kw: c("savitri", "woman", x, facing, {"color": "teal", **(opts or {})}, acts, **kw)
SATY = lambda x=0.6, acts=None, facing="left", opts=None, **kw: c("satyavan", "man", x, facing, {"color": "ochre", **(opts or {})}, acts, **kw)
ASHVA = lambda x=0.3, acts=None, facing="right", **kw: c("ashvapati", "king", x, facing, {"color": "cream", "held": "none"}, acts, **kw)
DYU = lambda x=0.3, acts=None, facing="right", **kw: c("dyumatsena", "oldman", x, facing, {"pose": "sit", "eyes": "closed"}, acts, **kw)
NARAD = lambda x=0.6, acts=None, facing="left", **kw: c("narad", "narad", x, facing, None, acts, **kw)
YAMA = lambda x=0.7, acts=None, facing="left", **kw: c("yama", "yama", x, facing, {"held": "pasha"}, acts, **kw)

f.thumb("सावित्री सत्यवान")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "सावित्री सत्यवान"}, cast=[SAV(0.45, [a(0.6, "pranam"), a(2.8, "raise_arm")])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="dawn", set=PAL, cast=[ASHVA(0.3, [a(0.4, "raise_arm")]), SAV(0.75, [a(0.6, "walk", to=0.55, dur=1.8), a(3.0, "pranam")], "left")], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.45))
f.shot(3, sky="day", set=FOREST, cast=[SATY(0.62, [a(1.6, "turn")], opts={"held": "axe"}), SAV(0.1, [a(0.3, "walk", to=0.38, dur=2), a(3.0, "pranam")])], camera=cam(0.5))
f.shot(4, sky="day", set=ASHRAM, cast=[DYU(0.3, [a(2.4, "nod")]), SATY(0.55, [a(0.4, "offer"), a(3.2, "bow")])], camera=cam(0.45))
f.shot(5, sky="dusk", set=PAL, cast=[NARAD(0.6, [a(0.4, "speak", dur=2), a(1.4, "point", dur=1.4)]), ASHVA(0.3, [a(2.8, "startle")])], sfx=[{"t": 2.8, "kind": "sarangi"}], camera=cam(0.45))
f.shot(6, sky="dusk", set=PAL, cast=[SAV(0.42, [a(0.4, "raise_arm"), a(1.4, "speak", dur=2)]), NARAD(0.68, [a(3.2, "bless")])], camera=cam(0.5))
f.shot(7, sky="day", set=ASHRAM, cast=[DYU(0.3), c("mother", "woman", 0.15, "right", {"color": "cream", "pose": "sit"}, None), SAV(0.55, [a(0.4, "offer"), a(2.6, "pranam")], "left"),
       SATY(0.75, [a(3.8, "nod")])], camera=cam(0.45))
f.shot(8, sky="night", set=ASHRAM + [{"piece": "stars"}], cast=[SAV(0.5, [a(0.4, "close_eyes", dur=1.6), a(2.4, "bow")], opts={"pose": "sit"})], sfx=[{"t": 0.3, "kind": "drone_tanpura"}],
       camera=cam(0.5, 0.55, 0.06, "push"))
f.shot(9, sky="day", set=FOREST, cast=[SATY(0.05, [a(0.3, "walk", to=0.5, dur=3)], "right", opts={"held": "axe"}), SAV(-0.1, [a(0.5, "walk", to=0.33, dur=3)])], camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(10, sky="sunset", set=FOREST, cast=[SATY(0.55, [a(0.4, "startle"), a(2.4, "raise_arm")], opts={"held": "none"}), SAV(0.35, [a(3.4, "offer")])], camera=cam(0.5))
f.shot(11, sky="dusk", set=FOREST + [{"piece": "ground_mist"}], cast=[SATY(0.5, None, opts={"pose": "lie", "held": "none"}), SAV(0.32, None, opts={"pose": "sit"}), YAMA(0.82, [a(0.4, "enter_fade"), a(2.6, "point", dur=1.4), a(4.2, "raise_arm")])],
       sfx=[{"t": 0.4, "kind": "conch_dark"}], camera=cam(0.55))
f.shot(12, sky="dusk", set=[{"piece": "hills"}, {"piece": "ground_mist"}], cast=[YAMA(0.6, [a(0.4, "walk", to=1.0, dur=3.4)], "right"), SAV(0.1, [a(1.0, "walk", to=0.5, dur=3)])],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(13, sky="dusk", set=[{"piece": "hills"}, {"piece": "ground_mist"}], cast=[YAMA(0.7, [a(0.4, "turn"), a(1.4, "raise_arm")]), SAV(0.4, [a(2.8, "pranam")])], camera=cam(0.55))
f.shot(14, sky="dusk", set=[{"piece": "hills"}, {"piece": "ground_mist"}], cast=[SAV(0.4, [a(0.4, "speak", dur=2), a(1.4, "offer")]), YAMA(0.7, [a(3.4, "nod")])], camera=cam(0.5))
f.shot(15, sky="dusk", set=[{"piece": "hills"}, {"piece": "ground_mist"}], cast=[YAMA(0.7, [a(0.4, "bless")]), SAV(0.4, [a(1.6, "pranam"), a(3.8, "bow")])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(16, sky="dusk", set=[{"piece": "hills"}, {"piece": "ground_mist"}], cast=[SAV(0.4, [a(0.4, "offer"), a(1.4, "speak", dur=2)]), YAMA(0.7, [a(3.4, "raise_arm")])], camera=cam(0.5))
f.shot(17, sky="dusk", set=[{"piece": "hills"}, {"piece": "ground_mist"}], cast=[YAMA(0.68, [a(0.4, "bless"), a(5.4, "nod")]), SAV(0.38, [a(1.8, "speak", dur=2.4), a(2.6, "point", dur=1.4), a(4.4, "offer")])],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.52, 0.5, 0.05), thumb=True)
f.shot(18, sky="dawn", set=FOREST + [{"piece": "flowers", "count": 16}], cast=[SATY(0.5, [a(0.6, "sit_up", dur=1.2), a(2.6, "stand", dur=1)], opts={"pose": "lie", "held": "none"}),
       SAV(0.3, [a(1.6, "raise_arm"), a(3.8, "pranam")], opts={"pose": "sit"})], transition="slit", sfx=[{"t": 0.3, "kind": "conch"}, {"t": 2.6, "kind": "bell"}], camera=cam(0.45, 0.55, 0.05))
f.shot(19, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "banyan", "x": 0.82}, {"piece": "flowers", "count": 24}],
       cast=[SAV(0.38, [a(0.4, "raise_arm"), a(3.0, "pranam")]), SATY(0.56, [a(1.2, "pranam")])], transition="dissolve", camera=cam(0.5))
f.shot(20, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "banyan", "x": 0.82}, {"piece": "flowers", "count": 30}],
       cast=[SAV(0.38, [a(0.4, "bow")]), SATY(0.56, [a(0.6, "bow")])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Savitri Satyavan")
