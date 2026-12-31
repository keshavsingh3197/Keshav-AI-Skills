"""Asset gallery for visual QA: every background, every prop and the cast on contact sheets in out/_gallery/.

    python gallery.py            # all sheets
    python gallery.py props      # one sheet: bgs | props | cast | car

Look at these after changing any drawing code: an asset must read clearly at thumbnail size, have no jagged or
floating parts, and look right from every view it offers (the car: side, front, rear, top, three-quarter).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.chdir(HERE)

from PIL import Image, ImageDraw  # noqa: E402

import engine as E  # noqa: E402
import longform as L  # noqa: E402

OUT = os.path.join(HERE, "out", "_gallery")
TW, TH = 480, 270


def label(im, text):
    d = ImageDraw.Draw(im)
    d.rectangle((0, TH - 30, TW, TH), fill="#000000")
    d.text((8, TH - 26), text, fill="#ffd23f", font=E.F("ariblk.ttf", 18))
    return im


def sheet(tiles, name, cols=4):
    rows = (len(tiles) + cols - 1) // cols
    sh = Image.new("RGB", (TW * cols, TH * rows), "#202020")
    for i, t in enumerate(tiles):
        sh.paste(t, ((i % cols) * TW, (i // cols) * TH))
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name + ".png")
    sh.save(path)
    print(path)


def frame(layers, t=1.0):
    sc = dict(kind="story", dur=4, voice=[], lines=[], chips=[], layers=layers)
    return Image.fromarray(L.render_frame(sc, t))


def bgs():
    sheet([label(L.get_bg(n).resize((TW, TH)), n) for n in sorted(L._BG)], "backgrounds")


PROP_DEMO = {  # name -> (x, y, scale, opts) on a neutral street
    "car": (960, 900, 1.6, {}), "truck": (960, 950, 1.0, {}), "lorry": (960, 950, 1.0, {}), "auto": (960, 950, 1.4, {}),
    "khamba": (960, 1000, 1.0, {}), "dinner_table": (960, 1000, 1.0, {}), "table_open": (960, 1000, 1.0, {}),
    "lamp_swing": (960, 400, 1.6, {"amp": 10}), "cracks": (960, 500, 2.0, {}), "debris": (960, 0, 1.0, {}),
    "rope": (700, 300, 1.2, {"x1": 1300, "y1": 800}), "towels": (600, 700, 1.2, {"x1": 1300}),
    "kite": (960, 400, 1.6, {"x1": 700, "y1": 900}), "barrier": (700, 950, 1.0, {"up": 0.3}),
    "puppy": (960, 950, 2.0, {}), "stool": (960, 950, 1.6, {}), "balti": (960, 950, 1.4, {"splash": True}),
    "bucket": (960, 950, 1.4, {}), "angithi": (960, 950, 1.6, {}), "torch": (800, 650, 1.6, {}),
}


def props():
    tiles = []
    for n in sorted(L.LPROPS):
        x, y, s, o = PROP_DEMO.get(n, (960, 700, 1.4, {}))
        try:
            im = frame([("bg", "street-day"), ("prop", n, x, y, s, o)])
        except Exception as e:  # a prop that needs special opts: show the error so it gets a demo entry
            im = Image.new("RGB", (1920, 1080), "#400")
            ImageDraw.Draw(im).text((40, 500), f"{n}: {e}", fill="white", font=E.F("ariblk.ttf", 40))
        tiles.append(label(im.resize((TW, TH)), n))
    sheet(tiles, "props")


def car():
    views = ["side", "front", "rear", "top", "three_quarter"]
    tiles = []
    for v in views:
        bg = "road-top" if v == "top" else "street-day"
        y = 540 if v == "top" else 880
        tiles.append(label(frame([("bg", bg), ("prop", "car", 960, y, 1.8, {"view": v, "lights": False})]).resize((TW, TH)), v))
    for v in ("side", "front", "rear"):
        tiles.append(label(frame([("bg", "road-night"), ("prop", "car", 960, 880, 1.8, {"view": v, "lights": True})]).resize((TW, TH)),
                           v + " night"))
    sheet(tiles, "car")


def cast():
    names = [n for n in ["beta", "papa", "mummy", "beti", "kaka", "aurat", "doctor", "police", "fireman", "dost", "ajnabi",
                         "nakli", "sunny"] if n in E.STYLES]
    tiles = []
    for i in range(0, len(names), 4):
        grp = names[i:i + 4]
        lay = [("bg", "street-day")] + [("actor", n, 260 + k * 460, 300, 0.62 if n != "beti" else 0.5, "happy", (1, 0), {})
                                         for k, n in enumerate(grp)]
        tiles.append(label(frame(lay).resize((TW, TH)), " / ".join(grp)))
    feet = frame([("bg", "street-day")] + [("actor", n, 300 + k * 440, -500, 1.6, "happy", (1, 0), {})
                                           for k, n in enumerate(["beta", "papa", "mummy", "beti"])])
    tiles.append(label(feet.resize((TW, TH)), "feet close-up"))
    sheet(tiles, "cast", cols=2)


if __name__ == "__main__":
    which = sys.argv[1:] or ["bgs", "props", "car", "cast"]
    for w in which:
        globals()[w]()
