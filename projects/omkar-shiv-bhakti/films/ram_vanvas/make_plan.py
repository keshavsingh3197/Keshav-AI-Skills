import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "वनवास"}] if not WIDE else [{"piece": "sunrise", "x": 0.62, "y": 0.4}, {"piece": "hills"}, {"piece": "trees"}]
COURT = [{"piece": "ram_court", "name": "अयोध्या महल"}]
NIGHT = [{"piece": "palace_gate", "time": "raat", "name": False}]
MAHAL = [{"piece": "palace"}, {"piece": "lamp", "x": 0.08}, {"piece": "lamp", "x": 0.92}]
VAN = [{"piece": "sunrise", "x": 0.82, "y": 0.36}, {"piece": "hills"}, {"piece": "trees"}]
RAM = lambda x=0.3, acts=None, facing="right", **kw: c("ram", "ram", x, facing, {"held": "none"}, acts, **kw)
RAMV = lambda x=0.4, acts=None, facing="right", **kw: c("ram_v", "ram_exile", x, facing, {"held": "none"}, acts, **kw)
LAK = lambda x=0.2, acts=None, facing="right", **kw: c("lakshman", "lakshman", x, facing, {"held": "none"}, acts, **kw)
LAKV = lambda x=0.2, acts=None, facing="right", **kw: c("lakshman_v", "lakshman_exile", x, facing, {"held": "none"}, acts, **kw)
SITA = lambda x=0.6, acts=None, facing="left", **kw: c("sita", "sita", x, facing, None, acts, **kw)
DAS = lambda x=0.75, acts=None, facing="left", **kw: c("dasharath", "king", x, facing, {"color": "cream", "held": "none", "beard": "full"}, acts, **kw)
KAI = lambda x=0.5, acts=None, facing="left", **kw: c("kaikeyi", "queen", x, facing, {"color": "teal", "held": "none"}, acts, **kw)
KAU = lambda x=0.75, acts=None, facing="left", **kw: c("kaushalya", "queen", x, facing, {"color": "cream", "held": "none"}, acts, **kw)
MAN = lambda x=0.27, acts=None, facing="right", **kw: c("manthara", "woman", x, facing, {"color": "brown", "held": "none"}, acts, **kw)
NAGRIK = lambda x, acts=None, facing="right", **kw: c("nagrik", "villager", x, facing, {"color": "ochre"}, acts, **kw)
NARI = lambda x, acts=None, facing="right", **kw: c("nari", "woman", x, facing, {"color": "oxblood"}, acts, **kw)

f.thumb("श्री राम का वनवास")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "श्री राम का वनवास"},
       cast=[RAM(0.3, [a(0.4, "raise_arm"), a(2.4, "walk", to=0.42, dur=2.4)])], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.35, 0.5, 0.04))
f.shot(2, sky="court", set=COURT, cast=[DAS(0.3, [a(0.4, "raise_arm"), a(4.2, "bless")], "right"), RAM(0.8, [a(2.2, "bow")], "left")],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.4, 0.5, 0.05))
f.shot(3, sky="day", set=[{"piece": "palace"}, {"piece": "banner", "x": 0.15}, {"piece": "banner", "x": 0.85}, {"piece": "flowers", "count": 18}],
       cast=[NAGRIK(0.3, [a(0.4, "raise_arm"), a(3.2, "offer")]), NARI(0.7, [a(1.2, "offer")], "left")], sfx=[{"t": 0.3, "kind": "dhol"}], camera=cam(0.5))
f.shot(4, sky="chandni", set=NIGHT, cast=[MAN(0.27, [a(0.4, "walk", to=0.4, dur=1.4), a(2.4, "point", dur=1.4), a(4.4, "raise_arm")]), KAI(0.79, [a(3.2, "startle")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.6, 0.5, 0.05))
f.shot(5, sky="dusk", set=MAHAL, cast=[KAI(0.35, [a(0.4, "raise_arm"), a(3.0, "offer")], "right"), DAS(0.68, [a(1.8, "startle")])], camera=cam(0.45))
f.shot(6, sky="dusk", set=MAHAL + [{"piece": "throne", "x": 0.86}], cast=[KAI(0.35, [a(0.4, "raise_arm"), a(2.8, "point", dur=1.2)], "right"), DAS(0.62, [a(4.0, "bow")])],
       camera=cam(0.5, 0.5, 0.05))
f.shot(7, sky="ember", set=MAHAL, cast=[DAS(0.5, [a(0.4, "startle"), a(2.4, "bow")], "left")], sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.5, 0.5, 0.06))
f.shot(8, sky="dawn", set=MAHAL, cast=[RAM(-0.1, [a(0.3, "walk", to=0.3, dur=2.0), a(2.8, "bow")]), DAS(0.75, None, "left")], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.45))
f.shot(9, sky="dawn", set=MAHAL, cast=[RAM(0.24, None), KAI(0.5, [a(0.4, "raise_arm"), a(2.4, "point", dur=1.4), a(4.4, "offer")]), DAS(0.78, [a(3.6, "bow")], "left")],
       sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.45))
