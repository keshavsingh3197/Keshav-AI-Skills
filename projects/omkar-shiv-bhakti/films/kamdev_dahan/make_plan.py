import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
KAIL = [{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3}]
BOX = [{"piece": "katha_box", "at": 0.5, "name": "कामदेव दहन"}] if not WIDE else [{"piece": "himalaya"}, {"piece": "tree", "x": 0.1}, {"piece": "flowers", "count": 14}]
VASANT = [{"piece": "hills"}, {"piece": "trees"}, {"piece": "tree", "x": 0.22, "scale": 1.4}, {"piece": "flowers", "count": 30}, {"piece": "birds", "count": 5}]
SAMADHI = [{"piece": "himalaya"}, {"piece": "tree", "x": 0.22, "scale": 1.4}, {"piece": "flowers", "count": 24}]
SVARGA = [{"piece": "clouds", "count": 4}, {"piece": "sunrise", "x": 0.52, "y": 0.32}]
TREE_Y = 0.5  # Kama sitting up in the mango tree
SHIVA = lambda x=0.66, acts=None, facing="left", pose="meditate", **kw: c("shiva", "shiva", x, facing, {"pose": pose} if pose else None, acts, **kw)
KAMA = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("kama", "kamdev", x, facing, opts, acts, **kw)
RATI = lambda x=0.3, acts=None, facing="right", **kw: c("rati", "rati", x, facing, None, acts, **kw)
INDRA = lambda x=0.7, acts=None, facing="left", **kw: c("indra", "indra", x, facing, None, acts, **kw)
DEVA = lambda i, x, acts=None, facing="left", **kw: c(i, "king", x, facing, {"color": "cream", "held": "none"}, acts, scale=0.9, **kw)
BRAHMA = lambda x=0.74, acts=None, facing="left", **kw: c("brahma", "brahma", x, facing, None, acts, **kw)
TARAKA = lambda x=0.3, acts=None, facing="right", **kw: c("taraka", "hiranyakashipu", x, facing, None, acts, **{"scale": 0.8, **kw})
ARROW = lambda t0, t1, x0=0.27, y0=0.42, x1=0.62, y1=0.58: {"piece": "shakti_bolt", "x0": x0, "y0": y0, "x1": x1, "y1": y1, "t0": t0, "t1": t1}

f.thumb("कामदेव दहन")
f.shot(1, sky="kailash" if WIDE else "court", set=BOX, title={"hindi": "कामदेव दहन"},
       cast=[SHIVA(0.47, None, "left", scale=0.9), KAMA(0.2, [a(0.5, "draw_bow", dur=1.2), a(2.0, "release"), a(3.2, "exit_fade")])],
       sfx=[{"t": 0.3, "kind": "sitar"}, {"t": 3.2, "kind": "dissolve"}], camera=cam(0.4, 0.5, 0.04))
f.shot(2, sky="kailash", set=KAIL + [{"piece": "ground_mist"}], cast=[SHIVA(0.5, [a(0.5, "enter_fade"), a(3.6, "close_eyes", dur=1)])], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "drone_tanpura"}], camera=cam(0.5, 0.55, 0.05))
f.shot(3, sky="storm", set=[{"piece": "clouds", "count": 4, "dark": True}, {"piece": "smoke", "x": 0.3}],
       cast=[TARAKA(0.3, [a(0.4, "raise_arm"), a(2.6, "pound")]), INDRA(0.66, [a(1.4, "startle")]), DEVA("deva1", 0.82, [a(1.6, "startle")])],
       sfx=[{"t": 0.3, "kind": "conch_dark"}, {"t": 2.6, "kind": "thud"}], camera=cam(0.45))
f.shot(4, sky="day", set=SVARGA, cast=[BRAHMA(0.74, [a(0.4, "raise_arm"), a(2.2, "point", dur=1.4), a(4.2, "bless")]), INDRA(0.32, [a(1.2, "pranam")], "right"),
       DEVA("deva1", 0.16, None, "right")], transition="dissolve", camera=cam(0.5))
f.shot(5, sky="day", set=SVARGA, cast=[INDRA(0.32, [a(0.4, "offer"), a(3.2, "raise_arm")], "right"), DEVA("deva1", 0.16, [a(1.6, "nod")], "right"),
       BRAHMA(0.74, [a(2.0, "point", dur=1.2)])], camera=cam(0.45))
f.shot(6, sky="day", set=VASANT[:3], cast=[INDRA(0.6, [a(0.4, "bow")]), DEVA("deva1", 0.78, [a(0.7, "bow")]), KAMA(0.3, [a(2.4, "nod")])], camera=cam(0.45))
f.shot(7, sky="dusk", set=VASANT[:3], cast=[KAMA(0.4, [a(0.4, "raise_arm"), a(2.4, "walk", to=0.62, dur=2.2), a(5.6, "offer")]), RATI(0.2, [a(1.2, "pranam"), a(4.2, "raise_arm")])],
       sfx=[{"t": 0.4, "kind": "sarangi"}], camera=cam(0.45))
