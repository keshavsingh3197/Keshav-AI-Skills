import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
CRACK = lambda x, at=None: [{"piece": "floor_crack", "x": x, "y": 0.70, **({"at": at} if at is not None else {})},
                            {"piece": "crack_light", "x": x, "y": 0.70, **({"at": at} if at is not None else {})}]
BOX = [{"piece": "katha_box", "at": 0.5, "name": "अंगद का पाँव"}] if not WIDE else [{"piece": "lanka_hall"}, {"piece": "torches"}] + CRACK(0.3, 0.6)
HALL = [{"piece": "lanka_hall"}, {"piece": "lanka_throne", "x": 0.82}, {"piece": "torches"}]
COURT = [{"piece": "lanka_hall"}, {"piece": "torches"}]
CAMP = [{"piece": "hills"}, {"piece": "trees"}, {"piece": "tent", "x": 0.9}]
ANGAD = lambda x=0.35, acts=None, facing="right", **kw: c("angad", "vanara", x, facing, {"held": "none", "headwear": "crown", "color": "teal"}, acts, **kw)
VAN = lambda id_, x, acts=None, facing="right", **kw: c(id_, "vanara", x, facing, None, acts, **kw)
RAM = lambda x=0.3, acts=None, facing="right", **kw: c("ram", "ram_exile", x, facing, None, acts, **kw)
LAK = lambda x=0.14, acts=None, facing="right", **kw: c("lakshman", "lakshman_exile", x, facing, None, acts, **kw)
RAVAN = lambda x=0.82, acts=None, facing="left", **kw: c("ravan", "ravan", x, facing, {"pose": "sit"}, acts, **{"scale": 0.9, **kw})
RAVAN_UP = lambda x=0.8, acts=None, facing="left", **kw: c("ravan", "ravan", x, facing, {"pose": "stand"}, acts, **{"scale": 0.9, **kw})
RAK = lambda id_, x, acts=None, facing="right", **kw: c(id_, "rakshasa", x, facing, None, acts, **kw)
MEGH = lambda x=0.44, acts=None, facing="right", **kw: c("meghnad", "meghnad", x, facing, {"held": "none"}, acts, **kw)

f.thumb("अंगद का पाँव")
f.shot(1, sky="asur_hall", set=BOX, title={"hindi": "अंगद का पाँव"}, cast=[ANGAD(0.3, [a(0.4, "plant"), a(4.4, "raise_arm")]),
       RAK("r1", 0.54, [a(1.6, "kneel", dur=1.2), a(3.0, "raise_arm"), a(5.4, "startle")], "left")], sfx=[{"t": 0.5, "kind": "thud"}], camera=cam(0.45, 0.55, 0.04))
