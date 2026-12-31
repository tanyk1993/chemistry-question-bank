"""TJC 2024 H2 P3 (9729/03): crop the question-side diagrams from the school's Word-exported PDF.

The PDF is the ANSWER copy (there is no separate question paper). Fig. 2.1 and Fig. 3.1 have the school's answers drawn
over them (blue curves and labels, red construction lines and labels): those are removed from the two pages before
rendering. Black curves and Fig. 3.1's pale-blue plotted points belong to the question and are kept.

Boxes are PDF points, page numbers 1-based; printed captions are typed in the builder, so every box stops above them.
Each crop is rendered at 400 dpi, trimmed to ink, given a 12 px white border, and refused if ink touches the box edge.

usage: python3 -I ingest/crop_tjc24_p3_questions.py <word.pdf> <outdir>   (writes sizes.json)
"""
import io
import json
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
FIGS = {
    "Q1_ei": (5, (291, 166, 346, 204)),
    "Q2_cii": (7, (160, 525, 460, 701.5)),
    "Q3_b": (9, (145, 262, 505, 298)),
    "Q3_c": (10, (150, 102, 480, 183)),
    "Q3_e": (11, (110, 355, 565, 611)),
    "Q4_b": (14, (175, 458, 475, 529)),
    "Q4_bii": (15, (238, 428, 450, 622)),
    "Q4_c": (16, (180, 80, 440, 154)),
    "Q4_c2": (16, (190, 218, 460, 310)),
    "Q4_ciii": (17, (185, 80, 450, 174)),
}
DESC = {
    "Q1_ei": "Q1(e)(i) indane (inline)", "Q2_cii": "Q2(c)(ii) Fig. 2.1 pV/nRT against p", "Q3_b": "Q3(b) pentane to W, X, Y",
    "Q3_c": "Q3(c) 3- and 4-chloropent-1-ene", "Q3_e": "Q3(e) Fig. 3.1 volume of N2 against time",
    "Q4_b": "Q4(b) imine formation", "Q4_bii": "Q4(b)(ii) Fig. 4.1 rate against pH", "Q4_c": "Q4(c) imine and enamine",
    "Q4_c2": "Q4(c) X to Y to Z", "Q4_ciii": "Q4(c)(iii) P and Q",
}
# areas whited out before trimming (PDF points): the sideways "DO NOT WRITE IN THIS MARGIN" beside Fig. 3.1
MASKS = {"Q3_e": [(550, 355, 565, 585)]}
# pages whose school answers are removed
STRIP = (7, 11)
ANSWER_RGB = {("0", "0", "1"), ("1", "0", "0")}


def strip_answers(doc, page):
    """Remove the pure blue / pure red text, then un-paint the pure blue / pure red line art, on one page."""
    pg = doc[page - 1]
    n_text = 0
    for block in pg.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            for span in line["spans"]:
                if span["color"] in (0x0000FF, 0xFF0000) and span["text"].strip():
                    r = pymupdf.Rect(span["bbox"])
                    pg.add_redact_annot(pymupdf.Rect(r.x0 + 0.3, r.y0 + 1.5, r.x1 - 0.3, r.y1 - 1.5), fill=False)
                    n_text += 1
    pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
    pg.clean_contents()
    xref = pg.get_contents()[0]
    out, stack, fill, stroke, n = [], [], False, False, 0
    for line in doc.xref_stream(xref).decode("latin1").split("\n"):
        toks = line.split(" ")
        for k, t in enumerate(toks):
            if t == "q":
                stack.append((fill, stroke))
            elif t == "Q" and stack:
                fill, stroke = stack.pop()
            elif t == "rg":
                fill = tuple(toks[k - 3:k]) in ANSWER_RGB
            elif t == "RG":
                stroke = tuple(toks[k - 3:k]) in ANSWER_RGB
            elif t in ("g", "k", "sc", "scn"):
                fill = False
            elif t in ("G", "K", "SC", "SCN"):
                stroke = False
            elif (t in ("S", "s") and stroke) or (t in ("f", "F", "f*") and fill) or (
                    t in ("B", "B*", "b", "b*") and (fill or stroke)):
                toks[k] = "n"
                n += 1
        out.append(" ".join(toks))
    doc.update_stream(xref, "\n".join(out).encode("latin1"))
    print("page", page, "removed text spans:", n_text, "paint ops:", n)


def main(pdf, out):
    doc = pymupdf.open(pdf)
    for page in STRIP:
        strip_answers(doc, page)
    sizes, bad = [], []
    for slot, (page, box) in FIGS.items():
        pix = doc[page - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        for x0, y0, x1, y1 in MASKS.get(slot, []):
            k = DPI / 72
            im.paste("white", (round((x0 - box[0]) * k), round((y0 - box[1]) * k), round((x1 - box[0]) * k), round((y1 - box[1]) * k)))
        ink = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 40 else 0)
        bb = ink.getbbox()
        if not (bb and bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2):
            bad.append((slot, bb, im.size))
        im = im.crop(bb)
        framed = Image.new("RGB", (im.width + 24, im.height + 24), "white")
        framed.paste(im, (12, 12))
        name = "TJC_H2_P3_%s_2024.png" % slot
        framed.save("%s/%s" % (out, name))
        sizes.append({"path": name, "w": round(im.width * 72 / DPI), "h": round(im.height * 72 / DPI), "desc": DESC[slot]})
    json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
    for s in sizes:
        print(s["path"], s["w"], s["h"])
    print("edge ink:", bad)


if __name__ == "__main__":
    main(*sys.argv[1:3])
