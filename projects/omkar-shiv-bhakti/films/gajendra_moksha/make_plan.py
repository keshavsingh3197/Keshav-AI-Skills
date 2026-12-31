import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
K = 1.35 if f.format == "16x9" else 1.0
LAKE = [{"piece": "lotus_lake", "y": 0.6}]
G = lambda x=0.56, acts=None, **kw: c("gaja", "gajendra", x, "right", None, acts, y=0.74, scale=0.8*K, **kw)
CROC = lambda acts=None: c("croc", "crocodile", 0.22, "right", {"bite": True}, acts, y=0.68, scale=0.82*K)
V_FLY = lambda acts: c("vishnu", "vishnu", 1.15, "left", None, acts, y=0.34, scale=0.6*K)
GAR = lambda acts: c("garuda", "garuda", 1.3, "left", {"flap": True}, acts, y=0.3, scale=0.55*K)

f.thumb("गजेन्द्र मोक्ष")
f.shot(1, sky="lotus", set=LAKE, title={"hindi": "गजेन्द्र मोक्ष"},
       cast=[G(0.6, [{"t": 1.2, "do": "raise_arm"}])], camera=cam(0.6, 0.6, 0.04))
f.shot(2, sky="dawn", set=[{"piece": "hills"}, {"piece": "lotus_lake", "y": 0.66}, {"piece": "birds", "count": 4}], camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(3, sky="day", set=[{"piece": "hills"}, {"piece": "banyan", "x": 0.9}, {"piece": "lotus_lake", "y": 0.7}],
       cast=[c("gaja", "gajendra", -0.15, "right", None, [{"t": 0.2, "do": "walk", "to": 0.45, "dur": 3}], scale=0.8*K),
             c("e1", "elephant", -0.4, "right", None, [{"t": 0.6, "do": "walk", "to": 0.15, "dur": 3}], layer=1, scale=0.6*K)],
       transition="glide", camera=cam(0.4))
f.shot(4, sky="lotus", set=LAKE, cast=[G(0.56, [{"t": 0.8, "do": "trunk_swing"}])], camera=cam(0.6))
f.shot(5, sky="lotus", set=LAKE, cast=[G(0.56, [{"t": 1.6, "do": "startle"}]), CROC([{"t": 0.3, "do": "enter_rise"}])],
       transition="slit" if False else "cut", camera=cam(0.4, 0.65, 0.05))
f.shot(6, sky="lotus", set=LAKE, cast=[G(0.56, [{"t": 0.8, "do": "trunk_swing"}]), CROC()],
       camera=cam(0.5))
f.shot(7, sky="dusk", set=LAKE + [{"piece": "big_moon", "x": 0.82, "y": 0.18}], cast=[G(0.56, [{"t": 1.0, "do": "rear"}]), CROC()],
       transition="dissolve", camera=cam(0.45, 0.6, 0.02, "none"))
f.shot(8, sky="moonlit", set=LAKE + [{"piece": "big_moon", "x": 0.82, "y": 0.18}], cast=[G(), CROC()], transition="dissolve",
       camera=cam(0.45, 0.65, 0.03, "sink"))
f.shot(9, sky="moonlit", set=LAKE + [{"piece": "ground_mist", "layer": 2}], cast=[G(0.56, [{"t": 1.0, "do": "close_eyes", "dur": 1}]), CROC()],
       transition="dissolve", camera=cam(0.56, 0.55, 0.05))
f.shot(10, sky="predawn", set=LAKE, cast=[G(0.56, [{"t": 0.8, "do": "raise_arm"}]), CROC()], camera=cam(0.6, 0.5))
f.shot(11, sky="before_dawn", set=LAKE + [{"piece": "stars"}], cast=[G(), CROC()], transition="dissolve", camera=cam(0.6, 0.45, 0.04))
f.shot(12, sky="kshir", set=[{"piece": "clouds", "count": 3}, {"piece": "lotus_lake", "y": 0.72}],
       cast=[GAR([{"t": 0.2, "do": "fly", "to": 0.74, "y": 0.4, "dur": 3.2}]), V_FLY([{"t": 0.4, "do": "fly", "to": 0.3, "y": 0.52, "dur": 3.2}])],
       sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.4))
f.shot(13, sky="dawn", set=LAKE, cast=[G(0.56, [{"t": 0.6, "do": "raise_arm"}]), CROC()], camera=cam(0.6, 0.5))
f.shot(14, sky="dawn", set=LAKE + [{"piece": "sunrise", "x": 0.82}], cast=[G(0.56, [{"t": 1.2, "do": "bow"}]), CROC()],
       transition="slit", camera=cam(0.56, 0.5, 0.05), thumb=True)
f.shot(15, sky="first_light", set=LAKE, cast=[G(0.4), CROC(),
       c("vishnu", "vishnu", 1.1, "left", None, [{"t": 0.2, "do": "fly", "to": 0.86, "y": 0.7, "dur": 2.4}, {"t": 3.0, "do": "raise_arm"}], y=0.3, scale=0.6*K)],
       camera=cam(0.6))
f.shot(16, sky="sunrise", set=LAKE + [{"piece": "sunrise", "x": 0.5, "y": 0.45}],
       cast=[G(0.4), c("croc", "crocodile", 0.12, "right", {"bite": False}, [{"t": 1.0, "do": "exit_fade"}], y=0.68, scale=0.82*K),
             c("vishnu", "vishnu", 0.86, "left", None, [{"t": 0.4, "do": "bless"}], y=0.7, scale=0.6*K)],
       sfx=[{"t": 0.5, "kind": "bell"}], camera=cam(0.45))
f.shot(17, sky="sunrise", set=LAKE + [{"piece": "sunrise", "x": 0.5, "y": 0.45}],
       cast=[c("croc", "crocodile", 0.5, "right", None, [{"t": 1.2, "do": "exit_fade"}], y=0.68, scale=0.82*K)], transition="dissolve", camera=cam(0.5, 0.6))
f.shot(18, sky="kshir", set=LAKE + [{"piece": "flowers", "count": 18, "x0": 0.05, "x1": 0.95}],
       cast=[c("vd", "vishnu", 0.5, "right", {"pose": "darshan"}, y=0.72, scale=0.8*K)],
       transition="dissolve", sfx=[{"t": 0.2, "kind": "conch"}], camera=cam(0.5, 0.45))
f.shot(19, sky="kshir", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "hills"}],
       cast=[c("vd", "vishnu", 0.5, "right", {"pose": "darshan"}, scale=0.85*K)], transition="dissolve", camera=cam(0.5, 0.4))
f.shot(20, sky="kshir", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "hills"}],
       cast=[c("vd", "vishnu", 0.5, "right", {"pose": "darshan"}, scale=0.85*K)], transition="dissolve", camera=cam(0.5, 0.35, 0.05), sfx=[{"t": 2, "kind": "bell"}])
f.shot(21, sky="lotus", set=LAKE + [{"piece": "flowers", "count": 14}], cast=[G(0.56, [{"t": 0.5, "do": "raise_arm"}])], transition="glide", camera=cam(0.56))
f.save("Gajendra Moksha")
