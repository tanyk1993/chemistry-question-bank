"""NJC 2024 H2 P1: crop the DRAWN answer figures from the Word PDF (Claude's snips, user to check).

Every answer page was rendered and compared with the extracted text; these six blocks are vector or
raster drawings that text extraction cannot see. Everything else in the school's answers is typed in
build_njc24_p1_answers.py.
  Q12 ans-1  the species graph with the [HPO4 2-] = [H2PO4 -] crossing boxed (pink)
  Q25 ans-1  option B corrected: benzamide + LiAlH4 -> benzylamine
  Q27 ans-1  the oxidation product with its chiral centres starred
  Q28 ans-1  options A-D drawn as skeletal structures with the school's one-line verdicts
  Q29 ans-1  methylation of T: the three products, U is 1/3
  Q30 ans-1  the two radicals from ethylbenzene, the bromide and the dimer

usage: python3 ingest/crop_njc24_p1_answers.py <word.pdf> <outdir>
Refuses (assert) a crop whose ink touches its region edge (NJC_DEBUG=1 reports instead), except
RASTER: the Q12 graph is a raster image cropped to its own placement box, so it may touch.
"""
import io, json, os, sys
import pymupdf
from PIL import Image, ImageChops

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]

# key -> (page index 0-based, (x0, y0, x1, y1) pt, description)
FIGS = {
 "Q12_ans-1": (8,  (90.8, 556.1, 324.8, 709.1),   "Q12 answer: species graph, crossing of H2PO4- and HPO4 2- boxed"),
 "Q25_ans-1": (18, (100, 502, 420, 571),  "Q25 answer: benzamide + LiAlH4 (anhydrous) -> benzylamine"),
 "Q27_ans-1": (20, (225, 72.9, 400, 184),   "Q27 answer: oxidation product, chiral centres starred"),
 "Q28_ans-1": (20, (88, 446, 530, 608.2),   "Q28 answer: options A-D as skeletal structures with verdicts"),
 "Q29_ans-1": (21, (150, 241, 480, 455),  "Q29 answer: methylation of T, U is 1/3 of the products"),
 "Q30_ans-1": (22, (84, 253, 530, 440),   "Q30 answer: radicals from ethylbenzene, bromide and dimer"),
}

RASTER = {"Q12_ans-1"}

sizes = []
for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    diff = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L")
    bb = diff.point(lambda v: 255 if v > 40 else 0).getbbox()
    assert bb, key
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2,
                                       bb[3] >= im.height - 2)) if t]
    if key in RASTER:
        edges = []
    if os.environ.get("NJC_DEBUG"):
        print(key, "touches", edges or "none")
    else:
        assert not edges, "%s: ink touches the region edge (%s), widen/narrow it" % (key, edges)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "NJC_H2_P1_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "%d x %d pt" % (w, h))
json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
