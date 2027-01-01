import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
CRACK = lambda x, at=None: [{"piece": "floor_crack", "x": x, "y": 0.70, **({"at": at} if at is not None else {})},
                            {"piece": "crack_light", "x": x, "y": 0.70, **({"at": at} if at is not None else {})}]
# --- scene plan (Ramcharitmanas, Lanka Kanda 1-35): where each line happens ------------------------
# 2 the setu across the sea to Lanka (doha 1-4) | 3-4 Ram's camp on Suvela, Lanka on the horizon (doha 11-17)
# 1,5-8,9a,17 Ravana's sabha with the throne (doha 18-24, 35) | 9b-16a the middle of the sabha floor (doha 34-35)
# 16b Shri Ram's feet at Suvela | 18 back on Suvela at dusk (doha 35) | 19-20 Suvela peak at sunrise
SABHA = f.place("sabha", "रावण की सभा, सिंहासन", sky="asur_hall", granth="Manas 6.18-24",
                set=[{"piece": "lanka_hall"}, {"piece": "lanka_throne", "x": 0.82}, {"piece": "torches"}])
SABHA_MADHYA = f.place("sabha_madhya", "सभा के बीच, अंगद का पाँव", sky="asur_hall", granth="Manas 6.34-35",
                       set=[{"piece": "lanka_hall"}, {"piece": "torches"}])
SETU = f.place("setu", "सेतु, सागर पार लंका", sky="naya_din", granth="Manas 6.1-4",
               set=[{"piece": "sea"}, {"piece": "setu", "y": 0.72}, {"piece": "lanka", "x": 0.88, "scale": 0.45}, {"piece": "clouds", "count": 2}])
SUVELA = f.place("suvela", "सुबेल पर्वत, प्रभु का शिविर", sky="subah", granth="Manas 6.11-17",
                 set=[{"piece": "mountain", "x": 0.1}, {"piece": "lanka", "x": 0.6, "scale": 0.3}, {"piece": "tent", "x": 0.9}, {"piece": "banyan", "x": 0.02}])
SUVELA_SANJH = f.place("suvela_sanjh", "सुबेल, सांझ", sky="sanjh", granth="Manas 6.35",
                       set=[{"piece": "mountain", "x": 0.1}, {"piece": "lanka", "x": 0.6, "scale": 0.3}, {"piece": "tent", "x": 0.9}, {"piece": "camp", "x": 0.5}])
SHIKHAR = f.place("shikhar", "सुबेल शिखर, भोर", sky="sunrise", set=[{"piece": "mountains", "count": 3}, {"piece": "lanka", "x": 0.12, "scale": 0.3},
                  {"piece": "sunrise", "x": 0.5, "y": 0.36}, {"piece": "flowers", "count": 18}])
ANGAD = lambda x=0.35, acts=None, facing="right", **kw: c("angad", "vanara", x, facing, {"held": "none", "headwear": "crown", "color": "oxblood"}, acts, **kw)
VAN = lambda id_, x, acts=None, facing="right", **kw: c(id_, "vanara", x, facing, None, acts, **kw)
RAM = lambda x=0.3, acts=None, facing="right", **kw: c("ram", "ram_exile", x, facing, None, acts, **kw)
LAK = lambda x=0.14, acts=None, facing="right", **kw: c("lakshman", "lakshman_exile", x, facing, None, acts, **kw)
RAVAN = lambda x=0.82, acts=None, facing="left", **kw: c("ravan", "ravan", x, facing, {"pose": "sit"}, acts, **{"scale": 0.9, **kw})
RAVAN_UP = lambda x=0.8, acts=None, facing="left", **kw: c("ravan", "ravan", x, facing, {"pose": "stand"}, acts, **{"scale": 0.9, **kw})
RAK = lambda id_, x, acts=None, facing="right", **kw: c(id_, "rakshasa", x, facing, None, acts, **kw)
MEGH = lambda x=0.44, acts=None, facing="right", **kw: c("meghnad", "meghnad", x, facing, {"held": "none"}, acts, **kw)

f.thumb("अंगद का पाँव")
f.shot(1, place=SABHA_MADHYA, add=CRACK(0.3, 0.6), title={"hindi": "अंगद का पाँव"}, cast=[ANGAD(0.3, [a(0.4, "plant"), a(4.4, "raise_arm")]),
       RAK("r1", 0.54, [a(1.6, "kneel", dur=1.2), a(3.0, "raise_arm"), a(5.4, "startle")], "left")], sfx=[{"t": 0.5, "kind": "thud"}], camera=cam(0.45, 0.55, 0.04))
