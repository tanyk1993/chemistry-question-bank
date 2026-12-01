"""YIJC 2026 H2 P3: crop the 23 answer-side drawings from the school's Word-exported solutions PDF (Claude's snips for the user
to check and upload to Supabase).

The solutions PDF is the question paper with the answers typed/drawn into bordered boxes (answers blue or black drawings, red
[n]/tick marks and red marking notes). Every drawn answer is cropped INSIDE its box; the red tick text inside a region is
whited out (a mask over each red text span), the thin box-border rules that run along a region edge are whited out when the
figure asks for it (strip_border), and the result is trimmed to its ink with a 12 px white border. Typed answers, the blue
lines and the red marking notes are typed in the builder.

  Q1 aii graph of entropy against temperature      Q1 aiii ClF2- structure   Q1 b1 major product   Q1 b2 mechanism   Q1 ci
  Q2 aii energy cycle   Q2 bii E, F, G, H   Q2 biii F to the other product   Q2 ci I and the cyclic scheme to J   Q2 d SN1 steps
  Q3 a H-bond diagram   Q3 bii two repeat units of PLA   Q3 cii two enantiomers of alanine   Q3 dii tyrosine zwitterion
  Q4 aii Fig 4.1 with the school's cross   Q4 ei curly arrows   Q4 eii1 / eii2 the two answers for S
  Q5 ai dot-and-cross IO3-   Q5 ci completed Fig 5.1   Q5 cii two d orbitals   Q5 ciii energy levels   Q5 e U to V, W and CO2

usage (from the repo root): python3 -m ingest.crop_yijc26_p3_answers <solutions.pdf> <outdir>
Writes the PNGs plus sizes.json (printed widths, for gen_image_sizes). A crop whose ink touches the region edge is refused.
Regions were read off a 100 dpi render (px) and are converted to pt (x 72/100).
"""
import io
import json
import os
import sys

import pymupdf
from PIL import Image, ImageChops, ImageDraw

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
K = 0.72  # px at 100 dpi -> pt


def px(pno, x0, y0, x1, y1):
    return (pno, tuple(round(v * K, 1) for v in (x0, y0, x1, y1)))


