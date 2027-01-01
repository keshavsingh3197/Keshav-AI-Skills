import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Bhagavata 6.9-6.13): where each line happens --------------------------------------
# 2-3,15-16 the battlefield where Vritra darkens the worlds (6.9.13-20; 6.10.13-6.12.33) | 4-5,19 the Lord on the
# milk ocean, where the devas take refuge (6.9.20-54) | 1,6-13,18 Dadhichi's ashram (6.10.1-12) | 14 Vishvakarma at
# his fire in the deva world (6.10.13) | 17 Amaravati in flowers (6.12.34; 6.13.1)
ASHRAM = f.place("ashram", "महर्षि दधीचि का आश्रम", sky="subah", granth="SB 6.10.1-12",
                 set=[{"piece": "parnakuti", "x": 0.9}, {"piece": "banyan", "x": 0.06}, {"piece": "fire", "x": 0.55, "scale": 1.6}, {"piece": "hills"}])
ASHRAM_SANJH = f.place("ashram_sanjh", "आश्रम, सांझ, योग", sky="sanjh", granth="SB 6.10.11-12",
                       set=[{"piece": "parnakuti", "x": 0.9}, {"piece": "banyan", "x": 0.06}, {"piece": "fire", "x": 0.7, "scale": 1.4}, {"piece": "flowers", "count": 12}])
ASHRAM_BHOR = f.place("ashram_bhor", "आश्रम, भोर", sky="first_light", set=[{"piece": "parnakuti", "x": 0.9}, {"piece": "banyan", "x": 0.06}, {"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 20}])
RAN = f.place("ran", "वृत्रासुर से घिरे लोक, रणभूमि", sky="battle", granth="SB 6.9.13-20",
              set=[{"piece": "army"}, {"piece": "clouds", "count": 3, "dark": True}, {"piece": "smoke", "x": 0.6}])
RAN_DIN = f.place("ran_din", "रणभूमि की ओर, ऐरावत पर इंद्र", sky="maidan", granth="SB 6.10.13-14",
                  set=[{"piece": "army"}, {"piece": "camp"}, {"piece": "banner", "x": 0.9}])
KSHIR = f.place("kshir", "क्षीर सागर, नारायण की शरण", sky="kshir", granth="SB 6.9.20-54", set=[{"piece": "milk_ocean", "y": 0.82}, {"piece": "clouds", "count": 3}, {"piece": "flowers", "count": 12}])
KARYASHALA = f.place("karyashala", "देवलोक में विश्वकर्मा की अग्नि", sky="swarga", granth="SB 6.10.13", set=[{"piece": "swarga"}, {"piece": "fire", "x": 0.6, "scale": 1.8}, {"piece": "smoke", "x": 0.62}])
AMARAVATI = f.place("amaravati", "अमरावती, पुष्प वर्षा", sky="swarga", granth="SB 6.12.34; 6.13.1", set=[{"piece": "swarga"}, {"piece": "flowers", "count": 40}])
RISHI = lambda x=0.7, acts=None, facing="left", pose=None, **kw: c("dadhichi", "sage", x, facing, {"color": "saffron", "held": "none" if pose == "sitg" else "staff", **({"pose": pose} if pose else {})}, acts, **kw)
VRITRA = lambda x=0.65, acts=None, facing="left", **kw: c("vritra", "rakshasa", x, facing, {"color": "oxblood", "held": "none"}, acts, **{"scale": 1.08, **kw})
INDRA = lambda x=0.3, acts=None, facing="right", held="none", **kw: c("indra", "indra", x, facing, {"held": held}, acts, **{"rides": None, **kw})
DEVA = lambda id_, x, acts=None, facing="right", held="none", **kw: c(id_, "king", x, facing, {"color": "cream", "headwear": "crown", "held": held}, acts, **kw)  # devas: mukut, no helmets
VISH = lambda x=0.65, acts=None, facing="left", **kw: c("vishnu", "vishnu", x, facing, {"pose": "darshan"}, acts, **kw)
VKARMA = lambda x=0.35, acts=None, facing="right", held="none", **kw: c("vishvakarma", "king", x, facing, {"color": "ochre", "headwear": "crown", "beard": "full", "held": held}, acts, **kw)
AIRAVAT = dict(rides="airavata")

f.thumb("महर्षि दधीचि")
f.shot(1, place=ASHRAM, title={"hindi": "महर्षि दधीचि"},
       cast=[RISHI(0.27, [a(0.4, "bless"), a(4.2, "raise_arm")], "right"), INDRA(0.74, [a(1.8, "bow")], "left")], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.35, 0.5, 0.04))
f.shot(2, place=RAN, sky="storm", add=[{"piece": "lightning", "at": [2.0]}], cast=[VRITRA(0.55, [a(0.4, "raise_arm"), a(4.2, "pound")], "left", layer=1)],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch_dark"}, {"t": 2.0, "kind": "thunder"}], camera=cam(0.5, 0.45, 0.05))
f.shot(3, place=RAN, cast=[DEVA("deva1", 0.13, [a(0.4, "throw"), a(4.2, "startle")], held="spear"), DEVA("deva2", 0.28, [a(1.2, "throw"), a(4.4, "startle")], held="spear"),
       VRITRA(0.72, [a(2.4, "raise_arm")])], sfx=[{"t": 0.4, "kind": "swish"}, {"t": 1.2, "kind": "swish"}], camera=cam(0.5))
f.shot(4, place=KSHIR, cast=[INDRA(0.16, [a(1.8, "bow")]), DEVA("deva1", 0.32, [a(2.4, "bow")]), VISH(0.66, [a(0.4, "enter_fade")])],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5))
f.shot(5, place=KSHIR, cast=[INDRA(0.2, [a(6.0, "bow")]), VISH(0.62, [a(0.4, "bless"), a(2.4, "point", dur=1.4), a(4.2, "bless")])],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.55, 0.45, 0.05))
f.shot(6, place=ASHRAM, cast=[INDRA(-0.1, [a(0.4, "walk", to=0.18, dur=2.6)]), DEVA("deva1", -0.25, [a(0.6, "walk", to=0.34, dur=2.8)]),
       RISHI(0.74, [a(4.0, "bless")], pose="sitg")], transition="glide", camera=cam(0.5))
f.shot(7, place=ASHRAM, cast=[INDRA(0.18, [a(0.4, "bow"), a(3.0, "offer")]), DEVA("deva1", 0.34, [a(1.0, "bow")]), RISHI(0.74, None, pose="sitg")], camera=cam(0.45))
# 8 to hear dharma from them, the rishi says, laughing, everyone loves his own body
f.shot(8, place=ASHRAM, cast=[INDRA(0.18, [a(3.4, "nod")]), DEVA("deva1", 0.34), RISHI(0.74, [a(0.2, "mood", to="laugh"), a(1.4, "speak", dur=2), a(3.6, "mood", to="smile"), a(4.4, "raise_arm")], pose="sitg")], camera=cam(0.6, 0.45, 0.05))
f.shot(9, place=ASHRAM, cast=[INDRA(0.18, [a(0.4, "raise_arm"), a(2.4, "offer"), a(4.6, "bow")]), DEVA("deva1", 0.34, [a(1.4, "bow")]), RISHI(0.74, [a(3.6, "nod")])], camera=cam(0.4, 0.45, 0.05))
f.shot(10, place=ASHRAM, cast=[INDRA(0.18), DEVA("deva1", 0.34), RISHI(0.74, [a(0.4, "bless"), a(3.8, "raise_arm")])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.65, 0.45, 0.05))
f.shot(11, place=ASHRAM, cast=[INDRA(0.18, [a(3.0, "bow")]), DEVA("deva1", 0.34), RISHI(0.74, [a(0.4, "raise_arm"), a(5.0, "bless")])], camera=cam(0.6, 0.45, 0.04))
f.shot(12, place=ASHRAM_SANJH, cast=[RISHI(0.42, [a(0.4, "bow"), a(2.0, "close_eyes", dur=1.4), a(4.2, "bless")], pose="sitg")],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 6.5}], camera=cam(0.5, 0.55, 0.05))
f.shot(13, place=ASHRAM_BHOR, cast=[RISHI(0.55, [a(0.4, "bless"), a(1.6, "exit_fade")], pose="sitg")],
       transition="slit", sfx=[{"t": 1.6, "kind": "bell"}], camera=cam(0.55, 0.5, 0.06), thumb=True)
