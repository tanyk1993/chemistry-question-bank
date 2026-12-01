"""YIJC 2026 H2 P2: crop the 6 question-side diagram assets from the Word PDF (Claude's snips, at the user's request;
the user checks them and uploads them to Supabase).

The PDF is the plain question paper (no mark scheme overlaid), so every crop is taken from the original.

  Q4  Fig 4.1 (two representations of pyridine, between 4(a) and 4(b)(i))
      Fig 4.2 (pyridine ring skeleton to complete, 4(b)(ii))
      Fig 4.3 (R-CH2CH2OH -> alkene, POCl3 / pyridine, 4(c))
      Table 4.1 (the four-step mechanism table, WHOLE table as one picture, caption typed; 4(c))
      G -> H scheme (4(c)(iv))
  Q5  Fig 5.1 (labelled energy axes with the stub for the reactants, 5(a)(iii))

NOT cropped (typed in the builder instead): the answer boxes of 2(b)(ii) (Y / Z) and 3(b)(ii) (B / C), which are blank
empty-box tables like the earlier papers; Table 1.1-1.3, Table 3.1, Table 4.2, Table 5.1, Table 6.1, Table 6.2 (typed
tables); the answer lines. Captions ("Figure 4.1", "Table 4.1", "Figure 5.1") are typed in the question, not in the snips.
A structure's own label (R, OH, G, H, E, F, N ...) IS in the snip.

Each region is in PDF points (page index 0-based). Each crop is rendered at 400 dpi, trimmed to its ink and given a 12 px
white border. A crop whose ink touches the region edge is refused (the box cut through something).

usage (from the repo root): python3 -m ingest.crop_yijc26_p2_questions <word.pdf> <outdir>
Writes the PNGs plus sizes.json (printed widths, for gen_image_sizes).
"""
import io
import json
import os
import sys

import pymupdf
from PIL import Image, ImageChops

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]
os.makedirs(out, exist_ok=True)

# file stem -> (page index, (x0, y0, x1, y1) in pt, description)
FIGS = {
    "Q4_b":     (9,  (240.0, 490.0, 380.0, 556.0), "Q4(b) Figure 4.1 two representations of pyridine"),
    "Q4_bii":   (10, (255.0, 130.0, 420.0, 212.0), "Q4(b)(ii) Figure 4.2 pyridine ring skeleton"),
    "Q4_c":     (11, (170.0, 116.0, 500.0, 178.0), "Q4(c) Figure 4.3 alcohol to alkene, POCl3 / pyridine"),
    "Q4_c2":    (11, (28.0, 272.0, 562.0, 662.0),  "Q4(c) Table 4.1 mechanism steps 1-4 (whole table)"),
    "Q4_civ":   (12, (215.0, 346.0, 462.0, 536.0), "Q4(c)(iv) compound G with POCl3 / pyridine giving H"),
    "Q5_aiii":  (16, (98.0, 248.0, 546.0, 572.5),  "Q5(a)(iii) Figure 5.1 energy axes"),
}
sizes = []
for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    assert bb, key
    assert bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2, (key, bb, im.size)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "YIJC_H2_P2_%s_2026.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))
with open("%s/sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
