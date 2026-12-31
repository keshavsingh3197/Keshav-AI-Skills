import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
BOX = [{"piece": "katha_box", "at": 0.5, "name": "गणेश परिक्रमा"}] if not WIDE else [{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3}, {"piece": "flowers", "count": 12}]
KAIL = [{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3}]
GAN = lambda x=0.4, acts=None, facing="right", **kw: c("ganesha", "ganesha", x, facing, None, acts, **kw)
MOUSE = lambda x=0.28, acts=None, facing="right": c("mushak", "mouse", x, facing, None, acts, scale=0.8)
KART = lambda x=0.7, acts=None, facing="left", **kw: c("kartikeya", "child", x, facing, {"costume": "dhoti", "color": "oxblood", "headwear": "crown", "held": "spear", "beard": "none"}, acts, **kw)
SHIVA = lambda x=0.4, acts=None, facing="right", pose=None, **kw: c("shiva", "shiva", x, facing, {"pose": pose} if pose else None, acts, **kw)
PAR = lambda x=0.6, acts=None, facing="left", pose=None, **kw: c("parvati", "parvati", x, facing, {"pose": pose} if pose else None, acts, **kw)
SEATED = lambda: [SHIVA(0.42, None, "right", "meditate", scale=0.9), PAR(0.6, None, "left", "sitg", scale=0.9)]

f.thumb("गणेश परिक्रमा")
f.shot(1, sky="court" if not WIDE else "kailash", set=BOX, title={"hindi": "गणेश परिक्रमा"}, cast=[GAN(0.5, [{"t": 1.0, "do": "pranam"}])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="kailash", set=KAIL + [{"piece": "flowers", "count": 10}], cast=[GAN(0.32, [{"t": 0.6, "do": "raise_arm"}]), KART(0.68, [{"t": 1.6, "do": "raise_arm"}])], transition="dissolve", camera=cam(0.5))
f.shot(3, sky="kailash", set=KAIL, cast=[GAN(0.32, [{"t": 0.3, "do": "speak", "dur": 1.6}, {"t": 1.8, "do": "point", "dur": 1}]), KART(0.68, [{"t": 1.0, "do": "speak", "dur": 1.6}])], camera=cam(0.5))
f.shot(4, sky="kailash", set=KAIL, cast=[SHIVA(0.38, [{"t": 0.4, "do": "point", "dur": 1.6}]), PAR(0.6, [{"t": 1.6, "do": "nod"}])], camera=cam(0.5, 0.45))
f.shot(5, sky="kailash", set=KAIL + [{"piece": "flowers", "count": 10}], cast=[SHIVA(0.38, [{"t": 0.4, "do": "raise_arm"}]), PAR(0.6, [{"t": 1.0, "do": "bless"}])], camera=cam(0.5))
f.shot(6, sky="day", set=[{"piece": "hills"}, {"piece": "clouds", "count": 4}], cast=[KART(0.3, [{"t": 0.3, "do": "walk", "to": 1.2, "dur": 2.6}], "right")], sfx=[{"t": 0.3, "kind": "swish"}],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(7, sky="kailash", set=KAIL, cast=[GAN(0.45, [{"t": 0.4, "do": "turn"}, {"t": 1.4, "do": "close_eyes", "dur": 1}]), MOUSE(0.28)], camera=cam(0.45, 0.5, 0.05))
f.shot(8, sky="dawn", set=KAIL + [{"piece": "lamp", "x": 0.85}, {"piece": "flowers", "count": 14}], cast=SEATED() + [GAN(0.2, [{"t": 0.4, "do": "pranam"}, {"t": 1.8, "do": "offer"}])],
       transition="dissolve", camera=cam(0.45))
f.shot(9, sky="dawn", set=KAIL + [{"piece": "lamp", "x": 0.85}, {"piece": "flowers", "count": 16}],
       cast=SEATED() + [GAN(0.2, [{"t": 0.3, "do": "walk", "to": 0.82, "dur": 1.6}, {"t": 2.0, "do": "turn"}, {"t": 2.3, "do": "walk", "to": 0.2, "dur": 1.6}])],
       transition="slit", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.5, 0.05), thumb=True)
f.shot(10, sky="dawn", set=KAIL + [{"piece": "flowers", "count": 20}], cast=SEATED() + [GAN(0.2, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 1.8, "do": "pranam"}])], camera=cam(0.4))
f.shot(11, sky="kailash", set=KAIL, cast=[SHIVA(0.42, [{"t": 0.4, "do": "point", "dur": 1.4}], "right", scale=0.95), PAR(0.6, None, "left", scale=0.95), GAN(0.2, None)], camera=cam(0.45))
f.shot(12, sky="kailash", set=KAIL, cast=[GAN(0.3, [{"t": 0.3, "do": "speak", "dur": 2}, {"t": 1.8, "do": "raise_arm"}]), SHIVA(0.6, None, "left", scale=0.95)], camera=cam(0.4, 0.45, 0.05))
f.shot(13, sky="dawn", set=KAIL + [{"piece": "lamp", "x": 0.85}], cast=SEATED() + [GAN(0.2, [{"t": 0.4, "do": "point", "dur": 1.4}, {"t": 2.2, "do": "pranam"}])], camera=cam(0.5))
f.shot(14, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "clouds", "count": 3}, {"piece": "birds", "count": 4}],
       cast=[GAN(0.5, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.0, "do": "bless"}])], camera=cam(0.5, 0.45, 0.05, "rise"))
f.shot(15, sky="dawn", set=KAIL + [{"piece": "flowers", "count": 26}], cast=SEATED() + [GAN(0.18, [{"t": 0.4, "do": "pranam"}, {"t": 1.4, "do": "bow"}, {"t": 3.0, "do": "pranam"}, {"t": 4.2, "do": "bow"}])],
       sfx=[{"t": 1.4, "kind": "bell"}], camera=cam(0.42, 0.6, 0.06))
f.shot(16, sky="sunrise", set=KAIL + [{"piece": "flowers", "count": 36}], cast=[SHIVA(0.42, [{"t": 0.4, "do": "bless"}], "right", scale=0.95), PAR(0.6, [{"t": 0.8, "do": "bless"}], "left", scale=0.95),
       GAN(0.22, [{"t": 1.6, "do": "pranam"}])], transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.45, 0.45, 0.04, "rise"))
f.shot(17, sky="sunrise", set=[{"piece": "palace", "x": 0.5}, {"piece": "lamp", "x": 0.12}, {"piece": "flowers", "count": 30}],
       cast=[c("siddhi", "queen", 0.28, "right", {"color": "teal", "held": "none"}, [{"t": 0.6, "do": "pranam"}], scale=0.9), GAN(0.5, [{"t": 1.2, "do": "bless"}]),
             c("buddhi", "queen", 0.72, "left", {"color": "oxblood", "held": "none"}, [{"t": 0.8, "do": "pranam"}], scale=0.9)], sfx=[{"t": 0.6, "kind": "bell"}], camera=cam(0.5))
f.shot(18, sky="dawn", set=KAIL + [{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 24}], cast=SEATED() + [GAN(0.2, [{"t": 0.4, "do": "pranam"}, {"t": 2.2, "do": "bow"}])],
       transition="dissolve", camera=cam(0.45, 0.45, 0.04))
f.shot(19, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 28}, {"piece": "clouds", "count": 3}],
       cast=[GAN(0.5, [{"t": 0.4, "do": "bless"}]), MOUSE(0.3)], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.45))
f.save("Ganesh Parikrama")
