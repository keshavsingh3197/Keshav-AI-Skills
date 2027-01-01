"""Build an episode_plan.json from a compact spec (same schema as the hand-written plans)."""
import json, sys, os

import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths
ROOT = paths.EPISODES
OUTRO = "scenes/ep01_jijaji/place - Meme Laugh Outro.png"
SLOTS3 = [(215, 1465), (540, 1460), (865, 1455)]  # centred (was 300/620/920, which left the right edge empty)
SLOTS2 = [(350, 1470), (730, 1458)]  # centred on 540 (was 380/740, midpoint 560 = 20 px right) and 380 px apart
THUMB3 = [(800, 620), (1000, 560), (1190, 530)]
THUMB2 = [(820, 650), (1110, 610)]
SIZES = [94, 92, 88]
ACTOR_SCALE = {1: 1.18, 2: 1.12, 3: 1.06}  # 3 actors: centred slots, 325 px apart, room for a little growth


def build(spec):
    d = spec["dir"]; n = spec["n"]; tag = f"EP-{n}"
    cast = spec["cast"]; colors = {k: v[3] for k, v in cast.items()}
    badges = {k: v[2] for k, v in cast.items()}
    caps = []
    for s, e, who, text in spec["captions"]:
        if who == "outro":
            caps.append({"start": s, "end": e, "speaker": "outro", "badge": "कॉमेडी क्लाइमेक्स 😂", "color": "#eab308", "text": text})
        else:
            caps.append({"start": s, "end": e, "speaker": who, "badge": badges[who], "color": colors[who], "text": text})
    acts = []
    scenes = {"main": spec["scene"], "outro": OUTRO}
    for a in spec["acts"]:
        # optional per-act scene change ("bg": "<scene path>"), so long stories move between places
        bg = "main"
        if a.get("bg") and a["bg"] != spec["scene"]:
            bg = next((k for k, v in scenes.items() if v == a["bg"]), None) or f"s{len(scenes)}"
            scenes[bg] = a["bg"]
        ids = a["who"]; slots = SLOTS3 if len(ids) == 3 else SLOTS2 if len(ids) == 2 else [(540, 1465)]
        actors = []
        for (aid, mood, smood, gest, sgest), (x, y) in zip(ids, slots):
            role = cast[aid][1]
            h = 540 if role == "tree-kid" else 620 if role in ("woman", "elder") else 690 if aid == "naveen" else 645
            # fewer actors = more room: grow them so faces read on a phone (QA sheets showed tiny figures under empty sky)
            h = int(h * (ACTOR_SCALE.get(len(ids), 1.0)))
            turn = 0.85 if x < 540 else -0.85
            if len(ids) == 1: turn = 0.0
            actors.append({"id": aid, "x": x, "y": y, "h": h, "turn": turn, "mood": mood, "speakMood": smood, "gesture": gest, "speakGesture": sgest})
        act = {"start": a["t"][0], "end": a["t"][1], "bg": bg, "zoom0": a.get("z", [1.02, 1.11])[0], "zoom1": a.get("z", [1.02, 1.11])[1],
               "pan0": a.get("p", [-0.05, 0.05])[0], "pan1": a.get("p", [-0.05, 0.05])[1], "actors": actors}
        for k in ("shake", "speedlines", "hearts"):
            if k in a: act[k] = a[k]
        act["stickers"] = [{"id": sid, "t0": t0, "t1": t1, "tilt": -3 if i % 2 == 0 else 3} for i, (sid, t0, t1) in enumerate(a.get("stk", []))]
        acts.append(act)
    last = caps[-1]
    # Punchline marker: add_sfx.py times badum/laugh and its "clean punchline" rule from this act's start. It is never
    # drawn (the last story act covers it), which is right: the meme picture is realistic art and clashes with the toons.
    acts.append({"start": last["start"], "end": round(last["end"] + 4, 2), "bg": "outro", "zoom0": 1.0, "zoom1": 1.09, "pan0": 0, "pan1": 0, "actors": []})
    th = spec["thumb"]; tids = th["actors"]; tslots = THUMB3 if len(tids) == 3 else THUMB2
    tactors = []
    for (aid, mood, gest), (x, h) in zip(tids, tslots):
        role = cast[aid][1]
        if role == "tree-kid": h = int(h * 0.8)
        tactors.append({"id": aid, "x": x, "y": 775 if aid == "naveen" else 765, "h": h, "turn": 0.85 if aid == "naveen" else -0.85, "mood": mood, "gesture": gest})
    tactors.reverse()  # draw right-most first, Naveen last (on top)
    plan = {
        "ep_dir": os.path.join(ROOT, d), "slug": spec["slug"], "ep_tag": tag,
        "top_banner_text": spec["banner"], "output_base_name": spec["base"],
        "scenes": scenes,
        "cast": {k: {"name": v[0], "role": v[1], "look": v[4]} for k, v in cast.items()},
        "captions": caps,
        "stickers": spec["stickers"],
        "acts": acts,
        "thumbnail": {"bg": spec["scene"], "pill": f"🔥 वायरल 2D कॉमेडी {tag}",
                      "lines": [{"text": t, "size": SIZES[i], "color": ["#ffffff", "#fde047", "#fb923c"][i]} for i, t in enumerate(th["lines"])],
                      "bottom_badge": th["badge"], "actors": tactors},
        "seo": {"title": spec["title"], "description": spec["desc"].replace("{TAG}", tag), "tags": spec["tags"],
                "categoryId": "23", "projectId": f"mrnaveen-2d-ep{n}"},
    }
    assert len(plan["seo"]["title"]) <= 100, spec["title"]
    for i in range(1, len(caps)):
        assert caps[i]["start"] >= caps[i - 1]["end"], (d, i)
    out = os.path.join(ROOT, d, "storyboard", "episode_plan.json")
    json.dump(plan, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    # story-specific real sounds (phone ring, sad trombone, gasp...): spec "sfx": [[kind, t, length_s?, gain_db?]]
    extra = os.path.join(ROOT, d, "storyboard", "sfx_extra.json")
    if spec.get("sfx"):
        rows = [{"kind": k, "t0": t, "t1": round(t + (r[0] if r else 1.5), 2), "gain": (r[1] if len(r) > 1 else -14)}
                for k, t, *r in spec["sfx"]]
        json.dump(rows, open(extra, "w", encoding="utf-8"), indent=1)
    elif os.path.exists(extra):
        os.remove(extra)  # spec no longer asks for extras: don't keep stale ones
    print("wrote", out, len(caps), "captions")


if __name__ == "__main__":
    for path in sys.argv[1:]:
        data = json.load(open(path, encoding="utf-8"))
        for spec in (data if isinstance(data, list) else [data]):
            build(spec)
