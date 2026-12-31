import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "कृष्ण जन्म"}] if not WIDE else [{"piece": "stars"}, {"piece": "big_moon", "x": 0.2, "y": 0.2}, {"piece": "hills"}]
JAIL = [{"piece": "chains", "x": 0.5}, {"piece": "lamp", "x": 0.15}, {"piece": "stars"}]
VAS = lambda x=0.4, acts=None, facing="right", **kw: c("vasudev", "king", x, facing, {"color": "cream", "held": "none"}, acts, **kw)
DEV = lambda x=0.6, acts=None, facing="left", opts=None, **kw: c("devaki", "queen", x, facing, {"color": "teal", **(opts or {})}, acts, **kw)
KANSA = lambda x=0.7, acts=None, facing="left", **kw: c("kansa", "king", x, facing, {"color": "oxblood"}, acts, **kw)
BABY = lambda x=0.5, acts=None, **kw: c("baby", "krishna", x, "right", {"held": "none"}, acts, **{"scale": 0.45, **kw})
VISH = lambda x=0.5, acts=None, **kw: c("vishnu", "vishnu", x, "right", {"pose": "darshan"}, acts, **{"scale": 0.95, **kw})
MAYA = lambda x=0.5, acts=None, **kw: c("yogamaya", "durga", x, "left", None, acts, **{"scale": 0.85, **kw})
KAN = lambda acts=None: c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, acts, scale=0.9)

f.thumb("कृष्ण जन्म")
f.shot(1, sky="court" if not WIDE else "night", set=BOX, title={"hindi": "कृष्ण जन्म"}, cast=[BABY(0.45, [a(0.6, "enter_fade"), a(2.6, "raise_arm")], scale=0.6)], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="dawn", set=[{"piece": "palace", "x": 0.82}, {"piece": "hills"}, {"piece": "flowers", "count": 14}],
       cast=[VAS(0.15, [a(0.3, "walk", to=0.38, dur=2)]), DEV(0.0, [a(0.4, "walk", to=0.55, dur=2), a(3.0, "pranam")], "right")], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.45))
f.shot(3, sky="day", set=[{"piece": "hills"}, {"piece": "clouds", "count": 3}, {"piece": "lightning", "at": [1.2]}],
       cast=[VAS(0.3), DEV(0.45, None, "right"), KANSA(0.72, [a(1.3, "startle"), a(3.4, "raise_arm")])], sfx=[{"t": 1.2, "kind": "thunder"}], camera=cam(0.5))
f.shot(4, sky="storm", set=[{"piece": "hills"}, {"piece": "lightning", "at": [0.6]}, {"piece": "dust"}], cast=[KANSA(0.55, [a(0.4, "startle"), a(2.0, "point", dur=1.4)])],
       sfx=[{"t": 0.5, "kind": "thunder"}], camera=cam(0.55, 0.5, 0.06, "push"))
# 5 after hearing Narada, Kamsa throws his sister and her husband into prison
f.shot(5, sky="night", set=JAIL, cast=[c("narad", "narad", 0.9, "left", None, [a(0.3, "speak", dur=1.2), a(1.8, "exit_fade")], scale=0.85),
       VAS(0.32, [a(3.0, "bow")]), DEV(0.48, [a(3.4, "close_eyes", dur=1)], "right"), KANSA(0.7, [a(2.0, "point", dur=1.2), a(4.2, "exit_fade")])], camera=cam(0.5))
f.shot(6, sky="night", set=JAIL, cast=[VAS(0.35, [a(0.6, "bow")]), DEV(0.6, [a(1.2, "close_eyes", dur=1.2), a(3.4, "bow")])], sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.5, 0.55, 0.05))
f.shot(7, sky="moonlit", set=[{"piece": "stars"}, {"piece": "palace", "x": 0.85}],
       cast=[MAYA(0.4, [a(0.4, "enter_fade"), a(2.2, "bless")], scale=0.8), c("rohini", "queen", 0.68, "left", {"color": "ochre"}, [a(1.2, "pranam"), a(3.6, "bow")])], camera=cam(0.5))
