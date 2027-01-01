import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
a = lambda t, do, **k: {"t": t, "do": do, **k}
VAS = lambda x=0.4, acts=None, facing="right", **kw: c("vasudev", "king", x, facing, {"color": "cream", "held": "none"}, acts, **kw)
DEV = lambda x=0.6, acts=None, facing="left", opts=None, **kw: c("devaki", "queen", x, facing, {"color": "terracotta", **(opts or {})}, acts, **kw)
KANSA = lambda x=0.7, acts=None, facing="left", **kw: c("kansa", "king", x, facing, {"color": "oxblood"}, acts, **kw)
BABY = lambda x=0.5, acts=None, **kw: c("baby", "krishna", x, "right", {"held": "none"}, acts, **{"scale": 0.45, **kw})
VISH = lambda x=0.5, acts=None, **kw: c("vishnu", "vishnu", x, "right", {"pose": "darshan"}, acts, **{"scale": 0.95, **kw})
MAYA = lambda x=0.5, acts=None, **kw: c("yogamaya", "durga", x, "left", None, acts, **{"scale": 0.85, **kw})
KAN = lambda acts=None: c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, acts, scale=0.9)


# --- scene plan (Bhagavatam 10.1-10.4): Mathura's palace gate (the wedding), the royal road out of Mathura (the
#     voice from the sky), Kamsa's prison cell by night, Vraj by night (Rohini), the rain road, the Yamuna at night,
#     Gokul again (Yashoda's side), the Yamuna at dawn ---
MATHURA = f.place("mathura", "मथुरा का राजद्वार, विवाह", sky="bhor", granth="SB 10.1.29-33",
                  set=[{"piece": "palace_gate", "time": "sun", "name": "मथुरा", "petals": 40}])
MARG = f.place("marg", "मथुरा का राजमार्ग", sky="naya_din", granth="SB 10.1.33-34",
               set=[{"piece": "city_gate", "x": 0.12}, {"piece": "hills"}, {"piece": "banner", "x": 0.9, "color": "oxblood"}])
KARA = f.place("kara", "कंस का कारागार", sky="moonlit", granth="SB 10.1.65-10.3.52", set=[{"piece": "kara_griha"}])
KARA_L = f.place("kara_l", "कारागार में प्रकाश", sky="chandni", granth="SB 10.3.8-31", set=[{"piece": "kara_griha"}])
VRAJ = f.place("vraj", "व्रज, रोहिणी जी का निवास", sky="chandni", granth="SB 10.2.8", set=[{"piece": "vraj_gokul", "time": "night"}])
VARSHA = f.place("varsha", "वर्षा में गोकुल की राह", sky="storm", granth="SB 10.3.48-49",
                 set=[{"piece": "city_gate", "x": 0.88}, {"piece": "hills"}, {"piece": "rain"}])
YAM_N = f.place("yam_n", "उफनती यमुना, रात", sky="moonlit", granth="SB 10.3.50", set=[{"piece": "yamuna_bank", "time": "night"}])
YAM_B = f.place("yam_b", "यमुना तट, नया दिन", sky="bhor", set=[{"piece": "yamuna_bank", "time": "day"}])

f.thumb("कृष्ण जन्म")
f.shot(1, place=KARA_L, title={"hindi": "कृष्ण जन्म", "x": 0.22}, cast=[BABY(0.55, [a(0.6, "enter_fade"), a(2.6, "raise_arm")], scale=0.6)], camera=cam(0.55, 0.5, 0.04))
f.shot(2, place=MATHURA,
       cast=[VAS(0.1, [a(0.3, "walk", to=0.27, dur=2)]), DEV(0.9, [a(0.4, "walk", to=0.74, dur=2), a(3.0, "pranam")], "left")], transition="glide", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.shot(3, place=MARG, add=[{"piece": "lightning", "at": [1.2]}],
       cast=[VAS(0.3), DEV(0.45, None, "right"), KANSA(0.72, [a(1.3, "startle"), a(3.4, "raise_arm")])], transition="glide", sfx=[{"t": 1.2, "kind": "thunder"}], camera=cam(0.5))
f.shot(4, place=MARG, sky="toofan", add=[{"piece": "lightning", "at": [0.6]}, {"piece": "dust"}], cast=[KANSA(0.55, [a(0.4, "startle"), a(2.0, "point", dur=1.4)])],
       sfx=[{"t": 0.5, "kind": "thunder"}], camera=cam(0.55, 0.5, 0.06, "push"))
f.shot(5, place=KARA, cast=[c("narad", "narad", 0.86, "left", None, [a(0.3, "speak", dur=1.2), a(1.8, "exit_fade")]),
       VAS(0.2, [a(3.0, "bow")]), DEV(0.36, [a(3.4, "close_eyes", dur=1)], "right"), KANSA(0.66, [a(2.0, "point", dur=1.2), a(4.2, "exit_fade")])], transition="glide", title={"hindi": "कारागार"}, camera=cam(0.5))
f.shot(6, place=KARA, cast=[VAS(0.27, [a(0.6, "bow")]), DEV(0.74, [a(1.2, "weep", dur=1.6), a(3.4, "bow")])], sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.5, 0.55, 0.05))
f.shot(7, place=VRAJ,
       cast=[MAYA(0.3, [a(0.4, "enter_fade"), a(2.2, "bless")]), c("rohini", "queen", 0.74, "left", {"color": "ochre"}, [a(1.2, "pranam"), a(3.6, "bow")])], transition="glide", camera=cam(0.5))
