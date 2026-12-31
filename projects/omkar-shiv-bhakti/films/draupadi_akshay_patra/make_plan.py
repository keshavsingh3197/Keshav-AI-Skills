import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "अक्षय पात्र"}] if not WIDE else [{"piece": "parnakuti", "x": 0.82}, {"piece": "hills"}, {"piece": "sunrise", "x": 0.2, "y": 0.4}]
VAN = [{"piece": "parnakuti", "x": 0.85}, {"piece": "hills"}, {"piece": "trees"}]
DRAU = lambda x=0.45, acts=None, facing="right", opts=None, **kw: c("draupadi", "woman", x, facing, {"color": "oxblood", "held": "kalash", **(opts or {})}, acts, **kw)
YUDH = lambda x=0.25, acts=None, facing="right", **kw: c("yudhishthir", "king", x, facing, {"color": "cream", "held": "none"}, acts, **kw)
DUR = lambda x=0.6, acts=None, facing="left", **kw: c("durvasa", "sage", x, facing, None, acts, **kw)
SHISHYA = lambda i, x, acts=None, facing="left": c(i, "sage", x, facing, None, acts, scale=0.8)
KRISHNA = lambda x=0.65, acts=None, facing="left", opts=None, **kw: c("krishna", "krishna", x, facing, {"held": "none", **(opts or {})}, acts, **kw)
DURYO = lambda x=0.3, acts=None, facing="right", **kw: c("duryodhan", "king", x, facing, {"color": "oxblood"}, acts, **kw)

