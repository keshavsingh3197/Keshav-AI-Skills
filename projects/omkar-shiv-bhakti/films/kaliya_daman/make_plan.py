import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
K = 1.3 if WIDE else 1.0
BOX = [{"piece": "katha_box", "at": 0.5, "name": "कालिय दमन"}] if not WIDE else [{"piece": "river"}, {"piece": "reeds"}, {"piece": "banyan", "x": 0.12}]
YAM = [{"piece": "river"}, {"piece": "reeds"}, {"piece": "banyan", "x": 0.1}]
KAN = lambda x=0.5, acts=None, facing="right", **kw: c("kanha", "krishna", x, facing, {"held": "none"}, acts, **{"scale": 0.78, **kw})
NAG = lambda x=0.6, acts=None, **kw: c("kaliya", "sheshnag5", x, "left", None, acts, **{"y": 0.82, "scale": 0.9 * K, **kw})
GOPA = lambda i, x, acts=None, facing="right", **kw: c(i, "child", x, facing, {"costume": "dhoti", "headwear": "turban", "held": "staff", "color": "ochre"}, acts, **kw)
YASH = lambda x=0.25, acts=None: c("yashoda", "yashoda", x, "right", None, acts)
NAGPATNI = lambda i, x, acts=None: c(i, "queen", x, "left", {"color": "teal", "held": "none"}, acts, scale=0.85)

f.thumb("कालिय दमन")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "कालिय दमन"}, cast=[NAG(0.35, None, y=0.84), KAN(0.45, [{"t": 0.8, "do": "raise_arm"}], y=0.35)], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="storm", set=YAM + [{"piece": "smoke"}], cast=[NAG(0.55, [{"t": 0.8, "do": "rear"}])], transition="dissolve", camera=cam(0.55, 0.6, 0.06))
f.shot(3, sky="storm", set=YAM + [{"piece": "smoke"}, {"piece": "birds", "count": 3}], cast=[NAG(0.62, [{"t": 1.4, "do": "rear"}])], camera=cam(0.55, 0.45))
f.shot(4, sky="day", set=YAM, cast=[GOPA("g1", 0.3, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 1.8, "do": "fall"}]), GOPA("g2", 0.48, [{"t": 1.0, "do": "fall"}]),
       c("gau1", "cow", 0.76, "left", {"coat": "white"}, None, scale=0.6)], camera=cam(0.45))
f.shot(5, sky="day", set=YAM + [{"piece": "flowers", "count": 10}], cast=[GOPA("g1", 0.28, [{"t": 1.6, "do": "sit_up"}]),
       KAN(0.62, [{"t": 0.4, "do": "bless"}], "left")], camera=cam(0.5))
f.shot(6, sky="day", set=YAM + [{"piece": "trees"}], cast=[KAN(0.4, [{"t": 0.4, "do": "raise_arm"}, {"t": 1.6, "do": "fly", "to": 0.62, "y": 0.86, "dur": 1.4}], y=0.42)],
       sfx=[{"t": 2.9, "kind": "swish"}], camera=cam(0.5))
f.shot(7, sky="storm", set=YAM + [{"piece": "smoke"}], cast=[NAG(0.5, [{"t": 0.4, "do": "rear"}]), KAN(0.5, [{"t": 1.0, "do": "startle"}], y=0.72)], camera=cam(0.5, 0.6, 0.06))
f.shot(8, sky="dusk", set=YAM, cast=[YASH(0.3, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.0, "do": "kneel", "dur": 1}]), GOPA("g2", 0.55, [{"t": 1.0, "do": "startle"}]),
       c("nand", "villager", 0.72, "left", {"costume": "robe", "headwear": "turban", "beard": "full", "color": "cream", "held": "staff"}, [{"t": 1.6, "do": "point", "dur": 1.2}])], camera=cam(0.45))
