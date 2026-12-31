"""TMJC 2024 H2 P1 (9729/01): crop the question-side diagrams from the Word PDF.

Boxes are PDF points (page numbers 1-based). Option letters are excluded.
400 dpi, trimmed to ink, 12 px white border; refused if ink touches the box.

usage: python3 -I crop_tmjc24_p1_figures.py <word.pdf> <outdir>
"""
import io, json, os, sys
import pymupdf
from PIL import Image, ImageChops

DPI = 400
BOXES = {
    "Q5_A": (4, (76, 150, 288, 292)), "Q5_B": (4, (310, 149.5, 520, 292)),
    "Q5_C": (4, (76, 314, 288, 458)), "Q5_D": (4, (316, 314, 526, 458)),
    "Q7_A": (5, (70, 138, 290, 256)), "Q7_B": (5, (315, 138, 540, 256)),
    "Q7_C": (5, (70, 296, 290, 412)), "Q7_D": (5, (315, 297.5, 540, 412)),
    "Q13_optD": (8, (126, 282, 245, 340)),
    "Q16_A": (9, (170, 566, 260, 632)), "Q16_B": (9, (360, 566, 440, 644)),
    "Q16_C": (9, (170, 678, 260, 744)), "Q16_D": (9, (360, 678, 440, 752)),
    "Q17_stem1": (10, (135, 258, 465, 382)),
    "Q18_stem1": (11, (220, 106, 380, 184)),
    "Q18_A": (11, (125, 240, 290, 283)), "Q18_B": (11, (125, 285, 290, 345.5)),
    "Q18_C": (11, (125, 346, 290, 418)), "Q18_D": (11, (125, 422, 290, 519.5)),
    "Q20_stem1": (13, (190, 118, 420, 212)),
    "Q23_stem1": (16, (200, 108, 400, 220)),
    "Q25_stem1": (18, (100, 105, 510, 300)),
    "Q26_stem1": (19, (215, 86, 380, 157)),
}
for i, L in enumerate("ABCD"):
    y0 = 209.6 + 77.1 * i
    y1 = y0 + 75.3
    BOXES["Q26_opt%s1" % L] = (19, (133, y0, 331.8, y1))
    BOXES["Q26_opt%s2" % L] = (19, (334.2, y0, 517.8, y1))
BOXES["Q28_stem1"] = (21, (170, 132, 426, 294))

if __name__ == "__main__":
    d = pymupdf.open(sys.argv[1])
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    bad, sizes = [], {}
    for slot, (page, box) in BOXES.items():
        pix = d[page - 1].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        ink = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255)))
        bb = ink.convert("L").point(lambda v: 255 if v > 12 else 0).getbbox()
        assert bb, slot
        hit = "".join(s for s, h in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2, bb[3] >= im.height - 2)) if h)
        if hit:
            bad.append((slot, hit))
        im = im.crop(bb)
        o = Image.new("RGB", (im.width + 24, im.height + 24), "white")
        o.paste(im, (12, 12))
        name = "TMJC_H2_P1_%s_2024.png" % slot
        o.save(os.path.join(out, name))
        sizes[name] = [round(im.width * 72 / DPI), round(im.height * 72 / DPI)]
    json.dump(sizes, open(os.path.join(out, "..", "question_sizes.json"), "w"), indent=1)
    print(len(sizes), "crops; edge:", bad)
