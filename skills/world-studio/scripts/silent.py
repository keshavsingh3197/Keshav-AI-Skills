"""Silent comedy episodes (long 16:9 videos, no dialogue): an episode JSON of beats -> MP4 with real sounds and music.

    python silent.py <slug> --stills          # 8 layout stills spread over the episode (fast look)
    python silent.py <slug> --at 63.5         # one still at a time (seconds)
    python silent.py <slug>                   # full render, all CPU cores -> out/<slug>/episode.mp4, thumb.jpg, qa_sheet.jpg,
                                              #   schedule_meta.json, beats.txt (timeline with act times)
    python silent.py <slug> --remux           # redo only the sound (reuses out/<slug>/_video.mp4)

Beats run one after another; "with": true starts a beat together with the previous main beat. A beat can combine
several ops. Actor ops ("a": name): walk|run|tiptoe|sneak: x (+speed), pose, expr, move{x,y,rot,sx,sy}, jump{dx,h},
turn, cover, shake{amp,hz}, hide/show, fall: "back"|"front", getup, hatoff, hairdo, outfit{colour overrides}, squash,
cycle. Prop ops ("prop": name): set{...}, hold{a,hand,dx,dy,lock_y} (hands r_hand l_hand head head_top hip chest),
release, drop: y, throw{dx,h,to_y}, shake{amp,hz,param}, hide/show. Global: sfx (+gain, sfx_dur), cam{x,y,zoom},
camshake, fx{kind,x,y,...}, decal{...}, clean, card{title,sub}, insert, think (with "a": a thought bubble of
pictures from THOUGHTS over the actor's head; a list shows them in turn), music, wait, mark (chapter). "bg": true runs a
beat in the background without holding the story. Times in seconds, world units = px
of a 2600 x 1080 room. See episodes/s001_birthday_cake.json and references/silent_comedy.md.
"""
import argparse
import json
import math
import multiprocessing as mp
import os
import random
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audio   # noqa: E402
import props   # noqa: E402
import toon    # noqa: E402

SKILL = os.path.dirname(HERE)
FONT = os.path.join(SKILL, "assets", "fonts", "PoppinsDeva-Bold.ttf")
FW, FH = 1920, 1080
SS = 2                      # every frame is drawn at 2x and reduced: smooth edges
BG_SCALE = 3.0              # sets are drawn at 3x so close-ups stay sharp
FLOOR = props.FLOOR
toon.SS = 1                 # the frame is already supersampled


# ---------------------------------------------------------------- easing and tracks
def ease(kind, k):
    k = max(0.0, min(1.0, k))
    if kind == "linear":
        return k
    if kind == "in":
        return k * k
    if kind == "out":
        return 1 - (1 - k) ** 2
    if kind == "back":       # overshoot then settle
        c = 1.70158
        return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2
    if kind == "bounce":
        if k < 1 / 2.75:
            return 7.5625 * k * k
        if k < 2 / 2.75:
            k -= 1.5 / 2.75
            return 7.5625 * k * k + 0.75
        if k < 2.5 / 2.75:
            k -= 2.25 / 2.75
            return 7.5625 * k * k + 0.9375
        k -= 2.625 / 2.75
        return 7.5625 * k * k + 0.984375
    if kind == "step":
        return 1.0 if k >= 1 else 0.0
    return k * k * (3 - 2 * k)  # inout


class Track:
    def __init__(self, v0):
        self.keys = [(0.0, v0, "step")]

    def add(self, t, v, e="inout"):
        self.keys.append((t, v, e))
        self.keys.sort(key=lambda q: q[0])

    def at(self, t):
        ks = self.keys
        if t <= ks[0][0]:
            return ks[0][1]
        for (t0, v0, _), (t1, v1, e) in zip(ks, ks[1:]):
            if t0 <= t < t1:
                if not isinstance(v0, (int, float)) or not isinstance(v1, (int, float)):
                    return v0
                return v0 + (v1 - v0) * ease(e, (t - t0) / max(1e-6, t1 - t0))
        return ks[-1][1]

    def tween(self, s, dur, v1, e="inout"):
        self.add(s, self.at(s), "step")
        self.add(s + max(dur, 1e-3), v1, e)


class Events:
    """Discrete switches with an optional blend: list of (t, value, blend)."""

    def __init__(self, v0):
        self.ev = [(0.0, v0, 0.0)]

    def add(self, t, v, blend=0.0):
        self.ev.append((t, v, blend))
        self.ev.sort(key=lambda q: q[0])

    def at(self, t):
        prev, cur = self.ev[0], self.ev[0]
        for e in self.ev:
            if e[0] <= t:
                prev, cur = cur, e
        k = 1.0 if cur[2] <= 0 else min(1.0, (t - cur[0]) / cur[2])
        return prev[1], cur[1], ease("inout", k)


# ---------------------------------------------------------------- episode compiler
class Actor:
    def __init__(self, name, spec):
        self.name, self.ch = name, toon.CHARS[spec["char"]]
        self.H = spec.get("H", 430)
        self.x, self.y = Track(float(spec.get("x", 0))), Track(float(spec.get("y", 0)))   # y < 0 = raised (a back row)
        self.ground = float(spec.get("y", 0))  # where the contact shadow sits (a raised back row has its own floor)
        self.spec_z = spec.get("layer", 0)     # draw order among actors and z >= 1 props (a prop with z 1 sits in front of layer 0)
        self.rot, self.sx, self.sy = Track(0.0), Track(1.0), Track(1.0)
        self.facing = Events(spec.get("facing", 1))
        self.pose = Events((spec.get("pose", "stand"), True))
        self.expr = Events(spec.get("expr", "happy"))
        self.cover = Events(None)
        self.hatoff = Events(bool(spec.get("hatoff", False)))
        self.hairdo = Events(spec.get("hairdo"))
        self.outfit = Events(spec.get("outfit"))      # colour overrides, e.g. {"top": [250,250,250]}: a vest, a tiny jumper
        self.visible = Events(not spec.get("hidden", False))
        self.cycles, self.shakes = [], []
        self.seed = sum(map(ord, name))

    def cycle_at(self, t):
        for c in self.cycles:
            if c["t0"] <= t < c["t1"]:
                return c
        return None

    def state(self, t):
        p0, p1, k = self.pose.at(t)
        pose = toon.mix(toon.POSES[p0[0]], toon.POSES[p1[0]], k)
        pose["_free_arms"] = p1[1]
        e0, e1, ke = self.expr.at(t)
        expr = toon.mix(toon.EXPRS[e0], toon.EXPRS[e1], ke)
        cyc = self.cycle_at(t)
        phase, kind = 0.0, None
        if cyc:
            kind = cyc["kind"]
            phase = abs(self.x.at(t) - cyc["x0"]) / cyc["len"] if cyc["moves"] else (t - cyc["t0"]) * cyc.get("hz", 1.5)
        rot, sx, sy, x, y = self.rot.at(t), self.sx.at(t), self.sy.at(t), self.x.at(t), self.y.at(t)
        for s in self.shakes:
            if s["t0"] <= t < s["t1"]:
                fade = min(1, (s["t1"] - t) / 0.2)
                w = math.sin((t - s["t0"]) * s["hz"] * math.tau) * s["amp"] * fade
                if s["ch"] == "rot":
                    rot += w
                else:
                    x += w * 40
        rng = random.Random(self.seed + int(t / 3.1))
        bt = int(t / 3.1) * 3.1 + rng.uniform(0.3, 2.6)
        blink = bt <= t < bt + 0.12
        f = self.facing.at(t)[1]
        return dict(pose=pose, expr=expr, facing=f, cycle=kind, phase=phase, sx=sx, sy=sy, rot=rot, t=t, blink=blink,
                    cover=self.cover.at(t)[1], hatoff=self.hatoff.at(t)[1], hairdo=self.hairdo.at(t)[1], x=x, y=y,
                    outfit=self.outfit.at(t)[1])

    def joint_world(self, t, name):
        st = self.state(t)
        pose, bob = toon.cycle_pose(st["pose"], st["cycle"], st["phase"])
        J = toon.skeleton(self.ch, pose, bob)
        src = {"r_hand": J["r_arm"][2], "l_hand": J["l_arm"][2], "head": J["head"], "hip": J["hip"], "chest": J["sh"],
               "head_top": (J["head"][0], J["head"][1] - self.ch["head_r"])}[name]
        lx, ly = src[0] * st["facing"] * st["sx"], src[1] * st["sy"]
        c, s = math.cos(st["rot"]), math.sin(st["rot"])
        lx, ly = lx * c - ly * s, lx * s + ly * c
        return st["x"] + lx * self.H, FLOOR + st["y"] + ly * self.H


class Prop:
    def __init__(self, name, spec):
        self.name, self.kind = name, spec["type"]
        base = dict(props.DEFAULTS.get(self.kind, {}))
        base.update({k: v for k, v in spec.items() if k != "type"})
        base.setdefault("rot", 0.0)
        base.setdefault("z", 0)
        self.tracks = {k: (Track(float(v)) if isinstance(v, (int, float)) and not isinstance(v, bool) else Events(v))
                       for k, v in base.items()}
        self.holds, self.shakes = [], []
        self.visible = Events(not spec.get("hidden", False))

    def track(self, k, v0=0.0):
        if k not in self.tracks:
            self.tracks[k] = Track(float(v0)) if isinstance(v0, (int, float)) else Events(v0)
        return self.tracks[k]

    def params(self, t, actors):
        p = {}
        for k, tr in self.tracks.items():
            p[k] = tr.at(t) if isinstance(tr, Track) else tr.at(t)[1]
        for s in self.shakes:
            if s["t0"] <= t < s["t1"]:
                fade = min(1, (s["t1"] - t) / 0.2)
                p[s["param"]] = p.get(s["param"], 0) + math.sin((t - s["t0"]) * s["hz"] * math.tau) * s["amp"] * fade
        for h in self.holds:
            if h["t0"] <= t < h["t1"]:
                hx, hy = actors[h["a"]].joint_world(t, h["hand"])
                f = actors[h["a"]].facing.at(t)[1]
                p["x"] = hx + h["dx"] * f
                if not h.get("lock_y"):          # lock_y: a trolley follows the hand along the floor, never up/down
                    p["y"] = hy + h["dy"]
                p["face"] = f
                p["z"] = h.get("z", 5) if not h.get("lock_y") else p.get("z", 0)
        return p


