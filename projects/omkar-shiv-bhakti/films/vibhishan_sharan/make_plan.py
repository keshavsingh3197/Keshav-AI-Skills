import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
RAM = lambda x=0.3, acts=None, facing="right", **kw: c("ram", "ram_exile", x, facing, None, acts, **kw)
LAK = lambda x=0.14, acts=None, facing="right", **kw: c("lakshman", "lakshman_exile", x, facing, None, acts, **kw)
VIBH = lambda x=0.7, acts=None, facing="left", opts=None, **kw: c("vibhishan", "king", x, facing, {"color": "indigo", "held": "none", **(opts or {})}, acts, **kw)
RAVAN = lambda x=0.78, acts=None, facing="left", opts=None, **kw: c("ravan", "ravan", x, facing, opts, acts, **{"scale": 0.9, **kw})
HAN = lambda x=0.55, acts=None, facing="right", **kw: c("hanuman", "hanuman", x, facing, None, acts, **kw)
SUG = lambda x=0.45, acts=None, facing="right", **kw: c("sugriva", "vanara", x, facing, {"headwear": "crown", "held": "none"}, acts, **kw)

f.thumb("विभीषण शरणागति")
# --- scene plan (Manas Sundar 38-49) ---
SABHA = f.place("lanka_sabha", "लंका की सभा", sky="asur_hall", granth="Manas Sundar 38-41",
                set=[{"piece": "lanka_hall"}, {"piece": "lanka_throne", "x": 0.78}, {"piece": "torches"}])
LANKA = f.place("lanka_bahar", "लंका से निकलते हुए", sky="dusk", granth="Manas Sundar 41-42",
                set=[{"piece": "lanka", "x": 0.78, "scale": 0.6}, {"piece": "palm", "x": 0.12}])
SAGAR = f.place("sagar", "सागर के ऊपर, प्रभु की ओर", sky="sea", granth="Manas Sundar 42",
                set=[{"piece": "sea"}, {"piece": "lanka", "x": 0.9, "scale": 0.35}])
SHIVIR = f.place("shivir", "सागर तट पर प्रभु का शिविर", sky="subah", granth="Manas Sundar 42-46",
                 set=[{"piece": "tent", "x": 0.86}, {"piece": "palm", "x": 0.1}, {"piece": "banner", "x": 0.7}])
TAT = f.place("tat", "सागर तट, राजतिलक", sky="sanjh", granth="Manas Sundar 49",
              set=[{"piece": "sea"}, {"piece": "foreground", "kind": "shore"}, {"piece": "lanka", "x": 0.88, "scale": 0.4}])
