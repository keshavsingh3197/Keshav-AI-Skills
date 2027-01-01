import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Shiva Purana, Rudra Samhita, Kumara Khanda 13-18): where each line happens ---------
# 1-4 Parvati's inner chamber on Kailash (13.15-24) | 5-9,11 the door of her house, the boy on guard (13.25-16.24)
# 10 the same door in the storm of battle (16.34) | 12 Kailash in Parvati's wrath (17.4-43) | 13 Shiva on Kailash (17.44)
# 14 the forest to the north, the one-tusked elephant (17.47-51) | 15-16 Kailash at sunrise (17.55-18.31)
# 17 the trideva on Kailash (18) | 18-19 a yajna shala, where Ganesha is worshipped first
BHAVAN = f.place("bhavan", "कैलाश पर माता पार्वती का भवन", sky="court", granth="SPu Kumara 13.15-24", set=[{"piece": "rajmahal_inner", "time": "day"}])
DWAR = f.place("dwar", "भवन का द्वार, कैलाश", sky="subah", granth="SPu Kumara 13.25-16.24",
               set=[{"piece": "kailash", "y": 0.24}, {"piece": "palace_door", "x": 0.2}, {"piece": "lamp", "x": 0.06}])
DWAR_YUDDH = f.place("dwar_yuddh", "द्वार पर युद्ध", sky="storm", granth="SPu Kumara 16.34",
                     set=[{"piece": "kailash", "y": 0.24}, {"piece": "palace_door", "x": 0.2}, {"piece": "clouds", "count": 4, "dark": True}, {"piece": "lightning", "at": [2.4, 4.6]}])
DWAR_SANJH = f.place("dwar_sanjh", "सूना द्वार, सांझ", sky="dusk", granth="SPu Kumara 17.4-7",
                     set=[{"piece": "kailash", "y": 0.24}, {"piece": "palace_door", "x": 0.2}, {"piece": "ground_mist"}])
KAIL_KRODH = f.place("kail_krodh", "कैलाश, माता का क्रोध", sky="storm", granth="SPu Kumara 17.10-43",
                     set=[{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3, "dark": True}, {"piece": "lightning", "at": [1.4]}])
KAILASH = f.place("kailash", "कैलाश, सांझ", sky="kailash", granth="SPu Kumara 17.44", set=[{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3}])
UTTAR_VAN = f.place("uttar_van", "उत्तर दिशा का वन", sky="subah", granth="SPu Kumara 17.47-51", set=[{"piece": "forest_deep"}])
KAIL_BHOR = f.place("kail_bhor", "कैलाश, भोर", sky="sunrise", granth="SPu Kumara 17.55-18.31", set=[{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3}, {"piece": "flowers", "count": 24}])
TRIDEV = f.place("tridev", "कैलाश पर त्रिदेव", sky="naya_din", granth="SPu Kumara 18", set=[{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 4}, {"piece": "flowers", "count": 30}])
YAJNA = f.place("yajna", "यज्ञशाला, प्रथम पूज्य", sky="court", set=[{"piece": "yajna_shala"}])
PAR = lambda x=0.3, acts=None, facing="right", pose=None, **kw: c("parvati", "parvati", x, facing, {"pose": pose} if pose else None, acts, **kw)
SHIVA = lambda x=0.7, acts=None, facing="left", pose=None, **kw: c("shiva", "shiva", x, facing, {"pose": pose} if pose else None, acts, **kw)
BALAK = lambda x=0.4, acts=None, facing="right", **kw: c("balak", "child", x, facing, {"color": "oxblood", "headwear": "topknot", "held": "staff", "beard": "none"}, acts, **kw)
GAN = lambda x=0.5, acts=None, facing="right", **kw: c("ganesha", "ganesha", x, facing, None, acts, **kw)
GANA = lambda i, x, acts=None, facing="left", **kw: c(i, "warrior", x, facing, {"held": "spear"}, acts, **kw)  # Shiva's ganas on guard
DEVA = lambda x=0.7, acts=None, facing="left", **kw: c("deva", "king", x, facing, {"color": "cream", "headwear": "crown", "held": "none"}, acts, **kw)
INDRA = lambda x=0.7, acts=None, facing="left", **kw: c("indra", "indra", x, facing, None, acts, **kw)
VISH = lambda x=0.7, acts=None, facing="left", **kw: c("vishnu", "vishnu", x, facing, {"pose": "darshan"}, acts, **kw)
BRAHMA = lambda x=0.2, acts=None, facing="right", **kw: c("brahma", "brahma", x, facing, None, acts, **kw)
MOUSE = lambda x=0.36: c("mushak", "mouse", x, "right", None, None, scale=1.3)

f.thumb("गणेश जन्म")
f.shot(1, place=BHAVAN, title={"hindi": "गणेश जन्म"},
       cast=[PAR(0.2, [a(0.4, "offer"), a(6.6, "raise_arm")]), BALAK(0.36, [a(1.2, "enter_fade"), a(5.2, "bow")], "right"),
             SHIVA(0.72, [a(3.0, "enter_fade"), a(4.2, "bless")], "left", "darshan")], sfx=[{"t": 0.3, "kind": "sitar"}, {"t": 4.2, "kind": "bell"}],
       camera=cam(0.38, 0.5, 0.04))
f.shot(2, place=BHAVAN, cast=[PAR(0.2, [a(0.4, "walk", to=0.5, dur=2.4), a(3.4, "raise_arm")])], transition="dissolve", camera=cam(0.45))
f.shot(3, place=BHAVAN, cast=[PAR(0.45, [a(0.4, "close_eyes", dur=1), a(2.2, "raise_arm"), a(4.4, "offer")])], camera=cam(0.45, 0.5, 0.05))
f.shot(4, place=BHAVAN, cast=[PAR(0.3, [a(0.4, "offer"), a(4.2, "bless")]), BALAK(0.5, [a(1.6, "enter_fade"), a(3.2, "pranam")], "left")],
       sfx=[{"t": 1.6, "kind": "bell"}], camera=cam(0.42, 0.5, 0.05))