class Episode:
    def __init__(self, slug):
        with open(os.path.join(SKILL, "episodes", slug + ".json"), encoding="utf-8") as f:
            self.spec = json.load(f)
        self.slug = slug
        sp = self.spec
        self.W = sp.get("world_w", 2600)
        self.actors = {k: Actor(k, v) for k, v in sp["cast"].items()}
        self.props = {k: Prop(k, v) for k, v in sp["props"].items()}
        full = max(FW / self.W, FH / 1080)   # a 16:9 frame cannot show the whole wide room: wide shots follow the cast
        c = sp.get("cam", {})
        self.cx, self.cy, self.zoom = Track(c.get("x", self.W / 2)), Track(c.get("y", 540)), Track(c.get("zoom", full))
        self.full_zoom = full
        self.follow = Track(1.0 if "x" not in c else 0.0)
        self.camshakes, self.fx, self.decals, self.overlays, self.cues, self.music = [], [], [], [], [], []
        self.marks = []
        self.compile(sp["beats"])

    # -- compile
    def compile(self, beats):
        T, anchor = 0.0, 0.0
        for b in beats:
            if b.get("mark"):
                self.marks.append((T, b["mark"]))
                continue
            s = anchor if b.get("with") else T
            s += b.get("at", 0.0)
            dur = self.apply(b, s)
            if not b.get("with") and not b.get("bg"):
                anchor = s
            if not b.get("bg"):          # "bg": runs in the background (a slow clock, a drifting trolley): never holds the story
                T = max(T, s + dur)
        self.length = T + 0.5
        for d in self.decals:
            d.setdefault("t1", self.length + 1)
        for m in self.music:
            m.setdefault("t1", self.length)

    def apply(self, b, s):
        dur = float(b.get("dur", 0.0))
        if "a" in b:
            dur = max(dur, self.actor_ops(self.actors[b["a"]], b, s, dur))
        if "prop" in b:
            dur = max(dur, self.prop_ops(self.props[b["prop"]], b, s, dur))
        if "wait" in b:
            dur = max(dur, float(b["wait"]))
        if "sfx" in b:
            for i, k in enumerate(b["sfx"] if isinstance(b["sfx"], list) else [b["sfx"]]):
                self.cues.append((s + b.get("sfx_at", 0.0) + i * 0.0, k, b.get("gain", -6), b.get("sfx_dur")))
        if "cam" in b:
            c, d = b["cam"], b.get("cam_dur", b.get("dur", 0.8))
            e = b.get("cam_ease", "inout")
            if "x" in c:
                self.cx.tween(s, d, c["x"], e)
            if "y" in c:
                self.cy.tween(s, d, c["y"], e)
            if "zoom" in c:
                self.zoom.tween(s, d, c["zoom"] if c["zoom"] != "full" else self.full_zoom, e)
            if c.get("zoom") == "full":
                self.follow.tween(s, d, 1.0, e)
                self.cy.tween(s, d, 540, e)
            elif "x" in c:
                self.follow.tween(s, d, 0.0, e)
            dur = max(dur, d if b.get("cam_block") else 0)
        if "camshake" in b:
            self.camshakes.append(dict(t0=s, t1=s + b.get("shake_dur", 0.5), amp=b["camshake"]))
        if "fx" in b:
            fx = dict(b["fx"])
            fx["t0"] = s
            if "on" in fx:  # emit from an actor's joint
                fx["x"], fx["y"] = self.actors[fx["on"]].joint_world(s, fx.get("joint", "head"))
                fx["x"] += fx.get("dx", 0)
                fx["y"] += fx.get("dy", 0)
            self.fx.append(fx)
        if "decal" in b:
            dd = dict(b["decal"])
            dd["t0"] = s
            self.decals.append(dd)
        if "clean" in b:
            for d in self.decals:
                if d.get("group") == b["clean"] and "t1" not in d:
                    d["t1"] = s
        if "card" in b:
            dur = max(dur, b.get("dur", 3.0))
            self.overlays.append(dict(kind="card", t0=s, t1=s + dur, **b["card"]))
        if "insert" in b:
            dur = max(dur, b.get("dur", 2.5))
            self.overlays.append(dict(kind="insert", what=b["insert"], t0=s, t1=s + dur))
        if "think" in b:   # a thought bubble over the actor's head: pictures, never words
            what = b["think"] if isinstance(b["think"], list) else [b["think"]]
            dd = max(dur, float(b.get("dur", 2.6 * len(what))))
            self.overlays.append(dict(kind="think", a=b.get("a") or b.get("who"), what=what, t0=s, t1=s + dd))
            dur = max(dur, dd)
        if "music" in b:
            for m in self.music:
                m.setdefault("t1", s)
            if b["music"]:
                self.music.append(dict(t0=s, kind=b["music"], gain=b.get("music_gain", -20)))
        return dur

    def actor_ops(self, A, b, s, dur):
        for kind in ("walk", "run", "tiptoe", "sneak"):
            if kind in b:
                x0, x1 = A.x.at(s), float(b[kind])
                spd = b.get("speed", {"walk": 230, "run": 620, "tiptoe": 120, "sneak": 150}[kind])
                d = abs(x1 - x0) / spd
                A.x.add(s, x0, "step")
                A.x.add(s + d, x1, "linear")
                if x1 != x0 and not b.get("backwards"):
                    A.facing.add(s, 1 if x1 > x0 else -1)
                clen = {"walk": 0.55, "run": 1.1, "tiptoe": 0.3, "sneak": 0.4}[kind] * A.H
                A.cycles.append(dict(t0=s, t1=s + d, kind=kind, x0=x0, len=clen, moves=True))
                if "pose" not in b:
                    A.pose.add(s, ("stand", True), 0.15)
                dur = max(dur, d)
        if "pose" in b:
            A.pose.add(s, (b["pose"], not any(k in b for k in ("walk", "run", "tiptoe", "sneak"))), b.get("blend", 0.18))
            dur = max(dur, b.get("dur", 0.5) if "dur" in b or not any(k in b for k in ("walk", "run", "tiptoe", "sneak"))
                      else 0)
        if "expr" in b:
            A.expr.add(s, b["expr"], b.get("eblend", 0.12))
        if "cycle" in b:  # in-place cycle (wobble, run on the spot)
            A.cycles.append(dict(t0=s, t1=s + b.get("dur", 1.0), kind=b["cycle"], x0=0, len=1, moves=False,
                                 hz=b.get("hz", 1.5)))
            dur = max(dur, b.get("dur", 1.0))
        if "move" in b:
            d = b.get("dur", 0.4)
            e = b.get("ease", "inout")
            for k, v in b["move"].items():
                getattr(A, k).tween(s, d, float(v), e)
            dur = max(dur, d)
        if "jump" in b:
            j = b["jump"]
            d = b.get("dur", 0.6)
            x0, y0 = A.x.at(s), A.y.at(s)
            y1 = j.get("to_y", y0)
            A.x.add(s, x0, "step")
            A.x.add(s + d, x0 + j.get("dx", 0), "linear")
            top = min(y0, y1) - j.get("h", 120)
            A.y.add(s, y0, "step")
            A.y.add(s + d * 0.5, top, "out")
            A.y.add(s + d, y1, "in")
            A.sy.add(s + d, A.sy.at(s + d), "step")
            A.sy.add(s + d + 0.08, 0.86, "out")
            A.sy.add(s + d + 0.25, 1.0, "back")
            A.sx.add(s + d, 1.0, "step")
            A.sx.add(s + d + 0.08, 1.12, "out")
            A.sx.add(s + d + 0.25, 1.0, "back")
            dur = max(dur, d + 0.25)
        if "squash" in b:
            A.sy.tween(s, 0.08, 1 - b["squash"], "out")
            A.sx.tween(s, 0.08, 1 + b["squash"] * 0.8, "out")
            A.sy.tween(s + 0.1, 0.25, 1.0, "back")
            A.sx.tween(s + 0.1, 0.25, 1.0, "back")
        if "turn" in b:
            A.facing.add(s, b["turn"])
        if "cover" in b:
            A.cover.add(s, tuple(b["cover"]) if b["cover"] else None)
        if "hatoff" in b:
            A.hatoff.add(s, bool(b["hatoff"]))
        if "hairdo" in b:
            A.hairdo.add(s, b["hairdo"])
        if "outfit" in b:
            A.outfit.add(s, b["outfit"])
        if "shake" in b:
            sh = b["shake"]
            A.shakes.append(dict(t0=s, t1=s + b.get("dur", 0.6), amp=sh.get("amp", 0.08), hz=sh.get("hz", 8),
                                 ch=sh.get("ch", "rot")))
            dur = max(dur, b.get("dur", 0.6))
        if "fall" in b:
            d = b.get("dur", 0.45)
            sign = -1 if b["fall"] == "back" else 1
            f = A.facing.at(s)[1]
            A.rot.tween(s, d, sign * f * math.pi / 2, "in")
            A.y.tween(s, d, b.get("land_y", 0.0) - 0.0, "in")
            A.pose.add(s, ("lie_back", True), 0.2)
            dur = max(dur, d)
        if "getup" in b:
            d = b.get("dur", 0.6)
            A.rot.tween(s, d, 0.0, "back")
            A.y.tween(s, d, b.get("to_y", 0.0), "out")
            A.pose.add(s, ("stand", True), 0.3)
            dur = max(dur, d)
        if "hide" in b:
            A.visible.add(s, False)
        if "show" in b:
            A.visible.add(s, True)
        return dur

    def prop_ops(self, P, b, s, dur):
        if "set" in b:
            d = b.get("dur", 0.4)
            e = b.get("ease", "inout")
            for k, v in b["set"].items():
                tr = P.track(k, v if not isinstance(v, (int, float)) else 0.0)
                if isinstance(tr, Track):
                    tr.tween(s, d if d > 0 else 1e-3, float(v), e)
                else:
                    tr.add(s, v)
            dur = max(dur, d)
        if "hold" in b:
            h = b["hold"]
            for old in P.holds:
                old["t1"] = min(old["t1"], s)
            P.holds.append(dict(t0=s, t1=1e9, a=h["a"], hand=h.get("hand", "r_hand"), dx=h.get("dx", 0), dy=h.get("dy", 0),
                                z=h.get("z", 5), lock_y=h.get("lock_y", False)))
        if "release" in b or "drop" in b or "throw" in b:
            x0, y0 = P.params(s, self.actors)["x"], P.params(s, self.actors)["y"]
            for h in P.holds:
                h["t1"] = min(h["t1"], s)
            P.track("x").add(s, x0, "step")
            P.track("y").add(s, y0, "step")
            P.track("z").add(s, b.get("z", 0), "step")
            if "drop" in b:
                y1 = float(b["drop"])
                d = b.get("dur", max(0.15, math.sqrt(max(0.0, y1 - y0) / 2400)))
                P.track("y").add(s + d, y1, "in")
                dur = max(dur, d)
            if "throw" in b:
                th = b["throw"]
                d = b.get("dur", 0.8)
                y1 = th.get("to_y", y0)
                top = min(y0, y1) - th.get("h", 200)
                P.track("x").add(s + d, x0 + th.get("dx", 0), "linear")
                P.track("y").add(s + d * 0.5, top, "out")
                P.track("y").add(s + d, y1, "in")
                if "spin" in th:
                    P.track("rot").tween(s, d, P.track("rot").at(s) + th["spin"], "linear")
                dur = max(dur, d)
        if "shake" in b:
            sh = b["shake"]
            P.shakes.append(dict(t0=s, t1=s + b.get("dur", 0.6), amp=sh.get("amp", 0.1), hz=sh.get("hz", 8),
                                 param=sh.get("param", "rot")))
            dur = max(dur, b.get("dur", 0.6))
        if "hide" in b:
            P.visible.add(s, False)
        if "show" in b:
            P.visible.add(s, True)
        return dur

    def follow_x(self, t):
        """Lagged mean x of the visible cast: a calm camera operator, not a locked tripod."""
        if not hasattr(self, "_fx_cache"):
            self._fx_cache = {}
        key = round(t * 24)
        if key in self._fx_cache:
            return self._fx_cache[key]
        tot, n = 0.0, 0
        for i in range(8):
            ts = max(0.0, t - i * 0.12)
            xs = [a.state(ts)["x"] for a in self.actors.values() if a.visible.at(ts)[1]]
            if xs:
                tot += (min(xs) + max(xs)) / 2
                n += 1
        v = tot / n if n else self.W / 2
        self._fx_cache[key] = v
        return v

    # -- render
    def cam(self, t):
        z = self.zoom.at(t)
        cx, cy = self.cx.at(t), self.cy.at(t)
        f = self.follow.at(t)
        if f > 0:
            cx = cx + (self.follow_x(t) - cx) * f
        for c in self.camshakes:
            if c["t0"] <= t < c["t1"]:
                k = (c["t1"] - t) / (c["t1"] - c["t0"])
                cx += math.sin(t * 71) * c["amp"] * k
                cy += math.cos(t * 53) * c["amp"] * k
        hw, hh = FW / (2 * z), FH / (2 * z)
        cx = min(max(cx, hw), self.W - hw) if self.W > 2 * hw else self.W / 2
        cy = min(max(cy, hh), 1080 - hh) if 1080 > 2 * hh else 540
        return cx, cy, z


