import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "दधीचि"}] if not WIDE else [{"piece": "hills"}, {"piece": "hut", "x": 0.62}, {"piece": "sunrise", "x": 0.82, "y": 0.6}, {"piece": "flowers", "count": 10}]
ASH = [{"piece": "hills"}, {"piece": "banyan", "x": 0.06}, {"piece": "hut", "x": 0.9}, {"piece": "fire", "x": 0.55, "scale": 2}]
DARK = [{"piece": "hills"}, {"piece": "clouds", "count": 3, "dark": True}, {"piece": "smoke", "x": 0.6}]
VAIK = [{"piece": "clouds", "count": 4}, {"piece": "sunrise", "x": 0.55, "y": 0.4}, {"piece": "flowers", "count": 16}]
LIGHT = [{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "clouds", "count": 3}, {"piece": "flowers", "count": 24}]
RISHI = lambda x=0.7, acts=None, facing="left", pose=None, **kw: c("dadhichi", "sage", x, facing, {"color": "saffron", "held": "none" if pose == "sitg" else "staff", **({"pose": pose} if pose else {})}, acts, **kw)
VRITRA = lambda x=0.65, acts=None, facing="left", **kw: c("vritra", "rakshasa", x, facing, {"color": "oxblood", "held": "none"}, acts, **{"scale": 1.08, **kw})
INDRA = lambda x=0.3, acts=None, facing="right", held="none", **kw: c("indra", "indra", x, facing, {"held": held}, acts, **{"rides": None, **kw})
DEVA = lambda id_, x, acts=None, facing="right", held="none", **kw: c(id_, "soldier", x, facing, {"side": "armoured", "held": held}, acts, **{"scale": 0.9, **kw})
VISH = lambda x=0.65, acts=None, facing="left", **kw: c("vishnu", "vishnu", x, facing, {"pose": "darshan"}, acts, **kw)
VKARMA = lambda x=0.35, acts=None, facing="right", held="none", **kw: c("vishvakarma", "old_man", x, facing, {"color": "ochre", "held": held}, acts, **kw)
AIRAVAT = dict(rides="airavata")

f.thumb("महर्षि दधीचि")
f.shot(1, sky="dawn", set=BOX, title={"hindi": "महर्षि दधीचि"},
       cast=[RISHI(0.2, [a(0.4, "bless"), a(4.2, "raise_arm")], "right"), INDRA(0.44, [a(1.8, "bow")], "left")], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.35, 0.5, 0.04))
f.shot(2, sky="storm", set=DARK + [{"piece": "lightning", "at": [2.0]}], cast=[VRITRA(0.55, [a(0.4, "raise_arm"), a(4.2, "pound")], "left", layer=1)],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch_dark"}, {"t": 2.0, "kind": "thunder"}], camera=cam(0.5, 0.45, 0.05))
f.shot(3, sky="battle", set=DARK, cast=[DEVA("deva1", 0.12, [a(0.4, "throw"), a(4.2, "startle")], held="spear"), DEVA("deva2", 0.28, [a(1.2, "throw"), a(4.4, "startle")], held="spear"),
       VRITRA(0.72, [a(2.4, "raise_arm")])], sfx=[{"t": 0.4, "kind": "swish"}, {"t": 1.2, "kind": "swish"}], camera=cam(0.5))
f.shot(4, sky="vaikuntha", set=VAIK, cast=[INDRA(0.16, [a(1.8, "bow")]), DEVA("deva1", 0.32, [a(2.4, "bow")]), VISH(0.66, [a(0.4, "enter_fade")])],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5))
f.shot(5, sky="vaikuntha", set=VAIK, cast=[INDRA(0.2, [a(6.0, "bow")]), VISH(0.62, [a(0.4, "bless"), a(2.4, "point", dur=1.4), a(4.2, "bless")])],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.55, 0.45, 0.05))
f.shot(6, sky="day", set=ASH, cast=[INDRA(-0.1, [a(0.4, "walk", to=0.18, dur=2.6)]), DEVA("deva1", -0.25, [a(0.6, "walk", to=0.34, dur=2.8)]),
       RISHI(0.74, [a(4.0, "bless")], pose="sitg")], transition="glide", camera=cam(0.5))
