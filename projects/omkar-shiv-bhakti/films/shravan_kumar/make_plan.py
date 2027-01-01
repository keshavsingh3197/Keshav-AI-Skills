import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}

# --- scene plan (Valmiki Ramayana, Ayodhya Kanda 63-64) -------------------------------------------------------------
# Ayodhya palace inner room, the sixth night after Ram left: the old king tells Kausalya (lines 1-2, 18)
MAHAL = f.place("mahal", "अयोध्या का राजमहल, रात", sky="chandni", granth="VR 2.63.3-5",
                set=[{"piece": "rajmahal_inner", "time": "night"}])
# young prince, a sound-shooting archer, in the forest by day (line 3)
YUVA = f.place("yuva_van", "युवा दशरथ, वन में अभ्यास", sky="naya_din", granth="VR 2.63.11",
               set=[{"piece": "forest_deep"}])
# the Sarayu bank in the rains, by night (lines 4, 8-13)
SARAYU = f.place("sarayu", "सरयू तट, वर्षा की रात", sky="night", granth="VR 2.63.14-22, 2.63.38",
                 set=[{"piece": "river"}, {"piece": "reeds"}, {"piece": "banyan", "x": 0.88}, {"piece": "rain"},
                      {"piece": "clouds", "count": 2}])
# the parents' leaf hut in the forest: by day, at dawn, by night (lines 5-7, 14-15, 17, 19-21)
KUTI = f.place("kuti", "वन में वृद्ध माता पिता की कुटिया", sky="day", granth="VR 2.63.34, 2.64.2-6",
               set=[{"piece": "parnakuti", "x": 0.84, "scale": 1.7}, {"piece": "banyan", "x": 0.06, "scale": 0.7}, {"piece": "hills"}])
KUTI_BHOR = f.place("kuti_bhor", "कुटिया, भोर में सेवा", sky="dawn",
                    set=[{"piece": "parnakuti", "x": 0.12, "scale": 1.5}, {"piece": "sunrise", "x": 0.8, "y": 0.4}, {"piece": "hills"},
                         {"piece": "flowers", "count": 14}])
KUTI_RAAT = f.place("kuti_raat", "कुटिया, रात: दशरथ जल लेकर", sky="moonlit", granth="VR 2.64.2-6",
                    set=[{"piece": "parnakuti", "x": 0.86, "scale": 1.7}, {"piece": "hills"}, {"piece": "lamp", "x": 0.68},
                         {"piece": "ground_mist"}])
# the boy goes to heaven in a divine form (line 16)
SWARGA = f.place("swarga", "स्वर्ग", sky="swarga", granth="VR 2.64.48-51", set=[{"piece": "swarga"}])

DAS = lambda x=0.5, acts=None, facing="left", **kw: c("dasharatha", "king", x, facing, {"color": "cream", "held": "none", "beard": "full", "mood": "sad"}, acts, **kw)
KAUS = lambda x=0.75, acts=None, facing="left", **kw: c("kaushalya", "queen", x, facing, {"color": "teal"}, acts, **kw)
YD = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("yuva_dasharatha", "king", x, facing, {"color": "indigo", "held": "dhanush", "beard": "short", **(opts or {})}, acts, **kw)
SHR = lambda x=0.5, acts=None, facing="right", opts=None, **kw: c("shravan", "man", x, facing, {"color": "ochre", "beard": "none", "held": "kalash", **(opts or {})}, acts, **kw)
PITA = lambda x=0.6, acts=None, facing="left", opts=None, **kw: c("pita", "oldman", x, facing, {"pose": "sit", "eyes": "closed", **(opts or {})}, acts, **kw)
MATA = lambda x=0.75, acts=None, facing="left", opts=None, **kw: c("mata", "woman", x, facing, {"color": "cream", "pose": "sit", "eyes": "closed", **(opts or {})}, acts, **kw)
LIE = {"pose": "lie", "held": "none"}

f.thumb("श्रवण कुमार")
f.shot(1, place=MAHAL, title={"hindi": "श्रवण कुमार", "x": 0.24, "y": 0.14},
       cast=[DAS(0.3, [a(0.4, "raise_arm"), a(3.4, "bow")], "right"), KAUS(0.74, [a(1.6, "pranam")])], camera=cam(0.4, 0.5, 0.04))
f.shot(2, place=MAHAL, cast=[DAS(0.3, [a(0.4, "raise_arm"), a(1.6, "speak", dur=2), a(4.2, "offer")], "right"), KAUS(0.74, [a(2.8, "bow")])],
       sfx=[{"t": 0.3, "kind": "sarangi"}], transition="dissolve", camera=cam(0.35))
f.shot(3, place=YUVA, add=[{"piece": "arrow", "x0": 0.42, "y0": 0.6, "x": 0.86, "y": 0.5, "t": 2.05}],
       cast=[YD(0.3, [a(0.4, "draw_bow", dur=1.4), a(2.0, "release"), a(4.0, "raise_arm")])], sfx=[{"t": 2.0, "kind": "swish"}], camera=cam(0.4))