_bg_cache = {}


def bg_for(ep):
    key = ep.spec.get("set", "kitchen")
    if key not in _bg_cache:
        _bg_cache[key] = props.SETS[key](BG_SCALE, ep.W)
    return _bg_cache[key]


_fonts = {}


def font(n):
    if n not in _fonts:
        _fonts[n] = ImageFont.truetype(FONT, n)
    return _fonts[n]


def draw_fx(v, fx, t):
    age = t - fx["t0"]
    kind = fx["kind"]
    dur = fx.get("dur", 1.2)
    if age < 0 or age > dur:
        return
    k = age / dur
    rng = random.Random(fx.get("seed", int(fx["t0"] * 1000)))
    col = tuple(fx.get("color", (255, 255, 255)))
    n = fx.get("n", 24)
    x, y = fx["x"], fx["y"]
    if kind == "poof":          # soft cloud that bursts out and fades
        for i in range(n):
            a = rng.uniform(0, math.tau)
            sp = rng.uniform(0.3, 1.0) * fx.get("size", 160)
            r = rng.uniform(25, 60) * (0.6 + k) * fx.get("size", 160) / 160
            px, py = x + math.cos(a) * sp * ease("out", k * 1.5), y + math.sin(a) * sp * 0.6 * ease("out", k * 1.5) - 30 * k
            alpha = int(255 * (1 - k) ** 1.3)
            v.d.ellipse([*v.p(px - r, py - r), *v.p(px + r, py + r)], fill=col + (alpha,))
    elif kind == "splash":      # droplets thrown out with gravity
        for i in range(n):
            a = rng.uniform(fx.get("a0", -2.8), fx.get("a1", -0.3))
            sp = rng.uniform(300, 900) * fx.get("power", 1.0)
            px = x + math.cos(a) * sp * age
            py = y + math.sin(a) * sp * age + 1400 * age * age
            r = rng.uniform(6, 14)
            v.d.ellipse([*v.p(px - r, py - r), *v.p(px + r, py + r)], fill=col + (int(255 * (1 - k * 0.5)),))
    elif kind == "snowfall":    # gentle snow over the whole view, for as long as dur (use the bg flag or a long dur)
        for i in range(n):
            sx = rng.uniform(-1, 1) * 1400 + math.sin(age * 0.7 + i) * 40
            sy = (rng.uniform(0, 1200) + age * rng.uniform(40, 90)) % 1200 - 60
            r = rng.uniform(3, 8)
            px = sx + x
            v.d.ellipse([*v.p(px - r, sy - r), *v.p(px + r, sy + r)], fill=(255, 255, 255, 220))
    elif kind == "confetti":
        cols = [(255, 90, 120), (90, 200, 255), (255, 214, 60), (120, 220, 120), (190, 130, 255)]
        for i in range(n):
            px = x + rng.uniform(-fx.get("w", 900), fx.get("w", 900)) + math.sin(age * 3 + i) * 30
            py = y + rng.uniform(-300, 0) + age * rng.uniform(180, 320)
            a = age * rng.uniform(3, 8) + i
            w_, h_ = 14, 7
            pts = [(px + w_ * math.cos(a) * sx - h_ * math.sin(a) * sy, py + w_ * math.sin(a) * sx + h_ * math.cos(a) * sy)
                   for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
            v.d.polygon([v.p(*q) for q in pts], fill=rng.choice(cols))
    elif kind == "stars":       # dizzy stars circling over a head
        for i in range(5):
            a = age * 5 + i * math.tau / 5
            px, py = x + math.cos(a) * 70, y - 20 + math.sin(a) * 18
            r = 14
            pts = [(px + (r if j % 2 == 0 else r * 0.45) * math.cos(j * math.pi / 5 - math.pi / 2),
                    py + (r if j % 2 == 0 else r * 0.45) * math.sin(j * math.pi / 5 - math.pi / 2)) for j in range(10)]
            v.d.polygon([v.p(*q) for q in pts], fill=(255, 220, 60), outline=props.OUT)
    elif kind == "breath":      # a gust of air lines
        d = fx.get("dir", 1)
        for i in range(8):
            yy = y + (i - 3.5) * 14
            x0 = x + d * (40 + age * 900 + rng.uniform(0, 60))
            v.d.line([v.p(x0, yy), v.p(x0 + d * 80, yy + rng.uniform(-6, 6))], fill=(255, 255, 255, int(220 * (1 - k))),
                     width=v.w(5))
    elif kind == "drip":        # one drop falling from (x, y) to fx["to_y"]
        py = y + (fx["to_y"] - y) * ease("in", k)
        v.d.ellipse([*v.p(x - 10, py - 16), *v.p(x + 10, py + 8)], fill=col + (255,), outline=props.OUT, width=v.w(2))
    elif kind == "sparkle":
        for i in range(n):
            px, py = x + rng.uniform(-120, 120), y + rng.uniform(-120, 60)
            tw = abs(math.sin(age * 9 + i))
            r = 10 * tw
            v.d.line([v.p(px - r, py), v.p(px + r, py)], fill=(255, 250, 200), width=v.w(4))
            v.d.line([v.p(px, py - r), v.p(px, py + r)], fill=(255, 250, 200), width=v.w(4))
    elif kind == "zzz":
        for i in range(3):
            kk = (age * 0.6 + i / 3) % 1
            v.d.text(v.p(x + 40 * kk + i * 10, y - 120 * kk), "z", font=font(int(30 * v.k)), fill=(60, 60, 90, int(255 * (1 - kk))))
    elif kind == "spray":       # a water jet from (x, y) in direction dir (set each frame from the nozzle)
        d_ = fx.get("dir", 1)
        a = fx.get("a", -0.15)
        for i in range(n):
            kk = (age * 2.4 + i / n) % 1
            sp = 700 * fx.get("power", 1.0)
            px = x + d_ * math.cos(a) * sp * kk + rng.uniform(-6, 6)
            py = y + math.sin(a) * sp * kk + 500 * kk * kk + rng.uniform(-6, 6)
            r = 6 + 6 * kk
            v.d.ellipse([*v.p(px - r, py - r), *v.p(px + r, py + r)], fill=(150, 210, 255, int(230 * (1 - kk * 0.5))))
    elif kind == "flash":       # camera flash: the whole frame goes white and fades
        v.d.rectangle([0, 0, v.fw, v.fh], fill=(255, 255, 255, int(255 * (1 - k) ** 2)))
    elif kind == "hair":        # snipped hair curls drifting down
        for i in range(n):
            px = x + rng.uniform(-60, 60) + math.sin(age * 4 + i) * 20
            py = y + rng.uniform(-20, 20) + age * rng.uniform(120, 260)
            v.d.arc([*v.p(px - 10, py - 10), *v.p(px + 10, py + 10)], rng.uniform(0, 180), rng.uniform(200, 340),
                    fill=col + (255,), width=v.w(4))
    elif kind == "lines":       # speed / surprise lines around a point
        for i in range(12):
            a = i * math.tau / 12
            r0, r1 = 90 + 30 * k, 140 + 40 * k
            v.d.line([v.p(x + r0 * math.cos(a), y + r0 * math.sin(a)), v.p(x + r1 * math.cos(a), y + r1 * math.sin(a))],
                     fill=props.OUT + (int(255 * (1 - k)),), width=v.w(4))


def draw_decal(v, d):
    rng = random.Random(int(d["x"] * 7 + d["y"]))
    col = tuple(d.get("color", (246, 222, 150)))
    if d.get("shape") == "rect":   # a painted stripe
        v.rect(d["x"] - d["w"] / 2, d["y"] - d["h"], d["x"] + d["w"] / 2, d["y"], col, ow=0)
        return
    r = d.get("r", 30)
    v.ell(d["x"], d["y"], r, r * 0.8, col, ow=2)
    for i in range(6):
        a = rng.uniform(0, math.tau)
        v.ell(d["x"] + math.cos(a) * r * 1.1, d["y"] + math.sin(a) * r * 0.9, r * 0.3, r * 0.25, col, ow=0)
    if d.get("drip"):
        v.rect(d["x"] - 6, d["y"], d["x"] + 6, d["y"] + r * 1.6, col, r=6, ow=0)


def draw_overlay(img, o, t, ep):
    d = ImageDraw.Draw(img, "RGBA")
    W, H = img.size
    k = (t - o["t0"]) / max(0.01, o["t1"] - o["t0"])
    fade = min(1, (t - o["t0"]) / 0.3 if o["t0"] > 0 else 1, (o["t1"] - t) / 0.3)   # frame 0 = full title (hook)
    if o["kind"] == "card":
        d.rectangle([0, 0, W, H], fill=tuple(o.get("bg", (40, 30, 60))) + (int(255 * fade),))
        if o.get("logo"):
            s = int(H * 0.2)
            d.text((W / 2, H * 0.36), o["logo"], font=font(s), fill=(255, 214, 60, int(255 * fade)), anchor="mm",
                   stroke_width=int(s * 0.07), stroke_fill=(32, 24, 28, int(255 * fade)))
        d.text((W / 2, H * (0.62 if o.get("logo") else 0.45)), o.get("title", ""), font=font(int(H * 0.085)),
               fill=(255, 255, 255, int(255 * fade)), anchor="mm", stroke_width=int(H * 0.006),
               stroke_fill=(32, 24, 28, int(255 * fade)))
        if o.get("sub"):
            d.text((W / 2, H * 0.74 if o.get("logo") else H * 0.58), o["sub"], font=font(int(H * 0.05)),
                   fill=(255, 220, 150, int(255 * fade)), anchor="mm")
        if o.get("star"):  # the star waves from the card
            a = ep.actors[o["star"]]
            st = a.state(t)
            st.update(pose=toon.POSES["wave" if int(t * 2) % 2 else "cheer"], expr=toon.EXPRS["grin"], rot=0, sx=1, sy=1,
                      cycle=None, cover=None)
            im, (ax, ay), _ = toon.draw(a.ch, st, H * 0.32)
            if fade < 1:
                im.putalpha(im.getchannel("A").point(lambda q: int(q * fade)))
            img.paste(im, (int(W * 0.84 - ax), int(H * 0.95 - ay)), im)
    elif o["kind"] == "insert":
        # a close-up card sliding in: a picture that needs no words
        pop = ease("back", min(1, (t - o["t0"]) / 0.35)) * min(1, (o["t1"] - t) / 0.25)
        bw, bh = W * 0.56 * pop, H * 0.66 * pop
        x0, y0 = W / 2 - bw / 2, H / 2 - bh / 2
        d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(110 * fade)))
        if pop <= 0.05:
            return
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], int(30 * pop), fill=(252, 250, 244), outline=props.OUT,
                            width=max(2, int(8 * pop)))
        v = props.View(d, 0, 0, bh / 600, W, H)   # insert space: 0,0 is the card centre, card is ~940 x 600 units
        insert_fn(o["what"])(v, t, ep)
        if o["what"].endswith("_flip"):   # the same card, upside down
            box = tuple(int(q) for q in (x0, y0, x0 + bw, y0 + bh))
            img.paste(img.crop(box).rotate(180), box[:2])