# stem -> (page index 0-based, box pt, strip_border?, description)
FIGS = {
    "Q1_ans-aii":   (*px(2, 105, 93, 545, 425), False, "Q1(a)(ii) entropy against temperature graph"),
    "Q1_ans-aiii":  (*px(2, 52, 872, 245, 972), True,  "Q1(a)(iii) ClF2- structure"),
    "Q1_ans-b1":    (*px(3, 47, 292, 172, 380), True,  "Q1(b) major product of propene + ClF"),
    "Q1_ans-b2":    (*px(3, 47, 550, 613, 752), True,  "Q1(b) mechanism, slow step and fast step"),
    "Q1_ans-ci":    (*px(4, 52, 460, 285, 505), True,  "Q1(c)(i) homolytic fission of RO-OR"),
    "Q2_ans-aii":   (*px(5, 55, 528, 700, 826), True,  "Q2(a)(ii) energy-level cycle for NaN3"),
    "Q2_ans-bii":   (*px(9, 53, 129, 775, 692), True,  "Q2(b)(ii) E, F, G and H"),
    "Q2_ans-biii":  (*px(9, 108, 820, 733, 1045), True, "Q2(b)(iii) F to the other bromination product"),
    "Q2_ans-ci":    (*px(11, 123, 125, 703, 698), True, "Q2(c)(i) I, the cyclic intermediate and J"),
    "Q2_ans-d":     (*px(12, 47, 570, 568, 978), True, "Q2(d) SN1 mechanism, steps 1 and 2"),
    "Q3_ans-a":     (*px(13, 53, 342, 303, 552), True, "Q3(a) hydrogen bond between lactic acid and water"),
    "Q3_ans-bii":   (*px(13, 150, 982, 452, 1080), True, "Q3(b)(ii) two repeat units of PLA"),
    "Q3_ans-cii":   (*px(14, 150, 706, 410, 808), True, "Q3(c)(ii) the two enantiomers of alanine"),
    "Q3_ans-dii":   (*px(16, 150, 205, 440, 345), True, "Q3(d)(ii) zwitterion of tyrosine"),
    "Q4_ans-aii":   (18, (113.0, 360.0, 563.0, 575.0), False, "Q4(a)(ii) Fig 4.1 with the school's cross"),
    "Q4_ans-ei":    (*px(22, 295, 335, 640, 395), True, "Q4(e)(i) curly arrows and lone pair"),
    "Q4_ans-eii1":  (*px(23, 306, 347, 625, 456), True, "Q4(e)(ii) compound S, first answer"),
    "Q4_ans-eii2":  (*px(23, 306, 628, 625, 720), True, "Q4(e)(ii) compound S, alternative answer"),
    "Q5_ans-ai":    (*px(25, 335, 575, 565, 728), True, "Q5(a)(i) dot-and-cross diagram of IO3-"),
    "Q5_ans-ci":    (27, (28.0, 448.0, 568.0, 522.0), True, "Q5(c)(i) completed Figure 5.1"),
    "Q5_ans-cii":   (*px(28, 215, 80, 645, 232), True, "Q5(c)(ii) two 3d orbitals at the upper level"),
    "Q5_ans-ciii":  (*px(28, 325, 376, 610, 622), True, "Q5(c)(iii) energy levels of the 3d orbitals"),
    "Q5_ans-e":     (*px(30, 53, 610.5, 775, 980), True, "Q5(e) U to V, W and CO2"),
}
STRIP_MIN = {"Q5_ans-ci": 10}
MASKS = {"Q2_ans-aii": [(30.0, 593.4, 330.0, 608.0)]}  # the first typed blue line sits right under the cycle
TICKS = {"[1]", "[", "1]", "]", "✓", "√", "", "[✓]", "[√]", "[1", "[✓", "[√"}


def is_red(c):
    r, g, b = (c >> 16) & 255, (c >> 8) & 255, c & 255
    return r > 200 and g < 60 and b < 60


sizes = []
for key, (pno, box, strip, desc) in FIGS.items():
    pg = d[pno]
    clip = pymupdf.Rect(*box)
    pix = pg.get_pixmap(clip=clip, dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    dr = ImageDraw.Draw(im)
    s = DPI / 72.0
    rects = list(MASKS.get(key, []))
    for b in pg.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            for sp in ln["spans"]:
                if is_red(sp["color"]) and sp["text"].strip() in TICKS and pymupdf.Rect(sp["bbox"]).intersects(clip):
                    x0, y0, x1, y1 = sp["bbox"]
                    rects.append((x0 - 1, y0 - 1, x1 + 1, y1 + 1))
    if strip:
        for dw in pg.get_drawings():
            r = dw["rect"]
            if not r.intersects(clip):
                continue
            thin = min(r.width, r.height) < 2.5
            long_ = max(r.width, r.height) > STRIP_MIN.get(key, 40)
            near = (abs(r.x0 - clip.x0) < 4 or abs(r.x1 - clip.x1) < 4 or abs(r.y0 - clip.y0) < 4 or abs(r.y1 - clip.y1) < 4)
            if thin and long_ and near:
                rects.append((r.x0 - 1, r.y0 - 1, r.x1 + 1, r.y1 + 1))
    for (x0, y0, x1, y1) in rects:
        dr.rectangle([(x0 - clip.x0) * s, (y0 - clip.y0) * s, (x1 - clip.x0) * s, (y1 - clip.y0) * s], fill=(255, 255, 255))
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L").point(lambda v: 255 if v > 8 else 0).getbbox()
    assert bb, key
    ok = bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2
    if not ok:
        print("EDGE", key, bb, im.size)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "YIJC_H2_P3_%s_2026.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h), "masked", len(rects))
with open("%s/sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
