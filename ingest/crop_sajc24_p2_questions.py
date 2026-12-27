"""SAJC 2024 H2 P2 (9729/02): crop the question-side diagrams from the school's Word-exported PDF.

The PDF is the ANSWER copy (there is no separate question paper). Only Fig. 5.3 has an answer drawn on a question figure:
the red 1000 K curve, two red ink fills, which are removed from the page content before rendering.

Boxes are PDF points, page numbers 1-based; printed captions are typed in the builder, so every box stops above them.
Each crop is rendered at 400 dpi, trimmed to ink, given a 12 px white border, and refused if ink touches the box edge.

usage: python3 -m ingest.crop_sajc24_p2_questions <word.pdf> <outdir>   (writes sizes.json)
"""
import io
import json
import re
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
FIGS = {
    "Q1_c": (3, (235, 344, 385, 414)),
    "Q3_intro": (7, (180, 106, 440, 222)),
    "Q3_a": (7, (99, 266, 548, 486)),
    "Q3_aii": (8, (126, 72.6, 290, 175)),
    "Q3_b": (9, (190, 195, 450, 314)),
    "Q5_c": (15, (160, 73.5, 470, 236)),
    "Q5_c2": (15, (200, 319, 420, 446)),
    "Q5_dii": (17, (170, 334, 450, 500)),
}


def strip_red(doc, page):
    """Delete the red (.906 .0706 .141) filled ink paths from one page."""
    pg = doc[page - 1]
    pg.clean_contents()
    xref = pg.get_contents()[0]
    s = doc.xref_stream(xref).decode("latin1")
    start = s.index(".906 .0706 .141 rg")
    # two consecutive fills share the one colour operator: turn both "fill" operators into "no paint"
    tail, n = re.subn(r"\bf(?=\s+EMC\b)", "n", s[start:], count=2)
    assert n == 2, n
    s = s[:start] + tail
    doc.update_stream(xref, s.encode("latin1"))


def main(pdf, out):
    doc = pymupdf.open(pdf)
    strip_red(doc, 17)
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
        name = "SAJC_H2_P2_%s_2024.png" % slot
        framed.save("%s/%s" % (out, name))
        sizes.append({"path": name, "w": round(im.width * 72 / DPI), "h": round(im.height * 72 / DPI)})
    json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
    for s in sizes:
        print(s)
    print("edge ink:", bad)


if __name__ == "__main__":
    main(*sys.argv[1:3])
