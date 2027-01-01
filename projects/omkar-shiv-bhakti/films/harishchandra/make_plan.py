import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Markandeya Purana, Pargiter cantos VII-VIII) ----------------------------------------------------------
# Ayodhya: the king famed for truth (1-2), the court where he gives the kingdom (4-5), leaving the palace at dusk (6),
# home again at the end (19)
DWAR = f.place("ayodhya_dwar", "अयोध्या का राजद्वार", sky="bhor", granth="MarkP VIII.249-261",
               set=[{"piece": "palace_gate", "time": "sun", "name": "अयोध्या"}])
SABHA = f.place("sabha", "अयोध्या की राजसभा", sky="court", granth="MarkP VII.29-40",
                set=[{"piece": "ram_court", "name": "अयोध्या"}])
VIDA = f.place("vida", "राजद्वार, संध्या: सब दान के बाद", sky="chandni", granth="MarkP VII.35-37",
               set=[{"piece": "palace_gate", "time": "moon", "name": False}])
# the forest where the king, out hunting, angered Vishvamitra (3)
MRIGAYA = f.place("mrigaya", "शिकार का वन", sky="naya_din", granth="MarkP VII.4-31", set=[{"piece": "forest_deep"}])
# Kashi (Benares) on the Ganga: arrival and the sale of queen and son (7-8)
KASHI = f.place("kashi", "काशी, गंगा घाट", sky="naya_din", granth="MarkP VIII.3-66", set=[{"piece": "ganga_ghat", "time": "day"}])
# the Benares burning-ground by the river outside the city: watch by dusk and night, the gods at dawn (9-10, 12-18)
SHMASHAN = f.place("shmashan", "काशी का श्मशान, नदी तट", sky="dusk", granth="MarkP VIII.80-127",
                   set=[{"piece": "river", "y": 0.62}, {"piece": "city_gate", "x": 0.88}, {"piece": "fire", "x": 0.58, "scale": 1.6}, {"piece": "smoke"},
                        {"piece": "torch", "x": 0.08}])
SHMASHAN_RAAT = f.place("shmashan_raat", "श्मशान, रात", sky="night", granth="MarkP VIII.171-231",
                        set=[{"piece": "river", "y": 0.62}, {"piece": "city_gate", "x": 0.88}, {"piece": "fire", "x": 0.58, "scale": 1.6}, {"piece": "smoke"},
                             {"piece": "ground_mist"}, {"piece": "stars"}])
SHMASHAN_DEV = f.place("shmashan_dev", "श्मशान पर देवता प्रकट", sky="sunrise", granth="MarkP VIII.231-241",
                       set=[{"piece": "river", "y": 0.62}, {"piece": "city_gate", "x": 0.88}, {"piece": "sunrise", "x": 0.5, "y": 0.34},
                            {"piece": "flowers", "count": 20}])
# the boy, gathering in the woods, is bitten (11)
VAN = f.place("van", "वन का किनारा", sky="day", granth="MarkP VIII.171-172",
              set=[{"piece": "hut", "x": 0.86, "scale": 1.2}, {"piece": "banyan", "x": 0.12, "scale": 0.8}, {"piece": "flowers", "count": 10}])
# Narayana, on whom they meditated (20)
KSHIR = f.place("kshir", "क्षीर सागर", sky="kshir", set=[{"piece": "kshir_sagar"}, {"piece": "flowers", "count": 20}])

