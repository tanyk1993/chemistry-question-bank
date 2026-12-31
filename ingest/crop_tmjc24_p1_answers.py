"""TMJC 2024 H2 P1 (9729/01): crop the worked-solution diagrams from the Word PDF.

Boxes are PDF points (page numbers 1-based). Option letters are excluded.
400 dpi, trimmed to ink, 12 px white border; refused if ink touches the box.

usage: python3 -I crop_tmjc24_p1_answers.py <word.pdf> <outdir>
"""
import io, json, os, sys
import pymupdf
from PIL import Image, ImageChops

DPI = 400
BOXES = {
    "Q16_ans-1": (10, (95, 112, 500, 203)), "Q17_ans-1": (10, (95, 551, 510, 660)),
    "Q18_ans-1": (11, (72, 534, 360, 722)),
    "Q19_ans-1": (12, (95, 365, 340, 435)), "Q19_ans-2": (12, (100, 480, 500, 545)),
    "Q22_ans-1": (15, (114, 225, 520, 642)), "Q23_ans-1": (16, (60, 377, 295, 510)),
    "Q25_ans-1": (18, (100, 594, 370, 668)),
    "Q26_ans-1": (19, (115, 557, 320, 638)), "Q26_ans-2": (19, (114, 664, 500, 772)),
}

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
    json.dump(sizes, open(os.path.join(out, "..", "answer_sizes.json"), "w"), indent=1)
    print(len(sizes), "crops; edge:", bad)
