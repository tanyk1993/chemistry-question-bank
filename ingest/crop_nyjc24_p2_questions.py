"""NYJC 2024 H2 P2: crop the 9 question-side diagram assets from the Word PDF (the user snips and checks them).

The school's PDF is the question paper with the answers overlaid in blue and the marking notes in red. Figures whose
region holds blue answer ink (Q2(c) axes with the blue O2/O3 curves, Q6(c) scheme with the blue box F, Q6(c)(iv) G->H
scheme with the blue H drawing) are cropped from the colour-stripped copy (strip_answer_colours.clean). Every other
figure is black in its region and is cropped from the ORIGINAL PDF.

Captions ("Fig. 5.1", "Fig. 6.1", "Fig. 7.1", "Fig. 7.2", "Fig. 5.2") are typed in the builder, so every region stops
above its caption. Each region is in PDF points (page number 1-based, = the printed page number). Each crop is rendered
at 400 dpi, trimmed to its ink and given a 12 px white border. A crop whose ink touches the region edge is refused.

usage (from the repo root): python3 -m ingest.crop_nyjc24_p2_questions <word.pdf> <outdir>
Writes the PNGs plus sizes.json (printed widths in pt, for gen_image_sizes).
"""
import io
import json
import os
import sys

import pymupdf
from PIL import Image, ImageChops

from ingest import strip_answer_colours

DPI = 400
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)

clean_pdf = os.path.join(out, "_question_layer.pdf")
strip_answer_colours.clean(src, clean_pdf, {})
dclean = pymupdf.open(clean_pdf)
dorig = pymupdf.open(src)

# storage name -> (source, page number 1-based, (x0, y0, x1, y1) pt, description)
FIGS = {
    "NYJC_H2_P2_Q2_c_2024.png":     ("clean", 5,  (100.0, 296.0, 444.0, 511.0), "Q2(c) pV against T axes for O3 and O2 (sketch area)"),
    "NYJC_H2_P2_Q5_intro_2024.png": ("orig",  11, (83.0, 104.0, 533.0, 369.0),  "Q5 Fig. 5.1 three-step scheme W to tulobuterol"),
    "NYJC_H2_P2_Q5_aii_2024.png":   ("orig",  11, (258.0, 529.5, 375.0, 614.0), "Q5(a)(ii) Fig. 5.2 2-(2-chlorophenyl)ethanoyl chloride"),
    "NYJC_H2_P2_Q6_intro_2024.png": ("orig",  15, (122.0, 111.0, 468.0, 216.0), "Q6 stem scheme phenylamine to diazonium salt to phenol"),
    "NYJC_H2_P2_Q6_a_2024.png":     ("orig",  15, (52.0, 264.0, 538.0, 406.0),  "Q6(a) Fig. 6.1 mechanism to diazonium salt, X and Y"),
    "NYJC_H2_P2_Q6_c_2024.png":     ("clean", 17, (115.0, 90.0, 479.0, 327.0), "Q6(c) five-step synthesis of G, F box left empty"),
    "NYJC_H2_P2_Q6_civ_2024.png":   ("clean", 18, (176.0, 142.0, 432.0, 268.0), "Q6(c)(iv) G to H with AlCl3, H drawing left empty"),
    "NYJC_H2_P2_Q7_b_2024.png":     ("orig",  20, (126.0, 374.0, 504.0, 594.0), "Q7(b) Fig. 7.1 MOF with hydrogen molecule"),
    "NYJC_H2_P2_Q7_c_2024.png":     ("orig",  22, (130.0, 90.0, 482.0, 256.0),  "Q7(c) Fig. 7.2 hydrogen-oxygen fuel cell"),
}

sizes = []
for name, (which, pno, box, desc) in FIGS.items():
    d = dclean if which == "clean" else dorig
    pix = d[pno - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    diff = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L")
    bb = diff.point(lambda v: 255 if v > 40 else 0).getbbox()
    assert bb, name
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2,
                                       bb[3] >= im.height - 2)) if t]
    assert not edges, "%s: ink touches the region edge (%s), widen or narrow the region" % (name, edges)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    o.save(os.path.join(out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "%d x %d pt" % (w, h))
json.dump(sizes, open(os.path.join(out, "sizes.json"), "w"), indent=1, ensure_ascii=False)
