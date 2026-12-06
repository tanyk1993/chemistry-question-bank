"""NYJC 2024 H2 P2: crop the answer-side figures from the school's Word-exported PDF (question paper with the mark scheme
overlaid: answers in blue, marking notes and ticks in red). The user checks the PNGs and uploads them to Supabase.

  Q2(a)(i)   dot-and-cross diagram of O3
  Q2(b)(i)   "FYI" structure of NO2 (the school's drawing beside its bond-angle answer)
  Q2(c)      the two pV against T lines on the given axes (axes, labels and the blue lines in one picture)
  Q5(a)(ii)  the "Or" alternative: two acylium-type cations compared (typed prose and structures interleaved, one picture)
  Q5(b)(i)   the two-step mechanism, with the slow / fast labels
  Q5(c)(i)   2-methylpropan-2-amine skeleton (inline, between "ethanolic" and the formula)
  Q6(a)(i)   the two p-orbital overlap drawings joined by "or"
  Q6(b)(ii)  the school's answer table (phenyl radical | phenyl cation)
  Q6(c)(ii)  structure of F (nitrobenzene) from inside the given box (box and its label F are not in the snip)
  Q6(c)(iv)  structure of H (4-hydroxyacetophenone)

All crops come from the ORIGINAL PDF. The red tick "[1]" beside a drawing is whited out (MASKS, in pt); any red ink left in
a crop is refused, and so is ink touching the region edge. Each region is in PDF points (page 1-based = printed page
number), rendered at 400 dpi, trimmed to its ink and given a 12 px white border. Typed labels are NOT in the snips.

usage (from the repo root): python3 -m ingest.crop_nyjc24_p2_answers <word.pdf> <outdir>   (writes sizes.json too)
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

# storage name -> (page, (x0, y0, x1, y1) pt, description, [white masks (x0, y0, x1, y1) pt])
FIGS = {
    "NYJC_H2_P2_Q2_ans-ai_2024.png":   (4,  (120.0, 118.0, 215.0, 152.0), "Q2(a)(i) dot-and-cross diagram of O3", []),
    "NYJC_H2_P2_Q2_ans-bi_2024.png":   (4,  (236.5, 486.0, 311.0, 528.0), "Q2(b)(i) FYI structure of NO2", []),
    "NYJC_H2_P2_Q2_ans-c_2024.png":    (5,  (100.0, 296.0, 444.0, 511.0), "Q2(c) pV against T lines for O2 and O3", []),
    "NYJC_H2_P2_Q5_ans-aii_2024.png":  (12, (140.0, 52.0, 530.0, 198.0),  "Q5(a)(ii) alternative answer with cation structures", []),
    "NYJC_H2_P2_Q5_ans-bi_2024.png":   (12, (84.0, 400.0, 510.0, 600.0),  "Q5(b)(i) mechanism of step 2 (slow, fast)", []),
    "NYJC_H2_P2_Q5_ans-ci_2024.png":   (13, (175.0, 459.0, 225.5, 497.5), "Q5(c)(i) 2-methylpropan-2-amine (inline)", []),
    "NYJC_H2_P2_Q6_ans-ai_2024.png":   (15, (120.0, 636.0, 475.0, 752.0), "Q6(a)(i) p-orbital overlap drawings (two versions, or)", [(456.0, 731.0, 474.0, 746.0)]),
    "NYJC_H2_P2_Q6_ans-bii_2024.png":  (16, (118.0, 412.0, 478.0, 610.0), "Q6(b)(ii) products of homolytic and heterolytic fission", []),
    "NYJC_H2_P2_Q6_ans-cii_2024.png":  (17, (234.0, 97.0, 324.0, 164.0), "Q6(c)(ii) structure of F", []),
    "NYJC_H2_P2_Q6_ans-civ_2024.png":  (18, (120.0, 304.0, 190.0, 407.0), "Q6(c)(iv) structure of H", []),
}

sizes, bad = [], []
for name, (pno, box, desc, masks) in FIGS.items():
    pix = d[pno - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    if masks:
        dr = ImageDraw.Draw(im)
        for (x0, y0, x1, y1) in masks:
            dr.rectangle([(x0 - box[0]) * DPI / 72, (y0 - box[1]) * DPI / 72,
                          (x1 - box[0]) * DPI / 72, (y1 - box[1]) * DPI / 72], fill=(255, 255, 255))
    diff = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L")
    bb = diff.point(lambda v: 255 if v > 40 else 0).getbbox()
    assert bb, name
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2, bb[3] >= im.height - 2)) if t]
    if edges:
        bad.append((name, "ink touches region edge", edges))
    px = im.load()
    red = sum(1 for x in range(0, im.width, 2) for y in range(0, im.height, 2)
              if px[x, y][0] > 200 and px[x, y][1] < 90 and px[x, y][2] < 90)
    if red > 3:
        bad.append((name, "red ink left", red))
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    o.save(os.path.join(out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "%d x %d pt" % (w, h))
with open(os.path.join(out, "sizes.json"), "w") as f:
    json.dump(sizes, f, indent=1, ensure_ascii=False)
if bad:
    raise SystemExit("PROBLEMS: %r" % (bad,))
