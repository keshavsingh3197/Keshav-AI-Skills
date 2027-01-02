"""Race Shorts for KeshavSinghWorld: a race JSON -> a 9:16 MP4 with no voice, real sounds, results and an end card.

    python race.py <slug>             # races/<slug>.json -> out/<slug>/short.mp4, thumb.jpg, qa_sheet.png, schedule_meta.json
    python race.py <slug> --stills    # only six layout stills (fast check before a full render)
    python race.py <slug> --fps 24    # lighter render

The race is honest maths, not a simulation: every racer runs at its sourced top speed from a flying start, so its
finish time is distance / speed. The clock on screen is real seconds; the video slows down (slow motion) or speeds up
(fast forward) so the leader takes about 11 s, and says so on a badge. Close finishes (< 0.06 s) freeze as a photo
finish. Everything is drawn in code (racers.py); every sound is a real recording (audio.py).
"""
import argparse
import json
import math
import os
import random
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audio    # noqa: E402
import racers   # noqa: E402
import themes   # noqa: E402

SKILL = os.path.dirname(HERE)
FONT = os.path.join(SKILL, "assets", "fonts", "PoppinsDeva-Bold.ttf")
VW, VH = 1080, 1920
# layout (Shorts safe zone: nothing important under the bottom ~22% or the right-hand buttons)
HEAD_Y0, HEAD_Y1 = 150, 400
TRACK_Y0, TRACK_Y1 = 420, 1530
MAP_Y = 1590                # mini-map and footnote sit low: nice to have, fine if the Shorts overlay covers them
LEAD_X, FIN_X, START_X = 700, 790, 250
LEAD_SCREEN = 11.0          # seconds of video for the winner's run
HOOK, COUNT, RESULTS, END = 2.6, 3.6, 6.5, 3.0
STEP = 1.0                  # countdown: 3, 2, 1, GO! one second apart (matches the beep recording)
ACCENTS = [(255, 196, 0), (0, 200, 255), (255, 90, 120), (120, 220, 90), (190, 130, 255), (255, 140, 40), (80, 230, 200),
           (240, 240, 240)]

_fonts = {}


def font(size):
    if size not in _fonts:
        _fonts[size] = ImageFont.truetype(FONT, size)
    return _fonts[size]


def text_w(t, size):
    b = font(size).getbbox(t)
    return b[2] - b[0]


def fit(t, size, maxw):
    while size > 18 and text_w(t, size) > maxw:
        size -= 2
    return size


