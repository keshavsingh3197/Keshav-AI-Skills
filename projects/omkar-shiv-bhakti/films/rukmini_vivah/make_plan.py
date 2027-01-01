import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Bhagavata 10.52-54): where each line happens -------------------------------------
# 2,4 King Bhishmaka's court in Kundina, Vidarbha (10.52.21-25) | 1,3,5,7-8 Rukmini's chamber (10.52.23-43)
# 6 Krishna's palace in Dwaraka by the sea (10.52.27-36) | 10 the chariot through the night forest (10.53.4-6)
# 9,13 Ambika's temple outside the city (10.52.42, 10.53.44-46) | 11-12 Rukmini's chamber at night (10.53.22-30)
# 14 the temple steps, the chariot (10.53.50-56) | 15-16 the road where the kings and Rukmi are stopped (10.54.1-36)
# 17 the wedding in Dwaraka (10.54.53-60) | 18-19 Dwaraka at dawn
SABHA = f.place("sabha", "कुंडिनपुर, राजा भीष्मक की सभा", sky="subah", granth="SB 10.52.21-25",
                set=[{"piece": "palace", "x": 0.84}, {"piece": "throne", "x": 0.56}, {"piece": "banner", "x": 0.08}, {"piece": "banner", "x": 0.32}, {"piece": "lamp", "x": 0.18}])
SABHA_SANJH = f.place("sabha_sanjh", "कुंडिनपुर, सांझ", sky="sanjh", granth="SB 10.52.25",
                      set=[{"piece": "palace", "x": 0.84}, {"piece": "throne", "x": 0.56}, {"piece": "banner", "x": 0.08}, {"piece": "banner", "x": 0.32}, {"piece": "torches"}])
KAKSH = f.place("kaksh", "रुक्मिणी जी का कक्ष", sky="court", granth="SB 10.52.23-43", set=[{"piece": "rajmahal_inner", "time": "dusk"}])
KAKSH_RAAT = f.place("kaksh_raat", "रुक्मिणी जी का कक्ष, रात", sky="court", granth="SB 10.53.22-30", set=[{"piece": "rajmahal_inner", "time": "night"}])
DWARKA = f.place("dwarka", "द्वारका, सागर तट का महल", sky="sea", granth="SB 10.52.27-36",
                 set=[{"piece": "river", "bank": True}, {"piece": "palace", "x": 0.82}, {"piece": "banner", "x": 0.06}, {"piece": "birds", "count": 3}])
VAN_RAAT = f.place("van_raat", "रात भर का मार्ग, वन", sky="chandni", granth="SB 10.53.4-6", set=[{"piece": "forest_deep", "night": True}])
MANDIR = f.place("mandir", "नगर के बाहर अंबिका मंदिर", sky="sanjh", granth="SB 10.52.42; 10.53.44-46",
                 set=[{"piece": "pillar", "x": 0.58}, {"piece": "pillar", "x": 0.84}, {"piece": "arch", "x": 0.71, "scale": 1.5}, {"piece": "lamp", "x": 0.52}, {"piece": "lamp", "x": 0.88}, {"piece": "banner", "x": 0.96}, {"piece": "flowers", "count": 16}])
MANDIR_BAHAR = f.place("mandir_bahar", "मंदिर की सीढ़ियाँ, प्रभु का रथ", sky="sanjh", granth="SB 10.53.50-56",
                       set=[{"piece": "arch", "x": 0.12}, {"piece": "palace", "x": 0.92}, {"piece": "flowers", "count": 22}])
MARG = f.place("marg", "राजमार्ग, यदु सेना", sky="maidan", granth="SB 10.54.1-36",
               set=[{"piece": "army"}, {"piece": "banner", "x": 0.04}, {"piece": "banner", "x": 0.96}])
VIVAH = f.place("vivah", "द्वारका में विवाह", sky="sanjh", granth="SB 10.54.53-60",
                set=[{"piece": "river", "bank": True}, {"piece": "palace", "x": 0.5}, {"piece": "banner", "x": 0.05}, {"piece": "banner", "x": 0.95}, {"piece": "lamp", "x": 0.28}, {"piece": "lamp", "x": 0.72}, {"piece": "flowers", "count": 30}])
DWARKA_BHOR = f.place("dwarka_bhor", "द्वारका, भोर", sky="dawn", set=[{"piece": "river", "bank": True}, {"piece": "palace", "x": 0.86}, {"piece": "sunrise", "x": 0.3, "y": 0.4}, {"piece": "flowers", "count": 20}])

