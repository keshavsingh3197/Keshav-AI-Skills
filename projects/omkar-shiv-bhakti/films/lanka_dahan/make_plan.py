import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
FIRE = lambda x, s=2.0: {"piece": "fire", "x": x, "scale": s}
# --- scene plan (Valmiki Sundara 41-57): where each line happens ---------------------------------
# 1 Lanka ablaze (54) | 2-3 Ashoka grove inside Lanka, day (41-47) | 4-5 the grove at dusk: Meghnad's astra (48)
# 6-11 Ravana's sabha (48-53) | 12,14 a Lanka street at night, torches (53) | 13,17b,18b Sita under the ashoka, moon (53, 55)
# 15-16 the gold roofs of Lanka burning (54) | 17a Vibhishana's house spared (54.11-16) | 18a,19 the sea (Manas doha 26; 57)
# 20-21 Mahendra mountain on the far shore at sunrise, where he returns to the Lord's army (57)
LANKA_AFLAME = f.place("lanka_aflame", "जलती लंका", sky="ember", granth="VR 5.54",
                       set=[{"piece": "lanka", "x": 0.62, "scale": 0.75}, FIRE(0.2), FIRE(0.44), FIRE(0.86), {"piece": "smoke"}])
VATIKA = f.place("vatika", "अशोक वाटिका (लंका में)", sky="lotus", granth="VR 5.41-42",
                 set=[{"piece": "lanka", "x": 0.82, "scale": 0.6}, {"piece": "banyan", "x": 0.14}, {"piece": "tree", "x": 0.95}, {"piece": "flowers", "count": 16}])
VATIKA_DUSK = f.place("vatika_dusk", "अशोक वाटिका, संध्या", sky="dusk", granth="VR 5.48",
                      set=[{"piece": "lanka", "x": 0.86, "scale": 0.42}, {"piece": "banyan", "x": 0.5}, {"piece": "flowers", "count": 8}])
SABHA = f.place("sabha", "रावण की सभा", sky="asur_hall", granth="VR 5.49-53",
                set=[{"piece": "lanka_hall"}, {"piece": "lanka_throne", "x": 0.8}, {"piece": "torches"}])
GALI = f.place("gali", "लंका की गली, रात", sky="night", granth="VR 5.53.6-8",
               set=[{"piece": "lanka", "x": 0.3, "scale": 0.5}, {"piece": "palace", "x": 0.88}, {"piece": "torches"}, FIRE(0.38, 1.4)])
SITA_VAN = f.place("sita_van", "अशोक वृक्ष तले सीता माता", sky="moonlit", granth="VR 5.53.26-31",
                   set=[{"piece": "stars"}, {"piece": "big_moon", "x": 0.12, "y": 0.2}, {"piece": "banyan", "x": 0.66}, {"piece": "lanka", "x": 0.9, "scale": 0.35}, {"piece": "flowers", "count": 12}])
CHHAT = f.place("chhat", "लंका के स्वर्ण महलों की छतें", sky="fire", granth="VR 5.54.6-20",
                set=[{"piece": "palace", "x": 0.2}, {"piece": "palace", "x": 0.52}, {"piece": "palace", "x": 0.84}, FIRE(0.2), FIRE(0.84), {"piece": "smoke"}])
VIBH_GHAR = f.place("vibh_ghar", "विभीषण जी का घर", sky="night", granth="VR 5.54.11-16",
                    set=[{"piece": "palace", "x": 0.66, "banners": False}, {"piece": "lamp", "x": 0.45}, {"piece": "lanka", "x": 0.12, "scale": 0.4}, FIRE(0.1, 1.5), {"piece": "smoke"}])
SAGAR = f.place("sagar", "लंका का सागर", sky="sea", granth="Manas 5.26",
                set=[{"piece": "sea"}, {"piece": "lanka", "x": 0.88, "scale": 0.4}, {"piece": "clouds", "count": 3}])
SAGAR_BHOR = f.place("sagar_bhor", "सागर पार, भोर", sky="dawn", granth="VR 5.57",
                     set=[{"piece": "sea"}, {"piece": "lanka", "x": 0.88, "scale": 0.35}, {"piece": "sunrise", "x": 0.2, "y": 0.4}])
MAHENDRA = f.place("mahendra", "महेंद्र पर्वत, सागर तट", sky="sunrise", granth="VR 5.57",
                   set=[{"piece": "mountain", "x": 0.2}, {"piece": "mountains", "count": 2}, {"piece": "sea"}, {"piece": "sunrise", "x": 0.7, "y": 0.36}, {"piece": "flowers", "count": 14}])
