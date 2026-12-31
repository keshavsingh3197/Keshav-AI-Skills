import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
KAIL = [{"piece": "kailash", "y": 0.24}, {"piece": "moon", "x": 0.18, "y": 0.12, "hang": True}]
SEA = [{"piece": "milk_ocean", "y": 0.62}]
MANDARA = {"piece": "mountain", "x": 0.5, "y": 0.64, "scale": 0.95, "tone": "#4b4b3e"}
DEVA = lambda x, f_="right", acts=None, i="deva": c(i, "king", x, f_, {"held": "none"}, acts, scale=0.82)
ASURA = lambda x, f_="left", acts=None, i="asura": c(i, "rakshasa", x, f_, None, acts, scale=0.82)
SHIVA = lambda acts=None, pose=None, x=0.5: c("shiva", "shiva", x, "right", {"pose": pose} if pose else None, acts, y=0.8, scale=0.9)

f.thumb("समुद्र मंथन")
f.shot(1, sky="kailash", set=KAIL, title={"hindi": "समुद्र मंथन"}, cast=[SHIVA(pose="meditate")], camera=cam(0.5, 0.6, 0.04))
f.shot(2, sky="dusk", set=[{"piece": "palace"}, {"piece": "clouds", "count": 2}],
       cast=[c("durvasa", "sage", 0.25, "right", None, [{"t": 1.0, "do": "point"}]), DEVA(0.7, "left", [{"t": 2.0, "do": "bow"}])], camera=cam(0.4))
f.shot(3, sky="kshir", set=SEA, cast=[DEVA(0.25), c("brahma", "sage", 0.42, "right", {"color": "ochre"}),
       c("vishnu", "vishnu", 0.75, "left", None, [{"t": 0.5, "do": "enter_fade"}], y=0.7, scale=0.82)], camera=cam(0.6))
f.shot(4, sky="kshir", set=SEA, cast=[DEVA(0.3), c("vishnu", "vishnu", 0.68, "left", None, [{"t": 0.4, "do": "speak"}, {"t": 2.2, "do": "point"}], y=0.7, scale=0.82)],
       camera=cam(0.6), transition="dissolve")
f.shot(5, sky="kshir", set=SEA + [MANDARA], cast=[c("vasuki", "vasuki", 0.5, "right", None, None, y=0.74, scale=1.15)],
       transition="glide", camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(6, sky="sea", set=SEA + [MANDARA], cast=[c("vasuki", "vasuki", 0.5, "right", None, None, y=0.76, scale=1.15),
       DEVA(0.27, "right", [{"t": 0.6, "do": "pound"}]), ASURA(0.73, "left", [{"t": 1.4, "do": "pound"}])], camera=cam(0.5))
f.shot(7, sky="sea", set=SEA + [MANDARA], cast=[DEVA(0.27, "right", [{"t": 1.2, "do": "startle"}]), ASURA(0.73, "left", [{"t": 1.4, "do": "startle"}])],
       camera=cam(0.5, 0.65, 0.03, "sink"))
f.shot(8, sky="kshir", set=SEA + [MANDARA, {"piece": "sunrise", "x": 0.5, "y": 0.72}], sfx=[{"t": 0.4, "kind": "conch"}],
       camera=cam(0.5, 0.5, 0.04, "rise"))
f.shot(9, sky="storm", set=SEA + [{"piece": "smoke", "x": 0.5}, {"piece": "clouds", "count": 4, "dark": True}],
       cast=[DEVA(0.25), ASURA(0.78)], sfx=[{"t": 0.2, "kind": "conch_dark"}], camera=cam(0.5, 0.4))
f.shot(10, sky="ember", set=SEA + [{"piece": "smoke", "x": 0.5}], cast=[DEVA(0.3, "right", [{"t": 0.6, "do": "startle"}]), ASURA(0.75, "left", [{"t": 0.9, "do": "startle"}])],
       camera=cam(0.5))
f.shot(11, sky="kailash", set=KAIL, cast=[SHIVA(pose="meditate", x=0.6), c("parvati", "parvati", 0.85, "left", None, None, y=0.8, scale=0.8),
       DEVA(0.2, "right", [{"t": 1.0, "do": "bow"}])], transition="glide", camera=cam(0.5))
f.shot(12, sky="kailash", set=KAIL, cast=[SHIVA(x=0.4), c("parvati", "parvati", 0.72, "left", None, [{"t": 1.0, "do": "nod"}], y=0.8, scale=0.8)],
       camera=cam(0.55))
f.shot(13, sky="kailash", set=KAIL + [{"piece": "smoke", "x": 0.5}], cast=[SHIVA([{"t": 1.0, "do": "raise_arm"}])], transition="slit",
       sfx=[{"t": 0.1, "kind": "conch_dark"}], camera=cam(0.5, 0.4, 0.05), thumb=True)
f.shot(14, sky="kailash", set=KAIL, cast=[SHIVA([{"t": 1.5, "do": "close_eyes", "dur": 1}])], transition="dissolve", camera=cam(0.5, 0.3, 0.06))
f.shot(15, sky="kailash", set=KAIL + [{"piece": "stars"}], cast=[c("shivd", "shiva", 0.5, "right", {"pose": "darshan"}, None, y=0.82, scale=0.9)],
       transition="dissolve", sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.45))
