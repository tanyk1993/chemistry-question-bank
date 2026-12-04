"""NJC 2024 H2 P2 Q1(b)(iv): redraw of the school's answer diagram (the school's picture is a 117 x 113 px raster, unreadably
pixelated when cut; user asked for a clean version, 2026-12-04). Same content as the school's drawing: the cis isomer of
3-hydroxypropenal as an open six-membered ring O-C=C-C=O closed by the intramolecular O-H...O hydrogen bond (dotted), with
delta- on both O atoms and delta+ on the H. Drawn as SVG, rendered at 400 dpi with cairosvg, trimmed to ink, 12 px border.

usage (from the repo root): python3 -I ingest/redraw_njc24_p2_ans_biv.py <outdir>
Writes NJC_H2_P2_Q1_ans-biv_2024.png and prints its printed size (pt) for the answer image-size SQL.
"""
import io
import math
import sys

import cairosvg
from PIL import Image, ImageChops

out = sys.argv[1]
import os; os.makedirs(out, exist_ok=True)
DPI = 400
cx, cy, r = 70.0, 70.0, 34.0
# regular hexagon, pointy top: top = H, then clockwise O(right), C, C(bottom), C, O(left)
ang = {"H": -90, "O2": -30, "C3": 30, "C2": 90, "C1": 150, "O1": 210}
P = {k: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for k, a in ang.items()}
LABELLED = {"H": 5.5, "O1": 6.5, "O2": 6.5}          # pt to stop a bond short of a printed atom label


def seg(a, b, shrink_a=None, shrink_b=None):
    (x1, y1), (x2, y2) = P[a], P[b]
    L = math.hypot(x2 - x1, y2 - y1)
    sa = LABELLED.get(a, 0) if shrink_a is None else shrink_a
    sb = LABELLED.get(b, 0) if shrink_b is None else shrink_b
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    return (x1 + ux * sa, y1 + uy * sa, x2 - ux * sb, y2 - uy * sb)


def inner(a, b, off=4.0, trim=5.0):
    """Second line of a double bond, offset towards the ring centre and shortened."""
    x1, y1, x2, y2 = seg(a, b)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    nx, ny = cx - mx, cy - my
    n = math.hypot(nx, ny); nx, ny = nx / n * off, ny / n * off
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    ta = 0 if a in LABELLED else trim
    tb = 0 if b in LABELLED else trim
    return (x1 + nx + ux * ta, y1 + ny + uy * ta, x2 + nx - ux * tb, y2 + ny - uy * tb)


def line(c, dash=None):
    return '<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="#000" stroke-width="1.1" stroke-linecap="round"%s/>' % (
        c + ((' stroke-dasharray="%s"' % dash) if dash else "",))


def text(x, y, s, size=11, anchor="middle"):
    return ('<text x="%.2f" y="%.2f" font-family="Arial, Helvetica, sans-serif" font-size="%g" text-anchor="%s" '
            'dominant-baseline="central">%s</text>' % (x, y, size, anchor, s))


parts = [
    line(seg("O1", "H")),
    line(seg("H", "O2"), dash="1.6,2.2"),                 # the hydrogen bond
    line(seg("O1", "C1")),
    line(seg("C1", "C2")), line(inner("C1", "C2")),        # C=C
    line(seg("C2", "C3")),
    line(seg("C3", "O2")), line(inner("C3", "O2")),        # C=O
    text(*P["H"], "H"), text(*P["O1"], "O"), text(*P["O2"], "O"),
    text(P["H"][0], P["H"][1] - 13, "δ+", 9.5),
    text(P["O1"][0] - 13, P["O1"][1] - 7, "δ−", 9.5),
    text(P["O2"][0] + 13, P["O2"][1] - 7, "δ−", 9.5),
]
svg = '<svg xmlns="http://www.w3.org/2000/svg" width="140" height="140" viewBox="0 0 140 140">%s</svg>' % "".join(parts)
png = cairosvg.svg2png(bytestring=svg.encode(), scale=DPI / 72.0, background_color="white")
im = Image.open(io.BytesIO(png)).convert("RGB")
bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
im = im.crop(bb)
o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
o.paste(im, (12, 12))
name = "%s/NJC_H2_P2_Q1_ans-biv_2024.png" % out
o.save(name)
print(name, o.size, "printed approx %d x %d pt" % (round(im.width * 72 / DPI), round(im.height * 72 / DPI)))
