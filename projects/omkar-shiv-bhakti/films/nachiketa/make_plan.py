import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
NACHI = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("nachiketa", "child", x, facing, {"color": "ochre", "headwear": "topknot", **(opts or {})}, acts, **kw)
FATHER = lambda x=0.3, acts=None, facing="right", **kw: c("vajashravas", "sage", x, facing, None, acts, **kw)
YAMA = lambda x=0.65, acts=None, facing="left", **kw: c("yama", "yama", x, facing, None, acts, **kw)
COW = lambda i, x: c(i, "cow", x, "left", None, None, scale=0.6)

f.thumb("नचिकेता")
# --- scene plan (Katha Upanishad 1.1-1.2) ---
YAJNA = f.place("yajna", "वाजश्रवस की यज्ञशाला", sky="dawn", granth="Katha 1.1.1-4", set=[{"piece": "yajna_shala"}])
DWAR = f.place("yam_dwar", "यमराज का द्वार", sky="chandni", granth="Katha 1.1.5-9", set=[{"piece": "palace_gate", "name": "यमपुरी"}])
GHAR = f.place("yam_ghar", "यम का घर, जहाँ वर माँगे", sky="chandni", granth="Katha 1.1.9-1.2.18", set=[{"piece": "rajmahal_inner", "time": "night"}])
ASHRAM = f.place("ashram", "पिता का आश्रम, लौटने पर", sky="bhor", granth="Katha 1.1.11",
                 set=[{"piece": "parnakuti", "x": 0.86}, {"piece": "banyan", "x": 0.12}, {"piece": "flowers", "count": 18}])

f.shot(1, place=DWAR, title={"hindi": "नचिकेता"}, cast=[NACHI(0.62, [a(0.6, "walk", to=0.5, dur=1.6), a(2.8, "raise_arm")])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=YAJNA, transition="glide", cast=[FATHER(0.27, [a(0.4, "offer"), a(3.0, "raise_arm")])], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.4))
f.shot(3, place=YAJNA, cast=[FATHER(0.25, [a(0.4, "point", dur=1.6), a(3.2, "offer")]), COW("cow1", 0.66), COW("cow2", 0.82)], camera=cam(0.5))
f.shot(4, place=YAJNA, cast=[NACHI(0.27, [a(0.4, "turn"), a(1.2, "startle"), a(2.0, "mood", to="sad"), a(3.6, "close_eyes", dur=1)]), COW("cow1", 0.74)], camera=cam(0.35, 0.6, 0.06, "push"))
f.shot(5, place=YAJNA, cast=[FATHER(0.25), NACHI(0.8, [a(0.2, "mood", to="calm"), a(0.4, "walk", to=0.66, dur=1.8), a(2.6, "pranam")], "left")], camera=cam(0.45))
f.shot(6, place=YAJNA, cast=[FATHER(0.25, [a(2.8, "mood", to="angry"), a(3.0, "turn")]), NACHI(0.66, [a(0.4, "offer"), a(2.0, "offer")], "left")], camera=cam(0.45))
f.shot(7, place=YAJNA, add=[{"piece": "lightning", "at": [1.0]}], cast=[FATHER(0.25, [a(0.4, "raise_arm"), a(1.2, "point", dur=1.6)]), NACHI(0.66, [a(1.4, "startle")], "left")],
       sfx=[{"t": 1.0, "kind": "thunder"}], camera=cam(0.35, 0.5, 0.06, "push"))
f.shot(8, place=DWAR, transition="glide", cast=[NACHI(-0.1, [a(0.3, "walk", to=0.5, dur=3.2)])], sfx=[{"t": 0.3, "kind": "drone_tanpura"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(9, place=DWAR, cast=[NACHI(0.5, [a(0.4, "close_eyes", dur=1.2), a(2.6, "bow")], opts={"pose": "sit"})],
       camera=cam(0.5, 0.6, 0.05))
f.shot(10, place=GHAR, transition="glide", cast=[YAMA(0.74, [a(0.4, "raise_arm"), a(2.4, "bless")]), NACHI(0.27, [a(1.6, "stand", dur=1), a(3.2, "pranam")], opts={"pose": "sit"})],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.6))
f.shot(11, place=GHAR, cast=[YAMA(0.74, [a(3.6, "nod")]), NACHI(0.27, [a(0.4, "pranam"), a(1.6, "speak", dur=2)])], camera=cam(0.4))
f.shot(12, place=GHAR, add=[{"piece": "fire", "x": 0.5}], cast=[YAMA(0.74, [a(0.4, "point", dur=1.6)]), NACHI(0.27, [a(2.4, "raise_arm")])], sfx=[{"t": 0.4, "kind": "fire_crackle"}], camera=cam(0.5))
f.shot(13, place=GHAR, cast=[NACHI(0.27, [a(0.4, "point", dur=1.4), a(2.4, "offer")]), YAMA(0.74, [a(1.6, "startle")])], camera=cam(0.45))
f.shot(14, place=GHAR, add=[{"piece": "ring_heap", "x": 0.5}], cast=[YAMA(0.74, [a(0.4, "offer"), a(2.6, "raise_arm")]), NACHI(0.27, [a(4.0, "turn")])],
       sfx=[{"t": 0.6, "kind": "ghungroo"}], camera=cam(0.5))
f.shot(15, place=GHAR, cast=[NACHI(0.27, [a(0.4, "turn"), a(1.6, "raise_arm")]), YAMA(0.74, [a(3.6, "nod")])], camera=cam(0.4))
f.shot(16, place=GHAR, add=[{"piece": "flowers", "count": 16}], cast=[YAMA(0.74, [a(0.2, "mood", to="smile"), a(0.4, "bless")]), NACHI(0.27, [a(1.6, "pranam")])],
       transition="slit", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.6, 0.5, 0.05), thumb=True)
f.shot(17, place=GHAR, add=[{"piece": "flowers", "count": 18}], cast=[YAMA(0.74, [a(0.4, "speak", dur=2), a(1.6, "raise_arm")]), NACHI(0.27, [a(3.0, "pranam")])],
       camera=cam(0.6))
f.shot(18, place=GHAR, add=[{"piece": "flowers", "count": 22}], cast=[NACHI(0.27, [a(0.4, "close_eyes", dur=1.2), a(2.2, "bow")], opts={"pose": "sit"})],
       sfx=[{"t": 0.3, "kind": "drone_tanpura"}], camera=cam(0.45, 0.6, 0.06, "push"))
f.shot(19, place=ASHRAM, cast=[NACHI(0.75, [a(0.3, "walk", to=0.52, dur=1.8), a(3.4, "pranam")], "left"), FATHER(0.3, [a(0.2, "mood", to="smile"), a(2.4, "bless")])],
       transition="glide", camera=cam(0.45))
f.shot(20, place=ASHRAM, cast=[FATHER(0.3, [a(0.4, "bless")]), NACHI(0.52, [a(0.8, "bow")], "left")], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.45))
f.save("Nachiketa")
