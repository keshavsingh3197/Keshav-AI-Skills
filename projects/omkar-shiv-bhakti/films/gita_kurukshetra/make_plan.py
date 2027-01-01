import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
KS = [{"piece": "kurukshetra", "calm": True}]
AR_R = lambda x=0.5, acts=None, opts=None: c("arjun", "arjun", x, "right", {"rides": "rath", **(opts or {})}, acts)
AR = lambda x=0.27, acts=None, opts=None: c("arjun_f", "arjun", x, "right", {"held": "none", **(opts or {})}, acts)
KR = lambda x=0.74, acts=None, facing="left": c("krishna", "krishna", x, facing, None, acts)
DARSHAN = lambda x=0.5, **kw: c("vd", "krishna", x, "right", {"pose": "darshan"}, None, **kw)
SUNS = [{"piece": "suns"}, {"piece": "clouds", "count": 3}]

# --- scene plan (BG 1, 2, 11, 18; Bhishma Parva): the field of Kurukshetra, the chariot between the armies,
#     the Vishwaroop in the sky, then the same field in the full light of the morning ---
KSF = f.place("ksf", "धर्मक्षेत्र कुरुक्षेत्र: दोनों सेनाएँ आमने सामने", sky="kurukshetra", granth="BG 1.1-2",
              set=[{"piece": "kurukshetra", "calm": True}])
BEECH = f.place("beech", "दोनों सेनाओं के बीच, अर्जुन का रथ (दिन चढ़ा)", sky="maidan", granth="BG 1.21-27, 1.46, 2.7-2.22",
                set=[{"piece": "kurukshetra", "calm": True}])
VISHWA = f.place("vishwa", "विश्वरूप: आकाश में सहस्र सूर्य", sky="void", granth="BG 11.8-14", set=SUNS + [{"piece": "stars"}])
KSL = f.place("ksl", "कुरुक्षेत्र, सौम्य रूप के बाद", sky="sanjh", granth="BG 11.50, 18.66-73",
              set=[{"piece": "kurukshetra", "calm": True}])

f.thumb("श्रीमद्भगवद्गीता")
f.shot(1, place=KSF, title={"hindi": "श्री गीता"}, cast=[AR_R(0.5, [{"t": 1.4, "do": "lower_arm"}, {"t": 2.6, "do": "startle"}])],
       camera=cam(0.5, 0.5, 0.04))
f.shot(2, place=KSF, cast=[], sfx=[{"t": 0.4, "kind": "conch"}], transition="dissolve", camera=cam(0.5, 0.5, 0.04, "pan_right"))
f.shot(3, place=KSF, cast=[AR_R(-0.5, [{"t": 0.2, "do": "walk", "to": 0.5, "dur": 2.6}, {"t": 3.0, "do": "point", "dur": 1.2}])], camera=cam(0.5))
f.shot(4, place=KSF, cast=[AR_R(0.5, [{"t": 0.6, "do": "turn"}, {"t": 2.0, "do": "startle"}])],
       camera=cam(0.7, 0.5, 0.06))
f.shot(5, place=BEECH, cast=[AR_R(0.5, [{"t": 0.4, "do": "lower_arm"}, {"t": 1.4, "do": "close_eyes", "dur": 1.2}, {"t": 2.6, "do": "kneel", "dur": 1}])],
       transition="dissolve", camera=cam(0.5, 0.5, 0.05))
f.shot(6, place=BEECH, cast=[AR(0.27, opts={"pose": "sitg"}), KR()], transition="dissolve", camera=cam(0.5))
f.shot(7, place=BEECH, cast=[AR(0.27, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 1.8, "do": "pranam"}]), KR()], camera=cam(0.4))
f.shot(8, place=BEECH, cast=[AR(0.27, [{"t": 0.4, "do": "speak", "dur": 1.6}, {"t": 2.0, "do": "bow"}], {"pose": "sitg"}), KR()], camera=cam(0.35, 0.5, 0.05))
f.shot(9, place=BEECH, cast=[AR(0.27, opts={"pose": "sitg"}), KR(0.74, [{"t": 0.4, "do": "speak", "dur": 2.4}, {"t": 2.8, "do": "bless"}])],
       transition="dissolve", camera=cam(0.6))
f.shot(10, place=BEECH, cast=[AR(0.27, opts={"pose": "sitg"}), KR(0.74, [{"t": 0.4, "do": "raise_arm"}])], sfx=[{"t": 0.3, "kind": "bell"}],
       camera=cam(0.65, 0.45, 0.05))
f.shot(11, place=BEECH, cast=[AR(0.27, [{"t": 2.2, "do": "stand"}], {"pose": "sitg"}), KR(0.74, [{"t": 0.4, "do": "point", "dur": 1.4}])], camera=cam(0.5))
f.shot(12, place=BEECH, cast=[AR(0.27, [{"t": 0.3, "do": "pranam"}, {"t": 1.6, "do": "speak", "dur": 2}]), KR()], camera=cam(0.35))
f.shot(13, place=VISHWA, cast=[AR(0.3, [{"t": 0.4, "do": "close_eyes", "dur": 1}, {"t": 2.0, "do": "open_eyes"}])],
       transition="slit", camera=cam(0.35, 0.5, 0.05))
f.shot(14, place=VISHWA, cast=[c("vd", "krishna", 0.5, "right", {"pose": "darshan"}, [{"t": 0.3, "do": "enter_fade"}], scale=1.2)],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.45, 0.06), thumb=True)
f.shot(15, place=VISHWA, cast=[DARSHAN(0.5, scale=1.2)], transition="dissolve", camera=cam(0.5, 0.4, 0.05, "rise"))
f.shot(16, place=VISHWA, cast=[DARSHAN(0.6, scale=1.05), AR(0.18, [{"t": 0.4, "do": "pranam"}, {"t": 2.0, "do": "bow"}])], camera=cam(0.5))
f.shot(17, place=KSL, cast=[AR(0.27), KR(0.74, [{"t": 0.8, "do": "bless"}])], transition="dissolve", camera=cam(0.5))
f.shot(18, place=KSL, cast=[AR(0.27), KR(0.74, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 2.6, "do": "bless"}])], camera=cam(0.65))
f.shot(19, place=KSL, cast=[AR(0.27, [{"t": 0.6, "do": "pranam"}]), KR(0.74, [{"t": 2.6, "do": "bless"}])], camera=cam(0.4))
f.shot(20, place=KSL, cast=[AR_R(0.5, [{"t": 0.4, "do": "stand"}, {"t": 2.0, "do": "nod"}, {"t": 4.2, "do": "raise_arm"}], {"held": "dhanush"})], transition="dissolve", camera=cam(0.5))
f.shot(21, place=KSL, cast=[AR_R(0.5, None, {"held": "dhanush"})], transition="dissolve", camera=cam(0.5, 0.5, 0.06))
f.shot(22, place=KSL, cast=[AR_R(0.5, [{"t": 0.6, "do": "raise_arm"}], {"held": "dhanush"})], camera=cam(0.5, 0.45))
f.shot(23, place=KSL,
       cast=[DARSHAN(0.5, scale=1.05)], transition="dissolve", sfx=[{"t": 0.4, "kind": "conch"}, {"t": 1.6, "kind": "bell"}], camera=cam(0.5, 0.4))
f.save("Gita Kurukshetra")
