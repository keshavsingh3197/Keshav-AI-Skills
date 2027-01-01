import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
AJ = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("ajamil", "villager", x, facing, {"costume": "dhoti", "color": "cream", "beard": "short", "held": "none", **(opts or {})}, acts, **kw)
AJ_OLD = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("ajamil_old", "oldman", x, facing, {"costume": "dhoti", "color": "cream", "beard": "full", "beardColor": "white", "held": "staff", **(opts or {})}, acts, **kw)
SON = lambda x=0.6, acts=None, facing="left": c("narayan", "child", x, facing, {"color": "ochre", "canon": False}, acts, scale=0.85)
YD = lambda i, x, acts=None: c(i, "yama", x, "left", None, acts, scale=0.85)
VD = lambda i, x, acts=None: c(i, "vishnu", x, "right", None, acts, scale=0.85)


# --- scene plan (Bhagavatam 6.1.21-6.2.44): Kanyakubja town, the lanes of bad company, his plain house by day,
#     the same house at night (death and the dutas), the fire of the simile, Gangadvara, the vimana, Vaikuntha ---
NAGAR = f.place("nagar", "कान्यकुब्ज नगर", sky="subah", granth="SB 6.1.21",
                set=[{"piece": "city_gate", "x": 0.78}, {"piece": "palace", "x": 0.3}, {"piece": "banner", "x": 0.95, "color": "ochre"}])
GALI = f.place("gali", "नगर की गलियाँ, कुसंग", sky="dusk", granth="SB 6.1.21-22",
               set=[{"piece": "city_gate", "x": 0.18}, {"piece": "torch", "x": 0.9}, {"piece": "hut", "x": 0.62}])
CHORI = f.place("chori", "रात का मार्ग", sky="night", granth="SB 6.1.22",
                set=[{"piece": "hut", "x": 0.2}, {"piece": "stars"}, {"piece": "torch", "x": 0.06}])
GHAR = f.place("ghar", "अजामिल का घर (दिन)", sky="court", granth="SB 6.1.24-26", set=[{"piece": "rajmahal_inner", "simple": True, "time": "day"}])
RAAT = f.place("raat", "अजामिल का घर, मृत्यु की रात", sky="chandni", granth="SB 6.1.27-6.2.20",
               set=[{"piece": "rajmahal_inner", "simple": True, "time": "night"}])
AGNI = f.place("agni", "अग्नि और ईंधन (दृष्टांत)", sky="dawn", granth="SB 6.2.18", set=[{"piece": "yajna_shala"}])
GANGA = f.place("ganga", "गंगाद्वार, गंगा तट", sky="naya_din", granth="SB 6.2.39-43", set=[{"piece": "ganga_ghat", "time": "day"}])
VIMAN = f.place("viman", "दिव्य विमान", sky="sunrise", granth="SB 6.2.44",
                set=[{"piece": "clouds", "count": 4}, {"piece": "sunrise", "x": 0.5, "y": 0.35}, {"piece": "pushpak", "x": 0.5, "y": 0.42}])
DHAM = f.place("dham", "प्रभु का धाम", sky="kshir", set=[{"piece": "milk_ocean"}, {"piece": "clouds", "count": 3}])

f.thumb("अजामिल")
f.shot(1, place=RAAT, title={"hindi": "अजामिल", "x": 0.2}, cast=[YD("yd1", 0.6, [{"t": 0.6, "do": "enter_fade"}, {"t": 2.0, "do": "startle"}])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=NAGAR, cast=[AJ(-0.1, [{"t": 0.2, "do": "walk", "to": 0.5, "dur": 2.4}, {"t": 3.0, "do": "pranam"}])], transition="glide", title={"hindi": "कान्यकुब्ज"}, camera=cam(0.45))
f.shot(3, place=GALI, cast=[AJ(0.35, [{"t": 0.4, "do": "nod"}, {"t": 1.6, "do": "walk", "to": 0.6, "dur": 2}]),
       c("bad1", "man", 0.82, "left", {"color": "black", "held": "none"}, [{"t": 0.6, "do": "raise_arm"}])], transition="glide", camera=cam(0.5))
f.shot(4, place=CHORI, cast=[AJ(0.5, [{"t": 0.4, "do": "startle"}, {"t": 1.6, "do": "walk", "to": 0.82, "dur": 2}])], transition="dissolve", camera=cam(0.55))
f.shot(5, place=GHAR, cast=[AJ(0.27, [{"t": 0.6, "do": "bless"}]), SON(0.7, [{"t": 1.4, "do": "raise_arm"}])], transition="glide", camera=cam(0.5))
f.shot(6, place=GHAR, cast=[AJ(0.3, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 2.0, "do": "embrace", "with": "narayan", "dur": 1.6}]), SON(0.42)], camera=cam(0.4))
f.shot(7, place=RAAT, cast=[AJ_OLD(0.3, None, opts={"pose": "lie"}),
       YD("yd1", 1.1, [{"t": 0.3, "do": "walk", "to": 0.58, "dur": 2.2}]), YD("yd2", 1.25, [{"t": 0.5, "do": "walk", "to": 0.72, "dur": 2.2}]), YD("yd3", 1.4, [{"t": 0.7, "do": "walk", "to": 0.86, "dur": 2.2}])],
       transition="dissolve", camera=cam(0.55))
