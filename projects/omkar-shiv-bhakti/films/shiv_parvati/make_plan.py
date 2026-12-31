import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
BOX = [{"piece": "katha_box", "at": 0.5, "name": "शिव पार्वती"}] if not WIDE else [{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3}, {"piece": "flowers", "count": 12}]
KAIL = [{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3}]
FOREST = [{"piece": "himalaya"}, {"piece": "banyan", "x": 0.88}]
PAR = lambda x=0.45, acts=None, facing="right", pose=None, **kw: c("parvati", "parvati", x, facing, {"pose": pose} if pose else None, acts, **kw)
SHIVA = lambda x=0.6, acts=None, facing="left", pose=None, **kw: c("shiva", "shiva", x, facing, {"pose": pose} if pose else None, acts, **kw)
RISHI = lambda i, x, acts=None, facing="left": c(i, "sage", x, facing, None, acts, scale=0.9)

f.thumb("शिव पार्वती")
f.shot(1, sky="court" if not WIDE else "kailash", set=BOX, title={"hindi": "शिव पार्वती"}, cast=[SHIVA(0.5, [{"t": 1.0, "do": "bless"}], pose="darshan", scale=0.95)], camera=cam(0.5, 0.45, 0.04))
f.shot(2, sky="kailash", set=[{"piece": "himalaya"}, {"piece": "palace", "x": 0.8}, {"piece": "flowers", "count": 12}],
       cast=[c("himachal", "king", 0.6, "left", {"color": "cream"}, [{"t": 1.6, "do": "bless"}]), PAR(0.35, [{"t": 0.4, "do": "enter_fade"}], scale=0.8)], transition="dissolve", camera=cam(0.5))
f.shot(3, sky="kailash", set=[{"piece": "himalaya"}, {"piece": "palace", "x": 0.82}], cast=[c("narad", "sage", 0.65, "left", {"held": "staff"}, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.0, "do": "point", "dur": 1.4}]),
       c("himachal", "king", 0.3, "right", {"color": "cream"}, [{"t": 2.6, "do": "pranam"}])], camera=cam(0.5))
f.shot(4, sky="dawn", set=FOREST, cast=[PAR(0.15, [{"t": 0.2, "do": "walk", "to": 0.45, "dur": 2.6}, {"t": 3.2, "do": "pranam"}])], camera=cam(0.45))
f.shot(5, sky="dawn", set=FOREST + [{"piece": "flowers", "count": 10}], cast=[PAR(0.45, [{"t": 0.4, "do": "close_eyes", "dur": 1}, {"t": 2.0, "do": "pranam"}])], camera=cam(0.45, 0.5, 0.05, "pan_left"))
f.shot(6, sky="kailash", set=FOREST + [{"piece": "stars"}], cast=[PAR(0.45, [{"t": 0.6, "do": "kneel", "dur": 1}, {"t": 2.2, "do": "close_eyes", "dur": 1}])], transition="dissolve", camera=cam(0.45, 0.55, 0.06))
f.shot(7, sky="kailash", set=FOREST + [{"piece": "clouds", "count": 4}, {"piece": "flowers", "count": 20}], cast=[PAR(0.45, [{"t": 0.4, "do": "open_eyes"}, {"t": 1.4, "do": "raise_arm"}])],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.45, 0.4, 0.04, "rise"))
f.shot(8, sky="kailash", set=KAIL, cast=[SHIVA(0.74, [{"t": 0.4, "do": "point", "dur": 1.4}]), RISHI("r1", 0.18, [{"t": 1.6, "do": "bow"}], "right"), RISHI("r2", 0.4, [{"t": 1.8, "do": "bow"}], "right")],
       camera=cam(0.5))
f.shot(9, sky="dawn", set=FOREST, cast=[PAR(0.3), RISHI("r1", 0.62, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.0, "do": "point", "dur": 1.2}]), RISHI("r2", 0.78)], camera=cam(0.55))
f.shot(10, sky="dawn", set=FOREST, cast=[PAR(0.3), RISHI("r1", 0.62, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.2, "do": "nod"}]), RISHI("r2", 0.78)], camera=cam(0.5))
f.shot(11, sky="sunset", set=FOREST, cast=[PAR(0.38, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.0, "do": "speak", "dur": 2}]), RISHI("r1", 0.68)], camera=cam(0.4, 0.45, 0.06))
f.shot(12, sky="sunset", set=FOREST + [{"piece": "sunrise", "x": 0.4, "y": 0.42}], cast=[PAR(0.4, [{"t": 0.4, "do": "pranam"}, {"t": 2.0, "do": "bless"}])], transition="slit",
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.4, 0.45, 0.06), thumb=True)
f.shot(13, sky="dawn", set=FOREST + [{"piece": "flowers", "count": 20}], cast=[PAR(0.3), RISHI("r1", 0.6, [{"t": 0.4, "do": "bow"}]), RISHI("r2", 0.76, [{"t": 0.8, "do": "raise_arm"}])], camera=cam(0.5))
f.shot(14, sky="kailash", set=KAIL, cast=[SHIVA(0.5, [{"t": 0.4, "do": "nod"}, {"t": 1.4, "do": "bless"}], pose="darshan", scale=0.95)], transition="dissolve", camera=cam(0.5, 0.42))
f.shot(15, sky="storm", set=[{"piece": "himalaya"}, {"piece": "smoke"}, {"piece": "clouds", "count": 4, "dark": True}],
       cast=[SHIVA(0.35, [{"t": 0.4, "do": "raise_arm"}], "right", scale=0.9), c("nandi", "nandi", 0.62, "left", None, [{"t": 1.0, "do": "nod"}], scale=0.8),
             c("gana1", "vanara", 0.85, "left", {"color": "black"}, [{"t": 0.8, "do": "raise_arm"}], scale=0.7)], sfx=[{"t": 0.4, "kind": "dhol"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(16, sky="dusk", set=[{"piece": "palace", "x": 0.5}, {"piece": "lamp", "x": 0.15}, {"piece": "lamp", "x": 0.85}, {"piece": "flowers", "count": 20}],
       cast=[SHIVA(0.35, None, "right"), PAR(0.65, [{"t": 0.6, "do": "pranam"}], "left")], transition="dissolve", sfx=[{"t": 0.6, "kind": "bell"}], camera=cam(0.5))
f.shot(17, sky="dusk", set=[{"piece": "palace", "x": 0.5}, {"piece": "flowers", "count": 44}, {"piece": "clouds", "count": 3}],
       cast=[SHIVA(0.38, [{"t": 0.6, "do": "bless"}], "right"), PAR(0.62, [{"t": 1.4, "do": "bow"}], "left")], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(18, sky="kailash", set=KAIL + [{"piece": "flowers", "count": 20}], cast=[SHIVA(0.42, [{"t": 0.4, "do": "bless"}], "right", scale=0.95), PAR(0.6, None, "left", scale=0.9)],
       transition="dissolve", camera=cam(0.5, 0.45))
f.shot(19, sky="kailash", set=KAIL + [{"piece": "flowers", "count": 24}], cast=[SHIVA(0.42, None, "right", scale=0.95), PAR(0.6, [{"t": 0.8, "do": "pranam"}], "left", scale=0.9)],
       camera=cam(0.5, 0.45, 0.04))
f.shot(20, sky="kailash", set=KAIL + [{"piece": "flowers", "count": 28}], cast=[SHIVA(0.42, [{"t": 0.4, "do": "raise_arm"}], "right", scale=0.95), PAR(0.6, None, "left", scale=0.9)],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04))
f.save("Shiv Parvati")
