import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Ramcharitmanas, Bala 125-138): where each line happens ----------------------------
# 1,5 the Himalaya by the Ganga (1.125) | 2,4 the holy cave in the Himalaya (1.125-126) | 3 Indra's Amaravati (1.125)
# 6a Kailash (1.127) | 6b-7 Kshira sagara, the Lord on Shesha (1.128-129) | 8-11 the maya city on the way (1.129-132)
# 12-13 the svayamvara hall (1.133-135) | 14 a lotus pool, his face in the water (1.135)
# 15-17 on the road, where the Lord meets him (1.136-138) | 18-19 Vaikuntha
HIMALAYA = f.place("himalaya", "हिमालय, गंगा तट", sky="snow", granth="Manas 1.125", set=[{"piece": "himalaya"}, {"piece": "river"}, {"piece": "clouds", "count": 3}])
GUFA = f.place("gufa", "हिमगिरि की पावन गुफा", sky="cave", granth="Manas 1.125-126", set=[{"piece": "cave"}])
SWARGA = f.place("swarga", "इंद्र की अमरावती", sky="swarga", granth="Manas 1.125", set=[{"piece": "swarga"}])
KAILASH = f.place("kailash", "कैलाश", sky="kailash", granth="Manas 1.127", set=[{"piece": "kailash", "x": 0.5}, {"piece": "clouds", "count": 2}])
KSHIR = f.place("kshir", "क्षीर सागर", sky="kshir", granth="Manas 1.128-129", set=[{"piece": "milk_ocean", "y": 0.8}, {"piece": "clouds", "count": 2}])
NAGAR = f.place("nagar", "माया का सुंदर नगर", sky="day", granth="Manas 1.129-132",
                set=[{"piece": "palace", "x": 0.84}, {"piece": "city_gate", "x": 0.14}, {"piece": "banner", "x": 0.5}, {"piece": "flowers", "count": 12}])
SVAYAMVAR = f.place("svayamvar", "स्वयंवर सभा", sky="court", granth="Manas 1.133-135", set=[{"piece": "rajmahal_inner", "time": "day"}])
SAROVAR = f.place("sarovar", "कमल सरोवर", sky="lotus", granth="Manas 1.135", set=[{"piece": "lotus_lake", "y": 0.8}, {"piece": "hills"}, {"piece": "reeds"}])
PANTH = f.place("panth", "मार्ग में प्रभु से भेंट", sky="naya_din", granth="Manas 1.136-138", set=[{"piece": "forest_deep"}])
VAIKUNTH = f.place("vaikunth", "वैकुंठ", sky="vaikuntha", set=[{"piece": "clouds", "count": 4}, {"piece": "milk_ocean", "y": 0.86}, {"piece": "flowers", "count": 16}])
SHESH = lambda acts=None: c("shesha", "sheshnag5", 0.46, "left", None, acts, y=0.86, scale=0.9, layer=0)
NARAD = lambda x=0.3, acts=None, facing="right", opts=None, **kw: c("narad", "narad", x, facing, opts, acts, **kw)
KAMA = lambda x=0.3, acts=None, facing="right", **kw: c("kama", "kamdev", x, facing, None, acts, **kw)
INDRA = lambda x=0.3, acts=None, facing="right", **kw: c("indra", "indra", x, facing, None, acts, **kw)
SHIV = lambda x=0.7, acts=None, facing="left", **kw: c("shiva", "shiva", x, facing, {"pose": "darshan"}, acts, **kw)
VISH = lambda x=0.65, acts=None, facing="left", pose="darshan", **kw: c("vishnu", "vishnu", x, facing, {"pose": pose}, acts, **kw)
KUMARI = lambda x=0.6, acts=None, facing="left", **kw: c("kumari", "queen", x, facing, {"color": "terracotta", "held": "none"}, acts, **kw)
GANA = lambda id_, x, acts=None, facing="right", color="black", **kw: c(id_, "sage", x, facing, {"held": "none", "beard": "short"}, acts, **kw)  # two Rudraganas dressed as brahmanas (Manas 1.133)
RAJA = lambda id_, x, color, acts=None, facing="right", **kw: c(id_, "king", x, facing, {"color": color, "held": "none"}, acts, **{"scale": 0.88, **kw})

f.thumb("नारद मोह")
f.shot(1, place=HIMALAYA, title={"hindi": "नारद मोह"},
       cast=[NARAD(0.1, [a(0.4, "walk", to=0.34, dur=2.6), a(4.2, "raise_arm")])], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.35, 0.5, 0.04))
f.shot(2, upto="नारद", place=HIMALAYA, cast=[NARAD(0.3, [a(0.3, "walk", to=0.6, dur=2.2)])], transition="dissolve", camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(2, place=GUFA, cast=[NARAD(0.27, [a(0.3, "bow"), a(1.2, "close_eyes", dur=1.4), a(2.8, "bless")], opts={"pose": "sitg"})],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.5}], camera=cam(0.5, 0.55, 0.05))
f.shot(3, place=SWARGA,
       cast=[INDRA(0.74, [a(0.2, "mood", to="fear"), a(0.4, "raise_arm"), a(1.8, "point", dur=1.2)], "left"), KAMA(0.3, [a(2.2, "bow"), a(4.2, "walk", to=-0.15, dur=1.8)], "right")],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.5))
