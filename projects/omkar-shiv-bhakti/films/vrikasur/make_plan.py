import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Shrimad Bhagavatam 10.88.13-39) -----------------------------------------------------------------------
# Shiva's abode in the north, Kailash: the opening and the close (1, 19-20)
KAIL = f.place("kailash", "कैलाश, महादेव का धाम", sky="kailash", granth="SB 10.88.24",
               set=[{"piece": "kailash", "x": 0.5}, {"piece": "clouds", "count": 2}])
# the asura's own hall (2)
ASUR_GHAR = f.place("asur_ghar", "वृकासुर का भवन", sky="asur_hall", granth="SB 10.88.14", set=[{"piece": "asur_hall"}])
# the road where he met Narada, and where the Lord later met him as a boy: day, dawn, dusk, the thunderbolt (3-4, 13-17)
MARG = f.place("marg", "मार्ग में, पर्वतों के बीच", sky="subah", granth="SB 10.88.14-15",
               set=[{"piece": "mountains"}, {"piece": "banyan", "x": 0.86, "scale": 0.8}])
MARG_BHOR = f.place("marg_bhor", "मार्ग, भोर: तेजस्वी ब्रह्मचारी", sky="dawn", granth="SB 10.88.27-32",
                    set=[{"piece": "mountains"}, {"piece": "banyan", "x": 0.86, "scale": 0.8}, {"piece": "sunrise", "x": 0.5, "y": 0.34}])
MARG_SANJH = f.place("marg_sanjh", "मार्ग, संध्या: अपने ही सिर पर", sky="dusk", granth="SB 10.88.33-36",
                     set=[{"piece": "mountains"}, {"piece": "banyan", "x": 0.86, "scale": 0.8}, {"piece": "clouds", "count": 2}])
# Kedara: the fire pit where he offered his own flesh, and Shiva rose from the fire (5-9)
KEDAR = f.place("kedar", "केदार क्षेत्र, अग्नि कुंड", sky="snow", granth="SB 10.88.17-23",
                set=[{"piece": "kedarnath"}, {"piece": "fire", "x": 0.56, "scale": 1.8}])
# the flight to the ends of earth and sky (10)
HIMALAYA = f.place("himalaya", "धरती आकाश के छोर तक", sky="dusk", granth="SB 10.88.24",
                   set=[{"piece": "himalaya"}, {"piece": "clouds", "count": 3}])
# the devas, silent, in Amaravati (11); the sky that rains flowers (18)
SWARGA = f.place("swarga", "स्वर्ग, चिंतित देवता", sky="swarga", granth="SB 10.88.25", set=[{"piece": "swarga"}])
AKASH = f.place("akash", "आकाश में जय जयकार", sky="swarga", granth="SB 10.88.36-37", set=[{"piece": "swarga"}])
# Vaikuntha, where Narayana is manifest (12)
VAIKUNTHA = f.place("vaikuntha", "वैकुण्ठ", sky="kshir", granth="SB 10.88.25-26",
                    set=[{"piece": "milk_ocean", "y": 0.78}, {"piece": "clouds", "count": 2}])

SHIV = lambda x=0.72, acts=None, facing="left", pose=None, **kw: c("shiva", "shiva", x, facing, {"pose": pose} if pose else None, acts, **kw)
ASUR = lambda x=0.3, acts=None, facing="right", pose=None, **kw: c("vrikasur", "rakshasa", x, facing, {"held": "none", **({"pose": pose} if pose else {})}, acts, **kw)
NARAD = lambda x=0.72, acts=None, facing="left", **kw: c("narad", "narad", x, facing, None, acts, **kw)
BATU = lambda x=0.68, acts=None, facing="left", **kw: c("batu", "prahlad", x, facing, {"color": "ochre"}, acts, **kw)
VISH = lambda x=0.72, acts=None, facing="left", pose=None, **kw: c("vishnu", "vishnu", x, facing, {"pose": pose} if pose else None, acts, **kw)
INDRA = lambda x=0.35, acts=None, facing="right", **kw: c("indra", "indra", x, facing, None, acts, **kw)

f.thumb("वृकासुर और महादेव")
f.shot(1, place=KAIL, title={"hindi": "वृकासुर और महादेव", "x": 0.24, "y": 0.14},
       cast=[ASUR(0.08, [a(1.4, "walk", to=0.22, dur=2.4)]), SHIV(0.4, [a(0.4, "walk", to=0.5, dur=2.6)], "right")],
       sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.4, 0.5, 0.04))
f.shot(2, place=ASUR_GHAR, cast=[ASUR(0.22, [a(0.4, "raise_arm"), a(4.2, "pound")])],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.3, 0.5, 0.05))
f.shot(3, place=MARG, cast=[ASUR(0.3, [a(2.2, "raise_arm"), a(4.6, "point", dur=1.2)]), NARAD(0.72, [a(0.4, "enter_fade")])],
       transition="dissolve", camera=cam(0.5))
