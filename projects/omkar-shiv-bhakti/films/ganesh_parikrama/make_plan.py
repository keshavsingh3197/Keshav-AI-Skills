import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
GAN = lambda x=0.4, acts=None, facing="right", **kw: c("ganesha", "ganesha", x, facing, None, acts, **kw)
MOUSE = lambda x=0.28, acts=None, facing="right": c("mushak", "mouse", x, facing, None, acts, scale=0.8)
KART = lambda x=0.7, acts=None, facing="left", **kw: c("kartikeya", "child", x, facing, {"costume": "dhoti", "color": "oxblood", "headwear": "crown", "held": "spear", "beard": "none"}, acts, **kw)
SHIVA = lambda x=0.4, acts=None, facing="right", pose=None, **kw: c("shiva", "shiva", x, facing, {"pose": pose} if pose else None, acts, **kw)
PAR = lambda x=0.6, acts=None, facing="left", pose=None, **kw: c("parvati", "parvati", x, facing, {"pose": pose} if pose else None, acts, **kw)
SEATED = lambda: [SHIVA(0.54, None, "left", "meditate", scale=0.8), PAR(0.76, None, "left", "sitg", scale=0.8)]


# --- scene plan (Shiv Purana, Rudra Samhita, Kumara Khanda 19-20): Kailash by day, the earth Kartikeya sets out
#     round, the seat under the vata on Kailash at dawn where Ganesh worships his parents, the wedding mandap ---
KAIL = f.place("kail", "कैलाश", sky="kailash", granth="Kumara Khanda 19.10-20", set=[{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3}])
ASAN = f.place("asan", "कैलाश पर वट के नीचे आसन, पूजा", sky="dawn", granth="Kumara Khanda 19.24-28",
               set=[{"piece": "kailash", "y": 0.24}, {"piece": "banyan", "x": 0.88}, {"piece": "lamp", "x": 0.82}])
PRITHVI = f.place("prithvi", "पृथ्वी: नदी, वन और सागर", sky="naya_din", granth="Kumara Khanda 19.20-22",
                  set=[{"piece": "sea"}, {"piece": "hills"}, {"piece": "palm", "x": 0.85}, {"piece": "birds", "count": 3}])
MANDAP = f.place("mandap", "विवाह मंडप", sky="court", granth="Kumara Khanda 20.1-3", set=[{"piece": "yajna_shala"}])

