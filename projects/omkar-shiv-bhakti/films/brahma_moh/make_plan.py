import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Bhagavata 10.12-14): where each line happens --------------------------------------
# 1-2,5-6,9,18 the Yamuna sandbank where the boys eat (10.13.5-15, 10.14.42-46) | 3,7-8 the deep forest where the
# calves stray and Krishna seeks them (10.13.12-19) | 4 Brahma on his swan over the Yamuna at dusk (10.12.37, 10.13.15)
# 10-11,17 Gokul at dusk, the mothers (10.13.20-27) | 12,15-16 Vrindavan forest a year later (10.13.40-64)
# 13-14 the same forest in divine light: every boy and calf is Vishnu (10.13.46-57) | 19-20 Vraj at dawn
PULIN = f.place("pulin", "यमुना का पुलिन, ग्वाल बालों का भोजन", sky="subah", granth="SB 10.13.5-15", set=[{"piece": "yamuna_bank", "time": "day"}])
VAN = f.place("van", "घना वन, बछड़े चरते", sky="naya_din", granth="SB 10.13.12-19", set=[{"piece": "forest_deep"}])
AKASH = f.place("akash", "यमुना के ऊपर आकाश, सांझ", sky="sanjh", granth="SB 10.12.37; 10.13.15", set=[{"piece": "yamuna_bank", "time": "dusk"}])
GOKUL = f.place("gokul", "गोकुल, सांझ, माताएँ", sky="sanjh", granth="SB 10.13.20-27", set=[{"piece": "vraj_gokul", "time": "dusk"}])
VRINDAVAN = f.place("vrindavan", "वृन्दावन, एक वर्ष बाद", sky="subah", granth="SB 10.13.40-64", set=[{"piece": "forest_deep"}])
DIVYA = f.place("divya", "वन में चतुर्भुज रूप", sky="lotus", granth="SB 10.13.46-57", set=[{"piece": "forest_deep"}])
VRAJ_BHOR = f.place("vraj_bhor", "ब्रज, भोर", sky="bhor", set=[{"piece": "vraj_gokul", "time": "day"}])

KAN = lambda x=0.5, acts=None, facing="right", opts=None, **kw: c("kanha", "krishna", x, facing, {"held": "none", **(opts or {})}, acts, **{"scale": 0.78, **kw})
KAND = lambda acts=None, **kw: c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, acts, **{"scale": 0.9, **kw})
GC = {"g1": "ochre", "g2": "cream", "g3": "terracotta", "g4": "indigo"}
GOPA = lambda i, x, acts=None, facing="right", opts=None, **kw: c(i, "child", x, facing, {"costume": "dhoti", "headwear": "turban", "held": "staff", "color": GC[i], **(opts or {})}, acts, **kw)
CALF = lambda i, x, acts=None, facing="right", **kw: c(i, "calf", x, facing, None, acts, **{"scale": 0.75, **kw})
BRAHMA = lambda x=0.3, acts=None, facing="right", **kw: c("brahma", "brahma", x, facing, None, acts, **kw)
BRAHMA_H = lambda x=0.3, acts=None, facing="right", **kw: c("brahma_h", "brahma", x, facing, None, acts, **{"rides": "hamsa", "scale": 0.8, **kw})
VISH = lambda i, x, acts=None, facing="right", **kw: c(i, "vishnu", x, facing, {"pose": "darshan"}, acts, **{"scale": 0.62, **kw})
MA = lambda i, x, color, acts=None, facing="left", **kw: c(i, "woman", x, facing, {"color": color, "held": "none"}, acts, **kw)

f.thumb("ब्रह्मा जी का मोह")
f.shot(1, place=PULIN, title={"hindi": "ब्रह्मा जी का मोह"}, cast=[BRAHMA(0.27, [a(0.6, "startle"), a(4.2, "raise_arm")]), KAN(0.5, [a(2.0, "bless")], "left")],
       sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.38, 0.5, 0.04))
