import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "कर्ण"}] if not WIDE else [{"piece": "river"}, {"piece": "sunrise", "x": 0.84, "y": 0.38}, {"piece": "hills"}]
GHAT = [{"piece": "river"}, {"piece": "sunrise", "x": 0.84, "y": 0.38}, {"piece": "reeds"}]
DREAM = [{"piece": "stars"}, {"piece": "sunrise", "x": 0.74, "y": 0.4}, {"piece": "clouds", "count": 2}]
KARNA = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("karna", "karna", x, facing, opts, acts, **kw)
DAANI = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("karna", "karna", x, facing, {"rich": False, "held": "none", **(opts or {})}, acts, **kw)
BRAH = lambda x=0.74, acts=None, facing="left", **kw: c("brahman", "sage", x, facing, {"color": "cream", "held": "staff"}, acts, **kw)
INDRA = lambda x=0.74, acts=None, facing="left", opts=None, **kw: c("indra", "indra", x, facing, opts, acts, **kw)

f.thumb("दानवीर कर्ण")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "कर्ण का कवच", "x": 0.22, "y": 0.14},
       cast=[KARNA(0.56, [a(0.4, "raise_arm"), a(3.2, "offer")])], camera=cam(0.55, 0.5, 0.04))
f.shot(2, sky="sunrise", set=[{"piece": "sunrise", "x": 0.84, "y": 0.36}, {"piece": "hills"}, {"piece": "flowers", "count": 14}],
       cast=[KARNA(0.5, [a(0.4, "raise_arm"), a(3.0, "nod")])], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.5, 0.45, 0.05))
f.shot(3, sky="kurukshetra", set=[{"piece": "kurukshetra"}], cast=[KARNA(0.27, [a(0.4, "draw_bow", dur=1.4), a(2.2, "release"), a(3.6, "plant")])],
       sfx=[{"t": 2.2, "kind": "swish"}], transition="glide", camera=cam(0.3, 0.55, 0.05))
f.shot(4, sky="dawn", set=GHAT, cast=[KARNA(0.36, [a(0.4, "raise_arm"), a(2.6, "offer")]), c("yachak", "villager", 0.66, "left", None, [a(1.4, "walk", to=0.58, dur=1.2), a(5.2, "bow")])],
       camera=cam(0.5))
f.shot(5, sky="night", set=DREAM, cast=[KARNA(0.36, [a(2.0, "close_eyes", dur=1)], opts={"pose": "lie", "eyes": "half"})], sfx=[{"t": 0.3, "kind": "drone_tanpura"}],
       transition="dissolve", camera=cam(0.5, 0.55, 0.05))
# 6: Surya's warning; Indra-as-brahmana seen only as a passing vision, begging (armour and earrings); "do not give the earrings"
f.shot(6, sky="night", set=DREAM, cast=[KARNA(0.36, [a(0.4, "bow"), a(5.4, "startle")]),
       BRAH(0.66, [a(1.4, "enter_fade"), a(2.8, "offer"), a(4.6, "exit_fade")])], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.55))
f.shot(7, sky="night", set=DREAM, cast=[KARNA(0.36, [a(0.4, "raise_arm"), a(2.6, "offer")])], camera=cam(0.4, 0.5, 0.05))
f.shot(8, sky="night", set=DREAM, cast=[KARNA(0.36, [a(0.4, "bow"), a(4.0, "raise_arm")])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.55))
f.shot(9, sky="dawn", set=[{"piece": "sunrise", "x": 0.8, "y": 0.36}, {"piece": "hills"}, {"piece": "flowers", "count": 14}, {"piece": "birds", "count": 3, "x0": 0.55, "x1": 0.9, "y": 0.22}],
       cast=[KARNA(0.42, [a(0.4, "raise_arm"), a(2.0, "pranam"), a(3.6, "offer")])],
       sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5), thumb=True)
