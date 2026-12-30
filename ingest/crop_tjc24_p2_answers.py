"""TJC 2024 H2 P2 answer snips. usage: python3 -I ingest/crop_tjc24_p2_answers.py <answer.pdf> <outdir>
400 dpi, mark and label text whited out, trimmed to ink, 12 px border; reports a region edge touching ink.
Writes sizes.json (path, w, h in pt, desc)."""
import json, sys, pymupdf
from PIL import Image, ImageDraw, ImageFont, ImageOps
S = 595.3 / 826.0     # boxes below were read off a page render 826 px wide
BOXES = {  # slot: (page, x0, y0, x1, y1, description, extra strings to white out)
    "Q1_ans-bi":   (3, 200, 90, 480, 215, "barium metallic lattice", []),
    "Q2_ans-bi":   (6, 190, 440, 325, 491, "FO2- with a double bond", []),
    "Q2_ans-bi2":  (6, 190, 515, 325, 564, "FO2- with a dative bond", []),
    "Q2_ans-bii":  (6, 185, 642, 356, 764, "ClO3- shape", []),
    "Q3_ans-bii":  (10, 176, 244, 767, 621, "reaction pathway diagram", []),
    "Q3_ans-biii": (10, 190, 768, 745, 978, "energy cycle", []),
    "Q3_ans-dii":  (12, 296, 128, 539, 294, "compound P", ["Compound P:"]),
    "Q4_ans-av":   (14, 186, 252, 730, 510, "d orbitals", []),
    "Q4_ans-avi":  (14, 186, 678, 394, 812, "[Fe(H2O)5(SCN)]2+", []),
    "Q4_ans-ci":   (16, 196, 908, 356, 1074, "salicylate intramolecular H-bond", []),
    "Q5_ans-aiii": (19, 360, 156, 510, 358, "diacylated product", ["with phenylamine to form", "reducing"]),
    "Q5_ans-bi":   (19, 200, 935, 305, 1062, "compound P", []),
    "Q5_ans-c":    (20, 200, 392, 265, 532, "compound Q", ["Q is"]),
    "Q5_ans-c2":   (20, 290, 636, 630, 798, "mechanism forming Q", []),
}
doc = pymupdf.open(sys.argv[1])
def rect(b): return pymupdf.Rect(*(v * S for v in b[1:5]))
for pg in sorted({b[0] for b in BOXES.values()}):
    p = doc[pg - 1]
    words = ["[1]", "[2]"] + [w for b in BOXES.values() if b[0] == pg for w in b[6]]
    for w in words:
        for r in p.search_for(w):
            p.add_redact_annot(r, fill=(1, 1, 1))
    p.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
bad, sizes = [], []
for slot, b in BOXES.items():
    pix = doc[b[0] - 1].get_pixmap(dpi=400, clip=rect(b))
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    ink = ImageOps.invert(im.convert("L")).point(lambda v: 255 if v > 40 else 0)
    bb = ink.getbbox()
    if bb[0] <= 0 or bb[1] <= 0 or bb[2] >= im.width or bb[3] >= im.height:
        bad.append((slot, bb, im.size))
    out = ImageOps.expand(im.crop(bb), 12, "white")
    q, a = slot.split("_", 1)
    name = f"TJC_H2_P2_{q}_{a}_2024.png"
    if slot == "Q1_ans-bi":  # stray mark in the school's picture, top-left corner
        out.paste((255, 255, 255), (0, 0, 80, 72))
    if slot == "Q4_ans-avi":  # user ruling: the ligand is N-bonded, so the school's "SCN" is relabelled "NCS", N over the bond
        d = ImageDraw.Draw(out)
        d.rectangle((225, 18, 375, 83), fill="white")
        font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 69)
        d.text((344 - font.getlength("N") / 2, 75), "NCS", font=font, fill="black", anchor="ls")
    out.save(f"{sys.argv[2]}/{name}")
    w, h = round(out.width / 400 * 72), round(out.height / 400 * 72)
    sizes.append({"path": name, "w": w, "h": h, "desc": b[5]})
    print(slot, out.size, w, h)
json.dump(sizes, open(f"{sys.argv[2]}/sizes.json", "w"), indent=1)
print("edge ink", bad)
