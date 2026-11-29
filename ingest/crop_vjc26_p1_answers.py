"""VJC 2026 H2 P1: crop the answer-side figures (Claude's snips, at the user's request).

SOURCE: the school's 4-page "Suggested Answers" Word PDF (and its docx twin). The
solutions are typed in the paper's own text; only drawn structures / diagrams are snipped.

  Q2  ans-1  the five 3d orbitals picture (the docx's own 660x425 bitmap, NOT the PDF's
             279x179 downsample)
  Q11 ans-1  the Hess/energy cycle (CH4 + 2O2 -> C + 4H + 4O) with its bond-energy labels
  Q16 ans-1  compound J      ans-2  compound K        (typed table, structures in the cells)
  Q17 ans-1  2-methylpentane with the five H environments a-e labelled
  Q19 ans-1  2,3-dihydroxypropanal (chiral centre starred)   ans-2  1,3-dihydroxypropanone
      ans-3  R-C(=O)- fragment (inline)     ans-4  R-CH(OH)- fragment (inline)
  Q22 ans-1  compound R, pent-2-ene (the school's drawing has an extra carbon: hex-2-ene; the
             leftmost bond is removed, since P = 3-chloropentane (C5) -- user, 2026-11-29)
  Q24 ans-1  the carbocation intermediate     ans-2  T (the dibromide)
  Q25 ans-1  two repeat units (the school's BLUE circle is painted out)   ans-2  the monomer

Where the docx holds the drawing as an embedded EMF/PNG preview (every ChemDraw structure:
Q16 J/K, Q19, Q22, Q24, Q25), the PNG is rendered from THAT (EMF -> SVG by LibreOffice, 400 dpi,
trimmed): crisp, and free of the school's blue circle at Q25. Q11 (a shape drawing) and Q17 (the
a-e labels are text boxes over the structure) are cropped from the PDF. The printed width of
every figure is always measured on the PDF region. Regions are PDF points (page index 0-based);
400 dpi, trimmed to ink, 12 px white border; ink touching the region edge is refused.

usage: python3 -m ingest.crop_vjc26_p1_answers <ans.pdf> <ans_docx_media_dir> <outdir>
(the media dir is word/media of the unzipped answers docx)
Writes the PNGs plus answer_sizes.json (printed widths, for gen_image_sizes).
"""
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile

import pymupdf
from PIL import Image, ImageChops

DPI = 400
d = pymupdf.open(sys.argv[1])
media = sys.argv[2]
out = sys.argv[3]

# stem -> (page, box, description, paint-out-blue)
# stem -> (page, box, description, paint-out-blue, source image in the docx or None)
FIGS = {
    "Q11_ans-1": (1, (58.0, 368.0, 268.0, 496.0), "Q11 energy cycle", False, None),
    "Q16_ans-1": (1, (323.0, 641.3, 437.0, 674.3), "Q16 compound J", False, "image2.png"),
    "Q16_ans-2": (1, (441.5, 641.3, 543.5, 674.3), "Q16 compound K", False, "image3.emf"),
    "Q17_ans-1": (2, (62.0, 50.0, 232.0, 146.0), "Q17 2-methylpentane, H types a-e", False, None),
    "Q19_ans-1": (2, (57.0, 448.0, 128.0, 481.0), "Q19 2,3-dihydroxypropanal", False, "image5.emf"),
    "Q19_ans-2": (2, (185.0, 448.0, 262.0, 483.0), "Q19 1,3-dihydroxypropanone", False, "image6.emf"),
    "Q19_ans-3": (2, (57.0, 690.0, 90.0, 729.0), "Q19 R-C(=O)- fragment", False, "image7.emf"),
    "Q19_ans-4": (2, (110.0, 690.0, 139.0, 729.0), "Q19 R-CH(OH)- fragment", False, "image8.emf"),
    "Q22_ans-1": (2, (478.0, 507.0, 556.0, 527.0), "Q22 compound R", False, "image9.emf"),
    "Q24_ans-1": (3, (57.0, 149.3, 128.0, 197.8), "Q24 carbocation intermediate", False, "image10.emf"),
    "Q24_ans-2": (3, (148.0, 149.3, 216.0, 197.8), "Q24 compound T", False, "image11.emf"),
    "Q25_ans-1": (3, (57.0, 339.5, 138.0, 415.0), "Q25 two repeat units (circle removed)", True, "image12.emf"),
    "Q25_ans-2": (3, (57.0, 486.5, 98.0, 566.0), "Q25 the monomer", False, "image13.emf"),
}
# a replaced snip gets a NEW file name (Supabase storage caches the old one); the slot stays ans-1
RENAMED = {"Q22_ans-1": "Q22_ans-1b"}
sizes = []

