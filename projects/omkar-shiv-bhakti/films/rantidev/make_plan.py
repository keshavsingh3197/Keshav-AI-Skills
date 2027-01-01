import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Shrimad Bhagavatam 9.21.3-18) -------------------------------------------------------------------------
# the king's hall where he gave away whatever came (2)
DAAN_SABHA = f.place("daan_sabha", "रन्तिदेव का राज दरबार", sky="court", granth="SB 9.21.3",
                     set=[{"piece": "ram_court", "name": "रन्तिदेव"}])
# the emptied palace at dusk: nothing left (3)
SOONA = f.place("soona_mahal", "सूना राजमहल, संध्या", sky="dusk", granth="SB 9.21.3",
                set=[{"piece": "palace", "x": 0.8, "scale": 1.2}, {"piece": "dust", "x": 0.4, "y": 0.722}, {"piece": "hills"}])
# the bare thatched home where king, queen and son went hungry: day, night, the 49th morning, the evening of the water (1, 4-16a, 19)
KUTIR = f.place("kutir", "रन्तिदेव का सादा घर", sky="day", granth="SB 9.21.3-10",
                set=[{"piece": "hut", "x": 0.84, "scale": 1.5}, {"piece": "hills"}, {"piece": "dust", "x": 0.55, "y": 0.722}])
KUTIR_RAAT = f.place("kutir_raat", "घर, भूख की रातें", sky="night", granth="SB 9.21.3-4",
                     set=[{"piece": "hut", "x": 0.84, "scale": 1.5}, {"piece": "hills"}, {"piece": "stars"}, {"piece": "lamp", "x": 0.72}])
KUTIR_BHOR = f.place("kutir_bhor", "घर, उनचासवीं सुबह", sky="sunrise", granth="SB 9.21.4",
                     set=[{"piece": "hut", "x": 0.84, "scale": 1.5}, {"piece": "hills"}, {"piece": "sunrise", "x": 0.55, "y": 0.4}])
KUTIR_SANJH = f.place("kutir_sanjh", "घर, संध्या: बचा थोड़ा जल", sky="sunset", granth="SB 9.21.8-14",
                      set=[{"piece": "hut", "x": 0.84, "scale": 1.5}, {"piece": "hills"}, {"piece": "lamp", "x": 0.7}])
# the same doorway as the guests show their true forms (16b-18)
DARSHAN = f.place("darshan", "द्वार पर तीनों लोकों के स्वामी", sky="swarga", granth="SB 9.21.15-17",
                  set=[{"piece": "hut", "x": 0.88, "scale": 1.3}, {"piece": "sunrise", "x": 0.5, "y": 0.36}, {"piece": "flowers", "count": 24}])
# Narayana (20)
KSHIR = f.place("kshir", "क्षीर सागर", sky="kshir", set=[{"piece": "milk_ocean", "y": 0.78}, {"piece": "flowers", "count": 18}])

# Rantideva: the rich king of line 2, then the same king in plain dress
RAJA = lambda x=0.4, acts=None, facing="right", **kw: c("ranti_rich", "king", x, facing, {"color": "indigo", "held": "none"}, acts, **kw)
RANTI = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("ranti", "king", x, facing, {"color": "cream", "held": "none", "rich": False, **(opts or {})}, acts, **kw)
RANI = lambda x=0.55, acts=None, facing="right", opts=None, **kw: c("rani", "queen", x, facing, {"color": "teal", "held": "none", "rich": False, **(opts or {})}, acts, **kw)
PUTRA = lambda x=0.7, acts=None, facing="right", opts=None, **kw: c("putra", "boy", x, facing, {"color": "ochre", "held": "none", **(opts or {})}, acts, **kw)
VIPRA = lambda x=0.7, acts=None, facing="left", **kw: c("vipra", "sage", x, facing, {"color": "cream", "held": "staff"}, acts, **kw)
ATITHI = lambda x=0.7, acts=None, facing="left", **kw: c("atithi", "villager", x, facing, {"color": "brown", "held": "none"}, acts, **kw)
VRIDDH = lambda x=0.7, acts=None, facing="left", **kw: c("vriddh", "old_man", x, facing, {"color": "cream", "held": "staff"}, acts, **kw)
PYASA = lambda x=0.7, acts=None, facing="left", **kw: c("pyasa", "man", x, facing, {"costume": "dhoti", "color": "black", "headwear": "none", "held": "none"}, acts, **kw)
VISHNU = lambda x=0.5, acts=None, **kw: c("narayan", "vishnu", x, "right", {"pose": "darshan"}, acts, **{"scale": 0.9, **kw})
SHIVA = lambda x=0.78, acts=None, **kw: c("shiva", "shiva", x, "left", {"pose": "stand"}, acts, **{"scale": 0.85, **kw})
BRAHMA = lambda x=0.22, acts=None, **kw: c("brahma", "brahma", x, "right", None, acts, **{"scale": 0.9, **kw})