f.shot(5, place=DWAR, transition="glide", cast=[PAR(0.62, [a(0.4, "raise_arm"), a(1.6, "point", dur=1.2), a(4.0, "walk", to=0.15, dur=1.6)], "left"), BALAK(0.4, [a(2.6, "bow")], "right")],
       camera=cam(0.45))
f.shot(6, place=DWAR, cast=[BALAK(0.34), SHIVA(1.12, [a(0.3, "walk", to=0.72, dur=2.6)])], transition="dissolve", sfx=[{"t": 0.3, "kind": "dhol"}],
       camera=cam(0.55, 0.5, 0.03, "pan_right"))
f.shot(7, place=DWAR, cast=[BALAK(0.34, [a(0.4, "raise_arm"), a(2.4, "walk", to=0.42, dur=1)]), SHIVA(0.72, [a(1.6, "nod")])], sfx=[{"t": 0.4, "kind": "wood_clack"}],
       camera=cam(0.5))
f.shot(8, place=DWAR, cast=[BALAK(0.36, [a(2.4, "raise_arm")]), GANA("g1", 0.62, [a(0.4, "offer")]), GANA("g2", 0.78, [a(0.8, "offer")])], camera=cam(0.5))
f.shot(9, place=DWAR, cast=[BALAK(0.36, [a(0.4, "raise_arm")]), INDRA(0.64, [a(0.6, "offer"), a(2.4, "walk", to=1.2, dur=2)]), GANA("g1", 0.82, [a(2.6, "walk", to=1.3, dur=2)])],
       camera=cam(0.5))
f.shot(10, place=DWAR_YUDDH, transition="dissolve",
       cast=[SHIVA(0.62, [a(0.6, "raise_arm"), a(4.2, "raise_arm")], "left")], sfx=[{"t": 2.4, "kind": "thunder"}, {"t": 4.6, "kind": "thunder"}],
       camera=cam(0.55, 0.45, 0.06))
f.shot(11, place=DWAR_SANJH, transition="dissolve", cast=[PAR(0.45, [a(0.4, "startle"), a(1.4, "weep", dur=2.2), a(4.0, "mood", to="angry"), a(4.2, "raise_arm")])],
       sfx=[{"t": 0.4, "kind": "sarangi"}], camera=cam(0.45, 0.55, 0.06))
f.shot(12, place=KAIL_KRODH, transition="glide",
       cast=[PAR(0.3, [a(0.1, "mood", to="angry"), a(0.4, "raise_arm"), a(3.6, "point", dur=1.4)]), SHIVA(0.76, [a(2.0, "nod")])], sfx=[{"t": 1.4, "kind": "thunder"}], camera=cam(0.45))
f.shot(13, place=KAILASH, cast=[SHIVA(0.32, [a(0.4, "point", dur=1.4)], "right"), INDRA(0.56, [a(0.8, "pranam"), a(1.8, "walk", to=1.2, dur=2.4)], "right"),
       DEVA(0.74, [a(1.0, "pranam"), a(2.0, "walk", to=1.35, dur=2.4)], "right")], camera=cam(0.5))
f.shot(14, place=UTTAR_VAN, transition="glide",
       cast=[c("gaja", "elephant", 1.25, "left", {"rich": False, "howdah": False, "armor": False, "tusks": 1}, [a(0.3, "walk", to=0.62, dur=3.0), a(3.6, "trunk_swing")], scale=0.9), INDRA(1.05, [a(0.3, "walk", to=0.38, dur=3.0)]),
             SHIVA(0.16, [a(5.0, "bless")], "right", "darshan")], sfx=[{"t": 3.6, "kind": "elephant_trumpet"}], camera=cam(0.5, 0.5, 0.03, "pan_left"))
f.shot(15, place=KAIL_BHOR, add=[{"piece": "crack_light", "x": 0.5, "y": 0.7, "at": 0.3}],
       cast=[GAN(0.5, [a(0.4, "enter_fade"), a(2.6, "raise_arm")]), PAR(0.24, [a(1.0, "mood", to="smile"), a(1.6, "raise_arm"), a(3.6, "bless")])], transition="slit",
       sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.45, 0.5, 0.05), thumb=True)
f.shot(16, place=KAIL_BHOR, cast=[SHIVA(0.66, [a(0.4, "bless"), a(4.2, "bless")], "left", "darshan"), GAN(0.46, [a(1.4, "bow")]),
       PAR(0.24, [a(2.6, "pranam")]), GANA("g1", 0.87, [a(3.0, "bow")])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(17, place=TRIDEV, transition="dissolve",
       cast=[BRAHMA(0.13, [a(0.4, "bless"), a(4.4, "raise_arm")]), GAN(0.39, [a(2.4, "bow"), a(6.4, "bless")]), VISH(0.64, [a(0.8, "bless")]), SHIVA(0.86, [a(1.6, "bless"), a(4.2, "raise_arm")], "left", "darshan", scale=0.9)],
       sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5))
f.shot(18, place=YAJNA, transition="glide",
       cast=[GAN(0.27, [a(0.4, "bless"), a(3.4, "raise_arm")]), MOUSE(0.16)], sfx=[{"t": 0.3, "kind": "drone_tanpura"}], camera=cam(0.5, 0.45, 0.04))
f.shot(19, place=YAJNA,
       cast=[GAN(0.27, [a(0.4, "bless")]), MOUSE(0.16)], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.45))
f.save("Ganesh Janm")