f.shot(2, sky="day", set=[{"piece": "river"}, {"piece": "setu", "y": 0.72}, {"piece": "lanka", "x": 0.9, "scale": 0.4}],
       cast=[RAM(-0.1, [a(0.3, "walk", to=0.42, dur=3.2)], y=0.72), VAN("v1", -0.3, [a(0.5, "walk", to=0.2, dur=3.2)], y=0.72)], transition="glide",
       sfx=[{"t": 0.3, "kind": "war_horn"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(3, sky="day", set=CAMP, cast=[LAK(0.12), RAM(0.3, [a(0.4, "raise_arm"), a(1.6, "speak", dur=2), a(4.2, "offer")]), ANGAD(0.66, [a(2.6, "bow")], "left")],
       camera=cam(0.45))
f.shot(4, sky="day", set=CAMP, cast=[RAM(0.3, [a(0.4, "bless")]), ANGAD(0.62, [a(1.4, "bow"), a(2.8, "raise_arm")], "left")], sfx=[{"t": 0.4, "kind": "conch"}],
       camera=cam(0.6, 0.5, 0.05, "push"))
f.shot(5, sky="asur_hall", set=HALL, cast=[ANGAD(-0.1, [a(0.4, "walk", to=0.36, dur=2.4), a(3.6, "raise_arm")]), RAVAN()], transition="glide",
       sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.5))
f.shot(6, sky="asur_hall", set=HALL, cast=[ANGAD(0.36, [a(0.4, "raise_arm"), a(1.6, "speak", dur=2), a(4.2, "offer")]), RAVAN(acts=[a(3.0, "turn")])], camera=cam(0.4))
f.shot(7, sky="asur_hall", set=HALL, cast=[ANGAD(0.36, [a(0.4, "offer"), a(1.6, "speak", dur=2), a(4.2, "raise_arm")]), RAVAN()], camera=cam(0.45))
f.shot(8, sky="asur_hall", set=HALL, cast=[ANGAD(0.36), RAVAN(acts=[a(0.4, "raise_arm"), a(1.6, "point", dur=1.4), a(4.2, "raise_arm")])],
       sfx=[{"t": 0.4, "kind": "conch_dark"}], camera=cam(0.7, 0.5, 0.05, "push"))
f.shot(9, upto="और", sky="asur_hall", set=HALL, cast=[ANGAD(0.36, [a(0.3, "bow"), a(1.6, "pranam")]), RAVAN()], sfx=[{"t": 0.3, "kind": "bell"}],
       camera=cam(0.36, 0.5, 0.06, "push"))
f.shot(9, sky="asur_hall", set=HALL + CRACK(0.36, 0.8), cast=[ANGAD(0.36, [a(0.5, "plant"), a(3.0, "raise_arm")]), RAVAN(acts=[a(1.2, "startle")])],
       transition="slit", sfx=[{"t": 0.3, "kind": "slit_riser"}, {"t": 0.6, "kind": "thud"}], camera=cam(0.4, 0.6, 0.05, "push"))
f.shot(10, sky="asur_hall", set=COURT + CRACK(0.66), cast=[RAK("r1", 0.18), RAK("r2", 0.38, [a(2.4, "startle")]),
       ANGAD(0.66, [a(0.4, "raise_arm"), a(1.6, "speak", dur=2), a(4.2, "raise_arm")], "left")], camera=cam(0.6), thumb=True)
f.shot(11, sky="asur_hall", set=COURT + CRACK(0.66), cast=[RAK("r1", 0.18, [a(0.4, "raise_arm"), a(1.4, "walk", to=0.44, dur=1.6)]), RAK("r2", 0.2, [a(2.2, "raise_arm")], layer=1),
       ANGAD(0.66, None, "left")], transition="dissolve", camera=cam(0.5))
f.shot(12, sky="asur_hall", set=COURT + CRACK(0.66), cast=[RAK("r1", 0.44, [a(0.4, "kneel", dur=1), a(1.6, "raise_arm"), a(3.6, "startle")]),
       RAK("r2", 0.2, [a(1.2, "raise_arm"), a(2.8, "pound")], layer=1), ANGAD(0.66, None, "left")], sfx=[{"t": 2.9, "kind": "thud"}], camera=cam(0.55))
f.shot(13, sky="asur_hall", set=COURT + CRACK(0.66), cast=[MEGH(0.44, [a(0.4, "startle"), a(1.4, "walk", to=0.18, dur=1.4), a(3.0, "kneel", dur=1)]),
       ANGAD(0.66, None, "left")], camera=cam(0.45))
f.shot(14, sky="asur_hall", set=HALL[:1] + [{"piece": "torches"}] + CRACK(0.3), cast=[ANGAD(0.3),
       RAVAN_UP(0.88, [a(0.4, "walk", to=0.64, dur=1.8), a(3.0, "bow")])], sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.5))
f.shot(15, sky="asur_hall", set=COURT + CRACK(0.3), cast=[ANGAD(0.3, [a(0.4, "startle"), a(1.8, "raise_arm"), a(3.0, "speak", dur=2), a(5.0, "raise_arm")]),
       RAVAN_UP(0.64, [a(2.2, "stand")])], camera=cam(0.45))
f.shot(16, upto="वहीं", sky="asur_hall", set=COURT, cast=[ANGAD(0.3, [a(0.4, "raise_arm"), a(1.6, "point", dur=1.4)]), RAVAN_UP(0.62, [a(3.0, "turn")])],
       camera=cam(0.4))
f.shot(16, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 24}], cast=[RAM(0.5, [a(0.3, "bless")])], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.45, 0.05, "push"))
f.shot(17, sky="asur_hall", set=HALL, cast=[ANGAD(0.36, [a(0.4, "raise_arm"), a(2.4, "speak", dur=1.6)]), RAVAN(acts=[a(1.2, "nod")])], camera=cam(0.7, 0.5, 0.05, "push"))
f.shot(18, sky="dawn", set=CAMP, cast=[RAM(0.25, [a(4.2, "bless")]), ANGAD(1.1, [a(0.4, "walk", to=0.6, dur=2.6), a(3.2, "raise_arm")], "left")], transition="glide",
       sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.45))
f.shot(19, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 26}],
       cast=[RAM(0.36, [a(1.4, "bless")]), ANGAD(0.68, [a(0.4, "bow"), a(4.2, "raise_arm")], "left")], transition="dissolve", camera=cam(0.5))
f.shot(20, sky="sunrise", set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 30}],
       cast=[LAK(0.18, [a(0.5, "raise_arm")]), RAM(0.4, [a(0.4, "bless")]), ANGAD(0.62, [a(0.4, "raise_arm")], "left"), VAN("v1", 0.84, [a(0.6, "raise_arm")], "left")],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.save("Angad Paon")
