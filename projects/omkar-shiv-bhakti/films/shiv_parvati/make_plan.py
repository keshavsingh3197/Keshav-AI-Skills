import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
PAR = lambda x=0.45, acts=None, facing="right", pose=None, **kw: c("parvati", "parvati", x, facing, {"pose": pose} if pose else None, acts, **kw)
SHIVA = lambda x=0.6, acts=None, facing="left", pose=None, **kw: c("shiva", "shiva", x, facing, {"pose": pose} if pose else None, acts, **kw)
RISHI = lambda i, x, acts=None, facing="left": c(i, "sage", x, facing, None, acts, scale=0.9)


# --- scene plan (Manas Bal, doha 64-103): Kailash, Himachal's palace, the forest she walks into, the snow slope of
#     her tapas (night of Aparna, then day of the Saptarshi), the wedding procession at dusk, the wedding mandap ---
KAIL = f.place("kail", "कैलाश", sky="kailash", granth="Manas Bal 75-77, 88", set=[{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3}])
HIMA = f.place("hima", "हिमाचल का राजभवन", sky="court", granth="Manas Bal 64-66", set=[{"piece": "rajmahal_inner", "time": "day"}])
BAN = f.place("ban", "तप के लिए वन", sky="subah", granth="Manas Bal 73", set=[{"piece": "forest_deep"}])
TAP_N = f.place("tap_n", "हिमालय पर तप, अपर्णा", sky="chandni", granth="Manas Bal 73-74", set=[{"piece": "kedarnath", "shrine": False, "time": "night"}])
TAP_D = f.place("tap_d", "हिमालय का तपस्थल, सप्तऋषि", sky="subah", granth="Manas Bal 74-81", set=[{"piece": "kedarnath", "shrine": False, "time": "day"}])
BARAT = f.place("barat", "शिव की बारात, हिमालय मार्ग", sky="dusk", granth="Manas Bal 92-95",
                set=[{"piece": "himalaya"}, {"piece": "torch", "x": 0.1}, {"piece": "torch", "x": 0.95}, {"piece": "smoke"}])
MANDAP = f.place("mandap", "हिमाचल के घर विवाह मंडप", sky="court", granth="Manas Bal 99-101", set=[{"piece": "yajna_shala"}])

f.thumb("शिव पार्वती")
f.shot(1, place=KAIL, title={"hindi": "शिव पार्वती", "x": 0.22}, cast=[SHIVA(0.55, [{"t": 1.0, "do": "bless"}], pose="darshan", scale=0.95)], camera=cam(0.5, 0.45, 0.04))
f.shot(2, place=HIMA, cast=[c("himachal", "king", 0.74, "left", {"color": "cream"}, [{"t": 1.6, "do": "bless"}]), PAR(0.3, [{"t": 0.4, "do": "enter_fade"}], scale=0.8)], transition="glide", camera=cam(0.5))
f.shot(3, place=HIMA, cast=[c("narad", "narad", 0.74, "left", None, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.0, "do": "point", "dur": 1.4}]),
       c("himachal", "king", 0.27, "right", {"color": "cream"}, [{"t": 2.6, "do": "pranam"}])], camera=cam(0.6))
f.shot(4, place=BAN, cast=[PAR(0.1, [{"t": 0.2, "do": "walk", "to": 0.45, "dur": 2.6}, {"t": 3.2, "do": "pranam"}])], transition="glide", camera=cam(0.45))
f.shot(5, place=BAN, add=[{"piece": "flowers", "count": 10}], cast=[PAR(0.45, [{"t": 0.4, "do": "close_eyes", "dur": 1}, {"t": 2.0, "do": "pranam"}])], camera=cam(0.45, 0.5, 0.05, "pan_left"))
f.shot(6, place=TAP_N, cast=[PAR(0.45, [{"t": 0.6, "do": "kneel", "dur": 1}, {"t": 2.2, "do": "close_eyes", "dur": 1}])], transition="dissolve", camera=cam(0.45, 0.55, 0.06))
f.shot(7, place=TAP_D, add=[{"piece": "flowers", "count": 20}], cast=[PAR(0.45, [{"t": 0.4, "do": "open_eyes"}, {"t": 1.4, "do": "raise_arm"}])],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.45, 0.4, 0.04, "rise"))
f.shot(8, place=KAIL, cast=[SHIVA(0.74, [{"t": 0.4, "do": "point", "dur": 1.4}]), RISHI("r1", 0.18, [{"t": 1.6, "do": "bow"}], "right"), RISHI("r2", 0.4, [{"t": 1.8, "do": "bow"}], "right")],
       transition="glide", camera=cam(0.5))
