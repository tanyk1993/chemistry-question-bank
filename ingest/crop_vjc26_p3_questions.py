"""VJC 2026 H2 P3: crop the 6 question-side diagram assets from the Word PDF (Claude's snips; the user checks them).

The school's PDF is the question paper with the mark scheme overlaid in blue / red. None of the six question figures has
answer ink inside its region (the blue drawings sit in the answer spaces below / beside them), so every crop comes from the
ORIGINAL PDF; each vector crop is asserted to contain NO blue or red pixel, so an answer mark can never be snipped by accident.

  Q2(a)  compound L (structure + its name label)
  Q2(d)  compound M (structure + its name label)
  Q3(b)  2-methylpentanedioic acid (structure + its name label)
  Q3(c)  Fig. 3.1 four-step scheme (3-bromo-2,2-dimethylpropan-1-ol -> H -> J -> K -> compound G, with step labels)
  Q4(a)  Fig 4.1 entropy against temperature (axis labels T1, T2 are part of the picture)
  Q5(c)  Fig 5.1 electrochemical cell (a raster picture in the Word file)

NOT cropped (typed in the builder instead): Table 1.1, Table 4.1, Table 4.2, the Q5(b) data table; the empty answer boxes of
3(b)(iii) (structures A to F) and 3(c)(i) (structures H and K) are typed as tables with blank cells (the blue structures in
them are the school's ANSWER). Captions ("Fig. 3.1", "Fig 4.1", "Fig 5.1") are typed in the question, not in the snips. A
structure's own name label IS in the snip.

Each region is in PDF points (page number 1-based). Each crop is rendered at 400 dpi, trimmed to its ink and given a 12 px
white border. A crop whose ink touches the region edge is refused (the box cut through something).

usage (from the repo root): python3 -m ingest.crop_vjc26_p3_questions <word.pdf> <outdir>
Writes the PNGs plus sizes.json (printed widths, for gen_image_sizes).
"""
import io
import json
import os
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
d = pymupdf.open(src)

# file stem -> (page number, (x0, y0, x1, y1) in pt, description)
FIGS = {
    "Q2_a":   (6,  (250.0, 82.0, 390.0, 168.0),  "Q2(a) compound L"),
    "Q2_d":   (7,  (260.0, 82.0, 380.0, 162.0),  "Q2(d) compound M"),
    "Q3_b":   (8,  (170.0, 392.0, 440.0, 470.0), "Q3(b) 2-methylpentanedioic acid"),
    "Q3_c":   (9,  (100.0, 322.0, 545.0, 494.0), "Q3(c) Fig. 3.1 four-step synthesis scheme"),
    "Q4_a":   (11, (160.0, 130.0, 450.0, 347.0), "Q4(a) Fig 4.1 entropy against temperature"),
    "Q5_c":   (18, (138.0, 82.0, 492.0, 202.0),  "Q5(c) Fig 5.1 electrochemical cell"),
}


# Fig 5.1 is a raster picture in the Word file (its own colours are part of the picture, and no answer is drawn on it), so the
# blue / red test would only measure the picture; every other figure is vector art and is tested.
RASTER = {"Q5_c"}


def has_answer_ink(im):
    """True if any pixel is clearly blue (0000FF family) or red (FF0000 family): the school's answer / note colours."""
    px = im.load()
    w, h = im.size
    step = 2
    for y in range(0, h, step):
        for x in range(0, w, step):
            r, g, b = px[x, y]
            if b > 150 and r < 90 and g < 90:
                return True
            if r > 170 and g < 70 and b < 70:
                return True
    return False


sizes = []
for key, (pno, box, desc) in FIGS.items():
    pix = d[pno - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    # threshold: a near-white row (253-254) is not ink
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L").point(lambda v: 255 if v > 12 else 0).getbbox()
    assert bb, key
    assert bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2, (key, bb, im.size)
    im = im.crop(bb)
    assert key in RASTER or not has_answer_ink(im), "%s carries blue/red answer ink" % key
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "VJC_H2_P3_%s_2026.png" % key
    o.save(os.path.join(out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))
with open(os.path.join(out, "sizes.json"), "w") as f:
    json.dump(sizes, f, indent=1)
