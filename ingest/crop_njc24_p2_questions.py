"""NJC 2024 H2 P2: crop the 10 question-side diagram assets (Claude's snips; the user checks them and uploads them to Supabase).

The Word PDF is the question paper WITH the school's answers in text boxes (blue text, red marks, black drawn answers), so every
region below is cut from the question part of the page only:
  * 2(e)(ii) intermediate: the full stop that ends the sentence after it is whited out (MASKS);
  * 4(a) scheme: the blue answer structures of R and S inside the boxes are whited out, leaving the empty boxes and labels.
Everything else is a plain crop of the printed question figure.

  Q1  bi     2-chloro-3-hydroxypropanal skeletal structure
  Q2  a      Fig. 2.1 possible structure of NO3- (caption typed)
      d      magnalium reaction flow diagram (A, B, C labels inside the snip)
      e      Grignard reaction scheme, steps I and II
      eii    the alkoxide intermediate of stage 2
  Q4  a      cyclohexanone -> R -> S -> T scheme with empty R and S boxes
      b      compounds X and Y (labels inside the snip)
  Q5  intro  Koch mechanism for K from 2-ethylpent-1-ene
      d      Gattermann-Koch equation
      diii   table of compounds A, B, C

NOT cropped (typed in the builder): Tables 2.1, 2.2, the 4(a) step table, captions.

Each region is in PDF points (page index 0-based). Rendered at 400 dpi, trimmed to ink, 12 px white border. A crop whose ink touches
the region edge is refused; NJC_DEBUG=1 prints the touching edges instead.

usage (from the repo root): python3 -I ingest/crop_njc24_p2_questions.py <word.pdf> <outdir>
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

# file stem -> (page index, (x0, y0, x1, y1) in pt, description, white out the blue answers?)
FIGS = {
    "Q1_bi":    (2,  (262.0, 159.5, 380.0, 250.0), "Q1(b)(i) 2-chloro-3-hydroxypropanal", False),
    "Q2_a":     (3,  (275.0, 290.0, 360.0, 352.0), "Q2(a) Fig. 2.1 possible structure of NO3-", False),
    "Q2_d":     (6,  (90.0, 110.0, 532.0, 270.0),  "Q2(d) magnalium reaction scheme", False),
    "Q2_e":     (7,  (96.0, 154.0, 545.0, 218.0),  "Q2(e) Grignard reaction, steps I and II", False),
    "Q2_eii":   (7,  (190.0, 428.0, 290.0, 502.0), "Q2(e)(ii) alkoxide intermediate", False),
    "Q4_a":     (10, (96.0, 128.0, 548.0, 360.0),  "Q4(a) cyclohexanone to T scheme, empty R and S boxes", True),
    "Q4_b":     (10, (96.0, 523.5, 522.0, 588.8),  "Q4(b) compounds X and Y", False),
    "Q5_intro": (11, (105.0, 138.0, 548.0, 256.0),  "Q5 Koch mechanism for K", False),
    "Q5_d":     (13, (168.0, 98.0, 512.0, 208.0),  "Q5(d) Gattermann-Koch equation", False),
    "Q5_diii":  (13, (127.0, 410.0, 574.0, 494.0), "Q5(d)(iii) compounds A, B, C", False),
}
sizes = []


def finish(key, im, desc, scale_pt_per_px):
    """Trim to ink, refuse a crop touching its edge, add the 12 px border, write the PNG and record the printed size."""
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    assert bb, key
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2, bb[3] >= im.height - 2)) if t]
    if os.environ.get("NJC_DEBUG"):
        print(key, "touches", edges or "none")
    else:
        assert not edges, "%s: ink touches the region edge (%s), widen/narrow it" % (key, edges)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "NJC_H2_P2_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * scale_pt_per_px), round(im.height * scale_pt_per_px)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))


def white_out_blue(im, key):
    """White out every blue (answer) pixel, with a small dilation to catch the anti-aliased fringe."""
    a = np.array(im).astype(int)
    blue = (a[..., 2] - a[..., 0] > 40) & (a[..., 2] - a[..., 1] > 40)
    assert blue.sum() > 500, key + ": no blue answer ink found"
    blue = ndimage.binary_dilation(blue, iterations=3)
    px = np.array(im)
    px[blue] = 255
    print("  %s: whited out %d blue px" % (key, int(blue.sum())))
    return Image.fromarray(px)


# typed text inside a region that is not part of the figure, whited out before trimming (page pt)
MASKS = {"Q2_eii": [(254.0, 484.0, 259.0, 499.0)]}   # the sentence's closing full stop after the structure


for key, (pno, box, desc, mask) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    for mx0, my0, mx1, my1 in MASKS.get(key, []):
        k = DPI / 72.0
        im.paste((255, 255, 255), (int((mx0 - box[0]) * k), int((my0 - box[1]) * k), int((mx1 - box[0]) * k) + 1, int((my1 - box[1]) * k) + 1))
    if mask:
        im = white_out_blue(im, key)
    finish(key, im, desc, 72.0 / DPI)

with open("%s/sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
