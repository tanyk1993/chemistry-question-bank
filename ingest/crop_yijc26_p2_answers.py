"""YIJC 2026 H2 P2: crop the 13 answer-side drawings from the school's Word-exported solutions PDF (Claude's snips, at the
user's request; the user checks them and uploads them to Supabase).

The solutions PDF is the question paper with the answers typed/drawn into bordered answer boxes (answers blue, red mark ticks
and marking notes, black/blue drawings). Every drawn answer is cropped INSIDE its box (the box border is never in the crop),
the red mark ticks "[1]" / "[✓]" that sit inside a region are whited out (a mask over each red text span of the tick), and the
result is trimmed to its ink. Typed answers, the blue mark lines and the red marking notes are typed in the builder.

  Q2 ai   cell diagram (high-resistance voltmeter, salt bridge, O2 and Co3+/Co2+ half-cells)
  Q2 bii  the Y (trans) and Z (cis) boxes, whole two-cell box with its labels
  Q3 bii  skeletal structures of B and C (labels kept, box lines removed)
  Q3 biii DNPH equations (aldehyde R-CHO, and B itself, with the school's "OR")
  Q3 biv  displayed structure of D
  Q4 a    nitration mechanism, steps 1 and 2 (the mechanism name, equation and red notes are typed)
  Q4 bi   sp2 hybrid orbitals around N
  Q4 bii  completed Figure 4.2 (p orbitals with their electrons)
  Q4 ci   step 1 mechanism
  Q4 cii  step 4 mechanism
  Q4 ciii structure of F (pyridinium)
  Q4 civ  structure of H
  Q5 aiii completed energy profile (Figure 5.1)
  Q5 diii Boltzmann distribution diagram with its legend

usage (from the repo root): python3 -m ingest.crop_yijc26_p2_answers <solutions.pdf> <outdir>
Writes the PNGs plus sizes.json (printed widths, for gen_image_sizes). A crop whose ink touches the region edge is refused.
"""
import io
import json
import os
import sys

import pymupdf
from PIL import Image, ImageChops, ImageDraw

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]
os.makedirs(out, exist_ok=True)

# file stem -> (page index 0-based, (x0, y0, x1, y1) in pt, [extra mask rects in pt], description)
FIGS = {
    "Q2_ans-ai":   (5,  (118.0, 189.7, 542.0, 418.0), [], "Q2(a)(i) cell diagram"),
    "Q2_ans-bii":  (6,  (46.0, 318.5, 543.0, 478.0), [], "Q2(b)(ii) trans Y and cis Z"),
    "Q3_ans-bii":  (7,  (114.0, 708.0, 553.0, 777.0), [(333.0, 706.0, 334.4, 779.0)], "Q3(b)(ii) skeletal structures of B and C"),
    "Q3_ans-biii": (8,  (100.0, 123.0, 556.0, 299.0), [], "Q3(b)(iii) equations with 2,4-DNPH"),
    "Q3_ans-biv":  (8,  (100.0, 378.0, 556.0, 474.0), [], "Q3(b)(iv) displayed structure of D"),
    "Q4_ans-a":    (9,  (80.0, 235.5, 545.0, 392.3), [], "Q4(a) nitration mechanism steps 1 and 2"),
    "Q4_ans-bi":   (10, (95.0, 110.0, 556.0, 212.0), [], "Q4(b)(i) sp2 hybrid orbitals on N"),
    "Q4_ans-bii":  (10, (255.0, 290.0, 420.0, 393.0), [], "Q4(b)(ii) completed Figure 4.2"),
    "Q4_ans-ci":   (12, (70.0, 105.0, 556.0, 222.0), [], "Q4(c)(i) step 1 mechanism"),
    "Q4_ans-cii":  (12, (70.0, 321.0, 556.0, 453.0), [], "Q4(c)(ii) step 4 mechanism"),
    "Q4_ans-ciii": (12, (70.0, 503.0, 556.0, 604.0), [], "Q4(c)(iii) structure of F"),
    "Q4_ans-civ":  (13, (40.0, 329.0, 556.0, 454.7), [], "Q4(c)(iv) structure of H"),
    "Q5_ans-aiii": (17, (105.0, 250.0, 480.0, 470.0), [], "Q5(a)(iii) completed energy profile"),
    "Q5_ans-diii": (20, (104.0, 451.0, 556.0, 645.0), [], "Q5(d)(iii) Boltzmann distribution"),
}
TICKS = {"[1]", "[", "1]", "]", "✓", "√", "", "[✓]", "[√]"}


def is_red(c):
    r, g, b = (c >> 16) & 255, (c >> 8) & 255, c & 255
    return r > 200 and g < 60 and b < 60


sizes = []
for key, (pno, box, masks, desc) in FIGS.items():
    pg = d[pno]
    clip = pymupdf.Rect(*box)
    pix = pg.get_pixmap(clip=clip, dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    dr = ImageDraw.Draw(im)
    s = DPI / 72.0
    rects = list(masks)
    for b in pg.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            for sp in ln["spans"]:
                if is_red(sp["color"]) and sp["text"].strip() in TICKS and pymupdf.Rect(sp["bbox"]).intersects(clip):
                    x0, y0, x1, y1 = sp["bbox"]
                    rects.append((x0 - 1, y0 - 1, x1 + 1, y1 + 1))
    for (x0, y0, x1, y1) in rects:
        dr.rectangle([(x0 - clip.x0) * s, (y0 - clip.y0) * s, (x1 - clip.x0) * s, (y1 - clip.y0) * s], fill=(255, 255, 255))
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    assert bb, key
    assert bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2, (key, bb, im.size)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "YIJC_H2_P2_%s_2026.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h), "masked", len(rects))
with open("%s/sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
