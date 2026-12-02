"""MI 2024 H2 P1: crop ANSWER-side figures from the Word PDF (Claude's snips, user to check).

Sibling of crop_mi24_p1_figures.py (question side). Regions are the school's own drawn/pasted answer
figures: Q5 orbital shapes, Q14 two annotated structures, Q16 benzene bonding picture, Q20 saturation
graph, Q22 blue annotated titration curve, Q25 three melting-point plots (table text is typed).
Names: MI_H2_P1_Q{n}_ans-{k}_2024.png.

usage: python3 -m ingest.crop_mi24_p1_answers <word.pdf> <outdir>
"""
import io, json, os, sys
import pymupdf
from PIL import Image, ImageChops

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]

# key -> (page index 0-based, (x0, y0, x1, y1) pt, description)
FIGS = {
 "Q5_ans-1":  (3,  (130, 180, 482, 387),  "Q5 s, p and d orbital shapes"),
 "Q14_ans-1": (9,  (70, 368, 480, 445),   "Q14 orphenadrine chiral carbon (*) and enantiomer pair"),
 "Q14_ans-2": (9,  (70, 485, 180, 552),   "Q14 orphenadrine tertiary amine boxed"),
 "Q16_ans-1": (11, (138, 212, 474, 293),  "Q16 benzene sigma bonds, p orbitals, delocalised pi system"),
 "Q20_ans-1": (15, (70, 304, 248, 441),   "Q20 rate vs substrate concentration saturation graph"),
 "Q22_ans-1": (17, (80, 434, 316, 636),   "Q22 titration curve with equivalence line marked"),
 "Q25_ans-1": (20, (79, 559, 246, 652),   "Q25 melting points Period 3 elements"),
 "Q25_ans-2": (20, (79, 666, 246, 757),   "Q25 melting points Period 3 oxides"),
 "Q25_ans-3": (21, (79, 90, 246, 182),    "Q25 melting points Period 3 chlorides"),
}

# pasted raster pictures whose own top edge is ink (checked by eye): T may touch
RASTER_T = {"Q14_ans-2", "Q20_ans-1", "Q25_ans-1", "Q25_ans-2", "Q25_ans-3"}
sizes = []
for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    assert bb, key
    touch = bb[0] <= 2 or (bb[1] <= 2 and key not in RASTER_T) or bb[2] >= im.width - 2 or bb[3] >= im.height - 2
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
