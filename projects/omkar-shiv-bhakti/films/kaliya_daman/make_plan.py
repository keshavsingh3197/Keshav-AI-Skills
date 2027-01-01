import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
K = 1.3
KAN = lambda x=0.5, acts=None, facing="right", **kw: c("kanha", "krishna", x, facing, {"held": "none"}, acts, **{"scale": 0.78, **kw})
NAG = lambda x=0.6, acts=None, **kw: c("kaliya", "sheshnag5", x, "left", None, acts, **{"y": 0.72, "scale": 0.9 * K, **kw})
GOPA = lambda i, x, acts=None, facing="right", **kw: c(i, "child", x, facing, {"costume": "dhoti", "held": "staff", "color": "ochre"}, acts, **kw)
YASH = lambda x=0.25, acts=None: c("yashoda", "yashoda", x, "right", None, acts)
NAGPATNI = lambda i, x, acts=None: c(i, "queen", x, "left", {"color": "indigo", "held": "none"}, acts, scale=0.85)

# --- scene plan (Bhagavatam 10.15.47-10.16.67): the poisoned pool of the Kalindi, the pasture bank where the boys
#     and cows fell, the kadamba over the water, the dance at the bright morning bank, the ocean, Vraj at dusk ---
KUND = f.place("kund", "कालिंदी का विषैला कुंड", sky="naya_din", granth="SB 10.16.4-9",
               set=[{"piece": "yamuna_bank", "time": "day"}, {"piece": "smoke", "count": 4, "color": "green"}])
CHARA = f.place("chara", "यमुना तट का चरागाह", sky="subah", granth="SB 10.15.47-52, 10.16.10-21",
                set=[{"piece": "river"}, {"piece": "reeds", "x": 0.9}, {"piece": "banyan", "x": 0.1}, {"piece": "hills"}])
NRITYA = f.place("nritya", "कालिय के फनों पर नृत्य, यमुना की धारा", sky="bhor", granth="SB 10.16.26-30",
                 set=[{"piece": "yamuna_bank", "time": "day"}])
SAGAR = f.place("sagar", "समुद्र की ओर, रमणक द्वीप", sky="sea", granth="SB 10.16.60-63",
                set=[{"piece": "sea"}, {"piece": "birds", "count": 3}])
NIRMAL = f.place("nirmal", "निर्मल यमुना", sky="subah", granth="SB 10.16.65-67", set=[{"piece": "yamuna_bank", "time": "day"}])
VRAJ = f.place("vraj", "व्रज, संध्या", sky="sanjh", set=[{"piece": "vraj_gokul", "time": "dusk"}])

f.thumb("कालिय दमन")
f.shot(1, place=NRITYA, title={"hindi": "कालिय दमन", "x": 0.2}, cast=[NAG(0.5, None, y=0.74), KAN(0.6, [{"t": 0.8, "do": "raise_arm"}], y=0.25)], camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=KUND, cast=[NAG(0.55, [{"t": 0.8, "do": "rear"}])], transition="glide", title={"hindi": "कालिय कुंड", "x": 0.2}, camera=cam(0.55, 0.6, 0.06))
f.shot(3, place=KUND, add=[{"piece": "birds", "count": 3}], cast=[NAG(0.62, [{"t": 1.4, "do": "rear"}])], camera=cam(0.55, 0.45))
f.shot(4, place=CHARA, cast=[GOPA("g1", 0.3, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 1.8, "do": "fall"}]), GOPA("g2", 0.48, [{"t": 1.0, "do": "fall"}]),
       c("gau1", "cow", 0.76, "left", {"coat": "white"}, None, scale=0.6)], transition="glide", camera=cam(0.45))
f.shot(5, place=CHARA, add=[{"piece": "flowers", "count": 10}], cast=[GOPA("g1", 0.28, [{"t": 1.6, "do": "sit_up"}]),
       KAN(0.62, [{"t": 0.4, "do": "bless"}], "left")], camera=cam(0.5))
f.shot(6, place=KUND, cast=[KAN(0.3, [{"t": 0.4, "do": "raise_arm"}, {"t": 1.6, "do": "fly", "to": 0.6, "y": 0.76, "dur": 1.4}], y=0.42)],
       transition="glide", sfx=[{"t": 2.9, "kind": "swish"}], camera=cam(0.5))
