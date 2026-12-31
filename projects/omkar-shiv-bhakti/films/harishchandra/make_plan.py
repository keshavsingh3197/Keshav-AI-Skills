import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "हरिश्चंद्र"}] if not WIDE else [{"piece": "palace", "x": 0.2}, {"piece": "hills"}, {"piece": "sunrise", "x": 0.55, "y": 0.4}]
COURT = [{"piece": "ram_court", "name": "अयोध्या"}]
KASHI = [{"piece": "river", "y": 0.6}, {"piece": "city_gate", "x": 0.84}, {"piece": "hills"}]
SHMASHAN = [{"piece": "hills"}, {"piece": "fire", "x": 0.6}, {"piece": "smoke"}, {"piece": "ground_mist"}, {"piece": "torch", "x": 0.92}]
LIGHT = [{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "hills"}, {"piece": "flowers", "count": 20}]
# Harishchandra: the king, then (from line 7) the same man in plain dress
HARI = lambda x=0.4, acts=None, facing="right", **kw: c("harish", "king", x, facing, {"color": "indigo", "held": "none"}, acts, **kw)
HARIP = lambda x=0.4, acts=None, facing="right", **kw: c("harish_plain", "man", x, facing, {"costume": "dhoti", "color": "brown", "headwear": "none", "beard": "short", "held": "staff"}, acts, **kw)
VISH = lambda x=0.3, acts=None, facing="right", **kw: c("vishvamitra", "sage", x, facing, {"color": "ochre", "held": "staff"}, acts, **kw)
RANI = lambda x=0.6, acts=None, facing="left", **kw: c("shaibya", "queen", x, facing, {"color": "teal", "held": "none"}, acts, **kw)
RANIP = lambda x=0.6, acts=None, facing="left", **kw: c("shaibya_plain", "woman", x, facing, {"color": "cream", "headwear": "veil", "held": "none"}, acts, **kw)
ROHIT = lambda x=0.5, acts=None, facing="right", **kw: c("rohit", "boy", x, facing, {"color": "ochre", "held": "none"}, acts, **kw)
ROHIT_LIE = lambda x=0.5, acts=None, **kw: c("rohit", "boy", x, "right", {"color": "ochre", "held": "none", "pose": "lie"}, acts, **kw)
DOM = lambda x=0.72, acts=None, facing="left", **kw: c("keeper", "man", x, facing, {"costume": "dhoti", "color": "black", "beard": "full", "headwear": "turban", "held": "none"}, acts, **kw)

f.thumb("सत्यवादी हरिश्चंद्र")
f.shot(1, sky="dawn", set=BOX, title={"hindi": "सत्यवादी हरिश्चंद्र"}, cast=[HARI(0.42, [a(0.4, "offer"), a(3.2, "raise_arm")])], camera=cam(0.42, 0.5, 0.04))
f.shot(2, sky="ayodhya", set=[{"piece": "palace_gate", "name": "अयोध्या"}], cast=[HARI(0.27, [a(0.4, "raise_arm"), a(4.2, "bless")]),
       c("praja", "villager", 0.79, "left", None, [a(1.4, "pranam"), a(3.0, "bow")])], transition="glide", camera=cam(0.4, 0.55, 0.05))
f.shot(3, sky="court", set=COURT, cast=[HARI(0.8, [a(2.6, "bow")], "left"), VISH(-0.1, [a(0.3, "walk", to=0.3, dur=2.2), a(4.4, "raise_arm")])], transition="glide", camera=cam(0.4, 0.55, 0.05))
f.shot(4, sky="court", set=COURT, cast=[HARI(0.8, [a(0.4, "offer"), a(2.6, "bow")], "left"), VISH(0.3, [a(1.6, "nod")])], transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.75, 0.55, 0.05))
f.shot(5, sky="court", set=COURT, cast=[VISH(0.3, [a(0.4, "raise_arm"), a(2.6, "offer")]), HARI(0.8, [a(3.4, "pranam")], "left")], transition="dissolve", camera=cam(0.3, 0.55, 0.05))
f.shot(6, sky="dusk", set=[{"piece": "hills"}, {"piece": "ground_mist"}], cast=[HARI(0.62, [a(0.4, "walk", to=0.45, dur=2.4), a(3.0, "close_eyes", dur=1.2)], "left")],
       sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.5, 0.5, 0.05, "push"))
