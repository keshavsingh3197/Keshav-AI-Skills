import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
HALL = [{"piece": "asur_hall"}]
KAIL = [{"piece": "himalaya"}, {"piece": "clouds", "count": 3}]
D = lambda x=0.5, acts=None, ride=False, facing="left", **kw: c("durga", "durga", x, facing, {"rides": "sher"} if ride else None, acts, **kw)
M = lambda x=0.22, acts=None: c("mahi", "mahishasur", x, "right", None, acts)
BUF = lambda x=0.22, acts=None: c("buf", "buffalo", x, "right", None, acts, scale=0.95)
V = lambda x, acts=None, facing="left", **kw: c("vishnu", "vishnu", x, facing, None, acts, **kw)
S = lambda x, acts=None, facing="right", **kw: c("shiva", "shiva", x, facing, None, acts, **kw)
DEVAS = lambda acts=None: [c("indra", "king", 0.18, "right", None, acts, layer=1, scale=0.85),
                           c("deva2", "man", 0.3, "right", None, acts, layer=1, scale=0.8)]

f.thumb("माँ दुर्गा")
f.shot(1, sky="kailash", set=KAIL + [{"piece": "sunrise", "x": 0.5, "y": 0.42}], title={"hindi": "महिषासुर मर्दिनी"},
       cast=[D(0.5, [{"t": 0.6, "do": "enter_fade"}, {"t": 2.2, "do": "bless"}], ride=True, facing="right")],
       sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="asur_hall", set=HALL, cast=[M(0.22, [{"t": 0.4, "do": "plant"}]),
       c("indra", "king", 0.8, "left", None, [{"t": 1.4, "do": "startle"}, {"t": 3.0, "do": "exit_fade"}])], transition="dissolve", camera=cam(0.45))
f.shot(3, sky="kshir", set=[{"piece": "milk_ocean"}, {"piece": "clouds", "count": 2}],
       cast=[V(0.68), S(0.86, facing="left")] + DEVAS([{"t": 2.4, "do": "bow"}]), transition="glide", camera=cam(0.5))
f.shot(4, sky="kshir", set=[{"piece": "milk_ocean"}, {"piece": "clouds", "count": 2}],
       cast=[V(0.35, [{"t": 0.6, "do": "raise_arm"}], "right"), S(0.68, [{"t": 1.0, "do": "raise_arm"}], "left")], camera=cam(0.5, 0.45, 0.06))
f.shot(5, sky="void", set=[{"piece": "clouds", "count": 3}, {"piece": "sunrise", "x": 0.5, "y": 0.45}],
       cast=[V(0.22, [{"t": 0.4, "do": "raise_arm"}], "right"), S(0.8, [{"t": 0.6, "do": "raise_arm"}], "left")], transition="dissolve", camera=cam(0.5, 0.45, 0.06))
f.shot(6, sky="void", set=[{"piece": "clouds", "count": 3}, {"piece": "sunrise", "x": 0.5, "y": 0.5}],
       cast=[D(0.5, [{"t": 1.6, "do": "enter_fade"}], facing="right")], transition="slit", sfx=[{"t": 1.5, "kind": "bell"}], camera=cam(0.5, 0.5, 0.05))
f.shot(7, sky="kailash", set=KAIL + [{"piece": "birds", "count": 4}], cast=[D(0.5, [{"t": 0.8, "do": "bless"}], facing="right")],
       camera=cam(0.5, 0.45), thumb=True)
f.shot(8, sky="kailash", set=KAIL, cast=[S(0.2, [{"t": 0.5, "do": "offer"}], held="trishul"), D(0.5, [{"t": 3.2, "do": "nod"}], facing="left"),
       V(0.8, [{"t": 2.2, "do": "offer"}])], camera=cam(0.5))
f.shot(9, sky="kailash", set=KAIL,
       cast=[c("indra", "king", 0.2, "right", None, [{"t": 0.6, "do": "offer"}]),
             c("lion", "sher", 1.15, "left", None, [{"t": 1.4, "do": "walk", "to": 0.74, "dur": 2}], scale=1.0), D(0.48, [{"t": 3.6, "do": "bless"}], facing="right")],
       camera=cam(0.5))