f.shot(2, place=SETU,
       cast=[RAM(-0.1, [a(0.3, "walk", to=0.42, dur=3.2)], y=0.72), VAN("v1", -0.3, [a(0.5, "walk", to=0.2, dur=3.2)], y=0.72)], transition="glide",
       sfx=[{"t": 0.3, "kind": "war_horn"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(3, place=SUVELA, cast=[LAK(0.12), RAM(0.3, [a(0.4, "raise_arm"), a(1.6, "speak", dur=2), a(4.2, "offer")]), ANGAD(0.66, [a(2.6, "bow")], "left")],
       camera=cam(0.45))
f.shot(4, place=SUVELA, cast=[RAM(0.3, [a(0.4, "bless")]), ANGAD(0.62, [a(1.4, "bow"), a(2.8, "raise_arm")], "left")], sfx=[{"t": 0.4, "kind": "conch"}],
       camera=cam(0.6, 0.5, 0.05, "push"))
f.shot(5, place=SABHA, cast=[ANGAD(-0.1, [a(0.4, "walk", to=0.36, dur=2.4), a(3.6, "raise_arm")]), RAVAN()], transition="glide",
       sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.5))
f.shot(6, place=SABHA, cast=[ANGAD(0.36, [a(0.4, "raise_arm"), a(1.6, "speak", dur=2), a(4.2, "offer")]), RAVAN(acts=[a(3.0, "turn")])], camera=cam(0.4))
f.shot(7, place=SABHA, cast=[ANGAD(0.36, [a(0.4, "offer"), a(1.6, "speak", dur=2), a(4.2, "raise_arm")]), RAVAN()], camera=cam(0.45))
f.shot(8, place=SABHA, cast=[ANGAD(0.36), RAVAN(acts=[a(0.2, "mood", to="laugh"), a(0.4, "raise_arm"), a(1.6, "point", dur=1.4), a(4.2, "raise_arm")])],
       sfx=[{"t": 0.4, "kind": "conch_dark"}], camera=cam(0.7, 0.5, 0.05, "push"))
f.shot(9, upto="और", place=SABHA, cast=[ANGAD(0.36, [a(0.3, "bow"), a(1.6, "pranam")]), RAVAN()], sfx=[{"t": 0.3, "kind": "bell"}],
       camera=cam(0.36, 0.5, 0.06, "push"))
f.shot(9, place=SABHA, add=CRACK(0.36, 0.8), cast=[ANGAD(0.36, [a(0.5, "plant"), a(3.0, "raise_arm")]), RAVAN(acts=[a(1.2, "startle")])],
       transition="slit", sfx=[{"t": 0.3, "kind": "slit_riser"}, {"t": 0.6, "kind": "thud"}], camera=cam(0.4, 0.6, 0.05, "push"))
f.shot(10, place=SABHA_MADHYA, add=CRACK(0.66), cast=[RAK("r1", 0.18), RAK("r2", 0.38, [a(2.4, "startle")]),
       ANGAD(0.66, [a(0.4, "raise_arm"), a(1.6, "speak", dur=2), a(4.2, "raise_arm")], "left")], camera=cam(0.6), thumb=True)
f.shot(11, place=SABHA_MADHYA, add=CRACK(0.66), cast=[RAK("r1", 0.18, [a(0.4, "raise_arm"), a(1.4, "walk", to=0.44, dur=1.6)]), RAK("r2", 0.2, [a(2.2, "raise_arm")], layer=1),
       ANGAD(0.66, None, "left")], transition="dissolve", camera=cam(0.5))
f.shot(12, place=SABHA_MADHYA, add=CRACK(0.66), cast=[RAK("r1", 0.44, [a(0.4, "kneel", dur=1), a(1.6, "raise_arm"), a(3.6, "startle")]),
       RAK("r2", 0.2, [a(1.2, "raise_arm"), a(2.8, "pound")], layer=1), ANGAD(0.66, None, "left")], sfx=[{"t": 2.9, "kind": "thud"}], camera=cam(0.55))
f.shot(13, place=SABHA_MADHYA, add=CRACK(0.66), cast=[MEGH(0.44, [a(0.4, "startle"), a(1.4, "walk", to=0.18, dur=1.4), a(3.0, "kneel", dur=1)]),
       ANGAD(0.66, None, "left")], camera=cam(0.45))
f.shot(14, place=SABHA_MADHYA, add=CRACK(0.3), cast=[ANGAD(0.3),
       RAVAN_UP(0.88, [a(0.4, "walk", to=0.64, dur=1.8), a(3.0, "bow")])], sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.5))
f.shot(15, place=SABHA_MADHYA, add=CRACK(0.3), cast=[ANGAD(0.3, [a(0.4, "startle"), a(1.8, "raise_arm"), a(3.0, "speak", dur=2), a(5.0, "raise_arm")]),
       RAVAN_UP(0.64, [a(2.2, "stand")])], camera=cam(0.45))
f.shot(16, upto="वहीं", place=SABHA_MADHYA, add=CRACK(0.3), cast=[ANGAD(0.3, [a(0.4, "raise_arm"), a(1.6, "point", dur=1.4)]), RAVAN_UP(0.62, [a(3.0, "turn")])],
       camera=cam(0.4))
f.shot(16, place=SUVELA, cast=[RAM(0.5, [a(0.3, "bless")])], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.45, 0.05, "push"))
f.shot(17, place=SABHA, cast=[ANGAD(0.36, [a(0.4, "raise_arm"), a(2.4, "speak", dur=1.6)]), RAVAN(acts=[a(0.3, "mood", to="sad"), a(1.2, "nod")])], camera=cam(0.7, 0.5, 0.05, "push"))
f.shot(18, place=SUVELA_SANJH, cast=[RAM(0.25, [a(4.2, "bless")]), ANGAD(1.1, [a(0.4, "walk", to=0.6, dur=2.6), a(3.2, "raise_arm")], "left")], transition="glide",
       sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.45))
f.shot(19, place=SHIKHAR,
       cast=[RAM(0.36, [a(1.4, "bless")]), ANGAD(0.68, [a(0.4, "bow"), a(4.2, "raise_arm")], "left")], transition="dissolve", camera=cam(0.5))
f.shot(20, place=SHIKHAR,
       cast=[LAK(0.18, [a(0.5, "raise_arm")]), RAM(0.4, [a(0.4, "bless")]), ANGAD(0.62, [a(0.4, "raise_arm")], "left"), VAN("v1", 0.84, [a(0.6, "raise_arm")], "left")],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.save("Angad Paon")
