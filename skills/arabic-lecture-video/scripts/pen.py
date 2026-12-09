"""The pen look: a stylus draws every scene, stroke by stroke, on grounds that alternate light and dark.

Outlines are drawn first and their colour fills in after them. Headings are written in reading order.
Anatomy scenes trace a real medical drawing (Servier Medical Art, CC BY 4.0) and then colour it in.
Pillow + numpy + FFmpeg only, so it runs in Claude's code execution environment.
"""

import json
import math
import random
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ASSETS = Path(__file__).resolve().parent.parent / "assets"
ANATOMY = ASSETS / "anatomy"
W, H, S, FPS = 1280, 720, 2, 25         # drawn at 2x, then scaled down for smooth lines
CLEAR = 0.6                             # seconds for the next ground to wipe in
TRAVEL = 0.16                           # the pen moving to the next stroke

ORANGE = (255, 122, 61)                 # the one accent
LIGHT = dict(dark=False, ground=(250, 249, 246), dot=(224, 221, 214), ink=(29, 29, 31), accent=(240, 86, 31),
             muted=(120, 120, 126), ok=(26, 136, 86), card=(255, 255, 255), soft=(255, 230, 214),
             band=(240, 237, 231))
DARK = dict(dark=True, ground=(24, 26, 33), dot=(46, 50, 60), ink=(242, 240, 235), accent=ORANGE,
            muted=(150, 153, 162), ok=(92, 196, 142), card=(36, 39, 48), soft=(76, 48, 40),
            band=(34, 37, 46))
AR_DIGITS = str.maketrans("0123456789.", "٠١٢٣٤٥٦٧٨٩٫")


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


@lru_cache(maxsize=None)
def font(size, weight="ExtraBold"):
    return ImageFont.truetype(str(ASSETS / f"Almarai-{weight}.ttf"), round(size * S))


_MEASURE = ImageDraw.Draw(Image.new("RGBA", (8, 8)))


def width_of(text, size, rtl, weight="ExtraBold"):
    return _MEASURE.textlength(text, font=font(size, weight), direction="rtl" if rtl else "ltr") / S


def wrap(text, size, max_width, rtl, lines=2, smallest=18, weight="ExtraBold"):
    """the largest size from `size` down that fits `text` in at most `lines` lines"""
    for candidate in range(size, smallest - 1, -2):
        out, line = [], ""
        for word in text.split():
            longer = f"{line} {word}".strip()
            if line and width_of(longer, candidate, rtl, weight) > max_width:
                out.append(line)
                line = word
            else:
                line = longer
        if line:
            out.append(line)
        if len(out) <= lines and all(width_of(x, candidate, rtl, weight) <= max_width for x in out):
            return out, candidate
    raise ValueError(f"Text is too long for its place: {text!r}")


def number(value, rtl):
    text = f"{value:.4g}"
    return text.translate(AR_DIGITS) if rtl else text


def library():
    return json.loads((ANATOMY / "anatomy.json").read_text(encoding="utf-8"))


# ---------- geometry ----------

def densify(pts, step=5.0):
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        n = max(1, int(math.dist(a, b) / step))
        out += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(1, n + 1)]
    return out


def wob(pts, seed, amp=1.1):
    """a slow wander, like a real hand"""
    r = random.Random(seed)
    ox = oy = 0.0
    res = []
    for x, y in pts:
        ox = clamp(ox + r.uniform(-0.45, 0.45), -amp, amp)
        oy = clamp(oy + r.uniform(-0.45, 0.45), -amp, amp)
        res.append((x + ox, y + oy))
    return res


def ell(cx, cy, rx, ry, a0=-1.9, n=72, seed=0, close=1.06):
    pts = [(cx + rx * math.cos(a0 + 2 * math.pi * close * k / n), cy + ry * math.sin(a0 + 2 * math.pi * close * k / n))
           for k in range(n + 1)]
    return wob(pts, seed, 0.9)


def rrect(x0, y0, x1, y1, r, seed=0):
    pts = []
    for cx, cy, a in [(x1 - r, y0 + r, -math.pi / 2), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, math.pi / 2), (x0 + r, y0 + r, math.pi)]:
        pts += [(cx + r * math.cos(a + k * math.pi / 16), cy + r * math.sin(a + k * math.pi / 16)) for k in range(9)]
    pts.append(pts[0])
    return wob(densify(pts), seed)


def line(pts, seed=0):
    return wob(densify(pts), seed)


def length(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))


def cut(pts, p):
    """the first fraction p of a stroke, and its pen point"""
    goal = length(pts) * p
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        d = math.dist(a, b)
        if goal <= d:
            f = goal / d if d else 1
            e = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
            out.append(e)
            return out, e
        out.append(b)
        goal -= d
    return out, pts[-1]