# Q11: the "2BE(C=O) + 4BE(O-H)" label sits on the school's arrow; move it right (user, 2026-11-29)
LABEL_SHIFT = 9.0
_pg = d[1]
_spans = [sp for b in _pg.get_text("dict")["blocks"] for ln in b.get("lines", []) for sp in ln["spans"]
          if sp["text"].startswith(("2BE(C=O)", "4BE(O–H)")) and 440 < sp["bbox"][1] < 470]
assert len(_spans) == 2, _spans
for sp in _spans:
    _pg.add_redact_annot(pymupdf.Rect(sp["bbox"]), fill=False)
_pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
for sp in _spans:
    _pg.insert_text((sp["origin"][0] + LABEL_SHIFT, sp["origin"][1]), sp["text"].rstrip(),
                    fontname="lib", fontfile="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
                    fontsize=sp["size"])      # Liberation Sans = Arial metrics, and has the en dash


# Q11: the lower-right arrow's tip touches "4H(g)": redraw it 7 pt shorter (user, 2026-11-29)
_pg.add_redact_annot(pymupdf.Rect(162.0, 431.6, 184.1, 473.0), fill=False)
_pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED,
                     text=pymupdf.PDF_REDACT_TEXT_NONE)
_tail, _tip = pymupdf.Point(183.8, 432.0), pymupdf.Point(166.8, 469.5)
_u = (_tail - _tip) / abs(_tail - _tip)
_base = _tip + _u * 6.0
_n = pymupdf.Point(_u.y, -_u.x)
_sh = _pg.new_shape()
_sh.draw_line(_tail, _base)
_sh.finish(color=(0, 0, 0), width=1.0)
_sh.draw_polyline([_tip, _base + _n * 2.3, _base - _n * 2.3, _tip])
_sh.finish(color=(0, 0, 0), fill=(0, 0, 0), width=0.2, closePath=True)
_sh.commit()


def trim(im):
    """ink bbox (bitmap noise near white ignored)"""
    return ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L").point(
        lambda v: 255 if v > 24 else 0).getbbox()


def flat(path):
    """a docx bitmap flattened onto white (palette PNGs carry transparency)"""
    rgba = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
    return Image.alpha_composite(bg, rgba).convert("RGB")


def pad(im, key):
    bb = trim(im)
    assert bb, key
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    return im, o


def patch_svg(fn, svg):
    """Q19 ans-1 (image5.emf, 2,3-dihydroxypropanal): the school's C=O pair ends INSIDE the O and is
    off-centre on it. Redraw it as two parallel bonds about the C->O axis, stopping short of the O
    (user, 2026-11-29). Everything else in the drawing is untouched."""
    if fn == "image9.emf":
        # drop the leftmost bond (and its two round-cap blobs): hex-2-ene -> pent-2-ene
        m = re.search(r'<path fill="none" stroke="rgb\(0,0,0\)" stroke-width="15" stroke-linejoin="miter" '
                      r'd="M 10021,14631 L 9724,14800"/>\s*<path[^>]*/>\s*<path[^>]*/>\s*', svg)
        assert m
        return svg.replace(m.group(0), "", 1)
    if fn != "image5.emf":
        return svg
    import math
    for d in ("M 11215,14577 L 11010,14927", "M 11149,14539 L 10973,14839"):
        m = re.search(r'<path fill="none" stroke="rgb\(0,0,0\)" stroke-width="17" stroke-linejoin="miter" d="%s"/>'
                      r'\s*<path fill="rgb\(0,0,0\)" stroke="none" d="[^"]*"/>\s*<path fill="rgb\(0,0,0\)" stroke="none" d="[^"]*"/>' % d, svg)
        assert m, d
        svg = svg.replace(m.group(0), "", 1)
    cx, cy = 10999.0, 14932.0          # the carbonyl carbon
    ox, oy = 11243.0, 14543.0          # centre of the O label
    L = math.hypot(ox - cx, oy - cy)
    ux, uy = (ox - cx) / L, (oy - cy) / L
    nx, ny = -uy, ux
    end = L - 135.0
    new = ""
    for off in (-38.0, 38.0):
        x0, y0 = cx + nx * off + ux * 10, cy + ny * off + uy * 10
        x1, y1 = cx + nx * off + ux * end, cy + ny * off + uy * end
        new += ('<path fill="none" stroke="rgb(0,0,0)" stroke-width="17" stroke-linecap="round" '
                'd="M %.0f,%.0f L %.0f,%.0f"/>\n' % (x0, y0, x1, y1))
    anchor = '<text class="SVGTextShape"><tspan class="TextParagraph"><tspan class="TextPosition" x="11143" y="14645">'
    assert svg.count(anchor) == 1
    return svg.replace(anchor, new + anchor, 1)


