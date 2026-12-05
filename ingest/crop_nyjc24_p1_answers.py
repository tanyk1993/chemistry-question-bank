"""NYJC 2024 H2 P1: crop the answer-side snips from the school's worked-solutions Word PDF
("2024 NYJC H2 Chem 9729 P1 Answers with worked soln", 8 pp, two columns). Claude's snips.

Only drawn content is cropped; everything else is typed by build_nyjc24_p1_answers.py.
A table that runs across a page/column break (Q22 tests, Q26 histidine forms) is cut in its two
pieces and STACKED into one PNG (each piece trimmed to its ink first, left-aligned).

usage: python3 ingest/crop_nyjc24_p1_answers.py <word.pdf> <outdir>
Refuses (assert) a piece whose ink touches its region edge (NYJC_DEBUG=1 reports instead);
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
 "Q4_ans-1":  ([(1, (54, 487, 293, 682))], "Q4 table with its caption: shapes of sp, sp2, sp3 hybrid orbitals, s/p character, bond length/strength"),
 "Q16_ans-1": ([(3, (305, 55, 540, 226))], "Q16 lenacapavir with the pi-electron count on each group"),
 "Q17_ans-1": ([(3, (302, 362.9, 541, 569))], "Q17 table: the four radicals of 2-methylbutane, 1/3/2/1 degree"),
 "Q18_ans-1": ([(3, (303, 603, 540, 689))], "Q18 N -> P (isopropylbenzene) + 2HCl, NaOH ethanol heat, elimination"),
 "Q18_ans-2": ([(4, (58, 194, 290, 266))], "Q18 P + acidified KMnO4, heat -> benzoic acid + 2CO2"),
 "Q20_ans-1": ([(4, (145, 703, 202, 792))], "Q20 menthol with ring carbons 1, 2, 5 numbered"),
 "Q21_ans-1": ([(4, (303, 207, 553, 334))], "Q21 how to identify an aldol addition product (bonds formed / broken)"),
 "Q21_ans-2": ([(4, (304, 338, 546, 668))], "Q21 table: options A-D split into electrophile / nucleophile parts"),
 "Q22_ans-1": ([(4, (304, 696, 546, 792)), (5, (56, 55, 293, 282))],
               "Q22 table: AgNO3, NaOH/I2, 2,4-DNPH, Fehling's on the two compounds"),
 "Q23_ans-1": ([(5, (54, 315, 293, 517))], "Q23 table: the four intermediates and their shapes"),
 "Q24_ans-1": ([(5, (146, 689, 202, 745))], "Q24 p-orbital overlap in CH3COS-"),
 "Q25_ans-1": ([(5, (305, 142, 539, 251))], "Q25 Data Booklet extract: activating/deactivating groups, -NHCOR underlined"),
 "Q26_ans-1": ([(5, (302, 459.2, 541, 703)), (6, (56, 55, 293, 302))],
               "Q26 table: dominant forms of histidine at pH 1.00, 5.20, 7.61, 13.0"),
 "Q27_ans-1": ([(6, (57, 412, 292, 566))], "Q27 the polypeptide with the amide bonds cut and residues named"),
}
# Q17_ans-1: its top border sits 0.5 pt under the underlined "methylbutane" above it, so the box
# starts ON the border (exempt).
RASTER = {"Q17_ans-1", "Q20_ans-1", "Q24_ans-1", "Q25_ans-1", "Q27_ans-1"}


def piece(pno, box, key):
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    diff = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L")
    bb = diff.point(lambda v: 255 if v > 40 else 0).getbbox()
    assert bb, key
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2,
                                       bb[3] >= im.height - 2)) if t]
    if os.environ.get("NYJC_DEBUG"):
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
    name = "NYJC_H2_P1_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "%d x %d pt" % (w, h))
json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
