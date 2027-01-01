import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Valmiki Ramayana, Uttara Kanda 66, 91-95; Bala 4) ---------------------------------------------------
# Valmiki's ashram where the twins grew up and learnt the Ramayana: dawn, day, lamp-lit evening (2-4, 16a)
ASH = f.place("ashram", "वाल्मीकि आश्रम", sky="dawn", granth="VR 7.66.1-9, 1.4.3-10",
              set=[{"piece": "parnakuti", "x": 0.13, "scale": 1.5}, {"piece": "banyan", "x": 0.9, "scale": 0.8}, {"piece": "hills"}])
ASH_SANJH = f.place("ashram_sanjh", "आश्रम, दीप के पास कथा", sky="dusk", granth="VR 1.4.3-6",
                    set=[{"piece": "parnakuti", "x": 0.13, "scale": 1.5}, {"piece": "banyan", "x": 0.9, "scale": 0.8}, {"piece": "lamp", "x": 0.62}])
# Rama's Ashvamedha in the Naimisha forest on the Gomati: the yajna enclosure (1, 5-6, 9-10)
YAJNA = f.place("yajna", "नैमिषारण्य, अश्वमेध यज्ञ शाला", sky="court", granth="VR 7.91.15, 7.92.2, 7.93.1-2",
                set=[{"piece": "yajna_shala"}])
YAJNA_SANJH = f.place("yajna_sanjh", "यज्ञ शाला, संध्या: बालकों का गान", sky="dusk", granth="VR 7.93.14, 7.94.1-3",
                      set=[{"piece": "yajna_shala"}])
# the forest huts where Valmiki stayed near the yajna and taught the boys what to do (7-8)
NAIMISH = f.place("naimish_van", "नैमिष वन, ऋषियों का वास", sky="naya_din", granth="VR 7.93.3-12", set=[{"piece": "forest_deep"}])
# the assembly where Rama hears the twenty sargas and asks who made the katha (11-18)
SABHA = f.place("sabha", "श्री राम की राज सभा", sky="court", granth="VR 7.94.4-27, 7.95.1-6",
                set=[{"piece": "ram_court", "name": "राज सभा"}])
# the close: the katha reaches the Lord (19-20)
DWAR = f.place("dwar_raat", "राम का द्वार, दीपों की रात", sky="chandni",
               set=[{"piece": "palace_gate", "time": "raat", "petals": 40, "name": False}])

LUV = lambda x=0.3, acts=None, facing="right", opts=None, **kw: c("luv", "luv", x, facing, {"held": "none", **(opts or {})}, acts, **kw)
KUSH = lambda x=0.45, acts=None, facing="right", opts=None, **kw: c("kush", "kush", x, facing, {"held": "none", **(opts or {})}, acts, **kw)
VAL = lambda x=0.7, acts=None, facing="left", opts=None, **kw: c("valmiki", "valmiki", x, facing, opts, acts, **kw)
RAM = lambda x=0.3, acts=None, facing="right", **kw: c("ram", "ram", x, facing, {"held": "none"}, acts, **kw)
SITA = lambda x=0.5, acts=None, facing="right", **kw: c("sita", "sita", x, facing, {"held": "none"}, acts, **kw)
RISHI = lambda id_, x, acts=None, facing="left", **kw: c(id_, "sage", x, facing, {"color": "cream", "held": "none"}, acts, **kw)

f.thumb("लव कुश")
f.shot(1, place=YAJNA, title={"hindi": "लव कुश", "x": 0.24, "y": 0.14}, cast=[KUSH(-0.1, [a(0.3, "walk", to=0.2, dur=3)]), LUV(0.0, [a(0.4, "walk", to=0.34, dur=3), a(3.8, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.4, 0.5, 0.04, "pan_right"))
f.shot(2, place=ASH, cast=[LUV(0.2, [a(1.6, "bow")]), KUSH(0.32, [a(2.0, "bow")]), SITA(0.5, [a(0.4, "bless")], "left"),
       VAL(0.74, [a(3.2, "nod"), a(4.4, "bless")])], camera=cam(0.45))
f.shot(3, place=ASH, sky="day", cast=[VAL(0.14, [a(0.4, "raise_arm"), a(4.2, "bless")], "right"), LUV(0.4, [a(1.4, "offer"), a(3.6, "pranam")], opts={"held": "scroll"}),
       KUSH(0.6, [a(2.4, "raise_arm")], "left")], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.45))
f.shot(4, place=ASH_SANJH, transition="dissolve", cast=[VAL(0.5, [a(0.4, "raise_arm"), a(3.4, "offer")], "left", opts={"pose": "sit"}),
       LUV(0.2, [a(1.6, "pranam")], opts={"pose": "sitg"}), KUSH(0.32, [a(2.0, "pranam")], opts={"pose": "sitg"})], sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.0}],
       camera=cam(0.4, 0.55, 0.05, "push"))
f.shot(5, place=YAJNA, cast=[RAM(0.27, [a(0.4, "offer"), a(4.0, "raise_arm")]), RISHI("rishi1", 0.66, [a(1.6, "pranam")]), RISHI("rishi2", 0.84, [a(2.2, "bow")])],
       sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.45))
f.shot(6, place=YAJNA, cast=[VAL(-0.1, [a(0.3, "walk", to=0.36, dur=3)], "right"), LUV(-0.25, [a(0.5, "walk", to=0.22, dur=3)]), KUSH(-0.38, [a(0.7, "walk", to=0.14, dur=3)]),
       RISHI("rishi1", 0.74, [a(3.8, "bow")])], sfx=[{"t": 0.3, "kind": "tabla"}], camera=cam(0.4, 0.5, 0.03, "pan_right"))