def sc(pts):
    return [(x * S, y * S) for x, y in pts]


# ---------- the stylus ----------

PEN_ANG = math.radians(36)
PEN_TIP = (30, 30)
REST = (1400, 820)


def make_pen(dark):
    """a stylus with soft cylindrical light and a cast shadow: graphite on light grounds, white on dark"""
    w, h = 400, 320
    WP, HP = w * S, h * S
    u = (math.cos(PEN_ANG), math.sin(PEN_ANG))
    A = lambda t: (PEN_TIP[0] + u[0] * t, PEN_TIP[1] + u[1] * t)
    P = np.zeros((HP, WP, 3), np.float32)
    AL = np.zeros((HP, WP), np.float32)
    light = np.array([-0.55, -0.83])
    ys, xs = np.mgrid[0:HP, 0:WP].astype(np.float32)

    def part(p0, p1, r0, r1, col, gloss, dark_, flat0=False, flat1=False):
        p0, p1 = np.array(p0, np.float32) * S, np.array(p1, np.float32) * S
        r0, r1 = r0 * S, r1 * S
        d = p1 - p0
        L = float(np.sqrt(d @ d))
        raw = ((xs - p0[0]) * d[0] + (ys - p0[1]) * d[1]) / (L * L)
        tau = np.clip(raw, 0, 1)
        dx, dy = xs - (p0[0] + tau * d[0]), ys - (p0[1] + tau * d[1])
        r = r0 + (r1 - r0) * tau
        dist = np.sqrt(dx * dx + dy * dy)
        a = np.clip(r - dist + 0.5, 0, 1)
        if flat0:
            a = a * np.clip(raw * L + 0.5, 0, 1)
        if flat1:
            a = a * np.clip((1 - raw) * L + 0.5, 0, 1)
        s = np.clip(-(dx * light[0] + dy * light[1]) / r, -1, 1)
        f = 1.04 - dark_ * ((s + 1) / 2) ** 1.3 - 0.08 * np.clip(dist / r, 0, 1) ** 6
        spec = gloss * np.exp(-((s + 0.5) / 0.22) ** 2)
        out = np.clip(np.array(col, np.float32)[None, None, :] * f[..., None] + 255 * spec[..., None], 0, 255)
        P[:] = out * a[..., None] + P * (1 - a[..., None])
        AL[:] = a + AL * (1 - a)

    if dark:
        part(A(38), A(330), 11, 11, (238, 238, 242), 0.20, 0.26, flat0=True)
        part(A(5), A(38), 2.2, 11, (196, 199, 206), 0.30, 0.22, flat1=True)
        band = (210, 212, 218)
    else:
        part(A(38), A(330), 11, 11, (58, 60, 68), 0.32, 0.45, flat0=True)
        part(A(5), A(38), 2.2, 11, (214, 216, 222), 0.30, 0.25, flat1=True)
        band = (120, 123, 132)
    part(A(37), A(43), 11.2, 11.2, band, 0.25, 0.30, flat0=True, flat1=True)
    al = Image.fromarray((AL * 255).astype(np.uint8))
    rgb = np.where(AL[..., None] > 1e-4, P / np.maximum(AL, 1e-4)[..., None], 0)
    pen = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")
    pen.putalpha(al)
    out = Image.new("RGBA", pen.size, (0, 0, 0, 0))
    shade = (0, 0, 0) if dark else (20, 24, 34)
    for blur, off, op in ([(10, (14, 22), 0.45), (3, (4, 7), 0.35)] if dark else [(10, (14, 22), 0.20), (3, (4, 7), 0.16)]):
        sa = al.filter(ImageFilter.GaussianBlur(blur * S)).point(lambda v, op=op: int(v * op))
        layer = Image.new("RGBA", pen.size, shade + (0,))
        layer.putalpha(sa)
        out.alpha_composite(layer, (off[0] * S, off[1] * S))
    out.alpha_composite(pen)
    return out


def draw_nib(img, pen, col):
    ux, uy = math.cos(PEN_ANG), math.sin(PEN_ANG)
    nx, ny = -uy, ux
    x, y = pen[0] * S, pen[1] * S
    r0, r1, L = 1.6 * S, 2.6 * S, 8 * S
    poly = [(x + nx * r0, y + ny * r0), (x + ux * L + nx * r1, y + uy * L + ny * r1),
            (x + ux * L - nx * r1, y + uy * L - ny * r1), (x - nx * r0, y - ny * r0)]
    d = ImageDraw.Draw(img)
    d.polygon(poly, fill=col)
    d.ellipse((x - r0, y - r0, x + r0, y + r0), fill=col)