f.shot(8, sky="dawn", set=VASANT, cast=[KAMA(-0.05, [a(0.3, "walk", to=0.42, dur=2.4), a(3.0, "raise_arm")])], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(9, sky="dawn", set=SAMADHI, cast=[SHIVA(0.66), KAMA(0.36, [a(0.4, "offer"), a(2.6, "startle")])], sfx=[{"t": 0.3, "kind": "drone_tanpura"}], camera=cam(0.55))
f.shot(10, sky="dawn", set=SAMADHI + [ARROW(1.8, 2.4), ARROW(4.4, 5.0)], cast=[SHIVA(0.66), KAMA(0.22, [a(0.4, "draw_bow", dur=1.2), a(1.8, "release"), a(3.4, "draw_bow", dur=1), a(4.4, "release")], y=TREE_Y, scale=0.8)],
       sfx=[{"t": 1.8, "kind": "swish"}, {"t": 4.4, "kind": "swish"}], camera=cam(0.45))
f.shot(11, sky="dusk", set=SAMADHI + [ARROW(0.3, 0.9), {"piece": "lightning", "at": [2.6]}], cast=[SHIVA(0.66, [a(1.0, "open_eyes", dur=0.6), a(2.6, "raise_arm")]),
       KAMA(0.22, [a(4.2, "startle")], y=TREE_Y, scale=0.8)], sfx=[{"t": 0.3, "kind": "swish"}, {"t": 2.6, "kind": "thunder"}], camera=cam(0.62, 0.5, 0.06))
f.shot(12, sky="storm", set=[{"piece": "himalaya"}, {"piece": "tree", "x": 0.22, "scale": 1.4}, {"piece": "lightning", "at": [0.8, 1.6]}, {"piece": "smoke", "x": 0.66}],
       cast=[SHIVA(0.66, [a(0.4, "raise_arm"), a(2.8, "raise_arm")], pose="darshan"), KAMA(0.22, [a(1.6, "startle")], y=TREE_Y, scale=0.8)], transition="slit",
       sfx=[{"t": 0.8, "kind": "thunder"}, {"t": 1.6, "kind": "thunder"}], camera=cam(0.6, 0.45, 0.06), thumb=True)
f.shot(13, sky="ember", set=[{"piece": "himalaya"}, {"piece": "tree", "x": 0.22, "scale": 1.4}, {"piece": "lightning", "at": [0.4]}, {"piece": "fire", "x": 0.22, "y": 0.62, "scale": 2},
       {"piece": "smoke", "x": 0.22}], cast=[KAMA(0.22, [a(0.6, "exit_fade")], y=TREE_Y, scale=0.8), SHIVA(0.68, [a(3.2, "raise_arm")], pose="darshan")],
       sfx=[{"t": 0.4, "kind": "thunder"}, {"t": 0.6, "kind": "dissolve"}], camera=cam(0.35, 0.5, 0.06))
f.shot(14, sky="dusk", set=[{"piece": "himalaya"}, {"piece": "smoke", "x": 0.22}, {"piece": "ground_mist"}],
       cast=[SHIVA(0.68, None, pose="darshan"), RATI(0.08, [a(0.3, "walk", to=0.42, dur=2.2), a(2.8, "pranam"), a(5.0, "raise_arm")])], sfx=[{"t": 0.4, "kind": "sarangi"}], camera=cam(0.5))
f.shot(15, sky="dawn", set=[{"piece": "himalaya"}, {"piece": "flowers", "count": 16}],
       cast=[SHIVA(0.68, [a(0.4, "bless"), a(4.2, "bless")], pose="darshan"), RATI(0.42, [a(2.0, "pranam"), a(5.6, "bow")])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.55))
f.shot(16, sky="day", set=[{"piece": "palace", "x": 0.82}, {"piece": "sea"}, {"piece": "flowers", "count": 14}],
       cast=[c("krishna", "krishna", 0.36, "right", {"pose": "darshan"}, [a(0.4, "bless")]), KAMA(0.62, [a(1.4, "enter_fade"), a(4.2, "bow")], "left", opts={"held": "none"})],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "bansuri"}], camera=cam(0.5))
f.shot(17, sky="dawn", set=VASANT, cast=[RATI(0.4, [a(0.4, "offer"), a(4.4, "raise_arm")]), KAMA(0.62, [a(1.4, "enter_fade"), a(3.8, "exit_fade")], "left", opts={"held": "none"})],
       sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5))
f.shot(18, sky="kailash", set=KAIL + [{"piece": "flowers", "count": 20}], cast=[SHIVA(0.5, [a(0.4, "enter_fade")], scale=0.95)], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "drone_tanpura"}], camera=cam(0.5, 0.5, 0.05))
f.shot(19, sky="kailash", set=KAIL + [{"piece": "flowers", "count": 28}], cast=[SHIVA(0.5, [a(0.4, "bless")], pose="darshan")], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45))
f.save("Kamdev Dahan")
