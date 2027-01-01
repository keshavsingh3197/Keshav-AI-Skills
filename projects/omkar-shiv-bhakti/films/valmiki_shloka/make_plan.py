import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Valmiki Ramayana, Bala Kanda 1-2, 4) -------------------------------------------------------------------
# Valmiki's ashram near the Tamasa (near the Ganga): Narada's visit by day, Brahma at dawn, composing by lamp (2-6, 14-18)
ASH = f.place("ashram", "तमसा के पास वाल्मीकि आश्रम", sky="day", granth="VR 1.2.3, 1.1.1",
              set=[{"piece": "parnakuti", "x": 0.85, "scale": 1.6}, {"piece": "palm", "x": 0.08}, {"piece": "hills"}, {"piece": "reeds"}])
ASH_BHOR = f.place("ashram_bhor", "आश्रम, भोर: ब्रह्मा जी प्रकट", sky="dawn", granth="VR 1.2.20-24",
                   set=[{"piece": "parnakuti", "x": 0.85, "scale": 1.6}, {"piece": "palm", "x": 0.08}, {"piece": "sunrise", "x": 0.5, "y": 0.34}, {"piece": "hills"}])
ASH_RAAT = f.place("ashram_raat", "आश्रम, दीप के पास रचना", sky="night", granth="VR 1.4.2",
                   set=[{"piece": "parnakuti", "x": 0.82, "scale": 1.5}, {"piece": "lamp", "x": 0.56}, {"piece": "stars"}, {"piece": "hills"}])
# the Tamasa bathing place: the krauncha pair near the bank, the hunter, the first verse (7-13, 19)
TAMASA = f.place("tamasa", "तमसा नदी का तट", sky="subah", granth="VR 1.2.4-14",
                 set=[{"piece": "river", "y": 0.6}, {"piece": "reeds"}, {"piece": "tree", "x": 0.68}, {"piece": "hills"}])
TAMASA_SANJH = f.place("tamasa_karuna", "तमसा तट, मादा क्रौंच का विलाप", sky="dusk", granth="VR 1.2.11-14",
                       set=[{"piece": "river", "y": 0.6}, {"piece": "reeds"}, {"piece": "tree", "x": 0.68}, {"piece": "ground_mist"}])
SHLOKA = f.place("shloka", "तमसा तट: पहला श्लोक", sky="sunrise", granth="VR 1.2.15",
                 set=[{"piece": "river", "y": 0.6}, {"piece": "reeds"}, {"piece": "sunrise", "x": 0.62, "y": 0.4}, {"piece": "flowers", "count": 14}])
# Narada's story: Ram in Ayodhya (5b, 6, 20)
AYODHYA = f.place("ayodhya", "अयोध्या, श्री राम का दरबार", sky="court", granth="VR 1.1.8-97",
                  set=[{"piece": "ram_court", "name": "अयोध्या"}])
DWAR = f.place("ram_dwar", "अयोध्या का राजद्वार", sky="ayodhya", granth="VR 1.1.7-97",
               set=[{"piece": "palace_gate", "time": "sun", "name": False}])
# "while mountains and rivers stand" (16)
PARVAT = f.place("parvat_nadi", "पर्वत और नदियाँ", sky="sunrise", granth="VR 1.2.36",
                 set=[{"piece": "himalaya"}, {"piece": "river", "y": 0.6}, {"piece": "trees"}])

VAL = lambda x=0.35, acts=None, facing="right", opts=None, **kw: c("valmiki", "valmiki", x, facing, {"eyes": "open", **(opts or {})}, acts, **kw)
NARAD = lambda x=0.68, acts=None, facing="left", **kw: c("narad", "narad", x, facing, None, acts, **kw)
BRAHMA = lambda x=0.68, acts=None, facing="left", rides=None, **kw: c("brahma", "brahma", x, facing, None, acts, rides=rides, **kw)
KRAUNCH = lambda id_, x, acts=None, facing="left", **kw: c(id_, "crow", x, facing, None, acts, **{"y": 0.455, "scale": 0.9, **kw})
RAM = lambda x=0.3, acts=None, facing="right", **kw: c("ram", "ram", x, facing, {"held": "none"}, acts, **kw)

