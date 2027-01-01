"""Plan helper for Rangmanch katha films: shots are written per script line; times come from voice/words.json.

    from kplan import Film, c
    f = Film(__file__)
    f.shot(1, sky="night", set=[...], cast=[c("k", "krishna", .5)], transition="curtain_open", title={"hindi": "..."})
    f.shot(4, upto="ब्राह्मण", ...)   # first part of line 4, up to (not incl.) that word
    f.shot(4, ...)                    # the rest of line 4
    f.shot((5, 6), ...)               # lines 5-6 in one shot
    f.save()

Format: 16x9 when the voice runs over 120 s, else 9x16 (the user's rule). Shots longer than 6.8 s with no big action
are split in two automatically (a dissolve with a slightly different camera), so check_plan's 7 s rule holds.
"""
import json
import os

BIG = {"walk", "rear", "strike", "enter_rise", "enter_drop", "exit_fade", "kneel", "bow", "stand", "trunk_swing",
       "raise_arm", "fly", "throw", "sit_up", "draw_bow", "release", "drop_ring", "plant", "offer", "bless", "startle",
       "stagger", "charge", "pound", "enter_fade", "roar"}
CTA = "@omkarshivbhakti"


def c(id_, type_, x, facing="right", opts=None, actions=None, **kw):
    d = {"id": id_, "type": type_, "x": x, "facing": facing}
    if opts:
        d["opts"] = opts
    if actions:
        d["actions"] = actions
    d.update(kw)
    return d


def cam(x=0.5, y=0.5, amt=0.03, move="push"):
    return {"move": move, "amount": amt, "focus": [x, y]}


