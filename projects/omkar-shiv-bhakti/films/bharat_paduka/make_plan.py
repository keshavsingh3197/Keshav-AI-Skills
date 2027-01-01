import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
RAM = lambda x=0.62, acts=None, facing="left", **kw: c("ram", "ram_exile", x, facing, None, acts, **kw)
LAK = lambda x=0.8, acts=None, facing="left", **kw: c("lakshman", "lakshman_exile", x, facing, None, acts, **kw)
SITA = lambda x=0.74, acts=None, facing="left", **kw: c("sita", "sita", x, facing, None, acts, **kw)
BHARAT = lambda x=0.35, acts=None, facing="right", **kw: c("bharat", "man", x, facing, {"costume": "dhoti", "color": "ochre", "beard": "none", "headwear": "crown", "skin": "fair", "held": "none"}, acts, **kw)
BHARAT_T = lambda x=0.4, acts=None, facing="right", **kw: c("bharat_t", "man", x, facing, {"costume": "dhoti", "color": "ochre", "beard": "none", "headwear": "jata", "skin": "fair", "held": "none"}, acts, **kw)
VASI = lambda x=0.15, acts=None: c("vasishtha", "sage", x, "right", None, acts)


# --- scene plan (Manas Ayodhya, doha 155-326): Ayodhya's gate the night Ram leaves, the empty palace (Kaikeyi's chamber),
#     the raj sabha, the forest road, Chitrakoot by the Mandakini (day, then dusk), the throne, Nandigram ---
GATE_N = f.place("gate_n", "अयोध्या का राजद्वार, वनगमन की रात", sky="chandni", granth="Manas Ayodhya 155",
                 set=[{"piece": "palace_gate", "time": "moon", "name": "अयोध्या"}])
GATE_D = f.place("gate_d", "सूनी अयोध्या: कैकेयी का भवन", sky="court", granth="Manas Ayodhya 157-160",
                 set=[{"piece": "rajmahal_inner", "time": "dusk"}])
SABHA = f.place("sabha", "अयोध्या की राजसभा", sky="court", granth="Manas Ayodhya 177-185", set=[{"piece": "ram_court", "name": "अयोध्या"}])
MARG = f.place("marg", "चित्रकूट का वन मार्ग", sky="subah", granth="Manas Ayodhya 186-235", set=[{"piece": "forest_deep"}])
CHITRA = f.place("chitra", "चित्रकूट, मंदाकिनी तट की पर्णकुटी", sky="naya_din", granth="Manas Ayodhya 239-241",
                 set=[{"piece": "river"}, {"piece": "parnakuti", "x": 0.9}, {"piece": "banyan", "x": 0.08}, {"piece": "mountain", "x": 0.6}])
CHITRA_S = f.place("chitra_s", "चित्रकूट, संध्या की सभा", sky="sanjh", granth="Manas Ayodhya 300-316",
                   set=[{"piece": "river"}, {"piece": "parnakuti", "x": 0.9}, {"piece": "banyan", "x": 0.08}, {"piece": "mountain", "x": 0.6}, {"piece": "lamp", "x": 0.2}])
SINGH = f.place("singh", "अयोध्या का सिंहासन, पादुका", sky="court", granth="Manas Ayodhya 323-324", set=[{"piece": "ram_court", "name": "पादुका राज्य"}])
NANDI = f.place("nandi", "नंदीग्राम की कुटिया", sky="dusk", granth="Manas Ayodhya 324-325",
                set=[{"piece": "hut", "x": 0.74}, {"piece": "banyan", "x": 0.1}, {"piece": "lamp", "x": 0.55}])
NANDI_N = f.place("nandi_n", "नंदीग्राम, भूमि पर शयन", sky="night", granth="Manas Ayodhya 324",
                  set=[{"piece": "hut", "x": 0.74}, {"piece": "banyan", "x": 0.1}, {"piece": "lamp", "x": 0.5}, {"piece": "stars"}])
NANDI_B = f.place("nandi_b", "नंदीग्राम, नित्य पादुका पूजन", sky="dawn", granth="Manas Ayodhya 325",
                  set=[{"piece": "hut", "x": 0.74}, {"piece": "banyan", "x": 0.1}, {"piece": "lamp", "x": 0.6}, {"piece": "sunrise", "x": 0.4, "y": 0.42}])

f.thumb("भरत की पादुका")
f.shot(1, place=SINGH, title={"hindi": "भरत"}, cast=[BHARAT_T(0.3, [{"t": 1.0, "do": "pranam"}])], camera=cam(0.45, 0.5, 0.04))
f.shot(2, place=GATE_N, cast=[RAM(0.5, [{"t": 0.3, "do": "walk", "to": -0.15, "dur": 2.6}]),
       c("dasharath", "king", 0.79, "left", {"color": "cream"}, [{"t": 1.6, "do": "raise_arm"}, {"t": 3.2, "do": "kneel", "dur": 1}])], transition="glide", camera=cam(0.6))
