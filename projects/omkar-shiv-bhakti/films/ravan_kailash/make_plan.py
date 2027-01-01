import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Valmiki Ramayana, Uttara Kanda 15-16) -------------------------------------------------------------------
# Mahadeva's mountain by the Sharavana reed forest (popularly Kailash): seen from below (1, 7, 10-11), its summit
# where Shiva and Parvati sit (8-9, 14-16, 18), Nandi at the approach (4-6), dusk and night of the long praise (12-13)
PARVAT = f.place("parvat", "महादेव का पर्वत", sky="kailash", granth="VR 7.16.1-10",
                 set=[{"piece": "kailash", "x": 0.56, "y": 0.3}, {"piece": "clouds", "count": 2}])
SHIKHAR = f.place("shikhar", "पर्वत शिखर, शिव पार्वती", sky="kailash", granth="VR 7.16.25-27, 7.16.36-45",
                  set=[{"piece": "kailash", "x": 0.5, "y": 0.22}, {"piece": "clouds", "count": 3}])
DWAR = f.place("nandi_dwar", "पर्वत का मार्ग, नन्दी", sky="kailash", granth="VR 7.16.9-19",
               set=[{"piece": "kailash", "x": 0.36, "y": 0.22}, {"piece": "reeds"}, {"piece": "clouds", "count": 2}])
NEECHE = f.place("neeche", "पर्वत के नीचे, रावण की भुजाएँ", sky="kailash", granth="VR 7.16.25-31",
                 set=[{"piece": "kailash", "x": 0.5, "y": 0.2}, {"piece": "floor_crack", "x": 0.5}, {"piece": "dust", "x": 0.5, "y": 0.722, "at": 1.0}])
STUTI_RAAT = f.place("stuti_raat", "सहस्र वर्ष की स्तुति, रात", sky="kailash", granth="VR 7.16.35",
                     set=[{"piece": "kailash", "x": 0.6, "y": 0.22}, {"piece": "stars"}, {"piece": "lamp", "x": 0.84}])
# the flight in the Pushpaka from Kubera's Alaka toward the Sharavana, and the halt (2-3)
VIMAN = f.place("viman", "पुष्पक में, शरवण वन की ओर", sky="sunset", granth="VR 7.15.44, 7.16.1-2",
                set=[{"piece": "clouds", "count": 4}, {"piece": "hills"}, {"piece": "reeds"}, {"piece": "trees"}, {"piece": "pushpak", "x": 0.45, "y": 0.52}])
SHARAVAN = f.place("sharavan", "शरवण के पास, विमान रुका", sky="kailash", granth="VR 7.16.2-5",
                   set=[{"piece": "kailash", "x": 0.74, "y": 0.22}, {"piece": "reeds"}, {"piece": "clouds", "count": 2}, {"piece": "pushpak", "x": 0.34, "y": 0.52}])

RAVAN = lambda x=0.7, acts=None, facing="left", opts=None, **kw: c("ravan", "ravan", x, facing, opts, acts, **{"scale": 0.9, **kw})
NANDI = lambda x=0.3, acts=None, facing="right", **kw: c("nandi", "nandi", x, facing, None, acts, **kw)
SHIVA = lambda x=0.6, acts=None, facing="left", pose=None, **kw: c("shiva", "shiva", x, facing, {"pose": pose} if pose else None, acts, **kw)
PAR = lambda x=0.78, acts=None, facing="left", pose=None, **kw: c("parvati", "parvati", x, facing, {"pose": pose} if pose else None, acts, **kw)
MANTRI = lambda x=0.25, acts=None, facing="right", **kw: c("mantri", "rakshasa", x, facing, {"held": "none"}, acts, **kw)

f.thumb("रावण और कैलाश")
f.shot(1, place=PARVAT, title={"hindi": "रावण और कैलाश"}, cast=[RAVAN(0.28, [a(0.4, "raise_arm"), a(3.4, "point", dur=1.2)], "right", scale=0.8)],
       sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.45, 0.5, 0.04))
# 2: after beating Kubera he flies on toward the Sharavana (reed forest), not home: reeds ahead on the right
f.shot(2, place=VIMAN,
       cast=[RAVAN(0.45, [a(0.4, "raise_arm"), a(2.6, "point", dur=1.2), a(3.8, "raise_arm")], "right", y=0.52, scale=0.5)], transition="glide",
       sfx=[{"t": 0.3, "kind": "tabla"}], camera=cam(0.45, 0.45, 0.04, "pan_right"))
# 3: the vimana stops over Mahadeva's mountain beside the Sharavana reed forest
f.shot(3, place=SHARAVAN,
       cast=[RAVAN(0.34, [a(1.2, "startle")], "right", y=0.52, scale=0.5)], sfx=[{"t": 1.2, "kind": "thud"}], camera=cam(0.4, 0.45, 0.05))
f.shot(4, place=DWAR, add=[{"piece": "flowers", "count": 10, "x0": 0.05, "x1": 0.5}], cast=[NANDI(0.3, [a(0.6, "nod")]),
       RAVAN(0.76, [a(2.6, "raise_arm")])], transition="glide", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.35, 0.55, 0.05))