def ground(p):
    img = Image.new("RGBA", (W * S, H * S), p["ground"] + (255,))
    d = ImageDraw.Draw(img)
    r, step = 1.5 * S, 28 * S
    for y in range(step // 2, H * S, step):
        for x in range(step // 2, W * S, step):
            d.ellipse((x - r, y - r, x + r, y + r), fill=p["dot"])
    return img


# ---------- what the pen draws ----------

class Shape:
    """outline strokes drawn by the pen; fills and overlays fade in once the outline is done"""
    settle = 0.4

    def __init__(self, strokes, fills=(), width=5, color=None, speed=1900, overlays=(), details=()):
        self.strokes, self.fills, self.overlays, self.details = strokes, list(fills), list(overlays), list(details)
        self.width, self.color = width, color
        self.total = sum(length(s) for s in strokes)
        self.dur = max(0.25, self.total / speed)
        self.start = 0.0

    def first(self):
        return self.strokes[0][0]

    def last(self):
        return self.strokes[-1][-1]

    def progress(self, t):
        return clamp((t - self.start) / self.dur)

    def pen(self, t):
        p = self.progress(t)
        if not 0 < p < 1:
            return None
        goal = self.total * p
        for s in self.strokes:
            L = length(s)
            if goal <= L:
                return cut(s, goal / L if L else 1)[1]
            goal -= L
        return None

    def draw(self, fills, inks, t):
        if t < self.start:
            return
        fd, idr = ImageDraw.Draw(fills), ImageDraw.Draw(inks)
        goal = self.total * self.progress(t)
        r = self.width * S / 2
        for s in self.strokes:
            if goal <= 0:
                break
            L = length(s)
            part, e = cut(s, min(1, goal / L if L else 1))
            idr.line(sc(part), fill=self.color, width=self.width * S, joint="curve")
            for x, y in (part[0], e):
                idr.ellipse((x * S - r, y * S - r, x * S + r, y * S + r), fill=self.color)
            goal -= L
        fa = clamp((t - self.start - self.dur) / 0.35)
        if fa > 0:
            for pts, col in self.fills:
                fd.polygon(sc(pts), fill=col + (int(255 * fa),))
            for fn in self.details:
                fn(fd, fa)
            for ov in self.overlays:
                o = ov.copy()
                o.putalpha(o.getchannel("A").point(lambda v: int(v * fa)))
                fills.alpha_composite(o)


class Text:
    """written in reading order: right to left in Arabic, left to right in English"""
    settle = 0.0

    def __init__(self, text, xy, size, color, anchor, rtl, weight="ExtraBold", speed=800):
        f = font(size, weight)
        direction = "rtl" if rtl else "ltr"
        x, y = xy[0] * S, xy[1] * S
        l, t, r, b = _MEASURE.textbbox((x, y), text, font=f, anchor=anchor, direction=direction)
        pad = 6 * S
        l, t, r, b = int(l - pad), int(t - pad), int(r + pad) + 1, int(b + pad) + 1
        self.img = Image.new("RGBA", (r - l, b - t), (0, 0, 0, 0))
        ImageDraw.Draw(self.img).text((x - l, y - t), text, font=f, fill=color, anchor=anchor, direction=direction)
        self.pos, self.box = (l, t), (l / S, t / S, r / S, b / S)
        self.rtl, self.color, self.size = rtl, color, size
        self.dur = max(0.3, (self.box[2] - self.box[0]) / speed)
        self.start = 0.0

    def _edge(self, p):
        x0, _, x1, _ = self.box
        return x1 - (x1 - x0) * p if self.rtl else x0 + (x1 - x0) * p

    def first(self):
        return (self._edge(0), (self.box[1] + self.box[3]) / 2)

    def last(self):
        return (self._edge(1), (self.box[1] + self.box[3]) / 2)

    def progress(self, t):
        return clamp((t - self.start) / self.dur)

    def pen(self, t):
        p = self.progress(t)
        if not 0 < p < 1:
            return None
        cy = (self.box[1] + self.box[3]) / 2
        return (self._edge(p), cy + math.sin(t * 38) * self.size * 0.3)

    def draw(self, layer, t):
        if t < self.start:
            return
        p = self.progress(t)
        w, h = self.img.size
        k = int(w * p)
        if k >= w:
            layer.alpha_composite(self.img, self.pos)
        elif k > 0:
            if self.rtl:
                layer.alpha_composite(self.img.crop((w - k, 0, w, h)), (self.pos[0] + w - k, self.pos[1]))
            else:
                layer.alpha_composite(self.img.crop((0, 0, k, h)), self.pos)


class Picture:
    """a finished medical drawing: the pen traces its outlines, then the colour comes in"""
    settle = 0.5

    def __init__(self, path, box, color, on_dark, seed=0, dur=2.2):
        im = Image.open(path).convert("RGBA")
        if on_dark:          # black outlines would vanish on the dark ground: lighten them toward the ink
            arr = np.array(im).astype(np.float32)
            luma = arr[..., :3] @ np.array([0.299, 0.587, 0.114], np.float32)
            k = np.clip((90 - luma) / 50, 0, 1)[..., None]
            arr[..., :3] = arr[..., :3] * (1 - k) + np.array(color, np.float32) * k
            im = Image.fromarray(arr.astype(np.uint8))
        bx, by, bw, bh = box
        scale = min(bw / im.width, bh / im.height)
        self.w, self.h = round(im.width * scale), round(im.height * scale)
        self.x0, self.y0 = bx + (bw - self.w) / 2, by + (bh - self.h) / 2
        self.color = color
        big = im.resize((self.w * S, self.h * S), Image.LANCZOS)
        self.colour = big
        white = Image.new("RGBA", big.size, (255, 255, 255, 255))
        gray = Image.alpha_composite(white, big).convert("L")
        e1 = gray.filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 38 else 0)
        e2 = big.getchannel("A").point(lambda v: 255 if v > 60 else 0).filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 0 else 0)
        edge = Image.fromarray(np.maximum(np.array(e1), np.array(e2))).filter(ImageFilter.MaxFilter(3))
        E = np.array(edge) > 0
        E[:4, :] = E[-4:, :] = False
        E[:, :4] = E[:, -4:] = False
        ys, xs = np.nonzero(E)
        if not len(xs):
            raise ValueError(f"No outline found in {path.name}.")
        rnd = np.random.default_rng(seed)
        idx = rnd.choice(len(xs), size=min(1800, len(xs)), replace=False)
        pts = np.stack([xs[idx], ys[idx]], 1).astype(float)
        start = int(np.argmin(pts[:, 1] - pts[:, 0] * 0.5))      # start at the top right
        order, left = [start], np.ones(len(pts), bool)
        left[start] = False
        cur = pts[start]
        for _ in range(len(pts) - 1):                            # a nearest-neighbour path, like a hand tracing
            cand = np.nonzero(left)[0]
            j = cand[int(np.argmin(((pts[cand] - cur) ** 2).sum(1)))]
            order.append(j)
            left[j] = False
            cur = pts[j]
        self.path = pts[order]
        r = 9 * S
        ordimg = np.full(E.shape, 10 ** 9, dtype=np.int32)
        for k in range(len(self.path) - 1, -1, -1):
            x, y = int(self.path[k][0]), int(self.path[k][1])
            ordimg[max(0, y - r):y + r, max(0, x - r):x + r] = k
        self.edge_order = np.where(E, ordimg, 10 ** 9)
        self.n = len(self.path)
        self.dur = dur
        self.start = 0.0

    def point(self, fx, fy):
        return (self.x0 + fx * self.w, self.y0 + fy * self.h)

    def _pt(self, k):
        x, y = self.path[min(k, self.n - 1)]
        return (self.x0 + x / S, self.y0 + y / S)

    def first(self):
        return self._pt(0)

    def last(self):
        return self._pt(self.n - 1)

    def progress(self, t):
        return clamp((t - self.start) / self.dur)

    def pen(self, t):
        p = self.progress(t)
        return self._pt(int(p * self.n)) if 0 < p < 1 else None

    def draw(self, fills, t):
        if t < self.start:
            return
        K = int(self.progress(t) * self.n)
        fa = ease((t - self.start - self.dur) / 0.5)
        pos = (int(self.x0 * S), int(self.y0 * S))
        if fa < 1:
            a = (np.where(self.edge_order <= K, 255, 0) * (1 - fa)).astype(np.uint8)
            ink = Image.new("RGBA", self.colour.size, self.color + (0,))
            ink.putalpha(Image.fromarray(a))
            fills.alpha_composite(ink, pos)
        if fa > 0:
            c = self.colour.copy()
            c.putalpha(c.getchannel("A").point(lambda v: int(v * fa)))
            fills.alpha_composite(c, pos)


