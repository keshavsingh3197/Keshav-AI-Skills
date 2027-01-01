import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
GAR = lambda x=0.6, acts=None, facing="left", fly=False, held="none", **kw: c("garuda", "garuda", x, facing, {"flap": fly, "held": held}, acts, **kw)
VINATA = lambda x=0.3, acts=None, facing="right", **kw: c("vinata", "woman", x, facing, {"color": "terracotta", "held": "none"}, acts, **kw)
KADRU = lambda x=0.7, acts=None, facing="left", **kw: c("kadru", "woman", x, facing, {"color": "oxblood", "held": "none"}, acts, **kw)
NAGA = lambda id_, x, acts=None, facing="left", **kw: c(id_, "snake", x, facing, None, acts, **kw)
VASUKI = lambda x=0.72, acts=None, facing="left", **kw: c("vasuki", "vasuki", x, facing, None, acts, **kw)
INDRA = lambda x=0.8, acts=None, facing="left", held=None, **kw: c("indra", "indra", x, facing, {"held": held} if held else None, acts, **kw)
DEVA = lambda id_, x, acts=None, facing="right": c(id_, "king", x, facing, {"color": "cream", "held": "spear"}, acts, scale=0.9)
VISHNU = lambda x=0.55, acts=None, pose="darshan", facing="left", **kw: c("vishnu", "vishnu", x, facing, {"pose": pose}, acts, **kw)

f.thumb("गरुड़ और अमृत")
# --- scene plan (Mahabharata, Adi Parva 16-34, Astika Parva) ---
HIMA = f.place("himalaya", "पर्वतों के ऊपर उड़ान", sky="day", granth="Adi Parva 28-30",
               set=[{"piece": "himalaya_range"}, {"piece": "clouds", "count": 4}])
ASH = f.place("kashyap_ashram", "ऋषि कश्यप का आश्रम", sky="naya_din", granth="Adi Parva 16",
              set=[{"piece": "hut", "x": 0.88}, {"piece": "banyan", "x": 0.08}, {"piece": "flowers", "count": 8}])
TAT = f.place("sagar_tat", "सागर तट, उच्चैःश्रवा की शर्त", sky="dusk", granth="Adi Parva 20-23",
              set=[{"piece": "sea"}, {"piece": "foreground", "kind": "shore"}, {"piece": "clouds", "count": 3}])
DWIP = f.place("nag_dwip", "सागर के बीच नागों का द्वीप (रमणीयक)", sky="sea", granth="Adi Parva 25-27, 34",
               set=[{"piece": "sea"}, {"piece": "foreground", "kind": "shore"}, {"piece": "palm", "x": 0.12}, {"piece": "palm", "x": 0.9}])
SWARGA = f.place("swarga", "स्वर्ग, जहाँ अमृत रखा था", sky="swarga", granth="Adi Parva 32-33", set=[{"piece": "swarga"}])
LAUT = f.place("laut", "अमृत लेकर लौटते हुए, आकाश", sky="sunset", granth="Adi Parva 33",
               set=[{"piece": "mountains"}, {"piece": "cloud_row"}, {"piece": "birds", "count": 3}])
NABH = f.place("nabh_vishnu", "आकाश मार्ग, भगवान विष्णु से भेंट", sky="bhor", granth="Adi Parva 33",
               set=[{"piece": "cloud_row"}, {"piece": "mountains"}, {"piece": "flowers", "count": 16}])

f.shot(1, place=HIMA, title={"hindi": "गरुड़ और अमृत"},
       cast=[GAR(0.1, [a(0.4, "fly", to=0.6, y=0.6, dur=4.2)], "right", fly=True, y=0.62, scale=0.7)], sfx=[{"t": 0.3, "kind": "sitar"}, {"t": 0.5, "kind": "swish"}], camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=ASH, cast=[VINATA(0.25, [a(1.6, "pranam")]), c("kashyap", "sage", 0.5, "right", {"color": "cream", "held": "staff"}, [a(0.4, "bless")]), KADRU(0.72, [a(2.6, "pranam")])],
       transition="glide", camera=cam(0.5))
f.shot(3, place=ASH, cast=[KADRU(0.15, [a(0.4, "raise_arm")], "right"), VASUKI(0.38, [a(1.0, "rear")], "right"), NAGA("naga2", 0.5, [a(1.6, "rear")], "right", scale=0.8),
       VINATA(0.63, [a(3.0, "offer")], "right"), GAR(0.82, [a(4.0, "bow")])], camera=cam(0.5))
f.shot(4, place=TAT, transition="glide", cast=[c("uchchaihshrava", "horse", 0.5, "right", {"coat": "white"}, None, layer=1, scale=0.7),
       VINATA(0.25, [a(0.4, "startle"), a(1.2, "mood", to="sad"), a(3.0, "bow")]), KADRU(0.75, [a(0.2, "mood", to="smile"), a(1.4, "point", dur=1.2), a(4.2, "raise_arm")])], sfx=[{"t": 0.4, "kind": "conch_dark"}], camera=cam(0.5))
