import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
JAT = lambda x=0.6, acts=None, facing="left", fly=False, **kw: c("jatayu", "jatayu", x, facing, {"pose": "fly"} if fly else None, acts, **kw)
RAVAN = lambda x=0.5, acts=None, facing="right", opts=None, **kw: c("ravan", "ravan", x, facing, opts, acts, **{"scale": 0.9, **kw})
SITA = lambda x=0.5, acts=None, facing="left", opts=None, **kw: c("sita", "sita", x, facing, opts, acts, **kw)
RAM = lambda x=0.3, acts=None, facing="right", **kw: c("ram", "ram_exile", x, facing, None, acts, **kw)
LAK = lambda x=0.15, acts=None, facing="right", **kw: c("lakshman", "lakshman_exile", x, facing, None, acts, **kw)

f.thumb("जटायु")
# --- scene plan (Manas Aranya 28-32) ---
PANCH = f.place("panchavati", "पंचवटी", sky="naya_din", granth="Manas Aranya 28",
                set=[{"piece": "panchavati", "x": 0.14, "scale": 1.6}, {"piece": "banyan", "x": 0.9}, {"piece": "hills"}, {"piece": "dust"}])
NABH = f.place("nabh", "आकाश मार्ग, वन के ऊपर", sky="day", granth="Manas Aranya 28-29",
               set=[{"piece": "mountains"}, {"piece": "clouds", "count": 4}])
VAN = f.place("van", "जटायु का वन", sky="naya_din", granth="Manas Aranya 29", set=[{"piece": "forest_deep"}])
MARG = f.place("marg", "मार्ग, जहाँ गीधराज गिरे", sky="sunset", granth="Manas Aranya 29-32",
               set=[{"piece": "banyan", "x": 0.88}, {"piece": "reeds"}, {"piece": "hills"}, {"piece": "ground_mist"}])
DHAM = f.place("hari_dham", "हरि धाम", sky="vaikuntha", granth="Manas Aranya 32", set=[{"piece": "stars"}, {"piece": "flowers", "count": 20}])

f.shot(1, place=MARG, title={"hindi": "जटायु"}, cast=[RAM(0.34, [a(0.4, "kneel", dur=1.2), a(2.0, "speak"), a(3.8, "bless"), a(5.8, "pranam")]), JAT(0.62, [a(1.2, "bow"), a(4.8, "bow")])],
       camera=cam(0.5, 0.5, 0.04))  # 1 the Lord calls the vulture "tata" and gives him farewell with his own hands
f.shot(2, place=PANCH,
       cast=[RAVAN(-0.3, [a(0.3, "walk", to=0.55, dur=3.0)], opts={"rides": "rath"}), SITA(-0.38, [a(0.3, "walk", to=0.47, dur=3.0), a(3.6, "raise_arm")], "right", y=0.62, scale=0.6)],
       sfx=[{"t": 0.3, "kind": "horse_whinny"}], camera=cam(0.5))
f.shot(3, place=NABH, cast=[SITA(0.5, [a(0.3, "mood", to="sad"), a(0.4, "raise_arm"), a(2.2, "startle"), a(4.0, "raise_arm")], "left")],
       sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.5, 0.45, 0.06, "push"))
f.shot(4, place=VAN, transition="glide", cast=[JAT(0.7, [a(0.4, "turn"), a(1.4, "startle"), a(3.6, "flap")], fly=True, y=0.42)], camera=cam(0.6))
f.shot(5, place=VAN, cast=[JAT(0.7, [a(0.4, "flap"), a(2.0, "flap")], fly=True, y=0.42), RAVAN(0.3, [a(1.0, "startle"), a(3.6, "raise_arm")])], sfx=[{"t": 0.4, "kind": "cloth_swish"}], camera=cam(0.5))
f.shot(6, place=VAN, add=[{"piece": "dust"}], cast=[JAT(0.85, [a(0.4, "fly", to=0.62, y=0.42, dur=1.6)], fly=True), RAVAN(0.4, [a(0.2, "mood", to="angry"), a(1.8, "startle"), a(2.4, "fall")])],
       sfx=[{"t": 0.4, "kind": "swish"}, {"t": 1.9, "kind": "clack"}], camera=cam(0.45))
