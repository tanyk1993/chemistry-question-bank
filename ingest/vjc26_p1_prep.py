"""Prepare VJC 2026 H2 P1 (9476/01, 30 MCQ, paragraph-flow shape) for
`questions_flow.py`.

SHAPE (first seen: VJC 2026 H2 P1, 2026-11-29). Plain paragraphs, question
numbers typed and glued to the first word ("2The shape of ...", the usual flow
family); options either one-per-paragraph, tab-inline in one paragraph
("A2B3C4D5") or in a small table (Q1, Q3, Q11 data, Q16, Q24, Q27, Q29).

THE ONE DIFFERENCE: Q1's opening paragraph begins with a floating drawing run
(the +/- electric-field plates, whose text boxes hold "+", "1".."4") BEFORE the
typed number run. `questions_flow.QSTART` reads the paragraph text from the
start, so Q1 read as "+1234+12341A helium ion ..." and was never found; the
expected number then stayed at 1 and a later "1H2SO4, NH3" statement line
(Q6) was taken for question 1, giving a garbage split.

WHAT THIS DOES, on a COPY of the unzipped docx (the original is never touched):
for every body-level paragraph whose first drawing-bearing run comes BEFORE the
first run holding visible text outside any drawing, move that drawing-bearing
run to just after the LAST direct text run of the paragraph. A drawing anchored
to a paragraph keeps its page position, so nothing moves on the page; only the
order of the XML children changes. It REFUSES (raises) unless exactly one
paragraph needed the fix and that paragraph is the one that starts Q1.

Usage: python3 -m ingest.vjc26_p1_prep <src_unz_dir> <dst_unz_dir>
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

from lxml import etree

from .oxml import NS

W = "{%s}" % NS["w"]


def _own_text(r) -> str:
    """Visible text of a run, EXCLUDING anything inside a drawing/object/pict."""
    out = []
    for t in r.iter(W + "t"):
        anc = t.getparent()
        inside = False
        while anc is not None and anc is not r:
            if anc.tag in (W + "drawing", W + "object", W + "pict"):
                inside = True
                break
            anc = anc.getparent()
        if not inside:
            out.append(t.text or "")
    return "".join(out)


def _has_drawing(r) -> bool:
    return any(True for _ in r.iter(W + "drawing", W + "object", W + "pict"))


def prepare(src_unz, dst_unz):
    src_unz, dst_unz = Path(src_unz), Path(dst_unz)
    if dst_unz.exists():
        shutil.rmtree(dst_unz)
    shutil.copytree(src_unz, dst_unz)
    doc = dst_unz / "word" / "document.xml"
    tree = etree.parse(str(doc))
    body = tree.getroot().find("w:body", NS)
    report, fixed = [], []

    for i, p in enumerate(body.findall("w:p", NS)):
        runs = [c for c in p if c.tag == W + "r"]
        if not runs:
            continue
        first_text = next((k for k, r in enumerate(runs) if _own_text(r).strip()), None)
        first_draw = next((k for k, r in enumerate(runs) if _has_drawing(r)), None)
        if first_text is None or first_draw is None or first_draw > first_text:
            continue
        # only a drawing run that carries no visible text of its own
        lead = [r for r in runs[:first_text] if _has_drawing(r) and not _own_text(r).strip()]
        if not lead or len(lead) != len(runs[:first_text]):
            continue
        last_text_run = max(k for k, r in enumerate(runs) if _own_text(r).strip())
        anchor = runs[last_text_run]
        for r in reversed(lead):
            p.remove(r)
            anchor.addnext(r)
        txt = "".join(_own_text(r) for r in p.findall("w:r", NS))
        fixed.append((i, txt[:40]))
        report.append("moved %d leading drawing run(s) after the text in body paragraph %d (%r)"
                      % (len(lead), i, txt[:40]))

    if len(fixed) != 1 or not fixed[0][1].startswith("1A helium ion"):
        raise RuntimeError("expected exactly one paragraph (Q1) to need the fix, got %r" % fixed)
    tree.write(str(doc), xml_declaration=True, encoding="UTF-8", standalone=True)
    report.append("OK: Q1 paragraph now starts with its typed number")
    return report


if __name__ == "__main__":          # pragma: no cover
    for line in prepare(sys.argv[1], sys.argv[2]):
        print(line)
