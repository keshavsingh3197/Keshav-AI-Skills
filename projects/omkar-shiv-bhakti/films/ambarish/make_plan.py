import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
AMB = lambda x=0.3, acts=None, facing="right", held="none", pose="stand", **kw: c("ambarish", "king", x, facing, {"color": "cream", "held": held, "pose": pose}, acts, **kw)
DUR = lambda x=0.7, acts=None, facing="left", **kw: c("durvasa", "sage", x, facing, {"color": "ochre", "held": "staff"}, acts, **kw)
VIP = lambda id_, x, acts=None, facing="left": c(id_, "sage", x, facing, {"color": "white", "held": "none"}, acts, scale=0.85)
BRAHMA = lambda x=0.7, acts=None, facing="left", **kw: c("brahma", "brahma", x, facing, None, acts, **kw)
VISHNU = lambda x=0.5, acts=None, pose="darshan", facing="right", **kw: c("vishnu", "vishnu", x, facing, {"pose": pose}, acts, **kw)

f.thumb("अम्बरीष और सुदर्शन")
# --- scene plan (Bhagavata 9.4-9.5) ---
LOK = f.place("tri_lok", "तीनों लोकों में दौड़ता चक्र", sky="dusk", granth="SB 9.4.49-51",
              set=[{"piece": "mountains"}, {"piece": "dust"}, {"piece": "sun", "hang": True, "x": 0.88, "y": 0.34}])
MAHAL = f.place("mahal", "राजा अम्बरीष का महल", sky="bhor", granth="SB 9.4.13-36, 9.5",
                set=[{"piece": "palace", "x": 0.82}, {"piece": "banner", "x": 0.6}, {"piece": "lamp", "x": 0.12}, {"piece": "flowers", "count": 10}])
VRAT = f.place("vrat_kaksh", "महल के भीतर, एकादशी व्रत", sky="chandni", granth="SB 9.4.18-29", set=[{"piece": "rajmahal_inner", "time": "night"}])
YAMUNA = f.place("yamuna", "यमुना तट (कालिंदी)", sky="subah", granth="SB 9.4.37", set=[{"piece": "yamuna_bank", "time": "day"}])
BRAHMALOK = f.place("brahmalok", "ब्रह्मा जी का लोक", sky="lotus", granth="SB 9.4.52-54",
                    set=[{"piece": "lotus_lake"}, {"piece": "clouds", "count": 4}])
KAILASH = f.place("kailash", "कैलाश, महादेव", sky="kailash", granth="SB 9.4.55-59", set=[{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3}])
VAIKUNTH = f.place("vaikuntha", "वैकुण्ठ, भगवान विष्णु के चरण", sky="vaikuntha", granth="SB 9.4.60-71",
                   set=[{"piece": "clouds", "count": 3}, {"piece": "flowers", "count": 16}])

f.shot(1, place=LOK, add=[{"piece": "shakti_bolt", "t0": 2.0, "t1": 3.4}], title={"hindi": "अम्बरीष और सुदर्शन"},
       cast=[DUR(0.82, [a(0.2, "mood", to="fear"), a(0.4, "startle"), a(2.2, "walk", to=0.2, dur=4.0)])], sfx=[{"t": 0.3, "kind": "sitar"}, {"t": 2.0, "kind": "swish"}], camera=cam(0.45, 0.5, 0.04, "pan_left"))
f.shot(2, place=MAHAL, cast=[AMB(0.4, [a(0.4, "bow"), a(2.6, "pranam")])], transition="glide", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.45, 0.5, 0.05))
f.shot(3, place=VRAT, cast=[AMB(0.27, [a(0.4, "bow"), a(2.4, "close_eyes", dur=1.6), a(4.6, "raise_arm")], pose="sitg")],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 7}], camera=cam(0.35, 0.55, 0.05))
f.shot(4, place=VRAT, cast=[AMB(0.27, [a(0.4, "bow"), a(3.6, "raise_arm")], pose="sitg")], camera=cam(0.4, 0.55, 0.04))
f.shot(5, place=MAHAL, add=[{"piece": "sunrise", "x": 0.5, "y": 0.4}], cast=[AMB(0.35, [a(0.4, "raise_arm"), a(2.6, "pranam")]), VIP("vipra", 0.66, [a(1.6, "bless")])],
       transition="dissolve", camera=cam(0.5))
