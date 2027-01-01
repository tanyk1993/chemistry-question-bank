"""TMJC 2024 H2 P2 answer snips. usage: python3 -I ingest/crop_tmjc24_p2_answers.py <answer.pdf> <outdir>
400 dpi, marks and side notes whited out, trimmed to ink, 12 px border; reports a region edge touching ink.
"stryene" -> "styrene" and "Makovnikov's" -> "Markovnikov's" retyped in the Q5(d) scheme.
Writes sizes.json (path, w, h in pt, desc)."""
import json, sys, pymupdf
from PIL import Image, ImageDraw, ImageFont, ImageOps
S = 595.32 / 579.0     # boxes below were read off a page render 579 px wide
# slot: (page, [pieces], white-out rects (same px), description)
BOXES = {
    "Q1_ans-ciii": (3, [(121, 486, 502, 642)], [(309, 484, 314, 645)], "d orbitals"),
    "Q1_ans-d":    (4, [(205, 470, 353, 597)], [], "chromium(III) picolinate"),
    "Q3_ans-a":    (10, [(108, 368, 490, 602)], [], "mechanism steps 2 and 3"),
    "Q3_ans-bi":   (11, [(315, 336, 515, 392)], [], "product from butanone"),
    "Q3_ans-ci":   (12, [(116, 254, 192, 340)], [], "compound J"),
    "Q3_ans-ciii": (12, [(114, 540, 340, 633)], [], "dinitrophenols"),
    "Q3_ans-dii":  (13, [(137, 382, 276, 441)], [], "species at pH 6"),
    "Q3_ans-dii2": (13, [(390, 500, 495, 545)], [], "zwitterion of glutamic acid"),
    "Q3_ans-e":    (14, [(82, 97, 168, 154), (409, 93, 511, 155)], [], "displayed formulae of K and L"),
    "Q4_ans-aiii": (16, [(117, 278, 297, 317)], [], "dot-and-cross of CaC2"),
    "Q5_ans-bi":   (21, [(117, 247, 480, 366)], [], "monochlorinated isomers A, B, C"),
    "Q5_ans-bii":  (22, [(111, 68, 524, 242)], [], "ratio table"),
    "Q5_ans-cii":  (24, [(143, 180, 447, 308)], [], "compound B"),
    "Q5_ans-d":    (25, [(38, 66, 550, 278)], [(415, 184, 548, 245)], "synthesis scheme"),
}
RETYPE = {"Q5_ans-d": [((112, 113, 158, 127), "styrene", "#0000ff", True),
                       ((40, 170, 124, 182), "(Markovnikov's Rule)", "#008000", False)]}
doc = pymupdf.open(sys.argv[1])
for pg in sorted({b[0] for b in BOXES.values()}):
    p = doc[pg - 1]
    for w in ["[1]", "[2]", "[3]"]:
        for r in p.search_for(w):
            p.add_redact_annot(r, fill=(1, 1, 1))
    p.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
Z = 400 / 72 * S
bad, sizes = [], []
for slot, (pg, pieces, masks, desc) in BOXES.items():
    parts = []
    for box in pieces:
        pix = doc[pg - 1].get_pixmap(dpi=400, clip=pymupdf.Rect(*(v * S for v in box)))
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        d = ImageDraw.Draw(im)
        for m in masks:
            d.rectangle((round((m[0]-box[0])*Z), round((m[1]-box[1])*Z),
                         round((m[2]-box[0])*Z), round((m[3]-box[1])*Z)), fill="white")
        for (r, text, colour, centre) in RETYPE.get(slot, []):
            x0, y0, x1, y1 = (round((r[0]-box[0])*Z), round((r[1]-box[1])*Z),
                              round((r[2]-box[0])*Z), round((r[3]-box[1])*Z))
            d.rectangle((x0, y0, x1, y1), fill="white")
            size = round((y1 - y0) * (0.80 if centre else 0.72))
            f = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", size)
            x = (x0 + x1 - f.getlength(text)) / 2 if centre else x1 - f.getlength(text)
            d.text((x, (y0 + y1) / 2), text, font=f, fill=colour, anchor="lm")
        ink = ImageOps.invert(im.convert("L")).point(lambda v: 255 if v > 40 else 0)
        bb = ink.getbbox()
        if bb[0] <= 0 or bb[1] <= 0 or bb[2] >= im.width or bb[3] >= im.height:
            bad.append((slot, bb, im.size))
        parts.append(im.crop(bb))
    if len(parts) > 1:      # K and L side by side, labelled
        gap = 220
        f = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 60)
        h = max(p.height for p in parts)
        im = Image.new("RGB", (sum(p.width for p in parts) + gap, h + 90), "white")
        d, x = ImageDraw.Draw(im), 0
        for p, lab in zip(parts, "KL"):
            im.paste(p, (x, (h - p.height) // 2))
            d.text((x + p.width / 2, h + 55), lab, font=f, fill="black", anchor="mm")
            x += p.width + gap
        parts = [im]
    out = ImageOps.expand(parts[0], 12, "white")
    q, a = slot.split("_", 1)
    name = f"TMJC_H2_P2_{q}_{a}_2024.png"
    out.save(f"{sys.argv[2]}/{name}")
    w, h = round(out.width / 400 * 72), round(out.height / 400 * 72)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(slot, out.size, w, h)
json.dump(sizes, open(f"{sys.argv[2]}/sizes.json", "w"), indent=1)
print("edge ink", bad)