f.shot(2, place=PULIN, cast=[GOPA("g1", 0.16, [a(1.6, "raise_arm")], opts={"pose": "sitg"}), KAN(0.36, [a(0.4, "offer"), a(4.6, "raise_arm")], opts={"pose": "sitg"}),
       GOPA("g2", 0.56, [a(3.0, "offer")], "left", opts={"pose": "sitg"}), GOPA("g3", 0.72, [a(5.6, "raise_arm")], "left", opts={"pose": "sitg"})],
       transition="glide", sfx=[{"t": 0.3, "kind": "bansuri", "end": 6.0}], camera=cam(0.45))
f.shot(3, place=VAN, transition="glide", cast=[CALF("c1", 0.3, [a(0.3, "walk", to=0.86, dur=3.4)]), CALF("c2", 0.16, [a(0.5, "walk", to=0.72, dur=3.4)]), CALF("c3", 0.02, [a(0.7, "walk", to=0.58, dur=3.4)])],
       camera=cam(0.5, 0.55, 0.03, "pan_right"))
# 4 amazed at Aghasura's deliverance, Brahma wants to see more of the Lord's glory
f.shot(4, place=AKASH, cast=[BRAHMA_H(0.45, [a(0.4, "startle"), a(2.0, "point", dur=1.2), a(4.0, "raise_arm")])], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.45, 0.5, 0.05))
# 5 "you keep eating," says Kanhaiya, and goes into the forest to find the calves
f.shot(5, upto="और", place=PULIN, transition="dissolve", cast=[GOPA("g1", 0.13, [a(1.6, "nod")], opts={"pose": "sitg"}), GOPA("g2", 0.26, [a(2.0, "nod")], opts={"pose": "sitg"}),
       GOPA("g3", 0.4, None, opts={"pose": "sitg"}), KAN(0.6, [a(0.3, "speak", dur=1.4), a(1.9, "raise_arm")], "left")], camera=cam(0.45))
f.shot(5, place=VAN, cast=[KAN(-0.1, [a(0.2, "walk", to=0.6, dur=2.6)])], transition="glide", camera=cam(0.5, 0.5, 0.03, "pan_right"))
# 6 meanwhile Brahma hides both the calves and the cowherd boys
f.shot(6, place=PULIN, cast=[BRAHMA(0.13, [a(0.3, "raise_arm"), a(4.4, "lower_arm"), a(5.8, "exit_fade")]),
       GOPA("g1", 0.26, [a(2.2, "exit_fade")], opts={"pose": "sitg"}), GOPA("g2", 0.38, [a(2.5, "exit_fade")], opts={"pose": "sitg"}), GOPA("g3", 0.5, [a(2.8, "exit_fade")], opts={"pose": "sitg"}),
       CALF("c1", 0.64, [a(0.9, "exit_fade")]), CALF("c2", 0.74, [a(1.2, "exit_fade")]), CALF("c3", 0.84, [a(1.5, "exit_fade")])],
       sfx=[{"t": 0.8, "kind": "slit_riser"}], camera=cam(0.5))
f.shot(7, place=VAN, transition="glide", cast=[KAN(0.5, [a(0.4, "bless"), a(2.6, "raise_arm")], "left")], sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5, 0.5, 0.06))
f.shot(8, place=VAN, cast=[CALF("c1", 0.12, [a(2.6, "enter_fade")]), GOPA("g1", 0.22, [a(1.2, "enter_fade")]), GOPA("g2", 0.34, [a(1.8, "enter_fade")]),
       KAN(0.5, [a(0.4, "raise_arm"), a(4.2, "bless")]), GOPA("g3", 0.66, [a(1.5, "enter_fade")], "left"), GOPA("g4", 0.78, [a(2.1, "enter_fade")], "left"),
       CALF("c2", 0.88, [a(2.9, "enter_fade")], "left")], sfx=[{"t": 1.2, "kind": "bell"}], camera=cam(0.5))
f.shot(9, place=PULIN, transition="glide", cast=[GOPA("g1", 0.2, [a(0.4, "raise_arm")]), GOPA("g2", 0.36, [a(1.4, "raise_arm")]), GOPA("g3", 0.62, [a(2.4, "raise_arm")], "left"),
       GOPA("g4", 0.78, [a(3.4, "raise_arm")], "left")], sfx=[{"t": 0.3, "kind": "bansuri", "end": 4.6}], camera=cam(0.5))
