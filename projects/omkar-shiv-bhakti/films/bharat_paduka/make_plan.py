import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
BOX = [{"piece": "katha_box", "at": 0.5, "name": "भरत"}] if not WIDE else [{"piece": "hills"}, {"piece": "parnakuti", "x": 0.85}, {"piece": "sunrise", "x": 0.25, "y": 0.42}]
COURT = [{"piece": "ram_court", "name": "अयोध्या"}]
CHITRA = [{"piece": "parnakuti", "x": 0.88}, {"piece": "banyan", "x": 0.1}, {"piece": "hills"}, {"piece": "flowers", "count": 10}]
RAM = lambda x=0.62, acts=None, facing="left", **kw: c("ram", "ram_exile", x, facing, None, acts, **kw)
LAK = lambda x=0.8, acts=None, facing="left", **kw: c("lakshman", "lakshman_exile", x, facing, None, acts, **kw)
SITA = lambda x=0.74, acts=None, facing="left", **kw: c("sita", "sita", x, facing, None, acts, **kw)
BHARAT = lambda x=0.35, acts=None, facing="right", **kw: c("bharat", "man", x, facing, {"costume": "dhoti", "color": "ochre", "beard": "none", "headwear": "crown", "skin": "fair", "held": "none"}, acts, **kw)
BHARAT_T = lambda x=0.4, acts=None, facing="right", **kw: c("bharat_t", "man", x, facing, {"costume": "dhoti", "color": "ochre", "beard": "none", "headwear": "jata", "skin": "fair", "held": "none"}, acts, **kw)
VASI = lambda x=0.15, acts=None: c("vasishtha", "sage", x, "right", None, acts)

f.thumb("भरत की पादुका")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "भरत"}, cast=[BHARAT_T(0.5, [{"t": 1.0, "do": "pranam"}])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="dusk", set=[{"piece": "palace", "x": 0.82}, {"piece": "hills"}], cast=[RAM(0.4, [{"t": 0.3, "do": "walk", "to": 0.05, "dur": 2.6}]),
       c("dasharath", "king", 0.7, "left", {"color": "cream"}, [{"t": 1.6, "do": "raise_arm"}, {"t": 3.2, "do": "kneel", "dur": 1}])], transition="dissolve", camera=cam(0.5))
f.shot(3, sky="dusk", set=COURT, cast=[BHARAT(-0.05, [{"t": 0.2, "do": "walk", "to": 0.35, "dur": 2.2}, {"t": 2.8, "do": "startle"}])], camera=cam(0.45))
f.shot(4, sky="court", set=COURT, cast=[BHARAT(0.35, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.0, "do": "turn"}]), VASI(0.7) | {"facing": "left"}], camera=cam(0.5))
f.shot(5, sky="court", set=COURT, cast=[BHARAT(0.4, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.2, "do": "point", "dur": 1.4}])], camera=cam(0.45, 0.45, 0.05))
f.shot(6, sky="day", set=[{"piece": "hills"}, {"piece": "trees"}, {"piece": "dust"}], cast=[VASI(-0.2) | {"actions": [{"t": 0.4, "do": "walk", "to": 0.22, "dur": 2.6}]},
       BHARAT(0.0, [{"t": 0.2, "do": "walk", "to": 0.42, "dur": 2.6}]), c("maa", "queen", -0.4, "right", {"color": "cream"}, [{"t": 0.6, "do": "walk", "to": 0.05, "dur": 2.6}])],
       transition="dissolve", camera=cam(0.4, 0.5, 0.03, "pan_right"))
f.shot(7, sky="day", set=CHITRA, cast=[RAM(0.6, [{"t": 0.6, "do": "startle"}]), BHARAT(0.2, [{"t": 0.2, "do": "walk", "to": 0.42, "dur": 1.4}, {"t": 1.8, "do": "kneel", "dur": 1}, {"t": 3.0, "do": "bow"}])],
       camera=cam(0.5))
