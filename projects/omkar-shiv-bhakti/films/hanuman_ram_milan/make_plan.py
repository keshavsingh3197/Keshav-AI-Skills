import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
BOX = [{"piece": "katha_box", "at": 0.5, "name": "हनुमान राम मिलन"}] if not WIDE else [{"piece": "hills"}, {"piece": "sunrise", "x": 0.25, "y": 0.42}, {"piece": "flowers", "count": 12}]
VAN_SET = [{"piece": "hills"}, {"piece": "banyan", "x": 0.88}, {"piece": "flowers", "count": 10}]
RAM = lambda x=0.3, acts=None, facing="right", **kw: c("ram", "ram_exile", x, facing, None, acts, **kw)
LAK = lambda x=0.15, acts=None, facing="right", **kw: c("lakshman", "lakshman_exile", x, facing, None, acts, **kw)
HAN = lambda x=0.65, acts=None, facing="left", **kw: c("hanuman", "hanuman", x, facing, None, acts, **kw)
VIPRA = lambda x=0.65, acts=None, facing="left", **kw: c("vipra", "sage", x, facing, {"color": "ochre", "beard": "short"}, acts, **kw)
SUG = lambda x=0.75, acts=None, facing="left", **kw: c("sugriva", "vanara", x, facing, {"headwear": "crown"}, acts, **kw)

f.thumb("हनुमान राम मिलन")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "हनुमान राम मिलन"}, cast=[HAN(0.5, [{"t": 1.0, "do": "pranam"}], "right")], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="day", set=VAN_SET, cast=[RAM(-0.05, [{"t": 0.2, "do": "walk", "to": 0.38, "dur": 2.6}]), LAK(-0.25, [{"t": 0.4, "do": "walk", "to": 0.2, "dur": 2.6}, {"t": 4.6, "do": "raise_arm"}])], transition="dissolve", camera=cam(0.4))
f.shot(3, sky="day", set=[{"piece": "himalaya"}, {"piece": "clouds", "count": 3}], cast=[SUG(0.6, [{"t": 0.4, "do": "startle"}, {"t": 2.0, "do": "point", "dur": 1.2}]),
       HAN(0.35, None, "right")], camera=cam(0.5))
f.shot(4, sky="day", set=[{"piece": "himalaya"}, {"piece": "clouds", "count": 3}], cast=[SUG(0.6, [{"t": 0.4, "do": "speak", "dur": 2}]), HAN(0.35, [{"t": 1.8, "do": "bow"}], "right")], camera=cam(0.45))
f.shot(5, sky="day", set=VAN_SET, cast=[HAN(0.55, [{"t": 0.6, "do": "exit_fade"}]), VIPRA(0.55, [{"t": 1.2, "do": "enter_fade"}, {"t": 2.6, "do": "walk", "to": 0.68, "dur": 1.4}])], sfx=[{"t": 0.8, "kind": "swish"}],
       camera=cam(0.55))
f.shot(6, sky="day", set=VAN_SET, cast=[LAK(0.15), RAM(0.32), VIPRA(0.66, [{"t": 0.4, "do": "pranam"}, {"t": 2.0, "do": "speak", "dur": 2}])], camera=cam(0.5))
f.shot(7, sky="day", set=VAN_SET, cast=[RAM(0.32), VIPRA(0.66, [{"t": 0.4, "do": "point", "dur": 1.4}, {"t": 2.2, "do": "bow"}])], camera=cam(0.55, 0.45))
f.shot(8, sky="day", set=VAN_SET, cast=[LAK(0.15), RAM(0.32, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.0, "do": "bless"}]), VIPRA(0.66)], camera=cam(0.4))
f.shot(9, sky="dusk", set=VAN_SET, cast=[RAM(0.32, [{"t": 0.6, "do": "point", "dur": 1.4}, {"t": 2.6, "do": "nod"}]), VIPRA(0.66, [{"t": 2.0, "do": "startle"}])], camera=cam(0.45))
f.shot(10, sky="dawn", set=VAN_SET + [{"piece": "sunrise", "x": 0.5, "y": 0.42}], cast=[RAM(0.35), VIPRA(0.62, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 1.8, "do": "bow"}])],
       transition="dissolve", camera=cam(0.5, 0.55, 0.05))
