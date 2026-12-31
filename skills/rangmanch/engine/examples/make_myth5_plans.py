# Builds the pack 5 test plans: lineup5 (every new figure, animal and the Shiva linga, standing) and motion5
# (walk, bless, bow, offer on the new cast; the fixes: Arjun empty-handed, a garland on anyone, Shiva's bless).
# Render both shapes: node render.mjs examples/lineup5.plan.json --stills --no-video [--size 16x9] --out out/x.mp4
import json, io, os
HERE = os.path.dirname(os.path.abspath(__file__))
def save(name, plan):
    io.open(os.path.join(HERE, name), 'w', encoding='utf-8').write(json.dumps(plan, indent=1, ensure_ascii=False))

def sheet(title, panels, dur=2.0, sky="bhor"):
    shots, t = [], 0.0
    for i, (sid, label, cast, extra) in enumerate(panels):
        s = {"id": sid, "start": round(t, 2), "end": round(t + dur, 2), "board": extra.pop("board", 1.0), "label": label, "sky": extra.pop("sky", sky),
             "transition_in": "curtain_open" if i == 0 else "cut", "camera": {"move": "none"}, "set": extra.pop("set", []),
             "cast": [{"id": f"{sid}_{j}", "y": .76, "x": .5, "facing": "right", **c} for j, c in enumerate(cast)]}
        shots.append(s); t += dur
    return {"title": title, "format": "9x16", "fps": 30, "duration": round(t, 2), "captions": {"mode": "none", "cards": []}, "shots": shots, "end": {"type": "none"}}

L = [("brahma", "Brahma", [{"type": "brahma", "scale": 1.12}], {}),
     ("brahma_hamsa", "Brahma on his hamsa", [{"type": "brahma", "rides": "hamsa", "x": .52}], {}),
     ("narad", "Narad Muni", [{"type": "narad", "scale": 1.12}], {}),
     ("indra", "Indra", [{"type": "indra", "scale": 1.12}], {}),
     ("indra_airavata", "Indra on Airavata", [{"type": "indra", "rides": "airavata", "x": .5}], {}),
     ("kamdev_rati", "Kamdev and Rati", [{"type": "kamdev", "x": .3}, {"type": "rati", "x": .72, "facing": "left"}], {}),
     ("balaram", "Balaram", [{"type": "balaram", "scale": 1.1}], {}),
     ("yashoda", "Yashoda", [{"type": "yashoda", "scale": 1.15}], {}),
     ("kirata", "Kirata and Shiva-Kirata", [{"type": "kirata", "x": .28}, {"type": "kirata_shiva", "x": .72, "facing": "left"}], {}),
     ("cow_calf", "Cow and calf", [{"type": "cow", "x": .42, "scale": .8}, {"type": "calf", "x": .8, "scale": .9, "facing": "left"}], {}),
     ("cows", "Brown and spotted cows", [{"type": "cow", "x": .3, "y": .72, "scale": .62, "opts": {"coat": "brown"}}, {"type": "cow", "x": .72, "y": .8, "scale": .62, "facing": "left", "opts": {"coat": "spotted"}}], {}),
     ("hamsa", "Hamsa", [{"type": "hamsa", "x": .48, "scale": .9}], {}),
     ("boar", "Boar (demon boar)", [{"type": "boar", "x": .5, "scale": 1.1}], {}),
     ("shivling", "Shivling", [{"type": "narad", "x": .22, "scale": .9}], {"set": [{"piece": "shivling", "x": .6, "y": .76}]}),
     ("shivling_bare", "Shivling, bare, glow", [], {"set": [{"piece": "shivling", "x": .45, "y": .76, "scale": 1.3, "offering": False, "glow": True, "spout": "left"}]}),
     ("elephants", "Elephant tusks 2 / white", [{"type": "elephant", "x": .5, "y": .66, "scale": .55, "opts": {"howdah": False, "tusks": 2}}, {"type": "elephant", "x": .5, "y": .86, "scale": .55, "opts": {"howdah": False, "tone": "white", "tusks": 0}}], {})]
save("lineup5.plan.json", sheet("pack 5 line-up", L))

M = [("walk", "walk: Brahma, Narad", [{"type": "brahma", "x": .2, "actions": [{"t": .1, "do": "walk", "to": .45, "dur": 1.8}]}, {"type": "narad", "x": .8, "facing": "left", "actions": [{"t": .1, "do": "walk", "to": .6, "dur": 1.8}]}], {"board": 1.1}),
     ("bless", "bless: Brahma, Indra", [{"type": "brahma", "x": .28, "actions": [{"t": .2, "do": "bless"}]}, {"type": "indra", "x": .74, "facing": "left", "actions": [{"t": .2, "do": "bless"}]}], {"board": 1.6}),
     ("bless2", "bless: Balaram, Yashoda", [{"type": "balaram", "x": .28, "actions": [{"t": .2, "do": "bless"}]}, {"type": "yashoda", "x": .74, "facing": "left", "actions": [{"t": .2, "do": "bless"}]}], {"board": 1.6}),
     ("bow", "bow: Kirata, Kamdev", [{"type": "kirata", "x": .2, "actions": [{"t": .2, "do": "bow"}]}, {"type": "kamdev", "x": .82, "facing": "left", "actions": [{"t": .2, "do": "bow"}]}], {"board": 1.2}),
     ("offer", "offer: Rati, Narad", [{"type": "rati", "x": .28, "actions": [{"t": .2, "do": "offer"}]}, {"type": "narad", "x": .74, "facing": "left", "actions": [{"t": .2, "do": "offer"}]}], {"board": 1.6}),
     ("pranam", "pranam at the linga", [{"type": "yashoda", "x": .22, "actions": [{"t": .2, "do": "pranam"}]}], {"board": 1.6, "set": [{"piece": "shivling", "x": .62, "y": .76}]}),
     ("cow_walk", "cow walks, calf follows", [{"type": "cow", "x": .2, "scale": .7, "actions": [{"t": .1, "do": "walk", "to": .55, "dur": 1.8}]}, {"type": "calf", "x": .05, "y": .8, "scale": .8, "actions": [{"t": .1, "do": "walk", "to": .3, "dur": 1.8}]}], {"board": 1.1}),
     ("shiva_bless", "Shiva bless (stand)", [{"type": "shiva", "x": .5, "scale": 1.12, "actions": [{"t": .2, "do": "bless", "dur": 1.0}]}], {"board": 1.6}),
     ("shiva_bless_pose", "Shiva bless (pose stand)", [{"type": "shiva", "x": .5, "scale": 1.12, "opts": {"pose": "stand"}, "actions": [{"t": .2, "do": "bless", "dur": 1.0}]}], {"board": 0.7}),
     ("kshiva_bless", "Kirata-Shiva bless", [{"type": "kirata_shiva", "x": .5, "scale": 1.12, "actions": [{"t": .2, "do": "bless"}]}], {"board": 1.6}),
     ("arjun_tapas", "Arjun held none; Kirata garland", [{"type": "arjun", "x": .28, "opts": {"held": "none"}}, {"type": "kirata_shiva", "x": .72, "facing": "left", "opts": {"garland": True}}], {}),
     ("garlands", "garland: man, kirata head", [{"type": "man", "x": .28, "opts": {"garland": True}}, {"type": "kirata", "x": .72, "facing": "left", "opts": {"garland": "head"}}], {})]
save("motion5.plan.json", sheet("pack 5 motion", M))