f.shot(7, place=KUND, cast=[NAG(0.5, [{"t": 0.4, "do": "rear"}]), KAN(0.5, [{"t": 1.0, "do": "startle"}], y=0.62)], camera=cam(0.5, 0.6, 0.06))
f.shot(8, place=KUND, cast=[YASH(0.3, [{"t": 0.4, "do": "weep", "dur": 2}, {"t": 2.4, "do": "kneel", "dur": 1}]), GOPA("g2", 0.55, [{"t": 1.0, "do": "startle"}]),
       c("nand", "villager", 0.74, "left", {"beard": "full", "color": "cream", "held": "staff"}, [{"t": 1.6, "do": "point", "dur": 1.2}])], transition="glide", camera=cam(0.45))
f.shot(9, place=KUND, cast=[NAG(0.5), KAN(0.5, [{"t": 0.4, "do": "raise_arm"}, {"t": 1.4, "do": "fly", "to": 0.6, "y": 0.25, "dur": 1.6}], y=0.62)], transition="glide", camera=cam(0.5, 0.55))
f.shot(10, place=NRITYA, cast=[NAG(0.5, [{"t": 0.6, "do": "rear"}]), KAN(0.6, [{"t": 0.4, "do": "raise_arm"}, {"t": 1.8, "do": "turn"}, {"t": 2.6, "do": "raise_arm"}], y=0.25)],
       transition="slit", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.06), thumb=True)
f.shot(11, place=NRITYA, cast=[NAG(0.5, [{"t": 0.4, "do": "rear"}, {"t": 2.4, "do": "rear"}]),
       KAN(0.6, [{"t": 0.6, "do": "pound"}, {"t": 2.6, "do": "pound"}], y=0.25)], camera=cam(0.5, 0.45))
f.shot(12, place=NRITYA, add=[{"piece": "flowers", "count": 40}], cast=[NAG(0.5), KAN(0.6, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.0, "do": "bless"}], y=0.25)],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.42, 0.04, "rise"))
f.shot(13, place=NRITYA, cast=[NAG(0.5, [{"t": 0.6, "do": "bow"}]), KAN(0.6, None, y=0.25)], camera=cam(0.5, 0.55))
f.shot(14, place=NRITYA, cast=[NAGPATNI("np1", 0.66, [{"t": 0.3, "do": "enter_fade"}, {"t": 1.4, "do": "pranam"}]), NAGPATNI("np2", 0.82, [{"t": 0.5, "do": "enter_fade"}, {"t": 1.8, "do": "kneel", "dur": 1}]),
       KAN(0.3, None, "right")], camera=cam(0.55))
f.shot(15, place=NRITYA, cast=[NAGPATNI("np1", 0.66, [{"t": 0.4, "do": "bow"}, {"t": 2.0, "do": "pranam"}]), KAN(0.3, [{"t": 2.6, "do": "nod"}], "right")], camera=cam(0.5))
f.shot(16, place=NRITYA, cast=[KAN(0.3, [{"t": 0.4, "do": "bless"}], "right"), NAG(0.66, [{"t": 1.6, "do": "bow"}])], transition="dissolve", camera=cam(0.5))
f.shot(17, place=NRITYA, cast=[KAN(0.3, [{"t": 0.4, "do": "point", "dur": 1.6}], "right"), NAG(0.66, [{"t": 2.2, "do": "exit_fade"}])], camera=cam(0.5))
f.shot(18, place=SAGAR, cast=[NAG(0.5, [{"t": 0.4, "do": "rear"}, {"t": 2.6, "do": "bow"}])], transition="glide", camera=cam(0.5, 0.55, 0.05))
f.shot(19, place=NIRMAL, add=[{"piece": "birds", "count": 4}],
       cast=[GOPA("g1", 0.27, [{"t": 0.4, "do": "raise_arm"}]), GOPA("g2", 0.44, [{"t": 0.8, "do": "raise_arm"}]), YASH(0.66, [{"t": 1.4, "do": "pranam"}])], transition="glide", camera=cam(0.45))
f.shot(20, place=VRAJ, cast=[c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, [{"t": 0.3, "do": "enter_fade"}])], transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.42))
f.shot(21, place=VRAJ, cast=[c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, [{"t": 0.6, "do": "bless"}])], camera=cam(0.5, 0.42, 0.04))
f.shot(22, place=VRAJ, add=[{"piece": "flowers", "count": 24}],
       cast=[c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}), GOPA("g1", 0.2, [{"t": 0.4, "do": "pranam"}]), YASH(0.8, [{"t": 0.6, "do": "pranam"}])],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.save("Kaliya Daman")
