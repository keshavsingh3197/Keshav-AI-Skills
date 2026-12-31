"""Builds plan.json for the Govardhan katha (16:9, voice 135.2 s). Run: python -I -X utf8 make_plan.py"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
cards = json.load(open(os.path.join(HERE, "captions.json"), encoding="utf-8"))
cards = cards["cards"] if isinstance(cards, dict) else cards

GOPA = {"costume": "dhoti", "headwear": "turban", "held": "staff", "beard": "none", "color": "ochre"}
GOPA2 = {"costume": "dhoti", "headwear": "turban", "held": "none", "beard": "short", "color": "terracotta"}
GOPI = {"color": "teal"}
NAND = {"costume": "robe", "headwear": "turban", "beard": "full", "color": "cream", "held": "staff"}
YASHODA = {"color": "oxblood"}
K = {"held": "none"}                               # Krishna standing, flute at the lips by default
KL = {"pose": "lift", "held": "mountain"}          # Krishna holding Govardhan on one hand
KS = 0.86                                          # Kanha is a boy of seven: a little smaller than the elders


def cam(x, y=0.55, amt=0.03, move="push"):
    return {"move": move, "amount": amt, "focus": [x, y]}


def c(id_, type_, x, facing="right", opts=None, actions=None, **kw):
    d = {"id": id_, "type": type_, "x": x, "facing": facing}
    if opts:
        d["opts"] = opts
    if actions:
        d["actions"] = actions
    d.update(kw)
    return d


GOV = [{"piece": "mountain", "x": 0.62, "y": 0.6, "scale": 1.15, "tone": "#3f5a33"}, {"piece": "hills", "amp": 160, "y": 0.6, "tone": "#34482c"}]
BRAJ = [{"piece": "hills"}, {"piece": "banyan", "x": 0.1}, {"piece": "hut", "x": 0.86}, {"piece": "foreground", "kind": "grass"}]
STORM_SET = lambda flashes: [{"piece": "hills"}, {"piece": "clouds", "count": 4, "dark": True},
                             {"piece": "storm", "lightning": flashes}, {"piece": "foreground", "kind": "grass"}]

shots = [
    # 1 hook: the seven-year-old holding the mountain
    dict(id="s01", start=0, end=6.45, sky="night", transition_in="curtain_open",
         set=STORM_SET([2.6]), title={"hindi": "गोवर्धन लीला"},
         cast=[c("kl", "krishna", 0.5, "right", KL, scale=KS), c("g1", "villager", 0.24, "right", GOPA, scale=0.9),
               c("cow1", "bull", 0.78, "left", scale=0.7)],
         camera=cam(0.5, 0.4, 0.04)),
    # 2 Vraja prepares Indra's yajna
    dict(id="s02", start=6.45, end=11.2, sky="amber", transition_in="glide",
         set=BRAJ + [{"piece": "lamp", "x": 0.5}], title={"hindi": "ब्रज"},
         cast=[c("g1", "villager", 0.28, "right", GOPA), c("gopi", "woman", 0.66, "left", GOPI)],
         camera=cam(0.5)),
    # 3 Nanda Baba: Indra gives the rain
    dict(id="s03", start=11.2, end=18.1, sky="amber", transition_in="cut",
         set=BRAJ,
         cast=[c("nand", "villager", 0.32, "right", NAND, [{"t": 0.6, "do": "speak"}, {"t": 2.6, "do": "point"}]),
               c("k", "krishna", 0.66, "left", K, scale=KS)],
         camera=cam(0.32)),
    # 4 Kanha: cows, brahmanas and Govardhan are our life
    dict(id="s04", start=18.1, end=23.45, sky="amber", transition_in="cut",
         set=BRAJ,
         cast=[c("k", "krishna", 0.5, "left", K, [{"t": 0.5, "do": "speak"}, {"t": 4.0, "do": "point"}], scale=KS),
               c("nand", "villager", 0.24, "right", NAND), c("cow1", "bull", 0.7, "left", scale=0.7),
               c("brahman", "sage", 0.9, "left")],
         camera=cam(0.5)),
    dict(id="s04b", start=23.45, end=27.7, sky="amber", transition_in="cut",
         set=[*GOV, {"piece": "foreground", "kind": "grass"}],
         cast=[c("k", "krishna", 0.4, "right", K, [{"t": 0.4, "do": "point"}], scale=KS)],
         camera=cam(0.6, 0.4, 0.04)),
    # 5 worship them with these offerings
    dict(id="s05", start=27.7, end=31.8, sky="amber", transition_in="dissolve",
         set=[*GOV, {"piece": "foreground", "kind": "grass"}],
         cast=[c("k", "krishna", 0.5, "left", K, scale=KS), c("nand", "villager", 0.24, "right", NAND, [{"t": 1.6, "do": "nod"}]),
               c("cow1", "bull", 0.8, "left", scale=0.7)],
         camera=cam(0.3)),
    # 6 the offerings and the parikrama of Govardhan
    dict(id="s06", start=31.8, end=40.65, sky="dusk", transition_in="glide",
         set=[*GOV, {"piece": "flowers", "count": 16, "x0": 0.05, "x1": 0.95},
              {"piece": "foreground", "kind": "grass"}],
         cast=[c("g1", "villager", -0.1, "right", GOPA, [{"t": 0.3, "do": "walk", "to": 0.22, "dur": 3}]),
               c("gopi", "woman", 1.1, "left", GOPI, [{"t": 0.8, "do": "walk", "to": 0.78, "dur": 3}, {"t": 4.5, "do": "bow"}]),
               c("cow1", "bull", 0.36, "right", scale=0.65)],
         camera=cam(0.5, 0.45),
         sfx=[{"t": 4.2, "kind": "bansuri", "end": 8.4}]),
    # 7 the yajna stopped, Indra grew angry
    dict(id="s07", start=40.65, end=44.95, sky="dusk", transition_in="cut",
         set=[{"piece": "hills"}, {"piece": "clouds", "count": 5, "dark": True}, {"piece": "storm", "lightning": [1.4], "count": 0}],
         cast=[], camera=cam(0.5, 0.25, 0.04, "rise"),
         sfx=[{"t": 0.1, "kind": "conch_dark"}]),
    # 8 the samvartaka clouds over Vraja
    dict(id="s08", start=44.95, end=50.15, sky="night", transition_in="dissolve",
         set=BRAJ[:3] + [{"piece": "clouds", "count": 6, "dark": True}, {"piece": "rain", "lightning": [3.4]}],
         cast=[c("g1", "villager", 0.42, "right", GOPA, [{"t": 3.5, "do": "startle"}])],
         camera=cam(0.5, 0.3)),
    # 9 rain, hail, lightning, wind
    dict(id="s09", start=50.15, end=58.75, sky="night", transition_in="cut",
         set=STORM_SET([0.9, 3.8, 6.6]) + [{"piece": "hut", "x": 0.86}],
         cast=[c("g1", "villager", 0.3, "right", GOPA, [{"t": 1.0, "do": "startle"}]),
               c("gopi", "woman", 0.55, "left", GOPI, [{"t": 4.0, "do": "startle"}]),
               c("cow1", "bull", 0.14, "right", scale=0.65)],
         camera=cam(0.45, 0.5, 0.02, "pan_right")),
    # 10 all come to Kanha for shelter
    dict(id="s10", start=58.75, end=65.85, sky="night", transition_in="cut",
         set=STORM_SET([5.2]),
         cast=[c("k", "krishna", 0.74, "left", K, scale=KS),
               c("g1", "villager", -0.1, "right", GOPA, [{"t": 0.3, "do": "walk", "to": 0.3, "dur": 2.6}, {"t": 4.0, "do": "bow"}]),
               c("gopi", "woman", -0.1, "right", GOPI, [{"t": 1.0, "do": "walk", "to": 0.48, "dur": 2.6}, {"t": 4.4, "do": "bow"}]),
               c("cow1", "bull", 0.12, "right", scale=0.6)],
         camera=cam(0.6)),
    # 11 Kanha: their protection is my vow
    dict(id="s11", start=65.85, end=73.3, sky="night", transition_in="dissolve",
         set=STORM_SET([3.4]),
         cast=[c("k", "krishna", 0.5, "right", K, [{"t": 4.7, "do": "bless"}], scale=KS)],
         camera=cam(0.5, 0.42, 0.05)),
    # 12 THE TURN: he lifts Govardhan with one hand
    dict(id="s12", start=73.3, end=79.75, sky="night", transition_in="slit",
         set=STORM_SET([0.5]),
         cast=[c("kl", "krishna", 0.5, "right", KL, scale=KS),
               c("g1", "villager", 0.22, "right", GOPA, [{"t": 1.4, "do": "raise_arm"}]),
               c("gopi", "woman", 0.78, "left", GOPI, [{"t": 1.8, "do": "raise_arm"}])],
         camera=cam(0.5, 0.35, 0.04, "rise"),
         sfx=[{"t": 0.0, "kind": "conch"}]),
    # 13 as a child lifts a mushroom
    dict(id="s13", start=79.75, end=83.9, sky="night", transition_in="dissolve",
         set=STORM_SET([]),
         cast=[c("kl", "krishna", 0.5, "right", KL, scale=KS)],
         camera=cam(0.5, 0.3, 0.06)),
    # 14 everyone comes under the mountain
    dict(id="s14", start=83.9, end=90.25, sky="night", transition_in="cut",
         set=STORM_SET([4.6]),
         cast=[c("kl", "krishna", 0.5, "right", KL, scale=KS),
               c("g1", "villager", -0.1, "right", GOPA, [{"t": 0.2, "do": "walk", "to": 0.3, "dur": 2.4}]),
               c("nand", "villager", -0.1, "right", NAND, [{"t": 1.0, "do": "walk", "to": 0.17, "dur": 2.4}]),
               c("gopi", "woman", 1.1, "left", GOPI, [{"t": 0.6, "do": "walk", "to": 0.68, "dur": 2.4}]),
               c("cow1", "bull", 1.2, "left", actions=[{"t": 1.2, "do": "walk", "to": 0.84, "dur": 2.6}], scale=0.6)],
         camera=cam(0.5, 0.45)),
    # 15 seven days, seven nights
    dict(id="s15", start=90.25, end=97.45, sky="night", transition_in="dissolve",
         set=[{"piece": "hills"}, {"piece": "stars"}, {"piece": "rain"}, {"piece": "foreground", "kind": "grass"}],
         cast=[c("kl", "krishna", 0.5, "right", KL, scale=KS), c("nand", "villager", 0.24, "right", NAND, [{"t": 3.6, "do": "bow"}]),
               c("gopi", "woman", 0.76, "left", GOPI)],
         camera=cam(0.5, 0.4, 0.03)),
    # 16 Indra's pride breaks; the clouds go back
    dict(id="s16", start=97.45, end=103.15, sky="dawn", transition_in="dissolve",
         set=[{"piece": "hills"}, {"piece": "sunrise", "x": 0.78}, {"piece": "clouds", "count": 2}, {"piece": "birds", "count": 4},
              {"piece": "foreground", "kind": "grass"}],
         cast=[c("kl", "krishna", 0.5, "right", KL, scale=KS)],
         camera=cam(0.6, 0.35, 0.03, "rise")),
    # 17 the rain stops; Govardhan set back in its place
    dict(id="s17", start=103.15, end=109.85, sky="amber", transition_in="glide",
         set=[*GOV, {"piece": "sun", "hang": True, "x": 0.8, "y": 0.15},
              {"piece": "foreground", "kind": "grass"}],
         cast=[c("k", "krishna", 0.5, "right", K, [{"t": 2.0, "do": "lower_arm"}], scale=KS),
               c("g1", "villager", 0.2, "right", GOPA), c("cow1", "bull", 0.8, "left", scale=0.65)],
         camera=cam(0.5, 0.45),
         sfx=[{"t": 3.0, "kind": "bansuri", "end": 6.4}]),
    # 18 Yashoda Maiya and Nanda Baba embrace him; flowers from the devas
    dict(id="s18", start=109.85, end=117.85, sky="amber", transition_in="cut",
         set=BRAJ + [{"piece": "flowers", "count": 20, "x0": 0.05, "x1": 0.95}],
         cast=[c("nand", "villager", 0.3, "right", NAND, [{"t": 1.5, "do": "raise_arm"}]),
               c("k", "krishna", 0.5, "right", K, scale=KS),
               c("yashoda", "woman", 0.66, "left", YASHODA, [{"t": 1.0, "do": "walk", "to": 0.64, "dur": 1.2}])],
         camera=cam(0.5),
         sfx=[{"t": 5.5, "kind": "bell"}]),
    # 19 the Gita: yogakshemam vahamyaham (darshan)
    dict(id="s19", start=117.85, end=124.5, sky="dawn", transition_in="dissolve",
         set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "hills"}, {"piece": "foreground", "kind": "grass"}],
         cast=[c("kd", "krishna", 0.5, "right", {"pose": "darshan"})],
         camera=cam(0.5, 0.4, 0.03),
         sfx=[{"t": 0.2, "kind": "conch"}]),
    # 20 those who worship me with undivided bhav
    dict(id="s20", start=124.5, end=128.3, sky="dawn", transition_in="dissolve",
         set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "hills"}, {"piece": "foreground", "kind": "grass"}],
         cast=[c("kd", "krishna", 0.5, "right", {"pose": "darshan"}),
               c("g1", "villager", 0.2, "right", {**GOPA, "held": "none"}, [{"t": 1.0, "do": "pranam"}]),
               c("gopi", "woman", 0.8, "left", {**GOPI, "held": "none"}, [{"t": 1.3, "do": "pranam"}])],
         camera=cam(0.5, 0.45),
         sfx=[{"t": 3.0, "kind": "bell"}]),
    dict(id="s20b", start=128.3, end=132.0, sky="dawn", transition_in="dissolve",
         set=[{"piece": "sunrise", "x": 0.5, "y": 0.42}, {"piece": "hills"}, {"piece": "foreground", "kind": "grass"}],
         cast=[c("kd", "krishna", 0.5, "right", {"pose": "darshan"})],
         camera=cam(0.5, 0.35, 0.05)),
    # 21 Jai Shri Krishna, the curtain
    dict(id="s21", start=132.0, end=137.6, sky="dusk", transition_in="glide",
         set=[*GOV, {"piece": "foreground", "kind": "grass"}],
         cast=[c("k", "krishna", 0.5, "right", K, scale=KS)],
         camera=cam(0.5, 0.45)),
]

plan = {"title": "Shri Krishna and Govardhan", "format": "16x9", "fps": 30, "duration": 137.6,
        "captions": {"mode": "hindi", "cards": cards}, "shots": shots,
        "sfx": {"swap": {"title": "sitar"}},
        "end": {"type": "curtain_close", "cta": "@omkarshivbhakti"}}
with open(os.path.join(HERE, "plan.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(plan, f, ensure_ascii=False, indent=1)
print("plan.json:", len(shots), "shots")
