import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
RAM = lambda x=0.35, acts=None, facing="right", **kw: c("ram", "ram", x, facing, None, acts, **kw)
LAK = lambda x=0.2, acts=None, facing="right", **kw: c("lakshman", "lakshman", x, facing, None, acts, **kw)
VM = lambda x=0.5, acts=None, facing="right", **kw: c("vishvamitra", "sage", x, facing, None, acts, **kw)
AHA = lambda x=0.65, acts=None, facing="left", opts=None, **kw: c("ahalya", "woman", x, facing, {"color": "cream", **(opts or {})}, acts, **kw)

SHILA = {"piece": "pillar", "x": 0.66}
f.thumb("अहल्या उद्धार")
# --- scene plan (Manas Bal 209-211) ---
MARG = f.place("marg", "मिथिला का मार्ग, वन में", sky="subah", granth="Manas Bal 209", set=[{"piece": "forest_deep"}])
SUNA = f.place("suna_ashram", "गौतम ऋषि का सूना आश्रम", sky="dusk", granth="Manas Bal 209-210",
               set=[{"piece": "parnakuti", "x": 0.86}, {"piece": "banyan", "x": 0.12}, {"piece": "ground_mist"}, SHILA])
DIVYA = f.place("ashram_divya", "आश्रम, जहाँ तपपुंज अहल्या प्रकट हुईं", sky="bhor", granth="Manas Bal 210 chhand",
                set=[{"piece": "parnakuti", "x": 0.14}, {"piece": "banyan", "x": 0.87}, {"piece": "birds", "count": 4}, {"piece": "flowers", "count": 18}])

f.shot(1, place=SUNA, title={"hindi": "अहल्या उद्धार"}, add=[{"piece": "flowers", "count": 8}], cast=[RAM(0.3, [a(0.6, "walk", to=0.45, dur=2), a(3.0, "bless")])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=MARG, transition="glide",
       cast=[VM(-0.1, [a(0.3, "walk", to=0.62, dur=3.6)]), RAM(-0.1, [a(0.7, "walk", to=0.44, dur=3.4)]), LAK(-0.1, [a(1.1, "walk", to=0.27, dur=3.2)])], camera=cam(0.45, 0.6, 0.03, "pan_right"))
f.shot(3, place=SUNA, transition="glide", cast=[VM(0.15, [a(0.3, "walk", to=0.4, dur=2), a(3.0, "point", dur=1.4)]), RAM(0.0, [a(0.5, "walk", to=0.27, dur=2)]), LAK(-0.15, [a(0.7, "walk", to=0.14, dur=2)])],
       camera=cam(0.5))
f.shot(4, place=SUNA, cast=[RAM(0.3, [a(0.4, "turn")]), LAK(0.15, [a(0.8, "startle")]), VM(0.5, [a(2.4, "raise_arm")], "left")], camera=cam(0.5, 0.5, 0.04, "pan_right"))
f.shot(5, place=SUNA, cast=[RAM(0.3, [a(0.4, "walk", to=0.42, dur=1.8), a(2.8, "point", dur=1.4)])], sfx=[{"t": 0.4, "kind": "drone_tanpura"}], camera=cam(0.55, 0.6, 0.06, "push"))
f.shot(6, place=SUNA, cast=[RAM(0.42, [a(0.4, "turn"), a(1.2, "speak", dur=2)], "left"), VM(0.2, [a(2.8, "nod")])], camera=cam(0.45))
f.shot(7, place=SUNA, cast=[VM(0.3, [a(0.4, "speak", dur=2), a(1.6, "point", dur=1.6)]), RAM(0.45, [a(3.2, "nod")], "left")], camera=cam(0.5))
f.shot(8, place=SUNA, cast=[VM(0.3, [a(0.4, "close_eyes", dur=1), a(1.6, "bow")]), RAM(0.45, [a(2.6, "pranam")], "left")], sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.6, 0.65, 0.06, "push"))
f.shot(9, place=SUNA, cast=[VM(0.3, [a(0.4, "offer")]), RAM(0.45, [a(2.2, "nod")], "left")], camera=cam(0.5))
f.shot(10, place=SUNA, cast=[VM(0.3, [a(0.4, "pranam")]), RAM(0.45, [a(1.8, "turn")], "left")], camera=cam(0.5))
f.shot(11, place=SUNA, set=[p for p in f.places[SUNA]["set"] if p is not SHILA and p.get("piece") != "pillar"] + [{"piece": "pillar", "x": 0.66, "at": 2.7}, {"piece": "flowers", "count": 12}], cast=[RAM(0.3, [a(0.4, "walk", to=0.52, dur=2.2)])],
       transition="slit", sfx=[{"t": 2.6, "kind": "bell"}, {"t": 2.6, "kind": "slit_riser"}], camera=cam(0.55, 0.6, 0.06, "push"))
f.shot(12, place=DIVYA, transition="dissolve", add=[{"piece": "sunrise", "x": 0.62, "y": 0.4}],
       cast=[AHA(0.65, [a(0.4, "enter_fade")]), RAM(0.4, [a(2.2, "bless")])], sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.55, 0.5, 0.05), thumb=True)
f.shot(13, place=DIVYA, cast=[AHA(0.65, [a(0.4, "pranam")]), RAM(0.4, [a(2.2, "bless")])], camera=cam(0.5))
f.shot(14, place=DIVYA, cast=[AHA(0.6, [a(0.4, "close_eyes", dur=1.2), a(2.0, "bow")]), RAM(0.38)], camera=cam(0.55, 0.5, 0.06, "push"))
f.shot(15, place=DIVYA, cast=[AHA(0.6, [a(0.4, "speak", dur=2), a(1.2, "pranam")]), RAM(0.38, [a(3.0, "nod")])], camera=cam(0.5))
f.shot(16, place=DIVYA, cast=[AHA(0.6, [a(0.4, "mood", to="smile"), a(0.6, "raise_arm")]), RAM(0.38, [a(2.2, "bless")])], camera=cam(0.5))
f.shot(17, place=DIVYA, add=[{"piece": "clouds", "count": 3}],
       cast=[AHA(0.62, [a(0.4, "bow"), a(3.4, "exit_fade")]), RAM(0.38, [a(2.4, "bless")])], sfx=[{"t": 3.4, "kind": "dissolve"}], camera=cam(0.5))
f.shot(18, place=MARG, transition="glide",
       cast=[LAK(0.25, [a(0.4, "pranam")]), RAM(0.5, [a(1.2, "bless")]), VM(0.75, [a(2.0, "raise_arm")], "left")], camera=cam(0.5, 0.6))
f.shot(19, place=MARG,
       cast=[LAK(0.25), RAM(0.5, [a(0.4, "bless")]), VM(0.75, [a(1.6, "pranam"), a(4.0, "raise_arm")], "left")], camera=cam(0.5, 0.55, 0.04))
f.shot(20, place=MARG,
       cast=[LAK(0.25, [a(0.4, "bow")]), RAM(0.5), VM(0.75, [a(0.6, "bow")], "left")], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.6))
f.save("Ahalya Uddhar")
