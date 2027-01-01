import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
HAN = lambda x=0.6, acts=None, facing="left", opts=None, **kw: c("hanuman", "hanuman", x, facing, opts, acts, **kw)
HAN_S = lambda x=0.64, acts=None, opts=None: c("hanuman_s", "hanuman", x, "left", {"held": "none", **(opts or {})}, acts, y=0.4, scale=0.38)
SITA = lambda x=0.4, acts=None, facing="right", opts=None, **kw: c("sita", "sita", x, facing, {"pose": "sit", **(opts or {})}, acts, **kw)
RAVAN = lambda x=0.75, acts=None, facing="left", **kw: c("ravan", "ravan", x, facing, None, acts, **{"scale": 0.9, **kw})
VIBH = lambda x=0.68, acts=None, facing="left", **kw: c("vibhishan", "king", x, facing, {"color": "indigo", "held": "none"}, acts, **kw)

f.thumb("अशोक वाटिका")
# --- scene plan (Manas Sundar 1-17) ---
SAGAR = f.place("sagar", "सौ योजन का सागर, सामने लंका", sky="sea", granth="Manas Sundar 1-3",
                set=[{"piece": "sea"}, {"piece": "lanka", "x": 0.86, "scale": 0.45}, {"piece": "clouds", "count": 3}])
NAGAR = f.place("lanka_nagar", "लंका नगरी, रात में", sky="night", granth="Manas Sundar 4-5",
                set=[{"piece": "lanka", "x": 0.55, "scale": 0.7}, {"piece": "palace", "x": 0.16}, {"piece": "torches"}])
VBAHAR = f.place("vibhishan_bahar", "विभीषण जी का घर, धनुष बाण अंकित", sky="night", granth="Manas Sundar 5",
                 set=[{"piece": "palace", "x": 0.8}, {"piece": "lamp", "x": 0.6}, {"piece": "stars"}])
VGHAR = f.place("vibhishan_ghar", "विभीषण जी के घर के भीतर", sky="court", granth="Manas Sundar 6-8",
                set=[{"piece": "rajmahal_inner", "time": "night"}])
VATIKA = f.place("vatika", "अशोक वाटिका, पेड़ के नीचे", sky="moonlit", granth="Manas Sundar 8-17",
                 set=[{"piece": "forest_deep", "night": True}])
VATIKA_BHOR = f.place("vatika_bhor", "अशोक वाटिका, आशीर्वाद", sky="subah", granth="Manas Sundar 17",
                      set=[{"piece": "forest_deep"}])

f.shot(1, place=VATIKA, title={"hindi": "अशोक वाटिका"}, cast=[SITA(0.27), HAN(1.05, [a(0.4, "fly", to=0.62, y=0.48, dur=2.6)], "left", opts={"pose": "fly"}, scale=0.5, y=0.48)], camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=SAGAR, transition="glide",
       cast=[HAN(0.05, [a(0.3, "fly", to=0.7, y=0.38, dur=4.2)], "right", opts={"pose": "fly"})], sfx=[{"t": 0.3, "kind": "swish"}], camera=cam(0.5, 0.45, 0.03, "pan_right"))