f.shot(10, place=GOKUL, cast=[CALF("c1", -0.1, [a(0.3, "walk", to=0.4, dur=3.0)]), GOPA("g1", -0.25, [a(0.4, "walk", to=0.25, dur=3.0)]),
       GOPA("g2", -0.4, [a(0.6, "walk", to=0.13, dur=3.0)]), MA("ma1", 0.68, "oxblood", [a(2.6, "raise_arm")])], transition="dissolve", camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(11, place=GOKUL, cast=[GOPA("g1", 0.3, [a(0.4, "walk", to=0.46, dur=1.4)]), MA("ma1", 0.62, "oxblood", [a(1.6, "offer"), a(3.8, "bless")]),
       GOPA("g2", 0.14, [a(2.4, "raise_arm")]), MA("ma2", 0.78, "indigo", [a(2.8, "offer")])], camera=cam(0.5))
f.shot(12, place=VRINDAVAN, cast=[BRAHMA_H(0.14, [a(0.4, "enter_fade"), a(3.4, "startle"), a(5.6, "raise_arm")]),
       GOPA("g1", 0.38, [a(1.4, "raise_arm"), a(4.4, "raise_arm")]), KAN(0.54, [a(2.4, "raise_arm")], "left"), CALF("c1", 0.7, None, "left"), GOPA("g2", 0.84, [a(3.0, "raise_arm")], "left")],
       transition="glide", camera=cam(0.5))
f.shot(13, place=DIVYA, cast=[VISH("v1", 0.17, [a(0.4, "enter_fade"), a(4.6, "bless")]), VISH("v2", 0.39, [a(0.8, "enter_fade"), a(4.2, "bless")]),
       VISH("v3", 0.61, [a(1.2, "enter_fade"), a(4.4, "bless")], "left"), VISH("v4", 0.83, [a(1.6, "enter_fade"), a(4.8, "bless")], "left")],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.45, 0.04), thumb=True)
f.shot(14, place=DIVYA, cast=[BRAHMA(0.3, [a(0.4, "bow"), a(2.6, "pranam")]), VISH("v2", 0.66, [a(1.6, "bless")], "left", scale=0.8)], camera=cam(0.45, 0.5, 0.05))
f.shot(15, place=VRINDAVAN, cast=[BRAHMA_H(0.3, [a(0.3, "enter_drop"), a(2.4, "bow")]), KAN(0.7, [a(1.4, "bless"), a(4.2, "raise_arm")], "left")],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "swish"}], camera=cam(0.5, 0.55, 0.05))
f.shot(16, place=VRINDAVAN, cast=[BRAHMA(0.34, [a(0.4, "pranam"), a(1.4, "raise_arm"), a(4.2, "bow")]), KAN(0.64, [a(3.0, "nod"), a(5.2, "bless")], "left")],
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.0}], camera=cam(0.5))
f.shot(17, place=GOKUL, cast=[MA("ma1", 0.16, "oxblood", [a(0.4, "pranam"), a(3.2, "offer")], "right"), GOPA("g1", 0.3, [a(2.4, "raise_arm")]),
       KAN(0.48, [a(0.8, "bless"), a(4.4, "raise_arm")]), MA("ma2", 0.68, "indigo", [a(1.6, "offer")])], transition="dissolve", camera=cam(0.45))
f.shot(18, place=PULIN, cast=[GOPA("g1", 0.16, [a(2.4, "raise_arm")], opts={"pose": "sitg"}), KAN(0.36, [a(0.4, "offer"), a(4.6, "raise_arm")], opts={"pose": "sitg"}),
       GOPA("g2", 0.56, [a(1.4, "offer")], "left", opts={"pose": "sitg"}), CALF("c1", 0.76, [a(3.4, "bow")], "left")], transition="glide",
       sfx=[{"t": 0.3, "kind": "bansuri", "end": 6.0}], camera=cam(0.45))
f.shot(19, place=VRAJ_BHOR, cast=[BRAHMA(0.24, [a(0.4, "bow"), a(3.4, "pranam")]), KAN(0.5, [a(1.4, "bless")], "left"), MA("ma1", 0.76, "oxblood", [a(2.6, "offer")])],
       transition="dissolve", camera=cam(0.5))
f.shot(20, place=VRAJ_BHOR, cast=[KAND([a(0.3, "bless")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.42, 0.04))
f.save("Brahma Moh")