f.shot(7, sky="day", set=ASH, cast=[INDRA(0.18, [a(0.4, "bow"), a(3.0, "offer")]), DEVA("deva1", 0.34, [a(1.0, "bow")]), RISHI(0.74, None, pose="sitg")], camera=cam(0.45))
# 8 to hear dharma from them, the rishi says, laughing, everyone loves his own body
f.shot(8, sky="day", set=ASH, cast=[INDRA(0.18, [a(3.4, "nod")]), DEVA("deva1", 0.34), RISHI(0.74, [a(0.4, "nod"), a(1.4, "speak", dur=2), a(4.4, "raise_arm")], pose="sitg")], camera=cam(0.6, 0.45, 0.05))
f.shot(9, sky="day", set=ASH, cast=[INDRA(0.18, [a(0.4, "raise_arm"), a(2.4, "offer"), a(4.6, "bow")]), DEVA("deva1", 0.34, [a(1.4, "bow")]), RISHI(0.74, [a(3.6, "nod")])], camera=cam(0.4, 0.45, 0.05))
f.shot(10, sky="day", set=ASH, cast=[INDRA(0.18), DEVA("deva1", 0.34), RISHI(0.74, [a(0.4, "bless"), a(3.8, "raise_arm")])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.65, 0.45, 0.05))
f.shot(11, sky="day", set=ASH, cast=[INDRA(0.18, [a(3.0, "bow")]), DEVA("deva1", 0.34), RISHI(0.74, [a(0.4, "raise_arm"), a(5.0, "bless")])], camera=cam(0.6, 0.45, 0.04))
f.shot(12, sky="sunset", set=[{"piece": "hills"}, {"piece": "banyan", "x": 0.06}, {"piece": "hut", "x": 0.9}, {"piece": "fire", "x": 0.7, "scale": 1.6}, {"piece": "flowers", "count": 12}], cast=[RISHI(0.42, [a(0.4, "bow"), a(2.0, "close_eyes", dur=1.4), a(4.2, "bless")], pose="sitg")],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.5}], camera=cam(0.5, 0.55, 0.05))
f.shot(13, sky="first_light", set=LIGHT, cast=[RISHI(0.55, [a(0.4, "bless"), a(1.6, "exit_fade")], pose="sitg")],
       transition="slit", sfx=[{"t": 1.6, "kind": "bell"}], camera=cam(0.55, 0.5, 0.06), thumb=True)
f.shot(14, sky="ember", set=[{"piece": "hills"}, {"piece": "fire", "x": 0.6, "scale": 2.2}, {"piece": "smoke", "x": 0.62}],
       cast=[VKARMA(0.32, [a(0.4, "pound"), a(2.0, "pound"), a(4.0, "raise_arm")], held="vajra")], transition="dissolve",
       sfx=[{"t": 0.4, "kind": "clack"}, {"t": 2.0, "kind": "clack"}], camera=cam(0.45))
f.shot(15, sky="day", set=[{"piece": "clouds", "count": 4}, {"piece": "hills"}, {"piece": "banner", "x": 0.9}],
       cast=[INDRA(0.1, [a(0.4, "walk", to=0.45, dur=3.6), a(4.4, "raise_arm")], held="vajra", **AIRAVAT, scale=0.85)],
       sfx=[{"t": 0.4, "kind": "elephant_trumpet"}, {"t": 3.0, "kind": "war_horn"}], camera=cam(0.4, 0.5, 0.03, "pan_right"))
f.shot(16, sky="battle", set=DARK + [{"piece": "lightning", "at": [3.0]}, {"piece": "shakti_bolt", "t0": 2.2, "t1": 3.0}],
       cast=[INDRA(0.22, [a(0.4, "raise_arm"), a(2.0, "throw")], held="vajra", **AIRAVAT, scale=0.85), VRITRA(0.76, [a(1.0, "raise_arm"), a(3.0, "startle"), a(4.2, "exit_fade")])],
       sfx=[{"t": 2.0, "kind": "swish"}, {"t": 3.0, "kind": "thunder"}], camera=cam(0.5))
f.shot(17, sky="sunrise", set=LIGHT + [{"piece": "flowers", "count": 40}, {"piece": "birds", "count": 3}],
       cast=[INDRA(0.22, [a(0.4, "raise_arm"), a(4.4, "bow")], held="vajra"), DEVA("deva1", 0.4, [a(1.4, "raise_arm")]), DEVA("deva2", 0.72, [a(2.4, "raise_arm")], "left")],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "conch"}, {"t": 1.6, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04))
f.shot(18, sky="sunrise", set=LIGHT, cast=[RISHI(0.5, [a(0.4, "bless"), a(4.2, "raise_arm")])], camera=cam(0.5, 0.45, 0.05))
f.shot(19, sky="vaikuntha", set=VAIK + [{"piece": "flowers", "count": 20}], cast=[RISHI(0.24, [a(1.8, "bow")], "right"), VISH(0.6, [a(0.4, "bless"), a(4.0, "bless")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.04))
f.save("Dadhichi")