f.shot(9, sky="storm", set=YAM, cast=[NAG(0.5), KAN(0.5, [{"t": 0.4, "do": "raise_arm"}, {"t": 1.4, "do": "fly", "to": 0.6, "y": 0.35, "dur": 1.6}], y=0.72)], camera=cam(0.5, 0.55))
f.shot(10, sky="dawn", set=YAM + [{"piece": "sunrise", "x": 0.5, "y": 0.35}], cast=[NAG(0.5, [{"t": 0.6, "do": "rear"}]), KAN(0.6, [{"t": 0.4, "do": "raise_arm"}, {"t": 1.8, "do": "turn"}, {"t": 2.6, "do": "raise_arm"}], y=0.35)],
       transition="slit", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.06), thumb=True)
f.shot(11, sky="dawn", set=YAM + [{"piece": "sunrise", "x": 0.5, "y": 0.35}], cast=[NAG(0.5, [{"t": 0.4, "do": "rear"}, {"t": 2.4, "do": "rear"}]),
       KAN(0.6, [{"t": 0.6, "do": "pound"}, {"t": 2.6, "do": "pound"}], y=0.35)], camera=cam(0.5, 0.45))
f.shot(12, sky="dawn", set=YAM + [{"piece": "flowers", "count": 40}, {"piece": "clouds", "count": 3}], cast=[NAG(0.5), KAN(0.6, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.0, "do": "bless"}], y=0.35)],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.42, 0.04, "rise"))
f.shot(13, sky="day", set=YAM, cast=[NAG(0.5, [{"t": 0.6, "do": "bow"}]), KAN(0.6, None, y=0.35)], camera=cam(0.5, 0.55))
f.shot(14, sky="day", set=YAM, cast=[NAGPATNI("np1", 0.7, [{"t": 0.3, "do": "enter_fade"}, {"t": 1.4, "do": "pranam"}]), NAGPATNI("np2", 0.84, [{"t": 0.5, "do": "enter_fade"}, {"t": 1.8, "do": "kneel", "dur": 1}]),
       KAN(0.32, None, "right")], camera=cam(0.55))
f.shot(15, sky="day", set=YAM, cast=[NAGPATNI("np1", 0.66, [{"t": 0.4, "do": "bow"}, {"t": 2.0, "do": "pranam"}]), KAN(0.32, [{"t": 2.6, "do": "nod"}], "right")], camera=cam(0.5))
f.shot(16, sky="dawn", set=YAM + [{"piece": "sunrise", "x": 0.3, "y": 0.42}], cast=[KAN(0.32, [{"t": 0.4, "do": "bless"}], "right"), NAG(0.66, [{"t": 1.6, "do": "bow"}])], transition="dissolve", camera=cam(0.5))
f.shot(17, sky="dawn", set=YAM, cast=[KAN(0.32, [{"t": 0.4, "do": "point", "dur": 1.6}], "right"), NAG(0.66, [{"t": 2.2, "do": "exit_fade"}])], camera=cam(0.5))
f.shot(18, sky="sea", set=[{"piece": "river"}, {"piece": "birds", "count": 3}], cast=[NAG(0.5, [{"t": 0.4, "do": "rear"}, {"t": 2.6, "do": "bow"}])], camera=cam(0.5, 0.55, 0.05))
f.shot(19, sky="sunrise", set=YAM + [{"piece": "sunrise", "x": 0.72, "y": 0.4}, {"piece": "birds", "count": 4}],
       cast=[GOPA("g1", 0.3, [{"t": 0.4, "do": "raise_arm"}]), GOPA("g2", 0.42, [{"t": 0.8, "do": "raise_arm"}]), YASH(0.58, [{"t": 1.4, "do": "pranam"}])], transition="dissolve", camera=cam(0.45))
f.shot(20, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 20}, {"piece": "hills"}],
       cast=[c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, [{"t": 0.3, "do": "enter_fade"}], scale=0.9)], transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.42))
f.shot(21, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 24}, {"piece": "hills"}],
       cast=[c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, [{"t": 0.6, "do": "bless"}], scale=0.9)], camera=cam(0.5, 0.42, 0.04))
f.shot(22, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 28}, {"piece": "hills"}],
       cast=[c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, None, scale=0.9), GOPA("g1", 0.2, [{"t": 0.4, "do": "pranam"}]), YASH(0.8, [{"t": 0.6, "do": "pranam"}])],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.save("Kaliya Daman")