HAN = lambda x=0.35, acts=None, facing="right", opts=None, **kw: c("hanuman", "hanuman", x, facing, opts, acts, **kw)
HAN_F = lambda x, acts=None, facing="right": c("hanuman", "hanuman", x, facing, {"pose": "fly"}, acts, y=0.6)
SITA = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("sita", "sita", x, facing, {"pose": "sit", **(opts or {})}, acts, **kw)
RAVAN = lambda x=0.8, acts=None, facing="left", **kw: c("ravan", "ravan", x, facing, {"pose": "sit"}, acts, **{"scale": 0.9, **kw})
MEGH = lambda x=0.2, acts=None, facing="right", opts=None, **kw: c("meghnad", "meghnad", x, facing, {"held": "shakti", **(opts or {})}, acts, **kw)
VIBH = lambda x=0.55, acts=None, facing="right", **kw: c("vibhishan", "king", x, facing, {"color": "ochre", "held": "none"}, acts, **kw)
RAK = lambda id_, x, acts=None, facing="left", **kw: c(id_, "rakshasa", x, facing, None, acts, **kw)

f.thumb("लंका दहन")
f.shot(1, place=LANKA_AFLAME, title={"hindi": "लंका दहन"}, cast=[HAN_F(0.05, [a(0.4, "fly", to=0.3, y=0.6, dur=3), a(4.2, "fly", to=0.5, y=0.6, dur=2.6)])],
       sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.35, 0.5, 0.04))
f.shot(2, place=VATIKA, cast=[SITA(0.15, None, opts={"held": "none"}), HAN(0.45, [a(0.4, "pound"), a(2.0, "walk", to=0.6, dur=1.6), a(4.2, "pound")])],
       sfx=[{"t": 0.5, "kind": "thud"}, {"t": 4.3, "kind": "thud"}], camera=cam(0.5))
# 3: Ravana's warriors, Akshakumara among them, come and are slain by Hanuman (they fall and fade: no gore)
f.shot(3, place=VATIKA, cast=[HAN(0.3, [a(0.3, "raise_arm"), a(1.3, "walk", to=0.42, dur=0.5), a(1.9, "strike"), a(3.2, "strike"), a(3.9, "walk", to=0.6, dur=0.6), a(4.7, "strike"), a(6.3, "raise_arm")]),
       RAK("r1", 1.05, [a(0.2, "walk", to=0.56, dur=1.3), a(2.1, "fall"), a(3.4, "exit_fade")]),
       RAK("r2", 1.2, [a(0.4, "walk", to=0.7, dur=1.4), a(3.4, "fall"), a(4.4, "exit_fade")]),
       RAK("akshakumar", 1.35, [a(1.4, "walk", to=0.84, dur=1.6), a(3.6, "walk", to=0.76, dur=0.8), a(4.9, "fall"), a(6.2, "exit_fade")], scale=0.88)],
       sfx=[{"t": 2.1, "kind": "thud"}, {"t": 3.4, "kind": "thud"}, {"t": 4.9, "kind": "thud"}], camera=cam(0.55))
f.shot(4, place=VATIKA_DUSK, add=[{"piece": "shakti_bolt", "t0": 1.1, "t1": 2.4}], transition="dissolve",
       cast=[MEGH(0.18, [a(0.4, "raise_arm"), a(1.0, "throw")]), HAN(0.8, [a(2.4, "startle")], "left")], sfx=[{"t": 1.0, "kind": "swish"}, {"t": 2.4, "kind": "thunder"}],
       camera=cam(0.5))
f.shot(5, place=VATIKA_DUSK, add=[{"piece": "chains", "x": 0.52, "y": 0.32}, {"piece": "chains", "x": 0.73, "y": 0.32}], cast=[MEGH(0.2, [a(2.6, "raise_arm")], opts={"held": "none"}),
       HAN(0.62, [a(0.4, "bow"), a(1.8, "close_eyes", dur=1.4), a(4.2, "bow")], "left", opts={"eyes": "open"})], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.6, 0.5, 0.05, "push"))
f.shot(6, place=SABHA, cast=[RAK("r1", -0.3, [a(0.3, "walk", to=0.1, dur=2.4)], "right"), HAN(-0.1, [a(0.4, "walk", to=0.32, dur=2.4)]), RAVAN(0.8, [a(3.2, "raise_arm")])],
       transition="glide", sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.5))
f.shot(7, place=SABHA, cast=[HAN(0.32, [a(0.4, "raise_arm"), a(1.4, "speak", dur=2), a(3.8, "point", dur=1.2)]), RAVAN(0.8, [a(2.6, "turn")])], camera=cam(0.4))
f.shot(8, place=SABHA, cast=[HAN(0.32, [a(0.4, "offer"), a(1.6, "speak", dur=2), a(4.2, "raise_arm")]), RAVAN(0.8)], camera=cam(0.45))
f.shot(9, place=SABHA, cast=[HAN(0.32), RAVAN(0.8, [a(0.4, "raise_arm"), a(1.6, "point", dur=1.4), a(4.2, "raise_arm")]),
       RAK("r1", -0.15, [a(2.4, "walk", to=0.1, dur=1.4)], "right")], sfx=[{"t": 0.4, "kind": "conch_dark"}], camera=cam(0.7))
