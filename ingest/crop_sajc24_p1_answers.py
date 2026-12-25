"""SAJC 2024 H2 P1: the two drawn answers, cropped from the school's answer PDF. Claude's snips.

Q18 warfarin with the chiral carbon starred; Q19 the hand-drawn partial hydrogenation.
usage: python3 -m ingest.crop_sajc24_p1_answers <answers.pdf> <outdir>   (writes sizes.json)
"""
import io
import json
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
FIGS = {18: (13, (104, 126, 320, 230)), 19: (14, (104, 183, 440, 329))}

doc = pymupdf.open(sys.argv[1])
sizes = []
for q, (page, box) in FIGS.items():
    pix = doc[page].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    diff = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L")
    bb = diff.point(lambda v: 255 if v > 40 else 0).getbbox()
    assert bb and bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2, (q, bb, im.size)
    im = im.crop(bb)
    out = Image.new("RGB", (im.width + 24, im.height + 24), "white")
    out.paste(im, (12, 12))
    name = "SAJC_H2_P1_Q%d_ans-1_2024.png" % q
    out.save("%s/%s" % (sys.argv[2], name))
    sizes.append({"path": name, "w": round(im.width * 72 / DPI), "h": round(im.height * 72 / DPI)})
json.dump(sizes, open("%s/sizes.json" % sys.argv[2], "w"), indent=1)
print(sizes)
