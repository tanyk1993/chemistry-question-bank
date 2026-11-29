"""VJC 2026 H2 P2: crop the ANSWER-side figures from the Word-exported PDF (question paper with the mark scheme overlaid:
blue answers, red marking notes) (Claude's snips). Answers STAGE; the question snips are crop_vjc26_p2_questions.py.

  Q1(c)(ii)  3d energy levels filled in (isolated Cr3+ and octahedral complex)
  Q1(c)(iii) Fig. 1.1 with the 3dz2 orbital drawn
  Q1(d)(i)   L with the three lone pairs
  Q2(b)(i)   Table 2.1 completed: the three ClF3 arrangements (black, the school's drawing) and the tick
  Q3(a)(i)   sigma and pi overlap diagrams
  Q3(a)(iii) displayed formula of the 2-hydroxybenzoate mono-anion with the intramolecular H bond
  Q3(d)(i)   the two enantiomers
  Q3(d)(iv)  intermediate B and product C
  Q4(a)(ii)  product of X + HBr
  Q4(a)(iii) the two equations (Na2CO3; excess I2 / NaOH)
  Q4(b)(i)   E1 and E2
  Q4(b)(ii)  products of heating E1 / E2 with NaOH
  Q4(c)      products on bubbling CO2 (E1: "no reaction" is the school's typed text; E2: phenol)
  Q5(b)(iii) three possible N-containing products

The pictures keep the school's blue drawing colour. The school's answer BULLET dots (blue "•") that sit inside a box are whited out
automatically (blue pixels only, so box borders stay); red marking text lies outside every region. Each region is in PDF points (page number 1-based), rendered at 400 dpi,
trimmed to its ink with a 12 px white border; a crop whose ink touches the region edge is refused.

usage: python3 -m ingest.crop_vjc26_p2_answers <word.pdf> <outdir>      (writes sizes.json too)
"""
import io
import json
import os
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]
os.makedirs(out, exist_ok=True)

# file stem -> (page, box, description)
FIGS = {
    "Q1_ans-cii":   (3,  (100.0, 96.0, 560.0, 252.0),   "Q1(c)(ii) 3d energy levels completed"),
    "Q1_ans-ciii":  (3,  (228.0, 380.0, 424.0, 526.0),  "Q1(c)(iii) Fig. 1.1 with the 3dz2 orbital"),
    "Q1_ans-di":    (4,  (255.0, 108.0, 395.0, 172.0),  "Q1(d)(i) L with the three lone pairs"),
    "Q2_ans-bi":    (6,  (110.0, 516.0, 542.0, 677.0),  "Q2(b)(i) Table 2.1 completed"),
    "Q3_ans-ai":    (8,  (110.0, 618.0, 541.0, 750.0),  "Q3(a)(i) sigma and pi bond diagrams"),
    "Q3_ans-aiii":  (9,  (118.0, 246.0, 300.0, 350.0),  "Q3(a)(iii) 2-hydroxybenzoate mono-anion with intramolecular H bond"),
    "Q3_ans-di":    (11, (118.0, 250.0, 362.0, 346.0),  "Q3(d)(i) the two enantiomers"),
    "Q3_ans-div":   (11, (110.0, 606.0, 541.0, 726.0),  "Q3(d)(iv) intermediate B and organic product C"),
    "Q4_ans-aii":   (12, (112.0, 322.0, 226.0, 402.0),  "Q4(a)(ii) product of X with HBr"),
    "Q4_ans-aiii":  (12, (100.0, 468.0, 506.0, 548.0),  "Q4(a)(iii) X + Na2CO3"),
    "Q4_ans-aiii2": (12, (82.0, 596.0, 552.0, 680.0),  "Q4(a)(iii) X + I2 / NaOH"),
    "Q4_ans-bi":    (13, (110.0, 144.0, 541.0, 245.0),  "Q4(b)(i) structures E1 and E2"),
    "Q4_ans-bii":   (13, (110.0, 304.0, 541.0, 413.0),  "Q4(b)(ii) products from E1 and from E2"),
    "Q4_ans-c":     (13, (90.0, 548.0, 541.0, 644.0),   "Q4(c) products with CO2 for E1 and E2"),
    "Q5_ans-biii":  (17, (112.0, 510.0, 434.0, 556.0),  "Q5(b)(iii) possible nitrogen-containing products"),
}
sizes, bad = [], []
for key, (pno, box, desc) in FIGS.items():
    pg = d[pno - 1]
    rect = pymupdf.Rect(*box)
    pix = pg.get_pixmap(clip=rect, dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    k = DPI / 72.0
    # white out the school's blue answer bullets that fall inside the region
    for blk in pg.get_text("dict")["blocks"]:
        for ln in blk.get("lines", []):
            for sp in ln["spans"]:
                if sp["text"].strip() in ("•", "●") and sp["color"] in (0xff, 0x3333ff):
                    x0, y0, x1, y1 = sp["bbox"]
                    if x1 > box[0] and x0 < box[2] and y1 > box[1] and y0 < box[3]:
                        # only the BLUE pixels inside the glyph box go white, so a black box border running through it survives
                        px = im.load()
                        for yy in range(max(0, round((y0 - 1 - box[1]) * k)), min(im.height, round((y1 + 1 - box[1]) * k))):
                            for xx in range(max(0, round((x0 - 1 - box[0]) * k)), min(im.width, round((x1 + 1 - box[0]) * k))):
                                r, g, bl = px[xx, yy]
                                if bl > r + 40 and bl > g + 40:
                                    px[xx, yy] = (255, 255, 255)
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).point(lambda v: 255 if v > 12 else 0).convert("L").getbbox()
    assert bb, key
    if not (bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2):
        bad.append((key, bb, im.size))
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    qn, s = key.split("_", 1)
    name = "VJC_H2_P2_%s_%s_2026.png" % (qn, s)
    o.save(os.path.join(out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))
with open(os.path.join(out, "sizes.json"), "w") as f:
    json.dump(sizes, f, indent=1)
if bad:
    raise SystemExit("EDGE INK (box cut through something): %r" % (bad,))