f.shot(3, place=GATE_D, cast=[BHARAT(-0.1, [{"t": 0.2, "do": "walk", "to": 0.27, "dur": 2.2}, {"t": 2.8, "do": "startle"}])], transition="glide", camera=cam(0.4))
f.shot(4, place=SABHA, cast=[BHARAT(0.3, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.0, "do": "turn"}]), VASI(0.8) | {"facing": "left"}], transition="glide", camera=cam(0.45))
f.shot(5, place=SABHA, cast=[BHARAT(0.3, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.2, "do": "point", "dur": 1.4}]), VASI(0.8) | {"facing": "left"}], camera=cam(0.4, 0.45, 0.05))
f.shot(6, place=MARG, cast=[VASI(-0.2) | {"actions": [{"t": 0.4, "do": "walk", "to": 0.3, "dur": 2.6}]},
       BHARAT(0.0, [{"t": 0.2, "do": "walk", "to": 0.52, "dur": 2.6}]), c("maa", "queen", -0.4, "right", {"color": "cream"}, [{"t": 0.6, "do": "walk", "to": 0.13, "dur": 2.6}])],
       transition="glide", camera=cam(0.4, 0.5, 0.03, "pan_right"))
f.shot(7, place=CHITRA, cast=[RAM(0.62, [{"t": 0.6, "do": "startle"}]), BHARAT(0.2, [{"t": 0.2, "do": "walk", "to": 0.42, "dur": 1.4}, {"t": 1.8, "do": "kneel", "dur": 1}, {"t": 3.0, "do": "bow"}])],
       transition="glide", title={"hindi": "चित्रकूट"}, camera=cam(0.5))
f.shot(8, place=CHITRA, add=[{"piece": "flowers", "count": 24}], cast=[RAM(0.56, [{"t": 0.4, "do": "walk", "to": 0.5, "dur": 0.8}, {"t": 1.4, "do": "embrace", "with": "bharat", "dur": 1.8}]), BHARAT(0.38, [{"t": 1.0, "do": "stand"}])],
       transition="slit", sfx=[{"t": 1.4, "kind": "bell"}], camera=cam(0.45, 0.45, 0.06), thumb=True)
f.shot(9, place=CHITRA, cast=[BHARAT(0.36, [{"t": 0.4, "do": "pranam"}, {"t": 2.0, "do": "speak", "dur": 2}]), RAM(0.58), SITA(0.72), LAK(0.86)], camera=cam(0.5))
f.shot(10, place=CHITRA_S, cast=[BHARAT(0.38), RAM(0.62, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.0, "do": "raise_arm"}])], transition="dissolve", camera=cam(0.6))
f.shot(11, place=CHITRA_S, cast=[BHARAT(0.38, [{"t": 1.6, "do": "bow"}]), RAM(0.62, [{"t": 0.4, "do": "nod"}, {"t": 0.8, "do": "bless"}])], camera=cam(0.55, 0.45))
f.shot(12, place=CHITRA_S, cast=[BHARAT(0.4, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 1.8, "do": "pranam"}]), RAM(0.62)], camera=cam(0.5, 0.55, 0.05))
f.shot(13, place=CHITRA_S, add=[{"piece": "flowers", "count": 18}], cast=[RAM(0.6, [{"t": 0.4, "do": "offer"}]), BHARAT(0.4, [{"t": 1.6, "do": "raise_arm"}])], sfx=[{"t": 0.6, "kind": "bell"}],
       camera=cam(0.5, 0.5, 0.06))
f.shot(14, place=CHITRA_S, cast=[BHARAT(0.42, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.0, "do": "bow"}]), RAM(0.64, [{"t": 2.8, "do": "bless"}])], camera=cam(0.45))
f.shot(15, place=SINGH, add=[{"piece": "flowers", "count": 20}], cast=[BHARAT_T(0.3, [{"t": 0.4, "do": "offer"}, {"t": 2.2, "do": "kneel", "dur": 1}])], transition="glide",
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.05))
f.shot(16, place=NANDI, cast=[BHARAT_T(0.4, [{"t": 0.4, "do": "walk", "to": 0.56, "dur": 2}, {"t": 2.6, "do": "pranam"}])], transition="glide", title={"hindi": "नंदीग्राम"},
       camera=cam(0.55))
f.shot(17, place=NANDI_N, cast=[BHARAT_T(0.35, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 2.0, "do": "close_eyes", "dur": 1}])], transition="dissolve",
       camera=cam(0.45, 0.55, 0.05))
f.shot(18, place=SINGH, cast=[BHARAT_T(0.3, [{"t": 0.4, "do": "pranam"}, {"t": 2.2, "do": "bless"}])], transition="glide", camera=cam(0.5))
f.shot(19, place=NANDI_B, add=[{"piece": "flowers", "count": 22}],
       cast=[BHARAT_T(0.4, [{"t": 0.4, "do": "pranam"}, {"t": 2.4, "do": "bow"}])], transition="glide", camera=cam(0.5, 0.5, 0.04))
f.shot(20, place=SINGH, add=[{"piece": "flowers", "count": 26}],
       cast=[BHARAT_T(0.3, [{"t": 1.0, "do": "pranam"}, {"t": 4.2, "do": "bow"}])], transition="glide", camera=cam(0.5))
f.shot(21, place=CHITRA, add=[{"piece": "flowers", "count": 30}],
       cast=[LAK(0.18, None, "right"), RAM(0.4, [{"t": 0.4, "do": "bless"}], "right"), SITA(0.56, None, "left"), BHARAT_T(0.78, [{"t": 0.8, "do": "pranam"}], "left")],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Bharat Paduka")