f.shot(3, place=NAGAR, cast=[HAN(0.2, [a(0.3, "walk", to=0.75, dur=4)], "right", opts={"held": "none"}, scale=0.4)],
       camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(4, place=VBAHAR, cast=[HAN(0.3, [a(0.4, "point", dur=1.4), a(2.2, "startle")], "right"), VIBH(0.62, [a(3.0, "walk", to=0.55, dur=1.4)])],
       camera=cam(0.5))
f.shot(5, place=VGHAR, transition="glide", cast=[HAN(0.27, [a(1.8, "pranam")], "right"), VIBH(0.74, [a(0.4, "point", dur=1.6), a(3.4, "bless")])], camera=cam(0.5))
f.shot(6, place=VATIKA, cast=[SITA(0.27, [a(0.2, "mood", to="sad"), a(0.4, "close_eyes", dur=1.6), a(2.6, "bow")])], transition="glide", sfx=[{"t": 0.3, "kind": "sarangi"}],
       camera=cam(0.35, 0.6, 0.06, "push"))
f.shot(7, place=VATIKA, cast=[SITA(0.27), HAN_S(0.66, [a(0.4, "enter_fade"), a(2.4, "nod"), a(3.8, "bow")])], camera=cam(0.6, 0.45, 0.06, "push"))
f.shot(8, place=VATIKA, add=[{"piece": "torches"}], cast=[SITA(0.27, [a(2.6, "close_eyes", dur=1)]), RAVAN(1.15, [a(0.3, "walk", to=0.76, dur=2), a(2.6, "raise_arm")])],
       sfx=[{"t": 0.3, "kind": "drums_low"}], camera=cam(0.5))
f.shot(9, place=VATIKA, cast=[SITA(0.27, [a(0.2, "mood", to="angry"), a(0.4, "offer"), a(2.4, "raise_arm")]), RAVAN(0.76, [a(1.6, "startle")])], camera=cam(0.5))
f.shot(10, place=VATIKA, cast=[RAVAN(0.76, [a(0.4, "exit_fade")]), SITA(0.27, [a(1.2, "mood", to="sad"), a(1.6, "raise_arm"), a(3.4, "close_eyes", dur=1)])], sfx=[{"t": 1.6, "kind": "sarangi"}], camera=cam(0.4, 0.55, 0.05))
f.shot(11, place=VATIKA, cast=[SITA(0.27), HAN_S(0.66, [a(0.4, "nod"), a(1.4, "drop_ring", to=0.4, dur=1.2), a(3.6, "bow")], opts={"held": "ring"})], camera=cam(0.5, 0.55, 0.05))
f.shot(12, place=VATIKA, add=[{"piece": "ring", "x": 0.4, "y": 0.84, "scale": 0.3}], cast=[SITA(0.27, [a(0.2, "mood", to="calm"), a(0.4, "startle"), a(2.2, "offer")])], sfx=[{"t": 0.4, "kind": "bell"}],
       camera=cam(0.35, 0.6, 0.07, "push"))
f.shot(13, place=VATIKA, cast=[SITA(0.27, [a(2.0, "turn")]), HAN_S(0.66, [a(0.4, "sing", dur=3.2), a(3.8, "bow")])], sfx=[{"t": 0.4, "kind": "bansuri"}],
       camera=cam(0.55))
f.shot(14, place=VATIKA, cast=[SITA(0.27, [a(0.4, "raise_arm"), a(1.4, "speak", dur=2)]), HAN_S(0.66, [a(3.6, "bow")])], camera=cam(0.45))
f.shot(15, place=VATIKA, cast=[SITA(0.27), HAN(0.85, [a(0.4, "walk", to=0.6, dur=1.6), a(2.4, "kneel", dur=1), a(3.6, "speak", dur=1.6)], scale=0.62)],
       transition="slit", sfx=[{"t": 0.4, "kind": "slit_riser"}, {"t": 2.4, "kind": "bell"}], camera=cam(0.45, 0.55, 0.05), thumb=True)
f.shot(16, place=VATIKA, cast=[SITA(0.27, [a(0.2, "mood", to="smile"), a(0.4, "close_eyes", dur=1.4), a(2.4, "bless")]), HAN(0.6, [a(1.4, "bow")], scale=0.62)], camera=cam(0.45, 0.55, 0.06, "push"))
f.shot(17, place=VATIKA_BHOR, cast=[SITA(0.27, [a(0.4, "bless")]), HAN(0.6, [a(1.2, "kneel", dur=1), a(3.4, "bow")], scale=0.62)], transition="dissolve", camera=cam(0.45))
f.shot(18, place=VATIKA_BHOR, add=[{"piece": "flowers", "count": 22}], cast=[SITA(0.27, [a(0.4, "bless"), a(3.8, "bless")]), HAN(0.6, [a(1.6, "pranam")], scale=0.62)],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.45, 0.5, 0.05, "push"))
f.shot(19, place=VATIKA_BHOR, add=[{"piece": "flowers", "count": 26}], cast=[HAN(0.5, [a(0.4, "raise_arm"), a(3.2, "bless")])], sfx=[{"t": 0.3, "kind": "conch"}],
       camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(20, place=VATIKA_BHOR, add=[{"piece": "flowers", "count": 30}], cast=[HAN(0.5, [a(0.4, "bow")], "right")], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Ashok Vatika")
