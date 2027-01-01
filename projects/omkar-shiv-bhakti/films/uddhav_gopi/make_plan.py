import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Bhagavata 10.46-47): where each line happens ------------------------------------
# 1,5 Vraj at sunset as the cows come home (10.46.8-9) | 2-4 Krishna's chamber in Mathura (10.46.1-6)
# 6 Nanda's house at night (10.46.14-28) | 7 Nanda's door at dawn, the gold chariot (10.46.44-47)
# 8-10 the gopis take Uddhava aside by the Yamuna, the bee (10.47.9-21) | 11-14 the same bank at dusk (10.47.53-63)
# 15-16 the Vraj path where the gopis walk (10.47.61) | 17 back in Mathura, by day (10.47.64-69)
# 18-19 the teaching: Krishna on the moonlit Yamuna bank
VRAJ_SANJH = f.place("vraj_sanjh", "ब्रज, सांझ, गायें लौटतीं", sky="sanjh", granth="SB 10.46.8-9", set=[{"piece": "vraj_gokul", "time": "dusk"}])
MATHURA = f.place("mathura", "मथुरा, श्री कृष्ण का कक्ष", sky="court", granth="SB 10.46.1-6", set=[{"piece": "rajmahal_inner", "time": "dusk"}])
MATHURA_DIN = f.place("mathura_din", "मथुरा, लौटकर", sky="court", granth="SB 10.47.64-69", set=[{"piece": "rajmahal_inner", "time": "day"}])
NAND_GHAR = f.place("nand_ghar", "नंद बाबा का घर, रात", sky="court", granth="SB 10.46.14-28", set=[{"piece": "vidura_house", "time": "night"}])
NAND_DWAR = f.place("nand_dwar", "नंद द्वार, भोर", sky="bhor", granth="SB 10.46.44-47", set=[{"piece": "vraj_gokul", "time": "day"}])
YAMUNA = f.place("yamuna", "यमुना तट, गोपियाँ", sky="subah", granth="SB 10.47.9-21", set=[{"piece": "yamuna_bank", "time": "day"}])
YAMUNA_SANJH = f.place("yamuna_sanjh", "यमुना तट, सांझ", sky="sanjh", granth="SB 10.47.53-63", set=[{"piece": "yamuna_bank", "time": "dusk"}])
VRAJ_PATH = f.place("vraj_path", "ब्रज की गली, लता और धूल", sky="subah", granth="SB 10.47.61", set=[{"piece": "vraj_gokul", "time": "day"}])
YAMUNA_CHANDNI = f.place("yamuna_chandni", "चाँदनी में यमुना", sky="chandni", set=[{"piece": "yamuna_bank", "time": "night"}])
KR = lambda x=0.3, acts=None, facing="right", opts=None, **kw: c("krishna", "krishna", x, facing, opts, acts, **kw)
KR_D = lambda x=0.5, acts=None, **kw: c("krishna", "krishna", x, "right", {"pose": "darshan"}, acts, **kw)
UD = lambda x=0.7, acts=None, facing="left", held="scroll", **kw: c("uddhav", "king", x, facing, {"color": "cream", "held": held}, acts, **{"rides": None, **kw})
NANDA = lambda x=0.62, acts=None, facing="left", **kw: c("nanda", "villager", x, facing, {"color": "ochre", "beard": "full", "mood": "sad"}, acts, **kw)
YASH = lambda x=0.82, acts=None, facing="left", **kw: c("yashoda", "yashoda", x, facing, None, acts, **kw)
GOPI_C = {"g1": "oxblood", "g2": "terracotta", "g3": "indigo"}
GOPI = lambda id_, x, acts=None, facing="right", **kw: c(id_, "woman", x, facing, {"color": GOPI_C[id_]}, acts, **kw)

f.thumb("उद्धव और गोपियाँ")
f.shot(1, place=VRAJ_SANJH, title={"hindi": "उद्धव और गोपियाँ"}, cast=[GOPI("g1", 0.2, [a(0.6, "raise_arm")]), GOPI("g2", 0.36, [a(4.4, "raise_arm")]),
       UD(0.62, [a(0.4, "bow"), a(2.6, "pranam")])], sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.4, 0.5, 0.04))
f.shot(2, place=MATHURA, cast=[KR(0.6, [a(0.4, "walk", to=0.45, dur=2), a(4.2, "offer")], "left")], transition="glide",
       sfx=[{"t": 0.4, "kind": "bansuri"}], camera=cam(0.45, 0.5, 0.05, "push"))
