import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
VAM = lambda x=0.3, acts=None, facing="right", **kw: c("vaman", "child", x, facing, {"costume": "dhoti", "color": "ochre", "beard": "none", "held": "staff", "skin": "brown"}, acts, **kw)
BALI = lambda x=0.74, acts=None, facing="left", **kw: c("bali", "king", x, facing, {"color": "indigo"}, acts, **kw)
SHUKRA = lambda x=0.86, acts=None, facing="left": c("shukra", "sage", x, facing, None, acts)
ADITI = lambda x=0.4, acts=None, **kw: c("aditi", "queen", x, "right", {"color": "oxblood"}, acts, **kw)
TRI = lambda x=0.5, acts=None, scale=1.25: c("trivikram", "vishnu", x, "right", {"pose": "darshan"}, acts, scale=scale, y=0.86)

# --- scene plan (Bhagavatam 8.15-8.22): lost svarga, Aditi's ashram, the road by the Narmada, Bali's yajna hall at
#     Bhrigukachchha, the three worlds measured, Sutal ---
TRILOK = f.place("trilok", "तीनों लोक: धरती से स्वर्ग तक", sky="kshir", granth="SB 8.20.21-34",
                 set=[{"piece": "himalaya"}, {"piece": "clouds", "count": 4}, {"piece": "stars"}])
SWARGA = f.place("swarga", "अमरावती, बलि के अधिकार में", sky="swarga", granth="SB 8.15.32-36", set=[{"piece": "swarga"}])
ASHRAM = f.place("ashram", "कश्यप आश्रम, अदिति का पयोव्रत", sky="predawn", granth="SB 8.16.24-8.17",
                 set=[{"piece": "parnakuti", "x": 0.8}, {"piece": "banyan", "x": 0.12}, {"piece": "lamp", "x": 0.6}])
MARG = f.place("marg", "नर्मदा की ओर मार्ग", sky="subah", granth="SB 8.18.20-21",
               set=[{"piece": "river"}, {"piece": "reeds", "x": 0.1}, {"piece": "palm", "x": 0.88}])
NARMADA = f.place("narmada", "नर्मदा तट, भृगुकच्छ: बलि का यज्ञ", sky="naya_din", granth="SB 8.18.21",
                  set=[{"piece": "river"}, {"piece": "fire", "x": 0.5}, {"piece": "smoke"}, {"piece": "banyan", "x": 0.9}, {"piece": "tent", "x": 0.14, "color": "ochre"}])
SHALA = f.place("shala", "बलि की यज्ञशाला", sky="court", granth="SB 8.18.22-8.20.16", set=[{"piece": "yajna_shala"}])
SHALA_B = f.place("shala_b", "यज्ञशाला, वरुण पाश में बलि", sky="shivir", granth="SB 8.21.26-8.22.11", set=[{"piece": "yajna_shala", "fire": False}])
SUTAL = f.place("sutal", "सुतल लोक", sky="patal", granth="SB 8.22.31-35", set=[{"piece": "patal"}])
VAIK = f.place("vaik", "श्री हरि का दर्शन", sky="kshir", set=[{"piece": "milk_ocean"}, {"piece": "clouds", "count": 3}])

f.thumb("वामन अवतार")
f.shot(1, place=TRILOK, title={"hindi": "वामन अवतार"}, cast=[TRI(0.5, [{"t": 1.0, "do": "raise_arm"}], scale=1.05)], camera=cam(0.5, 0.45, 0.04))
f.shot(2, place=SWARGA, cast=[BALI(0.74, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.6, "do": "point", "dur": 1.2}]),
       c("indra", "indra", 0.27, "right", None, [{"t": 2.0, "do": "exit_fade"}])], transition="glide", camera=cam(0.6))
f.shot(3, place=ASHRAM, cast=[ADITI(0.4, [{"t": 0.5, "do": "pranam"}, {"t": 2.4, "do": "kneel", "dur": 1}])], transition="glide", camera=cam(0.45))
f.shot(4, place=ASHRAM, add=[{"piece": "flowers", "count": 14}], sky="lotus",
       cast=[c("vishnu", "vishnu", 0.5, "right", {"pose": "darshan"}, [{"t": 0.3, "do": "enter_fade"}, {"t": 2.2, "do": "bless"}], scale=0.95)], transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.42))
