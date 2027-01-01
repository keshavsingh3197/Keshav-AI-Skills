import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
VYAS = lambda x=0.3, acts=None, facing="right", pose="sitg", **kw: c("vyasa", "sage", x, facing, {"color": "ochre", "held": "none", "pose": pose}, acts, **kw)
GAN = lambda x=0.68, acts=None, facing="left", pose="sitg", **kw: c("ganesha", "ganesha", x, facing, {"held": "manuscript", "pose": pose}, acts, **kw)
BRAHMA = lambda x=0.68, acts=None, facing="left", **kw: c("brahma", "brahma", x, facing, None, acts, **kw)

f.thumb("गणेश जी और महाभारत")
# --- scene plan (Mahabharata, Adi Parva 1) ---
HIM = f.place("himavat", "हिमालय की गोद, व्यास जी का ध्यान", sky="subah", granth="Adi Parva 1",
              set=[{"piece": "kedarnath", "shrine": False, "time": "day"}])
ASH = f.place("vyas_ashram", "व्यास जी का आश्रम, जहाँ लेखन हुआ", sky="naya_din", granth="Adi Parva 1",
              set=[{"piece": "himalaya"}, {"piece": "parnakuti", "x": 0.88}, {"piece": "lamp", "x": 0.5}])
ASH_SANJH = f.place("ashram_sanjh", "आश्रम, साँझ को भी लेखन", sky="sanjh", granth="Adi Parva 1",
                    set=[{"piece": "himalaya"}, {"piece": "parnakuti", "x": 0.88}, {"piece": "lamp", "x": 0.5}])
ASH_RAAT = f.place("ashram_raat", "आश्रम, रात में चलती लेखनी", sky="night", granth="Adi Parva 62",
                   set=[{"piece": "parnakuti", "x": 0.88}, {"piece": "hills"}, {"piece": "stars"}, {"piece": "lamp", "x": 0.5}, {"piece": "big_moon", "x": 0.2, "y": 0.2}])
KURU = f.place("kurukshetra", "कुरुक्षेत्र, कथा के भीतर", sky="kurukshetra", granth="Bhishma Parva 25-42", set=[{"piece": "kurukshetra", "calm": True}])
GHAT = f.place("jagat", "संसार, जिसकी आँखें खुलीं (गंगा घाट)", sky="naya_din", granth="Adi Parva 1", set=[{"piece": "ganga_ghat", "time": "day"}])

f.shot(1, place=ASH, title={"hindi": "गणेश जी और महाभारत"},
       cast=[VYAS(0.3, [a(0.4, "raise_arm"), a(2.4, "speak", dur=2), a(4.4, "bless")]), GAN(0.7, [a(1.2, "nod"), a(3.2, "raise_arm")])], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=HIM, cast=[VYAS(0.27, [a(0.4, "raise_arm"), a(2.0, "close_eyes", dur=1.4), a(4.0, "bless")], pose="stand")],
       transition="glide", sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 5.5}], camera=cam(0.4, 0.5, 0.05))
f.shot(3, place=HIM, cast=[VYAS(0.27, [a(0.4, "raise_arm"), a(1.8, "point", dur=1.2)], pose="stand")], camera=cam(0.4, 0.55, 0.05))
f.shot(4, place=HIM,
       cast=[BRAHMA(0.74, [a(0.4, "enter_fade"), a(2.2, "speak", dur=1.6), a(4.2, "bless")]), VYAS(0.27, [a(1.4, "pranam"), a(4.6, "bow")], pose="stand")],
       sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.55, 0.5, 0.04))
f.shot(5, place=HIM, add=[{"piece": "flowers", "count": 10}], cast=[VYAS(0.27, [a(0.4, "bow"), a(1.2, "close_eyes", dur=1)]), GAN(0.74, [a(2.4, "enter_fade"), a(4.0, "bless")], pose="stand")],
       transition="petal", sfx=[{"t": 2.4, "kind": "conch"}], camera=cam(0.55))
