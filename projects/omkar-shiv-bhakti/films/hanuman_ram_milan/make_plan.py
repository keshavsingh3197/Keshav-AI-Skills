import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
RAM = lambda x=0.3, acts=None, facing="right", **kw: c("ram", "ram_exile", x, facing, None, acts, **kw)
LAK = lambda x=0.15, acts=None, facing="right", **kw: c("lakshman", "lakshman_exile", x, facing, None, acts, **kw)
HAN = lambda x=0.65, acts=None, facing="left", **kw: c("hanuman", "hanuman", x, facing, None, acts, **kw)
VIPRA = lambda x=0.65, acts=None, facing="left", **kw: c("vipra", "sage", x, facing, {"color": "ochre", "beard": "short"}, acts, **kw)
SUG = lambda x=0.75, acts=None, facing="left", **kw: c("sugriva", "vanara", x, facing, {"headwear": "crown", "held": "none"}, acts, **kw)


# --- scene plan (Manas Kishkindha, doha 1-4): Pampa near Rishyamuk, Sugriva on the mountain top, the forest path
#     at the foot of the hill where Hanuman meets the Lord, the climb, the fire-witnessed friendship on the summit ---
PAMPA = f.place("pampa", "ऋष्यमूक के पास, पंपा सरोवर", sky="subah", granth="Manas Kishkindha 1",
                set=[{"piece": "river"}, {"piece": "reeds", "x": 0.06}, {"piece": "mountains", "count": 2}, {"piece": "banyan", "x": 0.9}])
SHIKHAR = f.place("shikhar", "ऋष्यमूक पर्वत का शिखर", sky="maidan", granth="Manas Kishkindha 1",
                  set=[{"piece": "mountains", "count": 3}, {"piece": "clouds", "count": 3}, {"piece": "palm", "x": 0.08}])
VAN = f.place("van", "पर्वत की तलहटी का वन", sky="naya_din", granth="Manas Kishkindha 1-3", set=[{"piece": "forest_deep"}])
VAN_L = f.place("van_l", "वन में मिलन (हृदय से लगाना)", sky="lotus", granth="Manas Kishkindha 3-4", set=[{"piece": "forest_deep"}])
CHADHAI = f.place("chadhai", "पर्वत पर चढ़ाई", sky="naya_din", granth="Manas Kishkindha 4",
                  set=[{"piece": "mountains", "count": 2}, {"piece": "hills"}, {"piece": "birds", "count": 3}])
MAITRI = f.place("maitri", "शिखर पर अग्नि साक्षी मैत्री", sky="sanjh", granth="Manas Kishkindha 4",
                 set=[{"piece": "mountains", "count": 3}, {"piece": "fire", "x": 0.5}, {"piece": "palm", "x": 0.08}])

f.thumb("हनुमान राम मिलन")
f.shot(1, place=VAN_L, title={"hindi": "हनुमान राम मिलन", "x": 0.24}, cast=[HAN(0.6, [{"t": 1.0, "do": "pranam"}], "right")], camera=cam(0.55, 0.5, 0.04))
f.shot(2, place=PAMPA, cast=[RAM(-0.05, [{"t": 0.2, "do": "walk", "to": 0.42, "dur": 2.6}]), LAK(-0.25, [{"t": 0.4, "do": "walk", "to": 0.24, "dur": 2.6}, {"t": 4.6, "do": "raise_arm"}])], transition="glide", title={"hindi": "ऋष्यमूक"}, camera=cam(0.4))
f.shot(3, place=SHIKHAR, cast=[SUG(0.62, [{"t": 0.4, "do": "mood", "to": "fear"}, {"t": 0.6, "do": "startle"}, {"t": 2.0, "do": "point", "dur": 1.2}]),
       HAN(0.36, None, "right")], transition="glide", camera=cam(0.5))
f.shot(4, place=SHIKHAR, cast=[SUG(0.62, [{"t": 0.4, "do": "speak", "dur": 2}]), HAN(0.36, [{"t": 1.8, "do": "bow"}], "right")], camera=cam(0.45))
f.shot(5, place=VAN, cast=[HAN(0.6, [{"t": 0.6, "do": "exit_fade"}]), VIPRA(0.6, [{"t": 1.2, "do": "enter_fade"}, {"t": 2.6, "do": "walk", "to": 0.74, "dur": 1.4}])], transition="glide", sfx=[{"t": 0.8, "kind": "swish"}],
       camera=cam(0.6))
