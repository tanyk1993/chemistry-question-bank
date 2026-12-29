"""TJC 2024 H2 P1 (9729/01): crop the question-side diagrams from the Word PDF.

Boxes are PDF points (page numbers 1-based). Option letters and typed captions
are excluded. Each crop is rendered at 400 dpi, trimmed to ink, given a 12 px
white border, and refused if its ink touches the box edge.

usage: python3 -m ingest.crop_tjc24_p1_figures <word.pdf> <outdir>
"""
import io
import os
import sys

import pymupdf
from PIL import Image, ImageChops
from scipy import ndimage
import numpy as np

DPI = 400
BOXES = {
    "Q4_stem1": (3, (143, 384, 480, 516)),
    "Q6_optD": (4, (131, 540, 285, 592)),
    "Q8_A": (6, (103, 130, 206, 262)),
    "Q8_B": (6, (207, 130, 312, 262)),
    "Q8_C": (6, (313, 130, 414, 262)),
    "Q8_D": (6, (418, 130, 525, 262)),
    "Q10_stem1": (7, (125, 414, 520, 636)),
    "Q14_stem1": (10, (195, 115, 405, 248)),
    "Q16_stem1": (11, (140, 645, 485, 760)),
    "Q17_stem1": (12, (222, 618, 405, 730)),
    "Q18_stem1": (13, (270, 528, 355, 618)),
    "Q19_stem1": (14, (240, 430, 380, 482)),
    "Q19_A": (14, (130, 540, 250, 593)),
    "Q19_B": (14, (335, 540, 455, 593)),
    "Q19_C": (14, (130, 599, 250, 655)),
    "Q19_D": (14, (335, 599, 455, 655)),
    "Q20_stem1": (15, (135, 108, 495, 284)),
    "Q22_A": (16, (135, 297, 292, 460)),
    "Q22_B": (16, (345, 297, 502, 460)),
    "Q22_C": (16, (135, 478, 292, 640)),
    "Q22_D": (16, (345, 478, 502, 640)),
    "Q23_stem1": (17, (135, 137, 495, 184)),
    "Q24_A": (17, (132, 613, 492, 664)),
    "Q24_B": (17, (132, 673, 492, 723)),
    "Q24_C": (18, (132, 74, 492, 126)),
    "Q24_D": (18, (132, 133, 492, 184)),
    "Q25_A": (18, (130, 327, 300, 386)),
    "Q25_B": (18, (130, 396, 300, 460)),
    "Q25_C": (18, (130, 464, 300, 529)),
    "Q25_D": (18, (130, 536, 300, 601)),
    "Q26_stem1": (19, (262, 184, 360, 242)),
    "Q30_stem1": (21, (222, 94, 400, 236)),
}

if __name__ == "__main__":
    d = pymupdf.open(sys.argv[1])
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    bad = []
    for slot, (page, box) in BOXES.items():
        pix = d[page - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        if slot.startswith("Q25_"):  # faint grey strips baked into the school's rasters
            im = Image.composite(Image.new("RGB", im.size, (255, 255, 255)), im,
                                 im.convert("L").point(lambda v: 255 if v > 232 else 0))
        if slot.startswith("Q25_"):  # stray specks beside the H labels in the same rasters
            arr = np.array(im)
            lab, n = ndimage.label(np.array(im.convert("L")) < 235, structure=np.ones((3, 3)))
            sizes = np.bincount(lab.ravel())
            arr[(lab > 0) & (sizes[lab] < 20)] = 255
            im = Image.fromarray(arr)
        ink = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255)))
        bb = ink.convert("L").point(lambda v: 255 if v > 12 else 0).getbbox()
        assert bb, slot
        sides = [s for s, hit in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2, bb[3] >= im.height - 2)) if hit]
        if sides:
            bad.append((slot, "".join(sides)))
        im = im.crop(bb)
        o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
        o.paste(im, (12, 12))
        name = "TJC_H2_P1_%s_2024.png" % slot
        o.save("%s/%s" % (out, name))
        print(name, o.size, "printed approx %d x %d pt" % (
            round(im.width * 72 / DPI), round(im.height * 72 / DPI)))
    print("edge:", bad)
    if bad and not os.environ.get("TJC_DEBUG"):
        sys.exit("ink touches the box edge: %r" % bad)
