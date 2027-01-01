import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Mahabharata, Udyoga Parva: Ganguli LXXXIX-XCI, Critical Ed. 5.89) -------------------------------------
# Hastinapura's gate, the city decked to welcome the envoy of peace (2-3)
HASTI = f.place("hastinapur", "हस्तिनापुर का नगर द्वार", sky="day", granth="MBh Udyoga LXXXIX",
                set=[{"piece": "city_gate", "x": 0.84}, {"piece": "banner", "x": 0.62}, {"piece": "hills"}])
# Duryodhana's palace hall laid for the royal feast, at dusk (4-7)
DUR_MAHAL = f.place("dur_mahal", "दुर्योधन का राजमहल, राजसी भोज", sky="court", granth="CE 5.89.11-25",
                    set=[{"piece": "rajmahal_inner", "time": "dusk"}])
# the great-souled Vidura's plain wooden house: evening (1, 8, 15), day (9-14), next morning (18)
VIDUR_GHAR = f.place("vidur_ghar", "महात्मा विदुर का घर, संध्या", sky="court", granth="CE 5.89.34-40",
                     set=[{"piece": "vidura_house", "time": "dusk"}])
VIDUR_DIN = f.place("vidur_din", "विदुर का घर, दिन में सत्कार", sky="court", granth="CE 5.89.35-40",
                    set=[{"piece": "vidura_house", "time": "day"}])
