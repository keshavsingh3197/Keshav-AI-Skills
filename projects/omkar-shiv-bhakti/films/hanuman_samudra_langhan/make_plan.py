import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Valmiki Ramayana, Kishkindha 64-67, Sundara 1-2; Manas, Sundar 1-4) ----------------------------------
# the open ocean, a hundred yojanas (1)
SAGAR = f.place("sagar", "सौ योजन का सागर", sky="sea", granth="VR 4.67.1-5, 5.1.208",
                set=[{"piece": "sea"}, {"piece": "clouds", "count": 3}, {"piece": "birds", "count": 3, "x0": 0.1, "x1": 0.4, "y": 0.22}])
# the southern shore where the vanaras sat: day, dusk, the dawn he grows vast (2-5, 20)
TAT = f.place("dakshin_tat", "दक्षिण सागर तट", sky="day", granth="VR 4.64.1-16",
              set=[{"piece": "sea"}, {"piece": "palm", "x": 0.08}, {"piece": "palm", "x": 0.93, "scale": 0.8}])
TAT_SANJH = f.place("tat_sanjh", "सागर तट, संध्या: जामवंत", sky="dusk", granth="VR 4.66.28-37",
                    set=[{"piece": "sea"}, {"piece": "palm", "x": 0.08}, {"piece": "palm", "x": 0.93, "scale": 0.8}, {"piece": "stars"}])
TAT_BHOR = f.place("tat_bhor", "सागर तट, भोर: विशाल रूप", sky="sunrise", granth="VR 4.67.1-5",
                   set=[{"piece": "sea"}, {"piece": "palm", "x": 0.08}, {"piece": "sunrise", "x": 0.5, "y": 0.3}])
# Mount Mahendra by the sea, where he climbs, remembers Ram and leaps (6-7, 21)
MAHENDRA = f.place("mahendra", "महेंद्र पर्वत", sky="dawn", granth="VR 4.67.39-40, 5.1.5-42",
                   set=[{"piece": "mountain", "x": 0.5, "y": 0.64, "scale": 0.95, "tone": "#4b4b3e"}, {"piece": "sea"}, {"piece": "sunrise", "x": 0.8, "y": 0.34}])
# mid-ocean: Mainaka rises (8-9, 19), Surasa (10-14), Simhika in the storm (15)
MAINAK = f.place("mainak", "सागर से उठा मैनाक पर्वत", sky="sea", granth="VR 5.1.98-133",
                 set=[{"piece": "sea"}, {"piece": "clouds", "count": 3}, {"piece": "mountain", "x": 0.68, "y": 0.6, "scale": 1.15, "tone": "#3f5a33"}])
SURASA_PATH = f.place("surasa", "आकाश मार्ग, सुरसा", sky="sea", granth="VR 5.1.145-171",
                      set=[{"piece": "sea"}, {"piece": "clouds", "count": 3}])
SIMHIKA_PATH = f.place("simhika", "सागर, सिंहिका की छाया", sky="storm", granth="VR 5.1.182-196",
                       set=[{"piece": "sea"}, {"piece": "clouds", "count": 3}, {"piece": "lightning", "at": [3.8]}])
# Mount Lamba on the far shore (16), golden Lanka seen from it (17), entering Lanka by night (18)
LAMBA = f.place("lamba", "लंब पर्वत का शिखर", sky="dusk", granth="VR 5.1.208",
                set=[{"piece": "sea"}, {"piece": "mountain", "x": 0.55, "y": 0.66, "scale": 0.9, "tone": "#3f5a33"}, {"piece": "clouds", "count": 2}])
LANKA_DARSHAN = f.place("lanka_darshan", "शिखर से स्वर्ण लंका", sky="sunset", granth="VR 5.1.209-210",
                        set=[{"piece": "sea"}, {"piece": "mountain", "x": 0.14, "y": 0.7, "scale": 0.8, "tone": "#3f5a33"}, {"piece": "lanka", "x": 0.7, "scale": 0.8}, {"piece": "clouds", "count": 2}])
LANKA_RAAT = f.place("lanka_raat", "लंका, रात", sky="night", granth="VR 5.2.46-49",
                     set=[{"piece": "lanka", "x": 0.62, "scale": 0.8}, {"piece": "moon", "x": 0.2, "y": 0.2}])

