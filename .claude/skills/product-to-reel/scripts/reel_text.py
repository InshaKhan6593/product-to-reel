"""Draws the text of a reel: letters, shadows, boxes and how they come in. Used by edit_reel.py."""
from functools import lru_cache
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
HERE = [Path(__file__).resolve().parent / "fonts", Path("C:/Windows/Fonts"), Path("/System/Library/Fonts/Supplemental"), Path("/Library/Fonts")]
# name: files in order, weight for fonts that can change it, how narrow (1 = as drawn)
FONTS = {"serif": (("CormorantGaramond-VF.ttf",), 600, .84), "serifitalic": (("CormorantGaramond-Italic-VF.ttf",), 600, .88), "bold": (("Jost-VF.ttf",), 800, 1), "caps": (("Jost-VF.ttf",), 700, 1), "italic": (("Jost-Italic-VF.ttf",), 600, 1), "heavyitalic": (("Jost-Italic-VF.ttf",), 850, 1),
         "clean": (("Manrope-SemiBold.ttf",), None, 1), "cleanbold": (("Manrope-Bold.ttf",), None, 1), "round": (("Sora-SemiBold.ttf",), None, 1), "script": (("ITCEDSCR.TTF", "Snell Roundhand.ttc", "CormorantGaramond-Italic-VF.ttf"), 500, 1)}

@lru_cache(None)
def font(name, size):
    files, weight, _ = FONTS[name]
    for f in files:
        for d in HERE:
            if (d / f).exists():
                x = ImageFont.truetype(str(d / f), size)
                if weight:
                    try: x.set_variation_by_axes([weight])
                    except OSError: pass
                return x
    raise OSError(f"no font for {name}, looked for {files}")

def line(text, name, size, colour, track=0.0, outline=0):
    """One line as letters without shadow: colour and alpha. track = space between letters, part of the size."""
    f = font(name, size); narrow = FONTS[name][2]; x, X = 0.0, []
    for i, c in enumerate(text): X.append(x); x += (f.getlength(text[i:i + 2]) - f.getlength(text[i + 1:i + 2]) if i + 1 < len(text) else f.getlength(c)) + track * size
    pad = int(size * .45); up, down = f.getmetrics(); im = Image.new("L", (int(x) + 2 * pad, up + down + 2 * pad), 0); out = im.copy(); d, o = ImageDraw.Draw(im), ImageDraw.Draw(out)
    for c, a in zip(text, X):
        if outline: o.text((a + pad, pad), c, font=f, fill=255, stroke_width=outline, stroke_fill=255)
        d.text((a + pad, pad), c, font=f, fill=255)
    if narrow != 1: im, out = (z.resize((int(z.width * narrow), z.height), Image.LANCZOS) for z in (im, out))
    rgb = np.array([int(colour[k:k + 2], 16) for k in (5, 3, 1)], np.float32); return dict(a=np.asarray(im, np.float32) / 255, o=np.asarray(out, np.float32) / 255 if outline else None, rgb=rgb, pad=pad, base=pad + up, size=size)

