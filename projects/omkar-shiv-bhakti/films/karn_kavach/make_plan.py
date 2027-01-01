import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Mahabharata, Vana Parva, Kundalaharana: Ganguli CCXCVIII-CCCVIII, Crit. Ed. 3.294) -------------------
# Karna's palace in Anga in the hours of his Sun worship; the text gives no river, so no ghat (lines 1-2, 4, 9-21)
ANGA = f.place("anga", "अंग का राजमहल, सूर्य पूजा का समय", sky="dawn", granth="MBh Adi CXI, Vana CCCVIII",
               set=[{"piece": "palace", "x": 0.8}, {"piece": "sunrise", "x": 0.44, "y": 0.3}, {"piece": "flowers", "count": 14}])
ANGA_DIN = f.place("anga_din", "अंग का राजमहल, दान के बाद", sky="sunrise", granth="Crit. Ed. 3.294.35-38",
                   set=[{"piece": "palace", "x": 0.8}, {"piece": "sunrise", "x": 0.16, "y": 0.3}, {"piece": "flowers", "count": 22}])
ANGA_INDRA = f.place("anga_indra", "राजमहल: कर्ण इंद्र को पहचानते हैं", sky="dusk", granth="Vana CCCVIII",
                     set=[{"piece": "palace", "x": 0.8}, {"piece": "clouds", "count": 2}, {"piece": "lightning", "at": [1.2]}])
# the field where the armour made him unbeatable (line 3)
RAN = f.place("ran", "रणभूमि", sky="kurukshetra", granth="Vana CCXCVIII", set=[{"piece": "kurukshetra"}])
# night in his chamber: Surya comes in a dream (line 5), the dream itself glows with sunrise in the window (6-8)
SHAYAN = f.place("shayan", "कर्ण का शयन कक्ष, रात", sky="chandni", granth="Vana CCXCVIII",
                 set=[{"piece": "rajmahal_inner", "time": "night"}])
SVAPNA = f.place("svapna", "स्वप्न में सूर्य देव", sky="sunrise", granth="Vana CCXCVIII-CCC",
                 set=[{"piece": "rajmahal_inner", "time": "day"}])

KARNA = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("karna", "karna", x, facing, opts, acts, **kw)
DAANI = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("karna", "karna", x, facing, {"rich": False, "held": "none", **(opts or {})}, acts, **kw)
BRAH = lambda x=0.74, acts=None, facing="left", **kw: c("brahman", "sage", x, facing, {"color": "cream", "held": "staff"}, acts, **kw)
INDRA = lambda x=0.74, acts=None, facing="left", opts=None, **kw: c("indra", "indra", x, facing, opts, acts, **kw)

f.thumb("दानवीर कर्ण")
f.shot(1, place=ANGA, title={"hindi": "कर्ण का कवच", "x": 0.22, "y": 0.14},
       cast=[KARNA(0.56, [a(0.4, "raise_arm"), a(3.2, "offer")])], camera=cam(0.55, 0.5, 0.04))
f.shot(2, place=ANGA_DIN, transition="dissolve",
       cast=[KARNA(0.5, [a(0.4, "raise_arm"), a(3.0, "nod")])], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.5, 0.45, 0.05))
f.shot(3, place=RAN, cast=[KARNA(0.27, [a(0.4, "draw_bow", dur=1.4), a(2.2, "release"), a(3.6, "plant")])],
       sfx=[{"t": 2.2, "kind": "swish"}], transition="glide", camera=cam(0.3, 0.55, 0.05))
f.shot(4, place=ANGA, cast=[KARNA(0.36, [a(0.4, "raise_arm"), a(2.6, "offer")]), c("yachak", "villager", 0.66, "left", None, [a(1.4, "walk", to=0.58, dur=1.2), a(5.2, "bow")])],
       camera=cam(0.5))
f.shot(5, place=SHAYAN, cast=[KARNA(0.36, [a(2.0, "close_eyes", dur=1)], opts={"pose": "lie", "eyes": "half"})], sfx=[{"t": 0.3, "kind": "drone_tanpura"}],
       transition="dissolve", camera=cam(0.5, 0.55, 0.05))
