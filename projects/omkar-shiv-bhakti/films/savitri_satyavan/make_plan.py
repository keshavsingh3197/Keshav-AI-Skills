import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
SAV = lambda x=0.45, acts=None, facing="right", opts=None, **kw: c("savitri", "woman", x, facing, {"color": "terracotta", **(opts or {})}, acts, **kw)
SATY = lambda x=0.6, acts=None, facing="left", opts=None, **kw: c("satyavan", "man", x, facing, {"color": "ochre", **(opts or {})}, acts, **kw)
ASHVA = lambda x=0.3, acts=None, facing="right", **kw: c("ashvapati", "king", x, facing, {"color": "cream", "held": "none"}, acts, **kw)
DYU = lambda x=0.3, acts=None, facing="right", **kw: c("dyumatsena", "oldman", x, facing, {"pose": "sit", "eyes": "closed"}, acts, **kw)
NARAD = lambda x=0.6, acts=None, facing="left", **kw: c("narad", "narad", x, facing, None, acts, **kw)
YAMA = lambda x=0.7, acts=None, facing="left", **kw: c("yama", "yama", x, facing, {"held": "pasha"}, acts, **kw)

f.thumb("सावित्री सत्यवान")
# --- scene plan (Mahabharata, Vana Parva 291-295, Pativrata-mahatmya) ---
MADRA = f.place("madra_mahal", "मद्र देश, राजा अश्वपति का महल", sky="ayodhya", granth="Vana Parva 291-292",
                set=[{"piece": "rajmahal_inner", "time": "day"}])
CHUNAV = f.place("van_chunav", "वन के आश्रम, जहाँ सत्यवान मिले", sky="subah", granth="Vana Parva 292",
                 set=[{"piece": "banyan", "x": 0.8}, {"piece": "parnakuti", "x": 0.12}, {"piece": "reeds"}])
ASHRAM = f.place("dyumatsena_ashram", "वन में द्युमत्सेन का आश्रम", sky="naya_din", granth="Vana Parva 292-294",
                 set=[{"piece": "hut", "x": 0.86}, {"piece": "banyan", "x": 0.1}, {"piece": "lamp", "x": 0.68}])
ASHRAM_RAAT = f.place("ashram_raat", "आश्रम, त्रिरात्र व्रत", sky="chandni", granth="Vana Parva 294",
                      set=[{"piece": "hut", "x": 0.86}, {"piece": "banyan", "x": 0.1}, {"piece": "lamp", "x": 0.68}, {"piece": "stars"}])
VAN = f.place("van_lakdi", "घना वन, जहाँ सत्यवान लकड़ी काटने गए", sky="naya_din", granth="Vana Parva 295", set=[{"piece": "forest_deep"}])
YAMPATH = f.place("yam_path", "यम का मार्ग, दक्षिण की ओर", sky="dusk", granth="Vana Parva 295",
                  set=[{"piece": "mountains"}, {"piece": "ground_mist"}])
VAN_RAAT = f.place("van_raat", "वन, रात में सत्यवान जागे", sky="moonlit", granth="Vana Parva 295", set=[{"piece": "forest_deep", "night": True}])
BHOR = f.place("ashram_bhor", "आश्रम, नया सवेरा", sky="bhor", granth="Vana Parva 296",
               set=[{"piece": "hut", "x": 0.86}, {"piece": "banyan", "x": 0.1}, {"piece": "sunrise", "x": 0.7, "y": 0.34}, {"piece": "flowers", "count": 24}])

