import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
COURT = [{"piece": "ram_court", "name": "राजमहल"}]
NIGHT = [{"piece": "stars"}, {"piece": "big_moon", "x": 0.8, "y": 0.2}]
DH = lambda x=0.3, acts=None, facing="right", opts=None, **kw: c("dhruv", "child", x, facing, opts, acts, **kw)
KING = lambda x=0.3, acts=None: c("king", "king", x, "right", None, acts)
SUR = lambda x=0.8, acts=None: c("suruchi", "queen", x, "left", None, acts)
SUN = lambda x=0.4, acts=None, **kw: c("suniti", "woman", x, "right", None, acts, **kw)
NAR = lambda x=0.72, acts=None: c("narad", "sage", x, "left", None, acts)
FOREST = [{"piece": "hills"}, {"piece": "banyan", "x": 0.85}]
RIVER = [{"piece": "hills"}, {"piece": "trees"}]  # Madhuvan on the Yamuna bank: no water under the figures

f.thumb("भक्त ध्रुव")
f.shot(1, sky="night", set=NIGHT + [{"piece": "banyan", "x": 0.15}], title={"hindi": "भक्त ध्रुव"},
       cast=[DH(0.5, [{"t": 1.2, "do": "raise_arm"}])], camera=cam(0.5, 0.4, 0.04, "rise"))
f.shot(2, sky="court", set=COURT, cast=[KING(0.3, [{"t": 2.2, "do": "nod"}]), SUR(0.8),
       c("uttam", "boy", 0.72, "left", None, [{"t": 0.4, "do": "walk", "to": 0.44, "dur": 2}])], transition="dissolve", camera=cam(0.5))
f.shot(3, sky="court", set=COURT, cast=[KING(0.3), SUR(0.8), DH(1.1, [{"t": 0.3, "do": "walk", "to": 0.55, "dur": 2.2}, {"t": 2.9, "do": "raise_arm"}], "left")],
       camera=cam(0.45))
f.shot(4, sky="court", set=COURT, cast=[SUR(0.8, [{"t": 0.3, "do": "speak", "dur": 2.4}, {"t": 1.2, "do": "point", "dur": 1.2}]),
       DH(0.4, [{"t": 2.6, "do": "startle"}])], camera=cam(0.6))
f.shot(5, sky="court", set=COURT, cast=[KING(0.3), DH(0.55, [{"t": 0.8, "do": "turn"}, {"t": 1.4, "do": "walk", "to": 1.15, "dur": 2.4}])], camera=cam(0.45))
f.shot(6, sky="dusk", set=[{"piece": "hut", "x": 0.85}, {"piece": "lamp", "x": 0.15}],
       cast=[SUN(0.4, [{"t": 0.6, "do": "bless"}, {"t": 2.0, "do": "speak", "dur": 2}]), DH(0.62, None, "left")], transition="dissolve", camera=cam(0.5))
f.shot(7, sky="dusk", set=[{"piece": "hut", "x": 0.85}, {"piece": "lamp", "x": 0.15}],
       cast=[SUN(0.4, [{"t": 0.4, "do": "raise_arm"}]), DH(0.62, [{"t": 1.8, "do": "bow"}], "left")], camera=cam(0.55, 0.45))
f.shot(8, sky="day", set=FOREST, cast=[DH(-0.1, [{"t": 0.2, "do": "walk", "to": 0.38, "dur": 2.4}]), NAR(0.74, [{"t": 2.4, "do": "enter_fade"}, {"t": 3.4, "do": "speak", "dur": 1.6}])],
       transition="glide", camera=cam(0.5))
f.shot(9, sky="day", set=FOREST, cast=[NAR(0.72, [{"t": 0.3, "do": "speak", "dur": 2}, {"t": 1.0, "do": "point", "dur": 1}]), DH(0.32, [{"t": 2.6, "do": "plant"}])],
       camera=cam(0.5))
f.shot(10, sky="day", set=FOREST + [{"piece": "flowers", "count": 14}], cast=[NAR(0.66, [{"t": 0.6, "do": "bless"}]), DH(0.35, [{"t": 1.4, "do": "bow"}])],
       sfx=[{"t": 0.5, "kind": "bell"}], camera=cam(0.5, 0.45, 0.05))
