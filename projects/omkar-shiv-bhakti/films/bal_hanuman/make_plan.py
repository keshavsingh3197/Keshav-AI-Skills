import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
BOX = [{"piece": "katha_box", "at": 0.5, "name": "बाल हनुमान"}] if not WIDE else [{"piece": "sunrise", "x": 0.25, "y": 0.4}, {"piece": "clouds", "count": 3}, {"piece": "hills"}]
SUN = lambda x=0.75, y=0.35: {"piece": "sunrise", "x": x, "y": y}
HAN = lambda x=0.5, acts=None, facing="right", opts=None, **kw: c("bal_han", "hanuman", x, facing, {"held": "none", **(opts or {})}, acts, **{"scale": 0.6, **kw})
ANJ = lambda x=0.35, acts=None, facing="right", **kw: c("anjana", "woman", x, facing, {"color": "teal"}, acts, **kw)
VAYU = lambda x=0.75, acts=None, facing="left", opts=None, **kw: c("vayu", "king", x, facing, {"color": "cream", "held": "none", **(opts or {})}, acts, **kw)
INDRA = lambda x=0.7, acts=None, facing="left", ride=True, **kw: c("indra", "indra", x, facing, None, acts, rides="airavata" if ride else None, **kw)
BRAHMA = lambda x=0.4, acts=None, facing="right", **kw: c("brahma", "brahma", x, facing, None, acts, **kw)
RAHU = lambda x=0.75, acts=None, **kw: c("rahu", "rahu", x, "left", None, acts, **kw)

f.thumb("बाल हनुमान")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "बाल हनुमान"}, cast=[HAN(0.55, [a(0.6, "fly", to=0.5, y=0.45, dur=2.4)], opts={"pose": "fly"})], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="dawn", set=[{"piece": "hut", "x": 0.15}, {"piece": "hills"}, {"piece": "flowers", "count": 10}],
       cast=[ANJ(0.35, [a(0.4, "offer")]), HAN(0.52, [a(1.6, "raise_arm")], "left"), VAYU(0.78, [a(0.8, "enter_fade"), a(2.8, "bless")])], camera=cam(0.5))
f.shot(3, sky="dawn", set=[{"piece": "hut", "x": 0.15}, {"piece": "hills"}, {"piece": "banyan", "x": 0.85}],
       cast=[ANJ(0.4, [a(0.4, "walk", to=1.2, dur=2.6)]), HAN(0.3, [a(1.6, "startle"), a(3.6, "raise_arm")])], camera=cam(0.45))
f.shot(4, sky="sunrise", set=[SUN(0.75, 0.38), {"piece": "hills"}, {"piece": "birds", "count": 3}], cast=[HAN(0.3, [a(0.4, "point", dur=1.6), a(2.6, "raise_arm")])],
       camera=cam(0.55, 0.45, 0.05, "pan_right"))