f.shot(10, sky="dawn", set=GHAT, cast=[KARNA(0.36, [a(2.6, "turn")]), BRAH(1.1, [a(0.4, "walk", to=0.72, dur=2), a(3.4, "offer")])], camera=cam(0.55))
f.shot(11, sky="dawn", set=GHAT, cast=[KARNA(0.36, [a(0.4, "offer"), a(2.8, "raise_arm")]), BRAH(0.72)], camera=cam(0.45))
f.shot(12, sky="dawn", set=GHAT, cast=[KARNA(0.36, [a(4.6, "nod")]), BRAH(0.72, [a(0.6, "raise_arm"), a(2.2, "point", dur=1.4), a(4.0, "offer")])], sfx=[{"t": 4.6, "kind": "conch_dark"}],
       camera=cam(0.6, 0.5, 0.05))
f.shot(13, sky="dusk", set=GHAT[:1] + [{"piece": "clouds", "count": 2}, {"piece": "lightning", "at": [1.2]}], cast=[KARNA(0.36, [a(0.4, "nod"), a(2.0, "bow")]), BRAH(0.72)],
       sfx=[{"t": 1.2, "kind": "thunder"}], camera=cam(0.5, 0.5, 0.06, "push"))
f.shot(14, sky="dawn", set=GHAT, cast=[KARNA(0.36, [a(0.4, "nod"), a(1.6, "speak", dur=2.4), a(2.4, "point", dur=1.4), a(4.2, "offer")]), BRAH(0.72, [a(5.2, "nod")])], camera=cam(0.5))
f.shot(15, sky="sunrise", set=[{"piece": "sunrise", "x": 0.14, "y": 0.36}, {"piece": "river"}, {"piece": "flowers", "count": 20}],
       cast=[KARNA(0.36, [a(0.4, "offer"), a(1.8, "exit_fade")]), DAANI(0.36, [a(1.8, "enter_fade"), a(3.2, "offer")]), BRAH(0.72, [a(2.6, "raise_arm")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.5, 0.05))
f.shot(16, sky="sunrise", set=[{"piece": "sunrise", "x": 0.14, "y": 0.36}, {"piece": "river"}, {"piece": "flowers", "count": 22}],
       cast=[DAANI(0.36, [a(2.4, "pranam")]), BRAH(0.72, [a(0.4, "exit_fade")]), INDRA(0.72, [a(0.6, "enter_fade"), a(2.0, "startle")])],
       sfx=[{"t": 0.5, "kind": "thunder"}], camera=cam(0.6))
f.shot(17, sky="sunrise", set=[{"piece": "sunrise", "x": 0.14, "y": 0.36}, {"piece": "river"}, {"piece": "flowers", "count": 24}],
       cast=[DAANI(0.36, [a(3.2, "bow")]), INDRA(0.72, [a(0.4, "walk", to=0.64, dur=1.2), a(1.8, "offer")], opts={"held": "shakti"})], sfx=[{"t": 1.8, "kind": "bell"}], camera=cam(0.5))
f.shot(18, sky="sunrise", set=[{"piece": "sunrise", "x": 0.84, "y": 0.36}, {"piece": "hills"}, {"piece": "flowers", "count": 26}],
       cast=[DAANI(0.5, [a(0.4, "raise_arm"), a(3.6, "bless")], opts={"held": "shakti"})], transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05))
f.shot(19, sky="dawn", set=GHAT, cast=[DAANI(0.4, [a(0.4, "offer"), a(3.2, "pranam")])], transition="dissolve", camera=cam(0.45))
f.shot(20, sky="dawn", set=GHAT, cast=[DAANI(0.4, [a(0.4, "offer")]), c("yachak", "villager", 0.62, "left", None, [a(1.2, "bow")])], camera=cam(0.5))
f.shot(21, sky="sunrise", set=[{"piece": "sunrise", "x": 0.84, "y": 0.36}, {"piece": "flowers", "count": 30}, {"piece": "hills"}],
       cast=[DAANI(0.3, [a(0.4, "bow")]), c("krishna_d", "krishna", 0.62, "right", {"pose": "darshan"}, [a(0.3, "enter_fade"), a(1.2, "bless")], scale=0.9)],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5))
f.save("Karn Kavach")
