"""NYJC 2024 H2 P1: crop question-side diagram assets from the Word PDF (Claude's snips, user to
check). Question paper only (no answer ink to remove).

Not cropped: Q13's drawn equilibrium arrow (typed as ⇌ by patch_nyjc24_p1_questions.py).
Option letters A-D printed beside the Q21 / Q25 structures are left OUT of the option crops
(the page draws its own letters); the Q17 profile letters stay inside stem2 (they are the
options). Q24's four structures are cut from inside their table cells (borders excluded).

usage: python3 ingest/crop_nyjc24_p1_figures.py <word.pdf> <outdir>
Refuses (assert) a crop whose ink touches its region edge (NYJC_DEBUG=1 reports instead),
and reports printed size in pt (sizes.json).
"""
import io, json, os, sys
import pymupdf
from PIL import Image, ImageChops

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]
os.makedirs(out, exist_ok=True)

# key -> (page index 0-based, (x0, y0, x1, y1) pt, description)
FIGS = {
 "Q5_stem1":  (2,  (140, 335, 515, 555), "Q5 hexanol and water molecules in two layers"),
 "Q14_stem1": (6,  (110, 138, 530, 362), "Q14 pH vs V(NaOH) titration curve, 10 / 22 / 34 cm3, 5.70"),
 "Q16_stem1": (7,  (140, 88, 460, 302),  "Q16 lenacapavir skeletal structure"),
 "Q17_stem1": (8,  (100, 188, 510, 262), "Q17 2-methylbutane + Cl2 (uv) -> 2-chloro-3-methylbutane"),
 "Q17_stem2": (8,  (85, 336, 515, 665),  "Q17 energy profiles A-D for step 1"),
 "Q18_stem1": (9,  (140, 88, 470, 224),  "Q18 compound N + NaOH, ethanol, heat -> P + 2HCl"),
 "Q19_stem1": (10, (120, 92, 470, 200),  "Q19 hydrolysis of 2-bromo-3-methylbutane: minor and major products"),
 "Q19_stem2": (10, (120, 226, 470, 545), "Q19 proposed mechanism, steps I-IV"),
 "Q20_stem1": (11, (220, 96, 350, 232),  "Q20 menthol"),
 "Q21_stem1": (12, (100, 104, 520, 178), "Q21 ethanal + ethanal -> aldol addition product"),
 "Q21_A":     (12, (125, 236, 460, 292), "Q21 option A"),
 "Q21_B":     (12, (125, 295, 460, 370), "Q21 option B"),
 "Q21_C":     (12, (125, 376, 460, 446), "Q21 option C"),
 "Q21_D":     (12, (125, 449, 460, 505), "Q21 option D"),
 "Q22_stem1": (13, (120, 98, 475, 200),  "Q22 the two chloro aldehydes"),
 "Q24_1":     (14, (96, 101, 192, 155),  "Q24 thioacetic acid"),
 "Q24_2":     (14, (197, 101, 293, 155), "Q24 ethanoic acid"),
 "Q24_3":     (14, (299, 101, 395, 155), "Q24 ethanethiol"),
 "Q24_4":     (14, (400, 101, 496, 155), "Q24 ethanol"),
 "Q25_stem1": (14, (115, 413, 440, 499), "Q25 N-phenylbenzamide + conc H2SO4, conc HNO3, 30 C"),
 "Q25_A":     (14, (125, 529, 258, 613), "Q25 option A"),
 "Q25_B":     (14, (352, 526, 518, 616), "Q25 option B"),
 "Q25_C":     (14, (125, 615, 290, 699), "Q25 option C"),
 "Q25_D":     (14, (352, 615, 520, 699), "Q25 option D"),
 "Q26_stem1": (15, (225, 112, 380, 254), "Q26 triprotic histidine"),
 "Q27_stem1": (16, (110, 92, 485, 335),  "Q27 cyclic polypeptide"),
 "Q28_stem1": (17, (180, 118, 416, 166), "Q28 cell notation Pt | V2+, V3+ || Cu2+ | Cu"),
}

sizes = []
for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    diff = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L")
    bb = diff.point(lambda v: 255 if v > 40 else 0).getbbox()
    assert bb, key
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2,
                                       bb[3] >= im.height - 2)) if t]
    if os.environ.get("NYJC_DEBUG"):
        print(key, "touches", edges or "none")
    else:
        assert not edges, "%s: ink touches the region edge (%s), widen/narrow it" % (key, edges)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "NYJC_H2_P1_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "%d x %d pt" % (w, h))
json.dump(sizes, open("%s/sizes.json" % out, "w"), indent=1)