f.shot(5, place=DWAR, cast=[NANDI(0.3), RAVAN(0.76, [a(0.3, "mood", to="laugh"), a(0.4, "raise_arm"), a(2.2, "point", dur=1.2)])], camera=cam(0.7, 0.5, 0.05))
f.shot(6, place=DWAR, sky="dusk", cast=[NANDI(0.2, [a(0.4, "nod")]), c("vanar_chhaya", "vanara", 0.42, "right", {"held": "none"}, [a(1.6, "enter_fade"), a(5.0, "exit_fade")], scale=0.85),
       RAVAN(0.78, [a(0.1, "mood", to="calm"), a(3.4, "startle")], scale=0.8)], sfx=[{"t": 1.6, "kind": "conch_dark"}], camera=cam(0.5))
f.shot(7, place=NEECHE, cast=[RAVAN(0.5, [a(0.2, "mood", to="angry"), a(0.4, "raise_arm"), a(3.4, "pound")], "right")], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.5, 0.45, 0.05, "push"))
f.shot(8, place=SHIKHAR, add=[{"piece": "floor_crack", "x": 0.5, "at": 0.6}, {"piece": "crack_light", "x": 0.5, "y": 0.7, "at": 0.6}],
       cast=[SHIVA(0.34, None, "right", pose="meditate", scale=0.9), PAR(0.68, [a(1.6, "startle")])], sfx=[{"t": 0.5, "kind": "thud"}], camera=cam(0.55))
f.shot(9, place=SHIKHAR, cast=[SHIVA(0.34, [a(0.6, "nod"), a(3.2, "bless")], "right", pose="meditate", scale=0.9), PAR(0.68, [a(5.0, "pranam")])],
       sfx=[{"t": 3.4, "kind": "thunder"}], camera=cam(0.38, 0.5, 0.05, "push"))
f.shot(10, place=NEECHE, cast=[RAVAN(0.5, [a(0.4, "startle"), a(1.8, "kneel")], "right")], sfx=[{"t": 0.3, "kind": "thud"}], camera=cam(0.5, 0.5, 0.05))
f.shot(11, place=NEECHE, sky="storm", add=[{"piece": "lightning", "at": [1.0, 2.8]}],
       cast=[RAVAN(0.5, [a(0.4, "raise_arm")], "right")], sfx=[{"t": 1.2, "kind": "thunder"}, {"t": 3.0, "kind": "storm_wind"}], camera=cam(0.5, 0.45, 0.05, "pull"))
f.shot(12, place=PARVAT, sky="dusk", cast=[MANTRI(-0.1, [a(0.3, "walk", to=0.24, dur=2.0), a(2.8, "offer")]), RAVAN(0.66, [a(0.6, "kneel"), a(4.2, "nod")])],
       transition="dissolve", camera=cam(0.45))
f.shot(13, place=STUTI_RAAT, cast=[RAVAN(0.34, [a(0.1, "mood", to="sad"), a(0.3, "kneel"), a(2.4, "raise_arm")], "right"),
       SHIVA(0.68, None, "left", pose="meditate", scale=0.85)], sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.0}], camera=cam(0.4, 0.55, 0.05))
f.shot(14, place=SHIKHAR, add=[{"piece": "flowers", "count": 20}], cast=[RAVAN(0.2, [a(1.4, "raise_arm"), a(4.2, "bow")], "right"),
       SHIVA(0.52, [a(0.4, "bless")], pose="darshan", scale=0.95), PAR(0.8, [a(2.4, "bless")])],
       transition="slit", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(15, place=SHIKHAR, add=[{"piece": "flowers", "count": 20}], cast=[RAVAN(0.2, [a(2.4, "bow")], "right"),
       SHIVA(0.52, [a(0.4, "bless"), a(4.4, "raise_arm")], pose="darshan", scale=0.95), PAR(0.8, [a(5.4, "nod")])], camera=cam(0.45, 0.45, 0.04))
f.shot(16, place=SHIKHAR, cast=[RAVAN(0.3, [a(0.6, "raise_arm")], "right", opts={"held": "chandrahas"}), SHIVA(0.66, [a(0.3, "offer")], "left", pose="stand")],
       sfx=[{"t": 0.6, "kind": "sword"}], camera=cam(0.45))
f.shot(17, place=SHIKHAR, sky="dawn", add=[{"piece": "sunrise", "x": 0.5, "y": 0.4}], cast=[RAVAN(0.3, [a(0.4, "bow"), a(3.0, "pranam")], "right", opts={"held": "chandrahas"}),
       SHIVA(0.72, [a(1.6, "bless")], "left", pose="meditate", scale=0.9)], transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(18, place=SHIKHAR, add=[{"piece": "flowers", "count": 26}], cast=[NANDI(0.26), SHIVA(0.56, [a(0.3, "bless")], pose="darshan", scale=0.95)],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.04))
f.save("Ravan and Kailash")
