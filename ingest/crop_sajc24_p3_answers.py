"""SAJC 2024 H2 P3 answer snips. usage: python3 -m ingest.crop_sajc24_p3_answers <answer.pdf> <outdir>
400 dpi, "[1]"/"[2]" mark text whited out, trimmed to ink, 12 px border; reports a region edge touching ink.
Two composites: Q3_ans-bv (school's trans/cis drawings re-ordered to cis, trans as on the question diagram) and
Q4_ans-bii (the scheme runs over a page break: t-butylbenzene from p17 set under the last arrow).
Q6_ans-cii is NOT cut here: the user supplied his own H-bond drawing (2026-12-28), used as given (edges trimmed);
he does not penalise the H-bond angle.
Writes sizes.json (printed pt)."""
import json
import sys
import pymupdf
from PIL import Image, ImageOps

# boxes in px of a 75 dpi page render; (page, x0, y0, x1, y1)
BOXES = {
    "Q1_ans-bii":  (3, 135, 180, 535, 339.5),
    "Q2_ans-aiv":  (5, 135, 317, 535, 378),
    "Q2_ans-biv":  (6, 135, 521.2, 222, 547),
    "Q4_ans-aii":  (14, 135, 449, 535, 650),
    "Q4_ans-aiii": (15, 134, 76, 460, 478),
    "Q4_ans-biii": (17, 135, 299, 535, 408),
    "Q5_ans-biii": (20, 137, 598, 196, 652),
    "Q5_ans-ciii": (22, 139, 77, 224, 156),
    "Q5_ans-cv":   (22, 142, 485, 366, 610),
    "Q6_ans-aii":  (23, 139, 317, 250, 360),
    "Q6_ans-aiii": (23, 139, 592, 420, 732),
    "Q6_ans-bii":  (24, 139, 630, 252, 674),
    "Q6_ans-ciii": (26, 139, 462, 350, 553),
    "Q6_ans-civ":  (27, 138, 76, 270, 188),
}
PARTS = {
    "bv_cis":   (11, 317, 499, 478, 642),
    "bv_trans": (11, 138, 499, 310, 642),
    "bii_top":  (16, 135, 566, 535, 706),
    "bii_prod": (17, 450, 76, 535, 190),
}
doc = pymupdf.open(sys.argv[1])
for pg in {b[0] for b in list(BOXES.values()) + list(PARTS.values())}:
    p = doc[pg - 1]
    for t in ("[1]", "[2]"):
        for r in p.search_for(t):
            p.add_redact_annot(r, fill=(1, 1, 1))
    p.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)

bad = []


def cut(name, spec):
    pg, *px = spec
    pix = doc[pg - 1].get_pixmap(dpi=400, clip=pymupdf.Rect(*[v * 0.96 for v in px]))
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    ink = ImageOps.invert(im.convert("L")).point(lambda v: 255 if v > 40 else 0)
    bb = ink.getbbox()
    if bb[0] <= 0 or bb[1] <= 0 or bb[2] >= im.width or bb[3] >= im.height:
        bad.append((name, bb, im.size))
    return im.crop(bb)


# the bold "[1]" under the Q2(a)(iv) mechanism is not found by search_for; white it out by position
doc[4].add_redact_annot(pymupdf.Rect(*[v * 0.96 for v in (500, 366, 540, 382)]), fill=(1, 1, 1))
doc[4].apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)

out = {k: cut(k, v) for k, v in BOXES.items()}
part = {k: cut(k, v) for k, v in PARTS.items()}

c, t = part["bv_cis"], part["bv_trans"]
im = Image.new("RGB", (c.width + 160 + t.width, max(c.height, t.height)), "white")
im.paste(c, (0, 0))
im.paste(t, (c.width + 160, 0))
out["Q3_ans-bv"] = im

top, prod = part["bii_top"], part["bii_prod"]
# the down arrow is the right-most ink in the bottom strip of the scheme
strip = ImageOps.invert(top.crop((0, top.height - 60, top.width, top.height)).convert("L")).point(lambda v: 255 if v > 40 else 0)
sb = strip.getbbox()
ax = (sb[0] + sb[2]) // 2
x = ax - prod.width // 2
w = max(top.width, x + prod.width)
im = Image.new("RGB", (w, top.height + 40 + prod.height), "white")
im.paste(top, (0, 0))
im.paste(prod, (x, top.height + 40))
out["Q4_ans-bii"] = im

sizes = []
for slot, im in out.items():
    q, a = slot.split("_", 1)
    name = f"SAJC_H2_P3_{q}_{a}_2024.png"
    im = ImageOps.expand(im, 12, "white")
    im.save(f"{sys.argv[2]}/{name}")
    sizes.append({"path": name, "w": round(im.width / 400 * 72), "h": round(im.height / 400 * 72), "desc": f"{q} {a}"})
json.dump(sizes, open(f"{sys.argv[2]}/sizes.json", "w"), indent=1)
for s in sizes:
    print(s["path"], s["w"], s["h"])
print(len(sizes), "snips; edge ink", bad)
