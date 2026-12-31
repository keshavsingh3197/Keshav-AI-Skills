import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
HUT = [{"piece": "hut", "x": 0.3}]
PAL = [{"piece": "palace", "x": 0.88}]
COURT = PAL + [{"piece": "lamp", "x": 0.12}]
SU = lambda x=0.35, acts=None, facing="right", opts=None, **kw: c("sudama", "sage", x, facing, {"held": "none", **(opts or {})}, acts, **kw)
WI = lambda x=0.65, acts=None, facing="left", opts=None, **kw: c("wife", "woman", x, facing, opts, acts, **kw)
KR = lambda x=0.7, acts=None, facing="left", opts=None, **kw: c("krishna", "krishna", x, facing, opts, acts, **kw)
RU = lambda x=0.75, acts=None, facing="left", **kw: c("rukmini", "queen", x, facing, None, acts, **kw)

f.thumb("सुदामा चरित")
f.shot(1, sky="dawn", set=HUT + [{"piece": "palace", "x": 0.75}, {"piece": "flowers", "count": 12}], title={"hindi": "सुदामा"},
       cast=[SU(0.3, [{"t": 1.2, "do": "pranam"}])], camera=cam(0.4, 0.5, 0.04, "pan_right"))
f.shot(2, sky="day", set=HUT + [{"piece": "banyan", "x": 0.85}], cast=[SU(0.45, [{"t": 0.6, "do": "pranam"}, {"t": 2.4, "do": "nod"}])], transition="dissolve", camera=cam(0.45))
f.shot(3, sky="dusk", set=HUT + [{"piece": "lamp", "x": 0.85}], cast=[SU(0.35), WI(0.65, [{"t": 0.8, "do": "close_eyes", "dur": 1}], opts={"pose": "sitg"})],
       transition="dissolve", camera=cam(0.5))
f.shot(4, sky="dusk", set=HUT + [{"piece": "lamp", "x": 0.85}], cast=[SU(0.35), WI(0.62, [{"t": 0.4, "do": "stand"}, {"t": 1.6, "do": "speak", "dur": 2}])], camera=cam(0.55))
f.shot(5, sky="dusk", set=HUT + [{"piece": "lamp", "x": 0.85}], cast=[SU(0.35, [{"t": 2.0, "do": "nod"}]), WI(0.62, [{"t": 0.4, "do": "offer"}])], camera=cam(0.45))
f.shot(6, sky="moonlit", set=HUT + [{"piece": "big_moon", "x": 0.8, "y": 0.2}], cast=[SU(0.45, [{"t": 0.4, "do": "close_eyes", "dur": 1.2}, {"t": 2.2, "do": "pranam"}])],
       transition="dissolve", camera=cam(0.45, 0.5, 0.05))
f.shot(7, sky="day", set=HUT + [{"piece": "hills"}], cast=[WI(0.2, [{"t": 0.2, "do": "walk", "to": 0.5, "dur": 2}], "right"),
       c("vil", "villager", 0.8, "left", None, [{"t": 2.4, "do": "offer"}])], transition="dissolve", camera=cam(0.5))
f.shot(8, sky="day", set=HUT, cast=[SU(0.38, [{"t": 2.0, "do": "bow"}]), WI(0.62, [{"t": 0.5, "do": "offer"}])], camera=cam(0.5))
f.shot(9, sky="day", set=PAL + [{"piece": "flowers", "count": 14}],
       cast=[SU(-0.1, [{"t": 0.2, "do": "walk", "to": 0.3, "dur": 2}]), KR(0.8, [{"t": 1.4, "do": "walk", "to": 0.52, "dur": 1.6}, {"t": 3.2, "do": "bless"}])],
       transition="glide", camera=cam(0.45))
