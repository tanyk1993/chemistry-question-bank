"""NYJC 2024 H2 P1 (9729/01, 30 MCQ): prepare the question paper for the
table-shape adapter `questions.py`.

SHAPE. One Word table per question (body-level `w:tbl`, 2+ columns), but
Word supplies the numbers from list numbering, so the document text has no
digit where `questions.QNUM_RE` looks for one:
  * row 0, cell 0 of each question table is an empty `w:numPr` paragraph
    (the printed question number);
  * row-style options ("A 2.12  B 2.70 ...", "A 1, 2 and 3 ...") carry their
    letters as `w:numPr` paragraphs in the letter cells (empty text).
Typed option letters (A/B/C/D in plain text) also occur and are left alone.

WHAT THIS DOES (on a COPY of the unzipped docx; the original is untouched):
  1. Walk the body-level tables in order; a table whose row 0 cell 0 is an
     empty numPr paragraph is a question: type "N" in (N = 1, 2, ... in order)
     and drop that numPr.
  2. Inside a question table, the empty numPr paragraphs below row 0 are the
     option letters (one row of four, or one per row): type A, B, C, D in
     document order and drop their numPr.
It REFUSES (raises) unless exactly 30 question tables are found and every
auto-lettered question has exactly four auto letters.

usage: python3 -m ingest.nyjc24_p1_prep <unz_dir> <unz_prep_dir>
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

from lxml import etree

from .oxml import NS

W = "{%s}" % NS["w"]
EXPECTED = 30


def _text(el):
    return "".join(el.itertext()).strip()


def _type_into(p, s):
    """Remove p's numPr and type `s` as its first run."""
    ppr = p.find("w:pPr", NS)
    if ppr is not None:
        npr = ppr.find("w:numPr", NS)
        if npr is not None:
            ppr.remove(npr)
    run = etree.Element(W + "r")
    t = etree.SubElement(run, W + "t")
    t.text = s
    p.insert(list(p).index(ppr) + 1 if ppr is not None else 0, run)


def _auto_paras(tc):
    return [p for p in tc.findall("w:p", NS)
            if p.find("w:pPr/w:numPr", NS) is not None and not _text(p)]


def prep(unz_dir, out_dir):
    unz_dir, out_dir = Path(unz_dir), Path(out_dir)
    if out_dir.exists():
        shutil.rmtree(out_dir)
    shutil.copytree(unz_dir, out_dir)
    doc = out_dir / "word" / "document.xml"
    tree = etree.parse(str(doc))
    body = tree.getroot().find("w:body", NS)
    n, letters = 0, 0
    for tbl in body.findall("w:tbl", NS):
        rows = tbl.findall("w:tr", NS)
        c0 = rows[0].findall("w:tc", NS)
        if len(c0) < 2:
            continue
        auto = _auto_paras(c0[0])
        if not auto or _text(c0[0]):
            continue
        n += 1
        _type_into(auto[0], str(n))
        autos = [a for tr in rows[1:] for tc in tr.findall("w:tc", NS)
                 for a in _auto_paras(tc)]
        if autos:
            if len(autos) != 4:
                raise SystemExit("Q%d: %d auto option letters, expected 4"
                                 % (n, len(autos)))
            for p, L in zip(autos, "ABCD"):
                _type_into(p, L)
                letters += 1
    if n != EXPECTED:
        raise SystemExit("found %d question tables, expected %d" % (n, EXPECTED))
    tree.write(str(doc), xml_declaration=True, encoding="UTF-8", standalone=True)
    return n, letters


if __name__ == "__main__":
    n, letters = prep(sys.argv[1], sys.argv[2])
    print("question numbers typed: %d; auto option letters typed: %d" % (n, letters))
