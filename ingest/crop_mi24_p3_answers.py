"""MI 2024 H2 P3: crop the 18 answer-side drawings from the school's Word-exported solutions PDF (Claude's snips, at the user's
request; the user checks them and uploads them to Supabase).

The solutions PDF is the question paper with the answers typed and drawn in blue (0000FF / 0000CC); red = [n] marks and marking
notes. Unlike MI 2024 P2 there are no yellow answer rectangles: each region below is measured from the blue vector drawings
(page.get_drawings()) plus the blue labels that belong to the drawing, then
  * every red pixel (the "[1]" ticks that sit inside or next to a drawing) is whited out (RED_OUT), with a 2 px fringe;
  * trimmed to ink, 12 px white border; a crop whose ink touches its region edge is refused (MI_DEBUG=1 lists the edges).
5(a)(iii) is the school's two raster graphs with the blue answer lines, rendered from the unmodified page (the question side used
cleaned copies).

  Q2 a / a2 / a3   the three alternative answer schemes for A-C (X, Y, A, B, C), "OR" typed between them
     c             acidity order and conjugate-base stability order (labels inside the snip)
     di            4 parallel p orbitals of buta-1,3-diene
     diii          curly arrow, resonance arrow, allylic cation leading to F
     div           the two enantiomers of E with the mirror plane
     dv            cis and trans F (labels inside the snip)
     ei            hydrogen bond between ethanal and water
  Q3 aii           H2Fe(CO)4 structure
  Q4 bi            2,4-dinitrophenylhydrazine structure ("/ 2,4-dinitrophenylhydrazine, heat" typed)
     bii           ethanoyl chloride structure ("/ ethanoyl chloride, ..." typed)
     cii / cii2    Hofmann mechanism step 1 and step 2 ("Step 1:" / "Step 2:" typed)
     ciii          but-1-ene / cis-but-2-ene
  Q5 aiii          rate-concentration graphs with the answer lines
     cv            energy cycle for LiCl (the final line of working typed)

usage (from the repo root): python3 ingest/crop_mi24_p3_answers.py <word.pdf> <outdir>
Writes the PNGs plus sizes.json (printed widths, for gen_image_sizes).
"""
import io
import json
import os
import sys

import numpy as np
import pymupdf
from PIL import Image, ImageChops
from scipy import ndimage

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]
os.makedirs(out, exist_ok=True)

# file stem -> (page index 0-based, (x0, y0, x1, y1) pt, description)
FIGS = {
    "Q2_ans-a":    (5,  (156.0, 66.0, 512.0, 212.0),  "Q2(a) answer scheme 1: A, B, C, X, Y"),
    "Q2_ans-a2":   (5,  (156.0, 243.0, 508.0, 394.0), "Q2(a) answer scheme 2 (OR)"),
    "Q2_ans-a3":   (5,  (174.0, 419.0, 490.0, 571.0), "Q2(a) answer scheme 3 (OR)"),
    "Q2_ans-c":    (6,  (178.0, 316.0, 480.0, 416.0), "Q2(c) acidity order and conjugate-base stability order"),
    "Q2_ans-di":   (7,  (122.0, 400.0, 212.0, 458.0), "Q2(d)(i) 4 parallel p orbitals"),
    "Q2_ans-diii": (8,  (120.0, 144.0, 376.0, 212.0), "Q2(d)(iii) curly arrow to the allylic cation"),
    "Q2_ans-div":  (8,  (120.0, 255.0, 332.0, 333.0), "Q2(d)(iv) enantiomers of E, mirror plane"),
    "Q2_ans-dv":   (8,  (120.0, 366.0, 362.0, 426.0), "Q2(d)(v) cis and trans F"),
    "Q2_ans-ei":   (8,  (120.0, 554.0, 272.0, 631.0), "Q2(e)(i) hydrogen bond, ethanal and water"),
    "Q3_ans-aii":  (10, (122.0, 491.0, 212.0, 554.0), "Q3(a)(ii) H2Fe(CO)4"),
    "Q4_ans-bi":   (14, (122.0, 438.0, 228.0, 501.0), "Q4(b)(i) 2,4-dinitrophenylhydrazine"),
    "Q4_ans-bii":  (14, (122.0, 577.0, 163.5, 620.0), "Q4(b)(ii) ethanoyl chloride"),
    "Q4_ans-cii":  (15, (122.0, 395.0, 345.0, 439.8), "Q4(c)(ii) mechanism step 1"),
    "Q4_ans-cii2": (15, (122.0, 489.0, 332.0, 553.5), "Q4(c)(ii) mechanism step 2"),
    "Q4_ans-ciii": (15, (122.0, 604.0, 230.0, 635.0), "Q4(c)(iii) but-1-ene / cis-but-2-ene"),
    "Q5_ans-aiii": (18, (115.0, 490.0, 458.0, 626.0), "Q5(a)(iii) rate-concentration graphs with the answer lines"),
    "Q5_ans-cv":   (20, (218.0, 337.0, 518.0, 420.0), "Q5(c)(v) energy cycle for LiCl"),
}
sizes = []


def white_out_red(im):
    a = np.array(im).astype(int)
    red = (a[..., 0] > 150) & (a[..., 1] < 120) & (a[..., 2] < 120)
    red = ndimage.binary_dilation(red, iterations=2)
    a[red] = 255
    return Image.fromarray(a.astype(np.uint8))


for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = white_out_red(Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB"))
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    assert bb, key
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2, bb[3] >= im.height - 2)) if t]
    if os.environ.get("MI_DEBUG"):
        print(key, "touches", edges or "none")
    else:
        assert not edges, "%s: ink touches the region edge (%s), widen/narrow it" % (key, edges)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "MI_H2_P3_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))

with open("%s/sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
