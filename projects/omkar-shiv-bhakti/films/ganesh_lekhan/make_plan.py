import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "गणेश लेखन"}] if not WIDE else [{"piece": "himalaya"}, {"piece": "hut", "x": 0.88}, {"piece": "lamp", "x": 0.5}, {"piece": "flowers", "count": 12}]
ASH = [{"piece": "himalaya"}, {"piece": "hut", "x": 0.88}, {"piece": "lamp", "x": 0.5}]
NIGHT = [{"piece": "hut", "x": 0.88}, {"piece": "hills"}, {"piece": "stars"}, {"piece": "lamp", "x": 0.5}]
VYAS = lambda x=0.3, acts=None, facing="right", pose="sitg", **kw: c("vyasa", "sage", x, facing, {"color": "ochre", "held": "none", "pose": pose}, acts, **kw)
GAN = lambda x=0.68, acts=None, facing="left", pose="sitg", **kw: c("ganesha", "ganesha", x, facing, {"held": "manuscript", "pose": pose}, acts, **kw)
BRAHMA = lambda x=0.68, acts=None, facing="left", **kw: c("brahma", "brahma", x, facing, None, acts, **kw)

f.thumb("गणेश जी और महाभारत")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "गणेश जी और महाभारत"},
       cast=[VYAS(0.3, [a(0.4, "raise_arm"), a(2.4, "speak", dur=2), a(4.4, "bless")]), GAN(0.7, [a(1.2, "nod"), a(3.2, "raise_arm")])], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="dawn", set=[{"piece": "himalaya"}, {"piece": "river"}, {"piece": "clouds", "count": 3}], cast=[VYAS(0.45, [a(0.4, "raise_arm"), a(2.0, "close_eyes", dur=1.4), a(4.0, "bless")], pose="stand")],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 5.5}], camera=cam(0.45, 0.5, 0.05))
f.shot(3, sky="day", set=ASH, cast=[VYAS(0.35, [a(0.4, "raise_arm"), a(1.8, "point", dur=1.2)])], camera=cam(0.4, 0.55, 0.05))
f.shot(4, sky="dawn", set=[{"piece": "sunrise", "x": 0.68, "y": 0.4}, {"piece": "clouds", "count": 3}, {"piece": "himalaya"}],
       cast=[BRAHMA(0.68, [a(0.4, "enter_fade"), a(2.2, "speak", dur=1.6), a(4.2, "bless")]), VYAS(0.3, [a(1.4, "pranam"), a(4.6, "bow")])],
       sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.55, 0.5, 0.04))
f.shot(5, sky="dawn", set=ASH + [{"piece": "flowers", "count": 10}], cast=[VYAS(0.3, [a(0.4, "bow"), a(1.2, "close_eyes", dur=1)]), GAN(0.68, [a(2.4, "enter_fade"), a(4.0, "bless")], pose="stand")],
       sfx=[{"t": 2.4, "kind": "conch"}], camera=cam(0.55))
f.shot(6, sky="dawn", set=ASH + [{"piece": "flowers", "count": 10}], cast=[VYAS(0.3, [a(0.4, "pranam"), a(2.2, "speak", dur=1.8), a(3.0, "offer")]), GAN(0.68, [a(4.4, "bless")], pose="stand")], camera=cam(0.45))
f.shot(7, sky="day", set=ASH, cast=[GAN(0.68, [a(0.4, "raise_arm"), a(2.0, "speak", dur=1.6), a(4.4, "raise_arm")], pose="stand"), VYAS(0.3, [a(3.6, "nod")])], camera=cam(0.6, 0.5, 0.05))
f.shot(8, sky="day", set=ASH, cast=[VYAS(0.3, [a(0.4, "offer"), a(1.6, "speak", dur=2), a(4.2, "raise_arm")]), GAN(0.68, [a(3.0, "nod"), a(5.6, "bless")], pose="stand")], camera=cam(0.4, 0.5, 0.05))
f.shot(9, sky="dawn", set=ASH + [{"piece": "flowers", "count": 14}], cast=[GAN(0.62, [a(0.4, "raise_arm"), a(2.6, "nod")]), VYAS(0.3, [a(1.4, "pranam")])],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.55, 0.55, 0.05), thumb=True)
f.shot(10, upto="कुरु", sky="day", set=ASH, cast=[VYAS(0.3, [a(0.2, "raise_arm")]), GAN(0.68, [a(0.6, "nod")])], camera=cam(0.5))
f.shot(10, sky="kurukshetra", set=[{"piece": "kurukshetra", "calm": True}], cast=[c("arjun", "arjun", 0.5, "right", None, [a(0.4, "raise_arm"), a(3.2, "bow")], rides="rath")],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.5, 0.04))
f.shot(11, sky="day", set=ASH, cast=[VYAS(0.3, [a(0.4, "raise_arm"), a(1.4, "speak", dur=2), a(4.6, "bless")]), GAN(0.68, [a(2.4, "close_eyes", dur=1.6), a(4.2, "raise_arm")])],
       camera=cam(0.55, 0.5, 0.05))