f.shot(10, sky="court", set=COURT, cast=[SU(0.3, opts={"pose": "sit"}), KR(0.55, [{"t": 0.4, "do": "kneel", "dur": 1}, {"t": 1.8, "do": "offer"}])], camera=cam(0.42))
f.shot(11, sky="court", set=COURT, cast=[SU(0.3, opts={"pose": "sit"}), RU(0.72, [{"t": 0.6, "do": "offer"}])], camera=cam(0.5))
f.shot(12, sky="court", set=COURT, cast=[SU(0.3), KR(0.65, [{"t": 0.4, "do": "speak", "dur": 2}, {"t": 1.8, "do": "point", "dur": 1}])], camera=cam(0.5))
f.shot(13, sky="court", set=PAL, cast=[SU(0.35, [{"t": 0.6, "do": "bow"}]), KR(0.68)], camera=cam(0.4, 0.5, 0.05))
f.shot(14, sky="court", set=COURT, cast=[SU(0.3), KR(0.55, [{"t": 0.6, "do": "offer"}])], transition="slit", camera=cam(0.45), thumb=True)
f.shot(15, sky="court", set=PAL + [{"piece": "flowers", "count": 24}], cast=[KR(0.5, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.2, "do": "bless"}], "right")],
       sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5, 0.45))
f.shot(16, sky="court", set=PAL, cast=[KR(0.42, [{"t": 0.4, "do": "raise_arm"}], "right"), RU(1.1, [{"t": 1.0, "do": "walk", "to": 0.68, "dur": 1.6}, {"t": 2.8, "do": "raise_arm"}])],
       camera=cam(0.55))
f.shot(17, sky="day", set=[{"piece": "hills"}, {"piece": "river"}], cast=[SU(0.25, [{"t": 0.3, "do": "pranam"}, {"t": 1.8, "do": "walk", "to": 0.7, "dur": 3}])],
       transition="dissolve", camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(18, sky="sunrise", set=[{"piece": "palace", "x": 0.58}, {"piece": "lotus_lake", "y": 0.75}, {"piece": "birds", "count": 4}],
       cast=[SU(0.2, [{"t": 0.8, "do": "startle"}, {"t": 2.0, "do": "point", "dur": 1.4}])], transition="glide", camera=cam(0.5))
f.shot(19, sky="sunrise", set=PAL + [{"piece": "flowers", "count": 16}], cast=[SU(0.3, [{"t": 2.4, "do": "nod"}]),
       WI(0.9, [{"t": 0.2, "do": "walk", "to": 0.62, "dur": 1.6}, {"t": 2.0, "do": "pranam"}], opts={"dress": "rich"})], camera=cam(0.5))
f.shot(20, sky="day", set=PAL + [{"piece": "lamp", "x": 0.85}], cast=[SU(0.45, [{"t": 0.4, "do": "close_eyes", "dur": 1}, {"t": 1.8, "do": "pranam"}])],
       camera=cam(0.45, 0.5, 0.05))
f.shot(21, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "lotus_lake", "y": 0.75}, {"piece": "flowers", "count": 18}],
       cast=[KR(0.5, [{"t": 0.3, "do": "enter_fade"}], "right", {"pose": "darshan"}, scale=1.0)], transition="dissolve", sfx=[{"t": 0.3, "kind": "conch"}], camera=cam(0.5, 0.42))
f.shot(22, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "lotus_lake", "y": 0.75}, {"piece": "flowers", "count": 24}],
       cast=[KR(0.5, None, "right", {"pose": "darshan"}, scale=1.0)], camera=cam(0.5, 0.4, 0.05))
f.shot(23, sky="dawn", set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "lotus_lake", "y": 0.75}, {"piece": "flowers", "count": 24}],
       cast=[KR(0.5, None, "right", {"pose": "darshan"}, scale=0.95), SU(0.16, [{"t": 0.4, "do": "pranam"}]), WI(0.84, [{"t": 0.6, "do": "pranam"}])],
       transition="dissolve", sfx=[{"t": 1.2, "kind": "bell"}], camera=cam(0.5))
f.save("Sudama")