f.shot(4, place=GUFA, add=[{"piece": "flowers", "count": 16}], transition="dissolve",
       cast=[KAMA(0.74, [a(0.4, "draw_bow"), a(1.6, "release"), a(3.0, "startle")], "left"), NARAD(0.27, [a(2.4, "bless")], "right", opts={"pose": "sitg"})],
       sfx=[{"t": 1.6, "kind": "swish"}], camera=cam(0.45, 0.55, 0.04))
f.shot(5, place=HIMALAYA, cast=[NARAD(0.45, [a(0.4, "raise_arm"), a(2.4, "nod"), a(4.2, "raise_arm")])], transition="dissolve", camera=cam(0.45, 0.45, 0.05))
f.shot(6, upto="विष्णु", place=KAILASH, cast=[NARAD(0.3, [a(0.4, "raise_arm"), a(1.6, "point", dur=1.2)]), SHIV(0.7, [a(2.2, "nod")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.shot(6, place=KSHIR,
       cast=[SHESH(), VISH(0.46, [a(1.4, "nod")], pose="recline", y=0.7), NARAD(0.25, [a(0.3, "raise_arm")])], transition="glide", camera=cam(0.45))
f.shot(7, place=KSHIR,
       cast=[SHESH(), VISH(0.46, [a(0.4, "bless"), a(4.2, "bless")], pose="recline", y=0.7)], sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.55, 0.05))
f.shot(8, place=NAGAR, cast=[NARAD(0.02, [a(0.4, "walk", to=0.3, dur=2.4), a(3.2, "startle")]), KUMARI(0.62, [a(4.2, "enter_fade")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.45))
f.shot(9, place=NAGAR, cast=[NARAD(0.3, [a(0.4, "startle"), a(2.4, "raise_arm")]), KUMARI(0.62, [a(4.2, "offer")], "left")], camera=cam(0.5))
f.shot(10, place=NAGAR, cast=[NARAD(0.3, [a(0.4, "raise_arm"), a(3.6, "bow")]), VISH(0.66, [a(1.6, "enter_fade"), a(3.0, "nod")])],
       transition="glide", camera=cam(0.5))
f.shot(11, place=NAGAR, transition="dissolve", cast=[NARAD(0.3, [a(2.4, "bow")]), VISH(0.64, [a(0.4, "bless"), a(4.2, "bless")])], sfx=[{"t": 0.4, "kind": "bell"}],
       camera=cam(0.6, 0.45, 0.05))
f.shot(12, place=SVAYAMVAR, cast=[GANA("gana1", 0.14, [a(0.2, "mood", to="laugh"), a(0.4, "raise_arm"), a(2.0, "point", dur=1.2), a(4.2, "raise_arm")]),
       GANA("gana2", 0.3, [a(0.4, "mood", to="laugh"), a(1.0, "nod"), a(3.0, "raise_arm")]), NARAD(0.62, [a(2.6, "startle")], "left", opts={"face": "monkey"})],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "tabla"}], camera=cam(0.4))
f.shot(13, place=SVAYAMVAR, cast=[VISH(0.74, [a(0.4, "enter_fade"), a(4.2, "bless")], scale=0.95), KUMARI(0.3, [a(0.6, "walk", to=0.48, dur=1.4), a(2.2, "offer")], "right")],
       sfx=[{"t": 2.0, "kind": "bell"}], camera=cam(0.55))
f.shot(14, place=SAROVAR, cast=[NARAD(0.45, [a(0.4, "bow"), a(3.0, "startle")], opts={"face": "monkey"})],
       transition="dissolve", sfx=[{"t": 3.0, "kind": "swish"}], camera=cam(0.45, 0.45, 0.06))
f.shot(15, place=PANTH, transition="glide", cast=[NARAD(0.3, [a(0.2, "mood", to="angry"), a(0.4, "raise_arm"), a(2.2, "point", dur=1.6), a(4.2, "raise_arm"), a(8.0, "raise_arm")], opts={"face": "monkey"}),
       VISH(0.66, [a(6.0, "nod")])], sfx=[{"t": 0.4, "kind": "thunder"}], camera=cam(0.4, 0.5, 0.05))
f.shot(16, place=PANTH, cast=[VISH(0.66, [a(0.4, "bless"), a(4.2, "bless")]), NARAD(0.3, [a(3.0, "enter_fade")])],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.55, 0.45, 0.05))
f.shot(17, place=PANTH, cast=[VISH(0.62, [a(2.6, "bless")]), NARAD(0.34, [a(0.4, "bow"), a(4.4, "bow")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.5, 0.06), thumb=True)
f.shot(18, place=VAIKUNTH, transition="glide", cast=[VISH(0.6, [a(0.4, "bless"), a(4.2, "bless")]), NARAD(0.3, [a(2.2, "raise_arm")])], camera=cam(0.5, 0.45, 0.04))
f.shot(19, place=VAIKUNTH, add=[{"piece": "flowers", "count": 24}], cast=[VISH(0.5, [a(0.4, "bless"), a(4.0, "bless")], scale=1.05)],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.04))
f.save("Narad Moh")