@lru_cache(None)
def block(rows, lead=1.05, shadow=.55, blur=9, box=None, align="center", tint=None, fat=0, fat_colour=None):
    """rows: ((text, font, size, colour, track, outline), ...) under each other, or a row of several pieces next to each other: (("piece", ...), ("piece", ...)).
    tint = colour of the glow instead of a dark shadow. fat = makes thin letters thicker by so many pixels.
    box = colour of a box behind every row. Returns colour, alpha, and where each row starts and ends (for the wipe)."""
    L = []
    for r in rows:
        P = [line(*p) for p in (r if isinstance(r[0], tuple) else (r,))]; big = max(p["size"] for p in P); base = max(p["base"] for p in P); gap = int(big * .24); w = sum(p["a"].shape[1] - 2 * p["pad"] for p in P) + gap * (len(P) - 1); L.append((P, big, base, gap, w))
    m = 60; wide = max(l[4] for l in L) + 2 * m; y = m; Y = []
    for i, (P, big, *_ ) in enumerate(L): y += int(big * (.80 if i == 0 else lead)); Y.append(y)
    tall = y + int(L[-1][1] * .34) + m; col = np.zeros((tall, wide, 3), np.float32); al = np.zeros((tall, wide), np.float32); dark = np.zeros_like(al); bx = np.zeros_like(al); R = []
    for (P, big, base, gap, w), yb in zip(L, Y):
        x = m if align == "left" else (wide - w) // 2; R.append((max(0, yb - int(big * .95)), min(tall, yb + int(big * .38)), x, x + w))
        if box: bx[max(0, yb - int(big * .98)):yb + int(big * .40), max(0, x - int(big * .38)):x + w + int(big * .38)] = 1
        for p in P:
            a = p["a"] if not fat else np.clip(cv2.GaussianBlur(cv2.dilate(p["a"], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * fat + 1,) * 2)), (0, 0), .7), 0, 1); h, q = a.shape; x0, y0 = x - p["pad"], yb - p["base"]; sy, sx = max(0, -y0), max(0, -x0); ey, ex = min(h, tall - y0), min(q, wide - x0); s = np.s_[y0 + sy:y0 + ey, x0 + sx:x0 + ex]; c = np.s_[sy:ey, sx:ex]
            if p["o"] is not None: dark[s] = np.maximum(dark[s], p["o"][c])
            t = a[c]; col[s] = np.where(t[..., None] > 0, p["rgb"], col[s]); al[s] = np.maximum(al[s], t); x += q - 2 * p["pad"] + gap
    soft = cv2.GaussianBlur(np.maximum(al, dark), (0, 0), blur) * shadow * 1.6; hard = dark; back = np.clip(np.maximum(soft, hard), 0, 1) if not box else np.zeros_like(al); bg = np.full_like(col, 14)
    if tint: bg[:] = [int(tint[k:k + 2], 16) for k in (5, 3, 1)]
    if box:
        r = 14; k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)); bx = cv2.morphologyEx(cv2.morphologyEx(bx, cv2.MORPH_CLOSE, np.ones((25, 1), np.uint8)), cv2.MORPH_OPEN, k); back = cv2.GaussianBlur(bx, (0, 0), .8); bg[:] = [int(box[k:k + 2], 16) for k in (5, 3, 1)]
    out = al + back * (1 - al); rgb = (col * al[..., None] + bg * (back * (1 - al))[..., None]) / np.maximum(out, 1e-4)[..., None]; return rgb, out, tuple(R)

def put(pic, layer, cx, cy, alpha=1.0, scale=1.0, wipe=None):
    """Middle of the text at cx, cy (0 to 1). wipe = 0 to 1, the rows are written from left to right one after the other."""
    rgb, a, R = layer
    if wipe is not None and wipe < 1:
        m = np.zeros_like(a); n = len(R)
        for i, (y0, y1, x0, x1) in enumerate(R):
            p = np.clip(wipe * n - i, 0, 1); edge = x0 - 90 + p * (x1 - x0 + 180); ramp = np.clip((edge - np.arange(a.shape[1])) / 90, 0, 1); m[y0:y1] = np.maximum(m[y0:y1], ramp)
        a = a * m
    if scale != 1: rgb, a = cv2.resize(rgb, None, fx=scale, fy=scale), cv2.resize(a, None, fx=scale, fy=scale)
    h, w = a.shape; x0, y0 = int(cx * W - w / 2), int(cy * H - h / 2); sx, sy = max(0, -x0), max(0, -y0); ex, ey = min(w, W - x0), min(h, H - y0)
    if ex <= sx or ey <= sy: return
    q = pic[y0 + sy:y0 + ey, x0 + sx:x0 + ex]; t = (a[sy:ey, sx:ex] * alpha)[..., None]; q[:] = (q * (1 - t) + rgb[sy:ey, sx:ex] * t).astype(np.uint8)

def size(layer): return (layer[1].shape[1] - 120) / W, (layer[1].shape[0] - 120) / H