f.shot(5, place=MARG, cast=[VAM(-0.1, [{"t": 0.2, "do": "walk", "to": 0.45, "dur": 2.6}, {"t": 3.2, "do": "bless"}])], transition="glide", camera=cam(0.45))
f.shot(6, place=NARMADA, cast=[BALI(0.66, [{"t": 0.6, "do": "offer"}], facing="left"), SHUKRA(0.32, [{"t": 2.0, "do": "raise_arm"}], "right")], transition="glide", title={"hindi": "नर्मदा तट"}, camera=cam(0.5))
f.shot(7, place=SHALA, cast=[VAM(-0.05, [{"t": 0.2, "do": "walk", "to": 0.24, "dur": 2}]), BALI(0.66, [{"t": 1.8, "do": "stand"}, {"t": 2.6, "do": "pranam"}]), SHUKRA(0.87, [{"t": 2.2, "do": "startle"}])], transition="glide", camera=cam(0.5))
f.shot(8, place=SHALA, cast=[VAM(0.27), BALI(0.74, [{"t": 0.4, "do": "bow"}, {"t": 2.0, "do": "offer"}])], camera=cam(0.6))
f.shot(9, place=SHALA, cast=[VAM(0.27, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.2, "do": "raise_arm"}]), BALI(0.74)], camera=cam(0.35, 0.55, 0.05))
f.shot(10, place=SHALA, cast=[SHUKRA(0.66, [{"t": 0.4, "do": "point", "dur": 1.4}, {"t": 2.2, "do": "startle"}], "left"), BALI(0.84, None, "left")], camera=cam(0.65))
f.shot(11, place=SHALA, cast=[BALI(0.74, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.6, "do": "nod"}], facing="left"), VAM(0.27, [{"t": 3.6, "do": "bless"}])], camera=cam(0.6))
f.shot(12, place=TRILOK, cast=[TRI(0.5, [{"t": 0.3, "do": "enter_rise"}], scale=1.05)], transition="slit",
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.08, "rise"), thumb=True)
f.shot(13, place=SWARGA, cast=[TRI(0.5, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.4, "do": "bless"}], scale=1.12)],
       camera=cam(0.5, 0.35, 0.05, "rise"))
f.shot(14, place=TRILOK, cast=[TRI(0.5, [{"t": 0.4, "do": "point", "dur": 1.6}], scale=1.12)], camera=cam(0.5, 0.4))
f.shot(15, place=SHALA_B, cast=[BALI(0.6, [{"t": 0.4, "do": "offer"}, {"t": 1.8, "do": "kneel", "dur": 1}, {"t": 3.2, "do": "bow"}])], transition="glide", camera=cam(0.6, 0.55, 0.06))
f.shot(16, place=SHALA_B, cast=[BALI(0.74, [{"t": 0.3, "do": "bow"}], facing="left"), VAM(0.27, [{"t": 1.2, "do": "bless"}])], transition="dissolve", sfx=[{"t": 1.2, "kind": "bell"}], camera=cam(0.5))
f.shot(17, place=SUTAL, cast=[c("vishnu_g", "vishnu", 0.35, "right", None, [{"t": 0.4, "do": "raise_arm"}], scale=0.95), BALI(0.7, [{"t": 1.8, "do": "pranam"}, {"t": 4.4, "do": "bow"}])],
       transition="dissolve", title={"hindi": "सुतल लोक"}, camera=cam(0.5))
f.shot(18, place=SHALA_B, cast=[BALI(0.5, [{"t": 0.4, "do": "pranam"}, {"t": 2.0, "do": "bow"}], facing="right")], transition="dissolve", camera=cam(0.5, 0.5, 0.05))
f.shot(19, place=VAIK, cast=[c("vishnu", "vishnu", 0.5, "right", {"pose": "darshan"}, [{"t": 0.4, "do": "bless"}], scale=0.95)], transition="dissolve", camera=cam(0.5, 0.42))
f.shot(20, place=VAIK, add=[{"piece": "flowers", "count": 26}],
       cast=[c("vishnu", "vishnu", 0.5, "right", {"pose": "darshan"}, None, scale=0.95)], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.42, 0.04))
f.save("Vaman Avatar")