f.shot(10, sky="storm", set=[{"piece": "himalaya"}, {"piece": "lightning"}, {"piece": "clouds", "count": 4}],
       cast=[D(0.5, [{"t": 0.6, "do": "roar", "dur": 1.4}, {"t": 1.6, "do": "raise_arm"}], ride=True, facing="right")],
       sfx=[{"t": 0.5, "kind": "conch"}, {"t": 1.2, "kind": "thunder"}], camera=cam(0.5, 0.5, 0.06))
f.shot(11, sky="battle", set=[{"piece": "army"}, {"piece": "spears"}, {"piece": "dust"}],
       cast=[c("r1", "rakshasa", 0.15, "right", None, [{"t": 0.4, "do": "charge"}, {"t": 2.4, "do": "exit_fade"}]),
             c("r2", "rakshasa", 0.32, "right", None, [{"t": 0.6, "do": "charge"}, {"t": 2.8, "do": "exit_fade"}], layer=1),
             D(0.74, [{"t": 1.4, "do": "raise_arm"}], ride=True)], transition="dissolve", camera=cam(0.5))
f.shot(12, sky="asur_hall", set=HALL, cast=[BUF(0.22, [{"t": 0.5, "do": "charge"}]), D(0.78, [{"t": 1.8, "do": "plant"}], ride=True)], camera=cam(0.5))
f.shot(13, sky="battle", set=[{"piece": "dust"}, {"piece": "clouds", "count": 2}],
       cast=[c("f1", "lion", 0.3, "right", None, [{"t": 0.1, "do": "enter_fade"}, {"t": 1.4, "do": "exit_fade"}], scale=0.6),
             c("f2", "mahishasur", 0.3, "right", None, [{"t": 1.8, "do": "enter_fade"}, {"t": 3.1, "do": "exit_fade"}]),
             c("f3", "elephant", 0.28, "right", None, [{"t": 3.5, "do": "enter_fade"}], scale=0.6), D(0.8, [{"t": 2.0, "do": "raise_arm"}])],
       camera=cam(0.5))
f.shot(14, sky="asur_hall", set=HALL, cast=[BUF(0.22), D(0.78, [{"t": 0.3, "do": "speak", "dur": 2}, {"t": 1.0, "do": "point", "dur": 1.2}])], camera=cam(0.65))
f.shot(15, sky="asur_hall", set=HALL + [{"piece": "crack_light", "x": 0.3}], cast=[BUF(0.22), D(0.6, [{"t": 0.6, "do": "plant"}])],
       sfx=[{"t": 0.7, "kind": "thud"}], camera=cam(0.45, 0.5, 0.06))
f.shot(16, sky="asur_hall", set=HALL + [{"piece": "crack_light", "x": 0.3}, {"piece": "smoke"}],
       cast=[M(0.25, [{"t": 0.5, "do": "stagger"}, {"t": 1.8, "do": "exit_fade"}]), D(0.72, [{"t": 2.6, "do": "bless"}])], camera=cam(0.5))
f.shot(17, sky="kailash", set=KAIL + [{"piece": "flowers", "count": 30}],
       cast=[c("s1", "sage", 0.18, "right", None, [{"t": 0.8, "do": "bow"}]), D(0.5, [{"t": 2.2, "do": "bless"}], ride=True, facing="right"),
             c("s2", "sage", 0.84, "left", None, [{"t": 1.2, "do": "bow"}])], transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(18, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.45}, {"piece": "lamp", "x": 0.85}, {"piece": "flowers", "count": 16}],
       cast=[D(0.5, None, facing="right", scale=0.9)], transition="dissolve", camera=cam(0.5, 0.42, 0.05))
f.shot(19, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.45}, {"piece": "flowers", "count": 16}, {"piece": "birds", "count": 3}],
       cast=[D(0.5, [{"t": 0.8, "do": "bless"}], facing="right", scale=0.85), c("v1", "villager", 0.15, "right", None, [{"t": 1.2, "do": "pranam"}], layer=1),
             c("w1", "woman", 0.84, "left", None, [{"t": 1.4, "do": "pranam"}], layer=1), c("ch", "child", 0.72, "left", None, [{"t": 1.6, "do": "pranam"}], layer=1)],
       camera=cam(0.5))
f.shot(20, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.45}, {"piece": "flowers", "count": 20}],
       cast=[D(0.5, [{"t": 0.4, "do": "bless"}, {"t": 1.4, "do": "roar", "dur": 1.2}], ride=True, facing="right")],
       sfx=[{"t": 0.3, "kind": "conch"}, {"t": 1.6, "kind": "bell"}], camera=cam(0.5))
f.save("Durga Mahishasur")
