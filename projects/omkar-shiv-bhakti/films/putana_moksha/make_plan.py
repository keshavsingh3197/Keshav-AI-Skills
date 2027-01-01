import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Bhagavata 10.6): where each line happens -----------------------------------------
# 1,5-10 inside Nanda's house (10.6.4-12) | 2 Kamsa's hall in Mathura (10.6.2) | 3 on her way by night (10.6.2-4)
# 4 Gokul village by day (10.6.4) | 11-12 the edge of Gokul where her huge body fell (10.6.13-18)
# 13-14 the goshala at dusk: the cow's tail, cow-dust (10.6.19-29) | 15-16 her pyre outside Gokul at night (10.6.33-34)
# 17 Shuka tells it to Parikshit on the Ganga bank (SB 1.19; 10.6.35-38) | 18 the Yamuna at dusk | 19-20 the Yamuna at dawn
NAND_GHAR = f.place("nand_ghar", "नंद बाबा का घर", sky="court", granth="SB 10.6.4-12", set=[{"piece": "vidura_house", "time": "day"}])
KANSA_SABHA = f.place("kansa_sabha", "मथुरा, कंस की सभा", sky="asur_hall", granth="SB 10.6.2", set=[{"piece": "asur_hall"}])
MARG = f.place("marg", "रात का वन मार्ग", sky="chandni", granth="SB 10.6.2-4", set=[{"piece": "forest_deep", "night": True}])
GOKUL = f.place("gokul", "गोकुल गाँव", sky="subah", granth="SB 10.6.4", set=[{"piece": "vraj_gokul", "time": "day"}])
GOKUL_BAHAR = f.place("gokul_bahar", "गोकुल का छोर, जहाँ पूतना गिरी", sky="naya_din", granth="SB 10.6.13-18", set=[{"piece": "vraj_gokul", "time": "day"}])
GOSHALA = f.place("goshala", "गोशाला, सांझ", sky="sanjh", granth="SB 10.6.19-29", set=[{"piece": "vraj_gokul", "time": "dusk"}])
CHITA = f.place("chita", "गोकुल के बाहर, रात की चिता", sky="chandni", granth="SB 10.6.33-34",
                set=[{"piece": "vraj_gokul", "time": "night"}, {"piece": "fire", "x": 0.55, "scale": 1.6}, {"piece": "smoke"}])
GANGA = f.place("ganga", "गंगा तट, शुकदेव जी और परीक्षित", sky="naya_din", granth="SB 1.19; 10.6.35-38", set=[{"piece": "ganga_ghat", "time": "day"}])
YAMUNA_SANJH = f.place("yamuna_sanjh", "यमुना तट, सांझ", sky="sanjh", set=[{"piece": "yamuna_bank", "time": "dusk"}])
YAMUNA_BHOR = f.place("yamuna_bhor", "यमुना तट, भोर", sky="subah", set=[{"piece": "yamuna_bank", "time": "day"}])

KANSA = lambda x=0.72, acts=None, facing="left", **kw: c("kansa", "king", x, facing, {"color": "black", "headwear": "crown", "beard": "short", "held": "sword"}, acts, **kw)
PUT = lambda x=0.35, acts=None, facing="right", **kw: c("putana", "woman", x, facing, {"color": "terracotta", "held": "none"}, acts, **kw)
RAKS = lambda x=0.5, acts=None, facing="right", **kw: c("putana_r", "rakshasa", x, facing, None, acts, **kw)
BABY = lambda x=0.5, acts=None, facing="left", **kw: c("baby", "krishna", x, facing, {"held": "none"}, acts, **{"scale": 0.45, **kw})
CARRY = lambda x, acts=None, **kw: c("baby", "krishna", x, "left", {"held": "none"}, acts, **{"scale": 0.45, **kw})  # lifted by Putana (carry)
HOLD = lambda t=0.1: a(t, "carry", dur=0.6, **{"with": "baby"})
KAN = lambda x=0.6, acts=None, facing="left", **kw: c("kanha", "krishna", x, facing, {"held": "none"}, acts, **{"scale": 0.78, **kw})
KAND = lambda acts=None, **kw: c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, acts, **{"scale": 0.9, **kw})
YASH = lambda x=0.6, acts=None, facing="left", **kw: c("yashoda", "yashoda", x, facing, None, acts, **kw)
ROH = lambda x=0.78, acts=None, facing="left", **kw: c("rohini", "woman", x, facing, {"color": "ochre"}, acts, **kw)
GOPI = lambda i, x, color, acts=None, facing="right", **kw: c(i, "woman", x, facing, {"color": color, "held": "none"}, acts, **kw)
NAND = lambda x=0.2, acts=None, facing="right", **kw: c("nand", "villager", x, facing, {"beard": "full", "color": "ochre", "held": "staff"}, acts, **kw)

