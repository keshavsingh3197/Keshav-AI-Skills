import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
DRAU = lambda x=0.45, acts=None, facing="right", opts=None, **kw: c("draupadi", "woman", x, facing, {"color": "oxblood", "held": "kalash", **(opts or {})}, acts, **kw)
YUDH = lambda x=0.25, acts=None, facing="right", **kw: c("yudhishthir", "king", x, facing, {"color": "cream", "held": "none"}, acts, **kw)
DUR = lambda x=0.6, acts=None, facing="left", **kw: c("durvasa", "sage", x, facing, None, acts, **kw)
SHISHYA = lambda i, x, acts=None, facing="left": c(i, "sage", x, facing, None, acts, scale=0.8)
KRISHNA = lambda x=0.65, acts=None, facing="left", opts=None, **kw: c("krishna", "krishna", x, facing, {"held": "none", **(opts or {})}, acts, **kw)
DURYO = lambda x=0.3, acts=None, facing="right", **kw: c("duryodhan", "king", x, facing, {"color": "oxblood"}, acts, **kw)

f.thumb("अक्षय पात्र")
# --- scene plan (Mahabharata, Vana Parva 3 and 260-261) ---
SURYA = f.place("surya_upasana", "वन में, सूर्य देव की उपासना", sky="sunrise", granth="Vana Parva 3",
                set=[{"piece": "sunrise", "x": 0.7, "y": 0.35}, {"piece": "tree", "x": 0.14}, {"piece": "reeds"}, {"piece": "hills"}])
KUTI = f.place("kamyak_kuti", "काम्यक वन में पांडवों की कुटिया", sky="subah", granth="Vana Parva 260-261",
               set=[{"piece": "parnakuti", "x": 0.85}, {"piece": "tree", "x": 0.1}, {"piece": "flowers", "count": 10}])
HASTI = f.place("hastinapur", "हस्तिनापुर, दुर्योधन का महल", sky="court", granth="Vana Parva 260",
                set=[{"piece": "rajmahal_inner", "time": "dusk"}])
NADI = f.place("nadi", "नदी, जहाँ ऋषि स्नान करने गए", sky="naya_din", granth="Vana Parva 261",
               set=[{"piece": "river"}, {"piece": "banyan", "x": 0.88}, {"piece": "reeds"}])
VANPATH = f.place("van_path", "वन का मार्ग, जहाँ ऋषि भागे", sky="lotus", granth="Vana Parva 261", set=[{"piece": "forest_deep"}])
KUTI_D = f.place("kuti_darshan", "कुटिया, प्रभु का दर्शन", sky="bhor", granth="Gita 9.26",
                 set=[{"piece": "parnakuti", "x": 0.85}, {"piece": "tree", "x": 0.1}, {"piece": "flowers", "count": 26}])

