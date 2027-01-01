import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Valmiki Ramayana, Ayodhya Kanda 1-40) ------------------------------------------------------------------
# the king's assembly: he resolves to make Ram crown prince (2)
SABHA = f.place("sabha", "अयोध्या की राजसभा", sky="court", granth="VR 2.1.36-43, 2.3.2-6",
                set=[{"piece": "ram_court", "name": "अयोध्या महल"}])
# Ayodhya decked for the festival, petals in the street (3)
UTSAV = f.place("utsav", "उत्सव में सजी अयोध्या", sky="bhor", granth="VR 2.6.10-12",
                set=[{"piece": "palace_gate", "time": "sun", "petals": 40, "name": "अयोध्या"}])
# Kaikeyi's palace: Manthara at night (4), the anger chamber at dusk where the boons are asked (5-7)
KAIKEYI_RAAT = f.place("kaikeyi_raat", "कैकेयी का महल, रात", sky="chandni", granth="VR 2.7-9",
                       set=[{"piece": "rajmahal_inner", "time": "night"}])
KOPA = f.place("kopa_bhavan", "कैकेयी का कोप भवन", sky="court", granth="VR 2.10-12",
               set=[{"piece": "rajmahal_inner", "time": "dusk"}])
# the same chamber next morning: Ram comes to his father and hears the boons, and they put on bark (8-12, 16)
PRATAH = f.place("pratah", "कैकेयी का महल, सुबह", sky="ayodhya", granth="VR 2.18-19, 2.37.7-8",
                 set=[{"piece": "rajmahal_inner", "time": "day"}])
# Kausalya's rooms: she performs the auspicious rites at the sacred fire (13)
KAUSALYA = f.place("kausalya", "माता कौशल्या का भवन, मंगल विधि", sky="dawn", granth="VR 2.25.1-3",
                   set=[{"piece": "yajna_shala"}])
# Ram's own palace: Sita and Lakshmana resolve to come (14-15)
RAM_BHAVAN = f.place("ram_bhavan", "श्री राम का भवन", sky="dawn", granth="VR 2.27, 2.31",
                     set=[{"piece": "palace", "x": 0.82}, {"piece": "banner", "x": 0.6}, {"piece": "lamp", "x": 0.08}, {"piece": "flowers", "count": 10}])
# the city gate: Ram sets out, the chariot, all Ayodhya running after it (1, 17-18)
NAGAR_DWAR = f.place("nagar_dwar", "अयोध्या का नगर द्वार", sky="dawn", granth="VR 2.40.1-45",
                     set=[{"piece": "city_gate", "x": 0.16}, {"piece": "palace", "x": 0.86}, {"piece": "dust", "x": 0.5, "y": 0.722}])
# the forest road beyond (19-21)
VAN = f.place("van", "वन की ओर", sky="naya_din", granth="VR 2.40-46", set=[{"piece": "forest_deep"}])

RAM = lambda x=0.3, acts=None, facing="right", **kw: c("ram", "ram", x, facing, {"held": "none"}, acts, **kw)
RAMV = lambda x=0.4, acts=None, facing="right", **kw: c("ram_v", "ram_exile", x, facing, {"held": "none"}, acts, **kw)
LAK = lambda x=0.2, acts=None, facing="right", **kw: c("lakshman", "lakshman", x, facing, {"held": "none"}, acts, **kw)
LAKV = lambda x=0.2, acts=None, facing="right", **kw: c("lakshman_v", "lakshman_exile", x, facing, {"held": "none"}, acts, **kw)
SITA = lambda x=0.6, acts=None, facing="left", **kw: c("sita", "sita", x, facing, None, acts, **kw)
DAS = lambda x=0.75, acts=None, facing="left", **kw: c("dasharath", "king", x, facing, {"color": "cream", "held": "none", "beard": "full"}, acts, **kw)
KAI = lambda x=0.5, acts=None, facing="left", **kw: c("kaikeyi", "queen", x, facing, {"color": "teal", "held": "none"}, acts, **kw)
KAU = lambda x=0.75, acts=None, facing="left", **kw: c("kaushalya", "queen", x, facing, {"color": "cream", "held": "none"}, acts, **kw)
MAN = lambda x=0.27, acts=None, facing="right", **kw: c("manthara", "woman", x, facing, {"color": "brown", "held": "none"}, acts, **kw)
NAGRIK = lambda x, acts=None, facing="right", **kw: c("nagrik", "villager", x, facing, {"color": "ochre"}, acts, **kw)
NARI = lambda x, acts=None, facing="right", **kw: c("nari", "woman", x, facing, {"color": "oxblood"}, acts, **kw)

f.thumb("श्री राम का वनवास")
f.shot(1, place=NAGAR_DWAR, title={"hindi": "श्री राम का वनवास", "x": 0.66, "y": 0.13},
       cast=[RAM(0.3, [a(0.4, "raise_arm"), a(2.4, "walk", to=0.42, dur=2.4)])], sfx=[{"t": 0.3, "kind": "sitar"}], camera=cam(0.35, 0.5, 0.04))
f.shot(2, place=SABHA, cast=[DAS(0.3, [a(0.4, "raise_arm"), a(4.2, "bless")], "right"), RAM(0.8, [a(2.2, "bow")], "left")],
       transition="glide", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.4, 0.5, 0.05))
f.shot(3, place=UTSAV,
       cast=[NAGRIK(0.3, [a(0.4, "raise_arm"), a(3.2, "offer")]), NARI(0.7, [a(1.2, "offer")], "left")], sfx=[{"t": 0.3, "kind": "dhol"}], camera=cam(0.5))
