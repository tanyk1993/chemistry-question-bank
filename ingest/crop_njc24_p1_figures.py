"""NJC 2024 H2 P1: crop question-side diagram assets from the Word PDF (Claude's snips, user to check).

The PDF is the QP with the school's answers typed in (blue), so every region is cut from the
QUESTION part of its page only. The school's yellow key highlight (Q24 B, Q25 D, Q30 statement 2,
drawn behind the structures) is whitened before the ink box is measured.

Drawn arrows that are NOT cropped (typed as text by patch_njc24_p1_questions.py instead):
Q5 (->), Q8, Q10, Q14 (equilibrium arrows). Q12's three equilibria carry Ka labels on their
arrows, so they are cropped as one asset (stem1) together with the species graph (stem2).

usage: python3 ingest/crop_njc24_p1_figures.py <word.pdf> <outdir>
Refuses (assert) a crop whose ink touches its region edge (NJC_DEBUG=1 reports instead),
and reports printed size in pt (sizes.json).
"""
import io, json, os, sys
import numpy as np
import pymupdf
from PIL import Image, ImageChops

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]

# key -> (page index 0-based, (x0, y0, x1, y1) pt, description)
FIGS = {
 "Q12_stem1": (7,  (160, 652, 330, 736),  "Q12 three phosphoric acid equilibria with Ka1-Ka3 arrows"),
 "Q12_stem2": (8,  (100, 74, 528, 336),   "Q12 fraction of species vs pH graph"),
 "Q22_stem1": (15, (88, 380, 528, 570),   "Q22 Pt | Fe3+/Fe2+ and Ni2+/Ni cell with salt bridge"),
 "Q23_stem1": (16, (95, 394, 530, 536),   "Q23 electrolysis cell: Cu/Sn alloy anode, Pt cathode, dilute H2SO4"),
 "Q24_A":     (17, (112, 427, 272, 514),  "Q24 option A: 3-iodobenzoyl chloride"),
 "Q24_B":     (17, (307, 427, 530, 514),  "Q24 option B: 3-iodobenzoyl bromide"),
 "Q24_C":     (17, (112, 518, 272, 589),  "Q24 option C: chloromethyl iodo-cyclohexanone"),
 "Q24_D":     (17, (307, 518, 530, 589),  "Q24 option D: bromomethyl iodo-cyclohexanone"),
 "Q25_A":     (18, (112, 118, 532, 199),  "Q25 option A: nitrobenzene -> phenylamine (Sn, conc HCl, heat)"),
 "Q25_B":     (18, (112, 203, 532, 284),  "Q25 option B: benzamide -> benzyl alcohol + NH3 (LiAlH4)"),
 "Q25_C":     (18, (112, 288, 532, 370),  "Q25 option C: 1,2-dimethylbenzene -> phthalic acid (K2Cr2O7)"),
 "Q25_D":     (18, (112, 374, 532, 442),  "Q25 option D: methylbenzene + ICl, AlCl3 -> 2-iodotoluene"),
 "Q26_stem1": (18, (190, 650, 420, 728),  "Q26 ethanal + HCN (trace NaCN) -> 2-hydroxypropanenitrile"),
 "Q27_stem1": (19, (230, 414, 380, 560),  "Q27 bicyclic diol"),
 "Q29_stem1": (21, (170, 73, 460, 190),   "Q29 compounds T and U"),
 "Q30_1":     (21, (112, 543, 400, 636),  "Q30 statement 1: 1-bromo-2-ethylbenzene"),
 "Q30_2":     (21, (112, 639.5, 400, 708),  "Q30 statement 2: (1-bromoethyl)benzene"),
 "Q30_3":     (22, (112, 74, 330, 146),   "Q30 statement 3: 1,3-diphenyl-2-methylpropane"),
}


def unyellow(im):
    """Remove the yellow highlight: a yellow-tinted pixel (blue channel well below red and
    green) becomes the grey of its red/green level, so pure yellow -> white and anti-aliased
    black-over-yellow -> the grey it would have been over white."""
    a = np.asarray(im).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (r - b > 25) & (g - b > 25) & (abs(r - g) < 40)
    grey = (r + g) // 2
    for c in range(3):
        a[..., c] = np.where(m, grey, a[..., c])
    return Image.fromarray(a.astype("uint8"))


sizes = []
for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = unyellow(Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB"))
    # ignore faint anti-alias specks when measuring the ink box
    diff = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L")
    bb = diff.point(lambda v: 255 if v > 40 else 0).getbbox()
    assert bb, key
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2,
                                       bb[3] >= im.height - 2)) if t]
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
