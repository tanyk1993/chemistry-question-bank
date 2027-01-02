"""TMJC 2024 H2 P3 answer snips, from the school's answer copy (Word-exported PDF).

Red marking notes (any red line holding a "[") are removed; everything else, including the green remarks drawn beside
the structures, is kept. Boxes are PDF points, page numbers 1-based. 400 dpi, trimmed to ink, 12 px white border,
refused if ink touches the box edge.

usage: python3 -I ingest/crop_tmjc24_p3_answers.py <answer.pdf> <outdir>   (writes sizes.json)
"""
import io
import json
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
FIGS = {  # slot: (page, box, description)
    "Q1_ans-civ": (3, (112, 467, 535, 756), "1(c)(iv) titration curve"),
    "Q2_ans-cii": (7, (125, 128, 420, 302), "2(c)(ii) melting points of Period 3 oxides"),
    "Q3_ans-aii": (8, (78, 281, 565, 762), "3(a)(ii) half-life and tangent constructions"),
    "Q3_ans-aiv": (10, (75, 398, 540, 635), "3(a)(iv) hydrolysis mechanism"),
    "Q3_ans-bii": (11, (124, 625, 465, 730), "3(b)(ii) leaving groups"),
    "Q3_ans-ci": (12, (120, 417, 530, 740), "3(c)(i) the two esters"),
    "Q3_ans-cii": (13, (95, 262, 535, 495), "3(c)(ii) A, B and D"),
    "Q3_ans-d": (15, (45, 70, 570, 462), "3(d) E, F, G and H"),
    "Q4_ans-aii": (16, (90, 331, 520, 580), "Fig. 4.1 with electron flow"),
    "Q4_ans-ci": (19, (150, 500, 490, 625), "4(c)(i) step 1"),
    "Q4_ans-cii": (20, (190, 122, 440, 245), "4(c)(ii) step 4"),
    "Q4_ans-di": (20, (122, 636, 490, 708), "4(d)(i) W, X and Y"),
    "Q5_ans-ai": (23, (122, 115, 465, 378), "5(a)(i) mechanism steps"),
    "Q5_ans-civ": (25, (135, 328, 470, 450), "5(c)(iv) S and T"),
    "Q5_ans-diii": (26, (215, 578, 400, 690), "5(d)(iii) water and sulfate ion"),
}
DERED = {"Q3_ans-cii"}  # its "[1]" marks are drawn shapes, not text; nothing else in this figure is red


def strip_marks(page):
    n = 0
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            red = [s for s in line["spans"] if s["color"] in (0xFF0000, 0xC00000) and s["text"].strip()]
            if red and "[" in "".join(s["text"] for s in red):
                for s in red:
                    r = pymupdf.Rect(s["bbox"])
                    page.add_redact_annot(pymupdf.Rect(r.x0 + 0.3, r.y0 + 1.5, r.x1 - 0.3, r.y1 - 1.5), fill=False)
                    n += 1
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
    return n


def main(pdf, out):
    doc = pymupdf.open(pdf)
    for number in sorted({v[0] for v in FIGS.values()}):
        strip_marks(doc[number - 1])
    # neighbouring paper text that shares space with a figure: the question's total beside the titration curve's x label,
    # and the tail of the 3(c)(i) question line above the concept picture
    for number, rects in {3: [(470, 753, 535, 766)], 12: [(120, 416, 172, 426), (505, 416, 532, 426)]}.items():
        page = doc[number - 1]
        for r in rects:
            page.add_redact_annot(pymupdf.Rect(*r), fill=False)
        page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
    # user-ruled 2027-01-02: the school's curve is labelled 23.50, the question gives 23.55
    page = doc[2]
    (hit,) = page.search_for("23.50")
    page.add_redact_annot(hit, fill=False)
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
    page.insert_text((hit.x0, 741.82), "23.55", fontname="hebo", fontsize=11.04, color=(0, 0, 0))
    sizes, bad = [], []
    for slot, (page, box, desc) in FIGS.items():
        pix = doc[page - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        if slot in DERED:
            r, g, b = im.split()
            mask = ImageChops.subtract(r, ImageChops.lighter(g, b)).point(lambda v: 255 if v > 30 else 0)
            im.paste("white", mask=mask)
        if slot == "Q4_ans-aii":  # pale-blue slivers at the edges of the raster tiles (the drawn arrow is a deep blue)
            r, _, b = im.split()
            mask = ImageChops.multiply(ImageChops.subtract(b, r).point(lambda v: 255 if v > 12 else 0),
                                       r.point(lambda v: 255 if v > 110 else 0))
            im.paste("white", mask=mask)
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