f.shot(10, place=SABHA, cast=[HAN(0.22), VIBH(0.45, [a(0.4, "offer"), a(1.6, "speak", dur=2), a(4.2, "raise_arm")]), RAVAN(0.8, [a(3.0, "turn")])],
       camera=cam(0.5))
f.shot(11, place=SABHA, cast=[HAN(0.32), RAVAN(0.8, [a(0.4, "raise_arm"), a(1.8, "point", dur=1.4), a(4.4, "raise_arm")])], sfx=[{"t": 0.4, "kind": "drums_low"}],
       camera=cam(0.65, 0.5, 0.05, "push"))
f.shot(12, place=GALI, cast=[RAK("r1", 0.16, [a(0.4, "offer"), a(4.2, "raise_arm")], "right"),
       HAN(0.58, [a(2.6, "nod")]), RAK("r2", 0.82, [a(1.6, "raise_arm"), a(3.4, "startle")])], camera=cam(0.45))
f.shot(13, place=SITA_VAN, cast=[SITA(0.4, [a(0.4, "offer"), a(1.8, "close_eyes", dur=1.4), a(4.2, "offer")], opts={"held": "none"})],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "sarangi"}], camera=cam(0.5, 0.55, 0.05, "push"))
f.shot(14, place=GALI,
       cast=[HAN(0.58, [a(0.4, "raise_arm"), a(2.2, "nod"), a(4.2, "bless")])], transition="slit", sfx=[{"t": 0.4, "kind": "slit_riser"}, {"t": 2.2, "kind": "bell"}],
       camera=cam(0.55, 0.55, 0.05, "push"))
f.shot(15, upto="और", place=GALI, add=[{"piece": "chains", "x": 0.35, "y": 0.32}, {"piece": "chains", "x": 0.56, "y": 0.32}], cast=[HAN(0.6, [a(0.3, "raise_arm")], scale=0.45)],
       sfx=[{"t": 0.4, "kind": "swish"}], camera=cam(0.45, 0.5, 0.05, "push"))
f.shot(15, place=CHHAT,
       cast=[HAN_F(0.0, [a(0.3, "fly", to=0.45, y=0.6, dur=2), a(2.6, "fly", to=1.12, y=0.6, dur=2.2)])], sfx=[{"t": 0.3, "kind": "swish"}],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(16, place=LANKA_AFLAME, cast=[HAN_F(0.05, [a(0.3, "fly", to=0.55, y=0.6, dur=3.6)])], sfx=[{"t": 0.3, "kind": "storm_wind"}], camera=cam(0.5, 0.5, 0.04, "pan_right"), thumb=True)
f.shot(17, upto="माता", place=VIBH_GHAR,
       cast=[VIBH(0.3, [a(0.4, "offer")], "right")], camera=cam(0.5))
f.shot(17, place=SITA_VAN, cast=[SITA(0.4, [a(0.3, "bless")], opts={"held": "none"})], transition="dissolve", camera=cam(0.45, 0.55, 0.05, "push"))
f.shot(18, upto="माता", place=SAGAR,
       cast=[HAN_F(0.75, [a(0.3, "fly", to=0.4, y=0.6, dur=2.6)], "left")], sfx=[{"t": 0.3, "kind": "swish"}], camera=cam(0.5, 0.5, 0.03, "pan_left"))
f.shot(18, place=SITA_VAN, cast=[SITA(0.3, [a(2.4, "bless")], opts={"held": "none"}),
       HAN(0.85, [a(0.3, "walk", to=0.5, dur=1.4), a(1.6, "bow")], "left", scale=0.62)], camera=cam(0.5, 0.55, 0.05))
f.shot(19, place=SAGAR_BHOR,
       cast=[HAN_F(0.85, [a(0.3, "fly", to=0.55, y=0.6, dur=3.4), a(4.2, "fly", to=0.15, y=0.6, dur=3)], "left")], sfx=[{"t": 0.4, "kind": "conch"}],
       camera=cam(0.5, 0.5, 0.03, "pan_left"))
f.shot(20, place=MAHENDRA, cast=[HAN(0.5, [a(0.4, "raise_arm"), a(3.4, "bless")])],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(21, place=MAHENDRA, cast=[HAN(0.5, [a(0.4, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.save("Lanka Dahan")
