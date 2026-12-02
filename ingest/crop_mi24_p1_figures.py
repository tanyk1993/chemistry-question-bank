"""MI 2024 H2 P1: crop question-side diagram assets from the Word PDF (Claude's snips, user to check).

The PDF is the QP with the school's answers typed in, so every region below is cut from the
QUESTION part of its page only (answer-side figures -- the Q5 orbital shapes, the Q14 and Q16
explanations, the Q20 saturation graph, the Q22 annotated graph, the Q25 melting-point tables --
are NOT cropped here; they belong to the answers stage).

Captions that the questions parser keeps as typed text (Q2 'acetaminophen', Q14 'orphenadrine',
Q15 'prop-2-enylbenzene') are left OUT of the crop. Option letters (Q15 A-D) are typed too.

usage: python3 -m ingest.crop_mi24_p1_figures <word.pdf> <outdir>
Refuses (assert) a crop whose ink touches its region edge, and reports printed size in pt.
"""
import io, json, os, sys
import pymupdf
from PIL import Image, ImageChops

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]

# key -> (page index 0-based, (x0, y0, x1, y1) pt, description)
FIGS = {
 "Q2_stem1":  (1,  (240, 420, 372, 503),  "Q2 acetaminophen structure (caption typed)"),
 "Q13_stem1": (8,  (135, 92, 475, 186),   "Q13 diazomethane + acyl chloride mechanism"),
 "Q14_stem1": (9,  (215, 98, 395, 216),   "Q14 orphenadrine structure (caption typed)"),
 "Q15_stem1": (10, (245, 111, 365, 170),  "Q15 prop-2-enylbenzene (caption typed)"),
 "Q15_A":     (10, (98, 194, 208, 278),   "Q15 option A"),
 "Q15_B":     (10, (332, 194, 462, 276),  "Q15 option B"),
 "Q15_C":     (10, (98, 292, 242, 372),   "Q15 option C"),
 "Q15_D":     (10, (332, 292, 472, 372),  "Q15 option D"),
 "Q18_stem1": (13, (205, 102, 405, 243),  "Q18 miconazole structure"),
 "Q22_stem1": (17, (172, 110, 445, 328),  "Q22 titration curve (pH vs volume of base)"),
 "Q25_stem1": (20, (122, 110, 490, 320),  "Q25 property vs proton number graph"),
 "Q30_stem1": (24, (128, 92, 482, 320),   "Q30 reaction scheme A-E"),
}

sizes = []
for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    assert bb, key
    touch = bb[0] <= 2 or bb[1] <= 2 or bb[2] >= im.width - 2 or bb[3] >= im.height - 2
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2, bb[3] >= im.height - 2)) if t]
    if os.environ.get("MI_DEBUG"):
        print(key, "touches", edges or "none")
    else:
        assert not touch, "%s: ink touches the region edge (%s), widen/narrow it" % (key, edges)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "MI_H2_P1_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "%d x %d pt" % (w, h))
json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
