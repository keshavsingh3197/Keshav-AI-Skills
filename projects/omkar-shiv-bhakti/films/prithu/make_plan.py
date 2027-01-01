import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Bhagavata 4.15-18): where each line happens ---------------------------------------
# 2,4 King Prithu's court (4.15-17) | 3,5 the famished land, dry and dusty (4.17.9-13) | 6 the chase through the
# forest (4.17.14-15) | 7 across the rivers at dusk (4.17.15-17) | 8-11 the hill plain where the Earth stops and speaks
# (4.17.17-4.18.11) | 12-13 the pasture where Prithu milks her, Manu the calf (4.18.12) | 1,14-15,18 the green earth
# at sunrise (4.18.12-27) | 16a the hills he breaks with his bow (4.18.29-30) | 16b-17 the new villages (4.18.31-32)
# 19 the Lord on the milk ocean
SABHA = f.place("sabha", "राजा पृथु की सभा", sky="court", granth="SB 4.15-17", set=[{"piece": "ram_court", "name": "राजा पृथु"}])
AKAL = f.place("akal", "अकाल से सूखी धरती", sky="ember", granth="SB 4.17.9-13", set=[{"piece": "dunes"}, {"piece": "dust"}, {"piece": "hut", "x": 0.9}])
AKAL_SANJH = f.place("akal_sanjh", "सूखी धरती, सांझ", sky="dusk", granth="SB 4.17.12-13", set=[{"piece": "dunes"}, {"piece": "dust"}])
VAN = f.place("van", "वन में पीछा", sky="naya_din", granth="SB 4.17.14-15", set=[{"piece": "forest_deep"}])
NADI = f.place("nadi", "नदियाँ पार, सांझ", sky="sunset", granth="SB 4.17.15-17", set=[{"piece": "hills"}, {"piece": "river", "y": 0.62}, {"piece": "reeds"}, {"piece": "clouds", "count": 3}])
STUTI = f.place("stuti", "पहाड़ी मैदान, जहाँ धरती माता रुकीं", sky="sanjh", granth="SB 4.17.17-4.18.11", set=[{"piece": "mountains", "count": 2}, {"piece": "herbs"}, {"piece": "clouds", "count": 2}])
DOHAN = f.place("dohan", "चरागाह, गो दोहन", sky="subah", granth="SB 4.18.12", set=[{"piece": "river", "bank": True}, {"piece": "herbs"}, {"piece": "banyan", "x": 0.06}])
HARIT = f.place("harit", "हरी भरी धरती, भोर", sky="sunrise", granth="SB 4.18.12-27", set=[{"piece": "hills"}, {"piece": "herbs"}, {"piece": "flowers", "count": 18}, {"piece": "sunrise", "x": 0.5, "y": 0.4}])
PAHAD = f.place("pahad", "पहाड़ों को हटाते राजा", sky="day", granth="SB 4.18.29-30", set=[{"piece": "mountains"}, {"piece": "dust"}, {"piece": "clouds", "count": 2}])
GAON = f.place("gaon", "नए गाँव और नगर", sky="subah", granth="SB 4.18.31-32",
               set=[{"piece": "hills"}, {"piece": "hut", "x": 0.12}, {"piece": "hut", "x": 0.4}, {"piece": "palace", "x": 0.86}, {"piece": "banner", "x": 0.64}])
