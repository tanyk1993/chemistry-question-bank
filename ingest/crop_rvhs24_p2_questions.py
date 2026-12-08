"""RVHS 2024 H2 P2: crop the 14 question-side diagram assets from the Word PDF (the user snips and checks them).

The school's PDF is the clean question paper (no answers on it). The printed captions ("Fig. 1.1", "Fig. 1.2",
"Fig. 1.3", "Table 4.1", "Table 4.2", "Fig. 5.1", "Fig. 5.2") are typed in the builder, so every region stops above its
caption. Tables that hold structures (Q3 pKa table, Table 4.1, Table 4.2, the Q4(c)(ii) monomer / repeat-unit box) are cropped
whole with their own rules.

Each region is in PDF points (page number 1-based = the printed page number). Each crop is rendered at 400 dpi, trimmed to its
ink and given a 12 px white border. A crop whose ink touches the region edge is refused (the region cut through something).

usage (from the repo root): python3 -m ingest.crop_rvhs24_p2_questions <word.pdf> <outdir>
Writes the PNGs plus sizes.json (printed widths in pt, for gen_image_sizes).
"""
import io
import json
import os
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
doc = pymupdf.open(src)

# storage name -> (page number 1-based, (x0, y0, x1, y1) pt, description)
FIGS = {
    "RVHS_H2_P2_Q1_b_2024.png":     (2,  (140.0, 490.0, 520.0, 734.0), "Q1(b) Fig. 1.1 first seven ionisation energies of Ni, A and B"),
    "RVHS_H2_P2_Q1_c_2024.png":     (4,  (105.0, 168.0, 530.0, 308.0), "Q1 Fig. 1.2 three-way catalytic converter"),
    "RVHS_H2_P2_Q1_d_2024.png":     (5,  (150.0, 102.0, 440.0, 256.0), "Q1(d) Fig. 1.3 rate against [CxHy] (sketch on this graph)"),
    "RVHS_H2_P2_Q2_intro_2024.png": (8,  (90.0, 96.0, 560.0, 386.0),   "Q2 reaction scheme A to I"),
    "RVHS_H2_P2_Q3_intro_2024.png": (12, (108.0, 122.0, 555.0, 276.0), "Q3 table of alanine and carbonic acid structures and pKa"),
    "RVHS_H2_P2_Q3_b_2024.png":     (12, (120.0, 422.0, 530.0, 706.0), "Q3(b) titration curve of alanine with NaOH"),
    "RVHS_H2_P2_Q4_intro_2024.png": (16, (108.0, 150.0, 540.0, 418.0), "Q4 Table 4.1 monomers and boiling points (table only)"),
    "RVHS_H2_P2_Q4_bii_2024.png":   (17, (140.0, 336.0, 500.0, 412.0), "Q4(b)(ii) ring opening polymerisation of lactide"),
    "RVHS_H2_P2_Q4_c_2024.png":     (18, (124.0, 178.0, 525.0, 448.0), "Q4(c) Table 4.2 lactams, polyamides and entropy changes (table only)"),
    "RVHS_H2_P2_Q4_cii_2024.png":   (19, (130.0, 132.0, 545.0, 384.0), "Q4(c)(ii) 1,4-butanediamine, ethylene brassylate and repeat unit"),
    "RVHS_H2_P2_Q4_d_2024.png":     (20, (125.0, 110.0, 535.0, 200.0), "Q4(d) ROMP of norbornene to polymer A and polymer B"),
    "RVHS_H2_P2_Q4_e_2024.png":     (20, (135.0, 392.0, 520.0, 492.0), "Q4(e) compound X to J/K and L/M with HBr"),
    "RVHS_H2_P2_Q5_intro_2024.png": (22, (105.0, 252.0, 520.0, 312.0), "Q5 Fig. 5.1 visible light spectrum"),
    "RVHS_H2_P2_Q5_b_2024.png":     (24, (100.0, 220.0, 530.0, 507.0), "Q5 Fig. 5.2 vanadium redox flow cell"),
}

# Page-point boxes whited out inside a region (the typed caption sits between the two pumps of Fig. 5.2, 1 pt under them).
MASKS = {"RVHS_H2_P2_Q5_b_2024.png": [(280.0, 498.0, 350.0, 515.0)]}

sizes = []
for name, (pno, box, desc) in FIGS.items():
    pix = doc[pno - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    from PIL import ImageDraw
    for (mx0, my0, mx1, my1) in MASKS.get(name, []):
        k = DPI / 72.0
        ImageDraw.Draw(im).rectangle([round((mx0 - box[0]) * k), round((my0 - box[1]) * k),
                                      round((mx1 - box[0]) * k), round((my1 - box[1]) * k)], fill=(255, 255, 255))
    diff = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L")
    bb = diff.point(lambda v: 255 if v > 40 else 0).getbbox()
    assert bb, name
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2,
                                       bb[3] >= im.height - 2)) if t]
    if os.environ.get("RVHS_DEBUG"):
        print(name, "edges touched:", "".join(edges) or "none")
    else:
        assert not edges, "%s: ink touches the region edge (%s), widen or narrow the region" % (name, edges)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    o.save(os.path.join(out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "%d x %d pt" % (w, h))
json.dump(sizes, open(os.path.join(out, "sizes.json"), "w"), indent=1, ensure_ascii=False)