f.shot(6, place=VAN, cast=[LAK(0.14), RAM(0.3), VIPRA(0.74, [{"t": 0.4, "do": "pranam"}, {"t": 2.0, "do": "speak", "dur": 2}])], camera=cam(0.5))
f.shot(7, place=VAN, cast=[RAM(0.3), VIPRA(0.74, [{"t": 0.4, "do": "point", "dur": 1.4}, {"t": 2.2, "do": "bow"}])], camera=cam(0.6, 0.45))
f.shot(8, place=VAN, cast=[LAK(0.14), RAM(0.3, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.0, "do": "bless"}]), VIPRA(0.74)], camera=cam(0.35))
f.shot(9, place=VAN, cast=[RAM(0.3, [{"t": 0.2, "do": "mood", "to": "sad"}, {"t": 0.6, "do": "point", "dur": 1.4}, {"t": 2.6, "do": "nod"}]), VIPRA(0.74, [{"t": 2.0, "do": "startle"}])], camera=cam(0.45))
f.shot(10, place=VAN, cast=[RAM(0.3), VIPRA(0.6, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 1.8, "do": "bow"}])],
       transition="dissolve", camera=cam(0.45, 0.55, 0.05))
f.shot(11, place=VAN, cast=[RAM(0.3), VIPRA(0.6, [{"t": 0.4, "do": "close_eyes", "dur": 1.4}, {"t": 2.4, "do": "raise_arm"}, {"t": 3.8, "do": "pranam"}])],
       camera=cam(0.5, 0.5, 0.05))
f.shot(12, place=VAN, cast=[RAM(0.3, [{"t": 4.0, "do": "nod"}]), VIPRA(0.6, [{"t": 0.4, "do": "speak", "dur": 2.2}, {"t": 1.0, "do": "raise_arm"}, {"t": 3.2, "do": "bow"}])], camera=cam(0.45))
f.shot(13, place=VAN_L, add=[{"piece": "flowers", "count": 30}], cast=[RAM(0.36, [{"t": 2.8, "do": "embrace", "with": "hanuman", "dur": 1.8}]), VIPRA(0.6, [{"t": 0.3, "do": "exit_fade"}]), HAN(0.6, [{"t": 0.9, "do": "enter_fade"}, {"t": 2.0, "do": "bow"}])],
       transition="slit", sfx=[{"t": 0.9, "kind": "conch"}, {"t": 4.0, "kind": "bell"}], camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(14, place=VAN_L, cast=[LAK(0.14), RAM(0.34, [{"t": 0.2, "do": "mood", "to": "smile"}, {"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.0, "do": "bless"}]), HAN(0.66)], camera=cam(0.45))
f.shot(15, place=CHADHAI, cast=[HAN(0.2, [{"t": 0.3, "do": "walk", "to": 0.55, "dur": 2.6}], "right"),
       RAM(0.08, [{"t": 0.3, "do": "walk", "to": 0.37, "dur": 2.6}], scale=0.8), LAK(-0.04, [{"t": 0.3, "do": "walk", "to": 0.22, "dur": 2.6}], scale=0.8)], transition="glide", camera=cam(0.5))
f.shot(16, place=MAITRI, cast=[RAM(0.3, [{"t": 0.4, "do": "bless"}]), SUG(0.72, [{"t": 0.8, "do": "pranam"}, {"t": 2.4, "do": "bow"}]),
       HAN(0.86, None, "left", scale=0.85)], transition="glide", sfx=[{"t": 0.8, "kind": "bell"}], camera=cam(0.5))
f.shot(17, place=MAITRI, cast=[RAM(0.3, [{"t": 0.6, "do": "bless"}]), SUG(0.68, [{"t": 0.3, "do": "mood", "to": "smile"}, {"t": 1.4, "do": "pranam"}, {"t": 4.2, "do": "bow"}]), HAN(0.86)], transition="dissolve",
       camera=cam(0.5))
f.shot(18, place=VAN_L, add=[{"piece": "flowers", "count": 22}],
       cast=[RAM(0.36, [{"t": 0.4, "do": "bless"}]), HAN(0.66, [{"t": 1.0, "do": "kneel", "dur": 1}])], transition="glide", camera=cam(0.5, 0.45, 0.04))
f.shot(19, place=VAN_L, add=[{"piece": "flowers", "count": 26}],
       cast=[RAM(0.36), HAN(0.68, [{"t": 0.4, "do": "pranam"}, {"t": 2.4, "do": "bow"}])],
       camera=cam(0.5, 0.45, 0.04))
f.shot(20, place=VAN_L, add=[{"piece": "flowers", "count": 30}],
       cast=[LAK(0.16), RAM(0.4, [{"t": 0.4, "do": "bless"}]), HAN(0.7, [{"t": 0.8, "do": "raise_arm"}])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Hanuman Ram Milan")