f.thumb("गणेश परिक्रमा")
f.shot(1, place=ASAN, title={"hindi": "गणेश परिक्रमा"}, cast=[GAN(0.5, [{"t": 1.0, "do": "pranam"}])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=KAIL, add=[{"piece": "flowers", "count": 10}], cast=[GAN(0.32, [{"t": 0.6, "do": "raise_arm"}]), KART(0.68, [{"t": 1.6, "do": "raise_arm"}])], transition="glide", camera=cam(0.5))
f.shot(3, place=KAIL, cast=[GAN(0.32, [{"t": 0.3, "do": "speak", "dur": 1.6}, {"t": 1.8, "do": "point", "dur": 1}]), KART(0.68, [{"t": 1.0, "do": "speak", "dur": 1.6}])], camera=cam(0.5))
f.shot(4, place=KAIL, cast=[SHIVA(0.3, [{"t": 0.4, "do": "point", "dur": 1.6}]), PAR(0.7, [{"t": 1.6, "do": "nod"}])], camera=cam(0.5, 0.45))
f.shot(5, place=KAIL, add=[{"piece": "flowers", "count": 10}], cast=[SHIVA(0.3, [{"t": 0.4, "do": "raise_arm"}]), PAR(0.7, [{"t": 1.0, "do": "bless"}])], camera=cam(0.5))
f.shot(6, place=PRITHVI, cast=[KART(0.3, [{"t": 0.3, "do": "walk", "to": 1.2, "dur": 2.6}], "right")], transition="glide", sfx=[{"t": 0.3, "kind": "swish"}],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(7, place=KAIL, cast=[GAN(0.5, [{"t": 0.4, "do": "turn"}, {"t": 1.4, "do": "close_eyes", "dur": 1}]), MOUSE(0.28)], transition="glide", camera=cam(0.45, 0.5, 0.05))
f.shot(8, place=ASAN, add=[{"piece": "flowers", "count": 14}], cast=SEATED() + [GAN(0.2, scale=0.8, acts= [{"t": 0.4, "do": "pranam"}, {"t": 1.8, "do": "offer"}])],
       transition="dissolve", camera=cam(0.45))
f.shot(9, place=ASAN, add=[{"piece": "flowers", "count": 16}],
       cast=SEATED() + [GAN(0.2, scale=0.8, acts= [{"t": 0.3, "do": "walk", "to": 0.8, "dur": 1.6}, {"t": 2.0, "do": "turn"}, {"t": 2.3, "do": "walk", "to": 0.2, "dur": 1.6}])],
       transition="slit", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.5, 0.05), thumb=True)
f.shot(10, place=ASAN, add=[{"piece": "flowers", "count": 20}], cast=SEATED() + [GAN(0.2, scale=0.8, acts= [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 1.8, "do": "pranam"}])], camera=cam(0.4))
f.shot(11, place=KAIL, cast=[SHIVA(0.5, [{"t": 0.4, "do": "point", "dur": 1.4}], "left", scale=0.85), PAR(0.78, None, "left", scale=0.85), GAN(0.18, None, scale=0.8)], transition="glide", camera=cam(0.45))
f.shot(12, place=KAIL, cast=[GAN(0.26, [{"t": 0.3, "do": "speak", "dur": 2}, {"t": 1.8, "do": "raise_arm"}]), SHIVA(0.72, None, "left", scale=0.95)], camera=cam(0.4, 0.45, 0.05))
f.shot(13, place=ASAN, cast=SEATED() + [GAN(0.2, scale=0.8, acts= [{"t": 0.4, "do": "point", "dur": 1.4}, {"t": 2.2, "do": "pranam"}])], transition="glide", camera=cam(0.5))
f.shot(14, place=PRITHVI, cast=[GAN(0.5, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.0, "do": "bless"}])], transition="glide", camera=cam(0.5, 0.45, 0.05, "rise"))
f.shot(15, place=ASAN, add=[{"piece": "flowers", "count": 26}], cast=SEATED() + [GAN(0.18, scale=0.8, acts= [{"t": 0.4, "do": "pranam"}, {"t": 1.4, "do": "bow"}, {"t": 3.0, "do": "pranam"}, {"t": 4.2, "do": "bow"}])],
       transition="glide", sfx=[{"t": 1.4, "kind": "bell"}], camera=cam(0.42, 0.6, 0.06))
f.shot(16, place=ASAN, sky="sunrise", add=[{"piece": "flowers", "count": 36}], cast=[SHIVA(0.52, [{"t": 0.4, "do": "bless"}], "left", scale=0.85), PAR(0.78, [{"t": 0.8, "do": "bless"}], "left", scale=0.85),
       GAN(0.2, scale=0.8, acts= [{"t": 1.6, "do": "pranam"}])], transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.45, 0.45, 0.04, "rise"))
f.shot(17, place=MANDAP,
       cast=[c("siddhi", "queen", 0.2, "right", {"color": "ochre", "held": "none"}, [{"t": 0.6, "do": "pranam"}]), GAN(0.5, [{"t": 1.2, "do": "bless"}]),
             c("buddhi", "queen", 0.8, "left", {"color": "oxblood", "held": "none"}, [{"t": 0.8, "do": "pranam"}])], transition="glide", sfx=[{"t": 0.6, "kind": "bell"}], camera=cam(0.5))
f.shot(18, place=ASAN, sky="sunrise", add=[{"piece": "flowers", "count": 24}], cast=SEATED() + [GAN(0.2, scale=0.8, acts= [{"t": 0.4, "do": "pranam"}, {"t": 2.2, "do": "bow"}])],
       transition="glide", camera=cam(0.45, 0.45, 0.04))
f.shot(19, place=KAIL, add=[{"piece": "flowers", "count": 28}],
       cast=[GAN(0.5, [{"t": 0.4, "do": "bless"}]), MOUSE(0.28)], transition="dissolve", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.45))
f.save("Ganesh Parikrama")