HAN = lambda x=0.5, acts=None, facing="right", fly=False, **kw: c("hanuman", "hanuman", x, facing, {"pose": "fly" if fly else "stand"}, acts, **kw)
JAMB = lambda x=0.28, acts=None, facing="right", **kw: c("jambavan", "old_man", x, facing, {"color": "brown", "beard": "full", "held": "staff"}, acts, **kw)
VAN = lambda id_, x, acts=None, facing="right", **kw: c(id_, "vanara", x, facing, {"held": "none"}, acts, **kw)
MAIN = lambda x=0.68, acts=None, facing="left", **kw: c("mainak", "sage", x, facing, {"color": "cream", "held": "none"}, acts, **kw)
SURASA = lambda x=0.7, acts=None, scale=1.5, **kw: c("surasa", "vasuki", x, "left", None, acts, y=0.84, scale=scale, **kw)
SURASA_M = lambda x=0.7, acts=None, **kw: c("surasa_maa", "queen", x, "left", {"color": "teal", "headwear": "crown", "held": "none"}, acts, **kw)
SIMHIKA = lambda x=0.68, acts=None, **kw: c("simhika", "demon", x, "left", {"color": "black", "held": "none"}, acts, **kw)
RAMV = lambda x=0.66, acts=None, facing="left", **kw: c("ram", "ram_exile", x, facing, {"held": "none"}, acts, **kw)

f.thumb("हनुमान जी की छलांग")
f.shot(1, place=SAGAR, title={"hindi": "हनुमान जी की छलांग", "x": 0.74, "y": 0.14},
       cast=[HAN(-0.1, [a(0.3, "fly", to=0.45, y=0.58, dur=4.4)], fly=True, y=0.6)], sfx=[{"t": 0.3, "kind": "swish"}], camera=cam(0.35, 0.5, 0.03, "pan_right"))
