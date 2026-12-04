"""NJC 2024 H2 P2: crop the 12 answer-side drawings from the school's Word-exported solutions PDF (Claude's snips; the user checks
them and uploads them to Supabase).

The solutions PDF is the question paper with the answers in text boxes: blue = typed answers, red = [n] marks and marking notes,
black = drawn answers (vector structures, embedded pictures, two handwritten diagrams in Q2(e)(ii) and Q6(b)). Typed answers
(including the Word equations of 3(a), 5(e)(i), 6(a)(ii), 6(a)(v)) are typed in build_njc24_p2_answers.py; only drawings are cut.
Each region sits INSIDE the school's answer box (its frame is not part of the answer), then:
  * red ink ([1] ticks; the marking notes are typed as mark-notes instead) is whited out, with a small dilation;
  * stray specks inside the school's pictures are whited out (SPECKS); Q1(b)(iv) is the school's raster cut on its own edges;
  * trimmed to ink, 12 px white border; a crop whose ink touches its region edge is refused (NJC_DEBUG=1 prints the edges).

  Q1 biv     cis isomer intramolecular hydrogen bond diagram
  Q2 ci      dot-and-cross diagram of BeCl2
     ciiiI   Be2Cl4 dimer with dative bonds (structure of Y)
     eii     mechanism of step I (handwritten picture + the MgBr+ label)
     eiv     1-methylcyclohexan-1-ol
  Q4 a       compound R (cyclohexanol, blue, from inside the scheme box)
     a2      compound S (chlorocyclohexane, blue, from inside the scheme box)
  Q5 aii     the two enantiomers of K with the mirror line
     bi      structure of L
     c       structure of M
  Q6 bi      dot-and-cross diagram of KSCN (handwritten)
     bii     [Fe(SCN)(H2O)5]2+ 3D structure (handwritten)

usage (from the repo root): python3 -I ingest/crop_njc24_p2_answers.py <word.pdf> <outdir>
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
    "Q1_ans-biv":   (2,  (279.0, 519.5, 367.5, 605.5), "Q1(b)(iv) intramolecular H-bond in the cis isomer"),
    "Q2_ans-ci":    (5,  (164.0, 172.0, 276.0, 208.0), "Q2(c)(i) dot-and-cross of BeCl2"),
    "Q2_ans-ciiiI": (5,  (220.0, 476.0, 420.0, 533.0), "Q2(c)(iii)(I) Be2Cl4 dimer, dative bonds"),
    "Q2_ans-eii":   (7,  (110.0, 556.0, 500.0, 740.0), "Q2(e)(ii) mechanism of step I"),
    "Q2_ans-eiv":   (8,  (145.0, 280.0, 300.0, 344.0), "Q2(e)(iv) 1-methylcyclohexan-1-ol"),
    "Q4_ans-a":     (10, (246.0, 137.4, 342.0, 207.0), "Q4(a) compound R, cyclohexanol"),
    "Q4_ans-a2":    (10, (419.0, 135.0, 515.0, 205.0), "Q4(a) compound S, chlorocyclohexane"),
    "Q5_ans-aii":   (11, (140.0, 368.0, 430.0, 496.0), "Q5(a)(ii) enantiomers of K"),
    "Q5_ans-bi":    (11, (149.0, 615.0, 305.0, 740.0), "Q5(b)(i) structure of L"),
    "Q5_ans-c":     (12, (242.0, 305.0, 388.0, 407.0), "Q5(c) structure of M"),
    "Q6_ans-bi":    (17, (140.0, 140.0, 456.0, 214.0), "Q6(b)(i) dot-and-cross of KSCN"),
    "Q6_ans-bii":   (17, (108.0, 308.0, 352.0, 428.0), "Q6(b)(ii) [Fe(SCN)(H2O)5]2+ structure"),
}
# rasters that fill their region edge to edge (the school's embedded picture): touching the edge is expected
RASTER = {"Q1_ans-biv"}
# stray specks in the school's own pictures, whited out in the FINISHED png (pixel boxes incl. the 12 px border)
SPECKS = {"Q2_ans-eii": [(722, 427, 741, 449)],     # a lone dot between the two rows of the handwritten mechanism
          "Q2_ans-ci": [(6, 168, 21, 186)]}         # a stray mark under the first Cl
sizes = []


def white_out_red(im):
    a = np.array(im).astype(int)
    red = (a[..., 0] > 150) & (a[..., 0] - a[..., 1] > 80) & (a[..., 0] - a[..., 2] > 80)
    if not red.any():
        return im
    red = ndimage.binary_dilation(red, iterations=4)
    px = np.array(im)
    px[red] = 255
    return Image.fromarray(px)


def finish(key, im, desc, scale_pt_per_px):
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    assert bb, key
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2, bb[3] >= im.height - 2)) if t]
    if os.environ.get("NJC_DEBUG"):
        print(key, "touches", edges or "none")
    else:
        assert not edges or key in RASTER, "%s: ink touches the region edge (%s), widen/narrow it" % (key, edges)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    for box in SPECKS.get(key, []):
        o.paste((255, 255, 255), box)
    name = "NJC_H2_P2_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * scale_pt_per_px), round(im.height * scale_pt_per_px)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))


for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    finish(key, white_out_red(im), desc, 72.0 / DPI)

with open("%s/sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