f.shot(12, sky="dusk", set=ASH, cast=[GAN(0.68, [a(0.4, "raise_arm"), a(3.0, "nod")]), VYAS(0.3, [a(1.0, "close_eyes", dur=1.2), a(2.8, "bless")])], transition="dissolve", camera=cam(0.4))
f.shot(13, sky="dusk", set=ASH + [{"piece": "clouds", "count": 2}], cast=[BRAHMA(0.5, [a(0.3, "enter_fade"), a(1.4, "speak", dur=2), a(3.4, "bless"), a(5.2, "exit_fade")], "right", y=0.36, scale=0.5, layer=1),
       GAN(0.72, [a(0.6, "nod"), a(2.8, "raise_arm")]), VYAS(0.26, [a(1.0, "speak", dur=2), a(4.0, "raise_arm")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 5.5}], camera=cam(0.5, 0.45, 0.04))
f.shot(14, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.36}, {"piece": "hills"}, {"piece": "lamp", "x": 0.6}, {"piece": "flowers", "count": 16}],
       cast=[c("jan1", "man", 0.22, "right", {"color": "ochre", "eyes": "closed"}, [a(1.4, "open_eyes", dur=0.8), a(2.4, "raise_arm"), a(5.0, "pranam")]),
             c("jan2", "woman", 0.36, "right", {"color": "teal", "eyes": "closed"}, [a(1.8, "open_eyes", dur=0.8), a(3.0, "raise_arm"), a(5.2, "pranam")]),
             c("jan3", "oldman", 0.72, "left", {"eyes": "closed"}, [a(2.2, "open_eyes", dur=0.8), a(3.6, "raise_arm")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}, {"t": 2.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.05, "rise"))
f.shot(15, sky="night", set=NIGHT + [{"piece": "big_moon", "x": 0.2, "y": 0.2}], cast=[GAN(0.68, [a(0.4, "raise_arm"), a(2.8, "nod")]), VYAS(0.3, [a(1.6, "speak", dur=2), a(3.6, "raise_arm")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "bansuri", "end": 4.6}], camera=cam(0.5, 0.55, 0.04))
f.shot(16, sky="sunrise", set=ASH[:2] + [{"piece": "sunrise", "x": 0.5, "y": 0.35}, {"piece": "flowers", "count": 20}], cast=[GAN(0.68, [a(0.4, "offer"), a(3.0, "bless")], pose="stand"), VYAS(0.3, [a(1.4, "bow")], pose="stand")],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(17, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 24}, {"piece": "clouds", "count": 3}],
       cast=[c("krishna", "krishna", 0.5, "right", {"pose": "darshan"}, [a(0.4, "enter_fade"), a(2.4, "bless")], scale=0.9)], transition="dissolve", sfx=[{"t": 0.4, "kind": "bansuri", "end": 4.4}],
       camera=cam(0.5, 0.42, 0.05))
f.shot(18, sky="dawn", set=ASH + [{"piece": "flowers", "count": 14}], cast=[VYAS(0.3, [a(0.4, "raise_arm"), a(3.0, "bless")], pose="stand"), GAN(0.68, [a(1.6, "nod"), a(3.8, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 5.0}], camera=cam(0.4, 0.5, 0.05))
f.shot(19, sky="dawn", set=ASH + [{"piece": "flowers", "count": 16}], cast=[GAN(0.68, [a(0.4, "bless"), a(3.6, "raise_arm")]), VYAS(0.3, [a(1.6, "pranam"), a(4.6, "bow")], pose="stand")],
       transition="dissolve", camera=cam(0.5))
f.shot(20, sky="sunrise", set=ASH[:2] + [{"piece": "sunrise", "x": 0.5, "y": 0.35}, {"piece": "flowers", "count": 22}], cast=[GAN(0.68, [a(0.4, "raise_arm"), a(2.8, "bless")]), VYAS(0.3, [a(1.6, "pranam")])],
       camera=cam(0.6, 0.5, 0.04))
f.shot(21, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 30}, {"piece": "himalaya"}],
       cast=[GAN(0.55, [a(0.4, "bless")], pose="stand"), c("mushak", "mouse", 0.74, "left", None, None), VYAS(0.28, [a(0.8, "pranam")], pose="stand")],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Ganesh Lekhan")