f.shot(7, sky="day", set=KASHI, cast=[ROHIT(-0.05, [a(0.5, "walk", to=0.38, dur=3.4)]), RANIP(-0.15, [a(0.4, "walk", to=0.24, dur=3.4)], "right"),
       HARIP(0.05, [a(0.3, "walk", to=0.55, dur=3.4), a(4.2, "raise_arm")])], sfx=[{"t": 0.3, "kind": "tabla"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(8, sky="day", set=[{"piece": "hut", "x": 0.86}, {"piece": "hills"}, {"piece": "trees"}],
       cast=[RANIP(0.1, [a(0.4, "walk", to=0.36, dur=2.2), a(3.0, "bow")], "right"), ROHIT(0.0, [a(0.6, "walk", to=0.2, dur=2.2), a(4.6, "bow")]),
             c("brahman", "sage", 0.66, "left", {"color": "cream", "beard": "short", "held": "none"}, [a(3.8, "point", dur=1.2)])], camera=cam(0.45))
f.shot(9, sky="dusk", set=SHMASHAN, cast=[HARIP(0.3, [a(0.4, "walk", to=0.36, dur=1.2), a(2.0, "bow")]), DOM(0.78, [a(3.2, "offer"), a(4.6, "nod")])], camera=cam(0.5))
f.shot(10, sky="night", set=SHMASHAN + [{"piece": "stars"}], cast=[HARIP(0.15, [a(0.4, "walk", to=0.36, dur=2.6), a(4.2, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.0}], camera=cam(0.4, 0.5, 0.04, "push"))
f.shot(11, sky="day", set=[{"piece": "hut", "x": 0.86}, {"piece": "trees"}, {"piece": "flowers", "count": 10}],
       cast=[ROHIT(0.38, [a(0.4, "walk", to=0.42, dur=0.8), a(1.8, "startle")]), c("nag", "snake", 0.62, "left", None, [a(0.6, "enter_fade"), a(3.4, "exit_fade")], scale=1.0)],
       sfx=[{"t": 1.8, "kind": "conch_dark"}], camera=cam(0.5))
f.shot(12, sky="night", set=SHMASHAN, cast=[ROHIT_LIE(0.4), RANIP(-0.1, [a(0.4, "walk", to=0.22, dur=2.4), a(3.6, "bow")], "right")],
       sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.35, 0.55, 0.05))
f.shot(13, sky="night", set=SHMASHAN, cast=[ROHIT_LIE(0.4), RANIP(0.22, [a(1.6, "pranam")], "right"), HARIP(0.8, [a(0.4, "startle"), a(3.4, "raise_arm"), a(5.6, "close_eyes", dur=1)], "left")],
       camera=cam(0.6, 0.5, 0.04))
f.shot(14, sky="night", set=SHMASHAN, cast=[ROHIT_LIE(0.4), RANIP(0.22, [a(0.4, "bow"), a(3.4, "raise_arm")], "right"), HARIP(0.8, None, "left")],
       camera=cam(0.25, 0.5, 0.06, "push"))
f.shot(15, upto="तभी", sky="night", set=SHMASHAN, cast=[ROHIT_LIE(0.4), RANIP(0.22, [a(0.3, "offer")], "right"), HARIP(0.8, None, "left")], camera=cam(0.4, 0.5, 0.04))
f.shot(15, sky="sunrise", set=LIGHT, cast=[ROHIT_LIE(0.4), RANIP(0.22, [a(1.0, "raise_arm")], "right"), HARIP(0.8, [a(0.6, "startle"), a(3.0, "pranam")], "left")],
       transition="slit", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(16, sky="sunrise", set=LIGHT + [{"piece": "suns"}], cast=[VISH(0.5, [a(0.4, "enter_fade"), a(2.6, "bless")], "left"), RANIP(0.2, [a(1.4, "bow")], "right"),
       HARIP(0.8, [a(1.6, "bow")], "left")], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04))
f.shot(17, sky="sunrise", set=LIGHT, cast=[VISH(0.4, [a(0.4, "bless"), a(2.4, "speak", dur=2), a(4.6, "raise_arm")]), HARIP(0.76, [a(1.6, "pranam"), a(5.6, "bow")], "left")],
       camera=cam(0.5))
f.shot(18, sky="sunrise", set=LIGHT, cast=[ROHIT_LIE(0.45, [a(0.5, "sit_up", dur=1.2), a(2.2, "stand", dur=1)]),
       RANIP(0.2, [a(1.6, "raise_arm")], "right"), HARIP(0.78, [a(2.6, "raise_arm")], "left")], sfx=[{"t": 0.5, "kind": "bell"}], camera=cam(0.45, 0.55, 0.05))
f.shot(19, sky="sunrise", set=[{"piece": "palace", "x": 0.84}, {"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "hills"}, {"piece": "flowers", "count": 26}],
       cast=[HARI(0.3, [a(0.4, "raise_arm"), a(3.0, "bless")]), ROHIT(0.47, [a(1.6, "bow")], "left"), RANI(0.62, [a(1.0, "pranam")])], transition="dissolve", camera=cam(0.45, 0.5, 0.04))
f.shot(20, sky="kshir", set=[{"piece": "stars"}, {"piece": "flowers", "count": 24}], cast=[c("narayan", "vishnu", 0.5, "right", {"pose": "darshan"}, [a(0.4, "enter_fade"), a(2.4, "bless")], scale=0.9)],
       sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.42, 0.04))
f.save("Satyavadi Harishchandra")