f.shot(6, place=HIM, cast=[VYAS(0.27, [a(0.4, "pranam"), a(2.2, "speak", dur=1.8), a(3.0, "offer")]), GAN(0.74, [a(4.4, "bless")], pose="stand")], camera=cam(0.45))
f.shot(7, place=HIM, cast=[GAN(0.74, [a(0.4, "raise_arm"), a(2.0, "speak", dur=1.6), a(4.4, "raise_arm")], pose="stand"), VYAS(0.27, [a(3.6, "nod")])], camera=cam(0.6, 0.5, 0.05))
f.shot(8, place=HIM, cast=[VYAS(0.27, [a(0.4, "offer"), a(1.6, "speak", dur=2), a(4.2, "raise_arm")]), GAN(0.74, [a(3.0, "nod"), a(5.6, "bless")], pose="stand")], camera=cam(0.4, 0.5, 0.05))
f.shot(9, place=ASH, transition="glide", add=[{"piece": "flowers", "count": 14}], cast=[GAN(0.62, [a(0.4, "raise_arm"), a(2.6, "nod")]), VYAS(0.3, [a(1.4, "pranam")])],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.55, 0.55, 0.05), thumb=True)
f.shot(10, upto="कुरु", place=ASH, cast=[VYAS(0.3, [a(0.2, "raise_arm")]), GAN(0.68, [a(0.6, "nod")])], camera=cam(0.5))
f.shot(10, place=KURU, cast=[c("arjun", "arjun", 0.5, "right", None, [a(0.4, "raise_arm"), a(3.2, "bow")], rides="rath")],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.5, 0.04))
f.shot(11, place=ASH, transition="glide", cast=[VYAS(0.3, [a(0.4, "raise_arm"), a(1.4, "speak", dur=2), a(4.6, "bless")]), GAN(0.68, [a(2.4, "close_eyes", dur=1.6), a(4.2, "raise_arm")])],
       camera=cam(0.55, 0.5, 0.05))
f.shot(12, place=ASH_SANJH, cast=[GAN(0.68, [a(0.4, "raise_arm"), a(3.0, "nod")]), VYAS(0.3, [a(1.0, "close_eyes", dur=1.2), a(2.8, "bless")])], transition="dissolve", camera=cam(0.4))
f.shot(13, place=ASH_SANJH, add=[{"piece": "clouds", "count": 2}], cast=[BRAHMA(0.5, [a(0.3, "enter_fade"), a(1.4, "speak", dur=2), a(3.4, "bless"), a(5.2, "exit_fade")], "right", y=0.36, scale=0.5, layer=1),
       GAN(0.72, [a(0.6, "nod"), a(2.8, "raise_arm")]), VYAS(0.26, [a(1.0, "speak", dur=2), a(4.0, "raise_arm")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 5.5}], camera=cam(0.5, 0.45, 0.04))
f.shot(14, place=GHAT,
       cast=[c("jan1", "man", 0.22, "right", {"color": "ochre", "eyes": "closed"}, [a(1.4, "open_eyes", dur=0.8), a(2.4, "raise_arm"), a(5.0, "pranam")]),
             c("jan2", "woman", 0.38, "right", {"color": "oxblood", "eyes": "closed"}, [a(1.8, "open_eyes", dur=0.8), a(3.0, "raise_arm"), a(5.2, "pranam")]),
             c("jan3", "oldman", 0.74, "left", {"eyes": "closed"}, [a(2.2, "open_eyes", dur=0.8), a(3.6, "raise_arm")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}, {"t": 2.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.05, "rise"))
f.shot(15, place=ASH_RAAT, cast=[GAN(0.68, [a(0.4, "raise_arm"), a(2.8, "nod")]), VYAS(0.3, [a(1.6, "speak", dur=2), a(3.6, "raise_arm")])],
       transition="glide", sfx=[{"t": 0.3, "kind": "bansuri", "end": 4.6}], camera=cam(0.5, 0.55, 0.04))
f.shot(16, place=ASH, add=[{"piece": "sunrise", "x": 0.5, "y": 0.22}, {"piece": "flowers", "count": 20}], cast=[GAN(0.68, [a(0.4, "offer"), a(3.0, "bless")], pose="stand"), VYAS(0.3, [a(1.4, "bow")], pose="stand")],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(17, place=KURU,
       cast=[c("krishna", "krishna", 0.5, "right", {"pose": "darshan"}, [a(0.4, "enter_fade"), a(2.4, "bless")], scale=0.9)], transition="glide", sfx=[{"t": 0.4, "kind": "bansuri", "end": 4.4}],
       camera=cam(0.5, 0.42, 0.05))
f.shot(18, place=ASH, transition="glide", add=[{"piece": "flowers", "count": 14}], cast=[VYAS(0.3, [a(0.4, "raise_arm"), a(3.0, "bless")], pose="stand"), GAN(0.68, [a(1.6, "nod"), a(3.8, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 5.0}], camera=cam(0.4, 0.5, 0.05))
f.shot(19, place=ASH, add=[{"piece": "flowers", "count": 16}], cast=[GAN(0.68, [a(0.4, "bless"), a(3.6, "raise_arm")]), VYAS(0.3, [a(1.6, "pranam"), a(4.6, "bow")], pose="stand")],
       camera=cam(0.5))
f.shot(20, place=HIM, transition="glide", cast=[GAN(0.74, [a(0.4, "raise_arm"), a(2.8, "bless")]), VYAS(0.27, [a(1.6, "pranam")])],
       camera=cam(0.6, 0.5, 0.04))
f.shot(21, place=HIM, add=[{"piece": "flowers", "count": 20}],
       cast=[GAN(0.55, [a(0.4, "bless")], pose="stand"), c("mushak", "mouse", 0.74, "left", None, None), VYAS(0.27, [a(0.8, "pranam")], pose="stand")],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Ganesh Lekhan")
