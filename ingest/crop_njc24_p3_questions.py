"""NJC 2024 H2 P3: crop the 15 question-side diagram assets (Claude's snips; the user checks them and uploads them to Supabase).

The Word PDF is the question paper WITH the school's answers in boxes (blue text, red marks); every region below is cut from the
question part of the page only, none of them overlaps an answer box.

  Q1  a      compound A (3-(hydroxymethyl)phenol)
      aii    reaction scheme A -> B -> C -> D, A -> E
      biii   Latimer diagram VO3- / VO2+ / V3+ (printed between (b)(iii) and (b)(iv), so it is (b)(iii)'s tail)
      c      vanadium redox battery
  Q2  a      Fig 2.1 benzene -> P -> Q -> R -> 4-nitrobenzoyl chloride (caption typed)
      b      Fig 2.2 two-step synthesis of procainamide (caption typed)
      bii    Fig 2.3 alternative synthesis (caption typed)
      c      procainamide with Na, Nb, Nc labelled
      d      hydrolysis of ethyl ethanoate (skeletal equation)
      ei     the same equation, reprinted before the (e) composition table
  Q3  a      Fig 3.1 electroplating set-up (caption typed)
  Q4  a      Table 4.1 (structures inside the table, so the whole table is snipped; caption typed)
      b      Fig 4.2 glycolic acid -> A -> B (caption typed)
      c      D with H2/Ni and NaBH4
NOT cropped (typed in the builder): Tables 2.1, 3.1, 3.2, 3.3, the 2(e) composition table, 5(c)(v) boiling-point table, captions.

Regions in PDF points (page index 0-based). 400 dpi, trimmed to ink, 12 px white border. A crop whose ink touches the region edge is
refused; NJC_DEBUG=1 prints the touching edges instead.
usage (from the repo root): python3 -I ingest/crop_njc24_p3_questions.py <word.pdf> <outdir>   (writes the PNGs + sizes.json)
"""
import io, json, os, sys
import pymupdf
from PIL import Image, ImageChops

DPI = 400
d = pymupdf.open(sys.argv[1])
out = sys.argv[2]
os.makedirs(out, exist_ok=True)

FIGS = {
    "Q1_a":    (1,  (245.0, 183.0, 365.0, 275.0), "Q1(a) compound A"),
    "Q1_aii":  (1,  (148.0, 352.0, 525.0, 542.0), "Q1(a)(ii) reaction scheme A to E"),
    "Q1_biii": (3,  (195.0, 250.0, 445.0, 312.0), "Q1(b) Latimer diagram for vanadium"),
    "Q1_c":    (5,  (163.0, 206.0, 482.0, 506.0), "Q1(c) vanadium redox battery"),
    "Q2_a":    (7,  (125.0, 102.0, 520.0, 207.5),  "Q2(a) Fig 2.1 benzene to 4-nitrobenzoyl chloride"),
    "Q2_b":    (8,  (105.0, 102.0, 538.0, 250.5), "Q2(b) Fig 2.2 synthesis of procainamide"),
    "Q2_bii":  (8,  (150.0, 337.5, 518.0, 485.5), "Q2(b)(ii) Fig 2.3 alternative synthesis of procainamide"),
    "Q2_c":    (9,  (235.0, 125.0, 405.0, 246.0), "Q2(c) procainamide, N atoms labelled"),
    "Q2_d":    (10, (160.0, 100.0, 480.0, 162.0), "Q2(d) hydrolysis of ethyl ethanoate"),
    "Q2_ei":   (11, (160.0, 254.5, 480.0, 309.5), "Q2(e) hydrolysis of ethyl ethanoate"),
    "Q3_a":    (13, (170.0, 131.0, 470.0, 316.0), "Q3(a) Fig 3.1 electroplating set-up"),
    "Q4_a":    (19, (130.0, 151.5, 520.0, 297.0), "Q4(a) Table 4.1 pKa of glycolic and ethanedioic acids"),
    "Q4_b":    (21, (120.0, 88.0, 515.0, 161.0),  "Q4(b) Fig 4.2 glycolic acid to A and B"),
    "Q4_c":    (23, (200.0, 118.0, 445.0, 228.0), "Q4(c) D with H2/Ni and NaBH4"),
}
MASKS = {}
sizes = []


def finish(key, im, desc):
    ink = Image.eval(im.convert("L"), lambda v: 255 if v < 235 else 0)       # near-white anti-alias haze is not ink
    bb = ink.getbbox()
    assert bb, key
    edges = [n for n, t in zip("LTRB", (bb[0] <= 2, bb[1] <= 2, bb[2] >= im.width - 2, bb[3] >= im.height - 2)) if t]
    if os.environ.get("NJC_DEBUG"):
        print(key, "touches", edges or "none")
    else:
        assert not edges, "%s: ink touches the region edge (%s), widen/narrow it" % (key, edges)
    im = im.crop(bb)
    o = Image.new("RGB", (im.width + 24, im.height + 24), (255, 255, 255))
    o.paste(im, (12, 12))
    name = "NJC_H2_P3_%s_2024.png" % key
    o.save("%s/%s" % (out, name))
    w, h = round(im.width * 72.0 / DPI), round(im.height * 72.0 / DPI)
    sizes.append({"path": name, "w": w, "h": h, "desc": desc})
    print(name, o.size, "printed approx %d x %d pt" % (w, h))


for key, (pno, box, desc) in FIGS.items():
    pix = d[pno].get_pixmap(clip=pymupdf.Rect(*box), dpi=DPI)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    k = DPI / 72.0
    for mx0, my0, mx1, my1 in MASKS.get(key, []):
        im.paste((255, 255, 255), (int((mx0 - box[0]) * k), int((my0 - box[1]) * k), int((mx1 - box[0]) * k) + 1, int((my1 - box[1]) * k) + 1))
    finish(key, im, desc)

with open("%s/sizes.json" % out, "w") as f:
    json.dump(sizes, f, indent=1)
