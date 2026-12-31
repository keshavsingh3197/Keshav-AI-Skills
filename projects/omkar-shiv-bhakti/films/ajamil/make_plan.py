import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
BOX = [{"piece": "katha_box", "at": 0.5, "name": "अजामिल"}] if not WIDE else [{"piece": "stars"}, {"piece": "big_moon", "x": 0.8, "y": 0.2}, {"piece": "ground_mist"}]
HOME = [{"piece": "hut", "x": 0.85}, {"piece": "lamp", "x": 0.15}, {"piece": "hills"}]
AJ = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("ajamil", "villager", x, facing, {"costume": "dhoti", "color": "cream", "beard": "short", "held": "none", **(opts or {})}, acts, **kw)
AJ_OLD = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("ajamil_old", "oldman", x, facing, {"costume": "dhoti", "color": "cream", "beard": "full", "beardColor": "white", "held": "staff", **(opts or {})}, acts, **kw)
SON = lambda x=0.6, acts=None, facing="left": c("narayan", "child", x, facing, {"color": "ochre", "canon": False}, acts, scale=0.85)
YD = lambda i, x, acts=None: c(i, "yama", x, "left", None, acts, scale=0.85)
VD = lambda i, x, acts=None: c(i, "vishnu", x, "right", None, acts, scale=0.85)

f.thumb("अजामिल")
f.shot(1, sky="court" if not WIDE else "night", set=BOX, title={"hindi": "अजामिल"}, cast=[YD("yd1", 0.4, [{"t": 0.6, "do": "enter_fade"}, {"t": 2.0, "do": "startle"}])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="day", set=[{"piece": "palace", "x": 0.82}, {"piece": "hills"}, {"piece": "flowers", "count": 10}], cast=[AJ(-0.1, [{"t": 0.2, "do": "walk", "to": 0.4, "dur": 2.4}, {"t": 3.0, "do": "pranam"}])], transition="dissolve", camera=cam(0.45))
f.shot(3, sky="dusk", set=[{"piece": "hills"}, {"piece": "lamp", "x": 0.85}], cast=[AJ(0.35, [{"t": 0.4, "do": "nod"}, {"t": 1.6, "do": "walk", "to": 0.62, "dur": 2}]),
       c("bad1", "man", 0.85, "left", {"color": "black", "held": "none"}, [{"t": 0.6, "do": "raise_arm"}])], camera=cam(0.5))
f.shot(4, sky="night", set=[{"piece": "stars"}, {"piece": "hut", "x": 0.2}], cast=[AJ(0.55, [{"t": 0.4, "do": "startle"}, {"t": 1.6, "do": "walk", "to": 0.82, "dur": 2}])], camera=cam(0.55))
f.shot(5, sky="day", set=HOME, cast=[AJ(0.38, [{"t": 0.6, "do": "bless"}]), SON(0.6, [{"t": 1.4, "do": "raise_arm"}])], camera=cam(0.5))
f.shot(6, sky="day", set=HOME + [{"piece": "flowers", "count": 12}], cast=[AJ(0.38, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 2.0, "do": "offer"}]), SON(0.58)], camera=cam(0.48))
f.shot(7, sky="night", set=[{"piece": "stars"}, {"piece": "ground_mist"}], cast=[AJ_OLD(0.28, None, opts={"pose": "lie"}),
       YD("yd1", 1.1, [{"t": 0.3, "do": "walk", "to": 0.58, "dur": 2.2}]), YD("yd2", 1.25, [{"t": 0.5, "do": "walk", "to": 0.72, "dur": 2.2}]), YD("yd3", 1.4, [{"t": 0.7, "do": "walk", "to": 0.86, "dur": 2.2}])],
       transition="dissolve", camera=cam(0.55))
f.shot(8, sky="night", set=[{"piece": "stars"}, {"piece": "ground_mist"}], cast=[AJ_OLD(0.3, [{"t": 0.3, "do": "sit_up"}, {"t": 1.2, "do": "raise_arm"}], opts={"pose": "lie"}),
       YD("yd1", 0.58, [{"t": 1.6, "do": "startle"}])], sfx=[{"t": 1.2, "kind": "bell"}], camera=cam(0.4, 0.55, 0.06))
