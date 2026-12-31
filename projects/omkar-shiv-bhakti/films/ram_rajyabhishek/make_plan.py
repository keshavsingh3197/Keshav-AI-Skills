import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "राज्याभिषेक"}] if not WIDE else [{"piece": "palace_gate", "time": "sun", "petals": 40, "name": "अयोध्या"}]
GATE = [{"piece": "palace_gate", "time": "sun", "petals": 40, "name": "अयोध्या"}]
COURT = [{"piece": "ram_court", "name": "अयोध्या महल"}]
NAND = [{"piece": "hut", "x": 0.85}, {"piece": "hills"}, {"piece": "trees"}]
SKYS = [{"piece": "clouds", "count": 4}, {"piece": "sunrise", "x": 0.78, "y": 0.3}, {"piece": "birds", "count": 4}]
RAM = lambda x=0.6, acts=None, facing="left", pose=None, **kw: c("ram", "ram", x, facing, {"held": "none", "pose": pose or "stand"}, acts, **kw)
SITA = lambda x=0.75, acts=None, facing="left", pose=None, **kw: c("sita", "sita", x, facing, {"pose": pose or "stand"}, acts, **kw)
LAK = lambda x=0.2, acts=None, facing="right", **kw: c("lakshman", "lakshman", x, facing, {"held": "none"}, acts, **kw)
HAN = lambda x=0.8, acts=None, facing="left", fly=False, **kw: c("hanuman", "hanuman", x, facing, {"pose": "fly" if fly else "stand"}, acts, **kw)
BHARAT = lambda x=0.35, acts=None, facing="right", pose=None, **kw: c("bharat", "man", x, facing, {"costume": "dhoti", "color": "ochre", "beard": "none", "headwear": "jata", "skin": "fair", "held": "none", "pose": pose or "stand"}, acts, **kw)
VASI = lambda x=0.8, acts=None, facing="left", held="staff", **kw: c("vasishtha", "sage", x, facing, {"color": "cream", "held": held}, acts, **kw)
MAA = lambda id_, x, acts=None, facing="left", color="cream", **kw: c(id_, "queen", x, facing, {"color": color, "held": "none"}, acts, **kw)

f.thumb("श्री राम राज्याभिषेक")
f.shot(1, sky="court" if not WIDE else "bhor", set=BOX, title={"hindi": "श्री राम राज्याभिषेक"},
       cast=[c("nagrik", "villager", 0.27, "right", {"color": "teal"}, [a(0.4, "raise_arm"), a(4.2, "raise_arm")]), c("nari", "woman", 0.79, "left", {"color": "oxblood"}, [a(1.4, "offer")])],
       sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="sunrise", set=SKYS + [{"piece": "pushpak", "x": 0.45, "y": 0.42}], cast=[RAM(0.45, [a(0.4, "raise_arm"), a(3.6, "bless")], "right", y=0.42, scale=0.5)],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.45, 0.42, 0.05, "rise"))
f.shot(3, sky="sunrise", set=[{"piece": "clouds", "count": 4}, {"piece": "sunrise", "x": 0.5, "y": 0.3}, {"piece": "flowers", "count": 12}],
       cast=[c("vibhishan", "king", 0.12, "right", {"color": "indigo", "held": "none"}, [a(3.0, "pranam")], scale=0.85), c("sugriv", "vanara", 0.31, "right", {"held": "none"}, [a(2.2, "raise_arm")], scale=0.85),
             SITA(0.5, [a(0.4, "raise_arm")], "right", scale=0.85), LAK(0.69, [a(1.4, "bow"), a(4.4, "raise_arm")], "left", scale=0.85), HAN(0.88, [a(1.0, "pranam"), a(5.0, "bow")], scale=0.85)],
       camera=cam(0.5))
f.shot(4, sky="day", set=[{"piece": "hills"}, {"piece": "clouds", "count": 3}, {"piece": "trees"}], cast=[HAN(-0.1, [a(0.3, "fly", to=0.75, y=0.55, dur=4.4)], "right", fly=True, y=0.6)],
       sfx=[{"t": 0.3, "kind": "swish"}], camera=cam(0.5, 0.45, 0.03, "pan_right"))
f.shot(5, sky="dawn", set=NAND + [{"piece": "throne", "x": 0.62}, {"piece": "lamp", "x": 0.15}], cast=[BHARAT(0.38, [a(0.4, "bow"), a(2.4, "close_eyes", dur=1.4), a(4.6, "bow")], pose="sitg")],
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.5}], camera=cam(0.5, 0.55, 0.05))
f.shot(6, sky="dawn", set=NAND, cast=[HAN(0.68, [a(0.4, "raise_arm"), a(1.6, "speak", dur=1.6)]), BHARAT(0.3, [a(2.0, "startle"), a(3.6, "raise_arm")])], camera=cam(0.4, 0.5, 0.05))
f.shot(7, sky="sunrise", set=NAND + [{"piece": "pushpak", "x": 0.72, "y": 0.3}, {"piece": "flowers", "count": 12}],
       cast=[RAM(0.62, [a(0.4, "enter_fade"), a(3.4, "bless")]), BHARAT(0.3, [a(1.6, "kneel", dur=1), a(3.0, "bow")])], sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5))
