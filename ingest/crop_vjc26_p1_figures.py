"""VJC 2026 H2 P1: crop every question-side diagram from the Word PDF
(Claude's snips, for the user to check).

  Q1   electric-field plates with paths 1-4 (+ / - and numbers are in the picture)
  Q5   two glass vessels M and N with a valve
  Q12  four [I2] against time graphs = option set A-D (printed letters painted out)
  Q14  stem: the helium p-T graph; options: four p-T graphs A-D (letters excluded)
  Q15  AgCl precipitate against NaCl added graph
  Q16  structure of compound J (the printed label "J" is part of the snip)
  Q20  structure of compound Y
  Q22  scheme P --reagent Q--> R (the printed labels are part of the snip)
  Q23  stem1: the Wittig scheme; stem2 / stem3: the two reactant structures that
       sit INSIDE the line "Which is formed when [..] reacts with [..] ?" (inline
       images); options A-D: four product structures (printed letters painted out)
  Q24  stem1: the S -> T -> V scheme; TA-TD: the "structure of T" cell of table rows
       A-D (inline images in a typed table)
  Q25  polyvinylacetate chain
  Q27  hydrogen electrode diagram

Each region is in PDF points (page index 0-based). Rendered at 400 dpi, trimmed to
its ink, 12 px white border. A crop whose ink touches the region edge is refused
(the box cut through something). Single-letter words A-D inside an OPTION region are
painted white before trimming (the option letter is printed beside / over the figure).

usage: python3 -m ingest.crop_vjc26_p1_figures <word.pdf> <outdir>
Writes the PNGs plus sizes.json (printed widths, for gen_image_sizes).
"""
import io
import json
import sys

import pymupdf
from PIL import Image, ImageChops, ImageDraw

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]

# file stem -> (page index, (x0, y0, x1, y1) in pt, description, paint-out option letters?)
FIGS = {
    "Q1_stem1":   (1, (200.0, 145.0, 400.0, 262.0), "Q1 electric field plates, paths 1-4", False),
    "Q5_stem1":   (2, (220.0, 214.0, 400.0, 298.0), "Q5 glass vessels M and N", False),
    "Q12_A":      (4, (68.0, 458.0, 182.0, 570.0), "Q12 graph A", True),
    "Q12_B":      (4, (186.0, 458.0, 303.0, 570.0), "Q12 graph B", True),
    "Q12_C":      (4, (306.0, 458.0, 424.0, 570.0), "Q12 graph C", True),
    "Q12_D":      (4, (428.0, 458.0, 548.0, 570.0), "Q12 graph D", True),
    "Q14_stem1":  (5, (196.0, 146.0, 402.0, 268.0), "Q14 helium p-T graph", False),
    "Q14_A":      (5, (92.0, 292.0, 410.0, 412.0), "Q14 graph A", False),
    "Q14_B":      (5, (92.0, 420.0, 410.0, 545.0), "Q14 graph B", False),
    "Q14_C":      (5, (92.0, 547.0, 410.0, 666.0), "Q14 graph C", False),
    "Q14_D":      (5, (92.0, 670.0, 410.0, 790.0), "Q14 graph D", False),
    "Q15_stem1":  (6, (128.0, 92.0, 490.0, 268.0), "Q15 AgCl precipitate graph", False),
    "Q16_stem1":  (6, (225.0, 415.0, 360.0, 485.0), "Q16 structure of J", False),
    "Q20_stem1":  (7, (232.0, 547.0, 385.0, 630.0), "Q20 structure of Y", False),
    "Q22_stem1":  (8, (135.0, 238.0, 410.0, 303.0), "Q22 scheme P to R", False),
    "Q23_stem1":  (8, (68.0, 494.0, 565.0, 580.0), "Q23 Wittig scheme", False),
    "Q23_stem2":  (8, (183.0, 583.0, 250.0, 636.0), "Q23 inline: methyl 2-oxopropanoate", False),
    "Q23_stem3":  (8, (307.0, 592.0, 404.0, 632.0), "Q23 inline: (Ph)3P=CH-CH2-cyclohexane", False),
    "Q23_A":      (8, (68.0, 640.0, 172.0, 706.0), "Q23 option A", True),
    "Q23_B":      (8, (186.0, 640.0, 292.0, 706.0), "Q23 option B", True),
    "Q23_C":      (8, (306.0, 640.0, 392.0, 710.0), "Q23 option C", True),
    "Q23_D":      (8, (412.0, 640.0, 516.0, 702.0), "Q23 option D", True),
    "Q24_stem1":  (9, (144.0, 86.0, 492.0, 160.0), "Q24 scheme S to T to V", False),
    "Q24_TA":     (9, (112.0, 230.0, 217.0, 296.0), "Q24 table row A: structure of T", False),
    "Q24_TB":     (9, (112.0, 298.0, 217.0, 365.0), "Q24 table row B: structure of T", False),
    "Q24_TC":     (9, (112.0, 367.0, 217.0, 434.0), "Q24 table row C: structure of T", False),
    "Q24_TD":     (9, (112.0, 436.0, 217.0, 503.0), "Q24 table row D: structure of T", False),
    "Q25_stem1":  (9, (245.0, 562.0, 345.0, 658.0), "Q25 polyvinylacetate chain", False),
    "Q27_stem1":  (10, (110.0, 240.0, 420.0, 342.0), "Q27 hydrogen electrode", False),
}

sizes = []
for key, (pno, box, desc, paint) in FIGS.items():
    page = d[pno]
    pix = page.get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    if paint:
        s = DPI / 72.0
        dr = ImageDraw.Draw(im)
        for w in page.get_text("words", clip=pymupdf.Rect(*box)):
            if w[4] in ("A", "B", "C", "D"):
                dr.rectangle([(w[0] - 0.5 - box[0]) * s, (w[1] - 0.5 - box[1]) * s,
                              (w[2] + 0.5 - box[0]) * s, (w[3] + 0.5 - box[1]) * s],
                             fill=(255, 255, 255))
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    assert bb, key
    assert bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2, (
        key, bb, im.size)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "VJC_H2_P1_%s_2026.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))
with open("%s/sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
