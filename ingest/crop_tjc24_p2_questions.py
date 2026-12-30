"""TJC 2024 H2 P2 (9729/02): crop the question-side diagrams from the school's Word-exported PDF.

The PDF is the ANSWER copy (there is no separate question paper). Q4(a)(v)'s blank axes have the school's blue
orbitals drawn over them: the blue strokes are removed from that page before rendering.

Boxes are PDF points, page numbers 1-based; printed captions are typed in the builder, so every box stops above them.
Each crop is rendered at 400 dpi, trimmed to ink, given a 12 px white border, and refused if ink touches the box edge.

usage: python3 -I ingest/crop_tjc24_p2_questions.py <word.pdf> <outdir>   (writes sizes.json)
"""
import io
import json
import re
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
FIGS = {
    "Q2_c": (7, (130, 450, 525, 612)),
    "Q3_b": (9, (180, 558, 485, 618)),
    "Q3_d": (11, (96, 247, 549, 356)),
    "Q3_d2": (11, (96, 392, 540, 692)),
    "Q4_a": (13, (135, 130, 515, 298)),
    "Q4_av": (14, (130, 182, 530, 364)),
    "Q4_b": (15, (240, 62, 420, 166)),
    "Q4_b2": (15, (80, 418, 535, 635)),
    "Q4_c": (16, (170, 395, 525, 522)),
    "Q5_intro": (18, (72, 88, 535, 353)),
    "Q5_aii": (18, (133, 424, 199, 480)),
    "Q5_av": (19, (156, 523, 190, 570)),
}
DESC = {
    "Q2_c": "Q2(c) Fig. 2.1 two electrolysis cells", "Q3_b": "Q3(b) hydrogenation of cyclopentadiene",
    "Q3_d": "Q3(d) 1,2- and 1,4-addition", "Q3_d2": "Q3(d) Fig. 3.1 synthesis of Q", "Q4_a": "Q4(a) Fig. 4.1 iron scheme",
    "Q4_av": "Q4(a)(v) blank axes", "Q4_b": "Q4(b) salicylate", "Q4_b2": "Q4(b) Fig. 4.2 absorbance",
    "Q4_c": "Q4(c) salicylic acid and T", "Q5_intro": "Q5 reaction scheme", "Q5_aii": "Q5(a)(ii) acyl chloride (inline)",
    "Q5_av": "Q5(a)(v) KOtBu (inline)",
}


def strip_blue(doc, page):
    """Turn every stroke painted in pure blue into 'no paint' on one page."""
    pg = doc[page - 1]
    pg.clean_contents()
    xref = pg.get_contents()[0]
    out, blue, n = [], False, 0
    for line in doc.xref_stream(xref).decode("latin1").split("\n"):
        toks = line.split(" ")
        for k, t in enumerate(toks):
            if t == "RG":
                blue = toks[k - 3:k] == ["0", "0", "1"]
            elif t in ("G", "K", "SCN", "SC"):
                blue = False
            elif t in ("S", "s") and blue:
                toks[k] = "n"
                n += 1
        out.append(" ".join(toks))
    assert n, "no blue strokes found"
    doc.update_stream(xref, "\n".join(out).encode("latin1"))
    left = [d for d in doc[page - 1].get_drawings() if d.get("color") == (0.0, 0.0, 1.0)]
    assert not left, left


def main(pdf, out):
    doc = pymupdf.open(pdf)
    strip_blue(doc, 14)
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
        name = "TJC_H2_P2_%s_2024.png" % slot
        framed.save("%s/%s" % (out, name))
        sizes.append({"path": name, "w": round(im.width * 72 / DPI), "h": round(im.height * 72 / DPI), "desc": DESC[slot]})
    json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
    for s in sizes:
        print(s["path"], s["w"], s["h"])
    print("edge ink:", bad)


if __name__ == "__main__":
    main(*sys.argv[1:3])