f.shot(8, sky="sunrise", set=NAND + [{"piece": "flowers", "count": 16}], cast=[RAM(0.62, [a(0.4, "walk", to=0.52, dur=1.2), a(2.2, "bless")]), BHARAT(0.34, [a(1.2, "stand", dur=1), a(3.2, "raise_arm")])],
       sfx=[{"t": 2.2, "kind": "bell"}], camera=cam(0.45, 0.5, 0.06))
f.shot(9, sky="sunrise", set=NAND + [{"piece": "flowers", "count": 16}], cast=[BHARAT(0.34, [a(0.4, "kneel", dur=1), a(1.8, "offer"), a(4.2, "bow")]), RAM(0.56, [a(3.0, "bless")])], camera=cam(0.45, 0.55, 0.05))
f.shot(10, sky="day", set=NAND, cast=[BHARAT(0.34, [a(0.4, "raise_arm"), a(1.6, "speak", dur=2), a(4.0, "offer")]), RAM(0.56, [a(2.6, "nod")]), LAK(0.76, None, "left")], camera=cam(0.4, 0.5, 0.05))
f.shot(11, sky="bhor", set=GATE, cast=[RAM(0.27, [a(1.4, "bow"), a(4.4, "raise_arm")], "right"), MAA("kaushalya", 0.79, [a(0.4, "bless")]), MAA("kaikeyi", 0.6, [a(2.4, "bless")], color="teal")],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(12, sky="court", set=COURT, cast=[RAM(0.3, [a(0.4, "raise_arm"), a(3.2, "bless")], "right"), VASI(0.8, [a(1.6, "bless"), a(4.4, "raise_arm")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.5, 0.05))
f.shot(13, sky="court", set=COURT + [{"piece": "flowers", "count": 20}], cast=[RAM(0.36, [a(2.6, "bless")], "right", pose="sit"), SITA(0.52, [a(3.4, "pranam")], "left", pose="sit"),
       VASI(0.8, [a(0.4, "bless"), a(4.4, "raise_arm")])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.45, 0.5, 0.05), thumb=True)
f.shot(14, sky="court", set=COURT + [{"piece": "flowers", "count": 24}], cast=[RAM(0.36, [a(3.0, "bless")], "right", pose="sit"), SITA(0.52, None, "left", pose="sit"),
       VASI(0.8, [a(0.4, "offer"), a(4.2, "raise_arm")], held="kalash")], sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5))
f.shot(15, sky="court", set=COURT + [{"piece": "flowers", "count": 24}], cast=[RAM(0.3, [a(1.2, "nod")], "right", pose="sit"), SITA(0.5, [a(0.4, "offer"), a(4.2, "bless")], "right"),
       HAN(0.8, [a(2.4, "bow"), a(5.4, "raise_arm")])], sfx=[{"t": 2.4, "kind": "bell"}], camera=cam(0.62, 0.5, 0.05))
f.shot(16, sky="bhor", set=GATE, cast=[c("baal", "child", 0.27, "right", {"color": "ochre"}, [a(0.4, "raise_arm"), a(3.6, "walk", to=0.4, dur=1.6)]), c("nagrik", "villager", 0.79, "left", {"color": "teal"}, [a(1.6, "bless")])],
       transition="dissolve", camera=cam(0.5))
f.shot(17, sky="day", set=[{"piece": "hills"}, {"piece": "herbs"}, {"piece": "flowers", "count": 14}, {"piece": "rain"}, {"piece": "clouds", "count": 3}],
       cast=[c("nari", "woman", 0.3, "right", {"color": "oxblood"}, [a(0.4, "raise_arm"), a(3.8, "offer")]), c("nagrik", "villager", 0.68, "left", {"color": "teal"}, [a(1.6, "bow"), a(4.8, "raise_arm")])],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(18, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 24}, {"piece": "clouds", "count": 3}], cast=[RAM(0.5, [a(0.4, "bless")], "right")],
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 3.8}], camera=cam(0.5, 0.45, 0.05))
f.shot(19, sky="court", set=COURT, cast=[RAM(0.3, [a(0.4, "raise_arm"), a(2.6, "bless")], "right"), HAN(0.8, [a(1.2, "pranam")])], transition="dissolve", camera=cam(0.4))
f.shot(20, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 28}, {"piece": "hills"}],
       cast=[LAK(0.15, [a(1.4, "pranam")]), RAM(0.38, [a(0.4, "bless")], "right"), SITA(0.61, [a(1.0, "pranam")]), HAN(0.85, [a(2.4, "bow")])], camera=cam(0.5))
f.shot(21, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 32}, {"piece": "hills"}],
       cast=[LAK(0.15, [a(0.6, "bow")]), RAM(0.38, [a(0.4, "bless")], "right"), SITA(0.61, [a(0.6, "pranam")]), HAN(0.85, [a(0.4, "bow")])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Ram Rajyabhishek")