f.shot(8, sky="day", set=CHITRA + [{"piece": "flowers", "count": 24}], cast=[RAM(0.56, [{"t": 0.4, "do": "walk", "to": 0.5, "dur": 0.8}, {"t": 1.4, "do": "bless"}]), BHARAT(0.38, [{"t": 1.0, "do": "stand"}])],
       transition="slit", sfx=[{"t": 1.4, "kind": "bell"}], camera=cam(0.45, 0.45, 0.06), thumb=True)
f.shot(9, sky="day", set=CHITRA, cast=[BHARAT(0.38, [{"t": 0.4, "do": "pranam"}, {"t": 2.0, "do": "speak", "dur": 2}]), RAM(0.62), SITA(0.76), LAK(0.9)], camera=cam(0.5))
f.shot(10, sky="dusk", set=CHITRA, cast=[BHARAT(0.38), RAM(0.62, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.0, "do": "raise_arm"}])], camera=cam(0.6))
f.shot(11, sky="dusk", set=CHITRA, cast=[BHARAT(0.38, [{"t": 1.6, "do": "bow"}]), RAM(0.62, [{"t": 0.4, "do": "nod"}, {"t": 0.8, "do": "bless"}])], camera=cam(0.55, 0.45))
f.shot(12, sky="sunset", set=CHITRA, cast=[BHARAT(0.4, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 1.8, "do": "pranam"}]), RAM(0.62)], camera=cam(0.5, 0.55, 0.05))
f.shot(13, sky="sunset", set=CHITRA + [{"piece": "flowers", "count": 18}], cast=[RAM(0.6, [{"t": 0.4, "do": "offer"}]), BHARAT(0.4, [{"t": 1.6, "do": "raise_arm"}])], sfx=[{"t": 0.6, "kind": "bell"}],
       camera=cam(0.5, 0.5, 0.06))
f.shot(14, sky="sunset", set=CHITRA, cast=[BHARAT(0.42, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.0, "do": "bow"}]), RAM(0.64, [{"t": 2.8, "do": "bless"}])], camera=cam(0.45))
f.shot(15, sky="court", set=COURT + [{"piece": "flowers", "count": 20}], cast=[BHARAT_T(0.3, [{"t": 0.4, "do": "offer"}, {"t": 2.2, "do": "kneel", "dur": 1}])], transition="dissolve",
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.05))
f.shot(16, sky="dusk", set=[{"piece": "hut", "x": 0.72}, {"piece": "hills"}, {"piece": "lamp", "x": 0.2}], cast=[BHARAT_T(0.45, [{"t": 0.4, "do": "walk", "to": 0.6, "dur": 2}, {"t": 2.6, "do": "pranam"}])],
       camera=cam(0.55))
f.shot(17, sky="night", set=[{"piece": "hut", "x": 0.72}, {"piece": "stars"}, {"piece": "lamp", "x": 0.5}], cast=[BHARAT_T(0.35, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 2.0, "do": "close_eyes", "dur": 1}])],
       camera=cam(0.45, 0.55, 0.05))
f.shot(18, sky="court", set=COURT, cast=[BHARAT_T(0.35, [{"t": 0.4, "do": "pranam"}, {"t": 2.2, "do": "bless"}])], camera=cam(0.5))
f.shot(19, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 22}, {"piece": "lamp", "x": 0.65}],
       cast=[BHARAT_T(0.4, [{"t": 0.4, "do": "pranam"}, {"t": 2.4, "do": "bow"}])], transition="dissolve", camera=cam(0.5, 0.5, 0.04))
f.shot(20, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 26}, {"piece": "hills"}],
       cast=[RAM(0.5, [{"t": 0.4, "do": "bless"}], "right"), BHARAT_T(0.75, [{"t": 1.0, "do": "pranam"}, {"t": 4.2, "do": "bow"}], "left")], camera=cam(0.5))
f.shot(21, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 30}, {"piece": "hills"}],
       cast=[LAK(0.2, None, "right"), RAM(0.42, [{"t": 0.4, "do": "bless"}], "right"), SITA(0.58, None, "left"), BHARAT_T(0.8, [{"t": 0.8, "do": "pranam"}], "left")],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Bharat Paduka")