def ins_calendar(v, t, ep):
    v.rect(-470, -300, 470, -220, (220, 70, 70), ow=0)
    for r_ in range(4):
        for c in range(7):
            gx, gy = -420 + c * 125, -180 + r_ * 115
            if (r_, c) == (2, 4):
                continue
            v.rect(gx, gy, gx + 90, gy + 80, (232, 232, 238), r=10, ow=0)
    # the big day: a ring, a tiny cake and Lulu's face, and a clock showing 5 o'clock
    v.d.ellipse([*v.p(-420 + 4 * 125 - 40, -180 + 2 * 115 - 40), *v.p(-420 + 4 * 125 + 130, -180 + 2 * 115 + 120)],
                outline=(220, 40, 40), width=v.w(10))
    props.draw_cake(v, dict(x=-420 + 4 * 125 + 45, y=-180 + 2 * 115 + 80, w=80, h=40, frost=1.0, candles=3, lit=1.0,
                            tin=False), t)
    lulu = toon.CHARS["lulu"]
    im, (ax, ay), _ = toon.draw(lulu, dict(pose=toon.POSES["wave"], expr=toon.EXPRS["grin"], facing=-1, t=t), 260 * v.k)
    px, py = v.p(330, 260)
    v.d._image.paste(im, (int(px - ax), int(py - ay)), im)
    props.draw_clock(v, dict(x=-330, y=170, r=60, hour=5, minute=0), t)


def ins_recipe(v, t, ep):
    items = [("flour_bag", dict(x=-360, y=-60, w=110, h=140, fill=1.0)), ("egg_carton", dict(x=-110, y=-90, n=3)),
             ("sugar", dict(x=120, y=-70, w=80, h=100))]
    for kind, p in items:
        props.draw_prop(v, kind, dict(p, rot=0), t)
    for xx in (-235, 0):
        v.d.text(v.p(xx, -120), "+", font=font(int(70 * v.k)), fill=props.OUT, anchor="mm")
    v.d.text(v.p(250, -120), "=", font=font(int(70 * v.k)), fill=props.OUT, anchor="mm")
    props.draw_cake(v, dict(x=370, y=-60, w=140, h=90, frost=1.0, candles=3, lit=1.0, tin=False), t)
    # steps: bowl -> mixer -> oven, with arrows
    props.draw_bowl(v, dict(x=-280, y=230, r=70, fill=1.0, batter=(246, 222, 150)), t)
    props.draw_mixer(v, dict(x=0, y=220, on=0.0, speed=1.0, rot=0.0), t)
    props.draw_oven(v, dict(x=290, y=250, w=160, h=160, door=0.0, glow=0.8, cake=0.0, dial=1.0), t)
    for xx in (-170, 120):
        v.line([(xx, 170), (xx + 60, 170)], 8, props.OUT)
        v.poly([(xx + 60, 155), (xx + 85, 170), (xx + 60, 185)], props.OUT, ow=0)


def ins_clock(v, t, ep):
    props.draw_clock(v, dict(x=0, y=0, r=240, hour=3, minute=0), t)


def ins_instructions(v, t, ep):
    """The flat-pack sheet: three pictogram steps, no words. `instructions_flip` shows it upside down (the gag)."""
    props.draw_flat_box(v, pd("flat_box", x=-300, y=40, w=220, h=50), t)
    arrow(v, -170, 0, -110, 0)
    for i, (dx, rot) in enumerate(((-40, 0.0), (20, 0.25), (80, -0.2))):
        props.draw_panel(v, pd("panel", x=dx, y=40 + i * 6, w=150, h=24, rot=rot), t)
    arrow(v, 150, 0, 210, 0)
    props.draw_wardrobe(v, pd("wardrobe", x=330, y=120, w=150, h=230, stage=3, doors=1), t)
    for i in range(3):
        v.ell(-300 + i * 315, 220, 26, 26, (255, 214, 60))
        v.d.text(v.p(-300 + i * 315, 220), str(i + 1), font=font(int(30 * v.k)), fill=props.OUT, anchor="mm")
    v.ell(330, -170, 30, 30, (120, 200, 120))      # tick: done


def ins_clock_at(hour, minute=0.0):
    def f(v, t, ep):
        props.draw_clock(v, dict(x=0, y=0, r=240, hour=hour, minute=minute), t)
    return f


INSERTS = {"calendar": ins_calendar, "recipe": ins_recipe, "clock": ins_clock, "instructions": ins_instructions,
           "instructions_flip": ins_instructions}


def insert_fn(what):
    if what.startswith("list:"):
        return ins_list_at(int(what.split(":")[1]))
    if what.startswith("clock:"):          # "clock:9" or "clock:7:55"
        parts = what.split(":")
        return ins_clock_at(float(parts[1]), float(parts[2]) if len(parts) > 2 else 0.0)
    return INSERTS[what]


# ---------------------------------------------------------------- thought bubbles (what a character thinks, in pictures)
def pd(kind, **kw):
    q = dict(props.DEFAULTS[kind])
    q.update(kw)
    q.setdefault("rot", 0)
    return q


def put_toon(v, name, pose, expr, x, y, h, t, facing=1):
    im, (ax, ay), _ = toon.draw(toon.CHARS[name], dict(pose=toon.POSES[pose], expr=toon.EXPRS[expr], facing=facing, t=t),
                                h * v.k)
    px, py = v.p(x, y)
    v.d._image.paste(im, (int(px - ax), int(py - ay)), im)


def red_x(v, x, y, r):
    for a, b in (((x - r, y - r), (x + r, y + r)), ((x - r, y + r), (x + r, y - r))):
        v.line([a, b], 22, (215, 40, 40))


def arrow(v, x0, y0, x1, y1, col=None):
    col = col or props.OUT
    v.line([(x0, y0), (x1, y1)], 12, col)
    a = math.atan2(y1 - y0, x1 - x0)
    tip = [(x1 + math.cos(a) * 26, y1 + math.sin(a) * 26), (x1 + math.cos(a + 2.4) * 30, y1 + math.sin(a + 2.4) * 30),
           (x1 + math.cos(a - 2.4) * 30, y1 + math.sin(a - 2.4) * 30)]
    v.poly(tip, col, ow=0)


def th_lulu_party(v, t):          # Lulu, happy, with a birthday cake: what the day should be
    put_toon(v, "lulu", "cheer", "grin", -140, 170, 300, t)
    props.draw_party_hat(v, pd("party_hat", x=-140, y=-75, h=60), t)
    props.draw_cake(v, pd("cake", x=140, y=165, w=190, h=90, frost=1.0, candles=3, lit=1.0, tin=False), t)
    rng = random.Random(4)
    for _ in range(14):
        v.ell(rng.uniform(-300, 300), rng.uniform(-170, 40), 7, 7, rng.choice([(255, 90, 140), (70, 170, 240), (255, 214, 60)]), ow=0)


def th_lulu_sad(v, t):            # ...and what happens without a cake
    put_toon(v, "lulu", "stand", "sad", -140, 170, 300, t)
    for i in (0, 1):
        ty = -10 + ((t * 120 + i * 60) % 120)
        v.ell(-118 + i * 18 * 0, ty, 8, 12, (110, 190, 250), ow=0)
    v.ell(140, 165, 120, 22, (235, 235, 240))
    props.draw_cake(v, pd("cake", x=140, y=160, w=150, h=80, frost=1.0, candles=3, tin=False), t)
    red_x(v, 140, 110, 95)