# 6: Surya's warning; Indra-as-brahmana seen only as a passing vision, begging (armour and earrings); "do not give the earrings"
f.shot(6, place=SVAPNA, cast=[KARNA(0.3, [a(0.4, "bow"), a(5.4, "startle")]),
       BRAH(0.74, [a(1.4, "enter_fade"), a(2.8, "offer"), a(4.6, "exit_fade")])], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.55))
f.shot(7, place=SVAPNA, cast=[KARNA(0.3, [a(0.4, "raise_arm"), a(2.6, "offer")])], camera=cam(0.4, 0.5, 0.05))
f.shot(8, place=SVAPNA, cast=[KARNA(0.3, [a(0.4, "bow"), a(4.0, "raise_arm")])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.55))
f.shot(9, place=ANGA, add=[{"piece": "birds", "count": 3, "x0": 0.3, "x1": 0.6, "y": 0.22}], transition="dissolve",
       cast=[KARNA(0.42, [a(0.4, "raise_arm"), a(2.0, "pranam"), a(3.6, "offer")])],
       sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5), thumb=True)
f.shot(10, place=ANGA, cast=[KARNA(0.36, [a(2.6, "turn")]), BRAH(1.1, [a(0.4, "walk", to=0.72, dur=2), a(3.4, "offer")])], camera=cam(0.55))
f.shot(11, place=ANGA, cast=[KARNA(0.36, [a(0.4, "offer"), a(2.8, "raise_arm")]), BRAH(0.72)], camera=cam(0.45))
f.shot(12, place=ANGA, cast=[KARNA(0.36, [a(4.6, "nod")]), BRAH(0.72, [a(0.6, "raise_arm"), a(2.2, "point", dur=1.4), a(4.0, "offer")])], sfx=[{"t": 4.6, "kind": "conch_dark"}],
       camera=cam(0.6, 0.5, 0.05))
f.shot(13, place=ANGA_INDRA, cast=[KARNA(0.36, [a(0.4, "nod"), a(2.0, "bow")]), BRAH(0.72)],
       sfx=[{"t": 1.2, "kind": "thunder"}], camera=cam(0.5, 0.5, 0.06, "push"))
f.shot(14, place=ANGA, cast=[KARNA(0.36, [a(0.2, "mood", to="smile"), a(0.4, "nod"), a(1.6, "speak", dur=2.4), a(2.4, "point", dur=1.4), a(4.2, "offer")]), BRAH(0.72, [a(5.2, "nod")])], camera=cam(0.5))
f.shot(15, place=ANGA_DIN,
       cast=[KARNA(0.36, [a(0.4, "offer"), a(1.8, "exit_fade")]), DAANI(0.36, [a(1.8, "enter_fade"), a(3.2, "offer")]), BRAH(0.72, [a(2.6, "raise_arm")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.5, 0.05))
f.shot(16, place=ANGA_DIN,
       cast=[DAANI(0.36, [a(2.4, "pranam")]), BRAH(0.72, [a(0.4, "exit_fade")]), INDRA(0.72, [a(0.6, "enter_fade"), a(2.0, "startle")])],
       sfx=[{"t": 0.5, "kind": "thunder"}], camera=cam(0.6))
f.shot(17, place=ANGA_DIN,
       cast=[DAANI(0.36, [a(3.2, "bow")]), INDRA(0.72, [a(0.4, "walk", to=0.64, dur=1.2), a(1.8, "offer")], opts={"held": "shakti"})], sfx=[{"t": 1.8, "kind": "bell"}], camera=cam(0.5))
f.shot(18, place=ANGA_DIN,
       cast=[DAANI(0.5, [a(0.4, "raise_arm"), a(3.6, "bless")], opts={"held": "shakti"})], transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05))
f.shot(19, place=ANGA, cast=[DAANI(0.4, [a(0.4, "offer"), a(3.2, "pranam")])], transition="dissolve", camera=cam(0.45))
f.shot(20, place=ANGA, cast=[DAANI(0.4, [a(0.4, "offer")]), c("yachak", "villager", 0.62, "left", None, [a(1.2, "bow")])], camera=cam(0.5))
f.shot(21, place=ANGA_DIN, add=[{"piece": "flowers", "count": 8}],
       cast=[DAANI(0.3, [a(0.4, "bow")]), c("krishna_d", "krishna", 0.62, "right", {"pose": "darshan"}, [a(0.3, "enter_fade"), a(1.2, "bless")], scale=0.9)],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5))
f.save("Karn Kavach")