f.thumb("पूतना मोक्ष")
f.shot(1, place=NAND_GHAR, title={"hindi": "पूतना मोक्ष"}, cast=[PUT(0.3, [a(0.6, "enter_fade"), a(3.6, "bow")]), BABY(0.56, [a(1.2, "bless"), a(4.2, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.42, 0.5, 0.04))
f.shot(2, place=KANSA_SABHA, cast=[RAKS(0.24, [a(1.8, "bow")]), KANSA(0.74, [a(0.2, "mood", to="angry"), a(0.4, "raise_arm"), a(2.4, "point", dur=1.4), a(4.2, "raise_arm")])],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.55, 0.5, 0.05))
f.shot(3, place=MARG, cast=[RAKS(0.45, [a(0.3, "exit_fade")]), PUT(0.45, [a(1.0, "enter_fade"), a(3.0, "raise_arm")])],
       transition="glide", sfx=[{"t": 0.6, "kind": "slit_riser"}], camera=cam(0.45, 0.5, 0.05))
f.shot(4, place=GOKUL, cast=[PUT(-0.1, [a(0.3, "walk", to=0.5, dur=2.6), a(3.2, "offer")])], transition="glide", sfx=[{"t": 0.3, "kind": "ghungroo"}],
       camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(5, place=NAND_GHAR, cast=[PUT(0.27, [a(0.4, "offer"), a(3.6, "offer")]), YASH(0.58, [a(1.2, "startle")]), ROH(0.76, [a(1.8, "startle"), a(4.2, "pranam")])],
       transition="glide", camera=cam(0.5))
f.shot(6, place=NAND_GHAR, cast=[PUT(0.3, [a(0.6, "carry", dur=1.0, **{"with": "baby"}), a(3.6, "raise_arm")]), CARRY(0.5), YASH(0.74, [a(2.2, "nod")])], camera=cam(0.45, 0.55, 0.05))
f.shot(7, place=NAND_GHAR, cast=[PUT(0.4, [HOLD(), a(3.4, "raise_arm")]), CARRY(0.46)],
       sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.45, 0.5, 0.06, "push"))
# 8 the Lord knew all: seeing her come, he had already closed his eyes
f.shot(8, place=NAND_GHAR, cast=[c("baby", "krishna", 0.66, "left", {"held": "none", "eyes": "closed"}, [a(4.4, "bless")], scale=0.45),
       PUT(0.1, [a(0.4, "walk", to=0.42, dur=3.2), a(5.8, "offer")])],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "bansuri", "end": 6.0}], camera=cam(0.55, 0.5, 0.06))
f.shot(9, place=NAND_GHAR, cast=[PUT(0.45, [HOLD(), a(1.0, "mood", to="fear"), a(2.4, "stagger"), a(4.2, "startle")]), CARRY(0.5)],
       sfx=[{"t": 1.4, "kind": "thunder"}], camera=cam(0.45, 0.5, 0.05))