f.shot(7, place=VAN, add=[{"piece": "dust"}], cast=[RAVAN(0.35, [a(0.6, "stagger"), a(2.6, "raise_arm")]), JAT(0.72, [a(1.4, "flap")], fly=True, y=0.45)],
       sfx=[{"t": 0.6, "kind": "thud"}], camera=cam(0.5))
f.shot(8, place=VAN, cast=[RAVAN(0.32, [a(0.4, "raise_arm"), a(3.4, "exit_fade")], opts={"held": "chandrahas"}), JAT(0.7, [a(1.4, "startle")])],
       sfx=[{"t": 1.4, "kind": "sword"}], camera=cam(0.5))
f.shot(9, place=MARG, transition="glide", cast=[JAT(0.55, [a(0.4, "bow"), a(3.2, "bow")])], sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.55, 0.6, 0.06, "push"))
f.shot(10, place=MARG, cast=[LAK(-0.15, [a(0.4, "walk", to=0.2, dur=2.6)]), RAM(-0.05, [a(0.3, "walk", to=0.38, dur=2.6)]), JAT(0.72, [a(3.4, "flap")])],
       camera=cam(0.5))
f.shot(11, place=MARG, cast=[RAM(0.38, [a(0.4, "walk", to=0.5, dur=1.2), a(2.0, "kneel", dur=1.2), a(3.4, "bless")]), JAT(0.66, None)],
       sfx=[{"t": 3.4, "kind": "bell"}], camera=cam(0.58, 0.55, 0.06, "push"))
f.shot(12, place=MARG, cast=[RAM(0.5, [a(0.4, "nod")]), JAT(0.66, [a(1.2, "flap"), a(3.6, "flap")])], camera=cam(0.58, 0.55, 0.05))
f.shot(13, place=MARG, cast=[RAM(0.5, [a(0.4, "offer"), a(2.8, "raise_arm")]), JAT(0.66)], camera=cam(0.58, 0.55, 0.05))
f.shot(14, place=MARG, cast=[RAM(0.5, [a(1.6, "close_eyes", dur=1.2)]), JAT(0.66, [a(0.4, "nod"), a(0.6, "flap"), a(3.8, "flap")])], camera=cam(0.58, 0.55, 0.05))
f.shot(15, place=MARG, cast=[RAM(0.5, [a(0.4, "pranam"), a(3.0, "bow")]), JAT(0.66, [a(1.6, "bow")])], camera=cam(0.58, 0.55, 0.06, "push"))
f.shot(16, place=MARG, cast=[RAM(0.45, [a(2.8, "bow")]), JAT(0.66, [a(0.6, "exit_fade")])], sfx=[{"t": 0.6, "kind": "dissolve"}], camera=cam(0.5))
f.shot(17, place=DHAM, cast=[c("jatayu_hari", "vishnu", 0.5, "right", {"pose": "darshan"}, [a(0.4, "enter_fade"), a(2.6, "bless")], scale=0.9)],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.42, 0.05), thumb=True)
f.shot(18, place=MARG, transition="glide", add=[{"piece": "fire", "x": 0.62}, {"piece": "smoke"}], cast=[RAM(0.38, [a(0.4, "offer"), a(2.6, "pranam")]), LAK(0.2, [a(1.6, "bow")])],
       sfx=[{"t": 0.3, "kind": "drone_tanpura"}], camera=cam(0.5))
f.shot(19, place=MARG, sky="dusk", add=[{"piece": "flowers", "count": 22}], cast=[RAM(0.5, [a(0.4, "bless"), a(3.8, "raise_arm")]), LAK(0.28, [a(1.6, "pranam")])],
       transition="dissolve", camera=cam(0.5))
f.shot(20, place=MARG, sky="dusk", add=[{"piece": "flowers", "count": 28}], cast=[RAM(0.5, [a(0.4, "bow")]), LAK(0.28, [a(0.6, "bow")])],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Jatayu")