def shadow_text(d, xy, t, size, fill=(255, 255, 255), anchor="la", stroke=6, sc=(20, 16, 18)):
    d.text(xy, t, font=font(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sc)


def kmh_mph(v):
    return f"{v:g} km/h", f"{v / 1.609344:.0f} mph"


def fmt_time(t):
    return f"{t:.2f} s" if t < 60 else f"{int(t // 60)}:{t % 60:05.2f}"


# ---------------------------------------------------------------- race maths and timeline
def load(slug):
    p = os.path.join(SKILL, "races", slug + ".json")
    with open(p, encoding="utf-8") as f:
        r = json.load(f)
    r["slug"] = slug
    for i, x in enumerate(r["racers"]):
        x["v"] = x["speed_kmh"] / 3.6
        x["T"] = r["distance_m"] / x["v"]
        x["accent"] = tuple(x.get("accent") or ACCENTS[i % len(ACCENTS)])
        x["lane"] = i
    return r


def timeline(r, fps):
    """List of frames: dict(stage, t_real, rate, k) — k = seconds into the stage."""
    rs = sorted(r["racers"], key=lambda x: x["T"])
    T1, Tlast = rs[0]["T"], rs[-1]["T"]
    rate1 = T1 / LEAD_SCREEN
    rate2 = max(rate1, (Tlast - T1) / 7.0)
    close = [(a["T"], b["T"]) for a, b in zip(rs, rs[1:4]) if b["T"] - a["T"] < 0.15]
    freezes = [b["T"] for a, b in zip(rs, rs[1:4]) if b["T"] - a["T"] < 0.06]
    frames = []
    for i in range(int(HOOK * fps)):
        frames.append(dict(stage="hook", t=0.0, rate=rate1, k=i / fps))
    for i in range(int(COUNT * fps)):
        frames.append(dict(stage="count", t=0.0, rate=rate1, k=i / fps))
    t, rate, done_freeze = 0.0, rate1, set()
    while t < Tlast + 0.25 * rate2:
        target = rate1 if t < T1 else rate2
        for a, b in close:
            if a - 0.35 <= t <= b + 0.1:
                target = rate1 * 0.4
        rate += (target - rate) * (0.25 if target < rate else 0.06)
        t_next = t + rate / fps
        for fz in freezes:
            if t < fz <= t_next and fz not in done_freeze:
                done_freeze.add(fz)
                for j in range(int(1.6 * fps)):
                    frames.append(dict(stage="freeze", t=fz, rate=0.0, k=j / fps, fz=fz))
                t_next = fz + 1e-6
                break
        t = t_next
        frames.append(dict(stage="race", t=min(t, Tlast + 1), rate=rate, k=0))
    for i in range(int(RESULTS * fps)):
        frames.append(dict(stage="results", t=Tlast, rate=0, k=i / fps))
    for i in range(int(END * fps)):
        frames.append(dict(stage="end", t=Tlast, rate=0, k=i / fps))
    return frames, rs


# ---------------------------------------------------------------- drawing
class Scene:
    def __init__(self, r, fps):
        self.r, self.fps = r, fps
        self.n = len(r["racers"])
        self.lane_h = (TRACK_Y1 - TRACK_Y0) / self.n
        self.theme = themes.get(r.get("theme", "savanna"))
        self.bg = self.theme.background(VW, VH, HEAD_Y1, TRACK_Y0, TRACK_Y1)
        self.scenery = self.theme.scenery(VW * 3, TRACK_Y0 - HEAD_Y1 + 40, random.Random(r.get("seed", 7)))
        self.lanes = self.theme.lanes(VW, TRACK_Y1 - TRACK_Y0, self.n)
        self.cycles = {}
        for x in r["racers"]:
            rig = racers.RIGS[x["rig"]]()
            im, _ = racers.sprite(rig, 0.0, racers.H)
            bb = im.getbbox()
            # scale so the drawn figure (not the empty canvas) fills the lane; keep long animals within 300 px
            k = min(self.lane_h * 1.05 * x.get("scale", rig.get("vis", 1.0)) / (bb[3] - bb[1]), 330 / (bb[2] - bb[0]))
            self.cycles[x["name"]] = racers.cycle(rig, int(racers.H * k))
        self.icons = {x["name"]: racers.sprite(racers.RIGS[x["rig"]](), 0.25, 120)[0] for x in r["racers"]}
        self.d_m = r["distance_m"]
        # zoom: when the winner finishes, keep the first five racers on screen (between 10 and 40 px per metre)
        rs = sorted(r["racers"], key=lambda q: q["T"])
        k = min(4, len(rs) - 1)
        gap = self.d_m - rs[k]["v"] * rs[0]["T"]
        self.ppm = r.get("ppm") or max(10.0, min(40.0, (LEAD_X - 60) / max(gap, 1.0)))
        self.cam0 = -START_X / self.ppm

    def cam(self, t):
        lead = max(x["v"] * t for x in self.r["racers"])
        return min(max(self.cam0, min(lead, self.d_m) - LEAD_X / self.ppm), self.d_m - FIN_X / self.ppm)

    def sx(self, pos, cam):
        return (pos - cam) * self.ppm

    def track(self, img, t, cam, finished):
        d = ImageDraw.Draw(img, "RGBA")
        img.paste(self.lanes, (0, TRACK_Y0))
        # distance marks every 10 m, start and finish
        step = next(st for st in (5, 10, 20, 50, 100, 200, 500, 1000, 5000) if st * self.ppm >= 120)
        m = math.floor(cam / step) * step
        while self.sx(m, cam) < VW + 50:
            x = self.sx(m, cam)
            if 0 < m < self.d_m:
                d.line([(x, TRACK_Y0), (x, TRACK_Y1)], fill=(255, 255, 255, 70), width=3)
                shadow_text(d, (x, TRACK_Y0 - 6), f"{m:g} m", 26, anchor="mb", stroke=4)
            m += step
        for pos, label in ((0, "START"), (self.d_m, "FINISH")):
            x = self.sx(pos, cam)
            if -40 < x < VW + 40:
                if label == "FINISH":
                    sq = 16
                    for yy in range(int(TRACK_Y0), int(TRACK_Y1), sq):
                        for c in range(2):
                            col = (250, 250, 250) if ((yy // sq) + c) % 2 == 0 else (20, 20, 20)
                            d.rectangle([x + c * sq - sq, yy, x + c * sq, yy + sq], fill=col)
                else:
                    d.line([(x, TRACK_Y0), (x, TRACK_Y1)], fill=(255, 255, 255), width=8)
                shadow_text(d, (x, TRACK_Y0 - 6), label, 30, anchor="mb", fill=(255, 230, 90) if label == "FINISH" else
                            (255, 255, 255), stroke=5)
        # racers, top lane first so lower lanes overlap upper ones naturally
        for x in self.r["racers"]:
            pos = min(x["v"] * t, self.d_m)
            lane_y = TRACK_Y0 + x["lane"] * self.lane_h
            cyc = self.cycles[x["name"]]
            moving = x["v"] * t < self.d_m and t > 0
            ph = (x["v"] * t / x.get("cycle_m", racers.RIGS[x["rig"]]().get("cycle_m", 5.0))) % 1.0
            if not moving and t > 0:   # finished: slow to a trot in place
                ph = (pos / 6.0 + t * 0.3) % 1.0
            im, nose = cyc[int(ph * len(cyc)) % len(cyc)] if (moving or t > 0) else cyc[4]
            sxp = self.sx(pos, cam)
            gy = lane_y + self.lane_h - 6
            top = int(gy - im.height * (racers.GY / racers.H))
            if sxp < 30:  # behind the camera: arrow with the gap
                lead = min(max(x2["v"] * t for x2 in self.r["racers"]), self.d_m)
                yy = lane_y + self.lane_h / 2
                d.polygon([(10, yy), (40, yy - 22), (40, yy + 22)], fill=x["accent"] + (255,), outline=(20, 16, 18))
                lab = f"{x['name']}  {self.d_m - pos:.0f} m to go" if lead >= self.d_m else f"{x['name']}  -{lead - pos:.0f} m"
                d.rounded_rectangle([44, yy - 22, 56 + text_w(lab, 26), yy + 22], 12, fill=(20, 16, 18, 200))
                d.text((50, yy), lab, font=font(26), fill=x["accent"], anchor="lm")
                continue
            img.paste(im, (int(sxp - nose), top), im)
            # name chip riding with the racer
            lab = x["name"]
            cw = text_w(lab, 24) + 20
            cx = int(min(max(8, sxp - cw - 60), VW - cw - 8))
            cy = int(lane_y + 4)
            d.rounded_rectangle([cx, cy, cx + cw, cy + 34], 12, fill=(20, 16, 18, 190), outline=x["accent"] + (255,), width=2)
            d.text((cx + 10, cy + 17), lab, font=font(24), fill=(255, 255, 255), anchor="lm")
            if x["name"] in finished:
                place = finished[x["name"]]
                bx = int(self.sx(self.d_m, cam) + 16)
                by = int(lane_y + self.lane_h / 2)
                col = [(255, 200, 40), (210, 214, 222), (214, 140, 80)][place - 1] if place <= 3 else (90, 90, 100)
                d.ellipse([bx, by - 26, bx + 52, by + 26], fill=col, outline=(20, 16, 18), width=3)
                d.text((bx + 26, by), str(place), font=font(30), fill=(20, 16, 18), anchor="mm")
                shadow_text(d, (bx + 62, by), fmt_time(x["T"]), 30, anchor="lm", stroke=4)

    def header(self, img, t, title_scale=1.0):
        d = ImageDraw.Draw(img, "RGBA")
        r = self.r
        tsz = fit(r["title"].upper(), 76, VW - 80)
        shadow_text(d, (VW // 2, HEAD_Y0 + 10), r["title"].upper(), tsz, anchor="mt", fill=(255, 236, 120), stroke=7)
        shadow_text(d, (VW // 2, HEAD_Y0 + 104), r["subtitle"], 38, anchor="mt", stroke=5)
        shadow_text(d, (VW // 2, HEAD_Y0 + 160), fmt_time(t), 62, anchor="mt", fill=(255, 255, 255), stroke=7)

    def badge(self, img, rate, stage):
        """SLOW MOTION / FAST FORWARD / REAL SPEED, left of the clock, so viewers know the video is not real time."""
        if stage != "race" or rate <= 0:
            return
        d = ImageDraw.Draw(img, "RGBA")
        if rate < 0.9:
            lab, col = f"SLOW-MO {rate:.2f}×", (120, 210, 255)
        elif rate > 1.1:
            lab, col = f"FAST {rate:.0f}×", (255, 170, 80)
        else:
            lab, col = "REAL SPEED", (200, 255, 160)
        w = text_w(lab, 28) + 34
        x0, y0 = 40, HEAD_Y0 + 172
        d.rounded_rectangle([x0, y0, x0 + w, y0 + 48], 24, fill=(20, 16, 18, 210), outline=col, width=3)
        d.text((x0 + w // 2, y0 + 24), lab, font=font(28), fill=col, anchor="mm")

    def minimap(self, img, t, rate, stage):
        d = ImageDraw.Draw(img, "RGBA")
        x0, x1 = 90, 900
        d.rounded_rectangle([x0 - 30, MAP_Y - 40, x1 + 30, MAP_Y + 40], 30, fill=(20, 16, 18, 170))
        d.line([(x0, MAP_Y), (x1, MAP_Y)], fill=(255, 255, 255, 120), width=6)
        for x in sorted(self.r["racers"], key=lambda q: q["v"]):
            p = min(x["v"] * t, self.d_m) / self.d_m
            cx = x0 + (x1 - x0) * p
            d.ellipse([cx - 14, MAP_Y - 14, cx + 14, MAP_Y + 14], fill=x["accent"], outline=(20, 16, 18), width=3)
        d.text((x1 + 6, MAP_Y - 30), "🏁" if False else "", font=font(20))
        d.text((VW // 2, MAP_Y + 62), self.r.get("footnote", "Top speeds · flying start · sources in description"),
               font=font(24), fill=(255, 255, 255, 210), anchor="mm")

    def base(self, cam):
        img = self.bg.copy()
        off = int(-cam * self.ppm * 0.25) % self.scenery.width
        y = HEAD_Y1 - 40
        img.paste(self.scenery, (off - self.scenery.width, y), self.scenery)
        img.paste(self.scenery, (off, y), self.scenery)
        return img

    def frame(self, f, rs):
        st, t = f["stage"], f["t"]
        if st in ("results", "end"):
            return self.results(f, rs) if st == "results" else self.end(f, rs)
        cam = self.cam(t)
        img = self.base(cam)
        finished = {x["name"]: i + 1 for i, x in enumerate(rs) if x["T"] <= t + 1e-9}
        self.track(img, t, cam, finished)
        self.header(img, t)
        self.minimap(img, t, f["rate"], st)
        self.badge(img, f["rate"], st)
        d = ImageDraw.Draw(img, "RGBA")
        if st == "hook":
            k = f["k"]
            d.rectangle([0, TRACK_Y0, VW, TRACK_Y1], fill=(0, 0, 0, 90))
            s = 1.0 + 0.06 * math.sin(k * 6)
            shadow_text(d, (VW // 2, (TRACK_Y0 + TRACK_Y1) // 2 - 60), self.r.get("hook", "WHO WINS?"), int(118 * s),
                        anchor="mm", fill=(255, 230, 70), stroke=10)
            shadow_text(d, (VW // 2, (TRACK_Y0 + TRACK_Y1) // 2 + 60), self.r.get("hook_sub", "Pick one in the comments"),
                        44, anchor="mm", stroke=6)
        elif st == "count":
            k = f["k"]
            i = int(k / STEP)
            lab = ["3", "2", "1", "GO!"][min(i, 3)]
            p = min(1.0, (k % STEP) / STEP)
            sz = int(260 * (1.25 - 0.35 * p))
            col = (255, 255, 255) if i < 3 else (120, 255, 120)
            shadow_text(d, (VW // 2, (TRACK_Y0 + TRACK_Y1) // 2), lab, sz, anchor="mm", fill=col, stroke=12)
        elif st == "freeze":
            k = f["k"]
            flash = max(0, 1 - k * 4)
            if flash:
                d.rectangle([0, 0, VW, VH], fill=(255, 255, 255, int(200 * flash)))
            pair = [x for x in rs if abs(x["T"] - f["fz"]) < 1e-9]
            prev = rs[rs.index(pair[0]) - 1]
            gap = pair[0]["T"] - prev["T"]
            place = rs.index(pair[0])
            what = "PHOTO FINISH!" if place == 1 else f"PHOTO FINISH FOR {['', '2ND', '3RD'][place - 1] if place <= 3 else ''}!"
            yb = (TRACK_Y0 + TRACK_Y1) // 2
            d.rectangle([0, yb - 110, VW, yb + 110], fill=(20, 16, 18, 215))
            shadow_text(d, (VW // 2, yb - 40), what.replace("FOR !", ""), fit(what, 84, VW - 60), anchor="mm",
                        fill=(255, 230, 70), stroke=8)
            shadow_text(d, (VW // 2, yb + 50), f"{prev['name']} by {gap:.3f} s", 48, anchor="mm", stroke=6)
        # winner banner for 1.5 s of video after the leader crosses
        if st == "race" and rs[0]["T"] <= t:
            elapsed_real = t - rs[0]["T"]
            if elapsed_real < 1.5 * max(f["rate"], 0.2):
                yb = TRACK_Y0 + 20
                w = rs[0]
                lab = f"{w['name'].upper()} WINS!"
                shadow_text(d, (VW // 2, (TRACK_Y0 + TRACK_Y1) // 2), lab, fit(lab, 96, VW - 60), anchor="mm", fill=(255, 220, 60), stroke=10)
        return img

    def backdrop(self, rs, blur):
        key = ("bd", blur)
        if key not in self.__dict__:
            self.__dict__[key] = self.base(self.cam(rs[-1]["T"])).filter(ImageFilter.GaussianBlur(blur))
        return self.__dict__[key].copy()

    def results(self, f, rs):
        img = self.backdrop(rs, 6)
        d = ImageDraw.Draw(img, "RGBA")
        d.rectangle([0, 0, VW, VH], fill=(16, 14, 22, 170))
        shadow_text(d, (VW // 2, HEAD_Y0 + 20), "RESULTS", 92, anchor="mt", fill=(255, 230, 70), stroke=8)
        shadow_text(d, (VW // 2, HEAD_Y0 + 125), self.r["subtitle"], 36, anchor="mt", stroke=4)
        n = len(rs)
        rh = min(130, (1460 - 360) / n)
        for i, x in enumerate(rs):
            appear = f["k"] - 0.25 * i
            if appear < 0:
                continue
            slide = max(0, 1 - appear * 4) * 600
            y = 360 + i * rh
            x0 = 60 + slide
            col = [(255, 200, 40), (210, 214, 222), (214, 140, 80)][i] if i < 3 else (70, 70, 84)
            d.rounded_rectangle([x0, y + 6, x0 + 900, y + rh - 6], 22, fill=(30, 26, 38, 230), outline=col, width=4)
            d.ellipse([x0 + 16, y + rh / 2 - 30, x0 + 76, y + rh / 2 + 30], fill=col, outline=(20, 16, 18), width=3)
            d.text((x0 + 46, y + rh / 2), str(i + 1), font=font(34), fill=(20, 16, 18), anchor="mm")
            ic = self.icons[x["name"]]
            k = (rh - 16) / ic.height
            ic2 = ic.resize((int(ic.width * k), int(rh - 16)), Image.LANCZOS)
            img.paste(ic2, (int(x0 + 86), int(y + 8)), ic2)
            d.text((x0 + 86 + ic2.width + 4, y + rh / 2 - 18), x["name"], font=font(fit(x["name"], 36, 300)),
                   fill=(255, 255, 255), anchor="lm")
            km, mph = kmh_mph(x["speed_kmh"])
            d.text((x0 + 86 + ic2.width + 4, y + rh / 2 + 22), f"{km}  ·  {mph}", font=font(26), fill=(200, 200, 215),
                   anchor="lm")
            d.text((x0 + 880, y + rh / 2), fmt_time(x["T"]), font=font(40), fill=col if i < 3 else (240, 240, 240),
                   anchor="rm")
        return img

    def end(self, f, rs):
        img = self.backdrop(rs, 8)
        d = ImageDraw.Draw(img, "RGBA")
        d.rectangle([0, 0, VW, VH], fill=(16, 14, 22, 190))
        shadow_text(d, (VW // 2, 360), "WHICH RACE NEXT?", fit("WHICH RACE NEXT?", 96, VW - 80), anchor="mm",
                    fill=(255, 230, 70), stroke=8)
        for i, idea in enumerate(self.r.get("next_ideas", [])[:3]):
            y = 520 + i * 150
            w = text_w(idea, 42) + 80
            pop = min(1, max(0, (f["k"] - 0.3 * i) * 4))
            if pop <= 0:
                continue
            d.rounded_rectangle([VW // 2 - w // 2, y, VW // 2 + w // 2, y + 110], 55, fill=(40, 34, 54, int(240 * pop)),
                                outline=ACCENTS[i] + (255,), width=4)
            d.text((VW // 2, y + 55), idea, font=font(42), fill=(255, 255, 255, int(255 * pop)), anchor="mm")
        shadow_text(d, (VW // 2, 1040), "Tell us in the comments", 46, anchor="mm", stroke=5)
        ay = 1110 + 14 * math.sin(f["k"] * 6)
        d.polygon([(VW // 2 - 40, ay), (VW // 2 + 40, ay), (VW // 2, ay + 60)], fill=(255, 230, 70), outline=(20, 16, 18))
        win = rs[0]
        ic = self.icons[win["name"]]
        ic = ic.resize((ic.width * 2, ic.height * 2), Image.LANCZOS)
        img.paste(ic, (VW // 2 - ic.width // 2, 1170), ic)
        return img


# ---------------------------------------------------------------- sound plan
def sound_plan(frames, rs, fps):
    cues, beds = [], []
    t_of = lambda i: i / fps  # noqa: E731
    total = len(frames) / fps
    count0 = next(i for i, f in enumerate(frames) if f["stage"] == "count")
    race0 = next(i for i, f in enumerate(frames) if f["stage"] == "race")
    res0 = next(i for i, f in enumerate(frames) if f["stage"] == "results")
    end0 = next(i for i, f in enumerate(frames) if f["stage"] == "end")
    cues.append(("whoosh", 0.05, -6))
    cues.append(("beep", t_of(count0), -6))                     # one recording: beep, beep, beep, BEEP (1 s apart)
    cues.append(("start", t_of(count0) + 3 * STEP, -7, 0.8))
    beds.append(("music", 0.0, total, -17))
    beds.append(("cheer", t_of(count0) + 3 * STEP, t_of(res0) + 2.0, -15))
    seen = set()
    for i, f in enumerate(frames):
        if f["stage"] not in ("race", "freeze"):
            continue
        for place, x in enumerate(rs[:3]):
            if x["T"] <= f["t"] and x["name"] not in seen:
                seen.add(x["name"])
                cues.append(("ding", t_of(i), -6 if place == 0 else -9, 1.2))
        if f["stage"] == "freeze" and f["k"] == 0:
            cues.append(("shutter", t_of(i), -2, 0.35))
    cues.append(("drumroll", max(0, t_of(res0) - 1.6), -8, 1.6))
    cues.append(("whoosh", t_of(res0), -6))
    cues.append(("applause", t_of(res0) + 0.4, -8, 5.0))
    cues.append(("whoosh", t_of(end0), -8))
    return cues, beds, total


# ---------------------------------------------------------------- outputs
def write_meta(r, rs, out, used):
    creds = audio.credits_for(used)
    lines = [r.get("description", ""), "", "Results (top speed, flying start):"]
    for i, x in enumerate(rs):
        km, mph = kmh_mph(x["speed_kmh"])
        lines.append(f"{i + 1}. {x['name']} - {fmt_time(x['T'])} ({km} / {mph})")
    lines += ["", "Sources:"] + [f"- {x['name']}: {x['source']}" for x in rs]
    need = [c for c in creds if not c["licence"].lower().startswith(("cc0", "public domain", "pd"))]
    if need:
        lines += ["", "Sounds:"] + [f"- {c['file']} by {c['author']} ({c['licence']}) {c['source']}" for c in need]
    lines += ["", "Animation made in code. No real footage."]
    meta = dict(title=r["yt_title"], description="\n".join(lines).strip(), tags=r.get("tags", []),
                category="Education", made_for_kids=False, localizations=r.get("localizations", {}),
                slot=r.get("slot", "22:30 IST"), sounds=[os.path.basename(u) for u in used])
    with open(os.path.join(out, "schedule_meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)


def qa_sheet(paths, out):
    ims = [Image.open(p) for p in paths]
    w, h = 270, 480
    sheet = Image.new("RGB", (w * 6, h * ((len(ims) + 5) // 6)), (0, 0, 0))
    for i, im in enumerate(ims):
        sheet.paste(im.resize((w, h)), ((i % 6) * w, (i // 6) * h))
    sheet.save(out, quality=88)


def render(slug, fps=30, stills=False, remux=False):
    r = load(slug)
    out = os.path.join(SKILL, "out", slug)
    os.makedirs(out, exist_ok=True)
    frames, rs = timeline(r, fps)
    sc = Scene(r, fps)
    print(f"{slug}: {len(frames)} frames, {len(frames) / fps:.1f} s; winner {rs[0]['name']} {rs[0]['T']:.2f} s")
    picks = sorted({0, int(HOOK * fps) + 3} | {i for i, f in enumerate(frames) if f["stage"] in ("race", "freeze")
                                               and i % max(1, len(frames) // 14) == 0}
                   | {next(i for i, f in enumerate(frames) if f["stage"] == "results") + int(3 * fps),
                      len(frames) - 5})
    if stills:
        for n, i in enumerate(picks[:: max(1, len(picks) // 6)]):
            p = os.path.join(out, f"still_{n:02d}.png")
            sc.frame(frames[i], rs).save(p)
            print(" ", p)
        return
    silent = os.path.join(out, "_video.mp4")
    qa = []
    if remux and os.path.exists(silent):
        return finish(r, rs, frames, fps, out, silent, qa)
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}",
                            "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                            "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
    for i, f in enumerate(frames):
        im = sc.frame(f, rs)
        if i == 0:
            im.convert("RGB").save(os.path.join(out, "thumb.jpg"), quality=92)
        if i in picks:
            p = os.path.join(out, f"_qa_{i:05d}.jpg")
            im.convert("RGB").save(p, quality=85)
            qa.append(p)
        enc.stdin.write(im.convert("RGB").tobytes())
        if i % 150 == 0:
            print(f"  frame {i}/{len(frames)}", flush=True)
    enc.stdin.close()
    if enc.wait():
        raise SystemExit("ffmpeg video encode failed")
    qa_sheet(qa, os.path.join(out, "qa_sheet.jpg"))
    for p in qa:
        os.remove(p)
    finish(r, rs, frames, fps, out, silent, [])


def finish(r, rs, frames, fps, out, silent, qa):
    cues, beds, total = sound_plan(frames, rs, fps)
    wav = os.path.join(out, "_audio.wav")
    used, missing = audio.mix(cues, beds, total, wav, seed=r.get("seed", 7))
    if missing:
        print("  no recordings yet for:", ", ".join(missing), "(python get_freesound.py <kind> <freesound page>)")
    final = os.path.join(out, "short.mp4")
    tp = audio.mux(silent, wav, final)
    print(f"  true peak {tp:.1f} dBTP")
    os.remove(wav)  # keep _video.mp4 so `--remux` can redo only the sound
    write_meta(r, rs, out, used)
    print("  ->", final)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--remux", action="store_true", help="reuse out/<slug>/_video.mp4; redo only sound and outputs")
    a = ap.parse_args()
    render(a.slug, a.fps, a.stills, a.remux)


if __name__ == "__main__":
    main()
