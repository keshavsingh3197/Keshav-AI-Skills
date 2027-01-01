import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
RAM = lambda x=0.35, acts=None, facing="right", opts=None, **kw: c("ram", "ram_exile", x, facing, opts, acts, **kw)
LAK = lambda x=0.18, acts=None, facing="right", **kw: c("lakshman", "lakshman_exile", x, facing, None, acts, **kw)
HAN = lambda x=0.7, acts=None, facing="left", **kw: c("hanuman", "hanuman", x, facing, None, acts, **kw)
VAN = lambda i, x, acts=None, facing="left", **kw: c(i, "vanara", x, facing, None, acts, **kw)
SAMUDRA = lambda x=0.68, acts=None: c("samudra", "sage", x, "left", {"color": "cream", "held": "none"}, acts)  # Manas: the ocean comes in a brahmin's form


# --- scene plan (Manas Sundar 35-60, Lanka 1-4): the southern shore, Lanka across the water, the shore of prayer
#     before dawn, the storm of the bow, the forest the vanaras strip, the setu rising, Rameshwaram at dusk ---
SHORE = [{"piece": "sea"}, {"piece": "foreground", "kind": "shore"}]
TAT = f.place("tat", "सागर तट (दक्षिण का किनारा)", sky="subah", granth="Manas Sundar 35",
              set=SHORE + [{"piece": "bank"}, {"piece": "palm", "x": 0.9}])
LANKA = f.place("lanka", "सागर के उस पार लंका", sky="sanjh", granth="Manas Sundar 35-37",
                set=SHORE + [{"piece": "lanka", "x": 0.78, "scale": 0.45}])
VINAY = f.place("vinay", "तट पर विनय, तीन दिन", sky="predawn", granth="Manas Sundar 57",
                set=SHORE + [{"piece": "lamp", "x": 0.15}, {"piece": "palm", "x": 0.88}, {"piece": "stars"}])
KRODH = f.place("krodh", "क्षुब्ध सागर", sky="storm", granth="Manas Sundar 57-58", set=SHORE + [{"piece": "lightning"}, {"piece": "clouds", "count": 3, "dark": True}])
SAMUDRA_P = f.place("samudra", "सागर ब्राह्मण रूप में", sky="sea", granth="Manas Sundar 58-60", set=SHORE + [{"piece": "palm", "x": 0.1}])
VANA = f.place("van", "तट का वन, पेड़ और शिलाएँ", sky="subah", granth="Manas Lanka 1", set=[{"piece": "forest_deep"}])
BANDH = f.place("bandh", "सेतु बँधता हुआ", sky="naya_din", granth="Manas Lanka 1-3", set=SHORE + [{"piece": "setu", "y": 0.78}])
RAMESH = f.place("ramesh", "रामेश्वरम: तट पर शिवलिंग", sky="sanjh", granth="Manas Lanka 2",
                 set=SHORE + [{"piece": "shivling", "x": 0.5, "scale": 1.0}, {"piece": "lamp", "x": 0.64}])
SETU = f.place("setu", "सागर पर पूरा सेतु", sky="dawn", granth="Manas Lanka 3-4", set=[{"piece": "sea"}, {"piece": "setu", "y": 0.72}])
PAAR = f.place("paar", "सेतु पार, लंका की ओर", sky="sunrise", granth="Manas Lanka 4",
               set=[{"piece": "sea"}, {"piece": "setu", "y": 0.72}, {"piece": "lanka", "x": 0.82, "scale": 0.4}])

f.thumb("राम सेतु")
f.shot(1, place=BANDH, title={"hindi": "राम सेतु"}, cast=[VAN("v1", 0.55, [{"t": 0.8, "do": "throw"}])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=TAT, cast=[LAK(-0.2, [{"t": 0.4, "do": "walk", "to": 0.16, "dur": 2.4}], "right"), RAM(-0.05, [{"t": 0.2, "do": "walk", "to": 0.36, "dur": 2.4}]),
       HAN(1.1, [{"t": 0.6, "do": "walk", "to": 0.64, "dur": 2.4}]), VAN("v1", 1.3, [{"t": 0.8, "do": "walk", "to": 0.82, "dur": 2.4}], layer=1)], transition="glide", title={"hindi": "सागर तट"}, camera=cam(0.5))
f.shot(3, place=LANKA, cast=[RAM(0.3, [{"t": 0.6, "do": "point", "dur": 1.6}])], transition="dissolve", camera=cam(0.6, 0.5, 0.05, "pan_right"))
f.shot(4, place=VINAY, cast=[RAM(0.45, [{"t": 0.4, "do": "pranam"}, {"t": 2.0, "do": "kneel", "dur": 1}])], transition="dissolve", camera=cam(0.5))
f.shot(5, place=KRODH, cast=[RAM(0.4, [{"t": 0.4, "do": "draw_bow"}], opts={"held": "bow", "mood": "angry"})], sfx=[{"t": 0.4, "kind": "thunder"}], camera=cam(0.45, 0.5, 0.06))
f.shot(6, place=SAMUDRA_P, cast=[RAM(0.3), SAMUDRA(0.68) | {"actions": [{"t": 0.4, "do": "enter_rise"}, {"t": 2.0, "do": "kneel", "dur": 1}, {"t": 3.4, "do": "bow"}]}], transition="slit", sfx=[{"t": 0.4, "kind": "swish"}],
       camera=cam(0.55, 0.5, 0.06))
f.shot(7, place=SAMUDRA_P, cast=[RAM(0.3), SAMUDRA(0.68) | {"actions": [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.0, "do": "point", "dur": 1.4}]}], camera=cam(0.55))
f.shot(8, place=TAT, cast=[VAN("nal", 0.4, [{"t": 0.4, "do": "raise_arm"}], "right"), VAN("nil", 0.62, [{"t": 1.2, "do": "bow"}])], transition="glide", camera=cam(0.5))
f.shot(9, place=VANA, cast=[VAN("v1", 0.2, [{"t": 0.3, "do": "walk", "to": 0.5, "dur": 2}], "right"), VAN("v2", 0.05, [{"t": 0.6, "do": "walk", "to": 0.3, "dur": 2}], "right"),
       HAN(0.76, [{"t": 0.6, "do": "raise_arm"}])], transition="glide", camera=cam(0.45))
