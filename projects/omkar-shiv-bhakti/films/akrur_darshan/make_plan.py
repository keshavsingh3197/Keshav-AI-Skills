import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Shrimad Bhagavatam 10.36-10.41) ---------------------------------------------------------------------
# Kamsa's hall in Mathura (2)
KANS_SABHA = f.place("kans_sabha", "मथुरा, कंस का भवन", sky="asur_hall", granth="SB 10.36.28-37", set=[{"piece": "asur_hall"}])
# Mathura's gate and the road to Gokula, on the chariot at dawn (3-4)
MATHURA_MARG = f.place("mathura_marg", "मथुरा से गोकुल का मार्ग", sky="dawn", granth="SB 10.38.1-23",
                       set=[{"piece": "city_gate", "x": 0.13}, {"piece": "trees"}, {"piece": "dust", "x": 0.4, "y": 0.722}])
# Gokula at sunset: the footprints, the dust, the embrace (5-7); Gokula at sunrise: the chariot leaves, the gopis weep (8-9)
GOKUL_SANJH = f.place("gokul_sanjh", "गोकुल, सूर्यास्त", sky="sanjh", granth="SB 10.38.24-37",
                      set=[{"piece": "vraj_gokul", "time": "dusk"}])
GOKUL_BHOR = f.place("gokul_bhor", "गोकुल, अगली सुबह", sky="bhor", granth="SB 10.39.13-37",
                     set=[{"piece": "vraj_gokul", "time": "day"}])
# the Yamuna where Akrura stops to bathe; the chariot waits on the sand (1, 10, 12, 16-19)
YAMUNA = f.place("yamuna", "यमुना तट, स्नान का घाट", sky="subah", granth="SB 10.39.38-43, 10.41.1-4",
                 set=[{"piece": "yamuna_bank", "time": "day"}])
# inside the water: Krishna and Balarama, then Ananta Shesha and the four-armed Lord with the devas (11, 13-15)
JAL = f.place("jal", "यमुना के जल में", sky="teal", granth="SB 10.39.41",
              set=[{"piece": "waves"}, {"piece": "lotus_lake"}, {"piece": "clouds", "count": 2}])
SHESH = f.place("shesh", "जल में शेषशायी भगवान", sky="kshir", granth="SB 10.39.44-57",
                set=[{"piece": "milk_ocean", "y": 0.78}, {"piece": "clouds", "count": 3}])

AKRUR = lambda x=0.3, acts=None, facing="right", **kw: c("akrur", "man", x, facing, {"costume": "dhoti", "color": "cream", "beard": "full", "headwear": "turban", "held": "none"}, acts, **kw)
AKRUR_R = lambda x=0.5, acts=None, driver="none", **kw: c("akrur_rath" if driver == "none" else "akrur_rath_k", "man", x, "right",
                                                         {"costume": "dhoti", "color": "cream", "beard": "full", "headwear": "turban", "held": "none"}, acts,
                                                         rides="rath", mount_opts={"driver": driver}, **kw)
BAL_R = lambda x=0.5, acts=None, **kw: c("balaram_rath", "balaram", x, "right", None, acts,
                                         rides="rath", mount_opts={"driver": "krishna"}, **kw)
BAL = lambda x=0.78, acts=None, facing="left", pose=None, **kw: c("balaram", "balaram", x, facing, {"pose": pose} if pose else None, acts, **kw)
KRS = lambda x=0.55, acts=None, facing="left", pose=None, **kw: c("krishna", "krishna", x, facing, {"pose": pose} if pose else None, acts, **kw)
VISH = lambda x=0.5, acts=None, facing="left", pose="darshan", **kw: c("vishnu", "vishnu", x, facing, {"pose": pose}, acts, **kw)
KANS = lambda x=0.8, acts=None, facing="left", **kw: c("kans", "king", x, facing, {"color": "black", "headwear": "crown", "beard": "short", "held": "sword"}, acts, **kw)
DEV = lambda x=0.15, acts=None, facing="right", **kw: c("dev", "king", x, facing, {"color": "white", "headwear": "crown", "held": "none"}, acts, **kw)
RISHI = lambda x=0.85, acts=None, facing="left", **kw: c("rishi", "sage", x, facing, {"color": "cream", "held": "none"}, acts, **kw)
GOPI = lambda id_, x, color, acts=None, facing="right", **kw: c(id_, "woman", x, facing, {"color": color, "held": "none"}, acts, **kw)

f.thumb("अक्रूर जी के दर्शन")
f.shot(1, place=YAMUNA, title={"hindi": "अक्रूर जी के दर्शन", "x": 0.5, "y": 0.13},
       cast=[AKRUR(0.27, [a(0.4, "raise_arm"), a(3.0, "bow")])], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.35, 0.5, 0.04))
f.shot(2, place=KANS_SABHA, cast=[AKRUR(0.22, [a(4.2, "bow")]), KANS(0.8, [a(0.4, "raise_arm"), a(2.2, "point", dur=1.4)])],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.6, 0.5, 0.05))
f.shot(3, place=MATHURA_MARG,
       cast=[AKRUR(0.42, [a(0.4, "raise_arm"), a(2.8, "pranam")])], transition="glide", sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5, 0.5, 0.05))
