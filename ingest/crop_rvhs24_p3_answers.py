"""RVHS 2024 H2 P3: crop the 11 answer-side snips from the school's solutions PDF (23 pp, one column). Claude's snips.

Only drawn content is cropped; everything else is typed by build_rvhs24_p3_answers.py. The F | G | H table of 3(e) is cropped WHOLE
with its borders. The 2(b)(ii) energy cycle is the school's own bitmap with yellow highlighting and [tick] marks: the highlight is
turned white, the ticks are masked (TICKS), the arrow the first tick broke is rejoined and the missing ")" of "LE(MgSiF6(s))" is added.

usage (repo root): python3 -m ingest.crop_rvhs24_p3_answers <soln.pdf> <outdir>
Refuses (assert) a piece whose ink touches its region edge (RVHS_DEBUG=1 reports instead). Writes sizes.json.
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
 "Q1_ans-b":    (1,  (105, 170, 520, 312), "Q1(b) order of basicity of the three amines"),
 "Q1_ans-ci":   (2,  (143, 60, 482, 199.5),  "Q1(c)(i) the two major isomers"),
 "Q1_ans-cii":  (2,  (143, 354, 522, 524), "Q1(c)(ii) electrophilic substitution mechanisms"),
 "Q2_ans-bii":  (6,  (146, 62, 511, 247),  "Q2(b)(ii) energy cycle"),
 "Q2_ans-di":   (9,  (146, 62, 511, 211),  "Q2(d)(i) anodising set-up"),
 "Q3_ans-e":    (14, (105, 186.8, 521, 298), "Q3(e) structures of F, G and H (table)"),
 "Q3_ans-f":    (14, (108, 320, 300, 475), "Q3(f) cobalt complex"),
 "Q4_ans-a":    (14, (110, 553, 252, 666), "Q4(a) dot-and-cross diagram of BrF4-"),
 "Q4_ans-ciii": (18, (146, 221, 446, 462), "Q4(c)(iii) graph of rate or 1/t against [H+]^2"),
 "Q5_ans-civ":  (20, (146, 457, 309, 579), "Q5(c)(iv) dot-and-cross diagram of BF4-"),
 "Q5_ans-diii": (22, (146, 62, 520, 380),  "Q5(d)(iii) mechanism for D + E"),
}
# Pixel boxes on the finished Q2_ans-bii PNG: the school's six [tick] marks.
TICKS = [(1270, 10, 1370, 75), (216, 195, 314, 265), (1060, 206, 1158, 275), (468, 512, 565, 582), (1148, 493, 1245, 562), (656, 768, 754, 838)]

sizes = []
for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    diff = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L")
    bb = diff.point(lambda v: 255 if v > 40 else 0).getbbox()
    assert bb, key
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2, bb[3] >= im.height - 2)) if t]
    if os.environ.get("RVHS_DEBUG"):
        print(key, "touches", "".join(edges) or "none")
    elif key != "Q3_ans-e":     # its top border sits 0.4 pt under the underlined word "ester" above
        assert not edges, "%s: ink touches the region edge (%s), widen/narrow it" % (key, edges)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    if key == "Q2_ans-bii":
        o = o.convert("L").point(lambda v: 255 if v > 215 else v).convert("RGB")    # yellow highlight -> white
        g = ImageDraw.Draw(o)
        for bx in TICKS:
            g.rectangle(list(bx), fill=(255, 255, 255))
        g.rectangle([198, 188, 204, 264], fill=(0, 0, 0))                             # rejoin the Mg atomisation arrow under its tick
        paren = o.crop((1955, 68, 1974, 138))                                         # the school left LE(MgSiF6(s) unclosed
        o.paste(paren, (1818, 405))
    name = "RVHS_H2_P3_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "%d x %d pt" % (w, h))
json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
