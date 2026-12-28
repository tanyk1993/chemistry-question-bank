"""SAJC 2024 H2 P3 (9729/03): crop the question-side diagrams from the school's Word-exported PDF.

The PDF is the ANSWER copy (there is no separate question paper); no answer is drawn on any question figure.

Boxes are PDF points, page numbers 1-based; printed captions are typed in the builder, so every box stops above them
(the "cis isomer" / "trans isomer" labels of the 3(b)(v) template are part of the figure).
Each crop is rendered at 400 dpi, trimmed to ink, given a 12 px white border, and refused if ink touches the box edge.

usage: python3 -m ingest.crop_sajc24_p3_questions <word.pdf> <outdir>   (writes sizes.json)
"""
import io
import json
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
FIGS = {
    "Q2_aiv": (5, (132, 204, 520, 276)),
    "Q2_c": (7, (130, 138, 500, 368)),
    "Q3_a": (9, (160, 168, 475, 325)),
    "Q3_bv": (11, (284, 281, 354.3, 315)),
    "Q3_bv2": (11, (128, 332, 511, 475)),
    "Q4_a": (14, (130, 128, 515, 242)),
    "Q4_b": (16, (265, 106, 345, 224)),
    "Q4_bi": (16, (258, 300, 380, 362)),
    "Q5_ai": (18, (276, 216, 376, 290)),
    "Q5_biii": (20, (175, 426, 480, 488)),
    "Q5_c": (21, (108, 128, 515, 360)),
    "Q5_c2": (22, (150, 228, 475, 306)),
    "Q6_aiii": (23, (270, 424, 385, 484)),
    "Q6_b": (24, (100, 318, 545, 440)),
    "Q6_c": (26, (102, 75, 519, 176.8)),
}


def main(pdf, out):
    doc = pymupdf.open(pdf)
    sizes, bad = [], []
    for slot, (page, box) in FIGS.items():
        pix = doc[page - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        ink = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 40 else 0)
        bb = ink.getbbox()
        if not (bb and bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2):
            bad.append((slot, bb, im.size))
        im = im.crop(bb)
        framed = Image.new("RGB", (im.width + 24, im.height + 24), "white")
        framed.paste(im, (12, 12))
        name = "SAJC_H2_P3_%s_2024.png" % slot
        framed.save("%s/%s" % (out, name))
        sizes.append({"path": name, "w": round(im.width * 72 / DPI), "h": round(im.height * 72 / DPI)})
    json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
    for s in sizes:
        print(s)
    print("edge ink:", bad)


if __name__ == "__main__":
    main(*sys.argv[1:3])
