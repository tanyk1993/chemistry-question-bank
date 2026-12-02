"""MI 2024 H2 P2: crop the 10 question-side diagram assets (Claude's snips, at the user's request; the user checks them and
uploads them to Supabase).

The Word PDF is the question paper WITH the school's answers painted in (blue text, red marks, yellow answer pictures), so every
region below is cut from the question part of the page and the answers are taken out:
  * 1(c)(iii) maleic anhydride scheme and 3(a)(v) A -> B / C scheme: the yellow answer pictures (and the red [1] inside them) are
    whited out, leaving the empty answer boxes with their labels;
  * 4(g)(ii) Fig. 4.2: the school's raster (word/media image, 1124 x 615 px) has the dotted NH3 answer curve and its label baked in.
    They are erased (the pV axis, the H2 line and the ideal-gas line stay) and the H2 line is redrawn straight;
    needs the .docx as a third argument.
Everything else is a plain crop of the printed question figure.

  Q1  c      fumaric acid / maleic acid structures (labels inside the snip)
      ciii   maleic anhydride + H2O -> maleic acid scheme, empty box for the anhydride
  Q2  d      first rhodanese step (thiol + thiosulfate -> persulfide + sulfite)
      d2     second rhodanese step (persulfide + cyanide -> thiol + thiocyanate)
      dii    Fig. 2.1 rate vs [Na2S2O3] (caption typed)
  Q3  av     compound A with the KCC and KMnO4 arrows and the empty boxes of B and C
  Q4  biii   Fig. 4.1 CO2 capture flow diagram (caption typed)
      gii    Fig. 4.2 pV against p for an ideal gas and H2 (caption typed), no NH3 curve
  Q5  g      Paal-Knorr general scheme
      g2     the two reactant schemes giving F and G (F and G labels inside the snip)

NOT cropped (typed in the builder): Table 1.1, 1.2, 2.1, 5.1 and the F / G answer boxes of 5(g); captions are typed.

Each region is in PDF points (page index 0-based). Each crop is rendered at 400 dpi, trimmed to its ink and given a 12 px white
border. A crop whose ink touches the region edge is refused (the box cut through something); MI_DEBUG=1 prints the touching edges.

usage (from the repo root): python3 -m ingest.crop_mi24_p2_questions <word.pdf> <outdir> <word.docx>
Writes the PNGs plus sizes.json (printed widths, for gen_image_sizes).
"""
import io
import json
import os
import sys
import zipfile

import numpy as np
import pymupdf
from PIL import Image, ImageChops, ImageDraw
from scipy import ndimage

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]
docx = sys.argv[3] if len(sys.argv) > 3 else None
os.makedirs(out, exist_ok=True)

# file stem -> (page index, (x0, y0, x1, y1) in pt, description, mask the yellow answer pictures?)
FIGS = {
    "Q1_c":     (3,  (130.0, 100.0, 500.0, 202.0), "Q1(c) fumaric acid and maleic acid structures", False),
    "Q1_ciii":  (3,  (118.0, 622.0, 526.0, 748.0), "Q1(c)(iii) maleic anhydride + H2O -> maleic acid (empty box)", True),
    "Q2_d":     (7,  (140.0, 150.0, 500.0, 242.0), "Q2(d) rhodanese step 1 thiol + thiosulfate -> persulfide", False),
    "Q2_d2":    (7,  (140.0, 268.0, 500.0, 362.0), "Q2(d) rhodanese step 2 persulfide + cyanide -> thiol + thiocyanate", False),
    "Q2_dii":   (7,  (185.0, 480.0, 445.0, 658.0), "Q2(d)(ii) Fig. 2.1 rate vs [Na2S2O3]", False),
    "Q3_av":    (10, (112.0, 222.0, 536.0, 494.0), "Q3(a)(v) compound A to B (KCC) and C (KMnO4), empty boxes", True),
    "Q4_biii":  (13, (88.0, 155.0, 532.0, 344.0),  "Q4(b)(iii) Fig. 4.1 CO2 capture flow diagram", False),
    "Q5_g":     (18, (136.0, 108.0, 500.0, 184.0), "Q5(g) Paal-Knorr general scheme", False),
    "Q5_g2":    (18, (84.0, 262.0, 460.0, 404.0),  "Q5(g) reactants giving pyrroles F and G", False),
}
sizes = []