RUK = lambda x=0.3, acts=None, facing="right", opts=None, **kw: c("rukmini", "queen", x, facing, {"color": "oxblood", "held": "none", **(opts or {})}, acts, **kw)
RUK_R = lambda x=0.4, acts=None, **kw: c("rukmini_rath", "queen", x, "right", {"color": "oxblood", "held": "none"}, acts, rides="rath", mount_opts={"driver": "krishna"}, **kw)
BHISH = lambda x=0.3, acts=None, facing="right", **kw: c("bhishmak", "king", x, facing, {"color": "cream", "held": "none", "beard": "full"}, acts, **kw)
RUKMI = lambda x=0.4, acts=None, facing="right", **kw: c("rukmi", "king", x, facing, {"color": "indigo", "headwear": "crown", "beard": "short", "held": "sword"}, acts, **kw)
SHISHU = lambda x=0.72, acts=None, facing="left", **kw: c("shishupal", "king", x, facing, {"color": "black", "headwear": "crown", "beard": "short", "held": "none"}, acts, **kw)
BRAH = lambda x=0.55, acts=None, facing="left", held="scroll", **kw: c("brahman", "sage", x, facing, {"color": "cream", "beard": "short", "held": held}, acts, **kw)
KR = lambda x=0.6, acts=None, facing="left", opts=None, **kw: c("krishna", "krishna", x, facing, {"held": "none", **(opts or {})}, acts, **kw)
KR_R = lambda x=0.5, acts=None, **kw: c("krishna_rath", "krishna", x, "right", {"held": "none"}, acts, rides="rath", mount_opts={"driver": "charioteer"}, **kw)
KRD = lambda x=0.5, acts=None, **kw: c("krishna_d", "krishna", x, "right", {"pose": "darshan"}, acts, **kw)
BAL = lambda x=0.35, acts=None, facing="right", **kw: c("balaram", "balaram", x, facing, None, acts, **kw)
AMBIKA = lambda x=0.7, acts=None, **kw: c("ambika", "durga", x, "left", None, acts, **{"scale": 0.8, **kw})
RAJA = lambda i, x, color, acts=None, facing="left", **kw: c(i, "king", x, facing, {"color": color, "held": "none"}, acts, **kw)

f.thumb("रुक्मिणी विवाह")
f.shot(1, place=KAKSH, title={"hindi": "रुक्मिणी विवाह"}, cast=[RUK(0.3, [a(0.4, "offer"), a(2.6, "pranam"), a(4.2, "bow")])],
       sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.36, 0.5, 0.04))
f.shot(2, place=SABHA, cast=[BHISH(0.3, [a(0.4, "bless"), a(4.0, "raise_arm")]), RUK(0.55, [a(1.4, "pranam"), a(2.6, "bow")], "left")],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.45))
f.shot(3, place=KAKSH, cast=[RUK(0.3, [a(0.4, "offer"), a(4.2, "bow")], opts={"pose": "sitg"}), KR(0.62, [a(1.6, "enter_fade"), a(3.2, "bless"), a(5.4, "exit_fade")])],
       transition="dissolve", sfx=[{"t": 1.6, "kind": "bansuri", "end": 6.0}], camera=cam(0.45, 0.55, 0.05))
f.shot(4, place=SABHA_SANJH, transition="glide", cast=[RUKMI(0.36, [a(0.4, "raise_arm"), a(2.4, "point", dur=1.2)]), SHISHU(1.1, [a(0.6, "walk", to=0.66, dur=2.0), a(3.6, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.5))
f.shot(5, place=KAKSH, transition="glide", cast=[RUK(0.28, [a(0.4, "offer"), a(3.0, "pranam")], opts={"held": "scroll"}), BRAH(0.52, [a(1.4, "bow"), a(3.4, "walk", to=1.1, dur=2.4)], held="none")],
       camera=cam(0.45))
f.shot(6, place=DWARKA, cast=[BRAH(0.3, [a(0.4, "raise_arm"), a(3.4, "offer")], "right"), KR(0.6, [a(1.8, "nod"), a(4.4, "bless")], opts={"pose": "sitg"})],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.45, 0.55, 0.04))
f.shot(7, place=KAKSH, cast=[RUK(0.4, [a(0.4, "offer"), a(2.6, "pranam"), a(3.8, "bow")])], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "sarangi", "end": 5.0}], camera=cam(0.45, 0.5, 0.05))
f.shot(8, place=KAKSH, cast=[RUK(0.3, [a(0.4, "raise_arm"), a(2.2, "point", dur=1.2), a(3.8, "offer")]),
       c("simha", "lion", 0.7, "left", None, [a(1.0, "roar")], scale=0.7)], camera=cam(0.5))
