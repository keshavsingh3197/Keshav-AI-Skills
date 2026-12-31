import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "लव कुश"}] if not WIDE else [{"piece": "hills"}, {"piece": "sunrise", "x": 0.25, "y": 0.4}, {"piece": "trees"}, {"piece": "birds", "count": 3}]
ASHRAM = [{"piece": "parnakuti", "x": 0.88}, {"piece": "hills"}, {"piece": "trees"}]
YAJNA = [{"piece": "trees"}, {"piece": "hills"}, {"piece": "fire", "x": 0.54}, {"piece": "banner", "x": 0.97}, {"piece": "smoke"}]
COURT = [{"piece": "ram_court", "name": "राज सभा"}]
LUV = lambda x=0.3, acts=None, facing="right", opts=None, **kw: c("luv", "luv", x, facing, {"held": "none", **(opts or {})}, acts, **kw)
KUSH = lambda x=0.45, acts=None, facing="right", opts=None, **kw: c("kush", "kush", x, facing, {"held": "none", **(opts or {})}, acts, **kw)
VAL = lambda x=0.7, acts=None, facing="left", opts=None, **kw: c("valmiki", "valmiki", x, facing, opts, acts, **kw)
RAM = lambda x=0.3, acts=None, facing="right", **kw: c("ram", "ram", x, facing, {"held": "none"}, acts, **kw)
SITA = lambda x=0.5, acts=None, facing="right", **kw: c("sita", "sita", x, facing, {"held": "none"}, acts, **kw)
RISHI = lambda id_, x, acts=None, facing="left", **kw: c(id_, "sage", x, facing, {"color": "cream", "held": "none"}, acts, **kw)

f.thumb("लव कुश")
f.shot(1, sky="dawn", set=BOX, title={"hindi": "लव कुश"}, cast=[KUSH(-0.1, [a(0.3, "walk", to=0.3, dur=3)]), LUV(0.0, [a(0.4, "walk", to=0.45, dur=3), a(3.8, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.4, 0.5, 0.04, "pan_right"))
f.shot(2, sky="dawn", set=ASHRAM, cast=[LUV(0.2, [a(1.6, "bow")]), KUSH(0.32, [a(2.0, "bow")]), SITA(0.5, [a(0.4, "bless")], "left"),
       VAL(0.74, [a(3.2, "nod"), a(4.4, "bless")])], camera=cam(0.45))
f.shot(3, sky="day", set=ASHRAM, cast=[VAL(0.14, [a(0.4, "raise_arm"), a(4.2, "bless")], "right"), LUV(0.4, [a(1.4, "offer"), a(3.6, "pranam")], opts={"held": "scroll"}),
       KUSH(0.6, [a(2.4, "raise_arm")], "left")], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.45))
f.shot(4, sky="dusk", set=ASHRAM + [{"piece": "lamp", "x": 0.62}], cast=[VAL(0.5, [a(0.4, "raise_arm"), a(3.4, "offer")], "left", opts={"pose": "sit"}),
       LUV(0.2, [a(1.6, "pranam")], opts={"pose": "sitg"}), KUSH(0.32, [a(2.0, "pranam")], opts={"pose": "sitg"})], sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.0}],
       camera=cam(0.4, 0.55, 0.05, "push"))
f.shot(5, sky="day", set=YAJNA, cast=[RAM(0.3, [a(0.4, "offer"), a(4.0, "raise_arm")]), RISHI("rishi1", 0.64, [a(1.6, "pranam")]), RISHI("rishi2", 0.87, [a(2.2, "bow")])],
       sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.45))
f.shot(6, sky="day", set=YAJNA, cast=[VAL(-0.1, [a(0.3, "walk", to=0.36, dur=3)], "right"), LUV(-0.25, [a(0.5, "walk", to=0.22, dur=3)]), KUSH(-0.38, [a(0.7, "walk", to=0.1, dur=3)]),
       RISHI("rishi1", 0.72, [a(3.8, "bow")])], sfx=[{"t": 0.3, "kind": "tabla"}], camera=cam(0.4, 0.5, 0.03, "pan_right"))
f.shot(7, sky="day", set=[{"piece": "trees"}, {"piece": "hills"}, {"piece": "parnakuti", "x": 0.9}], cast=[VAL(0.66, [a(0.4, "raise_arm"), a(4.4, "offer")]), LUV(0.26, [a(2.2, "bow")]),
       KUSH(0.4, [a(2.6, "bow"), a(6.4, "pranam")])], camera=cam(0.5))
f.shot(8, sky="day", set=[{"piece": "trees"}, {"piece": "hills"}, {"piece": "parnakuti", "x": 0.9}], cast=[VAL(0.66, [a(0.4, "raise_arm"), a(2.4, "point", dur=1.2)]), LUV(0.26, [a(2.6, "nod")]),
       KUSH(0.4, [a(3.0, "nod")])], camera=cam(0.62, 0.5, 0.05, "push"))