# ---------- building a scene ----------

def arrow(p, x_from, x_to, y, seed, color=None):
    """a hand-drawn arrow from x_from to x_to, the head at x_to"""
    sign = 1 if x_to > x_from else -1
    shaft = line([(x_from, y), (x_to, y)], seed)
    head = line([(x_to - sign * 16, y - 14), (x_to, y), (x_to - sign * 16, y + 14)], seed + 1)
    return Shape([shaft, head], width=5, color=color or p["ink"], speed=1500)


def lines_at(lines, size, cx, cy, color, rtl, gap=1.3):
    """centred text lines around (cx, cy)"""
    step = size * gap
    return [Text(t, (cx, cy + (i - (len(lines) - 1) / 2) * step), size, color, "mm", rtl)
            for i, t in enumerate(lines)]


def header(lesson, scene, p, rtl, x_lo, x_hi, title_lines=1):
    edge, anchor, width = (x_hi if rtl else x_lo), ("rm" if rtl else "lm"), x_hi - x_lo
    out = []
    subject, size = wrap(lesson["subject"], 22, width, rtl, 1, 14)
    out.append(Text(subject[0], (edge, 52), size, p["muted"], anchor, rtl, speed=1400))
    tl, size = wrap(scene["title"], 52 if title_lines == 1 else 44, width, rtl, title_lines, 28)
    y = 108
    for t in tl:
        out.append(Text(t, (edge, y), size, p["ink"], anchor, rtl))
        y += size * 1.25
    if scene.get("subtitle"):
        sl, ssize = wrap(scene["subtitle"], 24, width, rtl, 2, 16)
        y += 4
        for t in sl:
            out.append(Text(t, (edge, y), ssize, p["muted"], anchor, rtl, speed=1400))
            y += ssize * 1.35
    return out, y


