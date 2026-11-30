"""YIJC 2026 H2 P1 (9476/01, 30 MCQ): question-only copy of the "QP + suggested
answers in one docx" file, for `questions.py` (table shape).

SHAPE (first seen: YIJC 2026 H2 P1, 2026-11-30). Close to TJC 2026 P1 but:
  * ONE big 1-column-wide table holds Q1..Q21 as rows [number | content], option
    rows ['' | nested table], then a 1-cell "Answer: X ..." row and blank rows
    (some answer rows are followed by rows of answer drawings, so EVERYTHING
    from the first "Answer" row to the next question row is answer);
  * a 1-row "Answer key:" row (nested key table) sits at the top of the big
    table;
  * Q21's answer drawing is a separate 1-row table straight after the big table;
  * Q22..Q30 are a second table in the same shape;
  * body paragraphs after that are the answers' overflow / BLANK PAGE.

WHAT THIS DOES, on a COPY of the unzipped docx (the original is never touched):
  1. drop the "Answer key" row and any table whose text starts "Answer";
  2. split every table at each row whose first cell is a bare 1-2 digit number
     into one table per question;
  3. in each question table drop the first "Answer" row and every row after it;
  4. hoist nested option / statement tables into rows (`nested_cell_prep._hoist`);
  5. REFUSE unless the question numbers are exactly 1..30 and no question table
     still holds an "Answer" row.

Usage: python3 -m ingest.yijc26_p1_prep <src_unz_dir> <dst_unz_dir>
"""
from __future__ import annotations

import copy
import re
import shutil
import sys
from pathlib import Path

from lxml import etree

from .nested_cell_prep import _hoist
from .oxml import NS

W = "{%s}" % NS["w"]
_QNUM = re.compile(r"^\s*(\d{1,2})\s*$")
_ANS = re.compile(r"^\s*Answer")
EXPECTED = list(range(1, 31))


def _text(e) -> str:
    return "".join(e.itertext(W + "t")).strip()


def _cells(tr):
    return tr.findall("w:tc", NS)


def _first(tr) -> str:
    c = _cells(tr)
    return _text(c[0]) if c else ""


def prepare(src_unz, dst_unz):
    src_unz, dst_unz = Path(src_unz), Path(dst_unz)
    if dst_unz.exists():
        shutil.rmtree(dst_unz)
    shutil.copytree(src_unz, dst_unz)
    doc = dst_unz / "word" / "document.xml"
    tree = etree.parse(str(doc))
    body = tree.getroot().find("w:body", NS)
    report, found = [], []

    for tbl in list(body.findall("w:tbl", NS)):
        rows = tbl.findall("w:tr", NS)
        if not rows:
            continue
        # answer-only table (Q21's drawing)
        if _ANS.match(_text(rows[0])) and not any(_QNUM.match(_first(r)) for r in rows):
            body.remove(tbl)
            report.append("removed answer-only table (%d chars)" % len(_text(tbl)))
            continue
        # the answer-key row
        for r in rows:
            if _text(r).startswith("Answer key"):
                tbl.remove(r)
                report.append("removed the answer-key row")
        rows = tbl.findall("w:tr", NS)
        starts = [i for i, r in enumerate(rows) if _QNUM.match(_first(r))]
        if not starts:
            continue
        groups = [rows[s:(starts[n + 1] if n + 1 < len(starts) else len(rows))]
                  for n, s in enumerate(starts)]
        qnums = [int(_QNUM.match(_first(g[0])).group(1)) for g in groups]
        found.extend(qnums)
        report.append("table holds questions %s" % qnums)
        # leading non-question rows (none expected) are left alone
        prev = tbl
        for gi, g in enumerate(groups):
            # drop the first Answer row and everything after it in this group
            cut = next((k for k, r in enumerate(g) if _ANS.match(_text(r))), None)
            if cut is not None:
                for r in g[cut:]:
                    r.getparent().remove(r) if r.getparent() is not None else None
                report.append("Q%d: dropped %d answer row(s)" % (qnums[gi], len(g) - cut))
                g = g[:cut]
            if gi == 0:
                continue
            new = etree.Element(W + "tbl")
            for child in tbl:
                if child.tag in (W + "tblPr", W + "tblGrid"):
                    new.append(copy.deepcopy(child))
            for r in g:
                new.append(r)
            prev.addnext(new)
            prev = new

    # options / numbered statements are tables NESTED in the content cell: hoist
    # them into rows (the HCI 2024 P1 technique, `nested_cell_prep._hoist`)
    for tbl in body.findall("w:tbl", NS):
        rows = tbl.findall("w:tr", NS)
        if rows and _QNUM.match(_first(rows[0])):
            _hoist(tbl, report, _first(rows[0]))

    if sorted(found) != EXPECTED:
        raise RuntimeError("question numbers found %s, expected 1..30" % sorted(found))
    for tbl in body.findall("w:tbl", NS):
        rows = tbl.findall("w:tr", NS)
        if rows and _QNUM.match(_first(rows[0])):
            for r in rows:
                if "Answer" in _text(r):
                    raise RuntimeError("Q%s still holds an 'Answer' row: %r"
                                       % (_first(rows[0]), _text(r)[:60]))
    tree.write(str(doc), xml_declaration=True, encoding="UTF-8", standalone=True)
    report.append("OK: questions 1..30 each have their own table")
    return report


if __name__ == "__main__":          # pragma: no cover
    for line in prepare(sys.argv[1], sys.argv[2]):
        print(line)