f.shot(10, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.34}, {"piece": "clouds", "count": 3}], cast=[RAM(0.5, [a(0.4, "pranam"), a(2.6, "bless")])],
       transition="slit", sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 5.0}], camera=cam(0.5, 0.45, 0.06))
f.shot(11, sky="court", set=COURT, cast=[RAM(0.3, [a(0.4, "raise_arm"), a(3.4, "bow")]), DAS(0.8, None, "left")], transition="glide", camera=cam(0.35, 0.5, 0.05))
f.shot(12, sky="dawn", set=VAN, cast=[RAM(0.35, [a(0.4, "raise_arm"), a(1.8, "walk", to=0.55, dur=1.8)])], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.shot(13, sky="dawn", set=MAHAL, cast=[RAM(0.3, [a(0.4, "bow")]), KAU(0.7, [a(1.6, "raise_arm"), a(3.4, "bless")])], transition="dissolve", camera=cam(0.55))
f.shot(14, sky="dawn", set=MAHAL, cast=[RAM(0.3, [a(3.6, "nod")]), SITA(0.64, [a(0.4, "offer"), a(2.6, "pranam")])], camera=cam(0.55))
f.shot(15, sky="dawn", set=MAHAL, cast=[LAK(-0.1, [a(0.3, "walk", to=0.14, dur=1.6), a(2.4, "pranam")]), RAM(0.38, [a(3.4, "bless")]), SITA(0.64, None, "left")],
       camera=cam(0.4))
f.shot(16, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.36}, {"piece": "hills"}, {"piece": "flowers", "count": 12}],
       cast=[LAK(0.2, [a(0.8, "exit_fade")]), LAKV(0.2, [a(1.4, "enter_fade")]), RAM(0.45, [a(0.4, "exit_fade")]), RAMV(0.45, [a(1.0, "enter_fade"), a(3.4, "bless")]),
             SITA(0.72, [a(2.6, "pranam")])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.45, 0.5, 0.05))
f.shot(17, sky="dawn", set=[{"piece": "palace", "x": 0.2}, {"piece": "dust", "x": 0.6, "y": 0.722, "at": 0.6}],
       cast=[RAMV(0.45, [a(0.4, "walk", to=0.68, dur=4.0)], rides="rath"), NAGRIK(-0.05, [a(0.6, "walk", to=0.18, dur=3.0)]), NARI(-0.25, [a(1.0, "walk", to=0.0, dur=3.0), a(4.0, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(18, sky="sunrise", set=VAN, cast=[NAGRIK(0.14, [a(1.4, "pranam")]), RAMV(0.4, [a(0.4, "bow"), a(3.0, "turn"), a(3.6, "walk", to=0.62, dur=2.4)], "left", rides=None),
       SITA(0.62, [a(3.8, "walk", to=0.86, dur=2.4)], "right"), LAKV(0.84, [a(3.8, "walk", to=1.1, dur=2.4)])], transition="dissolve", camera=cam(0.45))
f.shot(19, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.36}, {"piece": "clouds", "count": 3}, {"piece": "flowers", "count": 16}],
       cast=[RAMV(0.5, [a(0.4, "raise_arm"), a(3.2, "bless")])], sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(20, sky="dawn", set=[{"piece": "trees"}, {"piece": "hills"}, {"piece": "river", "y": 0.62}],
       cast=[LAKV(0.2, [a(0.4, "walk", to=0.36, dur=3)]), RAMV(0.42, [a(0.4, "walk", to=0.58, dur=3)]), SITA(0.64, [a(0.4, "walk", to=0.8, dur=3)], "right")],
       transition="dissolve", camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(21, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 28}, {"piece": "hills"}],
       cast=[LAKV(0.25, [a(0.4, "pranam")]), RAMV(0.5, [a(0.4, "bless")]), SITA(0.75, [a(0.6, "pranam")])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Ram Vanvas")