def build_cards(scene, p, rtl):
    nodes, layout = scene["nodes"], scene["layout"]
    n, quiz, flow = len(nodes), layout == "quiz", layout == "flow"
    gap = 96 if flow else 44
    w = min(300, (1100 - gap * (n - 1)) / n)
    x_start = (W - (n * w + gap * (n - 1))) / 2
    top, bot = (318, 462) if quiz else (290, 480)
    groups, boxes = [], []
    for i, node in enumerate(nodes):
        slot = n - 1 - i if rtl else i
        x = x_start + slot * (w + gap)
        cx, cy = x + w / 2, (top + bot) / 2
        boxes.append((x, cx))
        g = []
        if flow and i:
            px, _ = boxes[i - 1]
            a, b = (px - 14, x + w + 14) if rtl else (px + w + 14, x - 14)
            g.append(arrow(p, a, b, cy, 900 + i))
        outline = rrect(x, top, x + w, bot, 22, 40 + i)
        g.append(Shape([outline], fills=[(outline, p["card"])], color=p["ink"], speed=1700))
        if quiz:
            g.append(Text(("أ", "ب", "ج", "د")[i] if rtl else "ABCD"[i], (cx, top + 30), 24, p["muted"], "mm", rtl))
            label, size = wrap(node["label"], 34, w - 36, rtl, 2, 18)
            g += lines_at(label, size, cx, cy + 14, p["ink"], rtl)
        elif node.get("value"):
            vl, vsize = wrap(node["value"], 56, w - 36, rtl, 1, 30)
            g.append(Text(vl[0], (cx, top + 64), vsize, p["accent"], "mm", rtl))
            label, size = wrap(node["label"], 28, w - 36, rtl, 2, 18)
            g += lines_at(label, size, cx, bot - 54, p["ink"], rtl)
        else:
            label, size = wrap(node["label"], 32, w - 36, rtl, 2, 18)
            g += lines_at(label, size, cx, cy, p["ink"], rtl)
        groups.append(g)
    answer = []
    if quiz:
        cx = boxes[scene["answer"]][1]
        ring = ell(cx, (top + bot) / 2, w / 2 + 28, (bot - top) / 2 + 26, a0=-2.4, seed=50, close=1.08)
        tick = line([(cx - 32, top - 58), (cx - 8, top - 32), (cx + 36, top - 84)], 51)
        answer = [Shape([ring], width=7, color=p["ok"], speed=1300), Shape([tick], width=8, color=p["ok"], speed=500)]
    return groups, answer


def gradient_under(poly, y0, y1, col, top=0.42):
    ramp = np.clip(1 - (np.arange(H * S) / S - y0) / (y1 - y0), 0, 1) * top
    ramp[np.arange(H * S) / S < y0] = top
    g = np.repeat((ramp * 255).astype(np.uint8)[:, None], W * S, axis=1)
    mask = Image.new("L", (W * S, H * S), 0)
    ImageDraw.Draw(mask).polygon(sc(poly), fill=255)
    out = Image.new("RGBA", (W * S, H * S), col + (0,))
    out.putalpha(Image.fromarray(np.minimum(g, np.array(mask))))
    return out


