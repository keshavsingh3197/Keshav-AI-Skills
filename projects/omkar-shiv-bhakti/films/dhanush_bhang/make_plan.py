import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
RAM = lambda x=0.5, acts=None, facing="right", **kw: c("ram", "ram", x, facing, None, acts, **kw)
LAK = lambda x=0.2, acts=None, facing="right", **kw: c("lakshman", "lakshman", x, facing, None, acts, **kw)
SITA = lambda x=0.7, acts=None, facing="left", opts=None, **kw: c("sita", "sita", x, facing, opts, acts, **kw)
JANAK = lambda x=0.8, acts=None, facing="left", **kw: c("janak", "king", x, facing, {"color": "cream", "held": "none"}, acts, **kw)
VM = lambda x=0.15, acts=None, facing="right", **kw: c("vishvamitra", "sage", x, facing, None, acts, **kw)
K = lambda i, x, col, acts=None, facing="left", **kw: c(i, "king", x, facing, {"color": col}, acts, **{"scale": 0.9, **kw})

f.thumb("धनुष भंग")
# --- scene plan (Manas Bal 240-264) ---
NAGAR = f.place("janak_mahal", "राजा जनक का महल, मिथिला", sky="court", granth="Manas Bal 240-250",
                set=[{"piece": "rajmahal_inner", "time": "day"}])
RANG = f.place("dhanush_yajna", "धनुष यज्ञ की रंगभूमि", sky="court", granth="Manas Bal 250-264 (धनुषजग्य)",
               set=[{"piece": "yajna_shala"}])
DWAR = f.place("mithila_dwar", "मिथिला नगरी का द्वार, उत्सव", sky="chandni", granth="Manas Bal 264-265",
               set=[{"piece": "palace_gate", "name": "मिथिला", "petals": 40}])

f.shot(1, place=RANG, title={"hindi": "धनुष भंग"}, cast=[RAM(0.66, [a(0.6, "draw_bow", dur=1.6), a(2.6, "raise_arm")])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=NAGAR, transition="glide", cast=[JANAK(0.27, [a(0.4, "raise_arm")], "right"), SITA(0.74, [a(1.6, "pranam")])], sfx=[{"t": 0.3, "kind": "dhol"}], camera=cam(0.5))
f.shot(3, place=NAGAR, cast=[JANAK(0.27, [a(0.4, "point", dur=1.6), a(2.6, "offer")], "right"), SITA(0.74, [a(1.4, "close_eyes", dur=1)])], camera=cam(0.5))
f.shot(4, place=RANG, transition="glide", cast=[K("k1", 1.0, "oxblood", [a(0.3, "walk", to=0.8, dur=2)]), K("k2", 1.2, "indigo", [a(0.6, "walk", to=0.64, dur=2.2)]),
       K("k3", 1.4, "ochre", [a(0.9, "walk", to=0.3, dur=2.4)])], sfx=[{"t": 0.3, "kind": "war_horn"}], camera=cam(0.5))
f.shot(5, place=RANG, cast=[K("k1", 0.3, "oxblood", [a(0.4, "raise_arm"), a(2.0, "startle")], "right"), K("k2", 0.75, "indigo", [a(3.0, "nod")])], sfx=[{"t": 2.0, "kind": "thud"}], camera=cam(0.5))
f.shot(6, place=RANG, add=[{"piece": "dust"}], cast=[K("k1", 0.22, "oxblood", [a(0.4, "raise_arm"), a(2.4, "startle")], "right"), K("k2", 0.62, "indigo", [a(0.5, "raise_arm"), a(2.6, "startle")], "right"),
       K("k3", 0.8, "ochre", [a(0.6, "raise_arm"), a(2.8, "startle")])], sfx=[{"t": 2.4, "kind": "thud"}], camera=cam(0.5, 0.5, 0.04, "pull"))
f.shot(7, place=RANG, cast=[JANAK(0.74, [a(0.3, "mood", to="sad"), a(0.4, "raise_arm"), a(2.6, "close_eyes", dur=1)], "left")], sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.5, 0.45, 0.06, "push"))
f.shot(8, place=RANG, cast=[LAK(0.27, [a(0.2, "mood", to="angry"), a(0.4, "startle"), a(1.6, "raise_arm")]), RAM(0.7, [a(3.0, "nod")], "left")], sfx=[{"t": 0.4, "kind": "drums_low"}], camera=cam(0.4))
f.shot(9, place=RANG, cast=[VM(0.27, [a(0.4, "point", dur=1.6), a(2.6, "bless")]), RAM(0.7, [a(1.6, "turn")], "left")], camera=cam(0.45))
f.shot(10, place=RANG, cast=[VM(0.3, [a(2.2, "bless")]), RAM(0.6, [a(0.4, "bow")], "left")], camera=cam(0.4))
f.shot(11, place=RANG, add=[{"piece": "flowers", "count": 8}], cast=[SITA(0.76, [a(0.4, "pranam"), a(2.4, "close_eyes", dur=1.2)])], sfx=[{"t": 0.3, "kind": "bell"}],
       camera=cam(0.7, 0.5, 0.06, "push"))
f.shot(12, place=RANG, cast=[RAM(0.2, [a(0.4, "walk", to=0.66, dur=2.4)])], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(13, place=RANG, cast=[RAM(0.66, [a(0.3, "raise_arm"), a(1.4, "draw_bow", dur=2)])], sfx=[{"t": 1.4, "kind": "rope_creak"}], camera=cam(0.5, 0.45, 0.06, "push"))
f.shot(14, place=RANG, add=[{"piece": "lightning", "at": [0.8]}, {"piece": "flowers", "count": 20}], cast=[RAM(0.66, [a(0.4, "release"), a(1.8, "raise_arm")])],
       transition="slit", sfx=[{"t": 0.6, "kind": "strike"}, {"t": 0.8, "kind": "thunder"}], camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(15, place=RANG, add=[{"piece": "flowers", "count": 30}], cast=[RAM(0.66, [a(0.4, "bless")]), LAK(0.27, [a(0.2, "mood", to="smile"), a(1.4, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "dhol"}, {"t": 0.5, "kind": "conch"}], camera=cam(0.5))
f.shot(16, place=RANG, add=[{"piece": "flowers", "count": 20}], cast=[SITA(1.0, [a(0.3, "walk", to=0.7, dur=2.4)], opts={"held": "padma"}),
       c("sakhi", "woman", 1.2, "left", {"color": "terracotta"}, [a(0.5, "walk", to=0.86, dur=2.4)], scale=0.9), RAM(0.27)], camera=cam(0.55))
f.shot(17, place=RANG, add=[{"piece": "flowers", "count": 24}], cast=[SITA(0.76, [a(0.4, "offer"), a(2.6, "pranam")]), RAM(0.62, [a(1.6, "nod")])], sfx=[{"t": 0.6, "kind": "bell"}],
       camera=cam(0.5, 0.45, 0.06, "push"))
f.shot(18, place=DWAR, cast=[RAM(0.42, [a(0.4, "bless")]), SITA(0.62, [a(1.6, "pranam")])],
       transition="glide", camera=cam(0.5))
f.shot(19, place=DWAR,
       cast=[VM(0.15, [a(0.4, "raise_arm")]), RAM(0.42, [a(1.2, "bless")]), SITA(0.6, [a(1.8, "pranam")]), JANAK(0.84, [a(2.4, "pranam")])], camera=cam(0.5))
f.shot(20, place=DWAR,
       cast=[VM(0.15, [a(0.4, "bow")]), RAM(0.42), SITA(0.6), JANAK(0.84, [a(0.5, "bow")])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Dhanush Bhang")