f.shot(14, place=KARYASHALA,
       cast=[VKARMA(0.3, [a(0.4, "pound"), a(2.0, "pound"), a(4.0, "raise_arm")], held="vajra")], transition="dissolve",
       sfx=[{"t": 0.4, "kind": "clack"}, {"t": 2.0, "kind": "clack"}], camera=cam(0.45))
f.shot(15, place=RAN_DIN, transition="glide",
       cast=[INDRA(-0.1, [a(0.4, "walk", to=0.45, dur=3.6), a(4.4, "raise_arm")], held="vajra", **AIRAVAT, scale=0.85)],
       sfx=[{"t": 0.4, "kind": "elephant_trumpet"}, {"t": 3.0, "kind": "war_horn"}], camera=cam(0.4, 0.5, 0.03, "pan_right"))
f.shot(16, place=RAN, add=[{"piece": "lightning", "at": [3.0]}, {"piece": "shakti_bolt", "t0": 2.2, "t1": 3.0}],
       cast=[INDRA(0.22, [a(0.4, "raise_arm"), a(2.0, "throw")], held="vajra", **AIRAVAT, scale=0.85), VRITRA(0.76, [a(1.0, "raise_arm"), a(3.0, "startle"), a(4.2, "exit_fade")])],
       sfx=[{"t": 2.0, "kind": "swish"}, {"t": 3.0, "kind": "thunder"}], camera=cam(0.5))
f.shot(17, place=AMARAVATI,
       cast=[INDRA(0.22, [a(0.4, "raise_arm"), a(4.4, "bow")], held="vajra"), DEVA("deva1", 0.46, [a(1.4, "raise_arm")]), DEVA("deva2", 0.74, [a(2.4, "raise_arm")], "left")],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "conch"}, {"t": 1.6, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04))
f.shot(18, place=ASHRAM_BHOR, transition="glide", cast=[RISHI(0.5, [a(0.4, "bless"), a(4.2, "raise_arm")])], camera=cam(0.5, 0.45, 0.05))
f.shot(19, place=KSHIR, cast=[RISHI(0.24, [a(1.8, "bow")], "right"), VISH(0.6, [a(0.4, "bless"), a(4.0, "bless")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.04))
f.save("Dadhichi")