f.shot(11, sky="dawn", set=VAN_SET + [{"piece": "sunrise", "x": 0.5, "y": 0.42}], cast=[RAM(0.35), VIPRA(0.62, [{"t": 0.4, "do": "close_eyes", "dur": 1.4}, {"t": 2.4, "do": "raise_arm"}, {"t": 3.8, "do": "pranam"}])],
       camera=cam(0.55, 0.5, 0.05))
f.shot(12, sky="dawn", set=VAN_SET, cast=[RAM(0.35, [{"t": 4.0, "do": "nod"}]), VIPRA(0.62, [{"t": 0.4, "do": "speak", "dur": 2.2}, {"t": 1.0, "do": "raise_arm"}, {"t": 3.2, "do": "bow"}])], camera=cam(0.5))
f.shot(13, sky="sunrise", set=VAN_SET + [{"piece": "flowers", "count": 30}], cast=[RAM(0.38, [{"t": 2.8, "do": "walk", "to": 0.46, "dur": 1}, {"t": 4.0, "do": "bless"}]), VIPRA(0.62, [{"t": 0.3, "do": "exit_fade"}]), HAN(0.62, [{"t": 0.9, "do": "enter_fade"}, {"t": 2.0, "do": "bow"}, {"t": 3.6, "do": "stand"}])],
       transition="slit", sfx=[{"t": 0.9, "kind": "conch"}, {"t": 4.0, "kind": "bell"}], camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(14, sky="sunrise", set=VAN_SET + [{"piece": "sunrise", "x": 0.5, "y": 0.4}], cast=[LAK(0.15), RAM(0.38, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.0, "do": "bless"}]), HAN(0.62)], camera=cam(0.45))
f.shot(15, sky="day", set=[{"piece": "hills"}, {"piece": "himalaya"}], cast=[HAN(0.2, [{"t": 0.3, "do": "walk", "to": 0.55, "dur": 2.6}], "right"),
       RAM(0.08, [{"t": 0.3, "do": "walk", "to": 0.43, "dur": 2.6}], scale=0.8), LAK(-0.04, [{"t": 0.3, "do": "walk", "to": 0.31, "dur": 2.6}], scale=0.8)], camera=cam(0.5))
f.shot(16, sky="day", set=[{"piece": "himalaya"}, {"piece": "lamp", "x": 0.5}], cast=[RAM(0.3, [{"t": 0.4, "do": "bless"}]), SUG(0.7, [{"t": 0.8, "do": "pranam"}, {"t": 2.4, "do": "bow"}]),
       HAN(0.5, None, "left", scale=0.85)], sfx=[{"t": 0.8, "kind": "bell"}], camera=cam(0.5))
f.shot(17, sky="sunrise", set=VAN_SET + [{"piece": "sunrise", "x": 0.5, "y": 0.42}], cast=[RAM(0.3, [{"t": 0.6, "do": "bless"}]), SUG(0.56, [{"t": 1.4, "do": "pranam"}, {"t": 4.2, "do": "bow"}]), HAN(0.8)], transition="dissolve",
       camera=cam(0.5))
f.shot(18, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 22}, {"piece": "hills"}],
       cast=[RAM(0.4, [{"t": 0.4, "do": "bless"}]), HAN(0.66, [{"t": 1.0, "do": "kneel", "dur": 1}])], camera=cam(0.5, 0.45, 0.04))
f.shot(19, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 26}, {"piece": "hills"}],
       cast=[RAM(0.4), HAN(0.68, [{"t": 0.4, "do": "pranam"}, {"t": 2.4, "do": "bow"}])],
       camera=cam(0.5, 0.45, 0.04))
f.shot(20, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 30}, {"piece": "hills"}],
       cast=[LAK(0.18), RAM(0.42, [{"t": 0.4, "do": "bless"}]), HAN(0.68, [{"t": 0.8, "do": "raise_arm"}])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Hanuman Ram Milan")
