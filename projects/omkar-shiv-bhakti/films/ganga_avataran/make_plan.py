import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
WIDE = f.format == "16x9"
BOX = [{"piece": "katha_box", "at": 0.5, "name": "गंगा अवतरण"}] if not WIDE else [{"piece": "himalaya"}, {"piece": "clouds", "count": 3}, {"piece": "sunrise", "x": 0.25, "y": 0.4}]
KAIL = [{"piece": "himalaya"}, {"piece": "clouds", "count": 3}]
BHAG = lambda x=0.35, acts=None, facing="right", opts=None, **kw: c("bhagirath", "king", x, facing, {"color": "ochre", "held": "none", **(opts or {})}, acts, **kw)
TAPASVI = lambda x=0.4, acts=None, facing="right", **kw: c("bhagirath_t", "sage", x, facing, {"color": "ochre", "beard": "short", "held": "none"}, acts, **kw)
SHIVA = lambda x=0.5, acts=None, pose=None, **kw: c("shiva", "shiva", x, "left", {"pose": pose} if pose else None, acts, **kw)

f.thumb("गंगा अवतरण")
f.shot(1, sky="court" if not WIDE else "kailash", set=BOX, title={"hindi": "गंगा अवतरण"}, cast=[SHIVA(0.55, [{"t": 1.0, "do": "raise_arm"}], "darshan", scale=0.95)], camera=cam(0.5, 0.45, 0.04))
f.shot(2, sky="ember", set=[{"piece": "hills"}, {"piece": "smoke"}, {"piece": "ground_mist"}],
       cast=[c("kapil", "sage", 0.75, "left", {"color": "ochre"}, [{"t": 1.2, "do": "raise_arm"}]),
             c("sp1", "warrior", 0.25, "right", {"side": "indian"}, [{"t": 1.6, "do": "exit_fade"}]), c("sp2", "warrior", 0.4, "right", {"side": "indian"}, [{"t": 1.8, "do": "exit_fade"}])],
       transition="dissolve", sfx=[{"t": 1.6, "kind": "thud"}], camera=cam(0.5))
f.shot(3, sky="dusk", set=[{"piece": "hills"}, {"piece": "ground_mist"}], cast=[c("sagar", "king", 0.5, "right", {"color": "indigo"}, [{"t": 0.6, "do": "kneel", "dur": 1}, {"t": 2.4, "do": "raise_arm"}])], camera=cam(0.5))
f.shot(4, sky="dusk", set=[{"piece": "hills"}, {"piece": "lamp", "x": 0.5}], cast=[c("anshu", "king", 0.3, "right", {"color": "teal"}, [{"t": 0.4, "do": "pranam"}, {"t": 2.6, "do": "bow"}]),
       c("dilip", "king", 0.7, "left", {"color": "oxblood"}, [{"t": 1.6, "do": "close_eyes", "dur": 1.4}])], camera=cam(0.5))
f.shot(5, sky="dawn", set=[{"piece": "palace", "x": 0.85}, {"piece": "hills"}], cast=[BHAG(0.6, [{"t": 0.3, "do": "turn"}, {"t": 0.8, "do": "walk", "to": 0.2, "dur": 2.6}], "left")], transition="dissolve", camera=cam(0.45))
f.shot(6, sky="predawn", set=KAIL + [{"piece": "sunrise", "x": 0.75, "y": 0.4}], cast=[TAPASVI(0.4, [{"t": 0.6, "do": "close_eyes", "dur": 1}, {"t": 2.0, "do": "pranam"}])],
       camera=cam(0.45, 0.5, 0.05, "pan_left"))