f.shot(9, sky="dusk", set=YAJNA, cast=[RISHI("rishi1", 0.1, None, "right"), LUV(0.3, [a(0.4, "raise_arm"), a(1.6, "speak", dur=2)]), KUSH(0.42, [a(0.6, "raise_arm")]),
       RISHI("rishi2", 0.82, [a(2.0, "nod")])], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.4))
# 10: Rama himself hears the boys sing at the yajna and grows curious
f.shot(10, sky="dusk", set=YAJNA, cast=[RISHI("rishi1", 0.1, [a(0.4, "bow")], "right"), LUV(0.3, [a(0.4, "speak", dur=2.4)]), KUSH(0.42, [a(0.6, "speak", dur=2.2)]),
       RAM(1.1, [a(0.3, "walk", to=0.76, dur=2.2), a(2.8, "turn"), a(3.8, "point", dur=1.2)], "left")], sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.55, 0.5, 0.04, "pull"))
f.shot(11, sky="court", set=COURT, cast=[RAM(0.3, [a(0.4, "raise_arm")]), KUSH(1.1, [a(0.8, "walk", to=0.84, dur=2.4)], "left"), LUV(1.25, [a(1.0, "walk", to=0.68, dur=2.6), a(3.8, "pranam")], "left")],
       transition="glide", camera=cam(0.5, 0.55, 0.05))
# 12: the first day, twenty sargas from the beginning, sung in the court
f.shot(12, sky="court", set=COURT, cast=[RAM(0.3, [a(1.6, "close_eyes", dur=1.2), a(3.8, "nod")]), LUV(0.68, [a(0.4, "raise_arm"), a(1.0, "speak", dur=3.4)], "left"),
       KUSH(0.84, [a(1.2, "speak", dur=3.2), a(2.4, "raise_arm")], "left")],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.7, 0.55, 0.05))
f.shot(13, sky="court", set=COURT + [{"piece": "ring_heap", "x": 0.5, "scale": 0.6}], cast=[RAM(0.3, [a(0.4, "offer"), a(3.6, "raise_arm")]), LUV(0.68, [a(2.0, "pranam")], "left"),
       KUSH(0.84, [a(2.4, "pranam")], "left")], transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.45, 0.55, 0.05))
f.shot(14, sky="court", set=COURT, cast=[RAM(0.3, [a(4.0, "nod")]), LUV(0.68, [a(0.4, "raise_arm"), a(5.2, "bow")], "left"), KUSH(0.84, [a(2.6, "offer"), a(5.6, "bow")], "left")],
       transition="dissolve", camera=cam(0.72, 0.55, 0.05))
f.shot(15, sky="court", set=COURT, cast=[RAM(0.3, [a(0.4, "raise_arm"), a(1.4, "speak", dur=1.6)]), LUV(0.68, [a(2.8, "nod")], "left"), KUSH(0.84, None, "left")],
       transition="dissolve", camera=cam(0.3, 0.55, 0.05))
f.shot(16, upto="जिसमें", sky="dusk", set=ASHRAM + [{"piece": "lamp", "x": 0.66}], cast=[VAL(0.5, [a(0.3, "raise_arm")], "left", opts={"pose": "sit"})], camera=cam(0.5, 0.55, 0.05, "push"))
f.shot(16, sky="court", set=COURT, cast=[RAM(0.3, [a(0.6, "nod")]), LUV(0.68, [a(0.3, "offer")], "left"), KUSH(0.84, [a(0.6, "bow")], "left")], camera=cam(0.5, 0.55, 0.05))
# 17: after many days of the katha, Rama knows the boys are Sita's sons (in the court; Sita is not there)
f.shot(17, sky="court", set=COURT, cast=[RAM(0.3, [a(0.4, "nod"), a(3.4, "startle"), a(4.8, "raise_arm")]), LUV(0.68, [a(0.3, "speak", dur=2.6)], "left"),
       KUSH(0.84, [a(0.5, "speak", dur=2.4), a(5.6, "pranam")], "left")],
       transition="slit", sfx=[{"t": 3.4, "kind": "conch"}], camera=cam(0.4, 0.5, 0.05), thumb=True)
f.shot(18, sky="court", set=COURT, cast=[RAM(0.24, [a(0.4, "raise_arm"), a(1.6, "point", dur=1.2)]), c("doot", "messenger", 0.46, "right", None, [a(1.2, "bow"), a(3.0, "walk", to=1.4, dur=2.4)]), LUV(0.68, None, "left"), KUSH(0.84, None, "left")],
       sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.55, 0.55, 0.05))
f.shot(19, sky="sunrise", set=[{"piece": "sunrise", "x": 0.6, "y": 0.38}, {"piece": "hills"}, {"piece": "flowers", "count": 22}],
       cast=[LUV(0.22, [a(0.4, "raise_arm"), a(3.6, "pranam")]), KUSH(0.36, [a(0.6, "raise_arm")]), RAM(0.72, [a(1.6, "bless")], "left")], transition="dissolve", camera=cam(0.5))
f.shot(20, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "hills"}, {"piece": "flowers", "count": 30}],
       cast=[RAM(0.38, [a(0.4, "bless")]), SITA(0.62, [a(0.6, "bless")], "left")], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Lav Kush")
