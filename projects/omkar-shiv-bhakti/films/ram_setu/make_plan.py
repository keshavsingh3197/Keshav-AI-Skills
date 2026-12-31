import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
BOX = [{"piece": "katha_box", "at": 0.5, "name": "राम सेतु"}] if not WIDE else [{"piece": "river"}, {"piece": "sunrise", "x": 0.25, "y": 0.42}, {"piece": "birds", "count": 3}]
SEA = [{"piece": "river"}, {"piece": "foreground", "kind": "shore"}]
RAM = lambda x=0.35, acts=None, facing="right", opts=None, **kw: c("ram", "ram_exile", x, facing, opts, acts, **kw)
LAK = lambda x=0.18, acts=None, facing="right", **kw: c("lakshman", "lakshman_exile", x, facing, None, acts, **kw)
HAN = lambda x=0.7, acts=None, facing="left", **kw: c("hanuman", "hanuman", x, facing, None, acts, **kw)
VAN = lambda i, x, acts=None, facing="left", **kw: c(i, "vanara", x, facing, None, acts, **kw)
SAMUDRA = lambda x=0.68, acts=None: c("samudra", "sage", x, "left", {"color": "teal", "held": "none"}, acts)  # Manas: the ocean comes in a brahmin's form

f.thumb("राम सेतु")
f.shot(1, sky="court" if not WIDE else "dawn", set=BOX, title={"hindi": "राम सेतु"}, cast=[VAN("v1", 0.55, [{"t": 0.8, "do": "throw"}])], camera=cam(0.5, 0.5, 0.04))
f.shot(2, sky="day", set=SEA, cast=[LAK(-0.2, [{"t": 0.4, "do": "walk", "to": 0.16, "dur": 2.4}], "right"), RAM(-0.05, [{"t": 0.2, "do": "walk", "to": 0.32, "dur": 2.4}]),
       HAN(1.1, [{"t": 0.6, "do": "walk", "to": 0.62, "dur": 2.4}]), VAN("v1", 1.3, [{"t": 0.8, "do": "walk", "to": 0.82, "dur": 2.4}])], transition="dissolve", camera=cam(0.5))
f.shot(3, sky="sunset", set=SEA + [{"piece": "lanka", "x": 0.82, "scale": 0.45}], cast=[RAM(0.3, [{"t": 0.6, "do": "point", "dur": 1.6}])], camera=cam(0.6, 0.5, 0.05, "pan_right"))
f.shot(4, sky="dusk", set=SEA + [{"piece": "lamp", "x": 0.15}], cast=[RAM(0.45, [{"t": 0.4, "do": "pranam"}, {"t": 2.0, "do": "kneel", "dur": 1}])], camera=cam(0.5))
f.shot(5, sky="storm", set=SEA + [{"piece": "lightning"}], cast=[RAM(0.4, [{"t": 0.4, "do": "draw_bow"}], opts={"held": "bow"})], sfx=[{"t": 0.4, "kind": "thunder"}], camera=cam(0.45, 0.5, 0.06))
f.shot(6, sky="sea", set=SEA, cast=[RAM(0.3), SAMUDRA(0.68) | {"actions": [{"t": 0.4, "do": "enter_rise"}, {"t": 2.0, "do": "kneel", "dur": 1}, {"t": 3.4, "do": "bow"}]}], transition="slit", sfx=[{"t": 0.4, "kind": "swish"}],
       camera=cam(0.55, 0.5, 0.06), thumb=False)
f.shot(7, sky="sea", set=SEA, cast=[RAM(0.3), SAMUDRA(0.68) | {"actions": [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.0, "do": "point", "dur": 1.4}]}], camera=cam(0.55))
f.shot(8, sky="day", set=SEA, cast=[VAN("nal", 0.4, [{"t": 0.4, "do": "raise_arm"}], "right"), VAN("nil", 0.6, [{"t": 1.2, "do": "bow"}])], camera=cam(0.5))
f.shot(9, sky="day", set=SEA + [{"piece": "trees"}], cast=[VAN("v1", 0.2, [{"t": 0.3, "do": "walk", "to": 0.5, "dur": 2}], "right"), VAN("v2", 0.05, [{"t": 0.6, "do": "walk", "to": 0.35, "dur": 2}], "right"),
       HAN(0.8, [{"t": 0.6, "do": "raise_arm"}])], camera=cam(0.45))