f.shot(7, place=NAIMISH, cast=[VAL(0.66, [a(0.4, "raise_arm"), a(4.4, "offer")]), LUV(0.26, [a(2.2, "bow")]),
       KUSH(0.4, [a(2.6, "bow"), a(6.4, "pranam")])], camera=cam(0.5))
f.shot(8, place=NAIMISH, cast=[VAL(0.66, [a(0.4, "raise_arm"), a(2.4, "point", dur=1.2)]), LUV(0.26, [a(2.6, "nod")]),
       KUSH(0.4, [a(3.0, "nod")])], camera=cam(0.62, 0.5, 0.05, "push"))
f.shot(9, place=YAJNA_SANJH, cast=[RISHI("rishi1", 0.14, None, "right"), LUV(0.28, [a(0.4, "sing", dur=4)], opts={"held": "veena"}), KUSH(0.4, [a(0.6, "sing", dur=4)], opts={"held": "veena"}),
       RISHI("rishi2", 0.8, [a(2.0, "nod")])], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.4))
# 10: Rama himself hears the boys sing at the yajna and grows curious
f.shot(10, place=YAJNA_SANJH, cast=[RISHI("rishi1", 0.14, [a(0.4, "bow")], "right"), LUV(0.28, [a(0.4, "sing", dur=3)], opts={"held": "veena"}), KUSH(0.4, [a(0.6, "sing", dur=3)], opts={"held": "veena"}),
       RAM(1.1, [a(0.3, "walk", to=0.76, dur=2.2), a(2.8, "turn"), a(3.8, "point", dur=1.2)], "left")], sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.55, 0.5, 0.04, "pull"))
f.shot(11, place=SABHA, cast=[RAM(0.3, [a(0.4, "raise_arm")]), KUSH(1.1, [a(0.8, "walk", to=0.84, dur=2.4)], "left"), LUV(1.25, [a(1.0, "walk", to=0.68, dur=2.6), a(3.8, "pranam")], "left")],
       transition="glide", camera=cam(0.5, 0.55, 0.05))
# 12: the first day, twenty sargas from the beginning, sung in the court
f.shot(12, place=SABHA, cast=[RAM(0.3, [a(1.6, "close_eyes", dur=1.2), a(3.8, "nod")]), LUV(0.68, [a(0.4, "raise_arm"), a(1.0, "speak", dur=3.4)], "left"),
       KUSH(0.84, [a(1.2, "speak", dur=3.2), a(2.4, "raise_arm")], "left")],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.7, 0.55, 0.05))
f.shot(13, place=SABHA, cast=[RAM(0.3, [a(0.4, "offer"), a(3.6, "raise_arm")]), LUV(0.68, [a(2.0, "pranam")], "left"),
       KUSH(0.84, [a(2.4, "pranam")], "left")], transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.45, 0.55, 0.05))
f.shot(14, place=SABHA, cast=[RAM(0.3, [a(4.0, "nod")]), LUV(0.68, [a(0.4, "raise_arm"), a(5.2, "bow")], "left"), KUSH(0.84, [a(2.6, "offer"), a(5.6, "bow")], "left")],
       transition="dissolve", camera=cam(0.72, 0.55, 0.05))
f.shot(15, place=SABHA, cast=[RAM(0.3, [a(0.4, "raise_arm"), a(1.4, "speak", dur=1.6)]), LUV(0.68, [a(2.8, "nod")], "left"), KUSH(0.84, None, "left")],
       transition="dissolve", camera=cam(0.3, 0.55, 0.05))
f.shot(16, upto="जिसमें", place=ASH_SANJH, cast=[VAL(0.5, [a(0.3, "raise_arm")], "left", opts={"pose": "sit"})], camera=cam(0.5, 0.55, 0.05, "push"))
f.shot(16, place=SABHA, cast=[RAM(0.3, [a(0.6, "nod")]), LUV(0.68, [a(0.3, "offer")], "left"), KUSH(0.84, [a(0.6, "bow")], "left")], camera=cam(0.5, 0.55, 0.05))
# 17: after many days of the katha, Rama knows the boys are Sita's sons (in the court; Sita is not there)
f.shot(17, place=SABHA, cast=[RAM(0.3, [a(0.4, "nod"), a(3.4, "startle"), a(4.8, "raise_arm")]), LUV(0.68, [a(0.3, "speak", dur=2.6)], "left"),
       KUSH(0.84, [a(0.5, "speak", dur=2.4), a(5.6, "pranam")], "left")],
       transition="slit", sfx=[{"t": 3.4, "kind": "conch"}], camera=cam(0.4, 0.5, 0.05), thumb=True)
f.shot(18, place=SABHA, cast=[RAM(0.24, [a(0.4, "raise_arm"), a(1.6, "point", dur=1.2)]), c("doot", "messenger", 0.46, "right", None, [a(1.2, "bow"), a(3.0, "walk", to=1.4, dur=2.4)]), LUV(0.68, None, "left"), KUSH(0.84, None, "left")],
       sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.55, 0.55, 0.05))
f.shot(19, place=DWAR,
       cast=[LUV(0.22, [a(0.4, "raise_arm"), a(3.6, "pranam")]), KUSH(0.36, [a(0.6, "raise_arm")]), RAM(0.72, [a(1.6, "bless")], "left")], transition="dissolve", camera=cam(0.5))
f.shot(20, place=DWAR,
       cast=[RAM(0.38, [a(0.4, "bless")]), SITA(0.62, [a(0.6, "bless")], "left")], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Lav Kush")
