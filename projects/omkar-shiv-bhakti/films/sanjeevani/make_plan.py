import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
CAMP = [{"piece": "parnakuti", "x": 0.15}, {"piece": "banyan", "x": 0.9}]
MOON = [{"piece": "big_moon", "x": 0.82, "y": 0.18}]
HILL = {"piece": "dronagiri", "x": 0.55}
H = lambda x=0.5, acts=None, facing="right", opts=None, **kw: c("hanuman", "hanuman", x, facing, opts, acts, **kw)
H_LIFT = lambda x, acts=None, **kw: H(x, acts, "right", {"pose": "lift", "held": "mountain"}, **kw)
RAM = lambda x=0.7, acts=None, facing="left": c("ram", "ram_exile", x, facing, None, acts)
LAK = lambda x=0.4, acts=None, lie=True, facing="right": c("lakshman", "lakshman_exile", x, facing, {"pose": "lie"} if lie else None, acts)
SUS = lambda x=0.7, acts=None, facing="left", **kw: c("sushen", "sushena", x, facing, None, acts, **kw)

f.thumb("संजीवनी")
f.shot(1, sky="night", set=[{"piece": "clouds", "count": 3}] + MOON, title={"hindi": "संजीवनी"},
       cast=[H_LIFT(-0.2, [{"t": 0.3, "do": "fly", "to": 0.55, "y": 0.45, "dur": 3.0}], y=0.45, scale=0.8)], camera=cam(0.5, 0.45, 0.04))
f.shot(2, sky="ember", set=[{"piece": "lanka", "layer": 0}, {"piece": "shakti_bolt", "t0": 1.0, "t1": 1.8}],
       cast=[c("meghnad", "meghnad", 0.25, "right", {"held": "shakti"}, [{"t": 1.0, "do": "throw"}]), LAK(0.56, lie=False, facing="left")],
       transition="dissolve", sfx=[{"t": 1.0, "kind": "thunder"}], camera=cam(0.5))
f.shot(3, sky="ember", set=[{"piece": "lanka"}, {"piece": "lightning"}], cast=[LAK(0.5)], camera=cam(0.5, 0.6, 0.06))
f.shot(4, sky="dusk", set=CAMP, cast=[H(-0.1, [{"t": 0.2, "do": "walk", "to": 0.35, "dur": 2.4}]), RAM(0.78, [{"t": 2.6, "do": "startle"}])], transition="dissolve", camera=cam(0.5))
f.shot(5, sky="dusk", set=CAMP, cast=[LAK(0.42), RAM(0.72, [{"t": 0.6, "do": "kneel", "dur": 1}])], camera=cam(0.55, 0.55, 0.05))
f.shot(6, sky="dusk", set=CAMP + [{"piece": "lamp", "x": 0.55}], cast=[RAM(0.3, [{"t": 2.2, "do": "nod"}], "right"),
       c("jamb", "vanara", 0.75, "left", None, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 1.4, "do": "point", "dur": 1}])], camera=cam(0.5))
f.shot(7, sky="night", set=[{"piece": "lanka"}],
       cast=[H(-0.15, [{"t": 0.2, "do": "fly", "to": 0.3, "y": 0.72, "dur": 1.6}], y=0.4), SUS(0.58, [{"t": 2.0, "do": "startle"}, {"t": 3.2, "do": "pranam"}])],
       transition="glide", camera=cam(0.5))
f.shot(8, sky="dusk", set=CAMP, cast=[SUS(0.3, [{"t": 0.4, "do": "pranam"}, {"t": 2.0, "do": "point", "dur": 1.4}], "right"), RAM(0.75)], camera=cam(0.5))
f.shot(9, sky="night", set=[{"piece": "clouds", "count": 4}, {"piece": "birds", "count": 3}] + MOON,
       cast=[H(0.4, [{"t": 0.3, "do": "pranam"}, {"t": 1.6, "do": "fly", "to": 1.3, "y": 0.2, "dur": 2.4}])], sfx=[{"t": 1.6, "kind": "swish"}], camera=cam(0.5))
