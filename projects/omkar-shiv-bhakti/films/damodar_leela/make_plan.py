import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
KAN = lambda x=0.55, acts=None, facing="left", **kw: c("kanha", "krishna", x, facing, {"held": "none"}, acts, **{"scale": 0.7, **kw})
YASH = lambda x=0.35, acts=None, facing="right", opts=None, **kw: c("yashoda", "yashoda", x, facing, {**(opts or {})}, acts, **kw)
MONKEY = lambda i, x, acts=None: c(i, "vanara", x, "left", None, acts, scale=0.5)
DEVA = lambda i, x, acts=None, facing="right": c(i, "king", x, facing, {"held": "none", "color": "cream"}, acts, scale=0.9)


# --- scene plan (Bhagavatam 10.9-10.10): Nanda's courtyard in Gokul at dawn (churning), the store room inside, the
#     yard by day (the chase and the binding to the ukhal), the twin arjuna trees, Gokul at night with lamps ---
ANGAN = f.place("angan", "नंद भवन का आँगन, गोकुल (भोर)", sky="bhor", granth="SB 10.9.1-6", set=[{"piece": "vraj_gokul", "time": "day"}])
BHITAR = f.place("bhitar", "नंद भवन के भीतर, माखन का कक्ष", sky="court", granth="SB 10.9.6-8", set=[{"piece": "rajmahal_inner", "simple": True, "time": "day"}])
DIN = f.place("din", "गोकुल का आँगन, ऊखल", sky="naya_din", granth="SB 10.9.9-21", set=[{"piece": "vraj_gokul", "time": "day"}])
ARJUN = f.place("arjun", "आँगन के पास दो अर्जुन वृक्ष", sky="subah", granth="SB 10.10.23-27",
                set=[{"piece": "tree", "x": 0.44}, {"piece": "tree", "x": 0.62}, {"piece": "hut", "x": 0.88}, {"piece": "hills"}])
RAAT = f.place("raat", "गोकुल, दीपों की रात", sky="chandni", granth="SB 10.9.21", set=[{"piece": "vraj_gokul", "time": "night"}])

f.thumb("दामोदर लीला")
f.shot(1, place=ANGAN, title={"hindi": "दामोदर लीला"}, cast=[KAN(0.6, [{"t": 1.0, "do": "raise_arm"}], "right")], camera=cam(0.55, 0.5, 0.04))
f.shot(2, place=ANGAN, cast=[YASH(0.27, [{"t": 0.4, "do": "pound"}, {"t": 2.0, "do": "pound"}], opts={"pose": "sit"})], transition="dissolve", title={"hindi": "गोकुल"}, camera=cam(0.4))
f.shot(3, place=ANGAN, cast=[YASH(0.27, None, opts={"pose": "sit"}), KAN(0.74, [{"t": 0.3, "do": "walk", "to": 0.42, "dur": 1.6}, {"t": 2.2, "do": "kneel", "dur": 1}])], camera=cam(0.4))
f.shot(4, place=ANGAN, add=[{"piece": "smoke"}], cast=[YASH(0.4, [{"t": 0.4, "do": "startle"}, {"t": 1.2, "do": "walk", "to": 1.15, "dur": 1.6}]), KAN(0.22, None, "right")],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(5, place=BHITAR, cast=[KAN(0.45, [{"t": 0.4, "do": "mood", "to": "angry"}, {"t": 1.4, "do": "throw"}])], transition="glide", sfx=[{"t": 1.8, "kind": "thud"}], camera=cam(0.45, 0.55, 0.06))
f.shot(6, place=BHITAR, cast=[KAN(0.3, [{"t": 0.4, "do": "give", "with": "m1", "item": "butter"}, {"t": 2.2, "do": "mood", "to": "laugh"}], "right"), MONKEY("m1", 0.56, [{"t": 1.0, "do": "raise_arm"}]),
       MONKEY("m2", 0.74, [{"t": 1.6, "do": "bow"}])], camera=cam(0.45))
f.shot(7, place=DIN, cast=[YASH(0.9, [{"t": 0.3, "do": "walk", "to": 0.6, "dur": 2}], "left", opts={"held": "staff"}), KAN(0.35, [{"t": 0.6, "do": "startle"}, {"t": 1.2, "do": "walk", "to": -0.2, "dur": 1.6}])],
       transition="glide", camera=cam(0.45))
f.shot(8, place=DIN, cast=[KAN(0.27, [{"t": 0.4, "do": "turn"}]), YASH(0.6, [{"t": 0.2, "do": "walk", "to": 0.42, "dur": 1.2}, {"t": 1.8, "do": "offer"}], "left")],
       camera=cam(0.4, 0.5, 0.06))
f.shot(9, place=DIN, cast=[KAN(0.27, [{"t": 1.6, "do": "nod"}], "right"), YASH(0.74, [{"t": 0.4, "do": "point", "dur": 1.2}, {"t": 2.0, "do": "kneel", "dur": 1}], "left")], camera=cam(0.5))
f.shot(10, place=DIN, cast=[KAN(0.27, [{"t": 0.4, "do": "mood", "to": "smile"}], "right"), YASH(0.74, [{"t": 0.4, "do": "offer"}, {"t": 2.0, "do": "startle"}], "left")], camera=cam(0.5, 0.55, 0.05))
f.shot(11, place=DIN, cast=[KAN(0.27, [{"t": 1.8, "do": "raise_arm"}], "right"), YASH(0.74, [{"t": 0.4, "do": "offer"}, {"t": 1.6, "do": "startle"}], "left")], camera=cam(0.55))
f.shot(12, place=DIN, cast=[YASH(0.74, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 2.0, "do": "close_eyes", "dur": 1}], "left"), KAN(0.27, None, "right")], transition="dissolve", camera=cam(0.6, 0.55, 0.05))
f.shot(13, place=DIN, add=[{"piece": "flowers", "count": 20}], cast=[KAN(0.27, [{"t": 0.4, "do": "turn"}, {"t": 1.4, "do": "bless"}], "right"), YASH(0.74, [{"t": 2.6, "do": "raise_arm"}], "left")],
       transition="slit", sfx=[{"t": 1.4, "kind": "bell"}], camera=cam(0.45, 0.45, 0.06), thumb=True)
