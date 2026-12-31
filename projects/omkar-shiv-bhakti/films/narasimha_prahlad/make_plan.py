import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
HALL = [{"piece": "asur_hall"}]
PIL = lambda at=None: [{"piece": "pillar", "x": 0.5, **({"at": at} if at is not None else {})}]
K = lambda x=0.22, acts=None, facing="right": c("king", "hiranyakashipu", x, facing, None, acts)
P = lambda x=0.8, acts=None, facing="left", **kw: c("prahlad", "prahlad", x, facing, {"held": "none"}, acts, **kw)
N = lambda x=0.5, acts=None, facing="right": c("nara", "narasimha", x, facing, None, acts)
BOX = lambda name: [{"piece": "katha_box", "at": 0.5, "name": name}] if not WIDE else [{"piece": "hills"}, {"piece": "sunrise", "x": 0.75, "y": 0.42}, {"piece": "flowers", "count": 12}]

f.thumb("नरसिंह अवतार")
f.shot(1, sky="asur_hall", set=HALL + PIL(1.0), title={"hindi": "भक्त प्रह्लाद"},
       cast=[N(0.5, [{"t": 1.2, "do": "enter_fade"}, {"t": 2.4, "do": "roar", "dur": 1.4}])], sfx=[{"t": 1.0, "kind": "thunder"}], camera=cam(0.5, 0.5, 0.05))
f.shot(2, sky="asur_hall", set=HALL, cast=[K(-0.12, [{"t": 0.3, "do": "walk", "to": 0.22, "dur": 2.4}, {"t": 2.8, "do": "plant"}]), P(0.8)],
       transition="dissolve", camera=cam(0.4))
f.shot(3, sky="court" if not WIDE else "dawn", set=BOX("प्रह्लाद"), cast=[P(0.49, [{"t": 1.4, "do": "bow"}], facing="right")], camera=cam(0.5, 0.5, 0.04))
f.shot(4, sky="asur_hall", set=HALL, cast=[K(0.22, [{"t": 0.4, "do": "speak", "dur": 1.8}, {"t": 2.4, "do": "point", "dur": 1}]), P(0.8)], camera=cam(0.35))
f.shot(5, sky="asur_hall", set=HALL, cast=[K(0.22), P(0.8, [{"t": 0.3, "do": "speak", "dur": 2}, {"t": 1.6, "do": "raise_arm"}])], camera=cam(0.7))
f.shot(6, sky="night", set=[{"piece": "hills"}, {"piece": "fire", "x": 0.62}],
       cast=[c("ele", "elephant", 0.18, "right", None, [{"t": 0.6, "do": "trunk_swing"}], scale=0.6),
             c("nag", "snake", 0.44, "right", None, None, scale=0.6), P(0.82)], transition="dissolve", camera=cam(0.5))
f.shot(7, sky="night", set=[{"piece": "hills"}, {"piece": "lamp", "x": 0.85}],
       cast=[c("ele", "elephant", 0.18, "right", None, [{"t": 0.4, "do": "exit_fade"}], scale=0.6), P(0.6, [{"t": 1.4, "do": "bow"}])],
       camera=cam(0.6, 0.5, 0.05))
f.shot(8, sky="asur_hall", set=HALL + PIL(), cast=[K(0.22, [{"t": 0.3, "do": "plant"}, {"t": 1.2, "do": "speak", "dur": 2}]), P(0.8)],
       transition="dissolve", camera=cam(0.3))
f.shot(9, sky="asur_hall", set=HALL + PIL(), cast=[K(0.22, [{"t": 2.6, "do": "startle"}]), P(0.8, [{"t": 0.3, "do": "speak", "dur": 2}, {"t": 1.0, "do": "raise_arm"}])],
       camera=cam(0.7))
f.shot(10, sky="asur_hall", set=HALL + PIL(), cast=[K(0.22, [{"t": 0.4, "do": "speak", "dur": 1.6}, {"t": 2.0, "do": "point", "dur": 1.2}]), P(0.8)],
       camera=cam(0.5, 0.5))
f.shot(11, sky="asur_hall", set=HALL + PIL(), cast=[K(0.22, [{"t": 0.2, "do": "walk", "to": 0.36, "dur": 1.2}, {"t": 1.6, "do": "strike"}])],
       sfx=[{"t": 1.7, "kind": "thud"}], camera=cam(0.45, 0.5, 0.05))
f.shot(12, sky="asur_hall", set=HALL + PIL(0.4) + [{"piece": "lightning"}], cast=[K(0.22, [{"t": 0.6, "do": "startle"}])],
       sfx=[{"t": 0.4, "kind": "thunder"}], camera=cam(0.5, 0.5, 0.06))
f.shot(13, sky="asur_hall", set=HALL + PIL(0.9), cast=[N(0.5, [{"t": 1.1, "do": "enter_fade"}, {"t": 2.0, "do": "roar", "dur": 1.4}]),
       P(0.86, [{"t": 2.6, "do": "bow"}])], transition="slit", sfx=[{"t": 1.0, "kind": "conch"}], camera=cam(0.5), thumb=True)
f.shot(14, sky="asur_hall", set=HALL, cast=[N(0.5, [{"t": 1.6, "do": "raise_arm"}])], camera=cam(0.5, 0.4, 0.07))
f.shot(15, sky="dusk", set=[{"piece": "ground_mist"}, {"piece": "palace_door", "x": 0.5}],
       cast=[N(0.3, [{"t": 0.8, "do": "raise_arm"}]), K(0.75, None, "left")], transition="dissolve", camera=cam(0.5))
f.shot(16, sky="asur_hall", set=HALL + [{"piece": "crack_light", "x": 0.5}],
       cast=[N(0.28, [{"t": 0.3, "do": "raise_arm"}]), K(0.78, [{"t": 0.6, "do": "stagger"}, {"t": 2.0, "do": "exit_fade"}], "left")], camera=cam(0.5))
f.shot(17, sky="asur_hall", set=HALL + [{"piece": "flowers", "count": 40}],
       cast=[N(0.28), P(1.1, [{"t": 0.3, "do": "walk", "to": 0.74, "dur": 2.2}, {"t": 3.0, "do": "bow"}])], sfx=[{"t": 0.4, "kind": "bell"}],
       transition="dissolve", camera=cam(0.5))
f.shot(18, sky="asur_hall", set=HALL + [{"piece": "flowers", "count": 30}],
       cast=[N(0.42, [{"t": 1.0, "do": "bless"}]), P(0.7, [{"t": 0.4, "do": "kneel", "dur": 1}])], camera=cam(0.55, 0.5, 0.05))
f.shot(19, sky="court" if not WIDE else "dawn", set=BOX("श्रीमद्भागवत"), cast=[P(0.49, [{"t": 1.0, "do": "bow"}], facing="right")], transition="dissolve", camera=cam(0.5))
f.shot(20, sky="kshir", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "hills"}, {"piece": "clouds", "count": 2}],
       cast=[c("vd", "vishnu", 0.5, "right", {"pose": "darshan"}, scale=0.85)], transition="dissolve", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.4))
f.shot(21, sky="kshir", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "hills"}, {"piece": "flowers", "count": 20}],
       cast=[c("vd", "vishnu", 0.45, "right", {"pose": "darshan"}, scale=0.85), P(0.8, [{"t": 0.6, "do": "bow"}])], camera=cam(0.5))
f.save("Narasimha Prahlad")
