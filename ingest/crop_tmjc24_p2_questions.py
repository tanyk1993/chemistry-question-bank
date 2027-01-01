"""TMJC 2024 H2 P2 (9729/02): crop the question-side diagrams from the school's Word-exported PDF (the ANSWER copy).

Boxes are PDF points, page numbers 1-based; printed "Fig." captions are typed in the builder, so boxes stop above them.
Each crop is rendered at 400 dpi, trimmed to ink, given a 12 px border, and refused if ink touches the box edge.
Q3(c): the school's green answer (compound J, step descriptions) is whited out. Q5(c)(i), Q5(d): the school's
picture label "stryene" is whited out and retyped "styrene".

usage: python3 -I ingest/crop_tmjc24_p2_questions.py <word.pdf> <outdir>   (writes sizes.json)
"""
import io
import json
import sys

import pymupdf
from PIL import Image, ImageChops, ImageDraw, ImageFont

DPI = 400
S = DPI / 72
FIGS = {  # slot: (page, box)
    "Q1_a": (2, (112, 145.5, 484, 356)),
    "Q1_d": (4, (280, 310, 372, 416)),
    "Q3_a": (10, (150, 106, 460, 175)),
    "Q3_b": (11, (255, 86, 340, 150)),
    "Q3_c": (12, (66, 108, 530, 232)),
    "Q3_dii": (13, (230, 222, 420, 312)),
    "Q5_b": (21, (205, 118, 390, 207)),
    "Q5_c": (23, (150, 106, 445, 158)),
    "Q5_ci": (23, (112, 415, 300, 482)),
    "Q5_d": (24, (60, 390, 556, 672)),
}
GREEN = {"Q3_c"}
RETYPE = {"Q5_ci": (118, 459, 172, 477), "Q5_d": (166, 445, 220, 461)}  # school's "stryene" label, page points
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def main(pdf, out):
    doc = pymupdf.open(pdf)
    sizes, bad = [], []
    for slot, (page, box) in FIGS.items():
        pix = doc[page - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        if slot in GREEN:
            px = im.load()
            for y in range(im.height):
                for x in range(im.width):
                    r, g, b = px[x, y]
                    if g > r + 12 and g > b + 12:
                        px[x, y] = (255, 255, 255)
        if slot in RETYPE:
            x0, y0, x1, y1 = RETYPE[slot]
            area = tuple(round(v * S) for v in (x0 - box[0], y0 - box[1], x1 - box[0], y1 - box[1]))
            old = ImageChops.invert(im.crop(area).convert("L")).point(lambda v: 255 if v > 60 else 0).getbbox()
            ox0, oy0, ox1, oy1 = (area[0] + old[0], area[1] + old[1], area[0] + old[2], area[1] + old[3])
            d = ImageDraw.Draw(im)
            d.rectangle((ox0 - 3, oy0 - 3, ox1 + 3, oy1 + 3), fill="white")
            size = 10
            while ImageFont.truetype(FONT, size + 1).getlength("styrene") <= ox1 - ox0:
                size += 1
            f = ImageFont.truetype(FONT, size)
            bb = f.getbbox("styrene")
            d.text(((ox0 + ox1 - (bb[2] - bb[0])) / 2 - bb[0], oy1 - bb[3]), "styrene", font=f, fill="black")
        ink = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 40 else 0)
        bb = ink.getbbox()
        if not (bb and bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2):
            bad.append((slot, bb, im.size))
        im = im.crop(bb)
        framed = Image.new("RGB", (im.width + 24, im.height + 24), "white")
        framed.paste(im, (12, 12))
        name = "TMJC_H2_P2_%s_2024.png" % slot
        framed.save("%s/%s" % (out, name))
        sizes.append({"path": name, "w": round(im.width * 72 / DPI), "h": round(im.height * 72 / DPI)})
    json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
    for s in sizes:
        print(s["path"], s["w"], s["h"])
    print("edge ink:", bad)


if __name__ == "__main__":
    main(*sys.argv[1:3])