def th_clock_rush(v, t):          # it is 3 now, the party is at 5
    props.draw_clock(v, pd("clock", x=-170, y=10, r=105, hour=3), t)
    arrow(v, -40, 10, 40, 10)
    props.draw_clock(v, pd("clock", x=170, y=10, r=105, hour=5), t)
    v.d.ellipse([*v.p(170 - 128, 10 - 128), *v.p(170 + 128, 10 + 128)], outline=(220, 40, 40), width=v.w(12))


def th_bodo_bakes(v, t):          # the plan: Bodo bakes the cake himself
    put_toon(v, "bodo", "present", "proud", -130, 175, 310, t)
    props.draw_cake(v, pd("cake", x=150, y=160, w=180, h=90, frost=1.0, candles=3, lit=1.0, tin=False), t)
    for i in range(5):
        a = i / 5 * math.tau + t * 2
        v.ell(150 + math.cos(a) * 140, 60 + math.sin(a) * 50, 9, 9, (255, 214, 60), ow=0)


def th_recipe(v, t):
    ins_recipe(props.View(v.d, v.cx / 0.62, v.cy / 0.62, v.k * 0.62, v.fw, v.fh), t, None)


def th_stool_idea(v, t):          # stand on the stool, reach the flour
    v.rect(-40, -95, 260, -80, (196, 140, 90))
    props.draw_flour_bag(v, pd("flour_bag", x=110, y=-95), t)
    props.draw_stool(v, pd("stool", x=110, y=175), t)
    put_toon(v, "bodo", "reach_up", "happy", 110, 35, 190, t)
    arrow(v, -150, 160, -150, -80, (40, 160, 80))


def th_fast_oven(v, t):           # turn it up = cake in no time (what could go wrong?)
    props.draw_oven(v, pd("oven", x=-140, y=170, w=220, h=220, glow=1.0, dial=2.7), t)
    arrow(v, 0, 60, 70, 60)
    props.draw_clock(v, pd("clock", x=180, y=-60, r=55, hour=3 + (t * 3) % 12), t)
    props.draw_cake(v, pd("cake", x=180, y=170, w=160, h=80, frost=1.0, candles=3, tin=False), t)


def th_fence_compare(v, t):       # the neighbour's shining white fence vs Bodo's tired one
    props.draw_fence(v, pd("fence", x0=-330, x1=-30, y=150, h=170, paint=1.0, color=(255, 255, 255)), t)
    for i in range(4):
        a = t * 4 + i
        px, py = -180 + math.cos(a * 1.3) * 110, 20 + math.sin(a) * 50
        v.line([(px - 14, py), (px + 14, py)], 5, (255, 214, 60))
        v.line([(px, py - 14), (px, py + 14)], 5, (255, 214, 60))
    props.draw_fence(v, pd("fence", x0=40, x1=340, y=150, h=170, paint=0.0, loose=0.35, loose_i=2), t)
    for i in range(3):           # two flies buzzing around the old fence
        a = t * 6 + i * 2
        v.ell(190 + math.cos(a) * 90, 0 + math.sin(a * 1.7) * 40, 7, 7, (40, 40, 40), ow=0)


def th_fence_dream(v, t):         # Bodo's fence, blue and shining, and the neighbour amazed
    props.draw_fence(v, pd("fence", x0=-340, x1=80, y=150, h=180, paint=1.0), t)
    for i in range(5):
        px, py = -300 + i * 90, -20 + (i % 2) * 60
        r = 12 * abs(math.sin(t * 6 + i))
        v.line([(px - r, py), (px + r, py)], 5, (255, 255, 255))
        v.line([(px, py - r), (px, py + r)], 5, (255, 255, 255))
    put_toon(v, "ferro", "shock", "shock", 220, 180, 330, t, facing=-1)


def th_roller_idea(v, t):         # a big roller paints the whole fence in one go
    props.draw_fence(v, pd("fence", x0=-330, x1=330, y=170, h=170, paint=0.25 + 0.75 * ((t * 0.6) % 1)), t)
    props.draw_roller(v, pd("roller", x=-200 + 480 * ((t * 0.6) % 1) - 110, y=60, wet=1.0, face=1), t)
    for i in range(3):
        y = -40 + i * 40
        v.line([(-330, y), (-250, y)], 6, props.OUT)


def th_ferro_angry(v, t):         # the neighbour, furious, next to his striped white fence
    props.draw_fence(v, pd("fence", x0=40, x1=340, y=170, h=170, paint=1.0, color=(255, 255, 255)), t)
    v.rect(165, 170, 215, -20, (70, 140, 225), ow=0)
    put_toon(v, "ferro", "point", "angry", -150, 185, 340, t)
    for i in range(3):           # steam from his ears
        k = (t * 1.5 + i / 3) % 1
        v.d.ellipse([*v.p(-150 + 70 + k * 40 - 14, -120 - k * 90 - 14), *v.p(-150 + 70 + k * 40 + 14, -120 - k * 90 + 14)],
                    fill=(255, 255, 255, int(255 * (1 - k))), outline=props.OUT, width=v.w(2))


def th_wardrobe_dream(v, t):       # clothes hanging neatly in a new wardrobe, Bodo proud
    props.draw_wardrobe(v, pd("wardrobe", x=110, y=190, w=230, h=330, stage=3, doors=0), t)
    for i, c in enumerate([(220, 80, 80), (80, 150, 220), (240, 200, 70), (120, 190, 110)]):
        hx = 30 + i * 52
        props.draw_hanger(v, pd("hanger", x=hx, y=-60), t)
        v.poly([(hx - 26, -30), (hx + 26, -30), (hx + 20, 40), (hx - 20, 40)], c, ow=2)
    put_toon(v, "bodo", "present", "proud", -200, 190, 300, t)


def th_pile_doom(v, t):           # the clothes mountain falling on Bodo in his sleep
    put_toon(v, "bodo", "sit_floor", "shock", -60, 190, 260, t)
    props.draw_clothes(v, pd("clothes", x=60, y=190 - 40 * (math.sin(t * 6) * 0.5 + 0.5), n=10), t)
    red_x(v, 260, -120, 50)


def th_clock_bed(v, t):            # 9 o'clock now, bed at 10, with the wardrobe done
    props.draw_clock(v, pd("clock", x=-200, y=0, r=100, hour=9), t)
    arrow(v, -70, 0, -10, 0)
    props.draw_clock(v, pd("clock", x=120, y=0, r=100, hour=10), t)
    for i in range(3):
        k = (t * 0.7 + i / 3) % 1
        v.d.text(v.p(260 + 50 * k, -40 - 100 * k), "z", font=font(int((40 + 20 * i) * v.k)), fill=(60, 60, 120, int(255 * (1 - k))))


def th_screw_where(v, t):          # where does this screw go?
    props.draw_screw(v, pd("screw", x=-150, y=40, r=40), t)
    v.d.text(v.p(60, 0), "?", font=font(int(220 * v.k)), fill=(220, 60, 60), anchor="mm", stroke_width=v.w(6),
             stroke_fill=props.OUT)
    props.draw_wardrobe(v, pd("wardrobe", x=250, y=170, w=120, h=190, stage=3, doors=1,
                              rot=math.sin(t * 8) * 0.06), t)


def _photo(v, t, looks, laugh=False, w=700, h=420):
    """A photo with a white border: the cast side by side. looks = [(char, expr, hairdo)]."""
    v.rect(-w / 2, -h / 2, w / 2, h / 2, (250, 250, 246))
    v.rect(-w / 2 + 20, -h / 2 + 20, w / 2 - 20, h / 2 - 50, (190, 220, 240), ow=2)
    n = len(looks)
    for i, (c, e, hd) in enumerate(looks):
        x = -w / 2 + 20 + (i + 0.5) * (w - 40) / n
        hh = {"lulu": 230, "ferro": 330, "mira": 320}.get(c, 300)
        st = dict(pose=toon.POSES["hug_self" if laugh and c != "bodo" else "stand"], expr=toon.EXPRS[e], facing=1, t=t,
                  hatoff=hd is not None, hairdo=None if hd in (None, "mop") else hd)
        im, (ax, ay), _ = toon.draw(toon.CHARS[c], st, hh * v.k)
        px, py = v.p(x, h / 2 - 50)
        v.d._image.paste(im, (int(px - ax), int(py - ay)), im)


def th_neat_photo(v, t):            # the dream: a neat haircut in the group photo
    _photo(v, t, [("lulu", "grin", None), ("bodo", "proud", "spiky_neat"), ("ferro", "happy", None)])


def th_messy_photo(v, t):           # the fear: everyone laughing at his messy hair
    _photo(v, t, [("lulu", "grin", None), ("bodo", "sad", "mop"), ("ferro", "grin", None)], laugh=True)


def ins_photo_day(v, t, ep):        # tomorrow at 4: the group photo
    props.draw_camera(v, pd("camera", x=-280, y=260, flash=abs(math.sin(t * 3))), t)
    props.draw_clock(v, dict(x=-280, y=-190, r=80, hour=4, minute=0), t)
    _photo(props.View(v.d, v.cx / 0.75 - 170 / 0.75 * 0, v.cy / 0.75, v.k * 0.75, v.fw, v.fh), t,
           [("lulu", "grin", None), ("bodo", "happy", None), ("ferro", "proud", None)])


def ins_final_photo(v, t, ep):      # the photo: everyone with the new look
    _photo(v, t, [("lulu", "grin", None), ("bodo", "grin", "spiky"), ("ferro", "grin", "spiky"), ("mira", "happy", None)],
           w=860, h=520)


INSERTS.update({"photo_day": ins_photo_day, "final_photo": ins_final_photo})


THOUGHTS = {"neat_photo": th_neat_photo, "messy_photo": th_messy_photo,
            "wardrobe_dream": th_wardrobe_dream, "pile_doom": th_pile_doom, "clock_bed": th_clock_bed,
            "screw_where": th_screw_where,
            "fence_compare": th_fence_compare, "fence_dream": th_fence_dream, "roller_idea": th_roller_idea,
            "ferro_angry": th_ferro_angry,
            "lulu_party": th_lulu_party, "lulu_sad": th_lulu_sad, "clock_rush": th_clock_rush,
            "bodo_bakes": th_bodo_bakes, "recipe": th_recipe, "stool_idea": th_stool_idea, "fast_oven": th_fast_oven}



# ---- supermarket (S-005)
SHOP_LIST = ["milk", "bread", "apple", "cheese", "eggs"]


