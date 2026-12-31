import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "नचिकेता"}] if not WIDE else [{"piece": "stars"}, {"piece": "big_moon", "x": 0.2, "y": 0.2}, {"piece": "hills"}]
YAJNA = [{"piece": "fire", "x": 0.5}, {"piece": "smoke"}, {"piece": "parnakuti", "x": 0.88}, {"piece": "hills"}]
DOOR = [{"piece": "palace_door", "x": 0.78}, {"piece": "ground_mist"}]
NACHI = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("nachiketa", "child", x, facing, {"color": "ochre", "headwear": "topknot", **(opts or {})}, acts, **kw)
FATHER = lambda x=0.3, acts=None, facing="right", **kw: c("vajashravas", "sage", x, facing, None, acts, **kw)
YAMA = lambda x=0.65, acts=None, facing="left", **kw: c("yama", "yama", x, facing, None, acts, **kw)
COW = lambda i, x: c(i, "bull", x, "left", None, None, scale=0.6)

f.thumb("नचिकेता")
f.shot(1, sky="court" if not WIDE else "night", set=BOX, title={"hindi": "नचिकेता"}, cast=[NACHI(0.45, [a(0.6, "walk", to=0.55, dur=1.6), a(2.8, "raise_arm")])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="dawn", set=YAJNA, cast=[FATHER(0.3, [a(0.4, "offer"), a(3.0, "raise_arm")])], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.45))
f.shot(3, sky="dawn", set=YAJNA, cast=[FATHER(0.25, [a(0.4, "point", dur=1.6), a(3.2, "offer")]), COW("cow1", 0.62), COW("cow2", 0.76)], camera=cam(0.5))
f.shot(4, sky="dawn", set=YAJNA, cast=[NACHI(0.3, [a(0.4, "turn"), a(1.2, "startle"), a(3.6, "close_eyes", dur=1)]), COW("cow1", 0.68)], camera=cam(0.4, 0.6, 0.06, "push"))
f.shot(5, sky="day", set=YAJNA, cast=[FATHER(0.25), NACHI(0.7, [a(0.4, "walk", to=0.45, dur=1.8), a(2.6, "pranam")], "left")], camera=cam(0.4))
f.shot(6, sky="day", set=YAJNA, cast=[FATHER(0.25, [a(3.0, "turn")]), NACHI(0.45, [a(0.4, "offer"), a(2.0, "offer")], "left")], camera=cam(0.4))
f.shot(7, sky="storm", set=YAJNA + [{"piece": "lightning", "at": [1.0]}], cast=[FATHER(0.25, [a(0.4, "raise_arm"), a(1.2, "point", dur=1.6)]), NACHI(0.45, [a(1.4, "startle")], "left")],
       sfx=[{"t": 1.0, "kind": "thunder"}], camera=cam(0.35, 0.5, 0.06, "push"))
f.shot(8, sky="void", set=DOOR, cast=[NACHI(0.1, [a(0.3, "walk", to=0.55, dur=3.2)])], sfx=[{"t": 0.3, "kind": "drone_tanpura"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(9, sky="night", set=DOOR + [{"piece": "stars"}, {"piece": "big_moon", "x": 0.25, "y": 0.2}], cast=[NACHI(0.55, [a(0.4, "close_eyes", dur=1.2), a(2.6, "bow")], opts={"pose": "sit"})],
       camera=cam(0.55, 0.55, 0.05))
f.shot(10, sky="void", set=DOOR, cast=[YAMA(0.78, [a(0.4, "enter_fade"), a(2.4, "bless")]), NACHI(0.45, [a(1.6, "stand", dur=1), a(3.2, "pranam")], opts={"pose": "sit"})],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.6))
f.shot(11, sky="void", set=DOOR, cast=[YAMA(0.7, [a(3.6, "nod")]), NACHI(0.42, [a(0.4, "pranam"), a(1.6, "speak", dur=2)])], camera=cam(0.55))
f.shot(12, sky="void", set=DOOR + [{"piece": "fire", "x": 0.55}], cast=[YAMA(0.75, [a(0.4, "point", dur=1.6)]), NACHI(0.3, [a(2.4, "raise_arm")])], sfx=[{"t": 0.4, "kind": "fire_crackle"}], camera=cam(0.5))
f.shot(13, sky="void", set=DOOR + [{"piece": "stars"}], cast=[NACHI(0.38, [a(0.4, "point", dur=1.4), a(2.4, "offer")]), YAMA(0.7, [a(1.6, "startle")])], camera=cam(0.55))
f.shot(14, sky="void", set=DOOR + [{"piece": "ring_heap", "x": 0.45}, {"piece": "palace", "x": 0.15}], cast=[YAMA(0.7, [a(0.4, "offer"), a(2.6, "raise_arm")]), NACHI(0.3, [a(4.0, "turn")])],
       sfx=[{"t": 0.6, "kind": "ghungroo"}], camera=cam(0.5))
f.shot(15, sky="void", set=DOOR, cast=[NACHI(0.4, [a(0.4, "turn"), a(1.6, "raise_arm")]), YAMA(0.7, [a(3.6, "nod")])], camera=cam(0.5))
f.shot(16, sky="dawn", set=[{"piece": "sunrise", "x": 0.6, "y": 0.4}, {"piece": "flowers", "count": 16}], cast=[YAMA(0.68, [a(0.4, "bless")]), NACHI(0.38, [a(1.6, "pranam")])],
       transition="slit", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.55, 0.5, 0.05), thumb=True)
f.shot(17, sky="dawn", set=[{"piece": "sunrise", "x": 0.6, "y": 0.4}, {"piece": "flowers", "count": 18}], cast=[YAMA(0.68, [a(0.4, "speak", dur=2), a(1.6, "raise_arm")]), NACHI(0.38, [a(3.0, "pranam")])],
       camera=cam(0.5))
f.shot(18, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 22}], cast=[NACHI(0.5, [a(0.4, "close_eyes", dur=1.2), a(2.2, "bow")], opts={"pose": "sit"})],
       sfx=[{"t": 0.3, "kind": "drone_tanpura"}], camera=cam(0.5, 0.5, 0.06, "push"))
f.shot(19, sky="dawn", set=YAJNA[2:] + [{"piece": "flowers", "count": 16}], cast=[NACHI(0.75, [a(0.3, "walk", to=0.52, dur=1.8), a(3.4, "pranam")], "left"), FATHER(0.3, [a(2.4, "bless")])],
       transition="dissolve", camera=cam(0.45))
f.shot(20, sky="dawn", set=YAJNA[2:] + [{"piece": "flowers", "count": 22}], cast=[FATHER(0.3, [a(0.4, "bless")]), NACHI(0.52, [a(0.8, "bow")], "left")], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.45))
f.save("Nachiketa")