KSHIR = f.place("kshir", "क्षीर सागर", sky="kshir", set=[{"piece": "milk_ocean", "y": 0.84}, {"piece": "clouds", "count": 3}, {"piece": "flowers", "count": 16}])
PRITHU = lambda x=0.3, acts=None, facing="right", held="dhanush", **kw: c("prithu", "king", x, facing, {"color": "pitambar", "headwear": "crown", "held": held}, acts, **kw)
GAU = lambda x=0.7, acts=None, facing="left", **kw: c("gau", "cow", x, facing, {"coat": "white"}, acts, **{"scale": 0.7, **kw})
VATS = lambda x=0.85, acts=None, facing="left", **kw: c("vats", "calf", x, facing, None, acts, **{"scale": 0.75, **kw})
MATA = lambda x=0.7, acts=None, facing="left", **kw: c("dharti", "woman", x, facing, {"color": "terracotta", "headwear": "veil", "held": "padma"}, acts, **kw)
MANU = lambda x=0.65, acts=None, facing="left", **kw: c("manu", "king", x, facing, {"color": "indigo", "held": "none"}, acts, **kw)
PRAJA = lambda id_, typ, x, color, acts=None, facing="left", **kw: c(id_, typ, x, facing, {"color": color, "held": "none"}, acts, **kw)
VISH = lambda x=0.6, acts=None, facing="left", **kw: c("vishnu", "vishnu", x, facing, {"pose": "darshan"}, acts, **kw)

f.thumb("राजा पृथु और धरती माता")
f.shot(1, place=HARIT, title={"hindi": "राजा पृथु"},
       cast=[PRITHU(0.2, [a(0.4, "raise_arm"), a(4.0, "offer")], held="none"), GAU(0.46, [a(2.2, "nod")], scale=0.6)], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.35, 0.5, 0.04))