f.shot(10, place=BANDH, cast=[VAN("nal", 0.3, [{"t": 0.4, "do": "throw"}], "right"), VAN("nil", 0.48, [{"t": 1.6, "do": "throw"}], "right")],
       transition="glide", sfx=[{"t": 0.9, "kind": "swish"}, {"t": 2.1, "kind": "swish"}], camera=cam(0.55))
f.shot(11, place=BANDH, add=[{"piece": "flowers", "count": 10}], cast=[VAN("v1", 0.25, [{"t": 0.4, "do": "throw"}], "right"), HAN(0.62, [{"t": 1.4, "do": "raise_arm"}], "right")],
       camera=cam(0.6, 0.55, 0.05, "pan_right"))
f.shot(12, place=RAMESH, add=[{"piece": "flowers", "count": 12}],
       cast=[RAM(0.28, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 2.0, "do": "pranam"}]), c("shiva", "shiva", 0.8, "left", {"pose": "darshan"}, [{"t": 2.6, "do": "enter_fade"}], scale=0.8)],
       transition="dissolve", title={"hindi": "रामेश्वरम"}, sfx=[{"t": 2.0, "kind": "bell"}], camera=cam(0.5))
f.shot(13, place=RAMESH, cast=[RAM(0.28, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.2, "do": "bless"}]), c("shiva", "shiva", 0.8, "left", {"pose": "darshan"}, None, scale=0.8)],
       camera=cam(0.55, 0.45))
f.shot(14, place=SETU, add=[{"piece": "sunrise", "x": 0.8, "y": 0.4}], cast=[VAN("v1", 0.3, [{"t": 0.4, "do": "raise_arm"}], "right", y=0.72)],
       transition="dissolve", camera=cam(0.5, 0.5, 0.04, "pan_right"))
f.shot(15, place=SETU, add=[{"piece": "flowers", "count": 40}, {"piece": "clouds", "count": 3}],
       cast=[RAM(0.5, [{"t": 0.6, "do": "bless"}], y=0.72),
             c("brahma", "brahma", 0.24, "right", None, [{"t": 0.4, "do": "enter_fade"}, {"t": 2.2, "do": "bless"}], y=0.32, scale=0.45, layer=1),
             c("indra", "indra", 0.8, "left", None, [{"t": 0.8, "do": "enter_fade"}, {"t": 2.8, "do": "raise_arm"}], y=0.32, scale=0.45, layer=1),
             c("gandharva", "king", 0.52, "right", {"color": "white", "headwear": "crown", "held": "none"}, [{"t": 1.2, "do": "enter_fade"}, {"t": 3.2, "do": "pranam"}], y=0.24, scale=0.34, layer=1)],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(16, place=PAAR,
       cast=[RAM(-0.1, [{"t": 0.2, "do": "walk", "to": 0.58, "dur": 3}], y=0.72), LAK(-0.3, [{"t": 0.4, "do": "walk", "to": 0.38, "dur": 3}], y=0.72),
             HAN(-0.5, [{"t": 0.6, "do": "walk", "to": 0.17, "dur": 3}], "right", y=0.72, scale=0.85)], transition="glide", camera=cam(0.45))
f.shot(17, place=PAAR, add=[{"piece": "flowers", "count": 20}],
       cast=[RAM(0.34, [{"t": 0.4, "do": "bless"}], "right", y=0.72), HAN(0.74, [{"t": 1.2, "do": "pranam"}], y=0.72, scale=0.85)], transition="dissolve", camera=cam(0.5))
f.shot(18, place=PAAR, add=[{"piece": "flowers", "count": 24}],
       cast=[RAM(0.34, [{"t": 4.0, "do": "bless"}], "right", y=0.72), HAN(0.74, [{"t": 0.4, "do": "bow"}], y=0.72, scale=0.85)], camera=cam(0.5, 0.45, 0.04))
f.shot(19, place=PAAR, add=[{"piece": "flowers", "count": 28}],
       cast=[LAK(0.17, y=0.72), RAM(0.43, [{"t": 0.4, "do": "bless"}], "right", y=0.72), HAN(0.77, [{"t": 0.8, "do": "pranam"}], y=0.72, scale=0.85)], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Ram Setu")
