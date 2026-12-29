"""TJC 2024 H2 P1 (9729/01): crop the answer-side diagrams from the Word PDF.

Same rules as crop_tjc24_p1_figures (400 dpi, trimmed to ink, 12 px border,
refused if ink touches the box edge).  Q23's second header structure is printed
blue by the school; it is turned black to match the other three.

usage: python3 -m ingest.crop_tjc24_p1_answers <word.pdf> <outdir>
"""
import io
import os
import sys

import pymupdf
from PIL import Image, ImageChops, ImageDraw

DPI = 400
BOXES = {
    "Q6_ans-1": (5, (176, 106, 254, 136)),
    "Q6_ans-2": (5, (371, 154, 428, 198)),
    "Q6_ans-3": (5, (104, 240, 270, 298)),
    "Q14_ans-1": (10, (226, 507, 334, 609)),
    "Q16_ans-1": (12, (108, 248, 360, 340)),
    "Q16_ans-2": (12, (108, 379, 360, 545)),
    "Q17_ans-1": (13, (104, 214, 280, 330)),
    "Q18_ans-1": (14, (105, 112, 490, 289)),
    "Q19_ans-1": (14, (105, 674, 520, 766)),
    "Q23_ans-1": (17, (190, 381, 264, 433)),
    "Q23_ans-2": (17, (270, 381, 344, 433)),
    "Q23_ans-3": (17, (350, 381, 424, 433)),
    "Q23_ans-4": (17, (430, 381, 504, 433)),
    "Q25_ans-1": (18, (106, 682, 155, 726)),
    "Q25_ans-2": (19, (106, 66, 134, 112)),
}

if __name__ == "__main__":
    d = pymupdf.open(sys.argv[1])
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    bad = []
    for slot, (page, box) in BOXES.items():
        pix = d[page - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        if slot == "Q23_ans-2":  # blue line art -> black (red channel keeps the edges smooth)
            im = im.getchannel("R").convert("RGB")
        white = Image.new("RGB", im.size, (255, 255, 255))
        bb = ImageChops.difference(im, white).convert("L").point(lambda v: 255 if v > 12 else 0).getbbox()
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
