import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "ब्रह्मा जी का मोह"}] if not WIDE else [{"piece": "clouds", "count": 3}, {"piece": "hills"}, {"piece": "banyan", "x": 0.06}]
YAM = [{"piece": "river", "y": 0.5}, {"piece": "reeds"}, {"piece": "banyan", "x": 0.9}]
VAN = [{"piece": "hills"}, {"piece": "trees"}, {"piece": "flowers", "count": 10}]
SKY = [{"piece": "clouds", "count": 4}, {"piece": "cloud_row"}, {"piece": "stars"}]
GOKUL = [{"piece": "hut", "x": 0.86}, {"piece": "trees"}, {"piece": "lamp", "x": 0.1}]
LIGHT = [{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "hills"}, {"piece": "flowers", "count": 28}]
DARSHAN = [{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "flowers", "count": 28}, {"piece": "hills"}]

KAN = lambda x=0.5, acts=None, facing="right", opts=None, **kw: c("kanha", "krishna", x, facing, {"held": "none", **(opts or {})}, acts, **{"scale": 0.78, **kw})
KAND = lambda acts=None, **kw: c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, acts, **{"scale": 0.9, **kw})
GC = {"g1": "ochre", "g2": "teal", "g3": "terracotta", "g4": "indigo"}
GOPA = lambda i, x, acts=None, facing="right", opts=None, **kw: c(i, "child", x, facing, {"costume": "dhoti", "headwear": "turban", "held": "staff", "color": GC[i], **(opts or {})}, acts, **kw)
CALF = lambda i, x, acts=None, facing="right", **kw: c(i, "calf", x, facing, None, acts, **{"scale": 0.75, **kw})
BRAHMA = lambda x=0.3, acts=None, facing="right", **kw: c("brahma", "brahma", x, facing, None, acts, **kw)
BRAHMA_H = lambda x=0.3, acts=None, facing="right", **kw: c("brahma_h", "brahma", x, facing, None, acts, **{"rides": "hamsa", "scale": 0.8, **kw})
VISH = lambda i, x, acts=None, facing="right", **kw: c(i, "vishnu", x, facing, {"pose": "darshan"}, acts, **{"scale": 0.62, **kw})
MA = lambda i, x, color, acts=None, facing="left", **kw: c(i, "woman", x, facing, {"color": color, "held": "none"}, acts, **kw)

f.thumb("ब्रह्मा जी का मोह")
f.shot(1, sky="dawn", set=BOX, title={"hindi": "ब्रह्मा जी का मोह"}, cast=[BRAHMA(0.26, [a(0.6, "startle"), a(4.2, "raise_arm")]), KAN(0.5, [a(2.0, "bless")], "left")],
       sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.38, 0.5, 0.04))
f.shot(2, sky="day", set=YAM, cast=[GOPA("g1", 0.16, [a(1.6, "raise_arm")], opts={"pose": "sitg"}), KAN(0.36, [a(0.4, "offer"), a(4.6, "raise_arm")], opts={"pose": "sitg"}),
       GOPA("g2", 0.56, [a(3.0, "offer")], "left", opts={"pose": "sitg"}), GOPA("g3", 0.72, [a(5.6, "raise_arm")], "left", opts={"pose": "sitg"})],
       transition="glide", sfx=[{"t": 0.3, "kind": "bansuri", "end": 6.0}], camera=cam(0.45))
f.shot(3, sky="day", set=VAN, cast=[CALF("c1", 0.3, [a(0.3, "walk", to=0.86, dur=3.4)]), CALF("c2", 0.16, [a(0.5, "walk", to=0.72, dur=3.4)]), CALF("c3", 0.02, [a(0.7, "walk", to=0.58, dur=3.4)])],
       camera=cam(0.5, 0.55, 0.03, "pan_right"))
