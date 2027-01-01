import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
a = lambda t, do, **k: {"t": t, "do": do, **k}
# --- scene plan (Shiva Purana, Shatarudra Samhita 6-7) -------------------------------------------------------------
# Kailash, Shiva's abode: the opening, the crowning by Brahma and the boon (lines 1, 16-20)
KAIL = f.place("kailash", "कैलाश", sky="kailash", granth="SP Shatarudra 7.31-39",
               set=[{"piece": "kailash", "x": 0.62, "y": 0.24}, {"piece": "clouds", "count": 3}, {"piece": "flowers", "count": 16}])
# Shilada's ashram by day / dusk (lines 2, 6-11) and the same hut lit for tapas at night (3-4)
ASH = f.place("ashram", "शिलाद मुनि का आश्रम", sky="day", granth="SP Shatarudra 6.3-9, 6.51",
              set=[{"piece": "parnakuti", "x": 0.15, "scale": 1.5}, {"piece": "tree", "x": 0.9}, {"piece": "hills"}])
ASH_SANJH = f.place("ashram_sanjh", "आश्रम, संध्या: अल्पायु का वचन", sky="dusk", granth="SP Shatarudra 6.53-61",
                    set=[{"piece": "parnakuti", "x": 0.15, "scale": 1.5}, {"piece": "tree", "x": 0.9}, {"piece": "hills"}, {"piece": "lamp", "x": 0.3}])
TAPAS = f.place("tapas", "आश्रम में तपस्या, रात", sky="night", granth="SP Shatarudra 6.5-21",
                set=[{"piece": "parnakuti", "x": 0.15, "scale": 1.5}, {"piece": "hills"}, {"piece": "stars"}, {"piece": "lamp", "x": 0.6}])
# the altar Shilada had built for a sacrifice: the boy appears BEFORE it began, so the fire is unlit (line 5)
YAJNA = f.place("yajna", "यज्ञ वेदी, यज्ञ से पहले", sky="dawn", granth="SP Shatarudra 6.37-38",
                set=[{"piece": "yajna_shala", "fire": False}])
# the northern bank of the river where Nandi did Rudra-japa: evening, night, darshan (lines 12-15)
NADI = f.place("nadi", "नदी का उत्तरी तट", sky="sunset", granth="SP Shatarudra 7.1-3",
               set=[{"piece": "river"}, {"piece": "reeds"}, {"piece": "trees"}])
NADI_RAAT = f.place("nadi_raat", "नदी तट, रात भर जप", sky="night", granth="SP Shatarudra 7.1-3",
                    set=[{"piece": "river"}, {"piece": "reeds"}, {"piece": "stars"}, {"piece": "big_moon", "x": 0.8, "y": 0.22}])
NADI_DARSHAN = f.place("nadi_darshan", "नदी तट पर शिव पार्वती का दर्शन", sky="kailash", granth="SP Shatarudra 7.4-12",
                       set=[{"piece": "river"}, {"piece": "reeds"}, {"piece": "flowers", "count": 20}])

SHIVA = lambda x=0.6, acts=None, facing="left", pose=None, **kw: c("shiva", "shiva", x, facing, {"pose": pose} if pose else None, acts, **kw)
PAR = lambda x=0.75, acts=None, facing="left", pose=None, **kw: c("parvati", "parvati", x, facing, {"pose": pose} if pose else None, acts, **kw)
SHIL = lambda x=0.3, acts=None, facing="right", opts=None, **kw: c("shilada", "sage", x, facing, {"color": "ochre", "held": "staff", **(opts or {})}, acts, **kw)
BAL = lambda x=0.5, acts=None, facing="left", opts=None, **kw: c("nandi_bal", "boy", x, facing, {"color": "cream", **(opts or {})}, acts, **kw)
GANA = lambda x=0.3, acts=None, facing="right", **kw: c("nandi_bal", "boy", x, facing, {"color": "cream", "garland": True}, acts, **kw)  # Nandi, lord of the ganas: a person, never the bull
BRAHMA = lambda x=0.7, acts=None, facing="left", **kw: c("brahma", "brahma", x, facing, None, acts, **kw)
MITRA = lambda x=0.62, acts=None, facing="left", **kw: c("mitra", "sage", x, facing, {"color": "terracotta", "held": "none"}, acts, **kw)
VARUN = lambda x=0.8, acts=None, facing="left", **kw: c("varun", "sage", x, facing, {"color": "indigo", "held": "none"}, acts, **kw)

f.thumb("नन्दी")
f.shot(1, place=KAIL, title={"hindi": "नन्दी", "x": 0.2, "y": 0.14},
       cast=[SHIVA(0.62, [a(0.6, "bless"), a(4.2, "raise_arm")], pose="darshan", scale=0.95), GANA(0.36, [a(1.6, "pranam"), a(3.0, "bow")])], camera=cam(0.55, 0.45, 0.04))
f.shot(2, place=ASH, cast=[SHIL(0.4, [a(0.4, "raise_arm"), a(3.0, "pranam")])], transition="dissolve", camera=cam(0.45))
f.shot(3, place=TAPAS, cast=[SHIL(0.42, [a(0.4, "bow"), a(2.4, "close_eyes", dur=1.2)], opts={"pose": "sitg", "held": "none"})],
       sfx=[{"t": 0.3, "kind": "drone_tanpura"}], camera=cam(0.45, 0.55, 0.06))
f.shot(4, place=TAPAS, sky="kailash", cast=[SHIL(0.32, [a(1.6, "pranam"), a(3.6, "bow")], opts={"pose": "sitg", "held": "none"}),
       SHIVA(0.64, [a(0.4, "enter_fade"), a(2.4, "nod")])], sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5))