def ins_list_at(n):
    """Bodo's shopping list: five pictures, the first n ticked off."""
    def f(v, t, ep):
        v.rect(-300, -280, 300, 280, (255, 252, 230))
        for y in range(-200, 280, 92):
            v.line([(-290, y), (290, y)], 2, (170, 200, 230))
        for i, kind in enumerate(SHOP_LIST):
            y = -190 + i * 92 + 70
            props._grocery(v, kind, -130, y, 0.8)
            v.rect(60, y - 60, 120, y, (250, 250, 250), ow=4)
            if i < n:
                v.line([(66, y - 30), (86, y - 8), (130, y - 74)], 14, (60, 170, 80))
        props.draw_clock(v, dict(x=380, y=-200, r=70, hour=8, minute=0), t)
    return f


def th_fridge_empty(v, t):           # tonight: an empty fridge and a rumbling tummy
    v.rect(-120, -200, 140, 230, (236, 240, 246))
    v.rect(-104, -184, 124, 214, (250, 252, 255), ow=2)
    for y in (-60, 60):
        v.line([(-100, y), (120, y)], 4, (190, 200, 214))
    v.ell(10, 205, 10, 6, (230, 200, 120))      # one lonely crumb
    put_toon(v, "bodo", "hug_self", "sad", -310, 230, 280, t)
    for i in range(3):
        k = (t * 1.2 + i / 3) % 1
        v.d.arc([*v.p(-330 - 40 * k, 90 - 40 * k), *v.p(-290 + 40 * k, 130 + 40 * k)], 300, 60, fill=props.OUT,
                width=v.w(4))


def th_shop_closed(v, t):            # at 8 the shutter comes down and Bodo is outside
    k = min(1.0, (t % 3) / 1.6)
    v.rect(-80, -220, 340, 230, (60, 150, 110))
    v.rect(-60, -200, 320, 230, (40, 52, 96), ow=2)
    v.rect(-60, -200, 320, -200 + 430 * k, (180, 186, 196), ow=2)
    for i in range(int(430 * k / 30)):
        v.line([(-60, -190 + i * 30), (320, -190 + i * 30)], 2, (140, 146, 156))
    if k < 0.3:
        props.draw_clock(v, dict(x=130, y=-150, r=50, hour=8, minute=0), t)
    put_toon(v, "bodo", "shock", "sad", -270, 230, 260, t)


def th_list_done(v, t):              # the dream: all five in the trolley, done in time
    props.draw_trolley(v, pd("trolley", x=60, y=230, n=5), t)
    put_toon(v, "bodo", "cheer", "grin", -260, 230, 280, t)
    props.draw_clock(v, dict(x=300, y=-150, r=60, hour=7, minute=58), t)


def th_trolley_ride(v, t):           # idea: ride the trolley like a scooter, whoosh
    put_toon(v, "bodo", "push", "grin", -60, 120, 260, t)
    props.draw_trolley(v, pd("trolley", x=90, y=230), t)
    for i in range(4):
        v.line([(-300 - i * 30, 30 + i * 50), (-200 - i * 30, 30 + i * 50)], 8, props.OUT)


def th_eggs_top(v, t):               # the eggs are on the very top shelf
    v.rect(-260, -90, 260, -70, (150, 110, 80))
    props._grocery(v, "eggs", 120, -90, 1.4)
    for i in range(3):                           # a little shine so the eggs read as THE thing up there
        a = t * 2 + i * 2.1
        v.ell(120 + math.cos(a) * 110, -120 + math.sin(a) * 40, 8, 8, (255, 230, 90), ow=0)
    arrow(v, -60, 120, 60, -100)
    put_toon(v, "bodo", "reach_up", "worried", -160, 230, 230, t)


THOUGHTS.update({"fridge_empty": th_fridge_empty, "shop_closed": th_shop_closed, "list_done": th_list_done,
                 "trolley_ride": th_trolley_ride, "eggs_top": th_eggs_top})



# ---- snowy street (S-006)
def ins_contest(v, t, ep):
    """The street contest poster: two snowmen, a medal between them, judging at 12."""
    props.draw_snowman(v, pd("snowman", x=-260, y=230, s=1.1), t)
    props.draw_snowman(v, pd("snowman", x=260, y=230, s=1.1, scarf=(60, 110, 220), hat_color=(46, 160, 110)), t)
    v.d.text(v.p(0, 40), "?", font=font(int(150 * v.k)), fill=(220, 60, 60), anchor="mm", stroke_width=v.w(5),
             stroke_fill=props.OUT)
    props.draw_medal(v, pd("medal", x=0, y=-250, r=50), t)
    props.draw_clock(v, dict(x=380, y=-190, r=70, hour=12, minute=0), t)


def th_snowman_dream(v, t):           # a giant snowman of his own, and the medal round Bodo's neck
    props.draw_snowman(v, pd("snowman", x=120, y=230, s=1.5, scarf=(60, 110, 220), hat_color=(46, 160, 110)), t)
    put_toon(v, "bodo", "proud", "proud", -200, 230, 280, t)
    props.draw_medal(v, pd("medal", x=-200, y=-30, r=26), t)


def th_ferro_wins(v, t):              # the fear: Ferro with the medal, Bodo's snowman a sad lump
    put_toon(v, "ferro", "proud", "proud", -180, 230, 330, t)
    props.draw_medal(v, pd("medal", x=-180, y=-60, r=26), t)
    props.draw_snowman(v, pd("snowman", x=200, y=230, s=0.8, balls=2, nose=0, hat=0, arms=0, eyes=0, scarf_on=0,
                             tilt=0.5), t)


def th_roll_big(v, t):                # idea: roll a little ball and it grows and grows
    for i, (x, r) in enumerate(((-260, 24), (-60, 60), (220, 120))):
        props.draw_snowball(v, pd("snowball", x=x, y=200, r=r, roll=t * 3 + i), t)
    arrow(v, -220, 120, -130, 120)
    arrow(v, 10, 120, 80, 120)


THOUGHTS.update({"snowman_dream": th_snowman_dream, "ferro_wins": th_ferro_wins, "roll_big": th_roll_big})
INSERTS.update({"contest": ins_contest})



# ---- park picnic (S-007)
def th_picnic_dream(v, t):            # the plan: Lulu and Bodo on a red blanket in the sun, sandwiches, smiles
    v.ell(300, -170, 60, 60, (255, 214, 60), ow=3)
    props.draw_blanket(v, pd("blanket", x=0, y=240, w=520), t)
    put_toon(v, "lulu", "cheer", "grin", -130, 230, 230, t)
    put_toon(v, "bodo", "present", "happy", 140, 230, 280, t, facing=-1)
    props.draw_sandwich(v, pd("sandwich", x=10, y=225), t)


def th_rain_fear(v, t):               # the fear: rain on the picnic and Lulu crying
    props.draw_rain_cloud(v, pd("rain_cloud", x=0, y=-150, w=380), t)
    put_toon(v, "lulu", "hug_self", "sad", 0, 230, 230, t)


def th_kite_idea(v, t):               # cheer her up: fly the kite!
    put_toon(v, "bodo", "reach_up", "grin", -220, 230, 260, t)
    props.draw_kite(v, pd("kite", x=150, y=-120, hx=-180, hy=0), t)
    put_toon(v, "lulu", "cheer", "grin", 200, 230, 200, t)


def th_sun_back(v, t):                # under one umbrella, the cloud gone, the sun out
    v.ell(250, -150, 60, 60, (255, 214, 60), ow=3)
    props.draw_umbrella(v, pd("umbrella", x=0, y=230, open=1.0), t)
    put_toon(v, "lulu", "stand", "grin", -60, 230, 200, t)
    put_toon(v, "bodo", "stand", "happy", 70, 230, 250, t, facing=-1)


THOUGHTS.update({"picnic_dream": th_picnic_dream, "rain_fear": th_rain_fear, "kite_idea": th_kite_idea,
                 "sun_back": th_sun_back})



# ---- laundromat (S-008)
def _stage(v, k=1.0):
    v.rect(-460 * k, -280 * k, 460 * k, 260 * k, (120, 30, 50))
    v.rect(-380 * k, -220 * k, 380 * k, 200 * k, (250, 226, 170), ow=2)
    v.rect(-460 * k, 200 * k, 460 * k, 260 * k, (150, 100, 60))
    for sx in (-1, 1):
        v.poly([(sx * 460 * k, -280 * k), (sx * 300 * k, -280 * k), (sx * 380 * k, 200 * k), (sx * 460 * k, 200 * k)],
               (200, 40, 60))


def put_vest(v, name, pose, expr, x, y, h, t, facing=1, outfit=None):
    ch = dict(toon.CHARS[name], **(outfit or {}))
    im, (ax, ay), _ = toon.draw(ch, dict(pose=toon.POSES[pose], expr=toon.EXPRS[expr], facing=facing, t=t), h * v.k)
    px, py = v.p(x, y)
    v.d._image.paste(im, (int(px - ax), int(py - ay)), im)


VEST = {"top": (250, 250, 250), "top_sh": (222, 226, 232), "stripe": None}


def th_show_dream(v, t):              # Lulu on stage with her teddy, Bodo clapping in his clean lucky jumper
    _stage(v, 0.62)
    put_toon(v, "lulu", "cheer", "grin", -40, 124, 150, t)
    props.draw_teddy(v, pd("teddy", x=70, y=124), t)
    put_toon(v, "bodo", "clap", "grin", -200, 230, 170, t)


def th_stain_fear(v, t):              # the stain: everyone in the hall pointing at it
    put_toon(v, "bodo", "hug_self", "sad", 0, 230, 280, t)
    v.ell(10, 60, 30, 24, (210, 40, 40), ow=0)
    put_toon(v, "ferro", "point", "grin", -270, 230, 320, t)
    put_toon(v, "lulu", "point", "surprised", 270, 230, 220, t, facing=-1)


def ins_show_final(v, t, ep):         # the show: Lulu and teddy in the tiny jumper, Bodo in his vest clapping hardest
    _stage(v)
    put_toon(v, "lulu", "wave", "grin", -70, 195, 230, t)
    props.draw_teddy(v, pd("teddy", x=100, y=195, wear=1.0), t)
    put_vest(v, "bodo", "cheer", "grin", -300, 285, 200, t, outfit=VEST)
    put_toon(v, "ferro", "clap", "happy", 320, 285, 230, t, facing=-1)


THOUGHTS.update({"show_dream": th_show_dream, "stain_fear": th_stain_fear})
INSERTS.update({"show_final": ins_show_final})



# ---- street + bus stop (S-009)
def th_first_day(v, t):               # the big day: Bodo's first morning at the toy shop, a rocket in his hands
    v.rect(-320, 60, 320, 230, (240, 210, 140))
    put_toon(v, "bodo", "hold_up", "grin", -60, 150, 300, t)
    props._sign_pic(v, "rocket", 90, -110, 2.4)
    props.draw_clock(v, dict(x=260, y=-150, r=60, hour=8, minute=0), t)


