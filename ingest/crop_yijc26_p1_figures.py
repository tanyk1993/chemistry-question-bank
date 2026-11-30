"""YIJC 2026 H2 P1: crop question-side diagram assets from the Word PDF (Claude's snips, user to check).
usage: python3 crop_yijc26_p1_figures.py <word.pdf> <outdir>"""
import io, json, sys
import pymupdf
from PIL import Image, ImageChops
DPI = 400
d = pymupdf.open(sys.argv[1]); out = sys.argv[2]
# key -> (page index 0-based, (x0,y0,x1,y1) pt, description)
FIGS = {
 "Q3_stem1":  (3,  (190, 82, 445, 205), "Q3 orbitals X and Y"),
 "Q13_stem1": (10, (115, 100, 435, 368), "Q13 Ellingham-type graph T U V"),
 "Q14_stem1": (12, (70, 183, 485, 352), "Q14 Graph I and Graph II"),
 "Q16_stem1": (14, (180, 160, 470, 372), "Q16 volume of CO2 vs time graph"),
 "Q18_stem1": (15, (112, 574, 500, 738), "Q18 concentration vs time graph"),
 "Q19_stem1": (17, (20, 92, 580, 220), "Q19 structures Q R S"),
 "Q21_stem1": (19, (195, 358, 495, 503), "Q21 abscisic acid"),
 "Q23_A":     (20, (80, 414, 318, 492), "Q23 option A cyclohexene + HCl"),
 "Q26_A":     (23, (85, 108, 560, 218), "Q26 option A"),
 "Q26_B":     (23, (85, 232, 565, 314), "Q26 option B"),
 "Q26_C":     (23, (85, 322, 565, 404), "Q26 option C"),
 "Q26_D":     (23, (85, 399, 575, 508), "Q26 option D"),
}
sizes = []
for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255,255,255))).getbbox()
    assert bb, key
    touch = bb[0] <= 2 or bb[1] <= 2 or bb[2] >= im.width-2 or bb[3] >= im.height-2
    im = im.crop(bb)
    o = Image.new("RGB", (im.width+24, im.height+24), (255,255,255)); o.paste(im, (12,12))
    name = "YIJC_H2_P1_%s_2026.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width*72/DPI), round(im.height*72/DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "%d x %d pt" % (w, h), "TOUCHES EDGE" if touch else "")
json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