f.shot(9, sky="night", set=[{"piece": "stars"}, {"piece": "hut", "x": 0.85}], cast=[SON(0.65, [{"t": 0.6, "do": "turn"}]), AJ_OLD(0.3, [{"t": 1.4, "do": "raise_arm"}], opts={"pose": "sit"})], camera=cam(0.5))
f.shot(10, sky="kshir", set=[{"piece": "sunrise", "x": 0.3, "y": 0.4}, {"piece": "clouds", "count": 3}],
       cast=[VD("vd1", 0.14, [{"t": 0.3, "do": "enter_fade"}]), VD("vd2", 0.4, [{"t": 0.6, "do": "enter_fade"}]), YD("yd1", 0.75, [{"t": 1.6, "do": "startle"}])],
       transition="slit", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.45, 0.45, 0.06), thumb=True)
f.shot(11, sky="kshir", set=[{"piece": "clouds", "count": 3}], cast=[VD("vd1", 0.28, [{"t": 0.4, "do": "raise_arm"}]), YD("yd1", 0.68, [{"t": 1.2, "do": "startle"}]), YD("yd2", 0.84, [{"t": 1.4, "do": "startle"}])], camera=cam(0.5))
f.shot(12, sky="night", set=[{"piece": "stars"}], cast=[YD("yd1", 0.68, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.0, "do": "point", "dur": 1.4}]), VD("vd1", 0.3)], camera=cam(0.6))
f.shot(13, sky="kshir", set=[{"piece": "clouds", "count": 3}], cast=[VD("vd1", 0.3, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.2, "do": "bless"}]), YD("yd1", 0.68)], camera=cam(0.4))
f.shot(14, sky="ember", set=[{"piece": "fire", "x": 0.5}, {"piece": "smoke"}], cast=[VD("vd1", 0.22, [{"t": 0.6, "do": "point", "dur": 1.4}])], camera=cam(0.5, 0.55, 0.06))
f.shot(15, sky="kshir", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 20}], cast=[VD("vd1", 0.32, [{"t": 0.4, "do": "bless"}]), VD("vd2", 0.68, [{"t": 1.0, "do": "raise_arm"}])],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(16, sky="night", set=[{"piece": "stars"}, {"piece": "ground_mist"}], cast=[YD("yd1", 0.6, [{"t": 0.4, "do": "turn"}, {"t": 1.0, "do": "exit_fade"}]), YD("yd2", 0.76, [{"t": 0.6, "do": "exit_fade"}]),
       AJ_OLD(0.28, [{"t": 2.2, "do": "stand"}], opts={"pose": "sit"})], camera=cam(0.45))
f.shot(17, sky="dawn", set=[{"piece": "river"}, {"piece": "sunrise", "x": 0.75, "y": 0.42}, {"piece": "flowers", "count": 12}],
       cast=[AJ_OLD(0.4, [{"t": 0.4, "do": "pranam"}, {"t": 2.2, "do": "bow"}])],
       transition="dissolve", camera=cam(0.45))
f.shot(18, sky="sunrise", set=[{"piece": "clouds", "count": 4}, {"piece": "sunrise", "x": 0.5, "y": 0.35}, {"piece": "pushpak", "x": 0.5, "y": 0.42}],
       cast=[VD("vd1", 0.22, [{"t": 0.4, "do": "bless"}]), AJ_OLD(0.5, [{"t": 0.8, "do": "fly", "to": 0.5, "y": 0.5, "dur": 2.4}])], sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.42, 0.05, "rise"))
f.shot(19, sky="kshir", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "clouds", "count": 3}],
       cast=[c("vishnu", "vishnu", 0.5, "right", {"pose": "darshan"}, [{"t": 0.3, "do": "enter_fade"}], scale=0.95)], transition="dissolve", camera=cam(0.5, 0.42))
f.shot(20, sky="kshir", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 22}],
       cast=[c("vishnu", "vishnu", 0.5, "right", {"pose": "darshan"}, [{"t": 0.8, "do": "bless"}, {"t": 4.6, "do": "raise_arm"}], scale=0.95)], camera=cam(0.5, 0.42, 0.04))
f.shot(21, sky="kshir", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 26}],
       cast=[c("vishnu", "vishnu", 0.5, "right", {"pose": "darshan"}, None, scale=0.95)], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.42, 0.04))
f.save("Ajamil")