f.shot(11, sky="dawn", set=RIVER + [{"piece": "parnakuti", "x": 0.82}], cast=[DH(0.42, [{"t": 1.0, "do": "close_eyes", "dur": 1}], opts={"pose": "sitg"})],
       transition="dissolve", camera=cam(0.45))
f.shot(12, sky="sunset", set=RIVER + [{"piece": "flowers", "count": 14}], cast=[DH(0.45, None, opts={"pose": "sitg", "eyes": "closed"})],
       transition="dissolve", camera=cam(0.45, 0.55, 0.04, "pan_left"))
f.shot(13, sky="night", set=RIVER + NIGHT, cast=[DH(0.45, [{"t": 0.6, "do": "stand"}], opts={"eyes": "closed"})], transition="dissolve", camera=cam(0.45, 0.5, 0.06))
f.shot(14, sky="storm", set=[{"piece": "clouds", "count": 4}, {"piece": "stars"}, {"piece": "mist"}, {"piece": "lightning"}],
       cast=[c("garuda", "garuda", 1.2, "left", {"flap": True}, [{"t": 1.6, "do": "fly", "to": 0.7, "y": 0.3, "dur": 2.4}], y=0.3, scale=0.4, layer=1)],
       transition="slit", sfx=[{"t": 0.4, "kind": "thunder"}], camera=cam(0.5, 0.4))
f.shot(15, sky="dawn", set=[{"piece": "clouds", "count": 3}, {"piece": "sunrise", "x": 0.5, "y": 0.45}] + RIVER,
       cast=[c("garuda", "garuda", 1.3, "left", {"flap": True}, [{"t": 0.2, "do": "fly", "to": 0.75, "y": 0.34, "dur": 3}], y=0.3, scale=0.55),
             c("vishnu", "vishnu", 1.15, "left", None, [{"t": 0.4, "do": "fly", "to": 0.4, "y": 0.7, "dur": 3}], y=0.35, scale=0.7)],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.shot(16, sky="kshir", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 18}, {"piece": "birds", "count": 3}],
       cast=[c("vd", "vishnu", 0.56, "left", {"pose": "darshan"}, scale=0.85), DH(0.16, [{"t": 0.6, "do": "open_eyes"}, {"t": 1.6, "do": "bow"}], layer=3)],
       transition="dissolve", camera=cam(0.5, 0.45), thumb=True)
f.shot(17, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.45}, {"piece": "flowers", "count": 12}],
       cast=[c("vishnu", "vishnu", 0.62, "left", None, [{"t": 0.8, "do": "bless"}]), DH(0.36)], sfx=[{"t": 0.8, "kind": "conch"}], camera=cam(0.5))
f.shot(18, sky="night", set=[{"piece": "stars"}, {"piece": "star", "x": 0.5, "y": 0.14}, {"piece": "clouds", "count": 2}],
       cast=[c("vishnu", "vishnu", 0.62, "left", None, [{"t": 0.6, "do": "raise_arm"}]), DH(0.36, [{"t": 2.0, "do": "bow"}])],
       transition="dissolve", camera=cam(0.5, 0.4, 0.04, "rise"))
f.shot(19, sky="dusk", set=[{"piece": "parnakuti", "x": 0.2}, {"piece": "lamp", "x": 0.82}], cast=[SUN(0.5, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 1.6, "do": "pranam"}])],
       transition="dissolve", camera=cam(0.5))
f.shot(20, sky="night", set=[{"piece": "stars"}, {"piece": "star", "x": 0.5, "y": 0.14}, {"piece": "lamp", "x": 0.8}],
       cast=[DH(0.5, [{"t": 0.6, "do": "pranam"}], opts={"pose": "sitg"})], camera=cam(0.5))
f.shot(21, sky="night", set=NIGHT + [{"piece": "star", "x": 0.5, "y": 0.2}], cast=[], sfx=[{"t": 0.3, "kind": "bell"}, {"t": 1.4, "kind": "conch"}],
       transition="dissolve", camera=cam(0.5, 0.3, 0.05, "rise"))
f.save("Dhruv")