f.shot(9, place=TAP_D, cast=[PAR(0.27), RISHI("r1", 0.62, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.0, "do": "point", "dur": 1.2}]), RISHI("r2", 0.8)], transition="glide", camera=cam(0.55))
f.shot(10, place=TAP_D, cast=[PAR(0.27), RISHI("r1", 0.62, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.2, "do": "nod"}]), RISHI("r2", 0.8)], camera=cam(0.5))
f.shot(11, place=TAP_D, cast=[PAR(0.3, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.0, "do": "speak", "dur": 2}]), RISHI("r1", 0.7)], camera=cam(0.35, 0.45, 0.06))
f.shot(12, place=TAP_D, cast=[PAR(0.4, [{"t": 0.4, "do": "pranam"}, {"t": 2.0, "do": "bless"}])], transition="slit",
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.4, 0.45, 0.06), thumb=True)
f.shot(13, place=TAP_D, add=[{"piece": "flowers", "count": 20}], cast=[PAR(0.27), RISHI("r1", 0.6, [{"t": 0.4, "do": "bow"}]), RISHI("r2", 0.78, [{"t": 0.8, "do": "raise_arm"}])], camera=cam(0.5))
f.shot(14, place=KAIL, cast=[SHIVA(0.5, [{"t": 0.4, "do": "nod"}, {"t": 1.4, "do": "bless"}], pose="darshan", scale=0.95)], transition="glide", camera=cam(0.5, 0.42))
f.shot(15, place=BARAT,
       cast=[SHIVA(0.35, [{"t": 0.4, "do": "raise_arm"}], "right", scale=0.9), c("nandi", "nandi", 0.62, "left", None, [{"t": 1.0, "do": "nod"}], scale=0.8),
             c("gana1", "vanara", 0.85, "left", {"color": "black", "held": "none"}, [{"t": 0.8, "do": "raise_arm"}], scale=0.7)], transition="glide", sfx=[{"t": 0.4, "kind": "dhol"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(16, place=MANDAP, cast=[SHIVA(0.27, None, "right"), PAR(0.74, [{"t": 0.6, "do": "pranam"}], "left")], transition="glide", sfx=[{"t": 0.6, "kind": "bell"}], camera=cam(0.5))
f.shot(17, place=MANDAP, add=[{"piece": "flowers", "count": 44}],
       cast=[SHIVA(0.27, [{"t": 0.6, "do": "bless"}], "right"), PAR(0.74, [{"t": 1.4, "do": "bow"}], "left")], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(18, place=KAIL, add=[{"piece": "flowers", "count": 20}], cast=[SHIVA(0.36, [{"t": 0.4, "do": "bless"}], "right", scale=0.95), PAR(0.64, None, "left", scale=0.9)],
       transition="dissolve", camera=cam(0.5, 0.45))
f.shot(19, place=KAIL, add=[{"piece": "flowers", "count": 24}], cast=[SHIVA(0.36, None, "right", scale=0.95), PAR(0.64, [{"t": 0.8, "do": "pranam"}], "left", scale=0.9)],
       camera=cam(0.5, 0.45, 0.04))
f.shot(20, place=KAIL, add=[{"piece": "flowers", "count": 28}], cast=[SHIVA(0.36, [{"t": 0.4, "do": "raise_arm"}], "right", scale=0.95), PAR(0.64, None, "left", scale=0.9)],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04))
f.save("Shiv Parvati")