def emf_to_png(fn, want_w_px):
    """EMF (the docx's ChemDraw preview) -> SVG by LibreOffice -> PNG un-trimmed, rendered so the
    drawing is want_w_px wide (= the printed width at 400 dpi)"""
    tmp = tempfile.mkdtemp()
    shutil.copy("%s/%s" % (media, fn), tmp)
    subprocess.run(["soffice", "--headless", "--convert-to", "svg", "--outdir", tmp, "%s/%s" % (tmp, fn)],
                   check=True, capture_output=True, timeout=120)
    svgp = "%s/%s" % (tmp, fn.replace(".emf", ".svg"))
    with open(svgp, encoding="utf-8") as fh:
        txt = fh.read()
    # scale from the school's ORIGINAL drawing, so a patched figure keeps the printed scale
    pg0 = pymupdf.open(svgp)[0]
    first = Image.open(io.BytesIO(pg0.get_pixmap(dpi=100).tobytes("png"))).convert("RGB")
    bb0 = trim(first)
    dpi = 100.0 * want_w_px / (bb0[2] - bb0[0])
    with open(svgp, "w", encoding="utf-8") as fh:
        fh.write(patch_svg(fn, txt))
    pg = pymupdf.open(svgp)[0]
    return Image.open(io.BytesIO(pg.get_pixmap(dpi=int(round(dpi))).tobytes("png"))).convert("RGB")


for key, (pno, box, desc, blue, srcfn) in FIGS.items():
    # 1. the printed size: ink inside the PDF region (the school's blue circle painted out)
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    if blue:
        px = im.load()
        for y in range(im.height):
            for x in range(im.width):
                r, g, b = px[x, y]
                if b > r + 15 and b > g + 8:
                    px[x, y] = (255, 255, 255)
    bb = trim(im)
    assert bb, key
    assert bb[0] > 2 and bb[1] > 2 and bb[2] < im.width - 2 and bb[3] < im.height - 2, (key, bb, im.size)
    w, h = round((bb[2] - bb[0]) * 72 / DPI), round((bb[3] - bb[1]) * 72 / DPI)
    # 2. the picture: the docx's own drawing where there is one, else the PDF crop
    if srcfn is None:
        _t, o = pad(im, key)
    elif srcfn.endswith(".png"):
        _t, o = pad(flat("%s/%s" % (media, srcfn)), key)
    else:
        _t, o = pad(emf_to_png(srcfn, bb[2] - bb[0]), key)
        w, h = round(_t.width * 72 / DPI), round(_t.height * 72 / DPI)    # patched drawings change size
    name = "VJC_H2_P1_%s_2026.png" % RENAMED.get(key, key)
    o.save("%s/%s" % (out, name))
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))

# Q2: the docx bitmap, kept at its own resolution (printed 210 x 135 pt in the PDF)
src = flat("%s/image1.png" % media)
name = "VJC_H2_P1_Q2_ans-1_2026.png"
src.save("%s/%s" % (out, name))
sizes.insert(0, {"path": name, "w": 210, "h": 135, "desc": "Q2 the 3d orbitals picture"})
print(name, src.size)

with open("%s/answer_sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