# Gita 9.26: what is offered with love (16-17, 19)
BHAAV = f.place("bhaav", "पत्रं पुष्पं फलं तोयं", sky="lotus", granth="BG 9.26",
                set=[{"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "lotus_lake", "y": 0.78}, {"piece": "flowers", "count": 24}])

KR = lambda x=0.5, acts=None, facing="left", opts=None, **kw: c("krishna", "krishna", x, facing, {"held": "none", **(opts or {})}, acts, **kw)
KRD = lambda x=0.5, acts=None, **kw: c("krishna_d", "krishna", x, "right", {"pose": "darshan"}, acts, **{"scale": 1.1, **kw})
DUR = lambda x=0.72, acts=None, facing="left", **kw: c("duryodhan", "king", x, facing, {"color": "oxblood", "held": "none"}, acts, **kw)
VIDUR = lambda x=0.3, acts=None, facing="right", opts=None, **kw: c("vidur", "old_man", x, facing, {"color": "cream", "held": "staff", **(opts or {})}, acts, **kw)

f.thumb("विदुर जी का भोजन")
f.shot(1, place=VIDUR_GHAR, title={"hindi": "विदुर जी का भोजन", "x": 0.24, "y": 0.14}, cast=[VIDUR(0.3, [a(0.4, "offer"), a(4.0, "pranam")], opts={"pose": "sitg", "held": "kalash"}),
       KR(0.7, [a(1.6, "nod"), a(4.4, "bless")], opts={"pose": "sitg"})], sfx=[{"t": 0.3, "kind": "bansuri", "end": 6.0}], camera=cam(0.42, 0.55, 0.04))
f.shot(2, place=HASTI, cast=[KR(-0.1, [a(0.4, "walk", to=0.45, dur=3.0), a(4.2, "raise_arm")], "right")], transition="glide",
       sfx=[{"t": 0.3, "kind": "tabla"}], camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(3, place=HASTI, add=[{"piece": "flowers", "count": 20}], cast=[KR(0.3, [a(0.4, "bless")], "right"),
       c("praja", "villager", 0.52, "left", {"color": "terracotta", "held": "none"}, [a(1.0, "bow")]), c("nagari", "woman", 0.7, "left", {"color": "ochre", "headwear": "veil", "held": "lamp"}, [a(1.8, "offer")])],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.shot(4, place=DUR_MAHAL, cast=[DUR(0.3, [a(0.4, "offer"), a(3.0, "raise_arm")], "right")], transition="glide", sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.5))
f.shot(5, place=DUR_MAHAL, cast=[KR(0.27, [a(0.6, "raise_arm"), a(3.0, "nod")], "right"), DUR(0.74, [a(1.6, "offer")])], camera=cam(0.4))
f.shot(6, place=DUR_MAHAL, cast=[KR(0.27, [a(0.4, "speak", dur=2), a(2.6, "raise_arm")], "right"), DUR(0.74, [a(4.4, "nod")])], transition="dissolve", camera=cam(0.35, 0.5, 0.05))
f.shot(7, place=DUR_MAHAL, cast=[KR(0.27, [a(0.4, "point", dur=1.2), a(3.0, "raise_arm")], "right"), DUR(0.74, [a(2.0, "startle")])], camera=cam(0.5))
f.shot(8, place=VIDUR_GHAR, cast=[KR(-0.1, [a(0.4, "walk", to=0.3, dur=3.2), a(4.0, "pranam")], "right"), VIDUR(0.74, [a(3.0, "pranam")], "left", opts={"held": "none"})], transition="glide",
       sfx=[{"t": 0.3, "kind": "bansuri", "end": 5.0}], camera=cam(0.45, 0.5, 0.03, "pan_right"))
BHISHMA = lambda x, acts=None, facing="right", **kw: c("bhishma", "old_man", x, facing, {"color": "ochre", "held": "none"}, acts, **kw)
DRONA = lambda x, acts=None, facing="right", **kw: c("drona", "sage", x, facing, {"color": "terracotta", "held": "dhanush"}, acts, **kw)
KRIPA = lambda x, acts=None, facing="right", **kw: c("kripa", "sage", x, facing, {"color": "cream", "held": "none"}, acts, **kw)
VIPRA = lambda id_, x, acts=None, facing="left": c(id_, "sage", x, facing, {"color": "cream", "held": "none"}, acts, scale=0.9)
f.shot(9, place=VIDUR_DIN, cast=[KR(0.74, [a(4.6, "nod")], "left"), BHISHMA(-0.1, [a(0.3, "walk", to=0.4, dur=2.2), a(3.4, "offer")]), DRONA(-0.24, [a(0.5, "walk", to=0.26, dur=2.2), a(3.8, "point", dur=1.2)]),
       KRIPA(-0.38, [a(0.7, "walk", to=0.12, dur=2.2), a(4.2, "offer")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.45))
f.shot(10, place=VIDUR_DIN, cast=[KR(0.74, [a(0.4, "speak", dur=1.6), a(1.0, "raise_arm"), a(2.6, "bless")], "left"), BHISHMA(0.4, [a(2.2, "bow"), a(3.6, "walk", to=-0.15, dur=2.0)], "left"),
       DRONA(0.26, [a(2.4, "bow"), a(3.8, "walk", to=-0.3, dur=2.0)], "left"), KRIPA(0.12, [a(2.6, "bow"), a(4.0, "walk", to=-0.45, dur=2.0)], "left")], camera=cam(0.5))
f.shot(11, place=VIDUR_DIN, cast=[VIDUR(0.34, [a(0.4, "pranam"), a(1.8, "offer"), a(3.6, "raise_arm"), a(5.4, "bow")], opts={"held": "lamp"}),
       KR(0.7, [a(4.4, "bless")], opts={"pose": "sitg"})], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.48, 0.55, 0.05))
f.shot(12, place=VIDUR_DIN, cast=[VIDUR(-0.1, [a(0.3, "walk", to=0.32, dur=2.0), a(2.6, "offer"), a(4.0, "offer"), a(5.6, "pranam")], opts={"held": "kalash"}),
       KR(0.7, [a(4.6, "nod")], opts={"pose": "sitg"})], transition="dissolve", camera=cam(0.48, 0.55, 0.05))
f.shot(13, place=VIDUR_DIN, cast=[KR(0.27, [a(0.4, "give", item="kalash", **{"with": "vipra1"})], "right", opts={"held": "kalash"}), VIPRA("vipra1", 0.6, [a(1.4, "bow"), a(4.4, "bless")]),
       VIPRA("vipra2", 0.8, [a(2.0, "bow"), a(4.8, "bless")])], transition="dissolve", camera=cam(0.45))
f.shot(14, place=VIDUR_DIN, cast=[VIDUR(0.36, [a(0.4, "speak", dur=2.2), a(1.2, "raise_arm"), a(3.8, "pranam")], opts={"pose": "sitg", "held": "kalash"}),
       KR(0.7, [a(2.6, "nod"), a(4.6, "bless")], opts={"pose": "sitg"})], camera=cam(0.5, 0.55, 0.05))
f.shot(15, place=VIDUR_GHAR, cast=[VIDUR(0.36, [a(0.4, "offer"), a(4.6, "pranam")], opts={"pose": "sitg", "held": "kalash"}),
       KR(0.7, [a(1.6, "raise_arm"), a(3.4, "bless")], opts={"pose": "sitg"})], transition="slit", sfx=[{"t": 0.3, "kind": "bansuri", "end": 6.4}], camera=cam(0.48, 0.5, 0.05), thumb=True)
f.shot(16, place=BHAAV, cast=[KRD(0.5, [a(0.4, "enter_fade"), a(3.0, "bless")])], sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.42, 0.04))
f.shot(17, place=BHAAV, cast=[VIDUR(0.2, [a(0.4, "offer"), a(4.2, "bow")], opts={"held": "padma"}), KRD(0.5, [a(2.4, "bless"), a(6.4, "raise_arm")]),
       c("nagari", "woman", 0.8, "left", {"color": "ochre", "headwear": "veil", "held": "kalash"}, [a(1.2, "offer"), a(5.4, "pranam")])], transition="dissolve", sfx=[{"t": 2.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04))
f.shot(18, place=VIDUR_DIN, cast=[VIDUR(0.3, [a(0.4, "pranam"), a(2.6, "bow")], opts={"held": "none"}), KR(0.72, [a(1.0, "bless")], "left")], transition="glide", camera=cam(0.5))
f.shot(19, place=BHAAV, cast=[KRD(0.5, [a(0.3, "bless")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.42, 0.04))
f.save("Vidur ji ka Bhojan")