f.thumb("अक्षय पात्र")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "अक्षय पात्र"}, cast=[KRISHNA(0.5, [a(0.6, "offer"), a(2.6, "raise_arm")], "right", opts={"held": "kalash"}, scale=1.1)], camera=cam(0.5, 0.45, 0.05))
f.shot(2, sky="sunrise", set=[{"piece": "sunrise", "x": 0.7, "y": 0.35}, {"piece": "hills"}, {"piece": "flowers", "count": 12}], cast=[YUDH(0.35, [a(0.4, "pranam"), a(2.6, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05, "rise"))
f.shot(3, sky="day", set=VAN, cast=[DRAU(0.4, [a(0.4, "offer"), a(2.6, "offer")]), YUDH(0.18, [a(1.6, "nod")]), c("muni1", "sage", 0.65, "left", None, [a(1.2, "bless")], scale=0.85)], camera=cam(0.45))
f.shot(4, sky="dusk", set=[{"piece": "palace", "x": 0.85}, {"piece": "lamp", "x": 0.6}], cast=[DURYO(0.3, [a(0.4, "point", dur=1.6), a(2.6, "raise_arm")]), DUR(0.58, [a(1.6, "nod"), a(3.4, "walk", to=1.2, dur=2)])],
       sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.45))
f.shot(5, sky="day", set=VAN, cast=[DRAU(0.25, [a(2.4, "startle")]), DUR(1.0, [a(0.3, "walk", to=0.55, dur=2)]), SHISHYA("s1", 1.15, [a(0.5, "walk", to=0.7, dur=2)]),
       SHISHYA("s2", 1.3, [a(0.7, "walk", to=0.82, dur=2)])], camera=cam(0.5))
f.shot(6, sky="day", set=VAN, cast=[DRAU(0.25, [a(2.6, "pranam")]), DUR(0.55, [a(0.4, "speak", dur=2), a(1.2, "point", dur=1.4)]), SHISHYA("s1", 0.7, [a(3.0, "walk", to=1.2, dur=2)]),
       SHISHYA("s2", 0.82, [a(3.2, "walk", to=1.3, dur=2)])], camera=cam(0.45))
f.shot(7, sky="dusk", set=VAN, cast=[DRAU(0.45, [a(0.4, "startle"), a(2.2, "close_eyes", dur=1.4), a(4.4, "raise_arm")])], camera=cam(0.45, 0.5, 0.06, "push"))
f.shot(8, sky="dusk", set=VAN[:2] + [{"piece": "lamp", "x": 0.2}], cast=[DRAU(0.45, [a(0.4, "raise_arm"), a(2.4, "pranam"), a(4.2, "bow")], opts={"held": "none"})], sfx=[{"t": 0.3, "kind": "sarangi"}],
       camera=cam(0.45, 0.45, 0.06, "push"))
f.shot(9, sky="dawn", set=VAN[:2] + [{"piece": "flowers", "count": 18}], cast=[KRISHNA(0.65, [a(0.4, "enter_fade"), a(2.4, "bless")]), DRAU(0.35, [a(1.6, "pranam")], opts={"held": "none"})],
       transition="slit", sfx=[{"t": 0.4, "kind": "bansuri"}], camera=cam(0.5, 0.5, 0.05), thumb=True)
f.shot(10, sky="dawn", set=VAN[:2], cast=[KRISHNA(0.62, [a(0.4, "speak", dur=2), a(1.2, "offer")]), DRAU(0.35, [a(3.0, "startle")], opts={"held": "none"})], camera=cam(0.5))
f.shot(11, sky="dawn", set=VAN[:2], cast=[DRAU(0.35, [a(0.4, "bow"), a(2.4, "offer")]), KRISHNA(0.62, [a(3.4, "nod")])], camera=cam(0.45))
f.shot(12, sky="dawn", set=VAN[:2], cast=[KRISHNA(0.62, [a(0.4, "point", dur=1.4), a(3.4, "raise_arm")]), DRAU(0.35, [a(1.6, "nod")])], camera=cam(0.5))
f.shot(13, sky="dawn", set=VAN[:2], cast=[DRAU(0.4, [a(0.4, "offer")]), KRISHNA(0.62, [a(1.6, "nod"), a(3.4, "offer")])], sfx=[{"t": 0.4, "kind": "clack"}], camera=cam(0.52, 0.55, 0.07, "push"))
f.shot(14, sky="sunrise", set=[{"piece": "sunrise", "x": 0.62, "y": 0.4}, {"piece": "flowers", "count": 20}], cast=[KRISHNA(0.62, [a(0.4, "offer"), a(1.6, "raise_arm"), a(3.4, "nod"), a(5.0, "bless")], opts={"held": "kalash"}), DRAU(0.35, [a(2.4, "pranam")], opts={"held": "none"})],
       sfx=[{"t": 3.4, "kind": "bell"}], camera=cam(0.5))
f.shot(15, sky="day", set=[{"piece": "river"}, {"piece": "reeds"}], cast=[DUR(0.5, [a(0.4, "startle")], "right"), SHISHYA("s1", 0.3, [a(1.0, "startle")], "right"), SHISHYA("s2", 0.7, [a(1.6, "startle")])],
       transition="dissolve", camera=cam(0.5))
f.shot(16, sky="day", set=[{"piece": "river"}, {"piece": "reeds"}], cast=[DUR(0.5, [a(0.4, "nod"), a(1.4, "raise_arm")], "right"), SHISHYA("s1", 0.3, [a(2.0, "bow")], "right"), SHISHYA("s2", 0.7, [a(2.4, "bow")])],
       camera=cam(0.5))
f.shot(17, sky="dusk", set=[{"piece": "hills"}, {"piece": "trees"}], cast=[DUR(0.5, [a(0.3, "startle"), a(1.2, "walk", to=-0.3, dur=1.6)]), SHISHYA("s1", 0.68, [a(0.5, "startle"), a(1.4, "walk", to=-0.3, dur=1.7)]), SHISHYA("s2", 0.84, [a(0.7, "startle"), a(1.6, "walk", to=-0.3, dur=1.8)])],
       sfx=[{"t": 1.2, "kind": "swish"}],
       camera=cam(0.45))
f.shot(18, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 22}, {"piece": "hills"}],
       cast=[c("krishna_d", "krishna", 0.5, "right", {"pose": "darshan"}, [a(0.3, "enter_fade"), a(2.4, "bless")], scale=0.9)], transition="dissolve", sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5, 0.42))
f.shot(19, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 26}, {"piece": "hills"}],
       cast=[c("krishna_d", "krishna", 0.5, "right", {"pose": "darshan"}, [a(0.4, "bless")], scale=0.9), DRAU(0.8, [a(1.0, "pranam"), a(3.6, "bow")], "left", opts={"held": "none"})], camera=cam(0.5, 0.45, 0.04))
f.shot(20, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 30}, {"piece": "hills"}],
       cast=[YUDH(0.18, [a(0.4, "bow")]), c("krishna_d", "krishna", 0.5, "right", {"pose": "darshan"}, None, scale=0.9), DRAU(0.8, [a(0.5, "bow")], "left", opts={"held": "none"})],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Draupadi Akshay Patra")