f.shot(2, place=SABHA, cast=[PRITHU(0.5, [a(0.4, "enter_fade"), a(3.0, "raise_arm")])], transition="dissolve", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05))
f.shot(3, place=AKAL, cast=[PRAJA("praja1", "villager", 0.3, "brown", [a(0.4, "bow"), a(4.2, "raise_arm")], "right"),
       PRAJA("vriddh", "villager", 0.62, "cream", [a(2.2, "raise_arm")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "storm_wind", "end": 6}], camera=cam(0.5))
f.shot(4, place=SABHA, transition="glide", cast=[PRITHU(0.3, [a(3.6, "startle")]), PRAJA("praja1", "villager", 1.1, "brown", [a(0.4, "walk", to=0.56, dur=2.4), a(3.0, "weep", dur=2.0)]),
       PRAJA("stri", "woman", 1.3, "ochre", [a(0.6, "walk", to=0.8, dur=2.6)])], camera=cam(0.5))
f.shot(5, place=AKAL_SANJH, transition="glide", cast=[PRITHU(0.25, [a(0.4, "raise_arm"), a(2.0, "draw_bow")]), GAU(0.8, [a(4.4, "walk", to=1.2, dur=2.4)], "right")],
       sfx=[{"t": 0.4, "kind": "war_horn"}], camera=cam(0.45))
f.shot(6, place=VAN, cast=[GAU(0.45, [a(0.3, "walk", to=1.15, dur=4.2)], "right"), PRITHU(-0.15, [a(1.6, "walk", to=0.3, dur=2.6)])],
       transition="glide", camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(7, place=NADI, transition="glide",
       cast=[GAU(0.2, [a(0.3, "walk", to=1.15, dur=4.0)], "right"), PRITHU(-0.2, [a(0.8, "walk", to=0.45, dur=3.4)])],
       sfx=[{"t": 0.3, "kind": "swish"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(8, place=STUTI, transition="glide", cast=[GAU(0.4, [a(0.3, "walk", to=0.9, dur=2.2)], "right", scale=0.55), PRITHU(-0.1, [a(0.8, "walk", to=0.25, dur=2.0), a(5.0, "startle")]),
       MATA(0.64, [a(3.0, "enter_fade"), a(4.4, "pranam")])], sfx=[{"t": 3.0, "kind": "bell"}], camera=cam(0.5))
f.shot(9, place=STUTI,
       cast=[PRITHU(0.36, [a(0.2, "mood", to="angry"), a(0.4, "raise_arm"), a(4.4, "raise_arm")]), MATA(0.74, [a(1.6, "pranam"), a(3.0, "speak", dur=1.6)])],
       transition="slit", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.62, 0.5, 0.04), thumb=True)
f.shot(10, place=STUTI, cast=[GAU(0.88, None, scale=0.55), MATA(0.66, [a(0.4, "raise_arm"), a(2.4, "point", dur=1.4), a(4.2, "offer"), a(7.0, "bless")]),
       PRITHU(0.25, [a(5.6, "nod")], held="none")], transition="dissolve", camera=cam(0.55, 0.45, 0.04))
f.shot(11, place=STUTI, cast=[GAU(0.88, None, scale=0.55), MATA(0.66, [a(0.4, "raise_arm"), a(2.4, "point", dur=1.2), a(4.4, "offer")]),
       PRITHU(0.25, [a(3.0, "bow")], held="none")], camera=cam(0.5, 0.45, 0.05))
f.shot(12, place=DOHAN, cast=[PRITHU(0.28, [a(1.0, "bless"), a(4.2, "raise_arm")], held="none"), MANU(0.66, [a(0.3, "enter_fade"), a(2.2, "exit_fade")]),
       VATS(0.66, [a(2.8, "enter_fade")], "left")], transition="dissolve", sfx=[{"t": 2.6, "kind": "bell"}], camera=cam(0.5))
f.shot(13, place=DOHAN, cast=[GAU(0.6), VATS(0.86), PRITHU(0.3, [a(0.4, "offer"), a(1.8, "kneel"), a(3.6, "offer")], held="kalash")],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.45))
f.shot(14, place=HARIT, cast=[PRITHU(0.28, [a(0.4, "raise_arm"), a(3.8, "bless")], held="kalash"), GAU(0.72, None, scale=0.6)],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "bansuri", "end": 5}], camera=cam(0.5, 0.5, 0.05))
f.shot(15, place=HARIT, cast=[PRITHU(0.3, [a(0.4, "bless"), a(4.2, "raise_arm")], held="none"), MATA(0.68, [a(2.0, "bow")])], transition="dissolve", camera=cam(0.5))
f.shot(16, upto="गाँव", place=PAHAD, transition="glide",
       cast=[PRITHU(0.2, [a(0.4, "walk", to=0.42, dur=2.0), a(2.6, "strike"), a(4.4, "strike")])], sfx=[{"t": 2.6, "kind": "thud"}, {"t": 4.4, "kind": "thud"}], camera=cam(0.45))  # 16 then he levels the hills with his bow
f.shot(16, place=GAON, cast=[PRAJA("praja1", "villager", 0.66, "brown", [a(0.3, "walk", to=0.56, dur=1.4)]), PRAJA("stri", "woman", 0.26, "ochre", [a(0.6, "raise_arm")], "right")],
       transition="dissolve", camera=cam(0.5))
f.shot(17, place=GAON, add=[{"piece": "flowers", "count": 20}], cast=[PRITHU(0.5, [a(0.4, "bless"), a(4.6, "bless")], held="none"),
       PRAJA("praja1", "villager", 0.28, "brown", [a(1.0, "raise_arm"), a(4.0, "raise_arm")], "right"), PRAJA("stri", "woman", 0.7, "ochre", [a(1.8, "raise_arm")]),
       PRAJA("vriddh", "villager", 0.12, "cream", [a(2.6, "raise_arm")], "right")], sfx=[{"t": 0.4, "kind": "dhol"}], camera=cam(0.5))
f.shot(18, place=HARIT, cast=[MATA(0.6, [a(0.4, "bless"), a(4.2, "bless")]), GAU(0.86, None, scale=0.55), PRITHU(0.26, [a(2.0, "bow")], held="none")],
       transition="dissolve", camera=cam(0.5, 0.45, 0.04))
f.shot(19, place=KSHIR, cast=[PRITHU(0.24, [a(1.6, "bow")], held="none"), VISH(0.6, [a(0.4, "bless"), a(4.0, "bless")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.04))
f.save("Prithu")
