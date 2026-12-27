"""SAJC 2024 H2 P2 answer snips. usage: python3 -m ingest.crop_sajc24_p2_answers <answer.pdf> <outdir>
400 dpi, "[1]" mark text whited out, trimmed to ink, 12 px border; reports a region edge touching ink."""
import sys, pymupdf
from PIL import Image, ImageOps
BOXES = {  # slot: (page, x0, y0, x1, y1) in pt
    "Q3_ans-aiv": (8, 130, 492, 533, 658),
    "Q4_ans-e":   (11, 100, 151, 178, 212),
    "Q4_ans-f1":  (11, 140, 358, 220, 424),
    "Q4_ans-f2":  (11, 310, 358, 402, 424),
    "Q4_ans-h":   (11, 100, 640, 332, 712),
    "Q5_ans-biii": (14, 134, 418, 326, 506),
    "Q5_ans-diii": (17, 170, 334, 450, 500),
}
doc = pymupdf.open(sys.argv[1])
for pg in {b[0] for b in BOXES.values()}:
    p = doc[pg - 1]
    for r in p.search_for("[1]"):
        p.add_redact_annot(r, fill=(1, 1, 1))
    p.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                       graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
bad = []
for slot, (pg, *box) in BOXES.items():
    pix = doc[pg - 1].get_pixmap(dpi=400, clip=pymupdf.Rect(box))
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    ink = ImageOps.invert(im.convert("L")).point(lambda v: 255 if v > 40 else 0)
    bb = ink.getbbox()
    if bb[0] <= 0 or bb[1] <= 0 or bb[2] >= im.width or bb[3] >= im.height:
        bad.append((slot, bb, im.size))
    out = ImageOps.expand(im.crop(bb), 12, "white")
    q, a = slot.split("_", 1)
    out.save(f"{sys.argv[2]}/SAJC_H2_P2_{q}_{a}_2024.png")
    print(slot, out.size, round((out.width) / 400 * 72))
print("edge ink", bad)
