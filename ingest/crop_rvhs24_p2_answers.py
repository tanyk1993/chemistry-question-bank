"""RVHS 2024 H2 P2: crop the 13 answer-side snips from the school's solutions PDF
("2024 JC2 H2 Chemistry 9729 Prelim Exam Paper 2 Suggested Solutions", 11 pp, one column). Claude's snips.

Only drawn content is cropped; everything else is typed by build_rvhs24_p2_answers.py. The draw-in answer tables of Q2
(A|B, E|F, H|I) and Q5(a)(iii) are cropped WHOLE with their borders and labels. E|F and H|I are cut by a page break in the
school's file and have no bottom rule: CLOSE draws one (same width as the table) so the snip is a closed box.

usage (repo root): python3 -m ingest.crop_rvhs24_p2_answers <soln.pdf> <outdir>
Refuses (assert) a piece whose ink touches its region edge (RVHS_DEBUG=1 reports instead).
Writes sizes.json (printed size in pt = px * 72 / 400).
"""
import io, json, os, sys
import pymupdf
from PIL import Image, ImageChops, ImageDraw

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]
os.makedirs(out, exist_ok=True)

# key -> (page index 0-based, (x0, y0, x1, y1) pt, description)
FIGS = {
 "Q1_ans-dii":  (1, (180, 606, 530, 762), "Q1(d)(ii) labelled Boltzmann distribution with Ea(c) and Ea(u) shaded"),
 "Q1_ans-diii": (2, (160, 178, 372, 312), "Q1(d)(iii) rate graph, dashed higher curve for the more porous matrix"),
 "Q2_ans-ai":   (2, (150, 398, 531, 545), "Q2(a)(i) structures of A and B (table)"),
 "Q2_ans-b":    (2, (118, 588, 531, 749), "Q2(b) structures of E and F (table)"),
 "Q2_ans-c":    (3, (118, 76, 531, 193),  "Q2(c) structures of H and I (table)"),
 "Q3_ans-bi":   (4, (150, 132, 530, 264), "Q3(b)(i) the two buffer equations, structural formulae"),
 "Q3_ans-biii": (4, (150, 490, 300, 574), "Q3(b)(iii) product at the second equivalence point"),
 "Q3_ans-biv":  (4, (150, 602, 300, 683), "Q3(b)(iv) product with CO2: NH3+ and CO2-"),
 "Q3_ans-c":    (5, (120, 100, 340, 250), "Q3(c) titration curve of alanine added to NaOH, equivalence at 5 cm3"),
 "Q4_ans-bi":   (5, (150, 448, 445, 610), "Q4(b)(i) sigma and pi overlap of the C=O bond"),
 "Q4_ans-ei":   (7, (150, 188, 535, 250), "Q4(e)(i) mechanism of HBr addition to X"),
 "Q4_ans-eiii": (7, (150, 356, 290, 424.5), "Q4(e)(iii) L with its internal plane of symmetry"),
 "Q5_ans-aiii": (8, (125, 136, 530, 336), "Q5(a)(iii) trans and cis isomers of [VO2(H2O)4]+ (table)"),
}
CLOSE = {"Q2_ans-b", "Q2_ans-c"}
# Whited out in the finished PNG (pixel boxes): the school's own "(d)(iii)" tag in the graph and the red spell-check squiggle
# under [CxHy].
POST = {"Q1_ans-diii": [(785, 85, 935, 138)]}
RED_CLEAN = {"Q1_ans-diii": (625, 600, 765, 639)}
RASTER = {"Q4_ans-bi"}   # embedded bitmap, cut at its own bbox

sizes = []
for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    diff = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L")
    bb = diff.point(lambda v: 255 if v > 40 else 0).getbbox()
    assert bb, key
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2,
                                       bb[3] >= im.height - 2)) if t]
    if os.environ.get("RVHS_DEBUG"):
        print(key, "touches", "".join(edges) or "none")
    elif key not in RASTER and key not in CLOSE:
        assert not edges, "%s: ink touches the region edge (%s), widen/narrow it" % (key, edges)
    im = im.crop(bb)
    if key in CLOSE:
        im2 = Image.new("RGB", (im.width, im.height + 4), (255, 255, 255))
        im2.paste(im, (0, 0))
        ImageDraw.Draw(im2).rectangle([0, im.height, im.width - 1, im.height + 2], fill=(0, 0, 0))
        im = im2
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    for bx in POST.get(key, []):
        ImageDraw.Draw(o).rectangle(list(bx), fill=(255, 255, 255))
    if key in RED_CLEAN:
        x0, y0, x1, y1 = RED_CLEAN[key]
        px = o.load()
        for yy in range(y0, min(y1, o.height)):
            for xx in range(x0, min(x1, o.width)):
                r, g, b = px[xx, yy]
                if r > 140 and r - g > 25 and r - b > 25:
                    px[xx, yy] = (255, 255, 255)
    name = "RVHS_H2_P2_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "%d x %d pt" % (w, h))
json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