f.shot(8, place=RAAT, cast=[AJ_OLD(0.3, [{"t": 0.3, "do": "sit_up"}, {"t": 1.2, "do": "raise_arm"}], opts={"pose": "lie", "mood": "fear"}),
       YD("yd1", 0.62, [{"t": 1.6, "do": "startle"}])], sfx=[{"t": 1.2, "kind": "bell"}], camera=cam(0.4, 0.55, 0.06))
f.shot(9, place=RAAT, cast=[SON(0.7, [{"t": 0.6, "do": "turn"}]), AJ_OLD(0.3, [{"t": 1.4, "do": "raise_arm"}], opts={"pose": "sit"})], camera=cam(0.5))
f.shot(10, place=RAAT, add=[{"piece": "flowers", "count": 10}],
       cast=[VD("vd1", 0.16, [{"t": 0.3, "do": "enter_fade"}]), VD("vd2", 0.36, [{"t": 0.6, "do": "enter_fade"}]), YD("yd1", 0.74, [{"t": 1.6, "do": "startle"}])],
       transition="slit", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.45, 0.45, 0.06), thumb=True)
f.shot(11, place=RAAT, cast=[VD("vd1", 0.27, [{"t": 0.4, "do": "raise_arm"}]), YD("yd1", 0.64, [{"t": 1.2, "do": "startle"}]), YD("yd2", 0.82, [{"t": 1.4, "do": "startle"}])], camera=cam(0.5))
f.shot(12, place=RAAT, cast=[YD("yd1", 0.74, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.0, "do": "point", "dur": 1.4}]), VD("vd1", 0.27)], camera=cam(0.65))
f.shot(13, place=RAAT, cast=[VD("vd1", 0.27, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.2, "do": "bless"}]), YD("yd1", 0.74)], camera=cam(0.35))
f.shot(14, place=AGNI, cast=[VD("vd1", 0.24, [{"t": 0.6, "do": "point", "dur": 1.4}])], transition="glide", camera=cam(0.5, 0.55, 0.06))
f.shot(15, place=AGNI, add=[{"piece": "flowers", "count": 20}], cast=[VD("vd1", 0.27, [{"t": 0.4, "do": "bless"}]), VD("vd2", 0.74, [{"t": 1.0, "do": "raise_arm"}])],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(16, place=RAAT, cast=[YD("yd1", 0.62, [{"t": 0.4, "do": "turn"}, {"t": 1.0, "do": "exit_fade"}]), YD("yd2", 0.8, [{"t": 0.6, "do": "exit_fade"}]),
       AJ_OLD(0.27, [{"t": 2.2, "do": "stand"}], opts={"pose": "sit"})], transition="glide", camera=cam(0.45))
f.shot(17, place=GANGA, cast=[AJ_OLD(0.4, [{"t": 0.4, "do": "pranam"}, {"t": 2.2, "do": "bow"}])], transition="dissolve", title={"hindi": "गंगाद्वार"}, camera=cam(0.45))
f.shot(18, place=VIMAN, cast=[VD("vd1", 0.22, [{"t": 0.4, "do": "bless"}]), AJ_OLD(0.5, [{"t": 0.8, "do": "fly", "to": 0.5, "y": 0.5, "dur": 2.4}])],
       transition="glide", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.42, 0.05, "rise"))
f.shot(19, place=DHAM, cast=[c("vishnu", "vishnu", 0.5, "right", {"pose": "darshan"}, [{"t": 0.3, "do": "enter_fade"}], scale=0.95)], transition="dissolve", camera=cam(0.5, 0.42))
f.shot(20, place=DHAM, add=[{"piece": "flowers", "count": 22}],
       cast=[c("vishnu", "vishnu", 0.5, "right", {"pose": "darshan"}, [{"t": 0.8, "do": "bless"}, {"t": 4.6, "do": "raise_arm"}], scale=0.95)], camera=cam(0.5, 0.42, 0.04))
f.shot(21, place=DHAM, add=[{"piece": "flowers", "count": 26}],
       cast=[c("vishnu", "vishnu", 0.5, "right", {"pose": "darshan"}, None, scale=0.95)], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.42, 0.04))
f.save("Ajamil")