f.shot(14, place=DIN, add=[{"piece": "flowers", "count": 24}], cast=[KAN(0.5, [{"t": 0.4, "do": "raise_arm"}], "right")], camera=cam(0.5, 0.5, 0.05, "rise"))
f.shot(15, place=ARJUN, cast=[KAN(0.2, [{"t": 0.3, "do": "walk", "to": 0.53, "dur": 2.6}], "right")], transition="glide", camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(16, place=ARJUN, sky="storm", add=[{"piece": "lightning"}, {"piece": "dust"}], cast=[DEVA("nala", 0.42, [{"t": 0.6, "do": "enter_rise"}]), DEVA("mani", 0.62, [{"t": 0.9, "do": "enter_rise"}], "left"),
       KAN(0.18, None, "right")], sfx=[{"t": 0.3, "kind": "thunder"}], camera=cam(0.5))
f.shot(17, place=ARJUN, add=[{"piece": "clouds", "count": 3}], cast=[DEVA("nala", 0.42, [{"t": 0.4, "do": "pranam"}]), DEVA("mani", 0.62, [{"t": 1.2, "do": "bow"}], "left")], transition="dissolve", camera=cam(0.5))
f.shot(18, place=ARJUN, cast=[KAN(0.25, [{"t": 1.6, "do": "bless"}], "right"), DEVA("nala", 0.55, [{"t": 0.4, "do": "pranam"}], "left"),
       DEVA("mani", 0.72, [{"t": 2.2, "do": "exit_fade"}], "left")], camera=cam(0.5))
f.shot(19, place=RAAT, cast=[c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, [{"t": 0.3, "do": "enter_fade"}])], transition="glide", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.42))
f.shot(20, place=RAAT, cast=[c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}, [{"t": 0.6, "do": "bless"}]), YASH(0.78, [{"t": 1.0, "do": "pranam"}, {"t": 4.4, "do": "bow"}], "left")], camera=cam(0.5, 0.45, 0.04))
f.shot(21, place=RAAT, add=[{"piece": "flowers", "count": 24}],
       cast=[c("kanha_d", "krishna", 0.5, "right", {"pose": "darshan"}), YASH(0.78, [{"t": 0.4, "do": "bow"}], "left")], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Damodar Leela")