f.shot(5, place=YAJNA,
       cast=[SHIL(0.27, [a(0.4, "offer"), a(3.0, "startle"), a(4.8, "pranam")]), BAL(0.74, [a(2.4, "enter_fade"), a(4.0, "raise_arm")])],
       sfx=[{"t": 2.4, "kind": "conch"}], camera=cam(0.5, 0.5, 0.05))
f.shot(6, place=ASH, cast=[SHIL(0.34, [a(0.4, "raise_arm"), a(1.8, "bless"), a(3.6, "raise_arm")]), BAL(0.56, [a(1.2, "pranam")])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.45))
f.shot(7, place=ASH, cast=[SHIL(0.34, [a(1.6, "raise_arm")], opts={"pose": "sitg", "held": "none"}), BAL(0.56, [a(0.4, "bow"), a(3.2, "nod")], opts={"pose": "sitg", "held": "manuscript"})],
       transition="dissolve", camera=cam(0.45))
f.shot(8, place=ASH, cast=[SHIL(0.22), BAL(0.38), MITRA(1.1, [a(0.4, "walk", to=0.64, dur=2.4)]), VARUN(1.3, [a(0.6, "walk", to=0.84, dur=2.4)])],
       camera=cam(0.5))
f.shot(9, place=ASH_SANJH, transition="dissolve", cast=[SHIL(0.22, [a(2.4, "startle")]), BAL(0.38), MITRA(0.64, [a(0.4, "raise_arm"), a(1.6, "point", dur=1.4)]), VARUN(0.84, [a(3.0, "nod")])],
       sfx=[{"t": 0.4, "kind": "conch_dark"}], camera=cam(0.5))
f.shot(10, place=ASH_SANJH, cast=[SHIL(0.3, [a(0.4, "bow")]), BAL(0.5, [a(2.6, "speak", dur=2.0), a(3.0, "raise_arm")])], sfx=[{"t": 0.3, "kind": "sarangi"}], camera=cam(0.45, 0.5, 0.05))
f.shot(11, place=ASH_SANJH, cast=[SHIL(0.3, [a(0.4, "bow"), a(5.2, "nod")]), BAL(0.5, [a(0.3, "speak", dur=3.0), a(0.6, "offer"), a(3.4, "raise_arm")])], camera=cam(0.5))
f.shot(12, place=NADI, cast=[BAL(0.05, [a(0.4, "walk", to=0.45, dur=2.8), a(3.6, "pranam")], "right")], camera=cam(0.45, 0.5, 0.03, "pan_right"))
f.shot(13, place=NADI_RAAT, cast=[BAL(0.45, [a(1.0, "bow")], "right", opts={"pose": "sitg", "eyes": "closed"})],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "drone_tanpura"}], camera=cam(0.45, 0.55, 0.05, "rise"))
f.shot(14, place=NADI_DARSHAN, cast=[BAL(0.22, [a(2.4, "bow")], "right", opts={"pose": "sitg", "eyes": "closed"}),
       SHIVA(0.52, [a(0.4, "enter_fade"), a(4.2, "bless")], pose="darshan", scale=0.95), PAR(0.76, [a(0.8, "enter_fade"), a(3.2, "bless")])],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.45, 0.05), thumb=True)
f.shot(15, place=NADI_DARSHAN, cast=[BAL(0.4, [a(3.6, "bow")], "right"),
       SHIVA(0.6, [a(0.4, "embrace", **{"with": "nandi_bal_2"})]), PAR(0.8, [a(2.0, "nod")])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04))
f.shot(16, place=KAIL, add=[{"piece": "flowers", "count": 8}], cast=[SHIVA(0.18, [a(0.4, "bless")], "right", pose="darshan", scale=0.9), GANA(0.44, [a(1.2, "bow"), a(4.4, "pranam")], "right"),
       BRAHMA(0.72, [a(0.6, "enter_fade"), a(2.2, "offer"), a(3.6, "raise_arm"), a(5.4, "bless")])], sfx=[{"t": 0.6, "kind": "conch"}, {"t": 3.6, "kind": "bell"}], camera=cam(0.5, 0.45, 0.04))
f.shot(17, place=KAIL, cast=[GANA(0.32, [a(2.8, "pranam"), a(4.6, "bow")], "right"),
       SHIVA(0.64, [a(0.4, "speak", dur=2.2), a(1.0, "raise_arm"), a(3.6, "bless")], pose="darshan", scale=0.95)], transition="dissolve", camera=cam(0.5, 0.45, 0.04))
f.shot(18, place=KAIL, cast=[GANA(0.34, [a(0.4, "pranam"), a(1.6, "speak", dur=2), a(3.8, "kneel", dur=1.0)], "right"),
       PAR(0.64, [a(2.6, "nod"), a(5.0, "bless")])], sfx=[{"t": 5.0, "kind": "bell"}], camera=cam(0.5, 0.48, 0.05))
f.shot(19, place=KAIL, cast=[GANA(0.28, [a(1.6, "pranam")]), SHIVA(0.56, None, pose="meditate", scale=0.9), PAR(0.82, [a(0.4, "bless")], pose="sitg", scale=0.9)],
       transition="dissolve", camera=cam(0.5, 0.5, 0.04, "rise"))
f.shot(20, place=KAIL, add=[{"piece": "flowers", "count": 12}], cast=[GANA(0.32, [a(1.0, "pranam")]), SHIVA(0.62, [a(0.4, "bless")], pose="darshan", scale=0.95)],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45))
f.save("Nandi")
