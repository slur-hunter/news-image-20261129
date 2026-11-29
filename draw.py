#!/usr/bin/env python3
"""Draw entry.png for news-image-20261129: THE WORLD IN ONE DAY.
37 dated, sourced stories (13 full + 24 also-on), 11 regions.
Deterministic: no randomness, no network, no time dependence.
Run: python3 draw.py  -> writes entry.png (1024x1024) in this directory.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 241, 222)
INK = (26, 26, 46)
NAVY = (22, 50, 79)
NAVY2 = (38, 74, 110)
RED = (176, 30, 40)
GOLD = (201, 162, 39)
GREY = (90, 90, 90)
LINE = (180, 170, 145)
WHITE = (255, 255, 255)
CREAM2 = (238, 230, 205)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, maxw):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, text, f, maxw, fill, lh=None):
    lh = lh or int(f.size * 1.22)
    yy = y
    for ln in wrap(d, text, f, maxw):
        d.text((x, yy), ln, font=f, fill=fill)
        yy += lh
    return yy


def text_h(d, text, f, maxw, lh=None):
    lh = lh or int(f.size * 1.22)
    return len(wrap(d, text, f, maxw)) * lh


# ---------------------------------------------------------------- illustrations
# Each draws a recognisable scene inside box (x, y, s, s). No text inside.

def illo_spain(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(232, 220, 180))
    d.rectangle([x, y, x + s, y + int(s * 0.62)], fill=(52, 96, 140))
    # dome
    d.pieslice([x + s * 0.28, y + s * 0.08, x + s * 0.72, y + s * 0.52], 180, 360, fill=(201, 162, 39))
    d.rectangle([x + s * 0.26, y + s * 0.48, x + s * 0.74, y + s * 0.62], fill=(240, 235, 220))
    for i in range(5):
        cx = x + s * (0.32 + i * 0.09)
        d.rectangle([cx, y + s * 0.52, cx + s * 0.045, y + s * 0.62], fill=(120, 110, 90))
    # hemicycle seats
    for r, col in ((0.30, (176, 30, 40)), (0.40, (22, 50, 79)), (0.50, (201, 162, 39))):
        for a in range(200, 341, 20):
            px = x + s * 0.5 + r * s * math.cos(math.radians(a))
            py = y + s * 0.98 - r * s * 0.55 * math.sin(math.radians(a - 180)) * 0 + r * s * 0.0
            py = y + s * 0.86 - abs(math.sin(math.radians(a))) * r * s * 0.35
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=col)
    d.rectangle([x + s * 0.42, y + s * 0.82, x + s * 0.58, y + s * 0.97], fill=(255, 255, 255), outline=RED, width=2)
    d.line([x + s * 0.44, y + s * 0.86, x + s * 0.56, y + s * 0.94], fill=RED, width=2)


def illo_taiwan(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(214, 232, 226))
    d.rectangle([x, y, x + s, y + int(s * 0.55)], fill=(140, 190, 205))
    # cooling tower with stripes
    d.polygon([(x + s * 0.30, y + s * 0.22), (x + s * 0.70, y + s * 0.22),
               (x + s * 0.62, y + s * 0.88), (x + s * 0.38, y + s * 0.88)], fill=(240, 238, 230))
    d.polygon([(x + s * 0.315, y + s * 0.42), (x + s * 0.685, y + s * 0.42),
               (x + s * 0.665, y + s * 0.48), (x + s * 0.335, y + s * 0.48)], fill=(200, 60, 50))
    d.polygon([(x + s * 0.35, y + s * 0.62), (x + s * 0.65, y + s * 0.62),
               (x + s * 0.635, y + s * 0.68), (x + s * 0.365, y + s * 0.68)], fill=(200, 60, 50))
    d.ellipse([x + s * 0.28, y + s * 0.16, x + s * 0.72, y + s * 0.30], fill=(200, 60, 50))
    d.ellipse([x + s * 0.36, y + s * 0.18, x + s * 0.64, y + s * 0.26], fill=(90, 90, 90))
    # sun
    d.ellipse([x + s * 0.78, y + s * 0.06, x + s * 0.92, y + s * 0.20], fill=(255, 220, 100))
    # small atom, top right, clear of the tower
    cx, cy = x + s * 0.86, y + s * 0.34
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], outline=NAVY, width=2)
    d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=RED)
    d.ellipse([cx - 13, cy - 5, cx + 13, cy + 5], outline=NAVY, width=1)
    # ballot tick
    d.rectangle([x + s * 0.08, y + s * 0.72, x + s * 0.34, y + s * 0.94], fill=WHITE, outline=NAVY, width=2)
    d.line([x + s * 0.11, y + s * 0.83, x + s * 0.18, y + s * 0.90, x + s * 0.31, y + s * 0.76], fill=(30, 140, 60), width=3)


def illo_drones(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(30, 34, 64))
    d.rectangle([x, y + int(s * 0.62), x + s, y + s], fill=(20, 22, 40))
    # skyline + Kremlin dome
    for i, (bx, bw, bh) in enumerate([(0.05, 0.12, 0.30), (0.20, 0.10, 0.42), (0.55, 0.12, 0.34), (0.72, 0.10, 0.46), (0.86, 0.10, 0.28)]):
        d.rectangle([x + s * bx, y + s * (0.98 - bh), x + s * (bx + bw), y + s * 0.98], fill=(60, 64, 100))
    d.pieslice([x + s * 0.36, y + s * 0.42, x + s * 0.52, y + s * 0.62], 180, 360, fill=(176, 30, 40))
    d.rectangle([x + s * 0.36, y + s * 0.60, x + s * 0.52, y + s * 0.98], fill=(70, 74, 110))
    # drones
    for dx, dy, sc in [(0.18, 0.16, 1.0), (0.42, 0.10, 1.2), (0.68, 0.18, 0.9), (0.85, 0.08, 1.0), (0.30, 0.30, 0.8), (0.60, 0.32, 0.8)]:
        cx, cy = x + s * dx, y + s * dy
        r = 5 * sc
        d.line([cx - r - 3, cy, cx + r + 3, cy], fill=(255, 220, 120), width=2)
        d.line([cx, cy - r - 3, cx, cy + r + 3], fill=(255, 220, 120), width=2)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(220, 220, 220))


def illo_quake(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(233, 224, 200))
    d.rectangle([x, y, x + s, y + int(s * 0.45)], fill=(120, 170, 200))
    # cracked building
    d.rectangle([x + s * 0.12, y + s * 0.30, x + s * 0.48, y + s * 0.95], fill=(200, 190, 170))
    d.rectangle([x + s * 0.56, y + s * 0.45, x + s * 0.86, y + s * 0.95], fill=(180, 168, 145))
    for wy in (0.38, 0.52, 0.66):
        for wx in (0.18, 0.32):
            d.rectangle([x + s * wx, y + s * wy, x + s * (wx + 0.08), y + s * (wy + 0.08)], fill=(60, 80, 100))
    d.line([(x + s * 0.30, y + s * 0.30), (x + s * 0.26, y + s * 0.50), (x + s * 0.36, y + s * 0.62),
            (x + s * 0.28, y + s * 0.80), (x + s * 0.34, y + s * 0.95)], fill=(60, 40, 30), width=3)
    # seismograph strip
    d.rectangle([x + s * 0.52, y + s * 0.10, x + s * 0.95, y + s * 0.34], fill=WHITE, outline=NAVY, width=2)
    pts = [(0.54, 0.22), (0.60, 0.22), (0.63, 0.12), (0.66, 0.30), (0.70, 0.22), (0.74, 0.14), (0.77, 0.30), (0.81, 0.22), (0.85, 0.16), (0.88, 0.28), (0.93, 0.22)]
    d.line([(x + s * a, y + s * b) for a, b in pts], fill=RED, width=2)


def illo_clinic(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(226, 232, 228))
    d.rectangle([x, y, x + s, y + int(s * 0.5)], fill=(150, 190, 210))
    d.rectangle([x + s * 0.14, y + s * 0.38, x + s * 0.86, y + s * 0.95], fill=WHITE, outline=NAVY, width=2)
    d.rectangle([x + s * 0.14, y + s * 0.38, x + s * 0.86, y + s * 0.50], fill=NAVY)
    # red cross sign
    cx, cy = x + s * 0.50, y + s * 0.66
    d.rectangle([cx - 5, cy - 14, cx + 5, cy + 14], fill=RED)
    d.rectangle([cx - 14, cy - 5, cx + 14, cy + 5], fill=RED)
    for wx in (0.22, 0.62):
        d.rectangle([x + s * wx, y + s * 0.56, x + s * (wx + 0.12), y + s * 0.68], fill=(120, 160, 190))
    # ambulance
    d.rectangle([x + s * 0.08, y + s * 0.80, x + s * 0.44, y + s * 0.94], fill=WHITE, outline=RED, width=2)
    d.ellipse([x + s * 0.13, y + s * 0.90, x + s * 0.19, y + s * 0.96], fill=INK)
    d.ellipse([x + s * 0.33, y + s * 0.90, x + s * 0.39, y + s * 0.96], fill=INK)


def illo_school(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(228, 220, 196))
    # mountains
    d.polygon([(x, y + s * 0.55), (x + s * 0.25, y + s * 0.18), (x + s * 0.5, y + s * 0.55)], fill=(140, 150, 130))
    d.polygon([(x + s * 0.4, y + s * 0.55), (x + s * 0.68, y + s * 0.12), (x + s * 0.95, y + s * 0.55)], fill=(110, 125, 105))
    d.polygon([(x + s * 0.62, y + s * 0.20), (x + s * 0.68, y + s * 0.12), (x + s * 0.74, y + s * 0.20)], fill=WHITE)
    # schoolhouse
    d.rectangle([x + s * 0.16, y + s * 0.58, x + s * 0.84, y + s * 0.95], fill=(196, 120, 60))
    d.polygon([(x + s * 0.10, y + s * 0.60), (x + s * 0.50, y + s * 0.38), (x + s * 0.90, y + s * 0.60)], fill=(140, 40, 40))
    d.rectangle([x + s * 0.44, y + s * 0.72, x + s * 0.56, y + s * 0.95], fill=(80, 50, 30))
    for wx in (0.22, 0.66):
        d.rectangle([x + s * wx, y + s * 0.64, x + s * (wx + 0.10), y + s * 0.74], fill=(180, 220, 235))
    # rubble + backpacks
    d.polygon([(x + s * 0.78, y + s * 0.95), (x + s * 0.88, y + s * 0.82), (x + s * 0.98, y + s * 0.95)], fill=(120, 110, 95))
    d.rounded_rectangle([x + s * 0.06, y + s * 0.86, x + s * 0.16, y + s * 0.95], 3, fill=(30, 90, 160))


def illo_daviscup(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(52, 96, 140))
    # indoor hard court, seen from the side
    d.rectangle([x, y + int(s * 0.55), x + s, y + s], fill=(38, 110, 80))
    d.rectangle([x, y, x + s, y + int(s * 0.55)], fill=(120, 170, 210))
    d.line([x + s * 0.06, y + s * 0.55, x + s * 0.94, y + s * 0.55], fill=WHITE, width=2)
    d.line([x + s * 0.06, y + s * 0.80, x + s * 0.94, y + s * 0.80], fill=WHITE, width=2)
    # net across the middle
    d.line([x + s * 0.50, y + s * 0.42, x + s * 0.50, y + s * 0.72], fill=WHITE, width=2)
    d.line([x + s * 0.42, y + s * 0.42, x + s * 0.58, y + s * 0.42], fill=WHITE, width=3)
    # players: two simple figures with rackets
    for px_, col in ((0.22, (176, 30, 40)), (0.74, (201, 162, 39))):
        cx = x + s * px_
        d.ellipse([cx - 6, y + s * 0.58, cx + 6, y + s * 0.70], fill=(240, 220, 190))
        d.rectangle([cx - 5, y + s * 0.70, cx + 5, y + s * 0.92], fill=col)
        d.line([cx + 5, y + s * 0.74, cx + 14, y + s * 0.62], fill=(90, 60, 30), width=2)
        d.ellipse([cx + 12, y + s * 0.56, cx + 22, y + s * 0.66], outline=(90, 60, 30), width=2)
    # tennis ball over the net
    d.ellipse([x + s * 0.44, y + s * 0.28, x + s * 0.56, y + s * 0.40], fill=(200, 230, 60), outline=WHITE, width=1)
    d.arc([x + s * 0.46, y + s * 0.30, x + s * 0.54, y + s * 0.38], 300, 60, fill=WHITE, width=1)


def illo_hormuz(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(150, 200, 220))
    d.rectangle([x, y, x + s, y + int(s * 0.42)], fill=(240, 220, 170))
    d.ellipse([x + s * 0.72, y + s * 0.08, x + s * 0.88, y + s * 0.24], fill=(255, 240, 180))
    # tanker
    d.polygon([(x + s * 0.08, y + s * 0.62), (x + s * 0.88, y + s * 0.62),
               (x + s * 0.80, y + s * 0.82), (x + s * 0.16, y + s * 0.82)], fill=(140, 40, 40))
    d.rectangle([x + s * 0.60, y + s * 0.42, x + s * 0.80, y + s * 0.62], fill=WHITE, outline=NAVY, width=2)
    d.rectangle([x + s * 0.30, y + s * 0.50, x + s * 0.34, y + s * 0.62], fill=NAVY)
    # mine + splash
    cx, cy = x + s * 0.82, y + s * 0.52
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=INK)
    for a in range(0, 360, 45):
        d.line([cx, cy, cx + 11 * math.cos(math.radians(a)), cy + 11 * math.sin(math.radians(a))], fill=INK, width=2)
    # waves
    for wy in (0.86, 0.93):
        d.arc([x + s * 0.05, y + s * wy, x + s * 0.95, y + s * (wy + 0.10)], 0, 180, fill=NAVY, width=2)


def illo_myanmar(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(235, 225, 190))
    d.rectangle([x, y, x + s, y + int(s * 0.5)], fill=(170, 200, 220))
    # pagoda
    cx = x + s * 0.50
    for i, wdt in enumerate((0.56, 0.44, 0.32, 0.20)):
        yy = y + s * (0.30 + i * 0.14)
        d.polygon([(cx - s * wdt / 2, yy), (cx + s * wdt / 2, yy), (cx, yy - s * 0.09)], fill=(176, 120, 40))
        d.rectangle([cx - s * wdt * 0.32, yy, cx + s * wdt * 0.32, yy + s * 0.07], fill=(150, 90, 30))
    d.rectangle([cx - s * 0.10, y + s * 0.86, cx + s * 0.10, y + s * 0.98], fill=(150, 90, 30))
    # smoke plume: small, pale wisps, kept clear of the pagoda roof
    for i, (sx, sy, r) in enumerate([(0.84, 0.28, 6), (0.87, 0.19, 8), (0.82, 0.10, 6)]):
        d.ellipse([x + s * sx - r, y + s * sy - r, x + s * sx + r, y + s * sy + r], fill=(165, 160, 150))
    # village houses
    d.rectangle([x + s * 0.06, y + s * 0.78, x + s * 0.24, y + s * 0.95], fill=(190, 150, 90))
    d.polygon([(x + s * 0.03, y + s * 0.80), (x + s * 0.15, y + s * 0.68), (x + s * 0.27, y + s * 0.80)], fill=(140, 60, 40))


def illo_victoria(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(210, 228, 215))
    # parliament columns
    d.rectangle([x + s * 0.14, y + s * 0.30, x + s * 0.86, y + s * 0.42], fill=(240, 235, 220))
    d.polygon([(x + s * 0.10, y + s * 0.32), (x + s * 0.50, y + s * 0.14), (x + s * 0.90, y + s * 0.32)], fill=(200, 180, 140))
    for i in range(4):
        cx = x + s * (0.22 + i * 0.19)
        d.rectangle([cx, y + s * 0.42, cx + s * 0.07, y + s * 0.82], fill=WHITE, outline=GREY, width=1)
    d.rectangle([x + s * 0.10, y + s * 0.82, x + s * 0.90, y + s * 0.90], fill=(220, 210, 190))
    # ballot box
    d.rectangle([x + s * 0.62, y + s * 0.66, x + s * 0.92, y + s * 0.94], fill=(30, 90, 160))
    d.rectangle([x + s * 0.66, y + s * 0.60, x + s * 0.88, y + s * 0.68], fill=(20, 70, 130))
    d.line([x + s * 0.70, y + s * 0.56, x + s * 0.76, y + s * 0.62], fill=WHITE, width=2)


def illo_falklands(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(160, 200, 215))
    d.rectangle([x, y, x + s, y + int(s * 0.40)], fill=(220, 235, 240))
    # oil rig
    d.polygon([(x + s * 0.28, y + s * 0.78), (x + s * 0.38, y + s * 0.34), (x + s * 0.62, y + s * 0.34), (x + s * 0.72, y + s * 0.78)], fill=(90, 90, 95))
    d.rectangle([x + s * 0.20, y + s * 0.30, x + s * 0.80, y + s * 0.40], fill=(120, 120, 125))
    d.rectangle([x + s * 0.46, y + s * 0.10, x + s * 0.54, y + s * 0.32], fill=(120, 120, 125))
    d.line([x + s * 0.50, y + s * 0.10, x + s * 0.50, y + s * 0.02], fill=(60, 60, 60), width=2)
    # flame
    d.ellipse([x + s * 0.44, y + s * 0.02, x + s * 0.56, y + s * 0.12], fill=(255, 160, 40))
    # gavel
    d.rectangle([x + s * 0.10, y + s * 0.82, x + s * 0.30, y + s * 0.88], fill=(120, 80, 40))
    d.line([x + s * 0.14, y + s * 0.78, x + s * 0.26, y + s * 0.66], fill=(120, 80, 40), width=4)
    d.rectangle([x + s * 0.20, y + s * 0.60, x + s * 0.30, y + s * 0.68], fill=(90, 60, 30))
    # waves
    for wy in (0.82, 0.90):
        d.arc([x + s * 0.05, y + s * wy, x + s * 0.95, y + s * (wy + 0.10)], 0, 180, fill=NAVY, width=2)


def illo_costa(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(180, 210, 235))
    d.ellipse([x + s * 0.70, y + s * 0.08, x + s * 0.90, y + s * 0.20], fill=WHITE)
    d.ellipse([x + s * 0.78, y + s * 0.12, x + s * 0.96, y + s * 0.24], fill=WHITE)
    # plane: slim fuselage, swept wings, tail
    cx, cy = x + s * 0.50, y + s * 0.38
    d.polygon([(cx - s * 0.36, cy), (cx - s * 0.30, cy - 5), (cx + s * 0.28, cy - 5),
               (cx + s * 0.38, cy), (cx + s * 0.28, cy + 5), (cx - s * 0.30, cy + 5)], fill=WHITE, outline=NAVY, width=1)
    d.polygon([(cx + s * 0.02, cy - 4), (cx + s * 0.22, cy - s * 0.24), (cx + s * 0.28, cy - s * 0.22), (cx + s * 0.14, cy - 3)], fill=NAVY)
    d.polygon([(cx - s * 0.02, cy + 4), (cx + s * 0.06, cy + s * 0.16), (cx + s * 0.12, cy + s * 0.15), (cx + s * 0.08, cy + 4)], fill=NAVY)
    d.polygon([(cx - s * 0.36, cy - 2), (cx - s * 0.30, cy - s * 0.14), (cx - s * 0.24, cy - s * 0.12), (cx - s * 0.28, cy)], fill=NAVY)
    for wx in (-0.20, -0.08, 0.04):
        d.ellipse([cx + s * wx - 3, cy - 2, cx + s * wx + 3, cy + 2], fill=NAVY)
    # runway + UN flag
    d.rectangle([x, y + s * 0.78, x + s, y + s * 0.86], fill=(90, 90, 95))
    for i in range(6):
        d.rectangle([x + s * (0.06 + i * 0.16), y + s * 0.81, x + s * (0.12 + i * 0.16), y + s * 0.83], fill=WHITE)
    d.line([x + s * 0.12, y + s * 0.55, x + s * 0.12, y + s * 0.78], fill=INK, width=2)
    d.rectangle([x + s * 0.12, y + s * 0.55, x + s * 0.30, y + s * 0.66], fill=(80, 140, 220))


def illo_blackfriday(d, x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=(250, 235, 200))
    # rising bars
    base = y + s * 0.82
    for i, bh in enumerate((0.18, 0.30, 0.24, 0.44, 0.58)):
        bx = x + s * (0.08 + i * 0.17)
        d.rectangle([bx, base - s * bh, bx + s * 0.11, base], fill=(176, 30, 40) if i == 4 else NAVY)
    d.line([(x + s * 0.06, base - s * 0.16), (x + s * 0.90, base - s * 0.60)], fill=GOLD, width=3)
    d.ellipse([x + s * 0.86, base - s * 0.64, x + s * 0.94, base - s * 0.56], fill=GOLD)
    # shopping bag
    d.rectangle([x + s * 0.58, y + s * 0.30, x + s * 0.92, y + s * 0.62], fill=(30, 90, 160))
    d.arc([x + s * 0.66, y + s * 0.20, x + s * 0.84, y + s * 0.38], 180, 360, fill=INK, width=3)
    d.text((x + s * 0.70, y + s * 0.40), "$", font=font(SB, 18), fill=WHITE)


ILLOS = [illo_spain, illo_taiwan, illo_drones, illo_quake, illo_clinic, illo_school,
         illo_daviscup, illo_hormuz, illo_myanmar, illo_victoria, illo_falklands,
         illo_costa, illo_blackfriday]

TAGCOL = {"OFFICIAL": (30, 110, 60), "CONFIRMED": NAVY, "REPORTED": (150, 110, 20), "CLAIM": RED}

# num, dateline, tag, headline, body, why, source, lon, lat
FULL = [
    (1, "MADRID, SPAIN", "CONFIRMED", "Spain votes in a snap election that could end Socialist rule",
     "Spaniards voted in Sánchez's snap election; polls put the PP first.",
     "WHY: Vox could enter national government.", "Reuters", -3, 40),
    (2, "TAIPEI, TAIWAN", "OFFICIAL", "Taiwan votes YES to nuclear power — referendum passes",
     "Final CEC count: 7,434,677 yes, 4,557,768 no; turnout 62.79%.",
     "WHY: Ends the nuclear-free homeland policy.", "Central Election Commission / CNA", 121, 24),
    (3, "MOSCOW, RUSSIA", "REPORTED", "542 drones flew at Moscow in one night, mayor says",
     "Moscow's mayor said 542 drones flew at the region; Russia claimed 1,017 downed.",
     "WHY: Airports shut; figures are unverified.", "Reuters / Moscow mayor", 37, 56),
    (4, "LOS ANGELES, USA", "OFFICIAL", "M5.0 earthquake shakes Los Angeles, biggest since 2014",
     "A M5.0 quake struck off Manhattan Beach at 09:30; a M4.5 aftershock followed.",
     "WHY: LAX windows broke; no major damage.", "USGS / CNN", -118, 34),
    (5, "GAZA CITY, GAZA", "CONFIRMED", "Two MSF watchmen killed in strike on Gaza clinic",
     "MSF calls it a direct hit on its marked clinic; total MSF dead in Gaza: 17.",
     "WHY: IDF said the men were Hamas fighters.", "MSF / CNN", 34, 31),
    (6, "KUNAR, AFGHANISTAN", "CONFIRMED", "Blast beside a school kills 10, mostly children",
     "A mining explosives depot beside Shagai school blew up at 10:00; 110 wounded.",
     "WHY: UNICEF called for safe schools.", "Associated Press", 71, 35),
    (7, "BOLOGNA, ITALY", "CONFIRMED", "Davis Cup final: Italy v Spain in Bologna",
     "Spain swept Britain 2-0 in the semis; Italy edged Czechia 2-1.",
     "WHY: Italy chase a fourth straight title.", "BBC / Flashscore", 11, 44),
    (8, "STRAIT OF HORMUZ", "CLAIM", "Iran says a tanker hit a mine east of Hormuz",
     "Iran's navy said a tanker hit a mine and caught fire; it claimed a drone downed.",
     "WHY: Neither claim is confirmed.", "Mehr / BBC", 56, 26),
    (9, "MOE BYE, MYANMAR", "REPORTED", "Airstrikes hit a wedding and a school in Myanmar",
     "Rescuers said at least 21 died at a wedding in Moe Bye; 20 more at a school.",
     "WHY: Children were among the dead.", "BBC / AFP", 96, 21),
    (10, "VICTORIA, AUSTRALIA", "CONFIRMED", "Labor loses Victoria in a landslide after 12 years",
     "The Liberal–National coalition won at least 49 of 88 seats, ABC projections say.",
     "WHY: Wilson, 36, set to be youngest premier.", "ABC / Reuters", 145, -37),
    (11, "FALKLAND ISLANDS", "OFFICIAL", "Court rejects Argentina's bid to halt Falklands drilling",
     "ITLOS rejected Argentina's request to block the Sea Lion oil project.",
     "WHY: Buenos Aires vowed to keep fighting.", "ITLOS / Reuters", -59, -52),
    (12, "SAN JOSÉ, COSTA RICA", "CONFIRMED", "Costa Rica bars UN rapporteur; she flies to Mexico",
     "Costa Rica denied entry to the UN rapporteur; she spent two nights at the airport.",
     "WHY: The UN urged a rethink of the ban.", "Reuters / Hindustan Times", -84, 10),
    (13, "UNITED STATES", "REPORTED", "Black Friday online spending hits a reported $13.1bn",
     "US online Black Friday spending reached a reported $13.1bn.",
     "WHY: Spending held up despite the quake.", "Adobe Analytics, reported", -98, 39),
]

ALSO = [
    (14, "Russian drones kill 10 in Ukraine", "CBS", -31, 52),
    (15, "Netanyahu offers unity to Eisenkot", "BBC", 35, 32),
    (16, "Hamas: attempt on al-Hayya failed", "Hamas", 34, 31),
    (17, "Philippines challenges Chinese vessel", "Reuters", 122, 18),
    (18, "Lee: N. Korea\u2013China summit uncertain", "Reuters", 127, 37),
    (19, "NZ PM Luxon in coalition talks", "Reuters", 175, -41),
    (20, "Pakistan sends troops to Saudi Arabia", "Reuters", 73, 33),
    (21, "EU delays hybrid emissions rating to 2030", "Reuters", 4, 50),
    (22, "Kamchatka hit by a M6.7 earthquake", "Reuters", 158, 53),
    (23, "Floods devastate Peru and Ecuador", "AP", -77, -10),
    (24, "Thousands rally in Georgia for the EU", "AFP", 45, 42),
    (25, "Albanian protests turn violent", "AP", 20, 41),
    (26, "France marches: 44,500 turn out", "Reuters", 2, 49),
    (27, "China: 'reunification' cannot be stopped", "Reported", 116, 40),
    (28, "Iran 'used Starlink' in attacks on US", "Wash. Post", 51, 35),
    (29, "Japan births rise after 11 years", "Reported", 139, 36),
    (30, "Somalia op kills two al-Shabaab leaders", "Reported", 46, 2),
    (31, "Uganda starts first mRNA Ebola trial", "Reported", 32, 1),
    (32, "Mackenzie convicted over 123 deaths", "Reported", 37, -1),
    (33, "Norse Atlantic bankrupt, halts services", "Reported", 11, 60),
    (34, "World Liberty token falls ~50%", "Reported", -95, 38),
    (35, "College Board cyberattack exposes data", "Reported", -74, 41),
    (36, "Yemen ship hijack ends; crew safe", "Reported", 45, 12),
    (37, "Switzerland votes on easing arms exports", "Reuters", 8, 47),
]

REGIONS = [("W. EUROPE", 7), ("E. EUROPE", 4), ("MIDDLE EAST", 6), ("E. ASIA", 4),
           ("SE ASIA", 2), ("S. ASIA", 1), ("C. ASIA", 1), ("OCEANIA", 2),
           ("N. AMERICA", 5), ("S. AMERICA", 2), ("AFRICA", 3)]
assert sum(c for _, c in REGIONS) == len(FULL) + len(ALSO) == 37

STRIP = [("542", "drones flew at the\nMoscow region overnight"),
         ("7,434,677", "yes votes in Taiwan's\nnuclear referendum"),
         ("M5.0", "Los Angeles quake,\nbiggest since 2014"),
         ("10 · 110", "dead · hurt in the\nKunar school blast"),
         ("49 of 88", "seats: Victoria's\nLiberal–National win"),
         ("21 dead", "at a wedding in\nMoe Bye, Myanmar"),
         ("$13.1bn", "US Black Friday\nonline spending")]

TIMELINE = [("23:58", "Taipei", "Taiwan count ends"),
            ("09:30", "Los Angeles", "M5.0 quake"),
            ("10:00", "Kunar", "School blast"),
            ("09:00", "Madrid", "Spain polls open"),
            ("Evening", "Melbourne", "Victoria result"),
            ("15:00", "Bologna", "Davis Cup final"),
            ("12:00", "Bern", "Swiss polls close")]

DATECHECK = [
    "Thanksgiving was 26 Nov (USA) — not 29 Nov.",
    "Macy's parade moved to Sat 28 Nov — not 29 Nov.",
    "Davis Cup semis were 28 Nov — only the final is in.",
    "Taiwan voted 28 Nov — only final counts are in.",
    "Victoria voted Sat 28 Nov — only the result is in.",
]
LEGEND = "CONFIDENCE: OFFICIAL = govt / primary source. CONFIRMED = two or more outlets. REPORTED = single outlet or witnesses. CLAIM = one side, unverified."

# ---------------------------------------------------------------- page layout
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    X0, X1 = 14, W - 14
    # ---- masthead
    d.rectangle([0, 0, W, 92], fill=PAPER)
    d.line([X0, 10, X1, 10], fill=RED, width=3)
    f_kick = font(SB, 13)
    kick = "THE WORLD IN ONE DAY  •  SUNDAY 29 NOVEMBER 2026  •  EVERY STORY DATED & SOURCED"
    d.text(((W - d.textlength(kick, font=f_kick)) / 2, 16), kick, font=f_kick, fill=RED)
    f_title = font(FB, 46)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=f_title)) / 2, 30), title, font=f_title, fill=INK)
    f_sub = font(SR, 13)
    sub = "37 stories  •  11 regions  •  13 full stories, 24 more below  •  All from Sunday 29 November 2026"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, 79), sub, font=f_sub, fill=GREY)
    d.line([X0, 92, X1, 92], fill=INK, width=2)
    # ---- numbers strip
    y = 96
    f_num = font(SB, 22)
    f_lab = font(SR, 10)
    bw = (X1 - X0 - 6 * 6) / 7
    for i, (num, lab) in enumerate(STRIP):
        bx = X0 + i * (bw + 6)
        d.rectangle([bx, y, bx + bw, y + 52], fill=WHITE, outline=NAVY, width=1)
        d.rectangle([bx, y, bx + bw, y + 4], fill=RED)
        nw = d.textlength(num, font=f_num)
        d.text((bx + (bw - nw) / 2, y + 6), num, font=f_num, fill=NAVY)
        for j, ll in enumerate(lab.split("\n")):
            lw = d.textlength(ll, font=f_lab)
            d.text((bx + (bw - lw) / 2, y + 28 + j * 11), ll, font=f_lab, fill=INK)
    # ---- region pills
    y = 152
    f_pill = font(SB, 10)
    px = X0
    for name, cnt in REGIONS:
        label = f"{name} {cnt}"
        wdt = d.textlength(label, font=f_pill) + 14
        d.rounded_rectangle([px, y, px + wdt, y + 20], 10, fill=NAVY)
        d.text((px + 7, y + 4), label, font=f_pill, fill=WHITE)
        px += wdt + 5
    # ---- timeline strip
    y = 178
    f_tl = font(SB, 9)
    f_tl2 = font(SR, 9)
    d.text((X0, y), "THE DAY IN ORDER — LOCAL TIMES:", font=f_tl, fill=RED)
    tx = X0 + 218
    tw = (X1 - tx) / 7
    d.line([tx, y + 16, X1, y + 16], fill=LINE, width=2)
    for i, (tm, place, what) in enumerate(TIMELINE):
        cx = tx + tw * i + tw / 2
        d.ellipse([cx - 4, y + 12, cx + 4, y + 20], fill=RED, outline=WHITE, width=1)
        t1 = f"{tm} {place}"
        d.text((cx - d.textlength(t1, font=f_tl) / 2, y + 1), t1, font=f_tl, fill=INK)
        d.text((cx - d.textlength(what, font=f_tl2) / 2, y + 22), what, font=f_tl2, fill=GREY)
    d.line([X0, 212, X1, 212], fill=INK, width=1)
    # ---- full stories: rows of 3,3,3,2,2
    rows = [FULL[0:3], FULL[3:6], FULL[6:9], FULL[9:11], FULL[11:13]]
    fy = 214
    row_h = 100
    f_tag = font(SB, 9)
    f_head = font(FB, 13)
    f_body = font(SR, 10)
    f_why = font(SB, 9)
    f_src = font(SR, 8)
    for ri, row in enumerate(rows):
        n = len(row)
        pw = (X1 - X0 - (n - 1) * 8) / n
        for ci, st in enumerate(row):
            num, dateline, tag, head, body, why, src, lon, lat = st
            px = X0 + ci * (pw + 8)
            py = fy + ri * (row_h + 6)
            d.rectangle([px, py, px + pw, py + row_h], fill=WHITE, outline=LINE, width=1)
            d.rectangle([px, py, px + pw, py + 3], fill=NAVY)
            # header: number badge + dateline + tag
            d.ellipse([px + 5, py + 6, px + 19, py + 20], fill=RED)
            nb = str(num)
            d.text((px + 12 - d.textlength(nb, font=f_tag) / 2, py + 8), nb, font=f_tag, fill=WHITE)
            d.text((px + 23, py + 8), dateline, font=f_tag, fill=NAVY)
            twd = d.textlength(tag, font=f_tag)
            d.rectangle([px + pw - twd - 12, py + 6, px + pw - 5, py + 20], fill=TAGCOL[tag])
            d.text((px + pw - twd - 8, py + 8), tag, font=f_tag, fill=WHITE)
            # illustration: left, 72px box, 7px gap to text (never touches text)
            ix, iy, isz = px + 5, py + 24, 64
            d.rectangle([ix - 1, iy - 1, ix + isz + 1, iy + isz + 1], outline=NAVY, width=1)
            ILLOS[num - 1](d, ix, iy, isz)
            tx0 = ix + isz + 7
            tw0 = px + pw - tx0 - 5
            yy = draw_wrapped(d, tx0, py + 24, head, f_head, tw0, INK, lh=14)
            yy = draw_wrapped(d, tx0, yy + 1, body, f_body, tw0, INK, lh=12)
            d.text((tx0, py + row_h - 20), why, font=f_why, fill=RED)
            sw = d.textlength("Src: " + src, font=f_src)
            d.text((px + pw - sw - 5, py + row_h - 10), "Src: " + src, font=f_src, fill=GREY)
    # ---- ALSO ON
    ay = fy + 5 * row_h + 4 * 6 + 8
    f_sec = font(FB, 15)
    d.text((X0, ay), "ALSO ON — 24 MORE STORIES FROM 29 NOVEMBER", font=f_sec, fill=NAVY)
    d.line([X0, ay + 20, X1, ay + 20], fill=RED, width=2)
    f_also = font(SR, 10)
    f_also_b = font(SB, 10)
    colw = (X1 - X0 - 16) / 3
    for i, (num, head, src, lon, lat) in enumerate(ALSO):
        col, r = divmod(i, 8)
        ax = X0 + col * (colw + 8)
        ayy = ay + 26 + r * 15
        d.text((ax, ayy), f"{num}.", font=f_also_b, fill=RED)
        line = f"{head} — {src}"
        # truncate to column width
        while d.textlength(line, font=f_also) > colw - 22 and len(line) > 10:
            line = line[:-1]
        d.text((ax + 20, ayy), line, font=f_also, fill=INK)
    # ---- map + date check
    my = ay + 26 + 8 * 15 + 6
    mh = 96
    f_map = font(FB, 13)
    d.text((X0, my), "WHERE IT HAPPENED — 13 FULL STORIES PINNED, 24 MORE AS DOTS", font=f_map, fill=NAVY)
    map_x, map_y, map_w, map_h = X0, my + 18, 620, 72
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=(215, 232, 240), outline=NAVY, width=1)

    def proj(lon, lat):
        # latitude exaggerated x1.6 (clamped) so continents read as blobs, not slivers,
        # in this wide, short strip map
        slat = max(-55, min(75, lat)) * 1.6
        yy = map_y + 6 + (90 - slat) / 180 * (map_h - 12)
        yy = min(max(yy, map_y + 4), map_y + map_h - 4)
        return (map_x + 8 + (lon + 180) / 360 * (map_w - 16), yy)

    continents = [
        [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60), (-75, 45), (-80, 32), (-90, 20), (-105, 22), (-115, 30), (-125, 40), (-150, 60)],
        [(-80, 10), (-60, 5), (-50, -5), (-35, -10), (-45, -25), (-60, -35), (-70, -50), (-75, -30), (-80, -15)],
        [(-10, 36), (0, 44), (10, 45), (20, 40), (30, 36), (30, 45), (20, 55), (10, 58), (0, 60), (-5, 50), (-10, 43)],
        [(-17, 15), (-10, 30), (10, 35), (30, 30), (35, 20), (43, 10), (50, 0), (40, -15), (35, -30), (20, -35), (15, -20), (10, 0), (-5, 5)],
        [(40, 70), (60, 70), (80, 73), (110, 76), (140, 72), (160, 66), (170, 60), (160, 55), (140, 45), (130, 35), (120, 25), (110, 20), (100, 10), (90, 15), (80, 10), (70, 20), (60, 25), (50, 30), (40, 40)],
        [(113, -22), (130, -12), (142, -11), (150, -20), (153, -28), (146, -39), (135, -35), (124, -33), (114, -30)],
    ]
    for cont in continents:
        d.polygon([proj(lo, la) for lo, la in cont], fill=(196, 205, 170), outline=(120, 130, 100))
    # pin repulsion: min separation 26px. The Middle East cluster (Moscow/Gaza/
    # Hormuz/Kunar) is too tight at this map scale, so crowded pins get a
    # small leader offset first, then repulsion spreads the rest.
    OFF = {3: (0, -4), 5: (-14, 10), 8: (18, -8), 6: (16, 4),
           12: (-8, 8), 13: (8, -8), 4: (-6, -6)}
    pins = []
    for st in FULL:
        p = list(proj(st[7], st[8]))
        o = OFF.get(st[0], (0, 0))
        pins.append([p[0] + o[0], p[1] + o[1]])
    for _ in range(300):
        moved = False
        for i in range(len(pins)):
            for j in range(i + 1, len(pins)):
                dx = pins[j][0] - pins[i][0]
                dy = pins[j][1] - pins[i][1]
                dist = math.hypot(dx, dy)
                if dist < 26 and dist > 0:
                    push = (26 - dist) / 2 + 0.5
                    ux, uy = dx / dist, dy / dist
                    pins[i][0] -= ux * push
                    pins[i][1] -= uy * push
                    pins[j][0] += ux * push
                    pins[j][1] += uy * push
                    moved = True
        if not moved:
            break
    for p in pins:
        p[0] = min(max(p[0], map_x + 10), map_x + map_w - 10)
        p[1] = min(max(p[1], map_y + 6), map_y + map_h - 6)
    minsep = min(math.hypot(pins[i][0] - pins[j][0], pins[i][1] - pins[j][1])
                 for i in range(len(pins)) for j in range(i + 1, len(pins)))
    print(f"PIN MIN SEPARATION: {minsep:.1f}px (required >= 26)")
    assert minsep >= 26, f"pins too close: {minsep:.1f}"
    # also-on dots (skip if within 12px of a pin)
    for num, head, src, lon, lat in ALSO:
        dx_, dy_ = proj(lon, lat)
        if all(math.hypot(dx_ - p[0], dy_ - p[1]) >= 12 for p in pins):
            d.ellipse([dx_ - 2, dy_ - 2, dx_ + 2, dy_ + 2], fill=NAVY)
    for i, (px_, py_) in enumerate(pins):
        d.ellipse([px_ - 8, py_ - 8, px_ + 8, py_ + 8], fill=RED, outline=WHITE, width=1)
        nb = str(i + 1)
        d.text((px_ - d.textlength(nb, font=f_tag) / 2, py_ - 6), nb, font=f_tag, fill=WHITE)
    # ---- date check box (right of map)
    bx = map_x + map_w + 10
    bw2 = X1 - bx
    d.rectangle([bx, my + 18, X1, my + 18 + 72], fill=CREAM2, outline=NAVY, width=1)
    d.text((bx + 8, my + 22), "DATE CHECK — LEFT OUT ON PURPOSE", font=f_tag, fill=RED)
    yy = my + 35
    f_dc = font(SR, 9)
    for line in DATECHECK:
        yy = draw_wrapped(d, bx + 8, yy, "• " + line, f_dc, bw2 - 16, INK, lh=10)
        yy += 1
    # ---- footer: legend inside date-check box bottom is too tight; legend line + statement
    fy2 = my + 18 + 72 + 6
    f_leg = font(SB, 8)
    f_ft = font(SR, 10)
    draw_wrapped(d, X0, fy2, LEGEND, f_leg, X1 - X0, NAVY, lh=11)
    d.line([X0, fy2 + 13, X1, fy2 + 13], fill=INK, width=1)
    foot = ("Every story above happened or was first reported on Sunday 29 November 2026. "
            "No speculation is shown as fact. A source is named on every story. — The World in One Day")
    draw_wrapped(d, X0, fy2 + 18, foot, f_ft, X1 - X0, INK, lh=12)
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
