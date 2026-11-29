"""VJC 2026 H2 P2: crop the 13 question-side diagram assets from the Word PDF (Claude's snips; the user checks them).

The school's PDF is the question paper with the mark scheme overlaid in blue / red. Only page 3 has answer marks INSIDE a
question figure, so only the two page-3 figures are cropped from the colour-stripped copy (strip_answer_colours.clean):
  Q1(c)(ii) energy-level axes (the blue 3d levels are the answer) and Q1(c)(iii) Fig. 1.1 axes (the blue lobe is the answer).
The Fig. 1.1 lobe is a Form XObject (/Meta51) with a WHITE fill under a blue outline, so removing the blue alone leaves
a white patch that hides the z axis; the form is deleted from the page stream as well.
Every other figure has no answer content in its region and is cropped from the ORIGINAL PDF (this matters for Fig. 5.3,
whose coloured ethanolamine droplets are part of the question picture and would be removed by the colour stripper).

NOT cropped (typed in the builder instead): Table 2.1 (the three drawn ClF3 structures in black are the school's answer;
the question gives an empty table), Table 1.1, the answer boxes of Q3(a)(i), Q3(d)(iv), Q4(b)(i), (b)(ii), (c).
Captions ("Fig. 1.1", "Fig. 5.2" ...) are typed in the question, not in the snips. A structure's own name label IS in the snip.

Each region is in PDF points (page number 1-based). Each crop is rendered at 400 dpi, trimmed to its ink and given a 12 px
white border. A crop whose ink touches the region edge is refused (the box cut through something).

usage (from the repo root): python3 -m ingest.crop_vjc26_p2_questions <word.pdf> <outdir>
Writes the PNGs plus sizes.json (printed widths, for gen_image_sizes).
"""
import io
import json
import os
import sys

import pymupdf
from PIL import Image, ImageChops

from ingest import strip_answer_colours

DPI = 400
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)

# ---- colour-stripped copy (page 3 only is used from it)
clean_pdf = os.path.join(out, "_question_layer.pdf")
strip_answer_colours.clean(src, clean_pdf, {})
dc = pymupdf.open(clean_pdf)
pg3 = dc[2]
xr = pg3.get_contents()
body = pg3.read_contents()
assert body.count(b"/Meta51 Do") == 1, "expected exactly one /Meta51 Do on page 3"
dc.update_stream(xr[0], body.replace(b"/Meta51 Do", b" "))
for x in xr[1:]:
    dc.update_stream(x, b" ")
dorig = pymupdf.open(src)

# file stem -> (source, page number, (x0, y0, x1, y1) in pt, description)
FIGS = {
    "Q1_cii":   ("clean", 3,  (100.0, 96.0, 560.0, 252.0), "Q1(c)(ii) energy axes, isolated Cr3+ ion vs octahedral complex"),
    "Q1_ciii":  ("clean", 3,  (228.0, 380.0, 424.0, 526.0), "Q1(c)(iii) Fig. 1.1 x, y, z axes"),
    "Q1_d":     ("orig",  3,  (190.0, 606.0, 400.0, 677.0), "Q1(d) Fig. 1.2 dianion L"),
    "Q2_b":     ("orig",  6,  (290.0, 325.0, 360.0, 384.5), "Q2(b) Fig. 2.1 trigonal bipyramidal arrangement"),
    "Q3_a":     ("orig",  8,  (138.0, 100.0, 458.0, 566.0), "Q3(a) table of acids, formulae and pKa values"),
    "Q3_di":    ("orig",  11, (92.0, 392.0, 548.0, 446.0),  "Q3(d) ethane-1,2-diol to compound C, steps I-III"),
    "Q4_a":     ("orig",  12, (222.0, 106.0, 355.0, 214.0), "Q4(a) compound X"),
    "Q5_aii":   ("orig",  14, (118.0, 480.0, 430.0, 638.0), "Q5(a)(ii) Fig. 5.1 [Cl-] against time"),
    "Q5_b":     ("orig",  17, (190.0, 118.0, 395.0, 170.0), "Q5(b) NH3 + ethylene oxide to ethanolamine"),
    "Q5_b2":    ("orig",  17, (183.0, 207.0, 415.0, 289.0), "Q5(b) Fig. 5.2 two-step mechanism"),
    "Q5_biii":  ("orig",  18, (91.0, 96.0, 466.0, 326.0),   "Q5(b)(iii) Fig. 5.3 two-chamber system"),
    "Q5_biii2": ("orig",  18, (135.0, 384.0, 470.0, 446.0), "Q5(b)(iii) ethanolamine + CO2 reversible reaction"),
    "Q5_biii3": ("orig",  18, (100.0, 484.0, 440.0, 650.0), "Q5(b)(iii) Fig. 5.4 Kc against temperature"),
}
sizes = []
for key, (which, pno, box, desc) in FIGS.items():
    d = dc if which == "clean" else dorig
    pix = d[pno - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    # threshold: a near-white row (253-254) from the white canvas rectangle is not ink
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L").point(lambda v: 255 if v > 12 else 0).getbbox()
    assert bb, key
    assert bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2, (key, bb, im.size)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "VJC_H2_P2_%s_2026.png" % key
    o.save(os.path.join(out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))
with open(os.path.join(out, "sizes.json"), "w") as f:
    json.dump(sizes, f, indent=1)