f.shot(4, place=SARAYU, cast=[YD(0.05, [a(0.4, "walk", to=0.36, dur=3), a(3.8, "raise_arm")])], camera=cam(0.4, 0.5, 0.03, "pan_right"))
f.shot(5, place=KUTI, cast=[SHR(0.2, [a(0.4, "walk", to=0.5, dur=2.4), a(3.4, "bow")])], transition="dissolve", camera=cam(0.5))
f.shot(6, place=KUTI, cast=[PITA(0.48), MATA(0.66), SHR(0.27, [a(0.4, "bow"), a(3.0, "offer")])], camera=cam(0.5))
f.shot(7, place=KUTI_BHOR,
       cast=[SHR(0.85, [a(0.4, "walk", to=0.62, dur=1.8), a(2.6, "offer"), a(4.6, "bow")], "left"), PITA(0.3, None, "right"), MATA(0.46, None, "right")],
       sfx=[{"t": 0.3, "kind": "tabla"}], transition="dissolve", camera=cam(0.45, 0.5, 0.03))
f.shot(8, place=SARAYU, cast=[SHR(0.15, [a(0.4, "walk", to=0.55, dur=2.6), a(3.4, "kneel", dur=1)])], camera=cam(0.5))
f.shot(9, place=SARAYU, cast=[SHR(0.7, [a(0.4, "kneel", dur=1)]), YD(0.2, [a(2.4, "startle"), a(3.8, "point", dur=1.2)])], camera=cam(0.4))
f.shot(10, place=SARAYU, add=[{"piece": "arrow", "x0": 0.46, "y0": 0.6, "x": 0.97, "y": 0.62, "t": 1.85, "stick": False}],
       cast=[YD(0.36, [a(0.4, "draw_bow", dur=1.2), a(1.8, "release"), a(4.2, "startle")])],
       sfx=[{"t": 1.8, "kind": "swish"}, {"t": 4.0, "kind": "sarangi"}], camera=cam(0.4, 0.5, 0.05))
f.shot(11, place=SARAYU, add=[{"piece": "ground_mist"}, {"piece": "arrow", "x": 0.68, "y": 0.8, "angle": -30}],
       cast=[YD(0.05, [a(0.4, "walk", to=0.38, dur=2.4), a(3.2, "kneel", dur=1), a(4.6, "bow")]),
             SHR(0.66, None, opts=LIE)], camera=cam(0.55))
f.shot(12, place=SARAYU, add=[{"piece": "ground_mist"}, {"piece": "arrow", "x": 0.68, "y": 0.8, "angle": -30}],
       cast=[YD(0.4, [a(0.4, "bow"), a(2.0, "kneel", dur=1), a(4.4, "offer")]), SHR(0.66, None, opts=LIE)],
       camera=cam(0.55, 0.6, 0.05))
f.shot(13, place=SARAYU, sky="moonlit", add=[{"piece": "ground_mist"}],
       cast=[YD(0.4, [a(0.3, "walk", to=0.48, dur=0.8), a(1.2, "kneel", dur=0.8), a(2.0, "raise_arm"), a(2.9, "lower_arm"), a(4.8, "bow")]),
             SHR(0.66, [a(3.6, "close_eyes", dur=1.0)], opts=LIE)],  # 13: Dasharatha draws out the arrow, then the boy dies
       sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.6, 0.6, 0.06, "push"))
f.shot(14, place=KUTI_RAAT, cast=[YD(0.05, [a(0.4, "walk", to=0.3, dur=2.6), a(4.2, "offer")], opts={"held": "kalash", "mood": "sad"}), PITA(0.52), MATA(0.7)],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(15, place=KUTI_RAAT, cast=[YD(0.3, [a(1.6, "bow")], opts={"held": "kalash", "mood": "sad"}), PITA(0.52, [a(0.4, "startle")]),
                                  MATA(0.7, [a(1.0, "weep", dur=2.4)])],
       camera=cam(0.6))
f.shot(16, place=SWARGA,
       cast=[SHR(0.5, [a(0.4, "enter_fade"), a(1.6, "raise_arm"), a(3.0, "fly", to=0.5, y=0.55, dur=2.2)], opts={"held": "none", "color": "white", "mood": "smile"})],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05, "rise"), thumb=True)
f.shot(17, place=KUTI_RAAT, cast=[PITA(0.52, [a(0.4, "raise_arm"), a(2.4, "point", dur=1.4), a(4.2, "raise_arm")]), MATA(0.7),
       YD(0.28, [a(1.2, "bow")], opts={"held": "kalash", "mood": "sad"})], sfx=[{"t": 0.4, "kind": "conch_dark"}], camera=cam(0.55))
f.shot(18, place=MAHAL, cast=[DAS(0.3, [a(0.4, "bow")], "right"), KAUS(0.74, [a(1.4, "raise_arm")])], transition="dissolve", sfx=[{"t": 0.3, "kind": "sarangi"}],
       camera=cam(0.4, 0.5, 0.05))
f.shot(19, place=KUTI_BHOR, cast=[PITA(0.52, None, "left"), MATA(0.72, None, "left"), SHR(0.32, [a(0.4, "bow")], opts={"held": "none"})],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.shot(20, place=KUTI_BHOR, add=[{"piece": "flowers", "count": 10}], cast=[PITA(0.52, [a(1.6, "bless")]), MATA(0.72), SHR(0.32, [a(0.4, "offer")])], camera=cam(0.5))
f.shot(21, place=KUTI_BHOR, add=[{"piece": "flowers", "count": 16}], cast=[PITA(0.52), MATA(0.72), SHR(0.32, [a(0.4, "bow")], opts={"held": "none"})],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Shravan Kumar")
