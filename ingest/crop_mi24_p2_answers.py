"""MI 2024 H2 P2: crop the 11 answer-side drawings from the school's Word-exported solutions PDF (Claude's snips, at the user's
request; the user checks them and uploads them to Supabase).

The solutions PDF is the question paper with the answers typed (blue) and drawn into yellow-highlighted pictures; red = [n] marks and
marker notes, magenta = tick notes. Every drawn answer sits in a yellow rectangle (a vector fill, rects measured with
page.get_drawings()). Each crop is the rectangle itself, then:
  * the yellow highlight is removed (blue channel raised to min(R, G): yellow -> white, black / red / magenta / blue untouched);
  * the red "[1]" ticks inside the rectangle are whited out;
  * the magenta marker notes of 2(c)(i) ("(✓) partial charges", "(✓) rds" ...) are KEPT: they are the school's marking points drawn
    on the answer (user may rule they go);
  * trimmed to ink, 12 px white border, a crop whose ink touches its region edge is refused.
Fig. 4.2 with the dotted NH3 curve is the school's own raster (word/media/image12.png), used as it is (no highlight, no ticks).

  Q1 cii   intramolecular hydrogen bond diagram (maleic acid)
     ciii  maleic anhydride structure
  Q2 ai    dot-and-cross diagram of HCN
     ci    nucleophilic addition mechanism, both steps (with the school's magenta tick notes)
  Q3 av    structure of B        av2  structure of C
  Q4 gii   Fig. 4.2 with the NH3 curve
  Q5 fii   structure of E (first)  fii2  structure of E (second, after "or")
     g     pyrrole F             g2   pyrrole G

usage (from the repo root): python3 -m ingest.crop_mi24_p2_answers <word.pdf> <outdir> <word.docx>
Writes the PNGs plus sizes.json (printed widths, for gen_image_sizes).
"""
import io
import json
import os
import sys
import zipfile

import numpy as np
import pymupdf
from PIL import Image, ImageChops, ImageDraw

DPI = 400
PAD0 = 2.0          # pt of margin round the yellow rectangle (the picture fills the rectangle edge to edge)
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]
docx = sys.argv[3]
os.makedirs(out, exist_ok=True)

# file stem -> (page index 0-based, (x0, y0, x1, y1) pt = the yellow rectangle, description)
FIGS = {
    "Q1_ans-cii":  (3,  (247.4, 335.7, 401.0, 458.7), "Q1(c)(ii) intramolecular H-bond in maleic acid"),
    "Q1_ans-ciii": (3,  (144.0, 648.7, 244.8, 708.8), "Q1(c)(iii) maleic anhydride"),
    "Q2_ans-ai":   (5,  (114.0, 171.9, 252.8, 238.2), "Q2(a)(i) dot-and-cross of HCN"),
    "Q2_ans-ci":   (6,  (114.0, 251.6, 484.0, 422.0), "Q2(c)(i) nucleophilic addition mechanism (magenta note \"(✓) regen\" runs past the yellow rectangle)"),
    "Q3_ans-av":   (10, (131.1, 388.5, 290.8, 473.3), "Q3(a)(v) structure of B"),
    "Q3_ans-av2":  (10, (356.4, 388.5, 516.0, 473.3), "Q3(a)(v) structure of C"),
    "Q5_ans-fii":  (17, (114.0, 434.6, 236.2, 497.0), "Q5(f)(ii) structure of E (first)"),
    "Q5_ans-fii2": (17, (249.1, 434.6, 354.8, 497.0), "Q5(f)(ii) structure of E (second)"),
    "Q5_ans-g":    (18, (113.4, 440.0, 190.7, 509.7), "Q5(g) pyrrole F"),
    "Q5_ans-g2":   (18, (113.4, 522.2, 248.2, 643.4), "Q5(g) pyrrole G"),
}
# Pictures that fill their yellow rectangle edge to edge and sit against a table border / the next word: cut exactly on the
# rectangle (no margin), so their ink touching the region edge is expected and allowed.
FILLED = {"Q2_ans-ci", "Q5_ans-fii", "Q5_ans-g", "Q5_ans-g2"}
TICKS = {"[1]", "[", "1]", "]", "✓", "√", "", "[✓]", "[√]", "[2]", "[3]"}
sizes = []


def is_red(c):
    r, g, b = (c >> 16) & 255, (c >> 8) & 255, c & 255
    return r > 200 and g < 60 and b < 60


def finish(key, im, desc, pt_per_px, allow_touch=False):
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    assert bb, key
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2, bb[3] >= im.height - 2)) if t]
    if allow_touch:
        pass
    elif os.environ.get("MI_DEBUG"):
        print(key, "touches", edges or "none")
    else:
        assert not edges, "%s: ink touches the region edge (%s)" % (key, edges)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "MI_H2_P2_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * pt_per_px), round(im.height * pt_per_px)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))


for key, (pno, box, desc) in FIGS.items():
    pg = d[pno]
    PAD = 0.0 if key in FILLED else PAD0
    clip = pymupdf.Rect(*box) + (-PAD, -PAD, PAD, PAD)
    pix = pg.get_pixmap(clip=clip, dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    a = np.array(im).astype(int)
    a[..., 2] = np.maximum(a[..., 2], np.minimum(a[..., 0], a[..., 1]))      # un-highlight
    im = Image.fromarray(a.astype("uint8"))
    dr = ImageDraw.Draw(im)
    s = DPI / 72.0
    nm = 0
    for b in pg.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            for sp in ln["spans"]:
                if is_red(sp["color"]) and sp["text"].strip() in TICKS and pymupdf.Rect(sp["bbox"]).intersects(clip):
                    x0, y0, x1, y1 = sp["bbox"]
                    dr.rectangle([(x0 - 1 - clip.x0) * s, (y0 - 1 - clip.y0) * s, (x1 + 1 - clip.x0) * s, (y1 + 1 - clip.y0) * s],
                                 fill=(255, 255, 255))
                    nm += 1
    print("  %s: %d red tick(s) whited out" % (key, nm))
    finish(key, im, desc, 72.0 / DPI, key in FILLED)

# ---- Q4(g)(ii) Fig. 4.2 with the NH3 curve: the school's raster as it is ----
with zipfile.ZipFile(docx) as z:
    raw = Image.open(io.BytesIO(z.read("word/media/image12.png"))).convert("RGB")
assert raw.size == (1124, 615), raw.size
pdfimg = [i for i in d[14].get_image_info() if i["width"] == 801 and i["height"] == 438]
assert len(pdfimg) == 1
pw = pdfimg[0]["bbox"][2] - pdfimg[0]["bbox"][0]
finish("Q4_ans-gii", raw, "Q4(g)(ii) Fig. 4.2 with the NH3 curve (school raster)", pw / raw.width)

with open("%s/sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