def th_late_fear(v, t):               # late: the shop door shut and the boss tapping his watch
    v.rect(-80, -200, 260, 230, (240, 210, 140))
    v.rect(-40, -160, 220, 230, (200, 60, 60))
    props.draw_clock(v, dict(x=90, y=-80, r=50, hour=8, minute=30), t)
    put_toon(v, "bodo", "hug_self", "sad", -250, 230, 260, t)


def th_rocket_not_palm(v, t):         # rocket = my bus; palm tree = the beach bus
    v.rect(-330, -120, -60, 120, (30, 30, 40), r=20)
    props._sign_pic(v, "rocket", -195, 0, 3.0)
    v.rect(60, -120, 330, 120, (30, 30, 40), r=20)
    props._sign_pic(v, "palm", 195, 0, 3.0)
    v.line([(-250, 180), (-210, 220), (-140, 140)], 16, (60, 170, 80))
    red_x(v, 195, 200, 40)


def ins_toy_shop(v, t, ep):           # 8 o'clock: Bodo behind the toy shop counter, Otto the driver buying a rocket
    v.rect(-470, -300, 470, 300, (250, 236, 200), ow=0)
    for i in range(4):
        props._sign_pic(v, "rocket", -380 + i * 90, -200, 1.4)
    v.rect(-470, 80, 470, 300, (200, 140, 80))
    put_toon(v, "bodo", "present", "grin", -120, 140, 300, t)
    put_toon(v, "otto", "cheer", "happy", 220, 300, 380, t, facing=-1)
    props.draw_clock(v, dict(x=360, y=-200, r=60, hour=8, minute=0), t)


THOUGHTS.update({"first_day": th_first_day, "late_fear": th_late_fear, "rocket_not_palm": th_rocket_not_palm})
INSERTS.update({"toy_shop": ins_toy_shop})



# ---- gym (S-010)
GYM_BODO = {"top": (230, 80, 80), "top_sh": (200, 60, 60), "stripe": (250, 250, 250)}
GYM_FERRO = {"top": (250, 250, 250), "top_sh": (220, 224, 232), "tie": None, "legs": (70, 74, 86)}


def th_strong_dream(v, t):            # Bodo lifting a giant barbell, Ferro's jaw dropping
    put_vest(v, "bodo", "lift", "proud", -80, 230, 280, t, outfit=GYM_BODO)
    props.draw_barbell(v, pd("barbell", x=-80, y=-80, plates=4, w=420), t)
    put_vest(v, "ferro", "shock", "shock", 240, 230, 320, t, facing=-1, outfit=GYM_FERRO)


def th_ferro_laughs(v, t):            # the fear: Ferro laughing at Bodo's tiny dumbbell
    put_vest(v, "ferro", "hug_self", "grin", -200, 230, 330, t, outfit=GYM_FERRO)
    put_vest(v, "bodo", "hold_up", "sad", 160, 230, 260, t, facing=-1, outfit=GYM_BODO)
    props.draw_dumbbell(v, pd("dumbbell", x=160, y=0), t)


def th_puff_up(v, t):                 # idea: take a huge breath and look twice as strong
    put_vest(v, "bodo", "flex", "puff", -150, 230, 220, t, outfit=GYM_BODO)
    arrow(v, -30, 80, 40, 80)
    k = 1.0 + 0.08 * math.sin(t * 4)
    put_vest(v, "bodo", "flex", "proud", 200, 230, int(300 * k), t, outfit=GYM_BODO)


THOUGHTS.update({"strong_dream": th_strong_dream, "ferro_laughs": th_ferro_laughs, "puff_up": th_puff_up})


# ---- beach (S-011)
BEACH_BODO = {"top": (120, 200, 240), "top_sh": (90, 170, 215), "stripe": (250, 250, 250)}
BEACH_FERRO = {"top": (250, 200, 80), "top_sh": (225, 170, 60), "tie": None, "legs": (240, 236, 222)}


def th_castle_dream(v, t):            # the biggest castle on the beach, flag up, Bodo the king on top, Lulu cheering
    props.draw_sandcastle(v, pd("sandcastle", x=-40, y=240, stage=3.0, flag=1.0), t)
    props.draw_sandcastle(v, pd("sandcastle", x=230, y=240, stage=2.0), t)
    put_vest(v, "bodo", "cheer", "proud", -40, 60, 160, t, outfit=BEACH_BODO)
    for i in range(4):                           # a little shine round the king
        a = t * 2 + i * 1.6
        v.ell(-40 + math.cos(a) * 120, -40 + math.sin(a) * 50, 8, 8, (255, 230, 90), ow=0)
    put_toon(v, "lulu", "cheer", "grin", -300, 240, 170, t)


def th_tide_fear(v, t):               # the fear: a wave rolls in and flattens it all
    k = (t * 0.6) % 1.0
    props.draw_sandcastle(v, pd("sandcastle", x=120, y=240, stage=3.0, flat=min(1.0, k * 1.6)), t)
    props.draw_wave(v, pd("wave", x=-160 + 300 * k, y=240, h=0.45, w=200), t)
    put_vest(v, "bodo", "hands_mouth", "shock", 340, 240, 200, t, facing=-1, outfit=BEACH_BODO)


def th_human_wall(v, t):              # idea: three friends side by side make a wall, the wave splashes on them
    props.draw_wave(v, pd("wave", x=-200, y=240, h=0.35, w=170), t)
    put_vest(v, "ferro", "push", "focused", -110, 240, 240, t, facing=-1, outfit=BEACH_FERRO)
    put_vest(v, "bodo", "push", "focused", 20, 240, 200, t, facing=-1, outfit=BEACH_BODO)
    put_toon(v, "lulu", "push", "focused", 130, 240, 150, t, facing=-1)
    props.draw_sandcastle(v, pd("sandcastle", x=300, y=240, stage=3.0, flag=1.0), t)


THOUGHTS.update({"castle_dream": th_castle_dream, "tide_fear": th_tide_fear, "human_wall": th_human_wall})


# ---- baby sitting (S-012)
def _heart(v, x, y, r, col=(240, 80, 110)):
    v.ell(x - r * 0.5, y, r * 0.6, r * 0.6, col, ow=0)
    v.ell(x + r * 0.5, y, r * 0.6, r * 0.6, col, ow=0)
    v.poly([(x - r * 1.05, y + r * 0.2), (x + r * 1.05, y + r * 0.2), (x, y + r * 1.3)], col, ow=0)


def _note(v, x, y, s=1.0):
    v.ell(x, y, 14 * s, 10 * s, (40, 40, 60), ow=0)
    v.line([(x + 12 * s, y), (x + 12 * s, y - 50 * s), (x + 30 * s, y - 40 * s)], 5, (40, 40, 60))


def th_easy_job(v, t):                # the plan: Bodo relaxing on the sofa with a book while Pip plays nicely
    props.draw_sofa(v, pd("sofa", x=-60, y=200, w=340, h=160), t)
    put_toon(v, "bodo", "sit_present", "blissful", -60, 160, 230, t)
    put_toon(v, "pip", "sit_floor", "happy", 200, 170, 120, t, facing=-1)
    props.draw_blocks(v, pd("blocks", x=280, y=170, n=2), t)
    for i in range(3):
        _heart(v, 140 + i * 70, -120 - 30 * math.sin(t * 3 + i), 18)


def th_disguise(v, t):                # idea: dress up like the one Pip loves: Mr. Ferro's moustache and glasses
    put_toon(v, "ferro", "wave", "happy", -220, 230, 300, t)
    put_toon(v, "pip", "cheer", "grin", -60, 230, 130, t, facing=-1)
    arrow(v, 20, 40, 110, 40)
    put_vest(v, "bodo", "wave", "grin", 250, 230, 240, t, facing=-1, outfit={"moustache": True, "glasses": True})


def th_lullaby(v, t):                 # idea: rock Pip to sleep with a song
    put_toon(v, "bodo", "carry", "blissful", -40, 230, 260, t)
    put_toon(v, "pip", "lie_back", "eyes_shut", -10, 60, 120, t)
    for i in range(3):
        _note(v, 140 + i * 80, -60 - 40 * ((t * 0.8 + i * 0.33) % 1.0) * 3, 1.0)


THOUGHTS.update({"easy_job": th_easy_job, "disguise": th_disguise, "lullaby": th_lullaby})


def draw_think(v, o, t, ep):
    """A cloud above the thinker's head with little puffs leading to it; pictures inside change in sequence."""
    a = ep.actors[o["a"]]
    if not a.visible.at(t)[1]:
        return
    d, W, H = v.d, v.fw, v.fh
    hx, hy = v.p(*a.joint_world(t, "head_top"))
    el, left = t - o["t0"], o["t1"] - t
    pop = ease("back", min(1.0, el / 0.35)) * min(1.0, left / 0.2)
    if pop <= 0.02:
        return
    BW, BH = W * 0.2 * pop, H * 0.2 * pop
    side = 1 if hx < W * 0.55 else -1
    mx, my = W * 0.2 * 1.08 + 16, H * 0.2 * 1.2 + 12   # keep the whole cloud (with its bumps) inside the frame
    bx = min(max(hx + side * W * 0.17, mx), W - mx)
    by = min(max(hy - H * 0.3, my), H - my)
    ow = max(3, int(H * 0.006))
    bumps = [(bx + math.cos(i / 12 * math.tau) * BW * 0.9, by + math.sin(i / 12 * math.tau) * BH * 0.85) for i in range(12)]
    rb = BH * 0.34
    trail = [(hx + (bx - hx) * f, hy - H * 0.02 + (by + BH * 0.8 - hy) * f, H * (0.012 + 0.022 * f)) for f in (0.15, 0.4, 0.68)]
    for n, (x, y, r) in enumerate(trail):  # the puffs appear one by one, from the head up
        if el > n * 0.08:
            d.ellipse([x - r - ow, y - r - ow, x + r + ow, y + r + ow], fill=props.OUT)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
    for x, y in bumps:
        d.ellipse([x - rb - ow, y - rb - ow, x + rb + ow, y + rb + ow], fill=props.OUT)
    d.ellipse([bx - BW - ow, by - BH - ow, bx + BW + ow, by + BH + ow], fill=props.OUT)
    for x, y in bumps:
        d.ellipse([x - rb, y - rb, x + rb, y + rb], fill=(255, 255, 255))
    d.ellipse([bx - BW, by - BH, bx + BW, by + BH], fill=(255, 255, 255))
    if pop < 0.6:
        return
    seg = (o["t1"] - o["t0"]) / len(o["what"])
    i = min(len(o["what"]) - 1, int(el / seg))
    k = BH * 2.8 / 600   # picture space: ~760 x 400 units around the bubble centre
    pv = props.View(d, -(bx - W / 2) / k, -(by - H / 2) / k, k, W, H)
    THOUGHTS[o["what"][i]](pv, t)