f.shot(8, place=KARA, cast=[VAS(0.27, [a(0.4, "pranam")]), DEV(0.74, [a(1.6, "raise_arm")])], transition="glide", camera=cam(0.5, 0.45, 0.05, "rise"))
f.shot(9, place=KARA_L, add=[{"piece": "flowers", "count": 20}], cast=[VISH(0.5, [a(0.4, "enter_fade")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.42, 0.05), thumb=True)
f.shot(10, place=KARA_L, add=[{"piece": "flowers", "count": 22}], cast=[VISH(0.5, [a(0.6, "bless")])], camera=cam(0.5, 0.4, 0.06, "push"))
f.shot(11, place=KARA_L, add=[{"piece": "flowers", "count": 16}],
       cast=[VAS(0.2, [a(0.4, "pranam"), a(3.4, "bow")]), VISH(0.5, [a(2.0, "bless")], scale=0.85), DEV(0.8, [a(0.8, "pranam")])], camera=cam(0.5))
f.shot(12, place=KARA, cast=[VISH(0.5, [a(0.3, "exit_fade")], scale=0.85), BABY(0.5, [a(1.4, "enter_fade")]), DEV(0.76, [a(2.6, "offer")])], transition="dissolve", camera=cam(0.5, 0.55, 0.05))
f.shot(13, place=KARA,
       cast=[c("guard", "warrior", 0.66, "left", {"pose": "sit", "eyes": "closed"}, None, scale=0.85), VAS(0.25, [a(0.4, "startle"), a(1.8, "walk", to=0.45, dur=2.2)]),
             BABY(0.23, [a(1.8, "walk", to=0.43, dur=2.2)], y=0.68, scale=0.32)], sfx=[{"t": 0.4, "kind": "rope_creak"}], camera=cam(0.5))
f.shot(14, place=VARSHA, add=[{"piece": "lightning", "at": [1.5]}],
       cast=[VAS(0.1, [a(0.3, "walk", to=0.75, dur=4.4)]), BABY(0.08, [a(0.3, "walk", to=0.73, dur=4.4)], y=0.6, scale=0.32)], transition="glide", sfx=[{"t": 0.2, "kind": "rain"}, {"t": 1.5, "kind": "thunder"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(15, place=VARSHA,
       cast=[c("shesha", "sheshnag5", 0.37, "left", None, [a(0.4, "enter_fade")], y=0.82, scale=1.35, layer=0), VAS(0.53, [a(3.2, "bow")], scale=0.85), BABY(0.51, None, y=0.63, scale=0.28)],
       sfx=[{"t": 0.2, "kind": "rain"}], camera=cam(0.5))
f.shot(16, place=YAM_N,
       cast=[VAS(0.1, [a(0.3, "walk", to=0.85, dur=4.6)]), BABY(0.08, [a(0.3, "walk", to=0.83, dur=4.6)], y=0.68, scale=0.32)], transition="glide", camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(17, place=VRAJ,
       cast=[c("yashoda", "yashoda", 0.66, "left", {"pose": "lie"}, None), BABY(0.52, [a(1.4, "enter_fade")], y=0.8, scale=0.32), VAS(0.27, [a(0.4, "offer"), a(3.2, "walk", to=-0.2, dur=2)])],
       transition="glide", title={"hindi": "गोकुल"}, camera=cam(0.5, 0.55, 0.05))
f.shot(18, place=KARA, cast=[KANSA(0.3, [a(0.4, "raise_arm")], "right"), MAYA(0.55, [a(1.4, "fly", to=0.6, y=0.35, dur=2.4)], scale=0.6)], transition="glide", sfx=[{"t": 1.4, "kind": "slit_riser"}], camera=cam(0.5, 0.45))
f.shot(19, place=KARA, add=[{"piece": "lightning", "at": [0.8]}],
       cast=[MAYA(0.62, [a(0.4, "enter_fade"), a(1.6, "point", dur=1.6)], y=0.5), KANSA(0.27, [a(1.2, "startle"), a(4.2, "exit_fade")], "right")], sfx=[{"t": 0.8, "kind": "thunder"}], camera=cam(0.5))
f.shot(20, place=YAM_B, cast=[KAN([a(0.3, "enter_fade")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5, 0.42))
f.shot(21, place=YAM_B, cast=[VAS(0.18, [a(0.6, "pranam")]), KAN([a(1.2, "bless")]), DEV(0.82, [a(0.9, "pranam"), a(3.6, "bow")])], camera=cam(0.5, 0.45, 0.04))
f.shot(22, place=YAM_B, add=[{"piece": "flowers", "count": 30}],
       cast=[VAS(0.18, [a(0.4, "bow")]), KAN(), DEV(0.82, [a(0.5, "bow")])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Krishna Janm")
