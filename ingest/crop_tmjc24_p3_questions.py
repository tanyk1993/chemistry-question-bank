"""TMJC 2024 H2 P3 (9729/03): crop the question-side diagrams from the school's question paper (Word-exported PDF).

Boxes are PDF points, page numbers 1-based; printed "Fig." captions are typed in the builder, so boxes stop above them.
Each crop is rendered at 400 dpi, trimmed to ink, given a 12 px white border, and refused if ink touches the box edge.

usage: python3 -I ingest/crop_tmjc24_p3_questions.py <question_paper.pdf> <outdir>   (writes sizes.json)
"""
import io
import json
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
FIGS = {  # slot: (page, box, description)
    "Q2_a": (6, (100, 125, 470, 486), "Fig. 2.1 cobalt reaction scheme"),
    "Q3_a": (12, (100, 122, 570, 210), "Q3(a) hydrolysis of butylparaben"),
    "Q3_a2": (12, (78, 263, 565, 745), "Q3(a) [BP]-time graph"),
    "Q3_aiv": (14, (95, 87, 570, 193), "Q3(a)(iv) hydrolysis of butylparaben (repeated)"),
    "Q3_b": (15, (95, 118, 540, 267), "Q3(b) paracetamol synthesis"),
    "Q3_bii": (15, (100, 415, 540, 491), "Q3(b)(ii) general acyl substitution"),
    "Q3_c": (16, (100, 248, 520, 350), "Q3(c) Baeyer-Villiger of propanone"),
    "Q3_cii": (16, (100, 437, 540, 572), "Q3(c)(ii) A to D scheme"),
    "Q4_a": (20, (90, 329, 520, 576), "Fig. 4.1 electrolysis cell"),
    "Q4_a2": (22, (100, 101, 520, 378), "Fig. 4.2 product yields"),
    "Q4_c": (25, (100, 105, 520, 390), "Fig. 4.3 SOCl2 mechanism"),
    "Q4_d": (26, (100, 103, 540, 342), "Fig. 4.4 W to Z route"),
    "Q5_a": (28, (100, 118, 520, 213), "Q5(a) methyl orange"),
    "Q5_a2": (28, (100, 272, 545, 386), "Fig. 5.1 reaction I"),
    "Q5_a3": (28, (200, 461, 400, 512), "Q5(a) structure of HSO3+"),
    "Q5_a4": (29, (100, 159.5, 545, 355), "Fig. 5.2 methyl orange synthesis"),
    "Q5_b": (30, (100, 380, 540, 525), "Fig. 5.3 chlorination of L"),
    "Q5_c": (31, (100, 87, 540, 181), "Fig. 5.4 but-2-ene to Q"),
}
MASKS = {"Q4_a2": [(370, 357, 420, 378)]}  # a stray dash beside the "Voltage / V" label
DEBLUE = {"Q4_a"}  # pale-blue slivers at the edges of the raster tiles; the figure itself is black and grey


def main(pdf, out):
    doc = pymupdf.open(pdf)
    sizes, bad = [], []
    for slot, (page, box, desc) in FIGS.items():
        pix = doc[page - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        k = DPI / 72
        for x0, y0, x1, y1 in MASKS.get(slot, []):
            im.paste("white", (round((x0 - box[0]) * k), round((y0 - box[1]) * k),
                               round((x1 - box[0]) * k), round((y1 - box[1]) * k)))
        if slot in DEBLUE:
            r, _, b = im.split()
            im.paste("white", mask=ImageChops.subtract(b, r).point(lambda v: 255 if v > 12 else 0))
        ink = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 40 else 0)
        bb = ink.getbbox()
        if not (bb and bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2):
            bad.append((slot, bb, im.size))
        im = im.crop(bb)
        framed = Image.new("RGB", (im.width + 24, im.height + 24), "white")
        framed.paste(im, (12, 12))
        name = "TMJC_H2_P3_%s_2024.png" % slot
        framed.save("%s/%s" % (out, name))
        sizes.append({"path": name, "w": round(im.width * 72 / DPI), "h": round(im.height * 72 / DPI), "desc": desc})
    json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
    for s in sizes:
        print(s["path"], s["w"], s["h"])
    print("edge ink:", bad)


if __name__ == "__main__":
    main(*sys.argv[1:3])