f.shot(16, sky="kshir", set=SEA + [{"piece": "flowers", "count": 12}], cast=[
       c("lakshmi", "lakshmi", 0.3, "right", None, [{"t": 0.5, "do": "walk", "to": 0.42, "dur": 2}, {"t": 3.0, "do": "offer"}], y=0.72, scale=0.8),
       c("vishnu", "vishnu", 0.72, "left", None, None, y=0.72, scale=0.82)], transition="glide", camera=cam(0.55))
f.shot(17, sky="dawn", set=SEA + [{"piece": "sunrise", "x": 0.5, "y": 0.5}], cast=[c("dhanvantari", "sage", 0.5, "right", {"held": "kalash", "color": "cream"},
       [{"t": 0.4, "do": "enter_rise"}], scale=0.85)], camera=cam(0.5))
f.shot(18, sky="dusk", set=SEA, cast=[ASURA(0.4, "left", [{"t": 0.5, "do": "walk", "to": 0.2, "dur": 2}], i="asura"),
       c("mohini", "mohini", 0.82, "left", None, [{"t": 2.4, "do": "enter_fade"}], y=0.72, scale=0.82)], camera=cam(0.5))
f.shot(19, sky="dusk", set=SEA + [{"piece": "lamp", "x": 0.5}], cast=[DEVA(0.12), DEVA(0.26, i="deva2"), ASURA(0.74, i="asura2"), ASURA(0.88),
       c("mohini", "mohini", 0.5, "right", None, [{"t": 0.6, "do": "offer"}], y=0.72, scale=0.82)], camera=cam(0.5))
f.shot(20, sky="dawn", set=SEA + [{"piece": "sunrise", "x": 0.8}], cast=[DEVA(0.22, "right", [{"t": 1.0, "do": "bow"}]),
       c("mohini", "mohini", 0.52, "left", None, [{"t": 0.6, "do": "offer"}], y=0.72, scale=0.82)], camera=cam(0.4))
f.shot(21, sky="kailash", set=KAIL, cast=[SHIVA(pose="meditate")], transition="glide", camera=cam(0.5, 0.6))
f.shot(22, sky="kailash", set=KAIL, cast=[SHIVA(pose="meditate"), c("nandi", "nandi", 0.84, "left", None, None, y=0.8, scale=0.62)],
       transition="dissolve", camera=cam(0.6, 0.6, 0.03, "pull"))
f.shot(23, sky="kailash", set=KAIL + [{"piece": "flowers", "count": 12}], cast=[c("shivd", "shiva", 0.5, "right", {"pose": "darshan"}, [{"t": 0.3, "do": "bless"}], y=0.82, scale=0.9)],
       sfx=[{"t": 0.2, "kind": "conch"}], camera=cam(0.5, 0.45))
f.save("Samudra Manthan")