def finish(key, im, desc, scale_pt_per_px):
    """Trim to ink, refuse a crop touching its edge, add the 12 px border, write the PNG and record the printed size."""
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
    name = "MI_H2_P2_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * scale_pt_per_px), round(im.height * scale_pt_per_px)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))


def white_out_yellow(im, key):
    """Fill the bounding box of every yellow answer picture (and the red [1] it carries) with white."""
    a = np.array(im).astype(int)
    yel = (a[..., 0] > 235) & (a[..., 1] > 235) & (a[..., 2] < 120)
    yel = ndimage.binary_closing(yel, iterations=6)
    lab, n = ndimage.label(yel)
    boxes = [s for s, k in zip(ndimage.find_objects(lab), range(1, n + 1)) if (lab[s] == k).sum() > 4000]
    assert boxes, key + ": no yellow answer picture found"
    px = np.array(im)
    for ys, xs in boxes:
        px[max(ys.start - 3, 0):ys.stop + 3, max(xs.start - 3, 0):xs.stop + 3] = 255
    print("  %s: whited out %d yellow answer picture(s)" % (key, len(boxes)))
    return Image.fromarray(px)


for key, (pno, box, desc, mask) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    if mask:
        im = white_out_yellow(im, key)
    finish(key, im, desc, 72.0 / DPI)

# ---- Q4(g)(ii) Fig. 4.2: the school's raster with the NH3 answer curve removed ----
assert docx, "the .docx is needed for Fig. 4.2 (third argument)"
with zipfile.ZipFile(docx) as z:
    raw = Image.open(io.BytesIO(z.read("word/media/image12.png"))).convert("RGB")
assert raw.size == (1124, 615), raw.size
# printed width of the picture on page 15 (index 14): the PDF places it 288.46 pt wide
pdfimg = [i for i in d[14].get_image_info() if i["width"] == 801 and i["height"] == 438]
assert len(pdfimg) == 1, pdfimg
pw = pdfimg[0]["bbox"][2] - pdfimg[0]["bbox"][0]
a = np.array(raw)
g = a.astype(int).mean(axis=2)
# 1. ideal-gas band (rows 379-390): curve pixels (darker than the dotted line) -> light grey
band = g[379:391, 121:905]
a[379:391, 121:905][band < 165] = 190
# 2. erase the curve zone above and below the band, and the NH3 label (x 770-850) with it
a[60:379, 121:905] = 255
a[391:570, 121:905] = 255
# 3. tidy the band: the dotted line spans rows 381-387 only, and the black start blob right of the axis goes
a[379:381, 121:905] = 255
a[388:391, 121:905] = 255
a[379:392, 120:124] = 255
# 4. redraw the H2 line anti-aliased (original: y = 381 at the axis, 318.2 at x = 905, ~3 px, grey ~100)
S = 4
lay = Image.new("L", (raw.width * S, raw.height * S), 255)
ImageDraw.Draw(lay).line([(118 * S, 381 * S), (905 * S, 318.2 * S)], fill=100, width=int(3.2 * S))
la = np.array(lay.resize(raw.size, Image.LANCZOS))
m = np.zeros(la.shape, bool)
m[:, 119:906] = la[:, 119:906] < 250
for ch in range(3):
    a[..., ch] = np.where(m, np.minimum(a[..., ch], la), a[..., ch])
im = Image.fromarray(a)
if os.environ.get("MI_DEBUG"):
    im.save("%s/_fig42_clean_full.png" % out)
finish("Q4_gii", im, "Q4(g)(ii) Fig. 4.2 pV vs p, ideal gas and H2 (NH3 answer curve removed)", pw / raw.width)

with open("%s/sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
