import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
BOX = [{"piece": "katha_box", "at": 0.5, "name": "दामोदर"}] if not WIDE else [{"piece": "hut", "x": 0.82}, {"piece": "hills"}, {"piece": "sunrise", "x": 0.25, "y": 0.42}]
HOME = [{"piece": "hut", "x": 0.85}, {"piece": "lamp", "x": 0.12}, {"piece": "hills"}]
YARD = [{"piece": "banyan", "x": 0.42}, {"piece": "banyan", "x": 0.62}, {"piece": "hills"}, {"piece": "flowers", "count": 10}]
KAN = lambda x=0.55, acts=None, facing="left", **kw: c("kanha", "krishna", x, facing, {"held": "none"}, acts, **{"scale": 0.7, **kw})
YASH = lambda x=0.35, acts=None, facing="right", opts=None, **kw: c("yashoda", "woman", x, facing, {"color": "oxblood", **(opts or {})}, acts, **kw)
MONKEY = lambda i, x, acts=None: c(i, "vanara", x, "left", None, acts, scale=0.5)
DEVA = lambda i, x, acts=None, facing="right": c(i, "king", x, facing, {"held": "none", "color": "cream"}, acts, scale=0.9)

f.thumb("दामोदर लीला")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "दामोदर लीला"}, cast=[KAN(0.45, [{"t": 1.0, "do": "raise_arm"}], "right")], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="dawn", set=HOME, cast=[YASH(0.4, [{"t": 0.4, "do": "pound"}, {"t": 2.0, "do": "pound"}], opts={"pose": "sit"})], transition="dissolve", camera=cam(0.45))
f.shot(3, sky="dawn", set=HOME, cast=[YASH(0.4, None, opts={"pose": "sit"}), KAN(0.75, [{"t": 0.3, "do": "walk", "to": 0.5, "dur": 1.6}, {"t": 2.2, "do": "kneel", "dur": 1}])], camera=cam(0.45))
f.shot(4, sky="dawn", set=HOME + [{"piece": "smoke"}], cast=[YASH(0.4, [{"t": 0.4, "do": "startle"}, {"t": 1.2, "do": "walk", "to": 0.85, "dur": 1.6}]), KAN(0.25, None, "right")],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(5, sky="day", set=HOME, cast=[KAN(0.45, [{"t": 0.4, "do": "turn"}, {"t": 1.4, "do": "throw"}])], sfx=[{"t": 1.8, "kind": "thud"}], camera=cam(0.45, 0.55, 0.06))
f.shot(6, sky="day", set=HOME + [{"piece": "flowers", "count": 8}], cast=[KAN(0.4, [{"t": 0.4, "do": "offer"}, {"t": 2.2, "do": "offer"}], "right"), MONKEY("m1", 0.62, [{"t": 1.0, "do": "raise_arm"}]),
       MONKEY("m2", 0.76, [{"t": 1.6, "do": "bow"}])], camera=cam(0.5))
f.shot(7, sky="day", set=HOME, cast=[YASH(0.85, [{"t": 0.3, "do": "walk", "to": 0.55, "dur": 2}], "left", opts={"held": "staff"}), KAN(0.35, [{"t": 0.6, "do": "startle"}, {"t": 1.2, "do": "walk", "to": -0.2, "dur": 1.6}])],
       camera=cam(0.45))
f.shot(8, sky="day", set=YARD, cast=[KAN(0.3, [{"t": 0.4, "do": "turn"}]), YASH(0.55, [{"t": 0.2, "do": "walk", "to": 0.42, "dur": 1.2}, {"t": 1.8, "do": "offer"}], "left")],
       camera=cam(0.4, 0.5, 0.06))
f.shot(9, sky="day", set=HOME, cast=[KAN(0.42, [{"t": 1.6, "do": "nod"}], "right"), YASH(0.6, [{"t": 0.4, "do": "point", "dur": 1.2}, {"t": 2.0, "do": "kneel", "dur": 1}], "left")], camera=cam(0.5))
f.shot(10, sky="day", set=HOME, cast=[KAN(0.42, None, "right"), YASH(0.6, [{"t": 0.4, "do": "offer"}, {"t": 2.0, "do": "startle"}], "left")], camera=cam(0.5, 0.55, 0.05))
f.shot(11, sky="day", set=HOME, cast=[KAN(0.42, [{"t": 1.8, "do": "raise_arm"}], "right"), YASH(0.6, [{"t": 0.4, "do": "offer"}, {"t": 1.6, "do": "startle"}], "left")], camera=cam(0.55))
f.shot(12, sky="sunset", set=HOME, cast=[YASH(0.55, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 2.0, "do": "close_eyes", "dur": 1}], "left"), KAN(0.35, None, "right")], camera=cam(0.5, 0.55, 0.05))
f.shot(13, sky="sunset", set=HOME + [{"piece": "flowers", "count": 20}], cast=[KAN(0.4, [{"t": 0.4, "do": "turn"}, {"t": 1.4, "do": "bless"}], "right"), YASH(0.6, [{"t": 2.6, "do": "raise_arm"}], "left")],
       transition="slit", sfx=[{"t": 1.4, "kind": "bell"}], camera=cam(0.45, 0.45, 0.06), thumb=True)
f.shot(14, sky="sunset", set=HOME + [{"piece": "flowers", "count": 24}], cast=[KAN(0.5, [{"t": 0.4, "do": "raise_arm"}], "right")], camera=cam(0.5, 0.5, 0.05, "rise"))
f.shot(15, sky="day", set=YARD, cast=[KAN(0.2, [{"t": 0.3, "do": "walk", "to": 0.52, "dur": 2.6}], "right")], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(16, sky="storm", set=[{"piece": "hills"}, {"piece": "lightning"}, {"piece": "dust"}], cast=[DEVA("nala", 0.4, [{"t": 0.6, "do": "enter_rise"}]), DEVA("mani", 0.62, [{"t": 0.9, "do": "enter_rise"}], "left"),
       KAN(0.18, None, "right")], sfx=[{"t": 0.3, "kind": "thunder"}], camera=cam(0.5))
f.shot(17, sky="day", set=[{"piece": "hills"}, {"piece": "clouds", "count": 3}], cast=[DEVA("nala", 0.4, [{"t": 0.4, "do": "pranam"}]), DEVA("mani", 0.62, [{"t": 1.2, "do": "bow"}], "left")], camera=cam(0.5))
f.shot(18, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "clouds", "count": 3}], cast=[KAN(0.25, [{"t": 1.6, "do": "bless"}], "right"), DEVA("nala", 0.55, [{"t": 0.4, "do": "pranam"}], "left"),
       DEVA("mani", 0.72, [{"t": 2.2, "do": "exit_fade"}], "left")], camera=cam(0.5))
f.shot(19, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 22}, {"piece": "hills"}],
       cast=[c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, [{"t": 0.3, "do": "enter_fade"}], scale=0.9)], transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.42))
f.shot(20, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 26}, {"piece": "hills"}],
       cast=[c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, [{"t": 0.6, "do": "bless"}], scale=0.9), YASH(0.8, [{"t": 1.0, "do": "pranam"}, {"t": 4.4, "do": "bow"}], "left")], camera=cam(0.5, 0.45, 0.04))
f.shot(21, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 30}, {"piece": "hills"}],
       cast=[c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, None, scale=0.9), YASH(0.8, [{"t": 0.4, "do": "bow"}], "left")], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Damodar Leela")
