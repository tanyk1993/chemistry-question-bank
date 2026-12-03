"""MI 2024 H2 P3: crop the 16 question-side diagram assets (Claude's snips, at the user's request; the user checks them and
uploads them to Supabase).

The Word PDF is the question paper WITH the school's answers painted in (blue 0000FF / 0000CC answers, red marks). Every region
below is cut from the question part of the page, clear of the answers. The one figure that has answer ink INSIDE it is the pair
of blank rate-concentration axes at 5(a)(iii): the school's blue answer lines are part of the two rasters, which are cleaned and
swapped into the page before rendering (clean_rate_axes); the navy data points of the 5(b) graph are question ink and are NOT touched.

  Q2  b      propanamide and the N-substituted amide (2(b))
      c      ethanoic acid, ethanol, phenol (2(c))
      d      buta-1,3-diene with its name label
      d2     products E and F with their labels
      dii    the two carbocation intermediates, "preferred intermediate" label inside the snip
  Q3  a      Fe(CO)5 reaction scheme, steps I-IV
      c      Fig. 3.1 electrolysis set-up (caption typed)
  Q4  a      3-step reaction scheme (radicals -> diester -> beta-keto ester -> cyclohexenone)
      bi     butanone -> 2,4-DNPH derivative
      bii    methylbenzene -> 2-methylphenyl ethanone
      c      Hofmann degradation example with the beta carbon labelled
      d      pH curve with points G, H, I (axis labels inside the snip)
  Q5  a      2-step E1 mechanism of the tertiary alkyl bromide
      a2     the generic rate equation, rate = k[alkyl bromide]^a[H2O]^b (one picture: the bracket holds a structure)
      aiii   blank rate-concentration axes for the alkyl bromide and for water (blue answer lines removed)
      b      second ionisation energies of J-N (axis label inside the snip)

NOT cropped (typed in the builder): the 2(e) aldehyde table, every caption.

Each region is in PDF points (page index 0-based). Each crop is rendered at 400 dpi, trimmed to its ink and given a 12 px white
border. A crop whose ink touches the region edge is refused (the box cut through something); MI_DEBUG=1 prints the touching edges.

usage (from the repo root): python3 -m ingest.crop_mi24_p3_questions <word.pdf> <outdir>
Writes the PNGs plus sizes.json (printed widths, for gen_image_sizes).
"""
import io
import json
import os
import sys

import numpy as np
import pymupdf
from PIL import Image, ImageChops

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]
os.makedirs(out, exist_ok=True)

# file stem -> (page index, (x0, y0, x1, y1) in pt, description)
FIGS = {
    "Q2_b":    (6,  (225.0, 92.0, 440.0, 150.0),  "Q2(b) propanamide and N-(3-methylbutan-2-yl)propanamide"),
    "Q2_c":    (6,  (220.0, 246.0, 445.0, 302.0), "Q2(c) ethanoic acid, ethanol, phenol"),
    "Q2_d":    (7,  (265.0, 116.0, 395.0, 218.0), "Q2(d) buta-1,3-diene (name label in the snip)"),
    "Q2_d2":   (7,  (190.0, 260.0, 470.0, 354.0), "Q2(d) products E and F"),
    "Q2_dii":  (7,  (205.0, 522.0, 475.0, 626.0), "Q2(d)(ii) two carbocation intermediates, preferred one labelled"),
    "Q3_a":    (10, (100.0, 125.0, 562.0, 362.0), "Q3(a) Fe(CO)5 reaction scheme, steps I-IV"),
    "Q3_c":    (12, (195.0, 124.0, 485.0, 262.0), "Q3(c) Fig. 3.1 electrolysis set-up, nickel and copper nails"),
    "Q4_a":    (14, (100.0, 145.0, 562.0, 264.0), "Q4(a) 3-step reaction scheme"),
    "Q4_bi":   (14, (122.0, 368.0, 470.0, 440.0), "Q4(b)(i) butanone to its 2,4-DNPH derivative"),
    "Q4_bii":  (14, (122.0, 505.0, 330.0, 574.0), "Q4(b)(ii) methylbenzene to 1-(2-methylphenyl)ethanone"),
    "Q4_c":    (15, (215.0, 100.0, 445.0, 166.0), "Q4(c) Hofmann degradation example, beta carbon labelled"),
    "Q4_d":    (16, (165.0, 120.0, 538.0, 388.0), "Q4(d) pH curve, points G, H, I"),
    "Q5_a":    (18, (170.0, 100.0, 492.0, 197.0), "Q5(a) 2-step E1 mechanism of the tertiary alkyl bromide"),
    "Q5_a2":   (18, (255.0, 222.0, 410.0, 293.0), "Q5(a) generic rate equation"),
    "Q5_aiii": (18, (115.0, 490.0, 458.0, 626.0), "Q5(a)(iii) blank rate-concentration axes"),
    "Q5_b":    (19, (165.0, 99.0, 540.0, 290.0),  "Q5(b) second ionisation energies of J to N"),
}
sizes = []


def finish(key, im, desc):
    """Trim to ink, refuse a crop touching its edge, add the 12 px border, write the PNG and record the printed size."""
    bb = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    assert bb, key
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2, bb[3] >= im.height - 2)) if t]
    if os.environ.get("MI_DEBUG"):
        print(key, "touches", edges or "none")
    else:
        assert not edges, "%s: ink touches the region edge (%s), widen/narrow it" % (key, edges)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "MI_H2_P3_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72 / DPI), round(im.height * 72 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))


def clean_rate_axes(xref, ycols, xrows):
    """5(a)(iii): the two blank rate-concentration axes are rasters (xref 116 = alkyl bromide, 117 = water) with the school's
    blue answer line baked in. The plot interior holds nothing but that line, so it is whitened outright (clear of the two
    arrowheads), and the axis pixels the line ran over (the origin corner, the y-axis crossing) are redrawn in the axis grey.
    The cleaned raster is swapped into the page, so the labels the PDF prints over it (0, [H2O], the bracketed structure)
    render as usual."""
    pix = pymupdf.Pixmap(d, xref)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3].copy()
    g = a.astype(int).mean(axis=2)
    top = min(np.nonzero(g[:, c] < 200)[0][0] for c in ycols)
    xend = max(np.nonzero(g[r] < 200)[0][-1] for r in xrows)
    AH = 14                                     # arrowhead length, px
    y0, y1, x0, x1 = top + AH, min(xrows), max(ycols) + 1, xend - AH
    a[y0:y1, x0:x1] = 255
    ai = a.astype(int)                          # coloured JPEG specks of the blue line outside the interior -> white
    a[(ai.max(axis=2) - ai.min(axis=2) > 15) & (ai.mean(axis=2) > 120)] = 255
    for c in ycols:                             # y-axis from below its arrowhead down to the x-axis
        a[y0:max(xrows) + 1, c] = np.median(a[top + AH:top + AH + 12, c], axis=0)
    for r in xrows:                             # x-axis from the y-axis to its arrowhead
        a[r, min(ycols):x1] = np.median(a[r, x1 - 12:x1], axis=0)
    return pymupdf.Pixmap(pymupdf.csRGB, pix.width, pix.height, a.tobytes(), False)


# 5(a)(iii): swap the cleaned axes into page 19 (index 18) before it is rendered.
d[18].replace_image(116, pixmap=clean_rate_axes(116, (46, 47), (115,)))
d[18].replace_image(117, pixmap=clean_rate_axes(117, (34, 35, 36), (108, 109)))


for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    finish(key, im, desc)

with open("%s/sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