f.shot(8, sky="night", set=JAIL + [{"piece": "big_moon", "x": 0.78, "y": 0.2}], cast=[VAS(0.35, [a(0.4, "pranam")]), DEV(0.6, [a(1.6, "raise_arm")])], camera=cam(0.5, 0.45, 0.05, "rise"))
f.shot(9, sky="kshir", set=[{"piece": "stars"}, {"piece": "chains", "x": 0.5}, {"piece": "flowers", "count": 20}], cast=[VISH(0.5, [a(0.4, "enter_fade")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.42, 0.05), thumb=True)
f.shot(10, sky="kshir", set=[{"piece": "stars"}, {"piece": "flowers", "count": 22}], cast=[VISH(0.5, [a(0.6, "bless")])], camera=cam(0.5, 0.4, 0.06, "push"))
f.shot(11, sky="kshir", set=[{"piece": "stars"}, {"piece": "flowers", "count": 16}],
       cast=[VAS(0.2, [a(0.4, "pranam"), a(3.4, "bow")]), VISH(0.5, [a(2.0, "bless")], scale=0.85), DEV(0.8, [a(0.8, "pranam")])], camera=cam(0.5))
f.shot(12, sky="night", set=JAIL, cast=[VISH(0.5, [a(0.3, "exit_fade")], scale=0.85), BABY(0.5, [a(1.4, "enter_fade")]), DEV(0.75, [a(2.6, "offer")])], transition="dissolve", camera=cam(0.5, 0.55, 0.05))
f.shot(13, sky="night", set=[{"piece": "palace_door", "x": 0.82}, {"piece": "lamp", "x": 0.12}, {"piece": "stars"}],
       cast=[c("guard", "warrior", 0.62, "left", {"pose": "sit", "eyes": "closed"}, None, scale=0.85), VAS(0.25, [a(0.4, "startle"), a(1.8, "walk", to=0.45, dur=2.2)]),
             BABY(0.23, [a(1.8, "walk", to=0.43, dur=2.2)], y=0.6, scale=0.32)], sfx=[{"t": 0.4, "kind": "rope_creak"}], camera=cam(0.5))
f.shot(14, sky="storm", set=[{"piece": "rain"}, {"piece": "hills"}, {"piece": "lightning", "at": [1.5]}],
       cast=[VAS(0.1, [a(0.3, "walk", to=0.75, dur=4.4)]), BABY(0.08, [a(0.3, "walk", to=0.73, dur=4.4)], y=0.6, scale=0.32)], sfx=[{"t": 0.2, "kind": "rain"}, {"t": 1.5, "kind": "thunder"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(15, sky="storm", set=[{"piece": "rain"}, {"piece": "hills"}],
       cast=[c("shesha", "sheshnag5", 0.37, "left", None, [a(0.4, "enter_fade")], y=0.82, scale=1.35, layer=0), VAS(0.53, [a(3.2, "bow")], scale=0.85), BABY(0.51, None, y=0.63, scale=0.28)],
       sfx=[{"t": 0.2, "kind": "rain"}], camera=cam(0.5))
f.shot(16, sky="moonlit", set=[{"piece": "river"}, {"piece": "big_moon", "x": 0.8, "y": 0.2}, {"piece": "reeds"}],
       cast=[VAS(0.1, [a(0.3, "walk", to=0.85, dur=4.6)]), BABY(0.08, [a(0.3, "walk", to=0.83, dur=4.6)], y=0.6, scale=0.32)], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(17, sky="moonlit", set=[{"piece": "hut", "x": 0.85}, {"piece": "lamp", "x": 0.12}, {"piece": "hills"}],
       cast=[c("yashoda", "yashoda", 0.62, "left", {"pose": "lie"}, None), BABY(0.5, [a(1.4, "enter_fade")], y=0.75, scale=0.32), VAS(0.28, [a(0.4, "offer"), a(3.2, "walk", to=-0.2, dur=2)])],
       camera=cam(0.5, 0.55, 0.05))
f.shot(18, sky="night", set=JAIL, cast=[KANSA(0.38, [a(0.4, "raise_arm")], "right"), MAYA(0.55, [a(1.4, "fly", to=0.6, y=0.35, dur=2.4)], scale=0.6)], sfx=[{"t": 1.4, "kind": "slit_riser"}], camera=cam(0.5, 0.45))
f.shot(19, sky="storm", set=[{"piece": "lightning", "at": [0.8]}, {"piece": "clouds", "count": 3}],
       cast=[MAYA(0.62, [a(0.4, "enter_fade"), a(1.6, "point", dur=1.6)], y=0.7), KANSA(0.28, [a(1.2, "startle"), a(4.2, "exit_fade")], "right")], sfx=[{"t": 0.8, "kind": "thunder"}], camera=cam(0.5))
f.shot(20, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 22}, {"piece": "hills"}], cast=[KAN([a(0.3, "enter_fade")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5, 0.42))
f.shot(21, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 26}, {"piece": "hills"}],
       cast=[VAS(0.18, [a(0.6, "pranam")]), KAN([a(1.2, "bless")]), DEV(0.82, [a(0.9, "pranam"), a(3.6, "bow")])], camera=cam(0.5, 0.45, 0.04))
f.shot(22, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 30}, {"piece": "hills"}],
       cast=[VAS(0.18, [a(0.4, "bow")]), KAN(), DEV(0.82, [a(0.5, "bow")])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Krishna Janm")
