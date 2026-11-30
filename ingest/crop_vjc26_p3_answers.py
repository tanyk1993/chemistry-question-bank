"""VJC 2026 H2 P3: crop the ANSWER-side figures from the Word-exported PDF (question paper with the mark scheme overlaid:
blue answers, red marking notes) (Claude's snips). Answers STAGE; the question snips are crop_vjc26_p3_questions.py.

  Q2(c)(ii)  phenylamine + 3Br2 -> 2,4,6-tribromophenylamine + 3HBr (the whole equation, as drawn)
  Q2(d)(i)   structure of N (sodium 2-hydroxypropanoate)
  Q2(d)(ii)  equation M + 2NaOH -> N + H2O + NaBr
  Q2(d)(iv)  two repeat units of the polymer
  Q3(b)(iii) the completed A to F table (borders and printed letters are part of the picture)
  Q3(c)(i)   the completed H and K boxes
  Q3(c)(iii) J + 2,4-dinitrophenylhydrazine equation
  Q3(c)(v)   product of the Ni / H2 reduction of J
  Q4(b)(i)   energy cycle for the enthalpy change of solution of CoCl2
  Q4(c)(ii)  three-step mechanism for CH3COCl + H2O
  Q5(a)(ii) SN2 mechanism with stereochemistry (reactant, transition state, product)

The pictures keep the school's blue drawing colour. Typed answers (text) are NOT cropped; they are typed in build_vjc26_p3_answers.py.
Red marking notes ("1 mark each ...") lie outside every region and each crop is asserted to hold no red pixel. Each region is in PDF
points (page number 1-based), rendered at 400 dpi, trimmed to its ink with a 12 px white border; a crop whose ink touches the region
edge is refused.

usage: python3 -m ingest.crop_vjc26_p3_answers <word.pdf> <outdir>      (writes sizes.json too)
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
    "Q2_ans-cii":  (6,  (100.0, 686.0, 352.0, 762.0),  "Q2(c)(ii) phenylamine + 3Br2 equation"),
    "Q2_ans-di":   (7,  (104.0, 218.0, 202.0, 268.0),  "Q2(d)(i) structure of N"),
    "Q2_ans-dii":  (7,  (104.0, 313.0, 446.0, 364.0),  "Q2(d)(ii) equation M + 2NaOH"),
    "Q2_ans-div":  (7,  (106.0, 520.0, 212.0, 582.0),  "Q2(d)(iv) polymer, two repeat units"),
    "Q3_ans-biii": (9,  (102.0, 58.0, 552.0, 252.6),   "Q3(b)(iii) completed table of structures A to F"),
    "Q3_ans-ci":   (9,  (130.0, 543.0, 516.0, 647.2),  "Q3(c)(i) completed H and K boxes"),
    "Q3_ans-ciii": (10, (104.0, 96.0, 531.0, 194.0),   "Q3(c)(iii) J + 2,4-DNPH equation"),
    "Q3_ans-cv":   (10, (104.0, 417.0, 210.0, 454.0),  "Q3(c)(v) product of reduction of J"),
    "Q4_ans-bi":   (13, (182.0, 245.0, 430.0, 336.0),  "Q4(b)(i) energy cycle for the enthalpy change of solution of CoCl2"),
    "Q4_ans-cii":  (14, (96.0, 258.0, 400.0, 412.5),  "Q4(c)(ii) mechanism, steps 1 to 3"),
    "Q5_ans-aii":  (15, (104.0, 225.0, 500.0, 314.0),  "Q5(a)(ii) SN2 mechanism with stereochemistry"),
}
sizes, bad = [], []
for key, (pno, box, desc) in FIGS.items():
    pg = d[pno - 1]
    pix = pg.get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    k = DPI / 72.0
    # white out the school's blue answer bullets that fall inside the region (blue pixels only, so a box border survives)
    px = im.load()
    for blk in pg.get_text("dict")["blocks"]:
        for ln in blk.get("lines", []):
            for sp in ln["spans"]:
                if sp["text"].strip() in ("•", "●") and sp["color"] in (0xff, 0x3333ff):
                    x0, y0, x1, y1 = sp["bbox"]
                    if x1 > box[0] and x0 < box[2] and y1 > box[1] and y0 < box[3]:
                        for yy in range(max(0, round((y0 - 1 - box[1]) * k)), min(im.height, round((y1 + 1 - box[1]) * k))):
                            for xx in range(max(0, round((x0 - 1 - box[0]) * k)), min(im.width, round((x1 + 1 - box[0]) * k))):
                                r, g, bl = px[xx, yy]
                                if bl > r + 40 and bl > g + 40:
                                    px[xx, yy] = (255, 255, 255)
    # no red marking note may be inside a crop
    for yy in range(0, im.height, 3):
        for xx in range(0, im.width, 3):
            r, g, bl = px[xx, yy]
            if r > 170 and g < 70 and bl < 70:
                bad.append((key, "RED pixel", xx, yy))
                break
        else:
            continue
        break
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).point(lambda v: 255 if v > 12 else 0).convert("L").getbbox()
    assert bb, key
    if not (bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2):
        bad.append((key, "edge ink", bb, im.size))
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    qn, s = key.split("_", 1)
    name = "VJC_H2_P3_%s_%s_2026.png" % (qn, s)
    o.save(os.path.join(out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))
with open(os.path.join(out, "sizes.json"), "w") as f:
    json.dump(sizes, f, indent=1)
if bad:
    raise SystemExit("PROBLEMS (box cut through something / red note inside): %r" % (bad,))