# 4 amazed at Aghasura's deliverance, Brahma wants to see more of the Lord's glory
f.shot(4, sky="dusk", set=SKY, cast=[BRAHMA_H(0.45, [a(0.4, "startle"), a(2.0, "point", dur=1.2), a(4.0, "raise_arm")])], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.45, 0.5, 0.05))
# 5 "you keep eating," says Kanhaiya, and goes into the forest to find the calves
f.shot(5, sky="day", set=YAM, cast=[GOPA("g1", 0.12, [a(2.0, "nod")], opts={"pose": "sitg"}), GOPA("g2", 0.26, [a(2.4, "nod")], opts={"pose": "sitg"}),
       GOPA("g3", 0.4, None, opts={"pose": "sitg"}), KAN(0.58, [a(0.4, "speak", dur=1.4), a(2.2, "raise_arm"), a(3.4, "walk", to=1.15, dur=2.6)])], camera=cam(0.45))
# 6 meanwhile Brahma hides both the calves and the cowherd boys
f.shot(6, sky="day", set=YAM, cast=[BRAHMA(0.08, [a(0.3, "raise_arm"), a(4.4, "lower_arm"), a(5.8, "exit_fade")]),
       GOPA("g1", 0.26, [a(2.2, "exit_fade")], opts={"pose": "sitg"}), GOPA("g2", 0.38, [a(2.5, "exit_fade")], opts={"pose": "sitg"}), GOPA("g3", 0.5, [a(2.8, "exit_fade")], opts={"pose": "sitg"}),
       CALF("c1", 0.64, [a(0.9, "exit_fade")]), CALF("c2", 0.74, [a(1.2, "exit_fade")]), CALF("c3", 0.84, [a(1.5, "exit_fade")])],
       sfx=[{"t": 0.8, "kind": "slit_riser"}], camera=cam(0.5))
f.shot(7, sky="day", set=VAN, cast=[KAN(0.5, [a(0.4, "bless"), a(2.6, "raise_arm")], "left")], sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5, 0.5, 0.06))
f.shot(8, sky="day", set=VAN, cast=[CALF("c1", 0.08, [a(2.6, "enter_fade")]), GOPA("g1", 0.22, [a(1.2, "enter_fade")]), GOPA("g2", 0.34, [a(1.8, "enter_fade")]),
       KAN(0.5, [a(0.4, "raise_arm"), a(4.2, "bless")]), GOPA("g3", 0.66, [a(1.5, "enter_fade")], "left"), GOPA("g4", 0.78, [a(2.1, "enter_fade")], "left"),
       CALF("c2", 0.92, [a(2.9, "enter_fade")], "left")], sfx=[{"t": 1.2, "kind": "bell"}], camera=cam(0.5))
f.shot(9, sky="day", set=YAM, cast=[GOPA("g1", 0.2, [a(0.4, "raise_arm")]), GOPA("g2", 0.36, [a(1.4, "raise_arm")]), GOPA("g3", 0.62, [a(2.4, "raise_arm")], "left"),
       GOPA("g4", 0.78, [a(3.4, "raise_arm")], "left")], sfx=[{"t": 0.3, "kind": "bansuri", "end": 4.6}], camera=cam(0.5))