f.shot(4, place=MATHURA_MARG, cast=[AKRUR_R(-0.5, [a(0.4, "walk", to=0.5, dur=3.2), a(4.2, "raise_arm")])], sfx=[{"t": 0.3, "kind": "tabla"}],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(5, place=GOKUL_SANJH, add=[{"piece": "dust", "x": 0.6, "y": 0.722, "at": 1.4}], cast=[AKRUR(0.2, [a(0.4, "walk", to=0.4, dur=1.6), a(2.4, "point", dur=1.4)])],
       camera=cam(0.5, 0.55, 0.05))
f.shot(6, place=GOKUL_SANJH, add=[{"piece": "dust", "x": 0.52, "y": 0.722, "at": 2.0}],
       cast=[AKRUR(0.4, [a(0.4, "kneel", dur=1.0), a(1.8, "bow")])], camera=cam(0.45, 0.6, 0.06))
f.shot(7, place=GOKUL_SANJH,
       cast=[AKRUR(0.36, [a(2.6, "raise_arm")]), KRS(0.6, [a(0.4, "embrace", **{"with": "akrur"})]), BAL(0.82, [a(3.4, "walk", to=0.72, dur=1.2)])],
       sfx=[{"t": 0.4, "kind": "bansuri"}], camera=cam(0.45))
f.shot(8, place=GOKUL_BHOR, cast=[AKRUR_R(0.36, [a(0.4, "walk", to=0.6, dur=3.6), a(4.2, "raise_arm")], driver="krishna")], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(9, place=GOKUL_BHOR, cast=[AKRUR_R(0.45, [a(0.4, "walk", to=0.7, dur=3.6)], driver="krishna"),
       GOPI("gopi1", 0.13, "oxblood", [a(1.0, "weep", dur=2.4)]), GOPI("gopi2", 0.26, "teal", [a(1.8, "walk", to=0.32, dur=1.6), a(3.6, "weep", dur=2.0)])],
       sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.35, 0.5, 0.04))
f.shot(10, place=YAMUNA, cast=[AKRUR(0.4, [a(0.4, "walk", to=0.27, dur=1.8), a(3.2, "bow")], "left"), BAL_R(0.66)], transition="dissolve", camera=cam(0.35))
f.shot(11, place=JAL, cast=[AKRUR(0.16, [a(2.4, "startle"), a(4.6, "raise_arm")]), KRS(0.46, [a(0.4, "enter_fade")], "left", pose="sitg"),
       BAL(0.7, [a(0.6, "enter_fade")], pose="sitg")], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.55, 0.05))
f.shot(12, place=YAMUNA, cast=[AKRUR(0.24, [a(0.4, "startle")]), BAL_R(0.66, [a(2.0, "raise_arm")])], camera=cam(0.5))
f.shot(13, place=SHESH,
       cast=[c("shesha", "sheshnag5", 0.46, "left", None, [a(0.4, "enter_fade")], y=0.86, scale=0.9, layer=0), VISH(0.46, [a(0.8, "enter_fade"), a(4.2, "bless")], pose="recline", y=0.7)],
       transition="slit", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.55, 0.05))
f.shot(14, place=SHESH, add=[{"piece": "flowers", "count": 16}],
       cast=[DEV(0.15, [a(0.4, "bow")]), VISH(0.5, [a(2.2, "bless")]), RISHI(0.85, [a(1.2, "bow"), a(4.2, "raise_arm")])], sfx=[{"t": 0.3, "kind": "bell"}],
       camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(15, place=SHESH, add=[{"piece": "flowers", "count": 16}], cast=[AKRUR(0.28, [a(0.4, "raise_arm"), a(2.4, "pranam"), a(4.4, "bow")]), VISH(0.68, [a(3.0, "bless")])],
       camera=cam(0.4, 0.5, 0.05))
f.shot(16, place=YAMUNA, cast=[AKRUR(-0.1, [a(0.4, "walk", to=0.24, dur=1.8), a(3.2, "pranam")]), BAL_R(0.66, [a(2.4, "bless")])], transition="dissolve",
       camera=cam(0.5))
f.shot(17, place=YAMUNA, cast=[AKRUR(0.27, [a(2.6, "nod")]), KRS(0.74, [a(0.4, "raise_arm")])], sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.55))
f.shot(18, upto="मैंने", place=YAMUNA, cast=[AKRUR(0.27, [a(0.4, "raise_arm"), a(3.0, "offer")]), KRS(0.74, [a(1.8, "nod")])], camera=cam(0.4))
f.shot(18, place=YAMUNA,
       cast=[KRS(0.5, [a(0.3, "bless")], pose="darshan")], transition="dissolve", sfx=[{"t": 0.2, "kind": "bell"}], camera=cam(0.5, 0.45, 0.05))
f.shot(19, place=YAMUNA, cast=[AKRUR(0.27, [a(0.4, "bow")]), KRS(0.74, [a(1.6, "bless")], pose="darshan")],
       camera=cam(0.5))
f.shot(20, place=GOKUL_BHOR,
       cast=[AKRUR(0.22, [a(0.4, "pranam")]), KRS(0.52, [a(0.4, "bless")], pose="darshan"), BAL(0.78, [a(0.6, "bless")])], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.save("Akrur Darshan")
