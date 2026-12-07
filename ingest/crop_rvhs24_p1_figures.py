"""RVHS 2024 H2 P1 (9729/01): crop the question-side diagrams from the Word PDF.

The user asked Claude to snip this paper's diagrams (a one-off exception to "the
user snips every image"). Boxes are in PDF points, read off the vector/text
extents of each page (option letters at x < 120 are excluded). Each crop is
rendered at 400 dpi, trimmed to its ink and given a 12 px white border; a crop
whose ink touches the clip edge is refused (the box cut through something).

  Q17 (p.8)   the three graphs with their headings 1/2/3 and axis captions: ONE image
  Q20 (p.9)   the hydrocarbon + Br. -> R. + HBr scheme
  Q21 (p.10)  lycopene
  Q22 (p.10)  the indane-1,3-dione with C1, C2, C3 labelled
  Q24 (p.11)  four skeletal structures A-D (letters excluded)
  Q25 (p.11)  four reaction schemes A-D (letters excluded)
  Q26 (p.12)  mezlocillin with its caption
  Q27 (p.13)  the pinacol mechanism (stem1), diol Z (stem2), four products A-D

NOT snipped (typed): Q2 B-D expressions, Q3 stem and option fractions, Q6 option
fractions, Q18 options, every table.

usage: python3 -m ingest.crop_rvhs24_p1_figures <word.pdf> <outdir>
"""
import io
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]

# file slot: (page index, (x0, y0, x1, y1) in pt)
BOXES = {
    "Q17_stem1": (7, (106, 114, 530, 309)),
    "Q20_stem1": (8, (110, 381, 560, 495)),
    "Q21_stem1": (9, (100, 93, 565, 151)),
    "Q22_stem1": (9, (100, 260, 565, 393)),
    "Q24_A": (10, (122, 126, 560, 178)),
    "Q24_B": (10, (122, 178, 560, 236)),
    "Q24_C": (10, (122, 236, 560, 301)),
    "Q24_D": (10, (122, 301, 560, 400)),
    "Q25_A": (10, (122, 474, 560, 517)),
    "Q25_B": (10, (122, 517, 560, 562)),
    "Q25_C": (10, (122, 562, 560, 607)),
    "Q25_D": (10, (122, 607, 560, 662)),
    "Q26_stem1": (11, (110, 112, 560, 346)),
    "Q27_stem1": (12, (110, 108, 565, 232)),
    "Q27_stem2": (12, (110, 266, 565, 366)),
    "Q27_A": (12, (122, 368, 328, 469)),
    "Q27_B": (12, (345, 368, 565, 469)),
    "Q27_C": (12, (122, 470, 328, 580)),
    "Q27_D": (12, (345, 470, 565, 580)),
}

if __name__ == "__main__":
    for slot, (pno, box) in BOXES.items():
        pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
        assert bb, slot
        assert bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2, (
            slot, bb, im.size)
        im = im.crop(bb)
        o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
        o.paste(im, (12, 12))
        name = "%s/RVHS_H2_P1_%s_2024.png" % (out, slot)
        o.save(name)
        print(name.split("/")[-1], o.size, "printed approx %d x %d pt" % (
            round(im.width * 72 / DPI), round(im.height * 72 / DPI)))