f.shot(3, place=MATHURA, cast=[KR(0.3, [a(0.4, "raise_arm"), a(4.4, "bless")]), UD(1.1, [a(0.8, "walk", to=0.68, dur=2.2), a(3.2, "pranam")])], camera=cam(0.5))
f.shot(4, place=MATHURA, cast=[KR(0.3, [a(0.4, "raise_arm"), a(1.6, "speak", dur=2), a(4.4, "offer")]), UD(0.68, [a(2.6, "bow")])], camera=cam(0.4))
f.shot(5, place=VRAJ_SANJH,
       cast=[UD(-0.5, [a(0.3, "walk", to=0.5, dur=3.2)], "right", rides="rath", mount_opts={"driver": "none"})], transition="glide", sfx=[{"t": 0.3, "kind": "tabla"}],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(6, place=NAND_GHAR, cast=[UD(0.3, [a(2.4, "offer")], "right"), NANDA(0.6, [a(0.4, "bow")]), YASH(0.8, [a(1.0, "weep", dur=2.6)])],
       sfx=[{"t": 0.4, "kind": "sarangi"}], camera=cam(0.6))
f.shot(7, place=NAND_DWAR, cast=[GOPI("g1", 0.28, [a(0.4, "startle")]), GOPI("g2", 0.44, [a(1.4, "point", dur=1.2), a(4.2, "walk", to=0.48, dur=1)]),
       c("rath", "rath", 0.8, "left", {"driver": "none"}, mount_opts={"driver": "none"})], camera=cam(0.55))
f.shot(8, place=YAMUNA,
       cast=[GOPI("g2", 0.35, [a(0.4, "raise_arm"), a(1.6, "point", dur=1.4), a(3.4, "speak", dur=1.4), a(5.2, "offer")]), c("bhramar", "bee", 0.62, "left", {"path": [[0.56, 0.42], [0.72, 0.36], [0.66, 0.5]], "loop": 3.2})], transition="dissolve", sfx=[{"t": 0.4, "kind": "sarangi"}],
       camera=cam(0.45, 0.55, 0.05, "push"))
f.shot(9, place=YAMUNA, cast=[GOPI("g1", 0.14), GOPI("g2", 0.3, [a(2.8, "nod")]), GOPI("g3", 0.46), UD(0.72, [a(0.4, "raise_arm"), a(1.6, "speak", dur=2.2), a(4.2, "raise_arm")])],
       transition="glide", camera=cam(0.6))
f.shot(10, place=YAMUNA, cast=[GOPI("g1", 0.14, [a(0.4, "offer"), a(1.4, "speak", dur=2)]), GOPI("g2", 0.3, [a(2.4, "bow")]), GOPI("g3", 0.46, [a(4.2, "raise_arm")]),
       UD(0.72, [a(3.4, "nod")])], camera=cam(0.3))
f.shot(11, place=YAMUNA_SANJH, cast=[GOPI("g1", 0.14, [a(2.0, "bow")]), GOPI("g2", 0.3, [a(2.4, "bow")]), GOPI("g3", 0.46, [a(4.2, "raise_arm")]),
       KR(0.74, [a(0.4, "enter_fade")], "left", layer=1)], sfx=[{"t": 0.4, "kind": "bansuri"}], camera=cam(0.5))
f.shot(12, place=YAMUNA_SANJH, cast=[GOPI("g1", 0.14, [a(7.4, "bow")]), GOPI("g2", 0.3, [a(3.0, "nod")]), GOPI("g3", 0.46),
       UD(0.72, [a(0.3, "mood", to="smile"), a(0.8, "bow"), a(2.4, "sing", dur=2.6), a(5.4, "pranam")], held="none")], transition="slit",
       sfx=[{"t": 0.4, "kind": "slit_riser"}, {"t": 2.2, "kind": "bell"}], camera=cam(0.6, 0.55, 0.05, "push"))
f.shot(13, place=YAMUNA_SANJH, cast=[GOPI("g1", 0.14), GOPI("g2", 0.3), GOPI("g3", 0.46, [a(3.0, "nod")]),
       UD(0.72, [a(0.4, "raise_arm"), a(1.4, "speak", dur=1.6), a(4.2, "bow")], held="none")], camera=cam(0.6))
# 14 Uddhava praises the gopis: only their birth is fruitful, what use even being Brahma
f.shot(14, place=YAMUNA_SANJH, cast=[GOPI("g1", 0.14, [a(4.6, "bow")]), GOPI("g2", 0.3, [a(4.2, "bow")]), GOPI("g3", 0.46, [a(5.0, "bow")]),
       UD(0.72, [a(0.4, "speak", dur=2), a(2.8, "pranam"), a(5.4, "bow")], held="none")], sfx=[{"t": 0.6, "kind": "bansuri"}], camera=cam(0.6, 0.5, 0.05, "push"))
f.shot(15, place=VRAJ_PATH,
       cast=[UD(0.5, [a(0.4, "bow"), a(2.6, "raise_arm")], "right", held="none")], camera=cam(0.5, 0.55, 0.05, "push"))
f.shot(16, place=VRAJ_PATH, add=[{"piece": "dust", "x": 0.35, "y": 0.722, "at": 1.4}],
       cast=[GOPI("g1", -0.1, [a(0.3, "walk", to=0.36, dur=2.4)]), GOPI("g2", -0.3, [a(0.5, "walk", to=0.16, dur=2.4)]), UD(0.76, [a(2.4, "bow")], held="none")],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
# 17 after many months in Vraja he returns to Mathura and tells the Lord of Vraja's love
f.shot(17, place=MATHURA_DIN, cast=[UD(-0.1, [a(0.4, "walk", to=0.34, dur=2.2), a(2.8, "speak", dur=1.6), a(4.6, "offer"), a(6.2, "bow")], "right", held="none"),
       KR(0.7, [a(3.6, "nod")], "left")], transition="dissolve", camera=cam(0.55))
f.shot(18, place=YAMUNA_CHANDNI, cast=[KR_D(0.5, [a(0.4, "bless"), a(4.2, "bless")])],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04, "rise"), thumb=True)
f.shot(19, place=YAMUNA_CHANDNI,
       cast=[GOPI("g1", 0.16, [a(0.5, "pranam")]), GOPI("g2", 0.3, [a(0.7, "pranam")]), KR_D(0.5), UD(0.78, [a(0.4, "bow")], held="none")],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.save("Uddhav Gopi")