f.shot(1, place=YAMPATH, title={"hindi": "सावित्री सत्यवान"}, cast=[SAV(0.45, [a(0.6, "pranam"), a(2.8, "raise_arm")])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=MADRA, transition="glide", cast=[ASHVA(0.27, [a(0.4, "raise_arm")]), SAV(0.86, [a(0.6, "walk", to=0.74, dur=1.8), a(3.0, "pranam")], "left")], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.shot(3, place=CHUNAV, transition="glide", cast=[SATY(0.62, [a(1.6, "turn")], opts={"held": "axe"}), SAV(-0.1, [a(0.3, "walk", to=0.38, dur=2), a(3.0, "pranam")])], camera=cam(0.5))
f.shot(4, place=ASHRAM, cast=[DYU(0.3, [a(2.4, "nod")]), SATY(0.55, [a(0.4, "offer"), a(3.2, "bow")])], camera=cam(0.45))
f.shot(5, place=MADRA, transition="glide", cast=[NARAD(0.74, [a(0.4, "speak", dur=2), a(1.4, "point", dur=1.4)]), ASHVA(0.27, [a(2.8, "startle")])], sfx=[{"t": 2.8, "kind": "sarangi"}], camera=cam(0.5))
f.shot(6, place=MADRA, cast=[SAV(0.36, [a(0.4, "raise_arm"), a(1.4, "speak", dur=2)]), NARAD(0.74, [a(3.2, "bless")])], camera=cam(0.5))
f.shot(7, place=ASHRAM, transition="glide", cast=[DYU(0.32), c("mother", "woman", 0.16, "right", {"color": "cream", "pose": "sit"}, None), SAV(0.55, [a(0.4, "offer"), a(2.6, "pranam")], "left"),
       SATY(0.76, [a(3.8, "nod")])], camera=cam(0.45))
f.shot(8, place=ASHRAM_RAAT, transition="dissolve", cast=[SAV(0.45, [a(0.4, "close_eyes", dur=1.6), a(2.4, "bow")], opts={"pose": "sit"})], sfx=[{"t": 0.3, "kind": "drone_tanpura"}],
       camera=cam(0.5, 0.55, 0.06, "push"))
f.shot(9, place=VAN, transition="glide", cast=[SATY(-0.1, [a(0.3, "walk", to=0.6, dur=3)], "right", opts={"held": "axe"}), SAV(-0.25, [a(0.5, "walk", to=0.36, dur=3)])], camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(10, place=VAN, cast=[SATY(0.58, [a(0.4, "startle"), a(2.4, "raise_arm")], opts={"held": "none"}), SAV(0.36, [a(3.4, "offer")])], camera=cam(0.5))
f.shot(11, place=VAN, cast=[SATY(0.5, None, opts={"pose": "lie", "held": "none"}), SAV(0.3, None, opts={"pose": "sit"}), YAMA(0.8, [a(0.4, "enter_fade"), a(2.6, "point", dur=1.4), a(4.2, "raise_arm")])],
       sfx=[{"t": 0.4, "kind": "conch_dark"}], camera=cam(0.55))
f.shot(12, place=YAMPATH, transition="glide", cast=[YAMA(0.6, [a(0.4, "walk", to=1.1, dur=3.4)], "right"), SAV(0.1, [a(1.0, "walk", to=0.5, dur=3)])],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(13, place=YAMPATH, cast=[YAMA(0.7, [a(0.4, "turn"), a(1.4, "raise_arm")]), SAV(0.4, [a(2.8, "pranam")])], camera=cam(0.55))
f.shot(14, place=YAMPATH, cast=[SAV(0.4, [a(0.4, "speak", dur=2), a(1.4, "offer")]), YAMA(0.7, [a(3.4, "nod")])], camera=cam(0.5))
f.shot(15, place=YAMPATH, cast=[YAMA(0.7, [a(0.4, "bless")]), SAV(0.4, [a(1.6, "pranam"), a(3.8, "bow")])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(16, place=YAMPATH, cast=[SAV(0.4, [a(0.4, "offer"), a(1.4, "speak", dur=2)]), YAMA(0.7, [a(3.4, "raise_arm")])], camera=cam(0.5))
f.shot(17, place=YAMPATH, cast=[YAMA(0.68, [a(0.4, "bless"), a(5.4, "nod")]), SAV(0.38, [a(1.8, "speak", dur=2.4), a(2.6, "point", dur=1.4), a(4.4, "offer")])],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.52, 0.5, 0.05), thumb=True)
f.shot(18, place=VAN_RAAT, cast=[SATY(0.5, [a(0.6, "sit_up", dur=1.2), a(2.6, "stand", dur=1)], opts={"pose": "lie", "held": "none"}),
       SAV(0.3, [a(0.4, "mood", to="smile"), a(1.6, "raise_arm"), a(3.8, "pranam")], opts={"pose": "sit"})], transition="slit", sfx=[{"t": 0.3, "kind": "conch"}, {"t": 2.6, "kind": "bell"}], camera=cam(0.45, 0.55, 0.05))
f.shot(19, place=BHOR,
       cast=[SAV(0.38, [a(0.4, "raise_arm"), a(3.0, "pranam")]), SATY(0.56, [a(1.2, "pranam")])], transition="dissolve", camera=cam(0.5))
f.shot(20, place=BHOR, add=[{"piece": "flowers", "count": 8}],
       cast=[SAV(0.38, [a(0.4, "bow")]), SATY(0.56, [a(0.6, "bow")])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Savitri Satyavan")