f.shot(10, sky="sunset", set=GOKUL, cast=[CALF("c1", -0.1, [a(0.3, "walk", to=0.4, dur=3.0)]), GOPA("g1", -0.25, [a(0.4, "walk", to=0.25, dur=3.0)]),
       GOPA("g2", -0.4, [a(0.6, "walk", to=0.12, dur=3.0)]), MA("ma1", 0.68, "oxblood", [a(2.6, "raise_arm")])], transition="dissolve", camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(11, sky="sunset", set=GOKUL, cast=[GOPA("g1", 0.3, [a(0.4, "walk", to=0.46, dur=1.4)]), MA("ma1", 0.62, "oxblood", [a(1.6, "offer"), a(3.8, "bless")]),
       GOPA("g2", 0.14, [a(2.4, "raise_arm")]), MA("ma2", 0.78, "sage", [a(2.8, "offer")])], camera=cam(0.5))
f.shot(12, sky="day", set=VAN + [{"piece": "clouds", "count": 3}], cast=[BRAHMA_H(0.14, [a(0.4, "enter_fade"), a(3.4, "startle"), a(5.6, "raise_arm")]),
       GOPA("g1", 0.38, [a(1.4, "raise_arm"), a(4.4, "raise_arm")]), KAN(0.54, [a(2.4, "raise_arm")], "left"), CALF("c1", 0.7, None, "left"), GOPA("g2", 0.84, [a(3.0, "raise_arm")], "left")],
       transition="glide", camera=cam(0.5))
f.shot(13, sky="lotus", set=LIGHT, cast=[VISH("v1", 0.17, [a(0.4, "enter_fade"), a(4.6, "bless")]), VISH("v2", 0.39, [a(0.8, "enter_fade"), a(4.2, "bless")]),
       VISH("v3", 0.61, [a(1.2, "enter_fade"), a(4.4, "bless")], "left"), VISH("v4", 0.83, [a(1.6, "enter_fade"), a(4.8, "bless")], "left")],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.45, 0.04), thumb=True)
f.shot(14, sky="lotus", set=LIGHT, cast=[BRAHMA(0.3, [a(0.4, "bow"), a(2.6, "pranam")]), VISH("v2", 0.66, [a(1.6, "bless")], "left", scale=0.8)], camera=cam(0.45, 0.5, 0.05))
f.shot(15, sky="day", set=VAN + [{"piece": "clouds", "count": 3}], cast=[BRAHMA_H(0.3, [a(0.3, "enter_drop"), a(2.4, "bow")]), KAN(0.7, [a(1.4, "bless"), a(4.2, "raise_arm")], "left")],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "swish"}], camera=cam(0.5, 0.55, 0.05))
f.shot(16, sky="day", set=VAN, cast=[BRAHMA(0.34, [a(0.4, "pranam"), a(1.4, "raise_arm"), a(4.2, "bow")]), KAN(0.64, [a(3.0, "nod"), a(5.2, "bless")], "left")],
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.0}], camera=cam(0.5))
f.shot(17, sky="sunset", set=GOKUL + [{"piece": "flowers", "count": 20}], cast=[MA("ma1", 0.16, "oxblood", [a(0.4, "pranam"), a(3.2, "offer")], "right"), GOPA("g1", 0.3, [a(2.4, "raise_arm")]),
       KAN(0.48, [a(0.8, "bless"), a(4.4, "raise_arm")]), MA("ma2", 0.68, "sage", [a(1.6, "offer")])], transition="dissolve", camera=cam(0.45))
f.shot(18, sky="day", set=YAM, cast=[GOPA("g1", 0.16, [a(2.4, "raise_arm")], opts={"pose": "sitg"}), KAN(0.36, [a(0.4, "offer"), a(4.6, "raise_arm")], opts={"pose": "sitg"}),
       GOPA("g2", 0.56, [a(1.4, "offer")], "left", opts={"pose": "sitg"}), CALF("c1", 0.76, [a(3.4, "bow")], "left")], transition="glide",
       sfx=[{"t": 0.3, "kind": "bansuri", "end": 6.0}], camera=cam(0.45))
f.shot(19, sky="dawn", set=LIGHT, cast=[BRAHMA(0.24, [a(0.4, "bow"), a(3.4, "pranam")]), KAN(0.5, [a(1.4, "bless")], "left"), MA("ma1", 0.76, "oxblood", [a(2.6, "offer")])],
       transition="dissolve", camera=cam(0.5))
f.shot(20, sky="dawn", set=DARSHAN, cast=[KAND([a(0.3, "bless")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.42, 0.04))
f.save("Brahma Moh")