f.shot(7, sky="dawn", set=KAIL + [{"piece": "sunrise", "x": 0.7, "y": 0.38}], cast=[TAPASVI(0.35, [{"t": 0.4, "do": "open_eyes"}, {"t": 1.4, "do": "bow"}])], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(8, sky="kailash", set=[{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3}], cast=[SHIVA(0.62, [{"t": 0.6, "do": "enter_fade"}], "meditate", scale=0.9), TAPASVI(0.25, [{"t": 2.0, "do": "pranam"}])],
       transition="dissolve", camera=cam(0.5))
f.shot(9, sky="kailash", set=[{"piece": "himalaya"}, {"piece": "stars"}], cast=[TAPASVI(0.45, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.2, "do": "pranam"}])], camera=cam(0.45, 0.55, 0.06))
f.shot(10, sky="kailash", set=[{"piece": "kailash", "y": 0.24}, {"piece": "flowers", "count": 14}], cast=[SHIVA(0.62, [{"t": 0.4, "do": "bless"}, {"t": 2.2, "do": "nod"}]), TAPASVI(0.25, [{"t": 1.2, "do": "kneel", "dur": 1}])],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(11, sky="storm", set=[{"piece": "clouds", "count": 5, "dark": True}, {"piece": "lightning"}, {"piece": "rain"}], cast=[SHIVA(0.5, [{"t": 1.0, "do": "plant"}], scale=1.0)],
       sfx=[{"t": 0.4, "kind": "thunder"}], camera=cam(0.5, 0.4, 0.06, "rise"))
f.shot(12, sky="kailash", set=[{"piece": "clouds", "count": 4}, {"piece": "stars"}], cast=[SHIVA(0.5, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.0, "do": "bless"}], "darshan", scale=1.1)],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.4, 0.06), thumb=True)
f.shot(13, sky="kailash", set=[{"piece": "clouds", "count": 3}, {"piece": "mist"}], cast=[SHIVA(0.5, None, "meditate", scale=1.0)], camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(14, sky="dawn", set=[{"piece": "himalaya"}, {"piece": "river"}], cast=[TAPASVI(0.3, [{"t": 0.4, "do": "pranam"}, {"t": 2.2, "do": "raise_arm"}]), SHIVA(0.7, [{"t": 1.2, "do": "bless"}], scale=0.9)],
       camera=cam(0.5))
f.shot(15, sky="sunrise", set=[{"piece": "river"}, {"piece": "hills"}, {"piece": "birds", "count": 3}], cast=[BHAG(0.6, [{"t": 0.3, "do": "raise_arm"}], rides="rath", scale=0.9)],
       transition="dissolve", camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(16, sky="sunrise", set=[{"piece": "river"}, {"piece": "sunrise", "x": 0.5, "y": 0.4}], cast=[c("r1", "sage", 0.3, "right", None, [{"t": 0.4, "do": "pranam"}]),
       c("r2", "sage", 0.5, "right", {"color": "ochre"}, [{"t": 1.0, "do": "bow"}]), c("r3", "king", 0.7, "left", {"held": "none", "color": "cream"}, [{"t": 1.6, "do": "pranam"}])], camera=cam(0.5))
f.shot(17, sky="patal", set=[{"piece": "patal"}, {"piece": "river"}], cast=[BHAG(0.3, [{"t": 0.6, "do": "pranam"}, {"t": 2.2, "do": "raise_arm"}], opts={"color": "ochre"})], sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(18, sky="dawn", set=[{"piece": "clouds", "count": 4}, {"piece": "sunrise", "x": 0.5, "y": 0.38}, {"piece": "flowers", "count": 30}],
       cast=[c(f"sg{i}", "warrior", 0.2 + 0.15 * i, "right", {"side": "indian", "held": "none"}, [{"t": 0.5 + 0.2 * i, "do": "fly", "to": 0.2 + 0.15 * i, "y": 0.4, "dur": 2.4}], scale=0.6) for i in range(5)],
       camera=cam(0.5, 0.4, 0.05, "rise"))
f.shot(19, sky="sunrise", set=[{"piece": "river"}, {"piece": "himalaya"}, {"piece": "sunrise", "x": 0.72, "y": 0.4}], cast=[BHAG(0.35, [{"t": 0.4, "do": "pranam"}, {"t": 2.0, "do": "bow"}])],
       transition="dissolve", camera=cam(0.45))
f.shot(20, sky="kailash", set=[{"piece": "kailash", "y": 0.24}, {"piece": "flowers", "count": 22}], cast=[SHIVA(0.5, [{"t": 0.6, "do": "bless"}], "darshan", scale=0.95)], camera=cam(0.5, 0.42))
f.shot(21, sky="kailash", set=[{"piece": "kailash", "y": 0.24}, {"piece": "flowers", "count": 26}, {"piece": "river"}], cast=[SHIVA(0.5, None, "darshan", scale=0.95)],
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.42, 0.04))
f.save("Ganga Avataran")