f.shot(9, place=MANDIR, transition="glide", cast=[RUK(0.05, [a(0.4, "walk", to=0.32, dur=2.2), a(3.0, "pranam"), a(4.2, "bow")]), AMBIKA(0.7, [a(2.4, "bless")])],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.shot(10, place=VAN_RAAT, cast=[KR_R(-0.5, [a(0.4, "walk", to=0.5, dur=3.4), a(4.2, "raise_arm")])], transition="glide",
       sfx=[{"t": 0.3, "kind": "horse_whinny"}, {"t": 0.8, "kind": "tabla"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(11, place=KAKSH_RAAT, cast=[RUK(0.4, [a(0.2, "mood", to="sad"), a(0.4, "raise_arm"), a(2.0, "close_eyes", dur=1.2), a(3.8, "bow")])], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "sarangi", "end": 5.0}], camera=cam(0.45, 0.5, 0.05))
f.shot(12, place=KAKSH_RAAT, cast=[RUK(0.34, [a(0.4, "startle"), a(3.4, "mood", to="smile"), a(4.8, "pranam"), a(5.4, "bow")]), BRAH(1.1, [a(0.8, "walk", to=0.64, dur=2.0), a(3.2, "raise_arm")], held="none")],
       sfx=[{"t": 3.2, "kind": "bell"}], camera=cam(0.5))
f.shot(13, place=MANDIR, cast=[RUK(0.3, [a(0.4, "bow"), a(2.4, "pranam"), a(4.6, "offer")]), AMBIKA(0.7, [a(3.0, "bless")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "bell"}, {"t": 3.0, "kind": "conch"}], camera=cam(0.5, 0.5, 0.05))
f.shot(14, place=MANDIR_BAHAR,
       cast=[RUK_R(0.3, [a(0.4, "raise_arm"), a(1.6, "walk", to=0.62, dur=3.0), a(4.8, "raise_arm")])],
       transition="slit", sfx=[{"t": 0.3, "kind": "conch"}, {"t": 1.6, "kind": "horse_whinny"}], camera=cam(0.5, 0.5, 0.04), thumb=True)
f.shot(15, place=MARG, add=[{"piece": "dust", "x": 0.48, "y": 0.722, "at": 2.6}], transition="glide", cast=[c("yadav1", "soldier", 0.13, "right", None, [a(1.2, "raise_arm")]), c("yadav2", "soldier", 0.16, "right", None, [a(3.0, "raise_arm")]), BAL(0.36, [a(1.8, "raise_arm"), a(2.6, "plant")]),
       RAJA("raja1", 1.1, "black", [a(0.3, "walk", to=0.62, dur=1.8), a(2.8, "startle")]), RAJA("raja2", 1.25, "indigo", [a(0.5, "walk", to=0.8, dur=1.8), a(3.2, "startle"), a(5.0, "raise_arm")])], sfx=[{"t": 2.0, "kind": "thud"}], camera=cam(0.5))
f.shot(16, place=MARG, add=[{"piece": "dust"}], transition="dissolve", cast=[KR(0.3, [a(1.4, "raise_arm")], "right"), RUKMI(1.1, [a(0.3, "walk", to=0.66, dur=1.4), a(2.2, "stagger"), a(3.6, "bow")], "left")],
       sfx=[{"t": 2.2, "kind": "sword"}], camera=cam(0.5))
f.shot(17, place=VIVAH, cast=[BAL(0.2, [a(2.4, "bless")]), KR(0.4, [a(0.4, "bless"), a(4.4, "raise_arm")], "right"), RUK(0.6, [a(1.2, "offer"), a(3.4, "pranam")], "left")],
       transition="glide", sfx=[{"t": 0.3, "kind": "dhol"}, {"t": 2.4, "kind": "conch"}], camera=cam(0.45))
f.shot(18, place=DWARKA_BHOR, cast=[c("bhakt", "woman", 0.26, "right", {"color": "terracotta", "held": "lamp"}, [a(0.4, "offer"), a(2.4, "pranam"), a(4.2, "bow")]),
       KRD(0.6, [a(1.4, "enter_fade"), a(3.2, "bless")])], transition="dissolve", sfx=[{"t": 1.4, "kind": "bansuri", "end": 6.0}], camera=cam(0.45, 0.5, 0.04))
f.shot(19, place=DWARKA_BHOR, cast=[KRD(0.4, [a(0.3, "bless")]), c("rukmini_d", "lakshmi", 0.62, "left", None, [a(0.6, "bless")], scale=0.9)],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.04))
f.save("Rukmini Vivah")
