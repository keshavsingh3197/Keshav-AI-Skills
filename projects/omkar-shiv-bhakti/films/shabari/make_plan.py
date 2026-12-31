import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
ASH = [{"piece": "parnakuti", "x": 0.15}, {"piece": "banyan", "x": 0.9}]
FL = lambda n=14: [{"piece": "flowers", "count": n}]
SH = lambda x=0.65, acts=None, facing="left", opts=None, **kw: c("shabari", "woman", x, facing, {"held": "none", "veil": True, "color": "ochre", **(opts or {})}, acts, **kw)
RAM = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("ram", "ram_exile", x, facing, opts, acts, **kw)
LAK = lambda x=0.2, acts=None, facing="right": c("lakshman", "lakshman_exile", x, facing, None, acts)
BOX = [{"piece": "katha_box", "at": 0.5, "name": "शबरी"}] if not WIDE else ASH + [{"piece": "lamp", "x": 0.5}]

f.thumb("शबरी के राम")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "शबरी"}, cast=[SH(0.49, [{"t": 1.2, "do": "pranam"}], "right")], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="dawn", set=ASH + FL(), cast=[SH(0.35, [{"t": 1.0, "do": "bow"}], "right"), c("matang", "sage", 0.7, "left", None, [{"t": 2.4, "do": "bless"}])],
       transition="dissolve", camera=cam(0.5))
f.shot(3, sky="dawn", set=ASH, cast=[c("matang", "sage", 0.65, "left", None, [{"t": 0.3, "do": "speak", "dur": 2}, {"t": 1.6, "do": "point", "dur": 1.2}]),
       SH(0.35, [{"t": 3.0, "do": "pranam"}], "right")], camera=cam(0.5))
f.shot(4, sky="subah", set=ASH + FL(10) + [{"piece": "birds", "count": 3}, {"piece": "sunrise", "x": 0.8, "y": 0.45}],
       cast=[SH(0.3, [{"t": 0.3, "do": "walk", "to": 0.45, "dur": 1.6}, {"t": 2.2, "do": "raise_arm"}], "right")], transition="dissolve", camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(5, sky="subah", set=[{"piece": "hills"}, {"piece": "banyan", "x": 0.6}] + FL(10),
       cast=[RAM(0.05, [{"t": 0.2, "do": "walk", "to": 0.42, "dur": 2.4}]), LAK(-0.15, [{"t": 0.4, "do": "walk", "to": 0.22, "dur": 2.4}]),
             SH(0.8, [{"t": 2.8, "do": "startle"}])], transition="glide", camera=cam(0.5))
f.shot(6, sky="subah", set=ASH + FL(), cast=[LAK(0.2), RAM(0.4), SH(0.65, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 1.8, "do": "pranam"}])], camera=cam(0.5))
f.shot(7, sky="day", set=ASH + FL(), cast=[RAM(0.4, opts={"pose": "sit"}), SH(0.64, [{"t": 0.6, "do": "offer"}])], transition="dissolve", camera=cam(0.5))
f.shot(8, sky="day", set=ASH + FL(), cast=[SH(0.5, [{"t": 0.4, "do": "offer"}, {"t": 2.4, "do": "nod"}], "right")], camera=cam(0.5, 0.5, 0.05))
f.shot(9, sky="day", set=ASH + FL(), cast=[LAK(0.3), RAM(0.47, [{"t": 0.4, "do": "nod"}, {"t": 1.6, "do": "bless"}], opts={"pose": "sit"}), SH(0.7)], camera=cam(0.45))
f.shot(10, sky="day", set=ASH, cast=[RAM(0.38, [{"t": 3.8, "do": "bless"}], opts={"pose": "sit"}), SH(0.62, [{"t": 0.6, "do": "bow"}, {"t": 2.4, "do": "pranam"}])], camera=cam(0.6, 0.5, 0.05))
f.shot(11, sky="dawn", set=ASH + [{"piece": "sunrise", "x": 0.5, "y": 0.45}], cast=[RAM(0.4, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 1.6, "do": "raise_arm"}]), SH(0.66)],
       transition="slit", camera=cam(0.45), thumb=True)
f.shot(12, sky="dawn", set=[{"piece": "banyan", "x": 0.15}] + FL(), cast=[RAM(0.45, [{"t": 0.4, "do": "speak", "dur": 2}]), SH(0.7, [{"t": 1.2, "do": "pranam"}], opts={"pose": "sitg"})],
       transition="dissolve", camera=cam(0.5))
f.shot(13, sky="dawn", set=[{"piece": "banyan", "x": 0.15}] + FL() + [{"piece": "birds", "count": 3}],
       cast=[RAM(0.45, [{"t": 0.3, "do": "raise_arm"}, {"t": 2.4, "do": "lower_arm"}]), SH(0.7, opts={"pose": "sitg"})], camera=cam(0.45))
f.shot(14, sky="dawn", set=[{"piece": "banyan", "x": 0.15}, {"piece": "lamp", "x": 0.88}], cast=[RAM(0.45, [{"t": 0.4, "do": "bless"}, {"t": 4.2, "do": "raise_arm"}]), SH(0.7, [{"t": 2.4, "do": "nod"}], opts={"pose": "sitg"})],
       camera=cam(0.55))
f.shot(15, sky="dawn", set=[{"piece": "banyan", "x": 0.15}, {"piece": "hills"}] + FL(16), cast=[RAM(0.45, [{"t": 0.4, "do": "raise_arm"}])], transition="dissolve",
       camera=cam(0.45, 0.45, 0.05))
f.shot(16, sky="sunrise", set=ASH + [{"piece": "sunrise", "x": 0.5, "y": 0.42}], cast=[RAM(0.5, [{"t": 0.6, "do": "bless"}])], camera=cam(0.5, 0.45, 0.06))
f.shot(17, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}] + FL(30), cast=[RAM(0.5, [{"t": 0.6, "do": "bless"}]), SH(0.8, [{"t": 1.4, "do": "pranam"}], scale=0.85)],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(18, sky="first_light", set=[{"piece": "hills"}, {"piece": "sunrise", "x": 0.46, "y": 0.4}, {"piece": "birds", "count": 4}] + FL(16),
       cast=[RAM(0.3), SH(0.62, [{"t": 0.4, "do": "pranam"}, {"t": 2.4, "do": "exit_fade"}])], sfx=[{"t": 2.4, "kind": "bell"}], camera=cam(0.5))
f.shot(19, sky="dawn", set=ASH + [{"piece": "lamp", "x": 0.6}], cast=[LAK(0.2), RAM(0.4, [{"t": 0.8, "do": "nod"}, {"t": 2.0, "do": "bless"}])], transition="dissolve", camera=cam(0.4))
f.shot(20, sky="dawn", set=[{"piece": "banyan", "x": 0.15}] + FL(20), cast=[RAM(0.5, [{"t": 0.6, "do": "bless"}])], camera=cam(0.5, 0.45))
f.shot(21, sky="dawn", set=ASH + [{"piece": "sunrise", "x": 0.6, "y": 0.42}] + FL(20), cast=[LAK(0.25, [{"t": 0.8, "do": "pranam"}]), RAM(0.45, [{"t": 0.4, "do": "pranam"}])],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.save("Shabari")
