"""RVHS 2024 H2 P3: crop the 6 question-side diagram assets from the Word PDF (the user checks and uploads them).

Same method as crop_rvhs24_p2_questions.py: each region is in PDF points (1-based page = printed page number),
rendered at 400 dpi, trimmed to its ink and given a 12 px white border. A crop whose ink touches the region edge is refused.
The structure names under Q1(b) and the letters D, E, F under the Q5(d) scheme are part of the pictures.

usage (from the repo root): python3 -m ingest.crop_rvhs24_p3_questions <word.pdf> <outdir>
Writes the PNGs plus sizes.json (printed widths in pt, for gen_image_sizes).
"""
import io
import json
import os
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
doc = pymupdf.open(src)

# storage name -> (page number 1-based, (x0, y0, x1, y1) pt, description)
FIGS = {
    "RVHS_H2_P3_Q1_b_2024.png":     (3,  (175.0, 105.0, 445.0, 262.0), "Q1(b) 3-aminobenzonitrile and benzylamine"),
    "RVHS_H2_P3_Q1_d_2024.png":     (5,  (180.0, 97.0, 460.0, 308.0),  "Q1(d) bomb calorimeter set-up"),
    "RVHS_H2_P3_Q2_c_2024.png":     (10, (105.0, 270.0, 545.0, 592.0), "Q2(c) Ellingham diagram"),
    "RVHS_H2_P3_Q5_c_2024.png":     (26, (235.0, 318.0, 392.0, 465.0), "Q5(c) sodium chloride lattice"),
    "RVHS_H2_P3_Q5_d_2024.png":     (28, (100.0, 141.0, 525.0, 298.0), "Q5(d) reaction of D with E to give F and HF"),
    "RVHS_H2_P3_Q5_diii_2024.png":  (28, (359.0, 568.0, 458.0, 668.0), "Q5(d)(iii) Kekule representation of D (inline)"),
}

MASKS = {}

sizes = []
for name, (pno, box, desc) in FIGS.items():
    pix = doc[pno - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    from PIL import ImageDraw
    for (mx0, my0, mx1, my1) in MASKS.get(name, []):
        k = DPI / 72.0
        ImageDraw.Draw(im).rectangle([round((mx0 - box[0]) * k), round((my0 - box[1]) * k),
                                      round((mx1 - box[0]) * k), round((my1 - box[1]) * k)], fill=(255, 255, 255))
    diff = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L")
    bb = diff.point(lambda v: 255 if v > 40 else 0).getbbox()
    assert bb, name
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2,
                                       bb[3] >= im.height - 2)) if t]
    if os.environ.get("RVHS_DEBUG"):
        print(name, "edges touched:", "".join(edges) or "none")
    else:
        assert not edges, "%s: ink touches the region edge (%s), widen or narrow the region" % (name, edges)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    o.save(os.path.join(out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "%d x %d pt" % (w, h))
json.dump(sizes, open(os.path.join(out, "sizes.json"), "w"), indent=1, ensure_ascii=False)
