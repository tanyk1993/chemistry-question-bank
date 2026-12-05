"""NJC 2024 H2 P3: crop the 15 answer-side drawings from the school's Word-exported solutions PDF (Claude's snips; the user checks
them and uploads them to Supabase).

The solutions PDF is the question paper with the answers in boxes: blue = typed answers and drawn structures, red = [n] / half-mark
ticks (whited out; marking notes are typed as mark-notes in build_njc24_p3_answers.py). Typed answers are typed in the builder;
only drawings are cut. Each region sits INSIDE the school's answer box; trimmed to ink, 12 px border; a crop whose ink touches its
region edge is refused (NJC_DEBUG=1 prints the edges). Pictures embedded as rasters may touch (RASTER).

  Q1 ans-ai     equation: compound A + 3Cl2 -> 2,4,6-trichloro product + 3HCl
     ans-aii    structures of B and E (with the school's "B:" / "E:" labels)
     ans-aiii   equation for reaction III (C + 2NaOH)
     ans-biii   standard-electrode-potential set-up for VO2+/V3+ (the school's picture + its typed labels)
  Q2 ans-ai     structures of P, Q and R
  Q3 ans-aiv    Born-Haber cycle for Ag2O
  Q4 ans-aiv    pH curve, glycolic acid with NaOH (the school's picture)
     ans-bi     compound A          ans-bi2   compound B
     ans-c      structures of E, F, G and D      ans-c2   structure of H (2,4-DNPH derivative of propanone)
  Q5 ans-b      structures of W, X, Y and Z
     ans-civ    titration curve, propylamine with HCl (the school's picture; its labels print as 5(a)(iii))
     ans-d      ethene -> bromoethane -> propanenitrile -> propylamine
     ans-e      SN2 mechanism, 1-bromopropane + NH3

usage (from the repo root): python3 -I ingest/crop_njc24_p3_answers.py <word.pdf> <outdir>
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
    "Q1_ans-ai":   (2,  (145.0, 88.0, 514.0, 165.5),  "Q1(a)(i) chlorination of compound A"),
    "Q1_ans-aii":  (2,  (143.0, 258.0, 400.0, 347.0), "Q1(a)(ii) structures of B and E"),
    "Q1_ans-aiii": (2,  (145.0, 473.5, 514.0, 576.0), "Q1(a)(iii) reaction III equation"),
    "Q1_ans-biii": (4,  (148.0, 179.0, 490.0, 338.0), "Q1(b)(iii) set-up for the VO2+/V3+ half-cell"),
    "Q2_ans-ai":   (7,  (143.0, 312.5, 480.0, 411.5), "Q2(a)(i) structures of P, Q and R"),
    "Q3_ans-aiv":  (14, (145.0, 283.0, 430.0, 452.0), "Q3(a)(iv) energy cycle for the lattice energy of Ag2O"),
    "Q4_ans-aiv":  (20, (178.0, 368.5, 513.0, 611.5), "Q4(a)(iv) pH curve, glycolic acid with NaOH"),
    "Q4_ans-bi":   (21, (195.0, 274.0, 295.0, 376.0), "Q4(b)(i) compound A"),
    "Q4_ans-bi2":  (21, (365.0, 274.0, 475.0, 376.0), "Q4(b)(i) compound B"),
    "Q4_ans-c":    (24, (115.0, 337.0, 525.0, 505.0), "Q4(c) structures of E, F, G and D"),
    "Q4_ans-c2":   (24, (212.0, 530.0, 371.5, 628.0), "Q4(c) structure of H"),
    "Q5_ans-b":    (26, (115.0, 281.0, 420.0, 530.0), "Q5(b) structures of W, X, Y and Z"),
    "Q5_ans-civ":  (28, (155.0, 170.0, 520.0, 424.0), "Q5(c)(iv) titration curve, propylamine with HCl"),
    "Q5_ans-d":    (29, (116.0, 143.0, 497.0, 316.0), "Q5(d) ethene to propylamine"),
    "Q5_ans-e":    (29, (114.0, 537.0, 500.0, 709.0), "Q5(e) SN2 mechanism, 1-bromopropane and NH3"),
}
RASTER = {"Q1_ans-biii", "Q4_ans-aiv", "Q5_ans-civ"}
SPECKS = {"Q5_ans-civ": [(1880, 8, 1891, 102)]}     # a stray vertical stroke above the plot, top right
# typed text inside a region that is not part of the drawing, whited out before trimming (page pt)
MASKS = {"Q1_ans-ai": [(143.0, 78.0, 178.0, 91.8)]}   # the "1(a)(i)" label above compound A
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
    bb = Image.eval(im.convert("L"), lambda v: 255 if v < 235 else 0).getbbox()   # near-white haze is not ink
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
    name = "NJC_H2_P3_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * scale_pt_per_px), round(im.height * scale_pt_per_px)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))


for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    k = DPI / 72.0
    for mx0, my0, mx1, my1 in MASKS.get(key, []):
        im.paste((255, 255, 255), (max(0, int((mx0 - box[0]) * k)), max(0, int((my0 - box[1]) * k)),
                                   int((mx1 - box[0]) * k) + 1, int((my1 - box[1]) * k) + 1))
    finish(key, white_out_red(im), desc, 72.0 / DPI)

with open("%s/sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
