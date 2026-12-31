import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
RIV = [{"piece": "river"}, {"piece": "reeds"}]
BOAT = lambda x=0.78: {"piece": "boat", "x": x}
KE = lambda x=0.65, acts=None, facing="left", opts=None, **kw: c("kevat", "villager", x, facing, {"held": "staff", **(opts or {})}, acts, **kw)
RAM = lambda x=0.35, acts=None, facing="right", opts=None, **kw: c("ram", "ram_exile", x, facing, opts, acts, **kw)
SITA = lambda x=0.55, acts=None, facing="right", opts=None, **kw: c("sita", "sita", x, facing, opts, acts, **kw)
LAK = lambda x=0.18, acts=None, facing="right", **kw: c("lakshman", "lakshman_exile", x, facing, None, acts, **kw)
BOX = [{"piece": "katha_box", "at": 0.5, "name": "केवट"}] if not WIDE else RIV + [BOAT(0.3)]

f.thumb("केवट प्रसंग")
f.shot(1, sky="court" if not WIDE else "subah", set=BOX, title={"hindi": "केवट"}, cast=[KE(0.56, [{"t": 1.2, "do": "raise_arm"}], "left")], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="subah", set=RIV + [BOAT()], cast=[RAM(-0.1, [{"t": 0.2, "do": "walk", "to": 0.42, "dur": 2.6}]), SITA(-0.25, [{"t": 0.5, "do": "walk", "to": 0.27, "dur": 2.6}]),
       LAK(-0.4, [{"t": 0.8, "do": "walk", "to": 0.12, "dur": 2.6}])], transition="dissolve", camera=cam(0.4))
f.shot(3, sky="subah", set=RIV + [BOAT()], cast=[RAM(0.3, [{"t": 0.3, "do": "point", "dur": 1.4}]), KE(0.68, [{"t": 2.0, "do": "turn"}, {"t": 2.8, "do": "raise_arm"}])], camera=cam(0.5))
f.shot(4, sky="subah", set=RIV, cast=[RAM(0.35), KE(0.65, [{"t": 0.3, "do": "speak", "dur": 2.4}, {"t": 2.8, "do": "nod"}])], camera=cam(0.6))
f.shot(5, sky="subah", set=RIV + [{"piece": "flowers", "count": 8}], cast=[RAM(0.3), KE(0.62, [{"t": 0.4, "do": "point", "dur": 1.4}, {"t": 2.2, "do": "speak", "dur": 2}])],
       camera=cam(0.5, 0.55, 0.05))
f.shot(6, sky="subah", set=RIV + [BOAT(0.3)], cast=[KE(0.6, [{"t": 0.3, "do": "point", "dur": 1.4}, {"t": 2.2, "do": "startle"}])], camera=cam(0.45))
f.shot(7, sky="subah", set=RIV, cast=[RAM(0.35), KE(0.62, [{"t": 0.6, "do": "kneel", "dur": 1}, {"t": 2.0, "do": "pranam"}])], camera=cam(0.5))
f.shot(8, sky="subah", set=RIV + [{"piece": "sunrise", "x": 0.85, "y": 0.45}], cast=[LAK(0.18), RAM(0.38, [{"t": 0.6, "do": "nod"}, {"t": 2.2, "do": "turn"}]), SITA(0.58, facing="left")],
       transition="dissolve", camera=cam(0.4))
f.shot(9, sky="dawn", set=RIV + [{"piece": "sunrise", "x": 0.85, "y": 0.45}], cast=[RAM(0.4, [{"t": 0.3, "do": "speak", "dur": 1.6}, {"t": 2.0, "do": "bless"}]), KE(0.68)],
       camera=cam(0.5))
f.shot(10, sky="dawn", set=RIV, cast=[KE(0.82, [{"t": 0.3, "do": "walk", "to": 0.6, "dur": 2}, {"t": 2.6, "do": "bow"}])], camera=cam(0.6))
f.shot(11, sky="dawn", set=RIV + [{"piece": "flowers", "count": 12}], cast=[RAM(0.4, opts={"pose": "sit"}), KE(0.62, [{"t": 0.5, "do": "kneel", "dur": 1}, {"t": 2.0, "do": "bow"}])],
       transition="slit", camera=cam(0.5), thumb=True)
f.shot(12, sky="dawn", set=RIV + [{"piece": "flowers", "count": 40}, {"piece": "clouds", "count": 3}],
       cast=[RAM(0.4, opts={"pose": "sit"}), KE(0.62, [{"t": 0.6, "do": "pranam"}])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(13, sky="first_light", set=[{"piece": "river"}, BOAT(0.5)],
       cast=[RAM(0.24, [{"t": 0.2, "do": "boat"}]), SITA(0.36, [{"t": 0.2, "do": "boat"}]), KE(0.74, [{"t": 0.2, "do": "boat"}], "left")], transition="glide",
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(14, sky="day", set=RIV, cast=[RAM(0.35), SITA(0.55, [{"t": 0.6, "do": "offer"}], opts={"held": "ring"})], transition="dissolve", camera=cam(0.5, 0.5, 0.05))
f.shot(15, sky="day", set=RIV, cast=[RAM(0.3, [{"t": 0.4, "do": "offer"}]), SITA(0.46, opts={"held": "ring"}), KE(0.74)], camera=cam(0.55))
f.shot(16, sky="day", set=RIV + [{"piece": "flowers", "count": 12}], cast=[RAM(0.4), KE(0.62, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 1.8, "do": "pranam"}])], camera=cam(0.5))
f.shot(17, sky="day", set=RIV + [{"piece": "sunrise", "x": 0.85, "y": 0.45}], cast=[RAM(0.4), KE(0.62, [{"t": 0.3, "do": "speak", "dur": 2}, {"t": 2.6, "do": "bow"}], opts={"pose": "kneel"})],
       camera=cam(0.55))
f.shot(18, sky="sunrise", set=RIV + [{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 24}],
       cast=[RAM(0.5, [{"t": 0.6, "do": "bless"}]), KE(0.78, [{"t": 1.4, "do": "pranam"}], scale=0.9)], transition="dissolve", sfx=[{"t": 0.6, "kind": "bell"}], camera=cam(0.5))
f.shot(19, sky="dawn", set=[{"piece": "river"}, BOAT(0.4), {"piece": "birds", "count": 3}], cast=[KE(0.66, [{"t": 0.3, "do": "boat"}, {"t": 2.0, "do": "raise_arm"}], "right")],
       transition="dissolve", camera=cam(0.5))
f.shot(20, sky="dawn", set=RIV + [{"piece": "sunrise", "x": 0.85, "y": 0.45}, {"piece": "birds", "count": 3}],
       cast=[LAK(-0.3, [{"t": 0.6, "do": "walk", "to": 0.2, "dur": 2.6}]), RAM(0.05, [{"t": 0.2, "do": "walk", "to": 0.5, "dur": 2.6}]),
             SITA(-0.12, [{"t": 0.4, "do": "walk", "to": 0.35, "dur": 2.6}])], camera=cam(0.45))
f.shot(21, sky="dawn", set=RIV + [{"piece": "sunrise", "x": 0.5, "y": 0.45}, {"piece": "flowers", "count": 16}], cast=[KE(0.5, [{"t": 0.4, "do": "pranam"}], "right")],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.save("Kevat")