f.shot(5, place=DWIP, transition="glide", cast=[GAR(0.32, [a(0.4, "raise_arm"), a(1.6, "speak", dur=2)], "right"), VASUKI(0.72, [a(3.4, "rear")])], camera=cam(0.45))
f.shot(6, place=DWIP, cast=[VASUKI(0.72, [a(0.4, "rear")]), GAR(0.32, [a(2.2, "bow")], "right")], camera=cam(0.6))
f.shot(7, place=ASH, transition="glide", cast=[VINATA(0.28, [a(0.4, "bless")]), GAR(0.55, [a(1.4, "bow"), a(3.0, "fly", to=1.2, y=0.3, dur=2.4)], "left")],
       sfx=[{"t": 3.0, "kind": "swish"}], camera=cam(0.45))
f.shot(8, place=HIMA, add=[{"piece": "dust"}], cast=[GAR(-0.1, [a(0.3, "fly", to=1.1, y=0.6, dur=4.4)], "right", fly=True, y=0.62, scale=0.75)],
       sfx=[{"t": 0.3, "kind": "storm_wind", "end": 4.5}], camera=cam(0.5, 0.45, 0.04, "pan_right"))
f.shot(9, place=SWARGA, transition="glide", add=[{"piece": "fire", "x": 0.5, "scale": 2.2}],
       cast=[DEVA("deva1", 0.16, [a(0.4, "plant")]), DEVA("deva2", 0.3, [a(1.2, "plant")]), INDRA(0.78, [a(2.6, "raise_arm"), a(5.4, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.5))
f.shot(10, place=SWARGA, add=[{"piece": "fire", "x": 0.7, "scale": 1.6}, {"piece": "smoke"}, {"piece": "rain", "lightning": False}],
       cast=[GAR(0.05, [a(0.3, "fly", to=0.5, y=0.5, dur=3.6)], "right", fly=True, y=0.5, scale=0.7)], sfx=[{"t": 0.3, "kind": "swish"}], camera=cam(0.55, 0.45, 0.04))
f.shot(11, place=SWARGA, add=[{"piece": "sun", "hang": True, "x": 0.5, "y": 0.45, "scale": 2.2}, {"piece": "smoke"}],
       cast=[GAR(0.05, [a(0.3, "fly", to=1.1, y=0.5, dur=4.4)], "right", fly=True, y=0.5, scale=0.4)], sfx=[{"t": 0.3, "kind": "swish"}, {"t": 2.0, "kind": "slit_riser"}],
       camera=cam(0.5, 0.42, 0.05))
f.shot(12, place=LAUT, transition="glide",
       cast=[GAR(0.1, [a(0.4, "fly", to=0.45, y=0.5, dur=3.2), a(4.4, "fly", to=0.8, y=0.48, dur=2.8)], "right", fly=True, held="kalash", y=0.52, scale=0.7)],
       sfx=[{"t": 0.3, "kind": "bansuri", "end": 6}], camera=cam(0.45, 0.45, 0.03, "pan_right"))
f.shot(13, place=NABH, cast=[VISHNU(0.6, [a(0.4, "enter_fade"), a(2.6, "bless")], scale=0.9), GAR(0.22, [a(1.6, "pranam")], "right", held="kalash")],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.55, 0.42, 0.05))
f.shot(14, place=NABH, cast=[VISHNU(0.6, [a(0.4, "bless"), a(4.4, "bless")], scale=0.9), GAR(0.22, [a(2.0, "bow")], "right", held="kalash")],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.55, 0.42, 0.05), thumb=True)
f.shot(15, place=NABH, cast=[GAR(0.22, [a(0.4, "speak", dur=1.2), a(1.6, "fly", to=0.36, y=0.4, dur=1.6), a(3.6, "speak", dur=2), a(5.4, "raise_arm")], "right", fly=True, held="kalash", scale=0.72),
             VISHNU(0.66, [a(3.0, "nod"), a(6.0, "bless")], "stand", scale=0.9)],
       sfx=[{"t": 1.6, "kind": "swish"}], camera=cam(0.48, 0.42, 0.04))
f.shot(16, place=NABH, add=[{"piece": "banner", "x": 0.86}], cast=[VISHNU(0.6, [a(0.4, "bless"), a(4.4, "bless")], scale=0.9), GAR(0.22, [a(1.6, "bow")], "right", held="kalash")],
       sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.42, 0.05))
f.shot(17, place=DWIP, transition="glide", cast=[VINATA(0.16, [a(3.4, "mood", to="smile"), a(3.6, "raise_arm")]), GAR(0.38, [a(0.4, "offer"), a(5.6, "bow")], "right", held="kalash"), VASUKI(0.72, [a(1.6, "rear")])], sfx=[{"t": 3.6, "kind": "bell"}], camera=cam(0.45))
f.shot(18, place=DWIP,
       cast=[INDRA(0.6, [a(0.4, "enter_fade"), a(3.6, "exit_fade")], held="kalash"), NAGA("naga1", 0.22, [a(1.4, "rear")], "right", scale=0.8)], camera=cam(0.5))
f.shot(19, place=ASH, sky="sunrise", add=[{"piece": "sunrise", "x": 0.46, "y": 0.38}, {"piece": "flowers", "count": 16}],
       cast=[VINATA(0.26, [a(1.6, "bless")]), GAR(0.66, [a(0.4, "bow"), a(3.6, "pranam")], "left")], transition="glide", camera=cam(0.5))
f.shot(20, place=NABH, cast=[VISHNU(0.6, [a(0.4, "bless")], scale=0.9), GAR(0.22, [a(0.6, "pranam")], "right")], transition="glide", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.42, 0.04))
f.save("Garud Amrit")
