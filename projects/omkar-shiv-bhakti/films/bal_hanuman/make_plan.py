import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
SUN = lambda x=0.75, y=0.35: {"piece": "sunrise", "x": x, "y": y}
HAN = lambda x=0.5, acts=None, facing="right", opts=None, **kw: c("bal_han", "hanuman", x, facing, {"held": "none", **(opts or {})}, acts, **{"scale": 0.6, **kw})
ANJ = lambda x=0.35, acts=None, facing="right", **kw: c("anjana", "woman", x, facing, {"color": "oxblood"}, acts, **kw)
VAYU = lambda x=0.75, acts=None, facing="left", opts=None, **kw: c("vayu", "king", x, facing, {"color": "cream", "held": "none", **(opts or {})}, acts, **kw)
INDRA = lambda x=0.7, acts=None, facing="left", ride=True, **kw: c("indra", "indra", x, facing, None, acts, rides="airavata" if ride else None, **kw)
BRAHMA = lambda x=0.4, acts=None, facing="right", **kw: c("brahma", "brahma", x, facing, None, acts, **kw)
RAHU = lambda x=0.75, acts=None, **kw: c("rahu", "rahu", x, "left", None, acts, **kw)

f.thumb("बाल हनुमान")
# --- scene plan (Valmiki Uttara 7.35-36) ---
PURAB = f.place("purab", "पूरब का उगता लाल सूर्य", sky="sunrise", granth="VR 7.35.23",
                set=[SUN(0.75, 0.38), {"piece": "himalaya_range"}, {"piece": "birds", "count": 3}])
GHAR = f.place("ghar", "माता अंजना का घर, पर्वत पर", sky="bhor", granth="VR 7.35.19-22",
               set=[{"piece": "hut", "x": 0.16}, {"piece": "mountain", "x": 0.6}, {"piece": "banyan", "x": 0.88}, {"piece": "flowers", "count": 10}])
PATH = f.place("surya_path", "आकाश में सूर्य का पथ", sky="ember", granth="VR 7.35.28-32",
               set=[SUN(0.5, 0.3), {"piece": "cloud_row"}, {"piece": "mountains"}])
PARVAT = f.place("parvat", "पर्वत, जहाँ बालक गिरा", sky="dusk", granth="VR 7.35.47",
                 set=[{"piece": "mountain", "x": 0.25}, {"piece": "ground_mist"}, {"piece": "dust"}])
GUFA = f.place("gufa", "पवन देव की गुफा", sky="cave", granth="VR 7.35.49, 7.36.1-4", set=[{"piece": "cave"}])
SANSAR = f.place("sansar", "संसार, जहाँ हवा रुक गई", sky="sanjh", granth="VR 7.35.50-52",
                 set=[{"piece": "hut", "x": 0.12}, {"piece": "river"}, {"piece": "palm", "x": 0.9}, {"piece": "dust"}])
VAR = f.place("var", "गुफा के बाहर, देवताओं के वर", sky="naya_din", granth="VR 7.36.11-28",
              set=[{"piece": "kedarnath", "shrine": False, "time": "day"}])