# Harishchandra: the king, then (from line 7) the same man in plain dress
HARI = lambda x=0.4, acts=None, facing="right", **kw: c("harish", "king", x, facing, {"color": "indigo", "held": "none"}, acts, **kw)
HARIP = lambda x=0.4, acts=None, facing="right", **kw: c("harish_plain", "man", x, facing, {"costume": "dhoti", "color": "brown", "headwear": "none", "beard": "short", "held": "staff"}, acts, **kw)
DHARMA = lambda x=0.4, acts=None, facing="right", **kw: c("dharma", "king", x, facing, {"color": "white", "headwear": "crown", "held": "none"}, acts, **kw)
INDRA = lambda x=0.6, acts=None, facing="left", **kw: c("indra", "indra", x, facing, None, acts, **kw)
VISH = lambda x=0.3, acts=None, facing="right", **kw: c("vishvamitra", "sage", x, facing, {"color": "ochre", "held": "staff"}, acts, **kw)
RANI = lambda x=0.6, acts=None, facing="left", **kw: c("shaibya", "queen", x, facing, {"color": "teal", "held": "none"}, acts, **kw)
RANIP = lambda x=0.6, acts=None, facing="left", **kw: c("shaibya_plain", "woman", x, facing, {"color": "cream", "headwear": "veil", "held": "none"}, acts, **kw)
ROHIT = lambda x=0.5, acts=None, facing="right", **kw: c("rohit", "boy", x, facing, {"color": "ochre", "held": "none"}, acts, **kw)
ROHIT_LIE = lambda x=0.5, acts=None, **kw: c("rohit", "boy", x, "right", {"color": "ochre", "held": "none", "pose": "lie"}, acts, **kw)
DOM = lambda x=0.72, acts=None, facing="left", **kw: c("keeper", "man", x, facing, {"costume": "dhoti", "color": "black", "beard": "full", "headwear": "turban", "held": "none"}, acts, **kw)

f.thumb("सत्यवादी हरिश्चंद्र")
f.shot(1, place=DWAR, title={"hindi": "सत्यवादी हरिश्चंद्र", "x": 0.24, "y": 0.14}, cast=[HARI(0.5, [a(0.4, "offer"), a(3.2, "raise_arm")])], camera=cam(0.42, 0.5, 0.04))
f.shot(2, place=DWAR, cast=[HARI(0.27, [a(0.4, "raise_arm"), a(4.2, "bless")]),
       c("praja", "villager", 0.79, "left", None, [a(1.4, "pranam"), a(3.0, "bow")])], transition="glide", camera=cam(0.4, 0.55, 0.05))
f.shot(3, place=MRIGAYA,
       cast=[c("harish", "king", 0.3, "right", {"color": "indigo", "held": "dhanush"}, [a(0.3, "draw_bow", dur=1.0), a(4.2, "bow")]),
             VISH(1.1, [a(0.6, "walk", to=0.68, dur=1.8), a(2.6, "startle"), a(3.2, "point", dur=1.4), a(5.2, "raise_arm")], "left")],
       transition="glide", sfx=[{"t": 2.6, "kind": "drums_low"}], camera=cam(0.48, 0.5, 0.04))
f.shot(4, place=SABHA, cast=[HARI(0.8, [a(0.4, "offer"), a(2.6, "bow")], "left"), VISH(0.3, [a(1.6, "nod")])], transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.75, 0.55, 0.05))
f.shot(5, place=SABHA, cast=[VISH(0.3, [a(0.4, "raise_arm"), a(2.6, "offer")]), HARI(0.8, [a(3.4, "pranam")], "left")], transition="dissolve", camera=cam(0.3, 0.55, 0.05))
f.shot(6, place=VIDA, cast=[HARI(0.62, [a(0.4, "walk", to=0.45, dur=2.4), a(3.0, "close_eyes", dur=1.2)], "left")],
       sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.5, 0.5, 0.05, "push"))