def render_frame(ep, t):
    cx, cy, z = ep.cam(t)
    k = z * SS
    bg = bg_for(ep)
    x0, y0 = cx - FW * SS / (2 * k), cy - FH * SS / (2 * k)
    box = (x0 * BG_SCALE, y0 * BG_SCALE, (x0 + FW * SS / k) * BG_SCALE, (y0 + FH * SS / k) * BG_SCALE)
    img = bg.resize((FW * SS, FH * SS), Image.BILINEAR, box=box)
    d = ImageDraw.Draw(img, "RGBA")
    v = props.View(d, cx, cy, k, FW * SS, FH * SS)
    v.d._image = img
    for dc in ep.decals:
        if dc["t0"] <= t < dc["t1"] and not dc.get("front"):
            draw_decal(v, dc)
    plist = sorted(((p.params(t, ep.actors), p) for p in ep.props.values() if p.visible.at(t)[1]), key=lambda q: q[0].get("z", 0))
    for pp, p in plist:
        if pp.get("z", 0) < 1:
            props.draw_prop(v, p.kind, pp, t)
    # actors (by layer) and front props (z >= 1) share one order, so a seat row can stand between two rows of people
    front = [(pp.get("z", 0), 1, i, ("p", pp, p)) for i, (pp, p) in enumerate(plist) if pp.get("z", 0) >= 1]
    front += [(a.spec_z, 0, i, ("a", a)) for i, a in enumerate(ep.actors.values())]
    for *_, item in sorted(front, key=lambda q: q[:3]):
        if item[0] == "p":
            props.draw_prop(v, item[2].kind, item[1], t)
            continue
        a = item[1]
        if not a.visible.at(t)[1]:
            continue
        st = a.state(t)
        ch = a.ch if not st.get("outfit") else dict(a.ch, **{k_: tuple(v_) if isinstance(v_, list) else v_
                                                              for k_, v_ in st["outfit"].items()})
        im, (ax, ay), _ = toon.draw(ch, st, a.H * k)
        sx, sy = v.p(st["x"], FLOOR + st["y"])
        if abs(st["rot"]) < 0.3:  # contact shadow on the floor
            sh = max(0.3, 1 + (st["y"] - a.ground) / 300)
            fx_, fy_ = v.p(st["x"], FLOOR + a.ground)
            d.ellipse([fx_ - a.H * k * 0.16 * sh, fy_ - a.H * k * 0.025, fx_ + a.H * k * 0.16 * sh, fy_ + a.H * k * 0.025],
                      fill=(40, 20, 10, int(70 * sh)))
        img.paste(im, (int(sx - ax), int(sy - ay)), im)
    for dc in ep.decals:
        if dc["t0"] <= t < dc["t1"] and dc.get("front"):
            draw_decal(v, dc)
    for fx in ep.fx:
        if "prop" in fx and fx["t0"] <= t <= fx["t0"] + fx.get("dur", 1.2):   # follow a held prop (hose nozzle)
            pp = ep.props[fx["prop"]].params(t, ep.actors)
            f = pp.get("face", 1) * pp.get("flip", 1)
            fx = dict(fx, x=pp["x"] + f * 40, y=pp["y"], dir=f)
        draw_fx(v, fx, t)
    for o in ep.overlays:
        if o["t0"] <= t < o["t1"]:
            if o["kind"] == "think":
                draw_think(v, o, t, ep)
            else:
                draw_overlay(img, o, t, ep)
    return img.reduce(SS)


# ---------------------------------------------------------------- audio (numpy mixer, sample accurate)
SR = 48000
_snd = {}


def load_snd(path):
    if path not in _snd:
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                           capture_output=True, check=True)
        _snd[path] = np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2).copy()
    return _snd[path]


def footsteps(ep):
    cues = []
    for a in ep.actors.values():
        for c in a.cycles:
            if not c["moves"]:
                continue
            gain = {"walk": -13, "run": -9, "tiptoe": -24, "sneak": -20}[c["kind"]]
            steps = int(abs(a.x.at(c["t1"] - 1e-3) - c["x0"]) / c["len"] * 2)
            for i in range(steps):
                frac = (i + 0.5) / max(1, steps)
                cues.append((c["t0"] + frac * (c["t1"] - c["t0"]), "footstep", gain + (2 if a.H < 380 else 0), 0.35))
    return cues


def build_audio(ep, out_wav):
    n = int((ep.length + 1) * SR)
    mix = np.zeros((n, 2), dtype=np.float32)
    rng = random.Random(7)
    used, missing = set(), set()

    def put(sig, t, gain_db):
        i = int(t * SR)
        if i >= n:
            return
        sig = sig[: n - i] * (10 ** (gain_db / 20))
        mix[i:i + len(sig)] += sig

    for t, kind, gain, mdur in ep.cues + footsteps(ep):
        fs = audio.files_for(kind)
        if not fs:
            missing.add(kind)
            continue
        f = rng.choice(fs)
        sig = load_snd(f)
        if mdur:
            m = int(mdur * SR)
            sig = sig[:m].copy()
            fade = min(len(sig), int(0.05 * SR))
            if fade:
                sig[-fade:] *= np.linspace(1, 0, fade)[:, None]
        put(sig, t, gain)
        used.add(f)
    for m in ep.music:
        fs = audio.files_for(m["kind"])
        if not fs:
            missing.add(m["kind"])
            continue
        f = rng.choice(fs)
        sig = load_snd(f)
        span = int((m["t1"] - m["t0"]) * SR)
        reps = int(np.ceil(span / len(sig)))
        bed = np.tile(sig, (reps, 1))[:span].copy()
        fl = min(span // 4, int(1.5 * SR))
        if fl:
            bed[:fl] *= np.linspace(0, 1, fl)[:, None]
            bed[-fl:] *= np.linspace(1, 0, fl)[:, None]
        put(bed, m["t0"], m["gain"])
        used.add(f)
    raw = out_wav + ".raw.wav"
    pcm = np.clip(mix, -1, 1)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", raw],
                   input=pcm.astype(np.float32).tobytes(), check=True)
    audio.master(raw, out_wav)
    os.remove(raw)
    return sorted(used), sorted(missing)


# ---------------------------------------------------------------- render driver
_ep = None


def _init(slug):
    global _ep
    _ep = Episode(slug)
    bg_for(_ep)


def _frame(args):
    i, fps = args
    return render_frame(_ep, i / fps).tobytes()


def write_meta(ep, out, used):
    sp = ep.spec
    creds = audio.credits_for(used)
    lines = [sp.get("description", ""), "", "Chapters:"]
    for t, name in ep.marks:
        lines.append(f"{int(t // 60)}:{int(t % 60):02d} {name}")
    need = [c for c in creds if not c["licence"].lower().startswith(("cc0", "public domain", "pd"))]
    if need:
        lines += ["", "Sounds:"] + [f"- {c['file']} by {c['author']} ({c['licence']}) {c['source']}" for c in need]
    lines += ["", "No words, just comedy: for everyone, everywhere. Animated in code, original characters.",
              "All sound effects and music are CC0 recordings from freesound.org."]
    meta = dict(title=sp["yt_title"], description="\n".join(lines).strip(), tags=sp.get("tags", []),
                category="Comedy", made_for_kids=False, localizations=sp.get("localizations", {}),
                length_s=round(ep.length, 1), sounds=[os.path.basename(u) for u in used])
    with open(os.path.join(out, "schedule_meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    with open(os.path.join(out, "beats.txt"), "w", encoding="utf-8") as f:
        f.write(f"{ep.slug}: {ep.length:.1f} s\n")
        for t, name in ep.marks:
            f.write(f"{t:7.1f}  {name}\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--at", type=float, action="append")
    ap.add_argument("--remux", action="store_true")
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    a = ap.parse_args()
    ep = Episode(a.slug)
    out = os.path.join(SKILL, "out", a.slug)
    os.makedirs(out, exist_ok=True)
    print(f"{a.slug}: {ep.length:.1f} s ({ep.length / 60:.1f} min), {len(ep.cues)} sound cues, marks: "
          + ", ".join(f"{m} @{t:.0f}s" for t, m in ep.marks))
    if a.stills or a.at:
        ts = a.at or [ep.length * (i + 0.5) / 8 for i in range(8)]
        for t in ts:
            p = os.path.join(out, f"at_{t:07.2f}.jpg")
            render_frame(ep, t).save(p, quality=88)
            print(" ", p)
        return
    silent = os.path.join(out, "_video.mp4")
    if not (a.remux and os.path.exists(silent)):
        nfr = int(ep.length * a.fps)
        enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{FW}x{FH}",
                                "-r", str(a.fps), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                                "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
        qa_every = max(1, nfr // 24)
        qa = []
        with mp.Pool(a.workers, initializer=_init, initargs=(a.slug,)) as pool:
            # one 6 MB frame per message: bigger chunks exhausted Windows pipe resources (OSError 1450)
            for i, buf in enumerate(pool.imap(_frame, ((i, a.fps) for i in range(nfr)), chunksize=1)):
                enc.stdin.write(buf)
                if i % qa_every == 0:
                    qa.append(Image.frombytes("RGB", (FW, FH), buf).resize((480, 270)))
                if i == int(nfr * 0.02):
                    pass
                if i % (a.fps * 20) == 0:
                    print(f"  {i / a.fps:6.1f} s / {ep.length:.0f} s", flush=True)
        enc.stdin.close()
        if enc.wait():
            raise SystemExit("video encode failed")
        sheet = Image.new("RGB", (480 * 6, 270 * ((len(qa) + 5) // 6)))
        for j, im in enumerate(qa):
            sheet.paste(im, ((j % 6) * 480, (j // 6) * 270))
        sheet.save(os.path.join(out, "qa_sheet.jpg"), quality=85)
        thumb_t = ep.spec.get("thumb_at", ep.length * 0.3)
        render_frame(ep, thumb_t).save(os.path.join(out, "thumb.jpg"), quality=92)
    wav = os.path.join(out, "_audio.wav")
    used, missing = build_audio(ep, wav)
    if missing:
        print("  no recordings yet for:", ", ".join(missing))
    final = os.path.join(out, "episode.mp4")
    tp = audio.mux(silent, wav, final)
    print(f"  true peak {tp:.1f} dBTP")
    os.remove(wav)
    write_meta(ep, out, used)
    print("  ->", final)


if __name__ == "__main__":
    main()
