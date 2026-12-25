"""SAJC 2024 H2 P1 (9729/01): crop the question-side diagrams from the Word PDF.

Boxes are PDF points (page numbers 1-based). Option letters are excluded. Each
crop is rendered at 400 dpi, trimmed to ink, given a 12 px white border, and
refused if its ink touches the box edge.

usage: python3 -m ingest.crop_sajc24_p1_figures <word.pdf> <outdir>
"""
import io
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
BOXES = {
    "Q3_stem1": (3, (150, 95, 480, 330)),
    "Q8_stem1": (5, (140, 325, 500, 475)),
    "Q9_stem1": (6, (130, 150, 500, 337)),
    "Q14_A": (8, (120, 353, 318, 504)),
    "Q14_B": (8, (343, 353, 560, 504)),
    "Q14_C": (8, (120, 508, 318, 662)),
    "Q14_D": (8, (343, 508, 560, 662)),
    "Q15_stem1": (9, (230, 112, 420, 195)),
    "Q15_stem2": (9, (130, 251, 520, 350)),
    "Q18_stem1": (11, (220, 112, 430, 242)),
    "Q18_stem2": (11, (118, 346, 300, 452)),
    "Q19_stem1": (12, (140, 133, 500, 230)),
    "Q21_stem1": (13, (230, 100, 420, 172)),
    "Q22_A": (13, (122, 410, 220, 476)),
    "Q22_B": (13, (122, 478, 220, 541)),
    "Q22_C": (13, (122, 543, 220, 606)),
    "Q22_D": (13, (122, 608, 220, 675)),
    "Q24_stem1": (14, (180, 290, 480, 405)),
    "Q25_stem1": (15, (200, 95, 470, 236)),
    "Q26_stem1": (15, (100, 558, 545, 606)),
    "Q28_stem1": (16, (200, 276, 440, 373)),
    "Q28_A": (16, (122, 431, 260, 481)),
    "Q28_B": (16, (122, 481, 260, 530)),
    "Q28_C": (16, (122, 530, 260, 598)),
    "Q28_D": (16, (122, 599, 260, 688)),
}

if __name__ == "__main__":
    d = pymupdf.open(sys.argv[1])
    out = sys.argv[2]
    bad = []
    for slot, (page, box) in BOXES.items():
        pix = d[page - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        ink = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255)))
        bb = ink.convert("L").point(lambda v: 255 if v > 12 else 0).getbbox()
        assert bb, slot
        if not (bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2):
            bad.append((slot, bb, im.size))
        im = im.crop(bb)
        o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
        o.paste(im, (12, 12))
        name = "SAJC_H2_P1_%s_2024.png" % slot
        o.save("%s/%s" % (out, name))
        print(name, o.size, "printed approx %d x %d pt" % (
            round(im.width * 72 / DPI), round(im.height * 72 / DPI)))
    assert not bad, "ink touches the box edge: %r" % bad