f.shot(10, sky="night", set=[{"piece": "lotus_lake", "y": 0.72}, {"piece": "parnakuti", "x": 0.85}, {"piece": "ground_mist"}],
       cast=[c("kalanemi", "sage", 0.7, "left", None, [{"t": 1.6, "do": "exit_fade"}]), H(0.1, [{"t": 0.3, "do": "walk", "to": 0.45, "dur": 2.6}])],
       transition="dissolve", camera=cam(0.5))
f.shot(11, sky="predawn", set=[{"piece": "himalaya"}, HILL, {"piece": "herbs"}], cast=[H(0.25, [{"t": 0.4, "do": "point", "dur": 1.2}, {"t": 2.0, "do": "turn"}, {"t": 3.2, "do": "startle"}])],
       transition="dissolve", camera=cam(0.45))
f.shot(12, sky="predawn", set=[{"piece": "himalaya"}], cast=[H_LIFT(0.5, [{"t": 0.6, "do": "raise_arm"}])], transition="slit",
       sfx=[{"t": 0.5, "kind": "conch"}], camera=cam(0.5, 0.45, 0.06), thumb=True)
f.shot(13, sky="moonlit", set=CAMP + MOON + [{"piece": "lamp", "x": 0.55}], cast=[LAK(0.35), RAM(0.65, [{"t": 0.6, "do": "kneel", "dur": 1}, {"t": 2.2, "do": "lower_arm"}])],
       transition="dissolve", camera=cam(0.5, 0.55, 0.05))
f.shot(14, sky="moonlit", set=CAMP + MOON, cast=[H_LIFT(-0.2, [{"t": 0.2, "do": "fly", "to": 0.5, "y": 0.7, "dur": 2.6}], y=0.35),
       c("v1", "vanara", 0.85, "left", None, [{"t": 2.4, "do": "raise_arm"}], layer=1)], sfx=[{"t": 0.3, "kind": "swish"}], camera=cam(0.5))
f.shot(15, sky="moonlit", set=CAMP + [{"piece": "lamp", "x": 0.5}], cast=[RAM(0.2, [{"t": 0.3, "do": "walk", "to": 0.38, "dur": 1.4}, {"t": 2.0, "do": "bless"}], "right"),
       H(0.8, [{"t": 0.3, "do": "walk", "to": 0.62, "dur": 1.4}, {"t": 2.4, "do": "pranam"}], "left")], camera=cam(0.5))
f.shot(16, sky="predawn", set=CAMP + [{"piece": "herb", "x": 0.6}, {"piece": "lamp", "x": 0.85}],
       cast=[LAK(0.4, [{"t": 2.0, "do": "open_eyes"}, {"t": 3.0, "do": "sit_up"}]), SUS(0.72, [{"t": 0.4, "do": "offer"}])], sfx=[{"t": 3.0, "kind": "bell"}], camera=cam(0.5))
f.shot(17, sky="predawn", set=[{"piece": "lanka"}],
       cast=[H(0.3, [{"t": 0.4, "do": "pranam"}], "right"), SUS(0.6, [{"t": 1.2, "do": "bless"}])], transition="dissolve", camera=cam(0.5))
f.shot(18, sky="bhor", set=[{"piece": "palace_gate", "name": "राम काज"}], cast=[H(0.5, [{"t": 0.6, "do": "pranam"}], scale=0.9)], transition="dissolve", camera=cam(0.5, 0.45))
f.shot(19, sky="dawn", set=CAMP + [{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 18}],
       cast=[RAM(0.3, [{"t": 0.6, "do": "bless"}], "right"), H(0.78, [{"t": 1.2, "do": "pranam"}], "left")], transition="dissolve", camera=cam(0.5))
f.shot(20, sky="dawn", set=CAMP + [{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 24}],
       cast=[RAM(0.25, None, "right"), LAK(0.5, [{"t": 0.6, "do": "pranam"}], lie=False), H(0.8, [{"t": 1.0, "do": "bow"}], "left")],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.save("Sanjeevani")
