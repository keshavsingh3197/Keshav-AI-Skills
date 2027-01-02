"""Detailed, anti-aliased vehicles for the long-form renderer: a car seen from the side, front, rear, top and
three-quarter view.

Every view is drawn at SS x resolution on its own transparent layer and scaled down (smooth edges), then pasted onto
the scene. Units: the car is 600 long (x -300..300, front at +x), the ground is at y = +32, so the footprint matches
the old car_side and existing scene placements still line up.

    car(d, cx, by, s, t, view="side", lights=True, moving=False, colour="#c33d3d", hazard=False, flip=False)
"""
import math

from PIL import Image, ImageDraw, ImageOps

SS = 3          # supersampling factor
O = "#111111"   # outline


def _shade(hex_col, k):
    """Lighter (k > 1) or darker (k < 1) version of a #rrggbb colour."""
    h = hex_col.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    if k >= 1:
        r, g, b = (int(c + (255 - c) * (k - 1)) for c in (r, g, b))
    else:
        r, g, b = (int(c * k) for c in (r, g, b))
    return "#%02x%02x%02x" % (max(0, min(255, r)), max(0, min(255, g)), max(0, min(255, b)))


class Pen:
    """Draws in car units onto a supersampled layer: P(x, y) -> layer pixels."""

    def __init__(self, x0, y0, x1, y1, s):
        self.x0, self.y0, self.k = x0, y0, s * SS
        w, h = int((x1 - x0) * self.k) + 2, int((y1 - y0) * self.k) + 2
        self.im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im, "RGBA")
        self.lw = max(2, int(5 * self.k / SS * SS))

    def P(self, x, y):
        return ((x - self.x0) * self.k, (y - self.y0) * self.k)

    def pts(self, seq):
        return [self.P(x, y) for x, y in seq]

    def box(self, x0, y0, x1, y1):
        return (*self.P(x0, y0), *self.P(x1, y1))

    def poly(self, seq, fill, outline=O, w=1.0):
        self.d.polygon(self.pts(seq), fill=fill, outline=outline, width=max(1, int(self.lw * w)) if outline else 0)

    def ell(self, x0, y0, x1, y1, fill, outline=O, w=1.0):
        self.d.ellipse(self.box(x0, y0, x1, y1), fill=fill, outline=outline, width=max(1, int(self.lw * w)) if outline else 0)

    def rect(self, x0, y0, x1, y1, fill, r=0, outline=O, w=1.0):
        self.d.rounded_rectangle(self.box(x0, y0, x1, y1), radius=int(r * self.k), fill=fill, outline=outline,
                                 width=max(1, int(self.lw * w)) if outline else 0)

    def line(self, seq, fill, w=1.0):
        self.d.line(self.pts(seq), fill=fill, width=max(1, int(self.lw * w)), joint="curve")

    def done(self):
        return self.im.resize((max(1, self.im.width // SS), max(1, self.im.height // SS)), Image.LANCZOS)


GLASS, GLASS_HI, TYRE, RIM, TRIM = "#1d2c47", "#4f6d96", "#161616", "#c9ced6", "#2a2c31"


def _wheel(p, wx, wy, r, t, moving):
    p.ell(wx - r, wy - r, wx + r, wy + r, TYRE)
    p.ell(wx - r * 0.86, wy - r * 0.86, wx + r * 0.86, wy + r * 0.86, None, "#2e2e2e", 0.5)  # sidewall
    rr = r * 0.62
    p.ell(wx - rr, wy - rr, wx + rr, wy + rr, RIM, "#6d727a", 0.6)
    a0 = t * 14 if moving else 0.4
    for k in range(5):  # spokes
        a = a0 + k * 2 * math.pi / 5
        p.line([(wx + math.cos(a) * rr * 0.25, wy + math.sin(a) * rr * 0.25), (wx + math.cos(a) * rr * 0.92, wy + math.sin(a) * rr * 0.92)],
               "#8b9099", 1.2)
    p.ell(wx - rr * 0.28, wy - rr * 0.28, wx + rr * 0.28, wy + rr * 0.28, "#5b6068", "#3b3f45", 0.5)


def _side(p, t, colour, lights, moving, hazard):
    dark, light = _shade(colour, 0.72), _shade(colour, 1.35)
    p.ell(-330, 18, 330, 46, (0, 0, 0, 90), None)  # ground shadow
    for wx in (-178, 182):  # wheel wells behind the body
        p.ell(wx - 66, -84, wx + 66, 48, "#0e0e0e", None)
    body = [(-300, 12), (-308, -36), (-296, -78), (-240, -92), (-196, -168), (-150, -176), (90, -178), (120, -170),
            (182, -102), (262, -88), (300, -70), (310, -40), (304, 12)]
    p.poly(body, colour)
    p.poly([(-300, 12), (-306, -26), (306, -24), (304, 12)], dark, None)  # rocker/lower body shade
    for wx in (-178, 182):  # wheel arch cut-outs over the shading
        p.d.chord(p.box(wx - 64, -82, wx + 64, 46), 180, 360, fill="#0e0e0e", outline=O, width=p.lw)
    p.line([(-292, -80), (-236, -88), (180, -96), (296, -66)], light, 0.9)  # shoulder highlight
    glass = [(-222, -98), (-186, -160), (-146, -168), (86, -170), (110, -163), (164, -102)]
    p.poly(glass, GLASS)
    p.poly([(-120, -166), (-80, -166), (-150, -100), (-190, -100)], GLASS_HI, None)  # reflection stripes
    p.poly([(20, -168), (44, -168), (-20, -100), (-44, -100)], GLASS_HI, None)
    p.rect(-46, -168, -28, -98, TRIM, 2, None)  # B-pillar
    p.line(glass + [glass[0]], O, 1.0)
    for a, b in (((-212, -94), (-210, -84)), ((-36, -96), (-40, 4)), ((156, -98), (150, -84))):  # door cuts (stop at the arches)
        p.line([a, b], _shade(colour, 0.55), 0.7)
    for hx in (-196, -16):  # handles
        p.rect(hx, -74, hx + 34, -64, _shade(colour, 0.6), 4, None)
    p.poly([(150, -104), (182, -126), (204, -120), (198, -98), (168, -94)], colour)  # side mirror
    p.poly([(188, -120), (200, -117), (196, -101), (184, -103)], GLASS, None)
    p.ell(-250, -66, -230, -46, _shade(colour, 0.8), _shade(colour, 0.5), 0.5)  # fuel cap
    p.line([(-160, -176), (-176, -214)], "#222", 0.6)  # antenna
    p.rect(240, -30, 312, 10, TRIM, 8)  # bumpers
    p.rect(-312, -30, -252, 10, TRIM, 8)
    p.poly([(262, -84), (302, -68), (304, -52), (268, -58)], "#fff6c8" if lights else "#e9eef5")  # headlight
    p.poly([(-308, -74), (-284, -80), (-282, -54), (-308, -50)], "#ff3b30" if lights else "#c0221a")  # taillight
    blink = hazard and int(t * 2.5) % 2 == 0
    p.rect(214, -62, 236, -54, "#ffb020" if blink else "#d98a1a", 3, None)  # side indicator
    for wx in (-178, 182):
        _wheel(p, wx, -20, 52, t, moving)


def _face(p, t, colour, lights, hazard, rear):
    dark, light = _shade(colour, 0.72), _shade(colour, 1.3)
    p.ell(-280, 14, 280, 46, (0, 0, 0, 90), None)
    for sx in (-1, 1):  # tyres peeking under the body
        p.rect(sx * 222 - 30, -34, sx * 222 + 30, 34, TYRE, 10)
    p.poly([(-150, -204), (150, -204), (186, -104), (236, -92), (240, 12), (-240, 12), (-236, -92), (-186, -104)], colour)
    p.poly([(-240, -20), (240, -20), (240, 12), (-240, 12)], dark, None)
    glass = [(-134, -192), (134, -192), (166, -110), (-166, -110)]
    p.poly(glass, GLASS)
    p.poly([(-60, -190), (-20, -190), (-80, -112), (-120, -112)], GLASS_HI, None)
    p.line([(-236, -92), (236, -92)], light, 0.8)
    for sx in (-1, 1):  # mirrors
        p.poly([(sx * 180, -112), (sx * 238, -128), (sx * 246, -100), (sx * 190, -96)], colour)
        p.poly([(sx * 200, -116), (sx * 238, -124), (sx * 242, -104), (sx * 204, -102)], GLASS if not rear else colour, None)
    blink = hazard and int(t * 2.5) % 2 == 0
    if not rear:
        p.line([(-110, -116), (-10, -132)], "#222", 0.6)  # wipers
        p.line([(30, -116), (130, -132)], "#222", 0.6)
        for sx in (-1, 1):
            p.poly([(sx * 214, -80), (sx * 120, -78), (sx * 118, -54), (sx * 206, -52)], "#fff6c8" if lights else "#e8eef6")
            p.ell(sx * 168 - 16, -76, sx * 168 + 16, -56, "#ffffff", None)
            p.rect(sx * 226 - 8, -84, sx * 226 + 8, -70, "#ffb020" if blink else "#d98a1a", 3, None)
            p.ell(sx * 186 - 12, -12, sx * 186 + 12, 6, "#f2f2e8", None)  # fog lamps
        p.rect(-104, -80, 104, -40, "#16181c", 10)  # grille
        for y in (-70, -60, -50):
            p.line([(-96, y), (96, y)], "#3a3d44", 0.6)
        p.ell(-14, -72, 14, -48, "#c9ced6", "#555", 0.5)  # badge
    else:
        p.rect(-40, -198, 40, -190, "#ff3b30" if lights else "#a01810", 2, None)  # high brake light
        for sx in (-1, 1):
            p.poly([(sx * 236, -88), (sx * 150, -86), (sx * 150, -62), (sx * 200, -60), (sx * 210, -40), (sx * 236, -42)],
                   "#ff3b30" if lights else "#c0221a")
            p.rect(sx * 222 - 10, -58, sx * 222 + 10, -46, "#ffb020" if blink else "#e9e9e9", 3, None)
        p.line([(-150, -74), (150, -74)], _shade(colour, 0.55), 0.6)  # boot line
        p.rect(-26, -66, 26, -54, "#c9ced6", 3, None)  # badge
        p.rect(-180, 4, -150, 14, "#555", 4, None)  # exhaust
    p.rect(-236, -36, 236, 12, TRIM, 10)  # bumper
    p.rect(-66, -30, 66, -6, "#ffffff", 3)  # number plate
    p.d.text(p.P(0, -18), "DL 3C 2107", fill="#111", anchor="mm",
             font=_font(int(15 * p.k)))


def _top(p, t, colour, moving):
    dark, light = _shade(colour, 0.75), _shade(colour, 1.25)
    p.rect(-296, -116, 316, 146, (0, 0, 0, 80), 70, None)  # shadow, offset
    for wx in (-180, 180):
        for sy in (-1, 1):
            p.rect(wx - 44, sy * 128 - 16, wx + 44, sy * 128 + 16, TYRE, 8)
    p.rect(-300, -130, 300, 130, colour, 70)
    p.poly([(150, -112), (230, -100), (230, 100), (150, 112)], light, None)  # hood shine
    p.line([(170, -60), (280, -50)], dark, 0.6)
    p.line([(170, 60), (280, 50)], dark, 0.6)
    p.poly([(70, -108), (150, -116), (150, 116), (70, 108)], GLASS)  # windscreen
    p.poly([(-210, -104), (-160, -110), (-160, 110), (-210, 104)], GLASS)  # rear glass
    p.rect(-160, -110, 72, 110, _shade(colour, 0.9), 24)  # roof
    p.rect(-120, -60, 20, 60, light, 16, None)  # roof shine
    for sy in (-1, 1):
        p.poly([(80, sy * 130), (110, sy * 152), (126, sy * 146), (110, sy * 128)], colour)  # mirrors
        p.rect(284, sy * 96 - 18, 300, sy * 96 + 18, "#fff6c8", 4, None)  # headlights
        p.rect(-300, sy * 96 - 18, -286, sy * 96 + 18, "#c0221a", 4, None)  # taillights


def _three_quarter(p, t, colour, lights, moving, hazard):
    """Front three-quarter view: the left flank recedes to the left, the front face is foreshortened on the right."""
    dark, light = _shade(colour, 0.72), _shade(colour, 1.35)
    p.ell(-300, 16, 350, 50, (0, 0, 0, 90), None)
    p.rect(286, -20, 326, 36, TYRE, 10, None)  # far front tyre peeking under the face
    for wx, rw in ((-176, 0.82), (88, 0.9)):  # wheel wells
        p.ell(wx - 64 * rw, -82, wx + 64 * rw, 46, "#0e0e0e", None)
    flank = [(-280, 12), (-290, -36), (-278, -78), (-228, -90), (-188, -160), (-150, -168), (40, -170), (70, -162),
             (132, -100), (152, -88), (152, 12)]
    p.poly(flank, colour)
    p.poly([(-280, 12), (-286, -26), (152, -26), (152, 12)], dark, None)
    face = [(152, 12), (152, -88), (132, -100), (300, -106), (332, -86), (336, 12)]
    p.poly(face, _shade(colour, 0.9))
    p.poly([(132, -100), (300, -106), (332, -86), (152, -88)], light, None)  # hood top catching light
    p.poly([(40, -170), (70, -162), (232, -170), (204, -178)], _shade(colour, 1.1))  # roof edge
    glass = [(70, -162), (232, -170), (300, -106), (132, -100)]
    p.poly(glass, GLASS)  # windscreen
    p.poly([(150, -164), (176, -165), (196, -103), (170, -102)], GLASS_HI, None)
    for wx, rw in ((-176, 0.82), (88, 0.9)):
        p.d.chord(p.box(wx - 62 * rw, -82, wx + 62 * rw, 46), 180, 360, fill="#0e0e0e", outline=O, width=p.lw)
    side_glass = [(-210, -98), (-178, -156), (-146, -162), (36, -164), (60, -158), (118, -102)]
    p.poly(side_glass, GLASS)
    p.poly([(-110, -160), (-76, -160), (-140, -100), (-174, -100)], GLASS_HI, None)
    p.rect(-46, -164, -30, -98, TRIM, 2, None)
    p.line([(-200, -94), (-198, -84)], _shade(colour, 0.55), 0.7)
    p.line([(-38, -96), (-42, 4)], _shade(colour, 0.55), 0.7)
    for hx in (-182, -14):
        p.rect(hx, -74, hx + 30, -64, _shade(colour, 0.6), 4, None)
    p.line([(-276, -80), (-226, -88), (150, -94)], light, 0.9)
    p.poly([(120, -104), (150, -128), (170, -122), (164, -100), (136, -94)], colour)  # near mirror
    p.rect(152, -34, 338, 12, TRIM, 8)  # front bumper
    p.rect(-296, -30, -250, 10, TRIM, 8)
    p.poly([(156, -82), (200, -84), (198, -62), (158, -60)], "#fff6c8" if lights else "#e8eef6")  # headlights
    p.poly([(292, -86), (330, -84), (330, -64), (294, -64)], "#fff6c8" if lights else "#e8eef6")
    p.rect(206, -80, 286, -46, "#16181c", 6)  # grille
    for y in (-70, -60):
        p.line([(212, y), (280, y)], "#3a3d44", 0.5)
    p.ell(238, -72, 254, -56, "#c9ced6", "#555", 0.4)
    p.rect(214, -28, 278, -8, "#ffffff", 2)  # plate
    blink = hazard and int(t * 2.5) % 2 == 0
    p.rect(160, -56, 176, -48, "#ffb020" if blink else "#d98a1a", 3, None)
    _wheel(p, -176, -20, 52, t, moving)
    _wheel(p, 88, -20, 52, t, moving)


_FONTS = {}


def _font(size):
    from PIL import ImageFont
    if size not in _FONTS:
        try:
            _FONTS[size] = ImageFont.truetype("ariblk.ttf", max(6, size))
        except OSError:
            _FONTS[size] = ImageFont.load_default()
    return _FONTS[size]


def _render(view, s, t, colour, lights, moving, hazard):
    """Layer for one view and its anchor offset (layer pixel of the car origin)."""
    if view == "top":
        p = Pen(-340, -170, 340, 170, s)
        _top(p, t, colour, moving)
    elif view == "three_quarter":
        p = Pen(-340, -230, 380, 60, s)
        _three_quarter(p, t, colour, lights, moving, hazard)
    elif view in ("front", "rear"):
        p = Pen(-270, -240, 270, 60, s)
        _face(p, t, colour, lights, False if False else hazard, view == "rear")
    else:
        p = Pen(-340, -230, 340, 60, s)
        _side(p, t, colour, lights, moving, hazard)
    return p.done(), (-p.x0 * s, -p.y0 * s)


def car(d, cx, by, s, t, view="side", lights=True, moving=False, colour="#c33d3d", hazard=False, flip=False, high_beam=False):
    """Draw the car on the scene behind d (an ImageDraw of the frame). by = ground line (side/front/rear) or the car's
    centre (top). high_beam=True draws a wide bright glare beam (e.g. bouncing off dense fog)."""
    im = d._image
    bob = 3 * s * math.sin(t * 9) if moving else 0
    layer, (ax, ay) = _render(view, s, t, colour, lights, moving, hazard)
    if flip and view in ("side", "top", "three_quarter"):
        layer = ImageOps.mirror(layer)
        ax = layer.width - ax
    im.paste(layer, (int(cx - ax), int(by - ay + bob)), layer)
    if lights and view == "side":  # headlight beam, drawn straight on the frame (soft, wide)
        dirx = -1 if flip else 1
        hx = cx + dirx * 300 * s
        if high_beam:  # blinding wide white beam raised into the fog/eyes
            d.polygon([(hx, by - 68 * s), (hx + dirx * 1100 * s, by - 360 * s), (hx + dirx * 1100 * s, by + 110 * s)],
                      fill=(255, 255, 245, 105))
            d.polygon([(hx, by - 64 * s), (hx + dirx * 820 * s, by - 220 * s), (hx + dirx * 820 * s, by + 50 * s)],
                      fill=(255, 255, 255, 130))
        else:
            d.polygon([(hx, by - 64 * s), (hx + dirx * 900 * s, by - 140 * s), (hx + dirx * 900 * s, by + 70 * s)],
                      fill=(255, 246, 200, 52))
    if lights and view == "front":
        for sx in (-1, 1):
            gx, gy = cx + sx * 168 * s, by - 66 * s
            for r, a in ((90, 40), (55, 70), (30, 120)):
                d.ellipse((gx - r * s, gy - r * s, gx + r * s, gy + r * s), fill=(255, 248, 215, a))
    if lights and view == "rear":
        for sx in (-1, 1):
            gx, gy = cx + sx * 195 * s, by - 70 * s
            d.ellipse((gx - 70 * s, gy - 40 * s, gx + 70 * s, gy + 40 * s), fill=(255, 40, 30, 50))


# ----------------------------------------------------------------------------------------------- other vehicles
def _paste(d, p, cx, by, s, flip, bob=0.0, labels=()):
    """Paste the layer at (cx, by). labels = [(x, y, text, fill, size, stroke_fill or None)] are drawn afterwards on
    the frame itself so writing still reads left-to-right when the vehicle is flipped."""
    layer = p.done()
    ax, ay = -p.x0 * s, -p.y0 * s
    if flip:
        layer = ImageOps.mirror(layer)
        ax = layer.width - ax
    d._image.paste(layer, (int(cx - ax), int(by - ay + bob)), layer)
    dd = ImageDraw.Draw(d._image, "RGBA")
    for x, y, text, fill, size, stroke in labels:
        px = cx + (-x if flip else x) * s
        kw = {"stroke_width": max(1, int(2 * s)), "stroke_fill": stroke} if stroke else {}
        dd.text((px, by + y * s + bob), text, fill=fill, anchor="mm", font=_font(max(8, int(size * s))), **kw)


def _bez(*pts, n=14):
    """Points along a quadratic (3 points) or cubic (4 points) Bezier curve, for smooth outlines."""
    out = []
    for i in range(n + 1):
        u = i / n
        if len(pts) == 3:
            (x0, y0), (x1, y1), (x2, y2) = pts
            out.append(((1-u)**2*x0 + 2*(1-u)*u*x1 + u*u*x2, (1-u)**2*y0 + 2*(1-u)*u*y1 + u*u*y2))
        else:
            (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts
            out.append(((1-u)**3*x0 + 3*(1-u)**2*u*x1 + 3*(1-u)*u*u*x2 + u**3*x3,
                        (1-u)**3*y0 + 3*(1-u)**2*u*y1 + 3*(1-u)*u*u*y2 + u**3*y3))
    return out


def auto(d, cx, by, s, t, moving=False, flip=False):
    """Auto-rickshaw from the side (front at +x): rounded yellow fabric hood over a green body, a narrow nose with one
    headlight, small front wheel, open side showing the driver's handlebar and the passenger bench, grab rail,
    mudguards, spare wheel, yellow commercial plate. Ground at y = +4."""
    p = Pen(-300, -330, 300, 30, s)
    p.ell(-270, -6, 270, 22, (0, 0, 0, 90), None)
    green, yellow = "#2e8b3e", "#f2c230"
    p.ell(-296, -150, -228, -82, TYRE, None)  # spare wheel strapped on the back
    p.ell(-282, -136, -242, -96, RIM, None)
    # body tub: rounded back, low sill, rising to the nose
    tub = (_bez((-170, -40), (-262, -40), (-258, -150))
           + _bez((-258, -150), (-250, -196), (-200, -198))
           + [(120, -198)] + _bez((120, -198), (200, -190), (236, -120))
           + _bez((236, -120), (256, -70), (240, -40)))
    p.poly(tub, green)
    p.poly([(-246, -60), (244, -60), (240, -40), (-226, -40)], _shade(green, 0.7), None)  # lower shadow band
    p.line([(-250, -118), (226, -118)], _shade(green, 1.25), 0.6)  # chrome-ish body crease
    # hood: one smooth fabric curve from the back to the windscreen, yellow, with darker side curtain and seams
    hood = (_bez((-252, -196), (-262, -270), (-170, -278)) + [(80, -280)]
            + _bez((80, -280), (146, -278), (152, -230)) + [(138, -198)])
    p.poly(hood, yellow)
    p.poly(_bez((-240, -200), (-248, -256), (-176, -262)) + [(60, -264)] + _bez((60, -264), (126, -262), (130, -228))
           + [(130, -214), (-240, -214)], _shade(yellow, 0.86), None)  # fabric side, a touch darker than the roof
    p.line([(-244, -214), (132, -214)], _shade(yellow, 0.55), 0.7)  # hood's lower hem
    for sx in (-150, -40, 60):
        p.line([(sx, -276), (sx, -216)], _shade(yellow, 0.7), 0.4)  # hood ribs
    # open passenger side + bench + passenger grab rail
    p.poly(_bez((-210, -198), (-226, -196), (-226, -170)) + [(-226, -100), (-40, -100), (-40, -198)], "#2b211c")
    p.rect(-206, -146, -56, -112, "#8a3030", 10)  # bench cushion
    p.rect(-210, -186, -190, -112, "#6e2626", 6)  # backrest edge
    p.line([(-40, -196), (-40, -100)], "#c9ced6", 0.9)  # grab pole
    # driver section: windscreen with wiper, driver, handlebar
    p.poly([(-20, -198), (130, -198), (160, -150), (-20, -150)], GLASS)
    p.poly([(40, -196), (64, -196), (34, -152), (10, -152)], GLASS_HI, None)
    p.line([(120, -160), (150, -190)], "#222", 0.6)  # wiper
    p.ell(10, -196, 48, -156, "#6b4423", O, 0.5)  # driver's head
    p.rect(4, -204, 54, -188, "#2b2b2b", 6, None)  # driver's hair
    p.line([(70, -138), (104, -150), (112, -142)], "#222", 1.0)  # handlebar
    p.rect(-22, -150, 122, -100, _shade(green, 0.9), 8)  # driver's half door
    # nose: narrow front cowl with one round headlight and indicator
    p.poly(_bez((176, -150), (236, -150), (246, -78)) + [(214, -70), (190, -120)], yellow)
    p.ell(222, -132, 252, -102, "#fff6c8", O, 0.6)
    p.ell(240, -92, 254, -78, "#ffa531", O, 0.4)
    p.line([(232, -150), (240, -172)], "#222", 0.5)  # side mirror stalk
    p.ell(232, -184, 252, -168, "#3a3f47", O, 0.4)  # round mirror
    p.rect(-70, -80, 60, -54, "#f4d03f", 3)  # yellow commercial plate
    for wx, r in ((-170, 42), (186, 36)):
        p.d.chord(p.box(wx - r - 14, -40 - r - 14, wx + r + 14, -40 + r + 14), 180, 360, fill="#1a1a1a", outline=O, width=p.lw)  # mudguard
        _wheel(p, wx, -40 + (42 - r), r, t, moving)
    _paste(d, p, cx, by, s, flip, 3 * s * math.sin(t * 10) if moving else 0,
           labels=[(-5, -67, "DL 1R 4521", "#111", 16, None)])


def lorry(d, cx, by, s, t, tail=True, flip=False):
    """Decorated Indian lorry from the side (cab at +x): painted cab, wooden plank cargo body, 'HORN OK PLEASE',
    tassels, mud flaps, twin rear wheels, tail lights. Wheels sit on y = -15."""
    p = Pen(-440, -360, 410, 20, s)
    p.ell(-430, -20, 400, 8, (0, 0, 0, 90), None)
    p.rect(-430, -112, 210, -70, "#2a2a2a", 4)  # chassis
    p.rect(-420, -330, 196, -100, "#b5651d", 10)  # cargo body
    for y in range(-310, -100, 30):  # planks
        p.line([(-412, y), (188, y)], "#8a4a14", 0.5)
    for x in (-300, -110, 80):  # posts
        p.rect(x - 8, -330, x + 8, -100, "#8a4a14", 2, None)
    p.rect(-420, -330, 196, -304, "#d35400", 6, None)  # painted top band
    for i, c in enumerate(["#e74c3c", "#f1c40f", "#27ae60", "#2980b9"] * 6):  # decorated border
        x = -410 + i * 25
        if x < 186:
            p.poly([(x, -102), (x + 12, -118), (x + 24, -102)], c, None)
    p.rect(196, -270, 386, -84, "#2f5d8a", 24)  # cab
    p.poly([(250, -262), (372, -262), (378, -180), (250, -180)], GLASS)  # cab window
    p.poly([(290, -260), (312, -260), (292, -182), (270, -182)], GLASS_HI, None)
    p.rect(196, -170, 386, -150, "#f1c40f", 0, None)  # painted stripe
    for i in range(6):
        p.ell(210 + i * 30, -146, 226 + i * 30, -130, ["#e74c3c", "#27ae60", "#f39c12"][i % 3], None)
    p.rect(380, -128, 404, -84, "#2a2a2a", 6)  # bumper
    p.ell(370, -150, 398, -122, "#fff6c8", O, 0.5)  # headlight
    p.poly([(240, -260), (226, -300), (234, -300), (248, -262)], "#2a2a2a", None)  # mirror arm
    p.rect(214, -320, 238, -290, GLASS, 4)
    for x in (-380, -160, 120):  # tassels
        p.line([(x, -100), (x, -70)], "#e74c3c", 0.8)
        p.ell(x - 6, -72, x + 6, -60, "#f1c40f", None)
    if tail:
        for dy in (0, 50):
            p.rect(-432, -170 + dy, -416, -140 + dy, "#ff2a2a", 3)
    p.rect(-250, -90, -226, -20, "#111", 2, None)  # mud flaps
    p.rect(340, -90, 360, -26, "#111", 2, None)
    for wx in (-300, -180):  # twin rear axle
        _wheel(p, wx, -70, 55, t, False)
    _wheel(p, 280, -70, 55, t, False)
    _paste(d, p, cx, by, s, flip, labels=[(-112, -220, "HORN OK PLEASE", "#fff3c0", 36, "#5a2a0a")])


def fire_truck(d, cx, by, s, t, ext=0.0, ladder_to=(0, 0), ladder=None):
    """Fire engine from the side (cab at +x): red body with white stripe, roller-shutter lockers, hose reel, light bar,
    ladder on top. Wheels on y = -50. The extending ladder (ext > 0) is drawn by the caller's `ladder` function."""
    p = Pen(-400, -360, 420, 20, s)
    p.ell(-390, -10, 410, 16, (0, 0, 0, 90), None)
    red, dark = "#c62828", "#8e1b1b"
    p.rect(-380, -240, 210, -60, red, 16)  # body
    for i in range(4):  # lockers with roller shutters
        x0 = -360 + i * 140
        p.rect(x0, -226, x0 + 120, -100, "#b0b6bd", 6)
        for y in range(-218, -104, 12):
            p.line([(x0 + 6, y), (x0 + 114, y)], "#8a9098", 0.4)
        p.rect(x0 + 50, -110, x0 + 70, -102, "#555", 2, None)
    p.rect(-380, -96, 210, -80, "#f5f5f5", 0, None)  # white stripe
    p.ell(-150, -280, -70, -232, "#9e9e9e", O, 0.6)  # hose reel on top
    p.ell(-126, -268, -94, -244, "#5a5a5a", None)
    p.rect(-360, -268, 150, -252, "#d0d0d0", 4)  # stowed ladder
    for x in range(-350, 150, 28):
        p.line([(x, -268), (x, -252)], "#9a9a9a", 0.5)
    p.rect(200, -310, 404, -60, "#d32f2f", 26)  # cab
    p.poly([(250, -294), (392, -294), (396, -200), (250, -200)], GLASS)
    p.poly([(290, -292), (316, -292), (296, -202), (270, -202)], GLASS_HI, None)
    p.rect(230, -180, 300, -160, _shade(red, 0.75), 4, None)  # door handle area
    p.d.text(p.P(320, -130), "FIRE", fill="#ffffff", anchor="mm", font=_font(int(30 * p.k)))
    blink = int(t * 4) % 2
    p.rect(250, -334, 290, -312, "#ff2a2a" if blink else "#4a1010", 6)  # light bar
    p.rect(300, -334, 340, -312, "#2a5aff" if not blink else "#10183a", 6)
    p.rect(396, -110, 418, -60, "#2a2a2a", 6)  # bumper
    p.ell(392, -150, 414, -122, "#fff6c8", O, 0.5)
    p.rect(214, -330, 236, -296, GLASS, 4)  # mirror
    for wx in (-250, 40, 300):
        _wheel(p, wx, -50, 55, t, False)
    _paste(d, p, cx, by, s, False)
    if ext > 0 and ladder:
        ladder(d, cx, by, s, t, ext, ladder_to)