f.shot(1, place=PURAB, title={"hindi": "बाल हनुमान"}, cast=[HAN(0.3, [a(0.6, "fly", to=0.5, y=0.45, dur=2.4)], opts={"pose": "fly"})], camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=GHAR, cast=[ANJ(0.35, [a(0.4, "offer")]), HAN(0.52, [a(1.6, "raise_arm")], "left"), VAYU(0.78, [a(0.8, "enter_fade"), a(2.8, "bless")])], camera=cam(0.5))
f.shot(3, place=GHAR, cast=[ANJ(0.4, [a(0.4, "walk", to=1.2, dur=2.6)]), HAN(0.3, [a(1.6, "startle"), a(3.6, "raise_arm")])], camera=cam(0.45))
f.shot(4, place=PURAB, cast=[HAN(0.3, [a(0.4, "point", dur=1.6), a(2.6, "raise_arm")])], camera=cam(0.55, 0.45, 0.05, "pan_right"))
f.shot(5, place=PURAB, cast=[HAN(0.2, [a(0.4, "fly", to=0.62, y=0.35, dur=3.6)], opts={"pose": "fly"})],
       sfx=[{"t": 0.4, "kind": "swish"}], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(6, place=PATH, cast=[HAN(0.2, [a(0.4, "fly", to=0.4, y=0.38, dur=3.2), a(3.9, "fly", to=0.44, y=0.34, dur=1.6)], opts={"pose": "fly"})], camera=cam(0.5, 0.4, 0.06, "push"))
f.shot(7, place=PATH, cast=[RAHU(0.78, [a(0.4, "enter_fade")], y=0.42), HAN(0.18, [a(1.6, "fly", to=0.3, y=0.4, dur=2)], opts={"pose": "fly"})],
       sfx=[{"t": 0.4, "kind": "conch_dark"}], camera=cam(0.5))
# 8 on the sun's chariot the child touches Rahu; Rahu flees afraid to Indra's abode
f.shot(8, place=PATH,
       cast=[c("surya_rath", "rath", 0.8, "left", {"driver": "none"}, None, y=0.45, scale=0.7), HAN(0.3, [a(0.4, "fly", to=0.5, y=0.4, dur=1.6), a(2.0, "point", dur=1.0)], opts={"pose": "fly"}, y=0.4), RAHU(0.66, [a(2.3, "startle"), a(3.6, "turn"), a(4.6, "exit_fade")], y=0.45)],
       sfx=[{"t": 2.2, "kind": "swish"}], camera=cam(0.55, 0.45, 0.05, "push"))
f.shot(9, place=PATH, cast=[INDRA(0.7, [a(0.3, "enter_fade")], scale=0.85), HAN(0.15, [a(1.6, "fly", to=0.38, y=0.4, dur=2.2)], opts={"pose": "fly"})],
       sfx=[{"t": 0.4, "kind": "elephant_trumpet"}], camera=cam(0.5))
f.shot(10, place=PATH, sky="storm", add=[{"piece": "lightning", "at": [1.2]}], cast=[INDRA(0.72, [a(0.6, "raise_arm")], scale=0.85), HAN(0.38, [a(1.3, "startle")], opts={"pose": "fly"}, y=0.4)],
       sfx=[{"t": 1.2, "kind": "thunder"}], camera=cam(0.5, 0.45, 0.06, "push"))
f.shot(11, place=PARVAT, cast=[HAN(0.5, [a(0.4, "enter_fade")], opts={"pose": "lie"}), VAYU(0.85, [a(2.2, "walk", to=0.68, dur=1.6)])],
       sfx=[{"t": 0.4, "kind": "thud"}], camera=cam(0.5, 0.6, 0.05))
# 12 angry with Indra, Vayu stops his own movement and sits in a cave with his son
f.shot(12, place=GUFA, transition="glide", cast=[VAYU(0.72, [a(0.4, "mood", to="angry"), a(0.6, "raise_arm"), a(2.4, "lower_arm"), a(3.6, "kneel", dur=1), a(5.4, "close_eyes"), a(7.2, "bow")], "left"), HAN(0.4, None, opts={"pose": "lie"})],
       sfx=[{"t": 0.3, "kind": "wind"}, {"t": 2.6, "kind": "sarangi"}], camera=cam(0.55, 0.6, 0.05, "push"))
f.shot(13, place=SANSAR,
       cast=[c("v1", "villager", 0.3, "right", {"mood": "fear"}, [a(0.4, "startle")]), c("v2", "woman", 0.5, "right", {"color": "ochre", "mood": "fear"}, [a(1.0, "startle")]), c("r1", "sage", 0.72, "left", None, [a(1.8, "raise_arm")])],
       camera=cam(0.5))
f.shot(14, place=GUFA, transition="glide",
       cast=[BRAHMA(-0.1, [a(0.3, "walk", to=0.3, dur=2)]), c("deva1", "king", -0.1, "right", {"color": "cream", "held": "none"}, [a(0.6, "walk", to=0.14, dur=2), a(3.2, "pranam")], scale=0.85),
             VAYU(0.74, [a(0.2, "mood", to="calm"), a(2.6, "turn")], "left"), HAN(0.52, None, opts={"pose": "lie"})], camera=cam(0.45, 0.6))
f.shot(15, place=GUFA, add=[{"piece": "flowers", "count": 12}],
       cast=[BRAHMA(0.3, [a(0.4, "bless")]), HAN(0.52, [a(1.4, "sit_up", dur=1.2), a(3.4, "raise_arm")], "left", opts={"pose": "lie"}), VAYU(0.78, [a(2.6, "pranam")], "left")],
       transition="slit", sfx=[{"t": 0.4, "kind": "bell"}, {"t": 1.4, "kind": "slit_riser"}], camera=cam(0.5, 0.55, 0.05), thumb=True)
f.shot(16, place=VAR, transition="glide", cast=[INDRA(0.65, [a(0.4, "bless")], ride=False), HAN(0.35, [a(1.6, "pranam"), a(4.0, "bow")])], camera=cam(0.5))
f.shot(17, place=VAR, cast=[HAN(0.5, [a(0.4, "raise_arm"), a(2.8, "pranam"), a(4.2, "bow")])], sfx=[{"t": 0.3, "kind": "conch"}],
       camera=cam(0.5, 0.45, 0.05, "rise"))
f.shot(18, place=VAR,
       cast=[BRAHMA(0.18, [a(0.4, "bless")]), INDRA(0.34, [a(0.8, "bless")], "right", ride=False, scale=0.9), HAN(0.55, [a(1.6, "raise_arm")], opts={"held": "gada"}, scale=0.75), VAYU(0.8, [a(1.2, "bless")])],
       camera=cam(0.5))
f.shot(19, place=PURAB, cast=[c("hanuman", "hanuman", 0.5, "right", None, [a(0.4, "enter_fade"), a(2.4, "bless")])], transition="dissolve", camera=cam(0.5, 0.45, 0.04))
f.shot(20, place=PURAB, add=[{"piece": "flowers", "count": 30}], cast=[c("hanuman", "hanuman", 0.5, "right", None, [a(0.4, "bow")])],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Bal Hanuman")