f.thumb("दानी रन्तिदेव")
f.shot(1, place=KUTIR, title={"hindi": "राजा रन्तिदेव", "x": 0.24, "y": 0.14},
       cast=[RANTI(0.3, [a(0.4, "offer"), a(3.6, "raise_arm")], opts={"held": "kalash"}), PYASA(0.56, [a(1.8, "bow")])], camera=cam(0.4, 0.5, 0.04))
f.shot(2, place=DAAN_SABHA, cast=[RAJA(0.3, [a(0.4, "offer"), a(3.2, "bless")]),
       c("praja", "villager", 0.52, "left", {"color": "terracotta", "held": "none"}, [a(1.4, "pranam")]), c("praja2", "woman", 0.72, "left", {"color": "teal", "headwear": "veil"}, [a(2.0, "bow")])],
       transition="glide", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.45))
f.shot(3, place=SOONA, cast=[RANTI(0.62, [a(0.4, "walk", to=0.45, dur=2.4), a(3.0, "close_eyes", dur=1)], "left")],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.5, 0.5, 0.05, "push"))
f.shot(4, place=KUTIR_RAAT, cast=[RANTI(0.28, [a(0.4, "bow")], opts={"pose": "sitg"}), RANI(0.48, [a(2.0, "close_eyes", dur=1.2)], opts={"pose": "sitg"}),
       PUTRA(0.64, [a(3.0, "bow")], "left", opts={"pose": "sitg"})], sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 4.6}], camera=cam(0.45, 0.55, 0.05))
f.shot(5, place=KUTIR_BHOR, transition="dissolve", cast=[RANTI(0.28, [a(3.4, "raise_arm")], opts={"pose": "sitg"}),
       RANI(0.46, None, opts={"pose": "sitg"}), c("sevak", "villager", 1.1, "left", {"color": "ochre", "held": "kalash"}, [a(0.4, "walk", to=0.68, dur=2.4), a(3.0, "offer")])],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.shot(6, place=KUTIR, cast=[RANTI(0.32, [a(2.2, "pranam")]), VIPRA(1.1, [a(0.3, "walk", to=0.66, dur=2.2)])], transition="dissolve", camera=cam(0.5))
f.shot(7, place=KUTIR, cast=[RANTI(0.32, [a(0.4, "bow"), a(2.4, "offer")], opts={"held": "kalash"}), VIPRA(0.66, [a(4.2, "bless")])],
       sfx=[{"t": 4.2, "kind": "bell"}], camera=cam(0.5))
# 8 a shudra guest; remembering the Lord, the king feeds him too
f.shot(8, place=KUTIR, cast=[RANTI(0.32, [a(2.8, "close_eyes", dur=0.8), a(4.0, "offer")], opts={"held": "kalash"}), ATITHI(1.1, [a(0.4, "walk", to=0.64, dur=2.2), a(5.2, "bow")])],
       camera=cam(0.5))
f.shot(9, place=KUTIR_SANJH, cast=[RANTI(0.32, [a(3.4, "startle")], opts={"held": "kalash"}), VRIDDH(1.1, [a(0.3, "walk", to=0.68, dur=2.8)])],
       transition="dissolve", camera=cam(0.55))
f.shot(10, place=KUTIR_SANJH, cast=[RANTI(0.32, [a(0.4, "offer")], opts={"held": "kalash"}), VRIDDH(0.68, [a(2.6, "bow")])], camera=cam(0.5))
f.shot(11, place=KUTIR_SANJH, cast=[RANTI(0.4, [a(0.6, "raise_arm"), a(3.0, "close_eyes", dur=1)], opts={"pose": "sitg", "held": "kalash"})],
       sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.42, 0.55, 0.05, "push"))
