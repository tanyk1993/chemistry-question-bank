"""TJC 2024 H2 P3 (9729/03): crop the answer-side figures from the school's Word-exported PDF (the answer copy).

The school's red mark notes and ticks ([1], checkmarks) are removed from each figure. Fig. 3.1 carries the answers to two
parts, so it is cut twice: Q3_ans-ei keeps the red construction lines and half-lives (blue curve removed), Q3_ans-eiv
keeps the blue half-concentration curve (red and blue labels removed).

Boxes are PDF points, page numbers 1-based. Each crop is rendered at 400 dpi, trimmed to ink, given a 12 px white border,
and reported if ink touches the box edge.

usage: python3 -I ingest/crop_tjc24_p3_answers.py <word.pdf> <outdir>   (writes sizes.json)
"""
import io
import json
import re
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
RED, BLUE = 0xFF0000, 0x0000FF
MARKS = dict(text=(RED,), paint=())          # default: only the red mark notes go
DRAWING = dict(text=(RED, BLUE), paint=())   # structure only: the "B is" sentences beside it go too
FIGS = {   # slot: (page, box, what to remove, masks, description)
    "Q1_ans-bi": (3, (136, 266, 232, 305), DRAWING, [], "Q1(b)(i) dot-and-cross of C2 2-"),
    "Q1_ans-di": (4, (108, 438, 558, 672), MARKS, [], "Q1(d)(i) mechanism"),
    "Q1_ans-ei": (5, (105, 208, 552, 264), MARKS, [], "Q1(e)(i) equation"),
    "Q2_ans-cii": (7, (160, 525, 460, 701.5), MARKS, [], "Q2(c)(ii) graph with H2O curve"),
    "Q2_ans-dii": (8, (130, 332, 520, 415), MARKS, [], "Q2(d)(ii) energy cycle"),
    "Q3_ans-bii": (9, (130, 472, 392, 567), MARKS, [], "Q3(b)(ii) enantiomers"),
    "Q3_ans-ci": (10, (135, 228, 400, 270), MARKS, [], "Q3(c)(i) radicals"),
    "Q3_ans-ei": (11, (75, 355, 566, 626), dict(text=(), paint=("0 0 1",)), [(295, 621.8, 355, 640)],
                  "Q3(e)(i) Fig. 3.1 with half-lives"),
    "Q3_ans-eiv": (11, (75, 355, 566, 611), dict(text=(RED, BLUE), paint=("1 0 0",)), [],
                   "Q3(e)(iv) Fig. 3.1 with new curve"),
    "Q3_ans-ev": (12, (130, 532, 500, 695), MARKS, [], "Q3(e)(v) Boltzmann distribution"),
    "Q4_ans-bi": (15, (130, 143, 551, 352), MARKS, [], "Q4(b)(i) mechanism"),
    "Q4_ans-ci": (16, (134, 458, 205, 522), MARKS, [], "Q4(c)(i) Y"),
    "Q4_ans-cii": (16, (134, 684, 198, 720), MARKS, [], "Q4(c)(ii) X"),
    "Q4_ans-cv": (17, (134, 535, 280, 610), MARKS, [], "Q4(c)(v) V"),
    "Q4_ans-dA": (19, (133, 63.3, 170, 106), MARKS, [], "Q4(d) A"),
    "Q4_ans-dB": (19, (230, 63.3, 286, 124), DRAWING, [], "Q4(d) B"),
    "Q4_ans-dC": (19, (343, 63.3, 455, 110), DRAWING, [], "Q4(d) C"),
    "Q5_ans-aii": (20, (105, 422, 545, 584), MARKS, [], "Q5(a)(ii) electrochemical cell"),
    "Q5_ans-bi": (22, (130, 66, 550, 197), MARKS, [], "Q5(b)(i) mechanism"),
    "Q5_ans-cX": (23, (133, 205, 282, 295), MARKS, [], "Q5(c) X"),
    "Q5_ans-cY": (23, (325, 190, 512, 312), MARKS, [], "Q5(c) Y"),
    "Q5_ans-cZ": (23, (133, 336, 265, 448), MARKS, [], "Q5(c) Z"),
}
# the sideways "DO NOT WRITE IN THIS MARGIN": only its own extent is masked, so a wide axis label survives
MARGIN = (551, 355, 596, 475)


def remove(doc, page, text, paint):
    pg = doc[page - 1]
    for block in pg.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            for span in line["spans"]:
                if span["color"] in text and span["text"].strip():
                    r = pymupdf.Rect(span["bbox"])
                    pg.add_redact_annot(pymupdf.Rect(r.x0 + 0.3, r.y0 + 1.5, r.x1 - 0.3, r.y1 - 1.5), fill=False)
    pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
    if not paint:
        return
    rgb = {tuple(c.split()) for c in paint}
    pg.clean_contents()
    xref = pg.get_contents()[0]
    out, stack, fill, stroke = [], [], False, False
    # Word writes "1 0 0 RG[4 3]0 d" with no space: split the operator off, or the dashed line keeps the old colour
    body = re.sub(r"\b(RG|rg)\[", r"\1 [", doc.xref_stream(xref).decode("latin1"))
    for line in body.split("\n"):
        toks = line.split(" ")
        for k, t in enumerate(toks):
            if t == "q":
                stack.append((fill, stroke))
            elif t == "Q" and stack:
                fill, stroke = stack.pop()
            elif t == "rg":
                fill = tuple(toks[k - 3:k]) in rgb
            elif t == "RG":
                stroke = tuple(toks[k - 3:k]) in rgb
            elif t in ("g", "k", "sc", "scn"):
                fill = False
            elif t in ("G", "K", "SC", "SCN"):
                stroke = False
            elif (t in ("S", "s") and stroke) or (t in ("f", "F", "f*") and fill) or (
                    t in ("B", "B*", "b", "b*") and (fill or stroke)):
                toks[k] = "n"
        out.append(" ".join(toks))
    doc.update_stream(xref, "\n".join(out).encode("latin1"))


def main(pdf, out):
    sizes, bad = [], []
    for slot, (page, box, what, masks, desc) in FIGS.items():
        doc = pymupdf.open(pdf)
        remove(doc, page, what["text"], what["paint"])
        pix = doc[page - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        k = DPI / 72
        for x0, y0, x1, y1 in masks + [MARGIN]:
            a, b = max(x0, box[0]), max(y0, box[1])
            c, d = min(x1, box[2]), min(y1, box[3])
            if a < c and b < d:
                im.paste("white", (round((a - box[0]) * k), round((b - box[1]) * k),
                                   round((c - box[0]) * k), round((d - box[1]) * k)))
        ink = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 40 else 0)
        bb = ink.getbbox()
        if not (bb and bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2):
            bad.append((slot, bb, im.size))
        im = im.crop(bb)
        framed = Image.new("RGB", (im.width + 24, im.height + 24), "white")
        framed.paste(im, (12, 12))
        name = "TJC_H2_P3_%s_2024.png" % slot
        framed.save("%s/%s" % (out, name))
        sizes.append({"path": name, "w": round(im.width * 72 / DPI), "h": round(im.height * 72 / DPI), "desc": desc})
    json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
    for s in sizes:
        print(s["path"], s["w"], s["h"])
    print("edge ink:", bad)


if __name__ == "__main__":
    main(*sys.argv[1:3])