f.thumb("पहला श्लोक")
f.shot(1, place=SHLOKA, sky="dawn", title={"hindi": "पहला श्लोक", "x": 0.22, "y": 0.14}, cast=[VAL(0.45, [a(0.4, "raise_arm"), a(3.4, "bless")], "left")], camera=cam(0.6, 0.5, 0.04))
f.shot(2, place=ASH, cast=[VAL(0.2, [a(0.4, "walk", to=0.5, dur=3), a(4.0, "pranam")])], sfx=[{"t": 0.3, "kind": "bansuri"}],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(3, place=ASH, cast=[NARAD(0.66, [a(0.4, "enter_fade"), a(3.0, "bless")]), VAL(0.36, [a(1.8, "bow")])], sfx=[{"t": 0.4, "kind": "sitar"}], camera=cam(0.5))
f.shot(4, place=ASH, cast=[VAL(0.36, [a(0.4, "raise_arm"), a(2.0, "speak", dur=2), a(4.4, "offer")]), NARAD(0.66, [a(5.6, "nod")])], camera=cam(0.4))
f.shot(5, upto="इक्ष्वाकु", place=ASH, cast=[VAL(0.36), NARAD(0.66, [a(0.3, "raise_arm")])], camera=cam(0.6))
f.shot(5, place=AYODHYA, cast=[RAM(0.5, [a(0.3, "bless")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.5, 0.05))
f.shot(6, place=DWAR,
       cast=[c("lakshman", "lakshman", 0.16, "right", {"held": "none"}, [a(1.8, "pranam")]), RAM(0.36, [a(0.4, "bless")], "right"), c("sita", "sita", 0.58, "left", None, [a(2.4, "pranam")]),
             c("hanuman", "hanuman", 0.86, "left", None, [a(1.2, "bow"), a(4.2, "raise_arm")])], camera=cam(0.5))
f.shot(7, place=TAMASA, cast=[NARAD(0.75, [a(0.4, "bless"), a(1.6, "exit_fade")]), VAL(0.25, [a(0.8, "pranam"), a(3.0, "walk", to=0.5, dur=2.6)])], camera=cam(0.5))
f.shot(8, place=TAMASA, cast=[KRAUNCH("kraunch_m", 0.6, [a(0.4, "flap")], "right", y=0.74, scale=1.6), KRAUNCH("kraunch_f", 0.7, [a(3.6, "flap")], y=0.74, scale=1.6),
       VAL(0.15, [a(0.4, "walk", to=0.26, dur=1.6), a(4.0, "raise_arm")])], sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.6, 0.45, 0.04, "push"))
f.shot(9, place=TAMASA, cast=[c("nishad", "archer", 0.14, "right", None, [a(0.4, "draw_bow", dur=1.4), a(2.0, "release")]),
       KRAUNCH("kraunch_m", 0.6, [a(2.2, "exit_fade")], "right", y=0.74, scale=1.6), KRAUNCH("kraunch_f", 0.7, [a(2.4, "startle")], y=0.74, scale=1.6)], sfx=[{"t": 2.0, "kind": "swish"}], camera=cam(0.5))
f.shot(10, place=TAMASA_SANJH, transition="dissolve", cast=[KRAUNCH("kraunch_f", 0.705, [a(0.4, "flap"), a(2.6, "flap")])], sfx=[{"t": 0.3, "kind": "sarangi"}],
       camera=cam(0.7, 0.42, 0.06, "push"))
f.shot(11, place=TAMASA_SANJH, cast=[VAL(0.32, [a(0.4, "startle"), a(2.2, "close_eyes", dur=1.6), a(4.4, "raise_arm")]), KRAUNCH("kraunch_f", 0.705)],
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 7.0}], camera=cam(0.35, 0.5, 0.05, "push"))
f.shot(12, place=SHLOKA,
       cast=[VAL(0.45, [a(0.4, "raise_arm"), a(3.2, "bless")])], transition="slit", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.45, 0.45, 0.06, "push"), thumb=True)
f.shot(13, place=TAMASA, cast=[VAL(0.45, [a(0.4, "startle"), a(2.0, "speak", dur=2), a(4.2, "raise_arm")])], camera=cam(0.45))
f.shot(14, place=ASH_BHOR, cast=[VAL(0.15, [a(0.3, "walk", to=0.34, dur=1.8), a(3.4, "bow")]),
       BRAHMA(0.64, [a(1.6, "enter_fade")], rides="hamsa")], sfx=[{"t": 1.6, "kind": "conch"}], camera=cam(0.5))
f.shot(15, place=ASH_BHOR, add=[{"piece": "flowers", "count": 10}],
       cast=[BRAHMA(0.64, [a(0.4, "speak", dur=3.0), a(0.8, "bless"), a(4.0, "speak", dur=2.4), a(4.4, "point", dur=1.4)]), VAL(0.34, [a(2.2, "pranam"), a(6.4, "bow")])], camera=cam(0.55))
f.shot(16, place=PARVAT,
       cast=[BRAHMA(0.64, [a(0.4, "raise_arm"), a(5.6, "exit_fade")]), VAL(0.34, [a(3.0, "bow")])], sfx=[{"t": 5.6, "kind": "dissolve"}], camera=cam(0.5, 0.45, 0.03, "rise"))
f.shot(17, place=ASH_RAAT, cast=[VAL(0.4, [a(0.4, "raise_arm"), a(3.6, "bow")], opts={"pose": "sit"})],
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.0}], camera=cam(0.45, 0.55, 0.05, "push"))
f.shot(18, place=ASH_BHOR, sky="sunrise", add=[{"piece": "flowers", "count": 18}], transition="dissolve",
       cast=[c("shishya1", "sage", 0.2, "right", {"color": "cream", "beard": "short", "held": "none"}, [a(1.2, "pranam")]), VAL(0.5, [a(0.4, "bless")]),
             c("shishya2", "sage", 0.8, "left", {"color": "cream", "beard": "short", "held": "none"}, [a(1.6, "bow")])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.shot(19, place=TAMASA, sky="sunrise", add=[{"piece": "flowers", "count": 14}], cast=[VAL(0.32, [a(0.4, "bless"), a(3.6, "raise_arm")]), KRAUNCH("kraunch_f", 0.705, [a(1.4, "flap")])],
       transition="dissolve", camera=cam(0.5))
f.shot(20, place=AYODHYA, cast=[RAM(0.3, [a(0.6, "bless")]), VAL(0.8, [a(0.4, "bow")], "left")],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Valmiki Pehla Shloka")
