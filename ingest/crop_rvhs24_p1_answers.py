"""RVHS 2024 H2 P1: crop the answer-side snips from the school's worked-solutions PDF
("2024 JC 2 H2 Chemistry Prelim Exam Paper 1 Worked Solutions", 13 pp, one column). Claude's snips.

Only drawn content is cropped; everything else is typed by build_nyjc24_p1_answers.py.
A table that runs across a page/column break (n/a) is cut in its two
pieces and STACKED into one PNG (each piece trimmed to its ink first, left-aligned).

usage: python3 ingest/crop_nyjc24_p1_answers.py <word.pdf> <outdir>
Refuses (assert) a piece whose ink touches its region edge (RVHS_DEBUG=1 reports instead);
RASTER pieces (embedded bitmaps cut at their own bbox, and Q17 whose box starts on its border)
are exempt.
Writes sizes.json (printed size in pt = px * 72 / 400).
"""
import io, json, os, sys
import pymupdf
from PIL import Image, ImageChops

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]
os.makedirs(out, exist_ok=True)

# key -> ([(page index 0-based, (x0, y0, x1, y1) pt), ...], description)
FIGS = {
 "Q7_ans-1":  ([(2, (126, 367, 508, 531))], "Q7 Hess cycle: C2H6 + 7/2 O2 -> 2CO2 + 3H2O(l) via the elements, 3 dHvap arrow"),
 "Q20_ans-1": ([(7, (126, 117, 430, 214))], "Q20 the three constitutional isomers of R."),
 "Q20_ans-2": ([(7, (126, 270, 430, 459))], "Q20 the four monobrominated stereoisomers (two enantiomeric pairs)"),
 "Q21_ans-1": ([(7, (125, 464, 539, 546))], "Q21 lycopene with the cleaved parts a, b, c, d marked"),
 "Q21_ans-2": ([(7, (126, 563, 538, 623))], "Q21 the three organic oxidation products"),
 "Q24_ans-1": ([(9, (160, 196, 533, 552))], "Q24 options A-D with the iodoform-positive parts / hydrolysis products"),
 "Q26_ans-1": ([(10, (126, 112, 300, 180))], "Q26 phenylglycine hydrochloride"),
 "Q27_ans-1": ([(10, (126, 196, 536, 312))], "Q27 option A mechanism"),
 "Q27_ans-2": ([(10, (126, 314, 536, 430))], "Q27 option B mechanism"),
 "Q27_ans-3": ([(10, (126, 432, 536, 548))], "Q27 option C mechanism"),
}
RASTER = set()


def piece(pno, box, key):
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    diff = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L")
    bb = diff.point(lambda v: 255 if v > 40 else 0).getbbox()
    assert bb, key
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2,
                                       bb[3] >= im.height - 2)) if t]
    if os.environ.get("RVHS_DEBUG"):
        print(key, pno, "touches", edges or "none")
    elif key not in RASTER:
        assert not edges, "%s: ink touches the region edge (%s), widen/narrow it" % (key, edges)
    return im.crop(bb)


sizes = []
for key, (pieces, desc) in FIGS.items():
    ims = [piece(p, b, key) for p, b in pieces]
    W = max(i.width for i in ims)
    H = sum(i.height for i in ims)
    im = Image.new("RGB", (W, H), (255, 255, 255))
    y = 0
    for i in ims:
        im.paste(i, (0, y))
        y += i.height
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "RVHS_H2_P1_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "%d x %d pt" % (w, h))
json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