f.shot(5, sky="sunrise", set=[SUN(0.8, 0.3), {"piece": "hills"}, {"piece": "clouds", "count": 3}], cast=[HAN(0.2, [a(0.4, "fly", to=0.62, y=0.35, dur=3.6)], opts={"pose": "fly"})],
       sfx=[{"t": 0.4, "kind": "swish"}], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(6, sky="sunrise", set=[SUN(0.72, 0.32), {"piece": "clouds", "count": 4}], cast=[HAN(0.2, [a(0.4, "fly", to=0.5, y=0.38, dur=3.2), a(3.9, "fly", to=0.56, y=0.34, dur=1.6)], opts={"pose": "fly"})], camera=cam(0.6, 0.4, 0.06, "push"))
f.shot(7, sky="sunrise", set=[SUN(0.45, 0.32), {"piece": "clouds", "count": 3}], cast=[RAHU(0.78, [a(0.4, "enter_fade")]), HAN(0.18, [a(1.6, "fly", to=0.3, y=0.4, dur=2)], opts={"pose": "fly"})],
       sfx=[{"t": 0.4, "kind": "conch_dark"}], camera=cam(0.5))
# 8 on the sun's chariot the child touches Rahu; Rahu flees afraid to Indra
f.shot(8, sky="sunrise", set=[SUN(0.45, 0.32), {"piece": "clouds", "count": 3}],
       cast=[c("surya_rath", "rath", 0.8, "left", {"driver": "none"}, None, y=0.45, scale=0.7), HAN(0.3, [a(0.4, "fly", to=0.5, y=0.4, dur=1.6), a(2.0, "point", dur=1.0)], opts={"pose": "fly"}, y=0.4), RAHU(0.66, [a(2.3, "startle"), a(3.6, "turn"), a(4.6, "exit_fade")], y=0.45)],
       sfx=[{"t": 2.2, "kind": "swish"}], camera=cam(0.55, 0.45, 0.05, "push"))
f.shot(9, sky="day", set=[{"piece": "clouds", "count": 4}], cast=[INDRA(0.7, [a(0.3, "enter_fade")], scale=0.85), HAN(0.15, [a(1.6, "fly", to=0.38, y=0.4, dur=2.2)], opts={"pose": "fly"})],
       sfx=[{"t": 0.4, "kind": "elephant_trumpet"}], camera=cam(0.5))
f.shot(10, sky="storm", set=[{"piece": "clouds", "count": 4}, {"piece": "lightning", "at": [1.2]}], cast=[INDRA(0.72, [a(0.6, "raise_arm")], scale=0.85), HAN(0.38, [a(1.3, "startle")], opts={"pose": "fly"}, y=0.4)],
       sfx=[{"t": 1.2, "kind": "thunder"}], camera=cam(0.5, 0.45, 0.06, "push"))
f.shot(11, sky="dusk", set=[{"piece": "hills"}, {"piece": "ground_mist"}, {"piece": "dust"}], cast=[HAN(0.5, [a(0.4, "enter_fade")], opts={"pose": "lie"}), VAYU(0.85, [a(2.2, "walk", to=0.68, dur=1.6)])],
       sfx=[{"t": 0.4, "kind": "thud"}], camera=cam(0.5, 0.6, 0.05))
# 12 angry with Indra, Vayu stops his own movement and sits in a cave with his son
f.shot(12, sky="cave", set=[{"piece": "ground_mist"}], cast=[VAYU(0.62, [a(0.4, "raise_arm"), a(2.4, "lower_arm"), a(3.6, "kneel", dur=1), a(5.4, "close_eyes"), a(7.2, "bow")], "left"), HAN(0.4, None, opts={"pose": "lie"})],
       sfx=[{"t": 0.3, "kind": "wind"}, {"t": 2.6, "kind": "sarangi"}], camera=cam(0.5, 0.55, 0.05, "push"))
f.shot(13, sky="storm", set=[{"piece": "hills"}, {"piece": "trees"}, {"piece": "dust"}, {"piece": "smoke"}],
       cast=[c("v1", "villager", 0.3, "right", None, [a(0.4, "startle")]), c("v2", "woman", 0.5, "right", {"color": "ochre"}, [a(1.0, "startle")]), c("r1", "sage", 0.72, "left", None, [a(1.8, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "storm_wind"}], camera=cam(0.5))
f.shot(14, sky="patal", set=[{"piece": "ground_mist"}],
       cast=[BRAHMA(0.1, [a(0.3, "walk", to=0.3, dur=2)]), c("deva1", "king", -0.05, "right", {"color": "cream", "held": "none"}, [a(0.6, "walk", to=0.15, dur=2), a(3.2, "pranam")], scale=0.85),
             VAYU(0.72, [a(2.6, "turn")], "left")], camera=cam(0.45))
f.shot(15, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 18}],
       cast=[BRAHMA(0.3, [a(0.4, "bless")]), HAN(0.55, [a(1.4, "sit_up", dur=1.2), a(3.4, "raise_arm")], "left", opts={"pose": "lie"}), VAYU(0.8, [a(2.6, "pranam")], "left")],
       transition="slit", sfx=[{"t": 0.4, "kind": "bell"}, {"t": 1.4, "kind": "slit_riser"}], camera=cam(0.5, 0.5, 0.05), thumb=True)
f.shot(16, sky="day", set=[{"piece": "clouds", "count": 3}, {"piece": "flowers", "count": 12}], cast=[INDRA(0.65, [a(0.4, "bless")], ride=False), HAN(0.35, [a(1.6, "pranam"), a(4.0, "bow")])], camera=cam(0.5))
f.shot(17, sky="sunrise", set=[SUN(0.5, 0.36), {"piece": "flowers", "count": 14}, {"piece": "hills"}], cast=[HAN(0.5, [a(0.4, "raise_arm"), a(2.8, "pranam"), a(4.2, "bow")])], sfx=[{"t": 0.3, "kind": "conch"}],
       camera=cam(0.5, 0.45, 0.05, "rise"))
f.shot(18, sky="dawn", set=[{"piece": "clouds", "count": 3}, {"piece": "flowers", "count": 22}],
       cast=[BRAHMA(0.18, [a(0.4, "bless")]), INDRA(0.34, [a(0.8, "bless")], "right", ride=False, scale=0.9), HAN(0.55, [a(1.6, "raise_arm")], opts={"held": "gada"}, scale=0.75), VAYU(0.8, [a(1.2, "bless")])],
       camera=cam(0.5))
f.shot(19, sky="sunrise", set=[SUN(0.5, 0.36), {"piece": "flowers", "count": 26}, {"piece": "hills"}],
       cast=[c("hanuman", "hanuman", 0.5, "right", None, [a(0.4, "enter_fade"), a(2.4, "bless")])], transition="dissolve", camera=cam(0.5, 0.45, 0.04))
f.shot(20, sky="sunrise", set=[SUN(0.5, 0.36), {"piece": "flowers", "count": 30}, {"piece": "hills"}], cast=[c("hanuman", "hanuman", 0.5, "right", None, [a(0.4, "bow")])],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Bal Hanuman")