f.shot(12, place=KUTIR_SANJH, cast=[RANTI(0.32, [a(3.8, "startle")], opts={"held": "kalash"}), PYASA(1.1, [a(0.4, "walk", to=0.66, dur=2.4), a(3.2, "raise_arm")])],
       camera=cam(0.5))
# 13 parched himself, the king hears the pitiful voice and is filled with compassion: he still HOLDS the water
f.shot(13, place=KUTIR_SANJH, cast=[RANTI(0.34, [a(0.4, "close_eyes", dur=1.2), a(2.6, "turn"), a(4.4, "bow")], opts={"held": "kalash"}), PYASA(0.66, [a(1.4, "raise_arm"), a(5.6, "bow")])],
       camera=cam(0.45, 0.5, 0.05))
# 14-15 he speaks his vow, water still in hand
f.shot(14, place=KUTIR_SANJH, cast=[RANTI(0.38, [a(0.4, "speak"), a(2.8, "raise_arm"), a(5.0, "bow")], opts={"held": "kalash"}), PYASA(0.68, [a(3.6, "bow")])],
       camera=cam(0.45, 0.5, 0.05, "push"))
f.shot(15, place=KUTIR_SANJH, cast=[RANTI(0.38, [a(0.4, "pranam"), a(2.6, "close_eyes", dur=1)], opts={"held": "kalash"}), PYASA(0.68, None)],
       sfx=[{"t": 0.3, "kind": "drone_tanpura"}], camera=cam(0.42, 0.5, 0.05, "rise"))
# 16 only now he gives the water; then the guests reveal their true forms
f.shot(16, upto="तभी", place=KUTIR_SANJH, cast=[RANTI(0.38, [a(0.3, "give", item="kalash", **{"with": "pyasa"})], opts={"held": "kalash"}), PYASA(0.62, [a(2.4, "bow")])],
       sfx=[{"t": 0.3, "kind": "water_flow"}], camera=cam(0.5))
f.shot(16, place=DARSHAN, cast=[BRAHMA(0.22, [a(1.4, "enter_fade")]), VISHNU(0.5, [a(0.3, "enter_fade")]), SHIVA(0.78, [a(0.9, "enter_fade")])],
       transition="slit", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(17, place=DARSHAN, cast=[BRAHMA(0.22, [a(2.4, "bless")]), VISHNU(0.5, [a(0.4, "bless")]), SHIVA(0.78, [a(4.4, "bless")])],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04))
f.shot(18, place=DARSHAN, cast=[RANTI(0.24, [a(0.4, "bow"), a(3.0, "pranam")]), VISHNU(0.6, [a(4.2, "bless")])],
       transition="dissolve", camera=cam(0.45, 0.5, 0.04))
f.shot(19, place=KUTIR_BHOR, add=[{"piece": "flowers", "count": 16}], cast=[RANTI(0.34, [a(0.4, "offer")], opts={"held": "kalash"}),
       c("praja", "villager", 0.56, "left", {"color": "terracotta", "held": "none"}, [a(2.4, "bow")]), c("praja2", "woman", 0.76, "left", {"color": "teal", "headwear": "veil"}, [a(3.0, "pranam")])],
       transition="glide", camera=cam(0.5))
f.shot(20, place=KSHIR, cast=[VISHNU(0.5, [a(0.3, "bless")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.42, 0.04))
f.save("Rantidev")
