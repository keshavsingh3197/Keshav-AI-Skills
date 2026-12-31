import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
BOX = [{"piece": "katha_box", "at": 0.5, "name": "वामन"}] if not WIDE else [{"piece": "hills"}, {"piece": "sunrise", "x": 0.25, "y": 0.42}, {"piece": "flowers", "count": 12}]
YAJNA = [{"piece": "river", "y": 0.7}, {"piece": "lamp", "x": 0.5}, {"piece": "smoke"}, {"piece": "banyan", "x": 0.9}]
VAM = lambda x=0.3, acts=None, facing="right", **kw: c("vaman", "child", x, facing, {"costume": "dhoti", "color": "ochre", "beard": "none", "held": "staff", "skin": "brown"}, acts, **{"scale": 1.15, **kw})
BALI = lambda x=0.7, acts=None, facing="left", **kw: c("bali", "king", x, facing, {"color": "indigo"}, acts, **kw)
SHUKRA = lambda x=0.88, acts=None, facing="left": c("shukra", "sage", x, facing, None, acts)
ADITI = lambda x=0.4, acts=None, **kw: c("aditi", "queen", x, "right", {"color": "teal"}, acts, **kw)
TRI = lambda x=0.5, acts=None, scale=1.25: c("trivikram", "vishnu", x, "right", {"pose": "darshan"}, acts, scale=scale, y=0.86)

f.thumb("वामन अवतार")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "वामन अवतार"}, cast=[VAM(0.45, [{"t": 1.0, "do": "raise_arm"}])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="asur_hall", set=[{"piece": "asur_hall"}], cast=[BALI(0.62, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.6, "do": "point", "dur": 1.2}]),
       c("deva", "king", 0.2, "right", {"held": "none", "color": "cream"}, [{"t": 2.0, "do": "exit_fade"}], scale=0.85)], transition="dissolve", camera=cam(0.5))
f.shot(3, sky="dawn", set=[{"piece": "hills"}, {"piece": "lamp", "x": 0.62}, {"piece": "flowers", "count": 10}], cast=[ADITI(0.42, [{"t": 0.5, "do": "pranam"}, {"t": 2.4, "do": "kneel", "dur": 1}])], camera=cam(0.45))
f.shot(4, sky="kshir", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "clouds", "count": 3}],
       cast=[c("vishnu", "vishnu", 0.5, "right", {"pose": "darshan"}, [{"t": 0.3, "do": "enter_fade"}, {"t": 2.2, "do": "bless"}], scale=0.95)], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.42))
f.shot(5, sky="dawn", set=[{"piece": "hills"}, {"piece": "flowers", "count": 14}], cast=[VAM(-0.1, [{"t": 0.2, "do": "walk", "to": 0.45, "dur": 2.6}, {"t": 3.2, "do": "bless"}])], camera=cam(0.45))
f.shot(6, sky="day", set=YAJNA, cast=[BALI(0.62, [{"t": 0.6, "do": "offer"}], facing="right"), SHUKRA(0.3, [{"t": 2.0, "do": "raise_arm"}], "right")], transition="dissolve", camera=cam(0.5))
f.shot(7, sky="day", set=YAJNA, cast=[VAM(-0.05, [{"t": 0.2, "do": "walk", "to": 0.28, "dur": 2}]), BALI(0.66, [{"t": 1.8, "do": "stand"}, {"t": 2.6, "do": "pranam"}]), SHUKRA(0.86, [{"t": 2.2, "do": "startle"}])], camera=cam(0.5))
f.shot(8, sky="day", set=YAJNA, cast=[VAM(0.3), BALI(0.62, [{"t": 0.4, "do": "bow"}, {"t": 2.0, "do": "offer"}])], camera=cam(0.5))
f.shot(9, sky="day", set=YAJNA, cast=[VAM(0.3, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.2, "do": "raise_arm"}]), BALI(0.62)], camera=cam(0.4, 0.55, 0.05))
f.shot(10, sky="dusk", set=YAJNA, cast=[SHUKRA(0.5, [{"t": 0.4, "do": "point", "dur": 1.4}, {"t": 2.2, "do": "startle"}], "left"), BALI(0.78, None, "left")], camera=cam(0.55))
f.shot(11, sky="dusk", set=YAJNA, cast=[BALI(0.55, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.6, "do": "nod"}], facing="left"), VAM(0.25, [{"t": 3.6, "do": "bless"}])], camera=cam(0.45))
f.shot(12, sky="kshir", set=[{"piece": "clouds", "count": 4}, {"piece": "stars"}], cast=[TRI(0.5, [{"t": 0.3, "do": "enter_rise"}], scale=1.05)], transition="slit",
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.08, "rise"), thumb=True)
f.shot(13, sky="kshir", set=[{"piece": "clouds", "count": 5}, {"piece": "stars"}, {"piece": "big_moon", "x": 0.18, "y": 0.2}], cast=[TRI(0.55, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.4, "do": "bless"}], scale=1.12)],
       camera=cam(0.5, 0.35, 0.05, "rise"))
f.shot(14, sky="kshir", set=[{"piece": "clouds", "count": 4}, {"piece": "stars"}], cast=[TRI(0.5, [{"t": 0.4, "do": "point", "dur": 1.6}], scale=1.12)], camera=cam(0.5, 0.4))
f.shot(15, sky="sunset", set=YAJNA, cast=[BALI(0.5, [{"t": 0.4, "do": "offer"}, {"t": 1.8, "do": "kneel", "dur": 1}, {"t": 3.2, "do": "bow"}])], camera=cam(0.5, 0.55, 0.06))
f.shot(16, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 24}],
       cast=[BALI(0.62, [{"t": 0.3, "do": "bow"}], facing="left"), VAM(0.35, [{"t": 1.2, "do": "bless"}])], transition="dissolve", sfx=[{"t": 1.2, "kind": "bell"}], camera=cam(0.5))
f.shot(17, sky="patal", set=[{"piece": "patal"}], cast=[c("vishnu_g", "vishnu", 0.35, "right", None, [{"t": 0.4, "do": "raise_arm"}], scale=0.95), BALI(0.7, [{"t": 1.8, "do": "pranam"}, {"t": 4.4, "do": "bow"}])],
       transition="dissolve", camera=cam(0.5))
f.shot(18, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "clouds", "count": 3}, {"piece": "flowers", "count": 20}],
       cast=[BALI(0.5, [{"t": 0.4, "do": "pranam"}, {"t": 2.0, "do": "bow"}], facing="right")], camera=cam(0.5, 0.5, 0.05))
f.shot(19, sky="kshir", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "clouds", "count": 3}],
       cast=[c("vishnu", "vishnu", 0.5, "right", {"pose": "darshan"}, [{"t": 0.4, "do": "bless"}], scale=0.95)], transition="dissolve", camera=cam(0.5, 0.42))
f.shot(20, sky="kshir", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 26}],
       cast=[c("vishnu", "vishnu", 0.5, "right", {"pose": "darshan"}, None, scale=0.95)], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.42, 0.04))
f.save("Vaman Avatar")