def build_graph(scene, p, rtl):
    gx0, gy0, gx1, gy1 = 190, 236, 1090, 528
    pts = scene["points"]
    xs, ys = [q["x"] for q in pts], [q["y"] for q in pts]
    low, high = min(0, min(ys)), max(0, max(ys))
    if high == low:
        high = low + 1
    ceiling = high + (high - low) * 0.14
    X = lambda v: gx0 + 50 + (v - xs[0]) * (gx1 - gx0 - 100) / (xs[-1] - xs[0])
    Y = lambda v: gy1 - (v - low) * (gy1 - gy0) / (ceiling - low)
    base = [Shape([line([(gx0, gy0), (gx0, gy1), (gx1, gy1)], 31)], width=5, color=p["ink"], speed=1500)]
    yl, ysize = wrap(scene["y_label"], 22, 560, rtl, 1, 14)
    base.append(Text(yl[0], (gx0, gy0 - 24), ysize, p["muted"], "lm", rtl, speed=1400))
    xl, xsize = wrap(scene["x_label"], 22, 560, rtl, 1, 14)
    base.append(Text(xl[0], (gx1, gy1 + 56), xsize, p["muted"], "rm", rtl, speed=1400))
    for q in pts:
        base.append(Text(number(q["x"], rtl), (X(q["x"]), gy1 + 26), 20, p["ink"], "mm", rtl, speed=1400))
    groups = []
    curve = [(X(q["x"]), Y(q["y"])) for q in pts]
    under = curve + [(curve[-1][0], gy1), (curve[0][0], gy1)]
    for i, (q, (x, y)) in enumerate(zip(pts, curve)):
        g = []
        if i:
            overlays = [gradient_under(under, gy0, gy1, ORANGE)] if i == len(pts) - 1 else []
            g.append(Shape([wob(densify([curve[i - 1], (x, y)]), 60 + i, 0.8)], overlays=overlays,
                           width=6, color=p["accent"], speed=900))
        dot = ell(x, y, 9, 9, seed=i, n=24)
        g.append(Shape([dot], fills=[(dot, ORANGE)], width=4, color=p["ink"], speed=1100))
        ly = y - 32 if y - 32 > gy0 - 10 else y + 32
        g.append(Text(number(q["y"], rtl), (x, ly), 24, p["accent"], "mm", rtl))
        groups.append(g)
    return base, groups


def build_anatomy(lesson, scene, p, rtl, index):
    lib = library()["pictures"][scene["picture"]]
    box = (60, 40, 560, 560) if rtl else (660, 40, 560, 560)
    pic = Picture(ANATOMY / lib["file"], box, p["ink"], p["dark"], seed=index, dur=2.4)
    head, bottom = header(lesson, scene, p, rtl, *((660, 1210) if rtl else (70, 620)), title_lines=2)
    labels = scene["labels"]
    targets = []
    for lab in labels:
        fx, fy = lab["at"] if "at" in lab else lib["points"][lab["point"]]["at"]
        targets.append(pic.point(fx, fy))
    # stack the labels in a column beside the drawing, in the order of the points from top to bottom
    lo, hi, gap = max(bottom + 34, 236), 586, 50
    order = sorted(range(len(labels)), key=lambda i: targets[i][1])
    ys, y = {}, lo
    for i in order:
        y = max(y, clamp(targets[i][1], lo, hi))
        ys[i] = y
        y += gap
    over = max(0, ys[order[-1]] - hi) if order else 0
    for i in order:
        ys[i] -= over
    lx = pic.x0 + pic.w + 46 if rtl else pic.x0 - 46
    room = (1215 - lx) if rtl else (lx - 65)
    groups = []
    for i, lab in enumerate(labels):
        tl, size = wrap(lab["text"], 28, room, rtl, 1, 16)
        tx = Text(tl[0], (lx, ys[i]), size, p["accent"], "lm" if rtl else "rm", rtl)
        sx = lx - 10 if rtl else lx + 10
        tip = targets[i]
        dot = ell(tip[0], tip[1], 5, 5, seed=70 + i, n=18)
        groups.append([tx, Shape([line([(sx, ys[i]), tip], 80 + i)], width=3, color=p["accent"], speed=1400),
                       Shape([dot], fills=[(dot, p["accent"])], width=3, color=p["accent"], speed=900)])
    return head, [pic], groups


class Scene:
    def __init__(self, pal, items, t0, t1, credit=None):
        self.pal, self.items, self.t0, self.t1, self.credit = pal, sorted(items, key=lambda it: it.start), t0, t1, credit


def place(items, t, limit):
    """draw items one after another from t; squeeze them when they would run past `limit`"""
    natural = sum(it.dur + TRAVEL for it in items)
    room = limit - t
    k = clamp(room / natural, 0.3, 1.0) if natural else 1.0
    for it in items:
        t += TRAVEL * k
        it.dur *= k
        it.start = t
        t += it.dur
    return t