class Film:
    def __init__(self, plan_file):
        self.dir = os.path.dirname(os.path.abspath(plan_file))
        wp = os.path.join(self.dir, "voice", "words.json")
        self.estimated = not os.path.exists(wp)  # no voice yet: plan on est_timing.py's estimate
        if self.estimated:
            wp = os.path.join(self.dir, "voice", "est_words.json")
        w = json.load(open(wp, encoding="utf-8"))
        self.lines = w["lines"]
        self.words = w["words"]
        self.voice_end = float(w.get("duration") or self.lines[-1]["end"])
        self.format = "16x9" if self.voice_end + 2.4 > 120 else "9x16"  # final film = voice + 2.4 s curtain
        cp = os.path.join(self.dir, "captions.json")
        cards = json.load(open(cp, encoding="utf-8")) if os.path.exists(cp) else {"cards": []}
        self.cards = cards["cards"] if isinstance(cards, dict) else cards
        self.specs = []
        self.places = {}
        self.thumb_spec = None

    # --- timing -----------------------------------------------------------------------------------
    def _line(self, n):
        return self.lines[n - 1]

    def _boundary_after(self, n):  # midpoint of the gap after line n
        if n >= len(self.lines):
            return None
        return round((self._line(n)["end"] + self._line(n + 1)["start"]) / 2, 2)

    def _word_start(self, n, word):
        L = self._line(n)
        for wd in self.words:
            if L["start"] - 0.01 <= wd["start"] <= L["end"] + 0.01 and wd["w"].strip("।,.!?") == word.strip("।,.!?"):
                return round(wd["start"] - 0.05, 2)
        raise SystemExit(f"word {word!r} not found in line {n}: {L['text']}")

    # --- shots ------------------------------------------------------------------------------------
    # --- places: plan where the story happens BEFORE the shots (scene plan) -------------------------
    def place(self, key, name, sky, set, granth=None):
        """One place of the story (Kedarnath, Kubera's Alaka, the Yamuna bank at dusk): its own sky and backdrop.
        name = the place as the text names it; granth = where the text sets it. Shots use place=key."""
        self.places[key] = {"name": name, "sky": sky, "set": set, **({"granth": granth} if granth else {})}
        return key

    def shot(self, line, upto=None, sky=None, set=None, cast=None, transition="cut", camera=None, title=None,
             sfx=None, thumb=False, place=None, add=None):
        a, b = (line, line) if isinstance(line, int) else line
        if place is not None:
            if place not in self.places:
                raise SystemExit(f"shot {line}: place {place!r} not planned; add f.place({place!r}, ...) first")
            P = self.places[place]
            sky = sky or P["sky"]
            set = (set if set is not None else json.loads(json.dumps(P["set"]))) + (add or [])
        elif add:
            set = (set or []) + add
        self.specs.append(dict(a=a, b=b, upto=(b, upto) if upto else None, sky=sky or "amber", set=set or [],
                               cast=cast or [], transition=transition, camera=camera or cam(), title=title,
                               sfx=sfx or [], thumb=thumb, place=place))

    def save(self, title="katha", music_start=0):
        shots, t = [], 0.0
        total = round(self.voice_end + 2.4, 2)
        for i, s in enumerate(self.specs):
            if s["upto"]:
                end = self._word_start(*s["upto"])
            elif i == len(self.specs) - 1:
                end = total
            else:
                end = self._boundary_after(s["b"])
                nxt = self.specs[i + 1]
                if nxt["a"] == s["b"] and nxt["upto"] is None and s["a"] == s["b"] and False:
                    pass
            if i == len(self.specs) - 1:
                end = total
            sid = f"s{i + 1:02d}"
            shot = {"id": sid, "start": round(t, 2), "end": round(end, 2), "sky": s["sky"],
                    "transition_in": "curtain_open" if i == 0 else s["transition"],
                    "set": s["set"], "cast": s["cast"], "camera": s["camera"]}
            shot["lines"] = [s["a"], s["b"]]
            if s["upto"]:
                shot["upto"] = s["upto"][1]          # this shot speaks its last line only up to this word
            elif i and self.specs[i - 1]["upto"] and self.specs[i - 1]["b"] == s["a"]:
                shot["from"] = self.specs[i - 1]["upto"][1]   # and this one goes on from that word
            if s.get("place"):
                shot["place"] = s["place"]
            if s["title"]:
                shot["title"] = s["title"]
            if s["sfx"]:
                shot["sfx"] = s["sfx"]
            if s["thumb"]:
                self.thumb_spec = shot
            shots.extend(self._split(shot))
            t = end
        # The engine builds a figure once per id and reuses it, so a figure whose look (opts) changes between
        # shots (Hanuman with and without the mountain) needs its own id for each look.
        looks = {}
        for sh in shots:
            for cm in sh.get("cast", []):
                key = json.dumps(cm.get("opts") or {}, sort_keys=True)
                seen = looks.setdefault(cm["id"], [])
                if key not in seen:
                    seen.append(key)
                n = seen.index(key)
                if n:
                    cm["id"] = f"{cm['id']}_{n + 1}"
        plan = {"title": title, "format": self.format, "fps": 30, "duration": total,
                "captions": {"mode": "hindi", "cards": self.cards}, "shots": shots,
                "sfx": {"swap": {"title": "sitar"}, "drop": ["fire_crackle"]},  # no fire sound file yet
                "end": {"type": "curtain_close", "cta": CTA}, "estimated_timing": self.estimated}
        if self.places:
            plan["places"] = self.places
        with open(os.path.join(self.dir, "plan.json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(plan, f, ensure_ascii=False, indent=1)
        if self.thumb_spec:
            ts = json.loads(json.dumps(self.thumb_spec))
            if self.format == "16x9":  # the plate sits on the left: keep figures off it
                ts["cast"] = [cm for cm in ts["cast"] if cm["x"] >= 0.42]
                for cm in ts["cast"]:  # big figures near the middle still overlap the plate's right edge
                    if cm["x"] < 0.62:
                        cm["x"] = 0.64
            for cm in ts["cast"]:
                cm["actions"] = [a for a in cm.get("actions", []) if a["do"] in ("raise_arm", "bless")][:1]
                for a in cm["actions"]:
                    a["t"] = 0
            ts.update(start=0, end=2, transition_in="cut", camera={"move": "none"})
            ts.pop("sfx", None)
            ts["title"] = self.thumb_title
            tp = {"title": "thumb", "format": self.format, "fps": 30, "duration": 2,
                  "captions": {"mode": "none", "cards": []}, "shots": [ts], "end": {"type": "none"}}
            os.makedirs(os.path.join(self.dir, "youtube_pack"), exist_ok=True)
            with open(os.path.join(self.dir, "youtube_pack", "thumb.plan.json"), "w", encoding="utf-8", newline="\n") as f:
                json.dump(tp, f, ensure_ascii=False, indent=1)
        print(f"plan.json: {len(shots)} shots, {total:.1f} s, format {self.format}")

    thumb_title = None

    def thumb(self, hindi, x=None, y=None, scale=None):
        fmt = self.format
        self.thumb_title = {"hindi": hindi, "x": x if x is not None else (0.26 if fmt == "16x9" else 0.5),
                            "y": y if y is not None else (0.2 if fmt == "16x9" else 0.17),
                            "scale": scale or (1.9 if fmt == "16x9" else 1.5)}

    @staticmethod
    def _has_big(shot, t0, t1):
        for cm in shot["cast"]:
            for a in cm.get("actions", []):
                if a.get("do") in BIG and t0 + 0.3 < a["t"] < t1 - 0.3:
                    return True
        for p in shot["set"]:
            lt = p.get("lightning")
            if isinstance(lt, list) and any(t0 + 0.3 < x < t1 - 0.3 for x in lt):
                return True
        return False

    def _split(self, shot):
        dur = shot["end"] - shot["start"]
        if dur <= 6.8 or self._has_big(shot, 0, dur):
            return [shot]
        mid = round(shot["start"] + dur / 2, 2)
        # cut at the word start nearest the middle
        best = min((w["start"] for w in self.words if shot["start"] + 2 < w["start"] < shot["end"] - 2),
                   key=lambda s: abs(s - mid), default=mid)
        cut = round(best - 0.05, 2)
        a = json.loads(json.dumps(shot))
        b = json.loads(json.dumps(shot))
        a["end"] = cut
        b["start"] = cut
        b["id"] = shot["id"] + "b"
        b["transition_in"] = "dissolve"
        b.pop("title", None)
        cut_local = cut - shot["start"]
        for cm in b["cast"]:
            acts = []
            for ac in cm.get("actions", []):
                if ac["t"] >= cut_local:
                    acts.append(dict(ac, t=round(ac["t"] - cut_local, 2)))
            # settle any walk that already happened: put the figure where it walked to
            for ac in cm.get("actions", []):
                if ac["t"] < cut_local and ac.get("do") == "walk" and "to" in ac:
                    cm["x"] = ac["to"]
            cm["actions"] = acts
        for cm in a["cast"]:
            cm["actions"] = [ac for ac in cm.get("actions", []) if ac["t"] < cut_local]
        b["sfx"] = [dict(x, t=round(x["t"] - cut_local, 2)) for x in shot.get("sfx", []) if x["t"] >= cut_local]
        a["sfx"] = [x for x in shot.get("sfx", []) if x["t"] < cut_local]
        for s in (a, b):
            if not s["sfx"]:
                s.pop("sfx")
            for cm in s["cast"]:
                if not cm["actions"]:
                    cm.pop("actions")
        fx, fy = (shot.get("camera") or {}).get("focus", [0.5, 0.5])
        b["camera"] = {"move": "push", "amount": 0.05, "focus": [fx, max(0.3, fy - 0.08)]}
        return self._split(a) + self._split(b)