f.shot(10, place=NAND_GHAR, cast=[PUT(0.45, [HOLD(), a(0.3, "mood", to="fear"), a(1.6, "stagger"), a(3.4, "startle")]), CARRY(0.5)],
       sfx=[{"t": 0.3, "kind": "storm_wind"}], camera=cam(0.5, 0.5, 0.06, "push"))
f.shot(11, place=GOKUL_BAHAR, add=[{"piece": "dust", "x": 0.5, "y": 0.722, "at": 3.4}],
       cast=[RAKS(0.5, [a(0.3, "enter_fade"), a(1.6, "startle"), a(3.2, "exit_fade")], scale=1.5)],
       transition="glide", sfx=[{"t": 3.4, "kind": "thud"}], camera=cam(0.5, 0.45, 0.04))
f.shot(12, place=GOKUL_BAHAR, cast=[GOPI("g1", -0.1, "ochre", [a(0.3, "walk", to=0.3, dur=2.0), a(2.6, "carry", dur=1.0, **{"with": "baby"})]),
       GOPI("g2", -0.25, "indigo", [a(0.5, "walk", to=0.16, dur=2.0), a(4.2, "raise_arm")]), BABY(0.52, [a(1.2, "raise_arm")])],
       transition="dissolve", camera=cam(0.4))
f.shot(13, place=GOSHALA, cast=[GOPI("g1", 0.18, "ochre", [a(0.4, "offer"), a(3.0, "offer")]), GOPI("g2", 0.32, "indigo", [a(1.4, "offer"), a(4.4, "pranam")]), BABY(0.5, [a(2.2, "nod")]),
       c("cow1", "cow", 0.74, "left", {"coat": "white"}, [a(4.2, "bow")])], transition="glide", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.45))
f.shot(14, place=GOSHALA, cast=[YASH(0.3, [a(0.4, "pranam"), a(1.6, "bow"), a(4.6, "raise_arm")], "right"), BABY(0.56, [a(3.0, "bless")])],
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.0}], camera=cam(0.45, 0.55, 0.05))
f.shot(15, place=CHITA, cast=[NAND(0.22, [a(0.4, "walk", to=0.3, dur=1.2), a(2.0, "startle"), a(4.2, "raise_arm")]), GOPI("g1", 0.8, "ochre", [a(2.8, "offer")], "left")],
       transition="dissolve", camera=cam(0.45))
f.shot(16, place=CHITA, cast=[BABY(0.27, [a(0.4, "bless"), a(3.0, "raise_arm")], "right")], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.4, 0.5, 0.05))
f.shot(17, place=GANGA, cast=[c("shukdev", "sage", 0.27, "right", {"held": "none"}, [a(0.4, "raise_arm"), a(1.4, "speak", dur=2.4), a(4.2, "bless")]),
       c("parikshit", "king", 0.74, "left", {"held": "none", "color": "cream"}, [a(1.2, "pranam"), a(3.6, "bow")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.35, 0.5, 0.05))
f.shot(18, place=YAMUNA_SANJH, cast=[GOPI("g3", 0.27, "white", [a(0.4, "offer"), a(2.8, "pranam"), a(4.2, "bow")]),
       KAN(0.7, [a(0.2, "mood", to="smile"), a(1.8, "bless"), a(5.6, "raise_arm")])], transition="glide", sfx=[{"t": 0.3, "kind": "bansuri", "end": 6.0}], camera=cam(0.45), thumb=True)
f.shot(19, place=YAMUNA_BHOR, cast=[KAND([a(0.3, "enter_fade"), a(2.6, "bless")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5, 0.42))
f.shot(20, place=YAMUNA_BHOR, cast=[YASH(0.22, [a(0.4, "pranam")], "right"), KAND([a(0.3, "bless")]), GOPI("g3", 0.78, "white", [a(0.6, "pranam")], "left")],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.04))
f.save("Putana Moksha")