f.shot(7, place=KASHI, cast=[ROHIT(-0.05, [a(0.5, "walk", to=0.38, dur=3.4)]), RANIP(-0.15, [a(0.4, "walk", to=0.24, dur=3.4)], "right"),
       HARIP(0.05, [a(0.3, "walk", to=0.55, dur=3.4), a(4.2, "raise_arm")])], sfx=[{"t": 0.3, "kind": "tabla"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(8, place=KASHI, cast=[HARIP(0.22, [a(1.8, "close_eyes", dur=1.0), a(3.0, "offer")]), RANIP(0.42, [a(0.3, "speak", dur=1.6), a(0.8, "pranam"), a(4.4, "turn"), a(5.0, "walk", to=1.15, dur=2.2)], "left"),
             ROHIT(0.54, [a(4.6, "turn"), a(5.2, "walk", to=1.25, dur=2.2)], "left"),
             c("brahman", "sage", 0.76, "left", {"color": "cream", "beard": "short", "held": "none"}, [a(2.4, "offer"), a(3.8, "point", dur=1.0), a(4.6, "turn"), a(4.8, "walk", to=1.12, dur=2.0)])],
       camera=cam(0.45))
f.shot(9, place=SHMASHAN, cast=[HARIP(0.3, [a(0.4, "walk", to=0.36, dur=1.2), a(2.0, "bow")]), DOM(0.78, [a(3.2, "offer"), a(4.6, "nod")])], camera=cam(0.5))
f.shot(10, place=SHMASHAN_RAAT, transition="dissolve", cast=[HARIP(0.15, [a(0.4, "walk", to=0.36, dur=2.6), a(4.2, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.0}], camera=cam(0.4, 0.5, 0.04, "push"))
f.shot(11, place=VAN,
       cast=[ROHIT(0.38, [a(0.4, "walk", to=0.42, dur=0.8), a(1.8, "startle")]), c("nag", "snake", 0.62, "left", None, [a(0.6, "enter_fade"), a(3.4, "exit_fade")], scale=1.0)],
       sfx=[{"t": 1.8, "kind": "conch_dark"}], camera=cam(0.5))
f.shot(12, place=SHMASHAN_RAAT, cast=[ROHIT_LIE(0.4), RANIP(-0.1, [a(0.4, "walk", to=0.22, dur=2.4), a(3.0, "weep", dur=2.2)], "right")],
       sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.35, 0.55, 0.05))
f.shot(13, place=SHMASHAN_RAAT, cast=[ROHIT_LIE(0.4), RANIP(0.22, [a(1.6, "pranam")], "right"), HARIP(0.8, [a(0.4, "startle"), a(3.4, "raise_arm"), a(5.6, "close_eyes", dur=1)], "left")],
       camera=cam(0.6, 0.5, 0.04))
f.shot(14, place=SHMASHAN_RAAT, cast=[ROHIT_LIE(0.4), RANIP(0.22, [a(0.4, "weep", dur=2.4), a(3.4, "raise_arm")], "right"), HARIP(0.8, [a(0.6, "weep", dur=2.4)], "left")],
       camera=cam(0.25, 0.5, 0.06, "push"))
f.shot(15, place=SHMASHAN_RAAT, cast=[ROHIT_LIE(0.4), RANIP(0.22, [a(2.6, "pranam"), a(4.8, "kneel", dur=1.0), a(6.2, "close_eyes", dur=1.2)], "right"),
             HARIP(0.8, [a(0.4, "offer"), a(1.8, "bow"), a(3.6, "pranam"), a(4.4, "kneel", dur=1.0), a(5.8, "close_eyes", dur=1.2)], "left")],
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 7.0}], camera=cam(0.5, 0.5, 0.05, "push"))
f.shot(16, place=SHMASHAN_DEV, transition="slit", thumb=True, cast=[DHARMA(0.36, [a(0.4, "enter_fade"), a(2.6, "bless")], "right"), INDRA(0.6, [a(0.8, "enter_fade"), a(3.2, "raise_arm")], "left"), RANIP(0.2, [a(1.4, "bow")], "right"),
       HARIP(0.8, [a(1.6, "bow")], "left")], sfx=[{"t": 0.3, "kind": "conch"}, {"t": 2.6, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04))
f.shot(17, place=SHMASHAN_DEV, cast=[DHARMA(0.3, [a(0.4, "bless"), a(2.4, "speak", dur=2)]), INDRA(0.52, [a(1.0, "speak", dur=1.2), a(4.6, "bless")], "right"), HARIP(0.78, [a(1.6, "pranam"), a(5.6, "bow")], "left")],
       camera=cam(0.5))
f.shot(18, place=SHMASHAN_DEV, cast=[ROHIT_LIE(0.45, [a(0.5, "sit_up", dur=1.2), a(2.2, "stand", dur=1)]),
       RANIP(0.2, [a(1.6, "raise_arm")], "right"), HARIP(0.78, [a(2.6, "raise_arm")], "left")], sfx=[{"t": 0.5, "kind": "bell"}], camera=cam(0.45, 0.55, 0.05))
f.shot(19, place=DWAR,
       cast=[HARI(0.3, [a(0.4, "raise_arm"), a(3.0, "bless")]), ROHIT(0.47, [a(1.6, "bow")], "left"), RANI(0.62, [a(1.0, "pranam")])], transition="dissolve", camera=cam(0.45, 0.5, 0.04))
f.shot(20, place=KSHIR, cast=[c("narayan", "vishnu", 0.5, "right", {"pose": "darshan"}, [a(0.4, "enter_fade"), a(2.4, "bless")], scale=0.9)],
       sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.42, 0.04))
f.save("Satyavadi Harishchandra")