def build(lesson, timing):
    """timing: per scene, the list of (cue start, cue end) in seconds"""
    rtl = lesson["language"] == "ar"
    scenes = []
    for index, (scene, cues) in enumerate(zip(lesson["scenes"], timing)):
        p = LIGHT if index % 2 == 0 else DARK
        t0, t1 = cues[0][0], cues[-1][1]
        layout = scene["layout"]
        credit = None
        if layout in {"flow", "compare", "quiz"}:
            base, _ = header(lesson, scene, p, rtl, 70, 1210)
            groups, answer = build_cards(scene, p, rtl)
            if layout == "quiz":
                base += [it for g in groups for it in g]
                groups = [answer]
            count = len(groups) if layout != "quiz" else len(scene["nodes"])
        elif layout == "graph":
            base, _ = header(lesson, scene, p, rtl, 70, 1210)
            axes, groups = build_graph(scene, p, rtl)
            base += axes
            count = len(groups)
        else:
            head, pic, groups = build_anatomy(lesson, scene, p, rtl, index)
            base = head + pic
            count = len(groups)
            credit = library()["credit"]
        # which cue reveals what (the same rule as the classic look)
        reveals, previous = [], 0
        for ci, cue in enumerate(scene["cues"]):
            if layout == "quiz":
                default = count if ci == len(scene["cues"]) - 1 else 0
            else:
                default = math.ceil(count * (ci + 1) / len(scene["cues"]))
            target = cue.get("reveal", max(default, previous))
            reveals.append((previous, target))
            previous = target
        starts = [c[0] for c in cues]
        t, items = t0 + (CLEAR if index else 0.35), []
        for ci, (a, b) in enumerate(reveals):
            limit = starts[ci + 1] if ci + 1 < len(starts) else t1 - 0.3
            if layout == "quiz":
                new = groups[0] if b >= count > a else []
            else:
                new = [it for g in groups[a:b] for it in g]
            if ci == 0:
                new = base + new          # the heading and the drawing share the first cue's time with what it reveals
            if new:
                t = place(new, max(t, starts[ci]), limit)
                items += new
        scenes.append(Scene(p, items, t0, t1, credit))
    return scenes


# ---------- frames ----------