f.shot(4, place=KAIKEYI_RAAT, cast=[MAN(0.27, [a(0.4, "walk", to=0.4, dur=1.4), a(2.4, "point", dur=1.4), a(4.4, "raise_arm")]), KAI(0.74, [a(3.2, "startle")])],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.6, 0.5, 0.05))
f.shot(5, place=KOPA, cast=[KAI(0.27, [a(0.4, "raise_arm"), a(3.0, "offer")], "right"), DAS(0.74, [a(1.8, "startle")])], camera=cam(0.45))
f.shot(6, place=KOPA, cast=[KAI(0.27, [a(0.4, "raise_arm"), a(2.8, "point", dur=1.2)], "right"), DAS(0.74, [a(4.0, "bow")])],
       camera=cam(0.5, 0.5, 0.05))
f.shot(7, place=KOPA, cast=[DAS(0.62, [a(0.4, "startle"), a(2.0, "weep", dur=2.6)], "left")], sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.5, 0.5, 0.06))
f.shot(8, place=PRATAH, cast=[RAM(-0.1, [a(0.3, "walk", to=0.27, dur=2.0), a(2.8, "bow")]), DAS(0.74, None, "left")], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.45))
f.shot(9, place=PRATAH, cast=[RAM(0.2, None), KAI(0.62, [a(0.4, "raise_arm"), a(2.4, "point", dur=1.4), a(4.4, "offer")]), DAS(0.84, [a(3.6, "bow")], "left")],
       sfx=[{"t": 0.3, "kind": "conch_dark"}], camera=cam(0.45))
f.shot(10, place=PRATAH, cast=[RAM(0.27, [a(0.4, "pranam"), a(2.6, "bless")]), DAS(0.74, None, "left")],
       transition="slit", sfx=[{"t": 0.3, "kind": "drone_tanpura", "end": 5.0}], camera=cam(0.5, 0.45, 0.06))
f.shot(11, place=PRATAH, cast=[RAM(0.27, [a(0.4, "raise_arm"), a(3.4, "bow")]), DAS(0.74, None, "left")], transition="glide", camera=cam(0.35, 0.5, 0.05))
f.shot(12, place=PRATAH, cast=[RAM(0.27, [a(0.4, "raise_arm"), a(1.8, "walk", to=0.4, dur=1.8)]), DAS(0.74, None, "left")], sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5))
f.shot(13, place=KAUSALYA, cast=[RAM(0.27, [a(0.4, "bow")]), KAU(0.74, [a(1.6, "raise_arm"), a(3.4, "bless")])], transition="dissolve", camera=cam(0.55))
f.shot(14, place=RAM_BHAVAN, cast=[RAM(0.3, [a(3.6, "nod")]), SITA(0.64, [a(0.4, "offer"), a(2.6, "pranam")])], camera=cam(0.55))
f.shot(15, place=RAM_BHAVAN, cast=[LAK(-0.1, [a(0.3, "walk", to=0.14, dur=1.6), a(2.4, "pranam")]), RAM(0.38, [a(3.4, "bless")]), SITA(0.64, None, "left")],
       camera=cam(0.4))
f.shot(16, place=PRATAH, transition="dissolve",
       cast=[LAK(0.2, [a(0.8, "exit_fade")]), LAKV(0.2, [a(1.4, "enter_fade")]), RAM(0.45, [a(0.4, "exit_fade")]), RAMV(0.45, [a(1.0, "enter_fade"), a(3.4, "bless")]),
             SITA(0.72, [a(2.6, "pranam")])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.45, 0.5, 0.05))
f.shot(17, place=NAGAR_DWAR, add=[{"piece": "dust", "x": 0.6, "y": 0.722, "at": 0.6}],
       cast=[RAMV(0.45, [a(0.4, "walk", to=0.68, dur=4.0)], rides="rath"), NAGRIK(-0.05, [a(0.6, "walk", to=0.28, dur=3.0), a(3.8, "weep", dur=2.0)]), NARI(-0.25, [a(1.0, "walk", to=0.13, dur=3.0), a(4.0, "weep", dur=2.0)])],
       sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(18, place=NAGAR_DWAR, sky="sunrise", cast=[NAGRIK(0.14, [a(1.4, "pranam")]), RAMV(0.4, [a(0.4, "bow"), a(3.0, "turn"), a(3.6, "walk", to=0.62, dur=2.4)], "left", rides=None),
       SITA(0.62, [a(3.8, "walk", to=0.86, dur=2.4)], "right"), LAKV(0.84, [a(3.8, "walk", to=1.1, dur=2.4)])], transition="dissolve", camera=cam(0.45))
f.shot(19, place=VAN, transition="dissolve",
       cast=[RAMV(0.5, [a(0.4, "raise_arm"), a(3.2, "bless")])], sfx=[{"t": 0.3, "kind": "bansuri"}], camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(20, place=VAN,
       cast=[LAKV(0.2, [a(0.4, "walk", to=0.36, dur=3)]), RAMV(0.42, [a(0.4, "walk", to=0.58, dur=3)]), SITA(0.64, [a(0.4, "walk", to=0.8, dur=3)], "right")],
       transition="dissolve", camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(21, place=VAN,
       cast=[LAKV(0.25, [a(0.4, "pranam")]), RAMV(0.5, [a(0.4, "bless")]), SITA(0.75, [a(0.6, "pranam")])], sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5))
f.save("Ram Vanvas")