f.shot(4, place=MARG, cast=[ASUR(0.3, [a(2.4, "nod")]), NARAD(0.72, [a(0.4, "raise_arm"), a(1.8, "point", dur=1.2)])], sfx=[{"t": 1.6, "kind": "bell"}], camera=cam(0.6))
f.shot(5, place=KEDAR, cast=[ASUR(0.3, [a(0.4, "offer"), a(3.0, "offer")], pose="sitg")], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 5.0}], camera=cam(0.45, 0.55, 0.05))
f.shot(6, place=KEDAR, cast=[ASUR(0.3, [a(0.4, "raise_arm"), a(2.6, "startle")], pose="sitg"), SHIV(0.62, [a(1.6, "enter_fade"), a(3.4, "bless")], pose="darshan")],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.6, 0.5, 0.05))
f.shot(7, place=KEDAR, cast=[ASUR(0.3, [a(0.4, "raise_arm"), a(2.6, "point", dur=1.4), a(4.6, "kneel", dur=1)]), SHIV(0.74)], camera=cam(0.4))
f.shot(8, place=KEDAR, cast=[ASUR(0.3, [a(2.6, "bow")]), SHIV(0.74, [a(0.3, "mood", to="smile"), a(0.4, "bless")])], sfx=[{"t": 0.5, "kind": "bell"}], camera=cam(0.65, 0.5, 0.05))
f.shot(9, place=KEDAR, cast=[ASUR(0.22, [a(0.4, "raise_arm"), a(2.2, "walk", to=0.42, dur=1.6)]), SHIV(0.74, [a(1.4, "turn"), a(4.2, "walk", to=1.2, dur=2.2)])],
       sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.5, 0.5, 0.05))
f.shot(10, place=HIMALAYA, cast=[ASUR(0.05, [a(0.6, "walk", to=0.3, dur=3.4), a(4.6, "walk", to=0.62, dur=2.4)]), SHIV(0.55, [a(0.4, "walk", to=0.8, dur=3.4), a(4.4, "walk", to=1.4, dur=2.2)], "right")],
       sfx=[{"t": 0.3, "kind": "storm_wind"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(11, place=SWARGA,
       cast=[NARAD(0.27, [a(1.8, "bow")], "right"), INDRA(0.74, [a(0.4, "raise_arm")], "left")], transition="dissolve", camera=cam(0.5))
f.shot(12, place=VAIKUNTHA,
       cast=[SHIV(0.1, [a(0.4, "walk", to=0.32, dur=2.0)], "right"), VISH(0.72, [a(3.0, "bless")])], transition="glide", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.shot(13, place=MARG_BHOR, cast=[ASUR(0.3, [a(2.8, "startle")]), BATU(0.6, [a(0.4, "enter_fade"), a(4.2, "pranam")])], transition="dissolve",
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.6, 0.55, 0.05))
f.shot(14, place=MARG_BHOR, cast=[ASUR(0.3, [a(3.0, "nod")]), BATU(0.6, [a(0.4, "offer")])], camera=cam(0.5, 0.55, 0.05))
f.shot(15, place=MARG_BHOR, cast=[ASUR(0.3, [a(0.4, "speak", dur=2), a(1.0, "raise_arm")]), BATU(0.6, [a(3.0, "raise_arm"), a(4.4, "nod")])], camera=cam(0.45, 0.55, 0.05))
f.shot(16, place=MARG_SANJH, transition="dissolve", cast=[ASUR(0.3, [a(2.8, "nod")]), BATU(0.6, [a(0.4, "raise_arm")])], camera=cam(0.6, 0.55, 0.05))
f.shot(17, place=MARG_SANJH, add=[{"piece": "lightning", "at": [1.6]}],
       cast=[ASUR(0.42, [a(0.4, "raise_arm"), a(1.7, "startle"), a(2.0, "fall")]), BATU(0.7, [a(4.2, "bless")])], transition="slit",
       sfx=[{"t": 1.6, "kind": "thunder"}], camera=cam(0.4, 0.5, 0.06))
f.shot(18, place=AKASH, add=[{"piece": "flowers", "count": 24}],
       cast=[SHIV(0.22, None, "right"), VISH(0.5, [a(0.4, "enter_fade"), a(3.0, "bless")], pose="darshan"), c("rishi_g", "sage", 0.8, "left", None, [a(2.2, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5), thumb=True)
f.shot(19, upto="उसका", place=KAIL, cast=[SHIV(0.5, [a(0.4, "bless")], pose="darshan")], transition="dissolve", sfx=[{"t": 0.3, "kind": "bell"}],
       camera=cam(0.5, 0.45, 0.05))
f.shot(19, place=KAIL, cast=[SHIV(0.5, [a(0.3, "bless")], pose="meditate")], transition="dissolve", camera=cam(0.5, 0.5, 0.05))
f.shot(20, place=KAIL, add=[{"piece": "flowers", "count": 26}], cast=[SHIV(0.5, [a(0.4, "bless")], pose="darshan")], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.save("Vrikasur")