f.shot(10, sky="day", set=SEA + [{"piece": "setu", "y": 0.78}], cast=[VAN("nal", 0.3, [{"t": 0.4, "do": "throw"}], "right"), VAN("nil", 0.45, [{"t": 1.6, "do": "throw"}], "right")],
       sfx=[{"t": 0.9, "kind": "swish"}, {"t": 2.1, "kind": "swish"}], camera=cam(0.55))
f.shot(11, sky="day", set=SEA + [{"piece": "setu", "y": 0.78}, {"piece": "flowers", "count": 10}], cast=[VAN("v1", 0.25, [{"t": 0.4, "do": "throw"}], "right"), HAN(0.6, [{"t": 1.4, "do": "raise_arm"}], "right")],
       camera=cam(0.6, 0.55, 0.05, "pan_right"))
f.shot(12, sky="sunset", set=SEA + [{"piece": "shivling", "x": 0.5, "scale": 1.0}, {"piece": "lamp", "x": 0.64}, {"piece": "flowers", "count": 12}],
       cast=[RAM(0.28, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 2.0, "do": "pranam"}]), c("shiva", "shiva", 0.8, "left", {"pose": "darshan"}, [{"t": 2.6, "do": "enter_fade"}], scale=0.8)],
       transition="dissolve", sfx=[{"t": 2.0, "kind": "bell"}], camera=cam(0.5))
f.shot(13, sky="sunset", set=SEA + [{"piece": "shivling", "x": 0.5, "scale": 1.0, "glow": True}, {"piece": "lamp", "x": 0.64}], cast=[RAM(0.28, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.2, "do": "bless"}]), c("shiva", "shiva", 0.8, "left", {"pose": "darshan"}, None, scale=0.8)],
       camera=cam(0.55, 0.45))
f.shot(14, sky="dawn", set=[{"piece": "river"}, {"piece": "setu", "y": 0.72}, {"piece": "sunrise", "x": 0.8, "y": 0.4}], cast=[VAN("v1", 0.3, [{"t": 0.4, "do": "raise_arm"}], "right", y=0.72)],
       camera=cam(0.5, 0.5, 0.04, "pan_right"))
f.shot(15, sky="dawn", set=[{"piece": "river"}, {"piece": "setu", "y": 0.72}, {"piece": "flowers", "count": 40}, {"piece": "clouds", "count": 3}],
       cast=[RAM(0.5, [{"t": 0.6, "do": "bless"}], y=0.72),
             c("brahma", "brahma", 0.24, "right", None, [{"t": 0.4, "do": "enter_fade"}, {"t": 2.2, "do": "bless"}], y=0.32, scale=0.45, layer=1),
             c("indra", "indra", 0.8, "left", None, [{"t": 0.8, "do": "enter_fade"}, {"t": 2.8, "do": "raise_arm"}], y=0.32, scale=0.45, layer=1),
             c("gandharva", "king", 0.52, "right", {"color": "white", "headwear": "crown", "held": "none"}, [{"t": 1.2, "do": "enter_fade"}, {"t": 3.2, "do": "pranam"}], y=0.24, scale=0.34, layer=1)],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(16, sky="dawn", set=[{"piece": "river"}, {"piece": "setu", "y": 0.72}, {"piece": "sunrise", "x": 0.85, "y": 0.4}],
       cast=[RAM(-0.1, [{"t": 0.2, "do": "walk", "to": 0.45, "dur": 3}], y=0.72), LAK(-0.3, [{"t": 0.4, "do": "walk", "to": 0.28, "dur": 3}], y=0.72),
             HAN(-0.5, [{"t": 0.6, "do": "walk", "to": 0.1, "dur": 3}], "right", y=0.72)], camera=cam(0.45))
f.shot(17, sky="sunrise", set=[{"piece": "river"}, {"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 20}],
       cast=[RAM(0.5, [{"t": 0.4, "do": "bless"}], "right"), HAN(0.75, [{"t": 1.2, "do": "pranam"}])], transition="dissolve", camera=cam(0.5))
f.shot(18, sky="sunrise", set=[{"piece": "river"}, {"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 24}],
       cast=[RAM(0.5, [{"t": 4.0, "do": "bless"}], "right"), HAN(0.75, [{"t": 0.4, "do": "bow"}])], camera=cam(0.5, 0.45, 0.04))
f.shot(19, sky="sunrise", set=[{"piece": "river"}, {"piece": "sunrise", "x": 0.5, "y": 0.4}, {"piece": "flowers", "count": 28}],
       cast=[LAK(0.25), RAM(0.5, [{"t": 0.4, "do": "bless"}], "right"), HAN(0.75, [{"t": 0.8, "do": "pranam"}])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Ram Setu")