f.shot(1, place=KUTI, title={"hindi": "अक्षय पात्र"}, cast=[KRISHNA(0.45, [a(0.6, "offer"), a(2.6, "raise_arm")], "right", opts={"held": "kalash"}, scale=1.1)], camera=cam(0.5, 0.45, 0.05))
f.shot(2, place=SURYA, cast=[YUDH(0.35, [a(0.4, "pranam"), a(2.6, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05, "rise"))
f.shot(3, place=KUTI, cast=[DRAU(0.4, [a(0.4, "offer"), a(2.6, "offer")]), YUDH(0.2, [a(1.6, "nod")]), c("muni1", "sage", 0.65, "left", None, [a(1.2, "bless")], scale=0.85)], camera=cam(0.45))
f.shot(4, place=HASTI, transition="glide", cast=[DURYO(0.27, [a(0.4, "point", dur=1.6), a(2.6, "raise_arm")]), DUR(0.66, [a(1.6, "nod"), a(4.6, "walk", to=1.2, dur=2)])],
       sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.45))
f.shot(5, place=KUTI, transition="glide", cast=[DRAU(0.25, [a(2.4, "startle")]), DUR(1.0, [a(0.3, "walk", to=0.5, dur=2)]), SHISHYA("s1", 1.15, [a(0.5, "walk", to=0.64, dur=2)]),
       SHISHYA("s2", 1.3, [a(0.7, "walk", to=0.76, dur=2)])], camera=cam(0.5))
f.shot(6, place=KUTI, cast=[DRAU(0.25, [a(2.6, "pranam")]), DUR(0.5, [a(0.4, "speak", dur=2), a(1.2, "point", dur=1.4)]), SHISHYA("s1", 0.64, [a(3.0, "walk", to=1.2, dur=2)]),
       SHISHYA("s2", 0.76, [a(3.2, "walk", to=1.3, dur=2)])], camera=cam(0.45))
f.shot(7, place=KUTI, cast=[DRAU(0.45, [a(0.2, "mood", to="sad"), a(0.4, "startle"), a(2.2, "close_eyes", dur=1.4), a(4.4, "raise_arm")])], camera=cam(0.45, 0.5, 0.06, "push"))
f.shot(8, place=KUTI, add=[{"piece": "lamp", "x": 0.22}], cast=[DRAU(0.45, [a(0.4, "raise_arm"), a(2.4, "pranam"), a(4.2, "bow")], opts={"held": "none"})], sfx=[{"t": 0.3, "kind": "sarangi"}],
       camera=cam(0.45, 0.45, 0.06, "push"))
f.shot(9, place=KUTI, add=[{"piece": "flowers", "count": 12}], cast=[KRISHNA(0.65, [a(0.4, "enter_fade"), a(2.4, "bless")]), DRAU(0.35, [a(1.0, "mood", to="calm"), a(1.6, "pranam")], opts={"held": "none"})],
       transition="slit", sfx=[{"t": 0.4, "kind": "bansuri"}], camera=cam(0.5, 0.5, 0.05), thumb=True)
f.shot(10, place=KUTI, cast=[KRISHNA(0.62, [a(0.4, "speak", dur=2), a(1.2, "offer")]), DRAU(0.35, [a(3.0, "startle")], opts={"held": "none"})], camera=cam(0.5))
f.shot(11, place=KUTI, cast=[DRAU(0.35, [a(0.4, "bow"), a(2.4, "offer")]), KRISHNA(0.62, [a(3.4, "nod")])], camera=cam(0.45))
f.shot(12, place=KUTI, cast=[KRISHNA(0.62, [a(0.4, "point", dur=1.4), a(3.4, "raise_arm")]), DRAU(0.35, [a(1.6, "nod")])], camera=cam(0.5))
f.shot(13, place=KUTI, cast=[DRAU(0.4, [a(0.4, "offer")]), KRISHNA(0.62, [a(1.6, "nod"), a(3.4, "offer")])], sfx=[{"t": 0.4, "kind": "clack"}], camera=cam(0.52, 0.55, 0.07, "push"))
f.shot(14, place=KUTI, add=[{"piece": "flowers", "count": 14}], cast=[KRISHNA(0.62, [a(0.4, "offer"), a(1.6, "raise_arm"), a(3.4, "nod"), a(5.0, "bless")], opts={"held": "kalash"}), DRAU(0.35, [a(2.4, "pranam")], opts={"held": "none"})],
       sfx=[{"t": 3.4, "kind": "bell"}], camera=cam(0.5))
f.shot(15, place=NADI, cast=[DUR(0.5, [a(0.4, "startle")], "right"), SHISHYA("s1", 0.3, [a(1.0, "startle")], "right"), SHISHYA("s2", 0.7, [a(1.6, "startle")])],
       transition="glide", camera=cam(0.5))
f.shot(16, place=NADI, cast=[DUR(0.5, [a(0.4, "nod"), a(1.4, "raise_arm")], "right"), SHISHYA("s1", 0.3, [a(2.0, "bow")], "right"), SHISHYA("s2", 0.7, [a(2.4, "bow")])],
       camera=cam(0.5))
f.shot(17, place=VANPATH, transition="glide", cast=[DUR(0.5, [a(0.2, "mood", to="fear"), a(0.3, "startle"), a(2.6, "walk", to=-0.3, dur=2.2)]), SHISHYA("s1", 0.68, [a(0.5, "startle"), a(2.8, "walk", to=-0.3, dur=2.3)]), SHISHYA("s2", 0.84, [a(0.7, "startle"), a(3.0, "walk", to=-0.3, dur=2.4)])],
       sfx=[{"t": 2.6, "kind": "swish"}],
       camera=cam(0.45))
f.shot(18, place=KUTI_D,
       cast=[c("krishna_d", "krishna", 0.5, "right", {"pose": "darshan"}, [a(0.3, "enter_fade"), a(2.4, "bless")], scale=0.9)], transition="dissolve", sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5, 0.42))
f.shot(19, place=KUTI_D,
       cast=[c("krishna_d", "krishna", 0.5, "right", {"pose": "darshan"}, [a(0.4, "bless")], scale=0.9), DRAU(0.76, [a(1.0, "pranam"), a(3.6, "bow")], "left", opts={"held": "none"})], camera=cam(0.5, 0.45, 0.04))
f.shot(20, place=KUTI_D,
       cast=[YUDH(0.2, [a(0.4, "bow")]), c("krishna_d", "krishna", 0.5, "right", {"pose": "darshan"}, None, scale=0.9), DRAU(0.76, [a(0.5, "bow")], "left", opts={"held": "none"})],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Draupadi Akshay Patra")