f.shot(6, place=MAHAL, cast=[DUR(1.1, [a(0.3, "walk", to=0.66, dur=2.2)]), AMB(0.3, [a(2.6, "bow")])], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.shot(7, upto="ऋषि", place=MAHAL, cast=[AMB(0.3, [a(0.4, "offer")]), DUR(0.66, [a(1.6, "nod")])], camera=cam(0.45))
f.shot(7, place=YAMUNA, cast=[DUR(-0.1, [a(0.3, "walk", to=0.5, dur=2.6)], "right")], transition="glide", camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(8, place=MAHAL, sky="sunset", transition="glide", cast=[AMB(0.3, [a(0.4, "walk", to=0.52, dur=1.6), a(2.4, "turn")]), VIP("vipra", 0.15, [a(3.0, "point", dur=1)], "right")], camera=cam(0.5))
f.shot(9, place=MAHAL, sky="sunset", cast=[VIP("vipra", 0.68, [a(0.4, "raise_arm"), a(1.4, "speak", dur=1.6)]), AMB(0.32, [a(2.6, "offer"), a(4.4, "bow")], held="kalash")], camera=cam(0.45))
f.shot(10, place=MAHAL, sky="storm", set=[{"piece": "palace", "x": 0.85}, {"piece": "fire", "x": 0.5, "scale": 2.2}, {"piece": "smoke"}, {"piece": "lightning", "at": [2.2]}],
       cast=[DUR(1.1, [a(0.2, "mood", to="angry"), a(0.3, "walk", to=0.76, dur=1.6), a(2.2, "raise_arm")]), AMB(0.22, [a(4.4, "pranam")])],
       sfx=[{"t": 2.2, "kind": "conch_dark"}, {"t": 2.2, "kind": "thunder"}], camera=cam(0.5))
f.shot(11, place=MAHAL, sky="storm", set=[{"piece": "palace", "x": 0.85}, {"piece": "fire", "x": 0.5, "scale": 2.2}, {"piece": "smoke"}], cast=[AMB(0.22, [a(0.4, "pranam"), a(2.6, "bow")]), DUR(0.76)],
       camera=cam(0.3, 0.55, 0.06))
f.shot(12, place=MAHAL, sky="storm", set=[{"piece": "palace", "x": 0.85}, {"piece": "sun", "hang": True, "x": 0.5, "y": 0.32}, {"piece": "smoke"}, {"piece": "lightning", "at": [0.5]}],
       cast=[AMB(0.22, [a(1.0, "pranam")]), DUR(0.76, [a(0.6, "startle"), a(1.2, "mood", to="fear"), a(4.2, "raise_arm")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.42, 0.05))
f.shot(13, place=LOK, add=[{"piece": "shakti_bolt", "t0": 0.6, "t1": 2.4}],
       cast=[DUR(0.85, [a(0.3, "walk", to=-0.2, dur=4.4)])], sfx=[{"t": 0.4, "kind": "swish"}], camera=cam(0.45, 0.5, 0.03, "pan_left"))
f.shot(14, upto="फिर", place=BRAHMALOK,
       cast=[DUR(0.15, [a(0.2, "walk", to=0.32, dur=1.2), a(1.6, "pranam")], "right"), BRAHMA(0.7, [a(2.2, "raise_arm")])], transition="glide", camera=cam(0.5))
f.shot(14, place=KAILASH,
       cast=[DUR(0.1, [a(0.2, "walk", to=0.25, dur=1.2), a(1.6, "bow")], "right"), c("shiva", "shiva", 0.75, "left", None, [a(2.4, "bless")])], transition="glide", camera=cam(0.5))
f.shot(15, place=VAIKUNTH,
       cast=[VISHNU(0.55, [a(0.4, "bless")], scale=0.9), DUR(-0.1, [a(0.6, "walk", to=0.2, dur=1.6), a(3.0, "bow")], "right")],
       transition="petal", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(16, place=VAIKUNTH,
       cast=[VISHNU(0.55, [a(0.4, "bless"), a(4.2, "bless")], scale=0.9), DUR(0.2, [a(2.0, "bow")], "right")], camera=cam(0.55, 0.42, 0.05))
f.shot(17, place=VAIKUNTH,
       cast=[VISHNU(0.6, [a(0.4, "raise_arm"), a(1.4, "point", dur=1.2)], "stand", "left", scale=0.9), DUR(0.3, [a(1.8, "nod"), a(2.8, "walk", to=-0.2, dur=1.6)])], camera=cam(0.5))
f.shot(18, place=MAHAL, transition="glide", cast=[DUR(1.1, [a(0.3, "walk", to=0.6, dur=1.8), a(2.4, "kneel", dur=1), a(3.6, "bow")]), AMB(0.3, [a(4.4, "raise_arm")])], camera=cam(0.45))
f.shot(19, place=MAHAL, add=[{"piece": "sun", "hang": True, "x": 0.5, "y": 0.28}], cast=[AMB(0.3, [a(0.4, "raise_arm"), a(2.0, "pranam"), a(4.6, "bow")]), DUR(0.72, [a(0.2, "mood", to="calm"), a(3.4, "pranam")])],
       sfx=[{"t": 0.4, "kind": "drone_tanpura", "end": 6}], camera=cam(0.45, 0.45, 0.05))
f.shot(20, place=MAHAL, sky="sunset", add=[{"piece": "flowers", "count": 16}], cast=[AMB(0.3, [a(0.4, "offer"), a(4.6, "bow")], held="kalash"), DUR(0.68, [a(2.0, "bless")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "sarangi", "end": 5}], camera=cam(0.45))
f.shot(21, place=MAHAL, sky="sunrise", add=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 14}],
       cast=[AMB(0.27, [a(0.4, "bow"), a(2.4, "pranam")]), DUR(0.7, [a(1.4, "bless")])], transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(22, place=VAIKUNTH, add=[{"piece": "flowers", "count": 8}], cast=[VISHNU(0.5, [a(0.4, "bless")], scale=0.9)],
       transition="glide", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.42, 0.04))
f.save("Ambarish")