f.shot(2, place=TAT, cast=[VAN("van1", -0.1, [a(0.4, "walk", to=0.2, dur=2.2)]), VAN("van2", 0.1, [a(0.6, "walk", to=0.42, dur=2.4)]), VAN("van3", 0.32, [a(0.8, "walk", to=0.64, dur=2.4), a(4.0, "raise_arm")])],
       transition="glide", sfx=[{"t": 0.3, "kind": "tabla"}], camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(3, place=TAT_SANJH, transition="dissolve", cast=[VAN("van1", 0.2, [a(1.4, "raise_arm")]), VAN("van2", 0.42), VAN("van3", 0.64, [a(0.4, "point", dur=1.6)])], camera=cam(0.6))
f.shot(4, place=TAT_SANJH, cast=[JAMB(0.28, [a(0.4, "raise_arm"), a(2.2, "point", dur=1.4), a(4.6, "offer")]), HAN(0.7, [a(3.2, "nod")], "left")],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.45))
f.shot(5, place=TAT_BHOR,
       cast=[VAN("van1", 0.12, [a(1.6, "startle")]), HAN(0.5, [a(0.4, "raise_arm"), a(3.0, "plant")], scale=1.3), VAN("van3", 0.88, [a(2.0, "raise_arm")], "left")],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(6, place=MAHENDRA, cast=[HAN(0.42, [a(0.4, "walk", to=0.5, dur=1.2), a(2.0, "pranam"), a(4.2, "bow")])], transition="dissolve",
       sfx=[{"t": 2.0, "kind": "bell"}], camera=cam(0.5, 0.5, 0.05))
f.shot(7, place=MAHENDRA, sky="day", cast=[HAN(0.3, [a(0.4, "fly", to=1.15, y=0.45, dur=4.2)], fly=True, y=0.6)], sfx=[{"t": 0.3, "kind": "swish"}],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(8, place=MAINAK,
       cast=[HAN(-0.1, [a(0.3, "fly", to=0.25, y=0.6, dur=2.0)], fly=True, y=0.6), MAIN(0.68, [a(1.0, "enter_fade"), a(3.4, "offer")])],
       transition="glide", camera=cam(0.5))
f.shot(9, place=MAINAK,
       cast=[HAN(0.35, [a(0.4, "offer"), a(2.0, "pranam"), a(4.6, "raise_arm")]), MAIN(0.68, [a(3.0, "bow")])], camera=cam(0.45))
f.shot(10, place=SURASA_PATH, cast=[HAN(-0.1, [a(0.3, "fly", to=0.25, y=0.6, dur=2.0)], fly=True, y=0.6), SURASA(0.7, [a(1.2, "enter_rise")])],
       transition="glide", sfx=[{"t": 1.0, "kind": "conch_dark"}], camera=cam(0.5))
f.shot(11, place=SURASA_PATH, cast=[HAN(0.25, None, fly=True, y=0.6), SURASA(0.7, [a(0.4, "roar")])], camera=cam(0.6))
f.shot(12, upto="तो", place=SURASA_PATH, cast=[HAN(0.2, [a(0.4, "raise_arm")], fly=True, y=0.6, scale=1.3), SURASA(0.72)], camera=cam(0.4))
f.shot(12, place=SURASA_PATH, cast=[HAN(0.2, None, fly=True, y=0.6, scale=1.3), SURASA(0.72, [a(0.3, "roar")], scale=1.95)], camera=cam(0.6))
f.shot(13, place=SURASA_PATH, cast=[SURASA(0.72, None, scale=1.95),
       HAN(0.25, [a(0.4, "fly", to=0.62, y=0.6, dur=1.6), a(3.2, "fly", to=0.25, y=0.58, dur=1.8)], fly=True, y=0.6, scale=0.35)],
       sfx=[{"t": 0.4, "kind": "swish"}, {"t": 3.2, "kind": "swish"}], camera=cam(0.5, 0.55, 0.05))
f.shot(14, place=SURASA_PATH, sky="sunrise", add=[{"piece": "flowers", "count": 14}],
       cast=[HAN(0.3, [a(1.8, "pranam")]), SURASA(0.72, [a(0.4, "exit_fade")]), SURASA_M(0.72, [a(0.8, "enter_fade"), a(4.2, "bless")])],
       transition="dissolve", sfx=[{"t": 0.6, "kind": "bell"}], camera=cam(0.55))
f.shot(15, place=SIMHIKA_PATH,
       cast=[HAN(0.25, [a(5.0, "fly", to=0.75, y=0.55, dur=2.0)], fly=True, y=0.6), SIMHIKA(0.68, [a(0.4, "enter_rise"), a(4.0, "exit_fade")])],
       sfx=[{"t": 0.3, "kind": "conch_dark"}, {"t": 3.8, "kind": "thunder"}], camera=cam(0.5))
# 16: he lands on the peak of Mount Lamba on the shore (Lanka not yet seen)
f.shot(16, place=LAMBA,
       cast=[HAN(0.05, [a(0.3, "fly", to=0.5, y=0.42, dur=2.4), a(2.8, "exit_fade")], fly=True, y=0.5, scale=0.8),
             HAN(0.55, [a(2.9, "enter_fade"), a(4.0, "raise_arm")], y=0.42, scale=0.6)], sfx=[{"t": 2.8, "kind": "thud"}],
       camera=cam(0.5, 0.5, 0.05))
# 17: from that peak he sees golden Lanka across the water
f.shot(17, place=LANKA_DARSHAN,
       cast=[HAN(0.14, [a(0.4, "turn"), a(1.4, "point", dur=1.4)], y=0.5, scale=0.55)], transition="slit", sfx=[{"t": 0.3, "kind": "conch"}],
       camera=cam(0.6, 0.5, 0.05))
f.shot(18, place=LANKA_RAAT,
       cast=[HAN(0.1, [a(0.4, "walk", to=0.3, dur=3.0), a(4.2, "walk", to=0.44, dur=2.0)], scale=0.5)], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.0}], camera=cam(0.4, 0.6, 0.06))
f.shot(19, place=MAINAK, sky="sunrise",
       cast=[HAN(0.36, [a(0.4, "raise_arm"), a(2.6, "pranam")]), MAIN(0.68, [a(1.6, "bow")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5, 0.45, 0.05))
f.shot(20, place=TAT_BHOR, add=[{"piece": "flowers", "count": 14}],
       cast=[HAN(0.32, [a(0.4, "bow")]), RAMV(0.66, [a(2.0, "bless")])], camera=cam(0.5))
f.shot(21, place=MAHENDRA, sky="sunrise", add=[{"piece": "flowers", "count": 20}],
       cast=[HAN(0.5, [a(0.4, "raise_arm")])], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.save("Hanuman Samudra Langhan")