TAT_BHOR = f.place("tat_bhor", "सागर तट, सबके लिए शरण", sky="sunrise", granth="Manas Sundar 44",
                   set=[{"piece": "sea"}, {"piece": "foreground", "kind": "shore"}, {"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 24}])

f.shot(1, place=SHIVIR, title={"hindi": "विभीषण शरणागति"}, cast=[RAM(0.4, [a(0.8, "embrace", **{"with": "vibhishan"})]), VIBH(0.6)], camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=SABHA, transition="glide", cast=[RAVAN(0.78, None, opts={"pose": "sit"}), VIBH(-0.1, [a(0.3, "walk", to=0.42, dur=2.2), a(2.8, "pranam")], "right")], sfx=[{"t": 0.3, "kind": "drums_low"}],
       camera=cam(0.55))
f.shot(3, place=SABHA, cast=[RAVAN(0.78, [a(2.6, "turn")], opts={"pose": "sit"}), VIBH(0.42, [a(0.4, "offer"), a(1.6, "speak", dur=2), a(3.8, "offer")], "right")], camera=cam(0.55))
f.shot(4, place=SABHA, cast=[RAVAN(0.66, [a(0.2, "mood", to="angry"), a(0.4, "raise_arm"), a(1.4, "point", dur=1.2)]), VIBH(0.38, [a(1.6, "startle"), a(2.6, "walk", to=0.22, dur=1)], "right")],
       sfx=[{"t": 1.6, "kind": "thud"}], camera=cam(0.5))
f.shot(5, place=LANKA, cast=[VIBH(0.6, [a(0.4, "raise_arm"), a(2.0, "walk", to=-0.2, dur=3)])], camera=cam(0.45))
f.shot(6, place=SAGAR, cast=[VIBH(0.85, [a(0.3, "fly", to=0.2, y=0.5, dur=4.2)])], sfx=[{"t": 0.3, "kind": "swish"}],
       camera=cam(0.5, 0.5, 0.03, "pan_left"))
f.shot(7, place=SHIVIR, transition="glide", cast=[SUG(0.35, [a(0.4, "point", dur=1.6), a(2.4, "raise_arm")]), c("v1", "vanara", 0.55, "right", {"held": "none"}, [a(1.2, "startle")], scale=0.8), VIBH(0.86, [a(3.6, "pranam")])],
       camera=cam(0.5))
f.shot(8, place=SHIVIR, cast=[RAM(0.35, [a(0.2, "mood", to="smile"), a(0.4, "bless"), a(1.4, "speak", dur=2)]), SUG(0.6, [a(3.2, "bow")], "left")], camera=cam(0.45))
f.shot(9, place=SHIVIR, add=[{"piece": "flowers", "count": 18}], cast=[RAM(0.5, [a(0.4, "raise_arm"), a(2.8, "bless")])], sfx=[{"t": 0.3, "kind": "conch"}],
       camera=cam(0.5, 0.45, 0.05, "rise"))
f.shot(10, place=SHIVIR, cast=[HAN(0.3, [a(0.2, "mood", to="smile"), a(0.4, "raise_arm"), a(1.6, "walk", to=0.55, dur=1.6)]), VIBH(0.8, [a(3.4, "pranam")])], camera=cam(0.55))
f.shot(11, place=SHIVIR, cast=[RAM(0.2, [a(3.2, "bless")]), VIBH(0.78, [a(0.4, "walk", to=0.62, dur=1.4), a(2.2, "startle")])], camera=cam(0.5))
f.shot(12, place=SHIVIR, cast=[RAM(0.3, [a(3.4, "nod")]), VIBH(0.6, [a(0.4, "kneel", dur=1), a(1.6, "pranam"), a(3.8, "bow")])], camera=cam(0.5))
f.shot(13, place=SHIVIR, add=[{"piece": "flowers", "count": 18}], cast=[RAM(0.4, [a(0.6, "embrace", **{"with": "vibhishan"})]), VIBH(0.6)],
       transition="slit", sfx=[{"t": 2.2, "kind": "bell"}], camera=cam(0.5, 0.5, 0.06, "push"), thumb=True)
f.shot(14, place=SHIVIR, add=[{"piece": "flowers", "count": 18}], cast=[RAM(0.42, [a(0.4, "speak", dur=2), a(1.4, "bless")]), VIBH(0.6, [a(2.6, "bow")])], camera=cam(0.5))
f.shot(15, place=TAT, transition="glide", add=[{"piece": "flowers", "count": 12}], cast=[RAM(0.38, [a(0.4, "offer"), a(2.6, "bless")]), VIBH(0.6, [a(1.4, "kneel", dur=1.2)], opts={"headwear": "crown"}),
       LAK(0.16, [a(2.0, "raise_arm")])], sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5))
f.shot(16, place=TAT, cast=[RAM(0.3, [a(0.4, "point", dur=1.6), a(3.2, "raise_arm")]), VIBH(0.52, [a(2.0, "pranam")], opts={"headwear": "crown"})],
       camera=cam(0.55))
f.shot(17, place=TAT, cast=[RAM(0.38, [a(0.4, "bless")]), VIBH(0.6, [a(1.4, "bow"), a(3.8, "bow")], opts={"headwear": "crown"})], camera=cam(0.5))
f.shot(18, place=TAT_BHOR, cast=[RAM(0.5, [a(0.4, "bless"), a(3.6, "raise_arm")])], transition="dissolve",
       camera=cam(0.5, 0.45, 0.05, "push"))
f.shot(19, place=TAT_BHOR,
       cast=[LAK(0.16, [a(0.6, "pranam")]), RAM(0.42, [a(0.4, "bless")]), HAN(0.62, [a(1.0, "pranam")], "left"), VIBH(0.82, [a(1.4, "pranam"), a(3.6, "bow")], opts={"headwear": "crown"})],
       camera=cam(0.5))
f.shot(20, place=TAT_BHOR,
       cast=[LAK(0.16, [a(0.4, "bow")]), RAM(0.42), HAN(0.62, [a(0.5, "bow")], "left"), VIBH(0.82, [a(0.6, "bow")], opts={"headwear": "crown"})], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Vibhishan Sharan")
