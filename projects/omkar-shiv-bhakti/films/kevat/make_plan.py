import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
KE = lambda x=0.74, acts=None, facing="left", opts=None, **kw: c("kevat", "villager", x, facing, {"held": "staff", **(opts or {})}, acts, **kw)
RAM = lambda x=0.27, acts=None, facing="right", opts=None, **kw: c("ram", "ram_exile", x, facing, opts, acts, **kw)
SITA = lambda x=0.45, acts=None, facing="right", opts=None, **kw: c("sita", "sita", x, facing, opts, acts, **kw)
LAK = lambda x=0.14, acts=None, facing="right", **kw: c("lakshman", "lakshman_exile", x, facing, None, acts, **kw)

# --- scene plan (Manas, Ayodhya Kand, doha 100-102): the Ganga bank, the kevat's boat, the stream, the far bank ---
GHAT = f.place("ghat", "सुरसरि तीर: गंगा तट, सुबह", sky="subah", granth="Manas Ayodhya 100",
               set=[{"piece": "ganga_ghat", "time": "day"}])
NAV = f.place("nav", "केवट की नाव, गंगा किनारा", sky="dawn", granth="Manas Ayodhya 100-101",
              set=[{"piece": "river"}, {"piece": "reeds", "x": 0.95}, {"piece": "boat", "x": 0.86}, {"piece": "banyan", "x": 0.1}])
DHARA = f.place("dhara", "गंगा की धारा, नाव में पार", sky="naya_din", granth="Manas Ayodhya doha 101",
                set=[{"piece": "river"}, {"piece": "boat", "x": 0.5}, {"piece": "birds", "count": 3}])
PAAR = f.place("paar", "गंगा के उस पार का तट", sky="maidan", granth="Manas Ayodhya 102",
               set=[{"piece": "river"}, {"piece": "boat", "x": 0.12}, {"piece": "banyan", "x": 0.9}, {"piece": "reeds", "x": 0.2}])
SANJH = f.place("sanjh", "गंगा घाट, संध्या दीप", sky="sanjh", set=[{"piece": "ganga_ghat", "time": "dusk"}])

f.thumb("केवट प्रसंग")
f.shot(1, place=NAV, title={"hindi": "केवट"}, cast=[KE(0.5, [{"t": 1.2, "do": "raise_arm"}], "left")], camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=GHAT, cast=[RAM(-0.1, [{"t": 0.2, "do": "walk", "to": 0.46, "dur": 2.6}]), SITA(-0.25, [{"t": 0.5, "do": "walk", "to": 0.3, "dur": 2.6}]),
       LAK(-0.4, [{"t": 0.8, "do": "walk", "to": 0.14, "dur": 2.6}])], transition="glide", title={"hindi": "गंगा तट"}, camera=cam(0.4))
f.shot(3, place=NAV, cast=[RAM(0.3, [{"t": 0.3, "do": "point", "dur": 1.4}]), KE(0.66, [{"t": 2.0, "do": "turn"}, {"t": 2.8, "do": "raise_arm"}])], camera=cam(0.5))
f.shot(4, place=GHAT, cast=[RAM(0.27), KE(0.74, [{"t": 0.3, "do": "speak", "dur": 2.4}, {"t": 2.8, "do": "nod"}])], camera=cam(0.7))
f.shot(5, place=GHAT, cast=[RAM(0.27), KE(0.74, [{"t": 0.4, "do": "point", "dur": 1.4}, {"t": 2.2, "do": "speak", "dur": 2}])], camera=cam(0.5, 0.55, 0.05))
f.shot(6, place=NAV, cast=[KE(0.6, [{"t": 0.3, "do": "point", "dur": 1.4}, {"t": 2.2, "do": "startle"}], "right")], camera=cam(0.7))
f.shot(7, place=GHAT, cast=[RAM(0.27), KE(0.74, [{"t": 0.6, "do": "kneel", "dur": 1}, {"t": 2.0, "do": "pranam"}])], camera=cam(0.5))
f.shot(8, place=GHAT, cast=[LAK(0.14), RAM(0.34, [{"t": 0.6, "do": "mood", "to": "smile"}, {"t": 2.2, "do": "turn"}]), SITA(0.54, facing="left")],
       transition="dissolve", camera=cam(0.34))
f.shot(9, place=GHAT, cast=[RAM(0.27, [{"t": 0.3, "do": "speak", "dur": 1.6}, {"t": 2.0, "do": "bless"}], opts={"mood": "smile"}), KE(0.74)], camera=cam(0.4))
f.shot(10, place=NAV, cast=[KE(0.9, [{"t": 0.3, "do": "walk", "to": 0.6, "dur": 2}, {"t": 2.6, "do": "bow"}])], camera=cam(0.6))
f.shot(11, place=NAV, add=[{"piece": "flowers", "count": 12}], cast=[RAM(0.36, opts={"pose": "sit"}), KE(0.6, [{"t": 0.5, "do": "kneel", "dur": 1}, {"t": 2.0, "do": "bow"}], opts={"mood": "smile"})],
       transition="slit", camera=cam(0.5), thumb=True)
f.shot(12, place=NAV, add=[{"piece": "flowers", "count": 40}, {"piece": "clouds", "count": 3}],
       cast=[RAM(0.36, opts={"pose": "sit"}), KE(0.6, [{"t": 0.6, "do": "pranam"}], opts={"mood": "smile"})], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(13, place=DHARA, cast=[RAM(0.36, [{"t": 0.2, "do": "boat"}]), SITA(0.46, [{"t": 0.2, "do": "boat"}]), KE(0.62, [{"t": 0.2, "do": "boat"}], "left")], transition="glide",
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(14, place=PAAR, cast=[RAM(0.4), SITA(0.58, [{"t": 0.6, "do": "offer"}], opts={"held": "ring"})], transition="glide", camera=cam(0.5, 0.5, 0.05))
f.shot(15, place=PAAR, cast=[RAM(0.34, [{"t": 0.4, "do": "offer"}]), SITA(0.5, opts={"held": "ring"}), KE(0.74)], camera=cam(0.55))
f.shot(16, place=PAAR, add=[{"piece": "flowers", "count": 12}], cast=[RAM(0.4), KE(0.64, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 1.8, "do": "pranam"}])], camera=cam(0.5))
f.shot(17, place=PAAR, cast=[RAM(0.4), KE(0.64, [{"t": 0.3, "do": "speak", "dur": 2}, {"t": 2.6, "do": "bow"}], opts={"pose": "kneel"})], camera=cam(0.55))
f.shot(18, place=PAAR, add=[{"piece": "flowers", "count": 24}],
       cast=[RAM(0.46, [{"t": 0.6, "do": "bless"}]), KE(0.72, [{"t": 1.4, "do": "pranam"}])], transition="dissolve", sfx=[{"t": 0.6, "kind": "bell"}], camera=cam(0.5))
f.shot(19, place=SANJH, cast=[KE(0.62, [{"t": 2.0, "do": "raise_arm"}, {"t": 5.8, "do": "bow"}], "left")], transition="dissolve", camera=cam(0.55))
f.shot(20, place=SANJH, cast=[LAK(-0.3, [{"t": 0.6, "do": "walk", "to": 0.16, "dur": 2.6}]), RAM(0.05, [{"t": 0.2, "do": "walk", "to": 0.46, "dur": 2.6}]),
                              SITA(-0.12, [{"t": 0.4, "do": "walk", "to": 0.31, "dur": 2.6}])], camera=cam(0.45))
f.shot(21, place=SANJH, cast=[KE(0.5, [{"t": 0.4, "do": "pranam"}], "right")], transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.save("Kevat")
