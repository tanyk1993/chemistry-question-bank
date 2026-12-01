"""YIJC 2026 H2 P3: crop the 17 question-side diagram assets from the Word PDF (Claude's snips, at the user's request;
the user checks them and uploads them to Supabase).

The PDF is the school's SOLUTIONS file (the question paper with the answers typed or drawn into bordered boxes in blue / red /
black), so every region below is a question figure that sits OUTSIDE the answer boxes. Everything in an answer box is the
school's answer and is NOT cropped here (Q1(a)(ii) entropy graph, Q1(a)(iii) ClF2-, Q1(b) mechanism, Q1(c)(i), Q2(a)(ii)
energy cycle, Q2(b)(ii), Q2(c)(i) answer, Q2(d) mechanism, Q3(a), Q3(b)(ii), Q3(c)(ii), Q3(d)(ii), Q4(e) answers, Q5(a)(i),
Q5(c)(ii), (iii), Q5(e)(ii)).

  Q2  (b)    acyl azide -> amine + CO2 + N2 scheme                         Q2_b
      (c)    Figure 2.1 (alkyl azide + alkene -> triazoline -> aziridine)   Q2_c
      (c)(i) compound J                                                     Q2_ci
      (d)    K -> L (Na, warm)                                              Q2_d
  Q3  stem   lactic acid                                                    Q3_intro
      (c)    CH3COCO2H -> imine -> alanine (step 1, step 2)                 Q3_c
      (d)    tyrosine                                                       Q3_d
             Figure 3.2 titration curve                                     Q3_d2
  Q4  (a)(ii) Figure 4.1 pV/RT of F2 (the school's blue "x" is whited out)   Q4_aii
      (e)    salbutamol                                                     Q4_e
             Figure 4.2 (Q -> R -> S -> salbutamol)                         Q4_e2
      (e)(i) the two structures of +COCH2Cl                                 Q4_ei
      (e)(iii) compound T                                                   Q4_eiii
  Q5  (c)(i) Figure 5.1 empty orbital boxes                                 Q5_ci
      (d)    Figure 5.2 spectrochemical series                              Q5_d
             Figure 5.3 absorption spectra                                  Q5_d2
      (e)    U -> V + W + CO2                                               Q5_e

Captions ("Figure 2.1", "Figure 3.2", "Table 3.1" ...) are typed in the question, not in the snips. A structure's own label
(J, K, L, Q, R, S, T, U, V, W, "tyrosine", "salbutamol", "pyruvic acid" ...) IS in the snip.

Each region is in PDF points (page index 0-based). Each crop is rendered at 400 dpi, trimmed to its ink and given a 12 px
white border. A crop whose ink touches the region edge is refused (the box cut through something). MASKS are white boxes (pt)
painted over a stray answer mark before the trim.

usage (from the repo root): python3 -m ingest.crop_yijc26_p3_questions <word.pdf> <outdir>
Writes the PNGs plus sizes.json (printed widths, for gen_image_sizes).
"""
import io
import json
import os
import sys

import pymupdf
from PIL import Image, ImageChops, ImageDraw

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]
os.makedirs(out, exist_ok=True)

# file stem -> (page index, (x0, y0, x1, y1) in pt, description)
FIGS = {
    "Q2_b":     (7,  (150.0, 80.0, 540.0, 166.0),  "Q2(b) acyl azide to primary amine, CO2 and N2"),
    "Q2_c":     (10, (36.0, 122.0, 563.0, 276.0),  "Q2(c) Figure 2.1 alkyl azide + alkene via a cyclic intermediate"),
    "Q2_ci":    (10, (36.0, 336.0, 563.0, 466.0),  "Q2(c)(i) compound J"),
    "Q2_d":     (12, (36.0, 140.0, 563.0, 300.0),  "Q2(d) K to L (Na, warm)"),
    "Q3_intro": (13, (36.0, 100.0, 563.0, 194.0),  "Q3 lactic acid"),
    "Q3_c":     (14, (86.0, 236.0, 563.0, 312.0),  "Q3(c) pyruvic acid to imine intermediate to alanine"),
    "Q3_d":     (15, (150.0, 80.0, 480.0, 218.0),  "Q3(d) tyrosine"),
    "Q3_d2":    (15, (78.0, 372.0, 563.0, 624.0),  "Q3(d) Figure 3.2 titration curve of tyrosine"),
    "Q4_aii":   (18, (113.0, 360.0, 563.0, 575.0), "Q4(a)(ii) Figure 4.1 pV/RT against pressure for F2"),
    "Q4_e":     (21, (150.0, 95.0, 480.0, 195.0),  "Q4(e) salbutamol"),
    "Q4_e2":    (21, (36.0, 226.0, 563.0, 496.0),  "Q4(e) Figure 4.2 route from Q to salbutamol"),
    "Q4_ei":    (22, (110.0, 160.0, 530.0, 200.0), "Q4(e)(i) the two structures of the +COCH2Cl intermediate"),
    "Q4_eiii":  (24, (200.0, 95.0, 480.0, 218.0),  "Q4(e)(iii) compound T"),
    "Q5_ci":    (27, (28.0, 340.0, 568.0, 410.0),  "Q5(c)(i) Figure 5.1 orbital boxes for Cu2+"),
    "Q5_d":     (29, (90.0, 282.0, 563.0, 330.0),  "Q5(d) Figure 5.2 spectrochemical series"),
    "Q5_d2":    (29, (50.0, 396.0, 565.0, 651.0),  "Q5(d) Figure 5.3 absorption spectra of the Cr(III) complexes"),
    "Q5_e":     (30, (85.0, 222.0, 563.0, 360.0),  "Q5(e) U to V + W + CO2"),
}
# white boxes (pt) over stray answer marks inside a region: Q4_aii the school's blue "x" on Figure 4.1
MASKS = {
    "Q4_aii": [(412.0, 408.0, 427.0, 424.0)],
}
sizes = []
for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    k = DPI / 72.0
    for (x0, y0, x1, y1) in MASKS.get(key, []):
        ImageDraw.Draw(im).rectangle([(x0 - box[0]) * k, (y0 - box[1]) * k, (x1 - box[0]) * k, (y1 - box[1]) * k],
                                     fill=(255, 255, 255))
    # ink = anything visibly off-white (a faint anti-aliased edge of a white-filled box is not ink)
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L").point(lambda v: 255 if v > 8 else 0).getbbox()
    assert bb, key
    assert bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2, (key, bb, im.size)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "YIJC_H2_P3_%s_2026.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))
with open("%s/sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