def soft_shadow(fills):
    a = fills.getchannel("A").resize((W // 4, H // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3))
    a = a.resize(fills.size, Image.BILINEAR).point(lambda v: int(v * 0.16))
    sh = Image.new("RGBA", fills.size, (20, 24, 34, 0))
    sh.putalpha(a)
    out = Image.new("RGBA", fills.size, (0, 0, 0, 0))
    out.alpha_composite(sh, (0, 6 * S))
    return out


def pen_at(t, sc_):
    """the pen tip when nothing is being drawn: travelling, lifted during a pause, or resting off screen"""
    prev_end, prev_pt = sc_.t0, REST
    for it in sc_.items:
        if t < it.start:
            gap = it.start - prev_end
            if gap < 0.6:
                f = ease((t - prev_end) / max(gap, 1e-6))
                a, b = prev_pt, it.first()
                return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f), it
            lifted = (prev_pt[0] + 140, prev_pt[1] + 160) if prev_pt != REST else REST
            if t < it.start - 0.3:
                f = ease((t - prev_end) / 0.3)
                return (prev_pt[0] + (lifted[0] - prev_pt[0]) * f, prev_pt[1] + (lifted[1] - prev_pt[1]) * f), it
            f = ease((t - (it.start - 0.3)) / 0.3)
            b = it.first()
            return (lifted[0] + (b[0] - lifted[0]) * f, lifted[1] + (b[1] - lifted[1]) * f), it
        if t <= it.start + it.dur:
            return None, it
        prev_end, prev_pt = it.start + it.dur, it.last()
    f = ease((t - prev_end) / 0.45)
    return (prev_pt[0] + (REST[0] - prev_pt[0]) * f, prev_pt[1] + (REST[1] - prev_pt[1]) * f), None


def scene_layer(sc_, t):
    p = sc_.pal
    fills = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    inks = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    for it in sc_.items:
        if isinstance(it, Shape):
            it.draw(fills, inks, t)
        elif isinstance(it, Picture):
            it.draw(fills, t)
    layer = soft_shadow(fills) if not p["dark"] else Image.new("RGBA", fills.size, (0, 0, 0, 0))
    layer.alpha_composite(fills)
    layer.alpha_composite(inks)
    for it in sc_.items:
        if isinstance(it, Text):
            it.draw(layer, t)
    if sc_.credit:
        ImageDraw.Draw(layer).text((22 * S, 705 * S), sc_.credit, font=font(14, "Bold"), fill=p["muted"], anchor="lm")
    return layer


class Captions:
    def __init__(self, lesson, cue_times):
        self.rtl = lesson["language"] == "ar"
        self.items = [(a, b, cue.get("caption", cue["speech"]))
                      for (a, b), cue in zip(cue_times, [c for s in lesson["scenes"] for c in s["cues"]])]
        self.cache = {}

    def at(self, t):
        for i, (a, b, _) in enumerate(self.items):
            if a <= t < b:
                return i
        return len(self.items) - 1

    def image(self, i, p):
        key = (i, p["dark"])
        if key not in self.cache:
            text = self.items[i][2]
            lines, size = wrap(text, 26, 1100, self.rtl, 2, 16, "Bold")
            img = Image.new("RGBA", (W * S, 84 * S), (0, 0, 0, 0))
            d = ImageDraw.Draw(img)
            d.rounded_rectangle((64 * S, 4 * S, 1216 * S, 80 * S), radius=16 * S, fill=p["band"] + (235,))
            step = size * 1.35
            for k, ln in enumerate(lines):
                d.text((640 * S, (42 + (k - (len(lines) - 1) / 2) * step) * S), ln, font=font(size, "Bold"),
                       fill=p["ink"], anchor="mm", direction="rtl" if self.rtl else "ltr")
            self.cache[key] = img
        return self.cache[key]


def render(lesson, cue_times, timing, total, audio, output, ffmpeg):
    """write the video: cue_times is every cue's (start, end); timing groups them per scene"""
    scenes = build(lesson, timing)
    pens = {d: make_pen(d) for d in (False, True)}
    grounds = {d: ground(p) for d, p in ((False, LIGHT), (True, DARK))}
    captions = Captions(lesson, cue_times)
    cmd = [ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if audio:
        cmd += ["-i", str(audio), "-c:a", "aac", "-b:a", "96k"]
    cmd += ["-t", f"{total:.6f}", "-c:v", "libx264", "-crf", "20", "-preset", "fast", "-pix_fmt", "yuv420p",
            "-threads", "2", "-movflags", "+faststart", str(output)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    last_key, last_bytes = None, None
    for f in range(int(math.ceil(total * FPS))):
        t = f / FPS
        k = next((i for i, s in enumerate(scenes) if s.t0 <= t < s.t1), len(scenes) - 1)
        sc_ = scenes[k]
        wiping = k > 0 and t < sc_.t0 + CLEAR
        pen, nxt = None, None
        for it in sc_.items:
            pp = it.pen(t)
            if pp:
                pen, nxt = pp, it
        if pen is None:
            pen, nxt = pen_at(t, sc_)
        states = tuple(0 if t < it.start else (2 if t > it.start + it.dur + it.settle else f) for it in sc_.items)
        key = (k, states, None if pen is None else (round(pen[0], 1), round(pen[1], 1)), captions.at(t))
        if not wiping and key == last_key:
            proc.stdin.write(last_bytes)
            continue
        if wiping:
            prev = scenes[k - 1]
            fw = ease((t - sc_.t0) / CLEAR)
            b = int(W * S * (1 - fw))
            img = grounds[prev.pal["dark"]].copy()
            img.paste(grounds[sc_.pal["dark"]].crop((b, 0, W * S, H * S)), (b, 0))
            old = scene_layer(prev, t)
            fade = clamp((t - sc_.t0) / 0.45)
            old.putalpha(old.getchannel("A").point(lambda v: int(v * (1 - fade))))
            if b > 0:
                img.alpha_composite(old.crop((0, 0, b, H * S)))
            ImageDraw.Draw(img).rectangle((b - 2 * S, 0, b + S, H * S), fill=ORANGE)
        else:
            img = grounds[sc_.pal["dark"]].copy()
        img.alpha_composite(scene_layer(sc_, t))
        if pen is not None and not wiping:
            img.alpha_composite(pens[sc_.pal["dark"]], (int((pen[0] - PEN_TIP[0]) * S), int((pen[1] - PEN_TIP[1]) * S)))
            draw_nib(img, pen, nxt.color if nxt is not None else sc_.pal["ink"])
        img.alpha_composite(captions.image(captions.at(t), sc_.pal), (0, 610 * S))
        last_bytes = img.convert("RGB").resize((W, H), Image.LANCZOS).tobytes()
        last_key = key
        proc.stdin.write(last_bytes)
    proc.stdin.close()
    if proc.wait():
        raise RuntimeError("FFmpeg could not write the video.")
