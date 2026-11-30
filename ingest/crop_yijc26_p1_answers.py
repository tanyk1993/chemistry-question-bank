"""YIJC 2026 H2 P1: crop the answer-side figures from the Word-exported PDF
(Claude's snips, cut at the user's request; the user checks them).

  Q12 ans-1  Hess/bond-energy cycle for the vaporisation of water (whole drawing)
  Q14 ans-1  "Graph I : rate = k[H2O2][I-] ..." line with the y / x braces
  Q20 ans-1  V (pentane): the three monochlorination routes
  Q20 ans-2  W (2-methylbutane): the four monochlorination routes
  Q21 ans-1  the diol product with its 7 chiral centres circled
  Q24 ans-1  generic SN2 mechanism
  Q26 ans-1  route D (what it really gives)
  Q26 ans-2  route A with P drawn     Q26 ans-3  route B     Q26 ans-4  route C

Regions are PDF points (page index 0-based); 400 dpi, trimmed to ink, 12 px
white border; ink touching the region edge is refused.

usage: python3 -m ingest.crop_yijc26_p1_answers <word.pdf> <outdir>
Writes the PNGs plus answer_sizes.json (printed widths, for gen_image_sizes).
"""
import io
import json
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]

FIGS = {
    "Q12_ans-1": (9, (60.0, 390.0, 500.0, 551.0), "Q12 bond-energy cycle"),
    "Q14_ans-1": (12, (35.0, 541.0, 350.0, 586.0), "Q14 rate line with y and x braces"),
    "Q20_ans-1": (18, (35.0, 494.0, 492.0, 758.0), "Q20 V: three monochlorination routes"),
    "Q20_ans-2": (19, (35.0, 104.0, 495.0, 303.0), "Q20 W: four monochlorination routes"),
    "Q21_ans-1": (19, (35.0, 620.0, 290.0, 764.0), "Q21 diol with chiral centres circled"),
    "Q24_ans-1": (21, (68.0, 583.0, 512.0, 657.0), "Q24 generic SN2 mechanism"),
    "Q26_ans-1": (23, (35.0, 565.0, 430.0, 782.0), "Q26 route D product"),
    "Q26_ans-2": (24, (35.0, 88.0, 560.0, 200.0), "Q26 route A"),
    "Q26_ans-3": (24, (35.0, 213.0, 565.0, 285.0), "Q26 route B"),
    "Q26_ans-4": (24, (35.0, 300.0, 560.0, 378.0), "Q26 route C"),
}


def strip_box_border(im, frac=0.03, cover=0.85):
    """Whiten the answer box's own border lines: a dark line that runs along
    (nearly) the whole of an outer edge strip is the table border, not ink."""
    g = im.convert("L").point(lambda v: 255 if v > 200 else 0)
    w, h = im.size
    px = im.load()
    gp = g.load()
    for x in list(range(0, max(3, int(w * frac)))) + list(range(w - max(3, int(w * frac)), w)):
        if sum(1 for y in range(h) if gp[x, y] == 0) >= cover * h:
            for y in range(h):
                px[x, y] = (255, 255, 255)
    for y in list(range(0, max(3, int(h * frac)))) + list(range(h - max(3, int(h * frac)), h)):
        if sum(1 for x in range(w) if gp[x, y] == 0) >= cover * w:
            for x in range(w):
                px[x, y] = (255, 255, 255)
    return im


sizes = []
for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    im = strip_box_border(im)
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    assert bb, key
    touch = bb[0] <= 2 or bb[1] <= 2 or bb[2] >= im.width - 2 or bb[3] >= im.height - 2
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "YIJC_H2_P1_%s_2026.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h), "TOUCHES EDGE" if touch else "")
with open("%s/answer_sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
