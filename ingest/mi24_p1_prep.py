"""MI 2024 H2 P1 (9729/01, 30 MCQ, Millennia Institute): question-only copy of the
"QP + suggested answers in one docx" file, for `questions.py` (table shape).

SHAPE (first seen: MI 2024 H2 P1, 2026-12-02). Same family as MI 2026 H2 P1
(`mi26_p1_prep.py`: the question number is a Word auto-number field ` AUTONUMLGL  \\e `
with an EMPTY cached result, sitting in cell 0 of the question's first row) and as
TJC/TMJC 2026 P1 (answers typed into the same tables). Specifically:
  * 22 body-level tables hold the 30 questions: Q1+Q2, Q3+Q4, Q6+Q7, Q9+Q10,
    Q11+Q12, Q18+Q19, Q25+Q26, Q27+Q28 share a table each (the second question's
    number field sits mid-table);
  * the first table also opens with a one-cell "Section A / For each question
    there are four possible answers..." instruction row, which is not a question
    row and is dropped;
  * the keyed option is highlighted yellow (ignored by `oxml`, nothing to strip);
  * the school's worked answers are BLUE (0000FF) rows at the end of each
    question's rows (some carry drawings or a nested table);
  * a typed "Answer Key:" paragraph + 10-column key table follow Q30.

WHAT THIS DOES, on a COPY of the unzipped docx (the original is never touched):
  1. write the auto-number (1..30, document order) into each AUTONUMLGL cell;
  2. remove the "Answer Key" paragraph and key table, and the "Section A" row;
  3. split every table at each question row into one table per question;
  4. in each question table drop every row that carries blue (0000FF) text, i.e.
     the school's answer rows (and the drawings inside them), then any blank rows
     left at the END of the table;
  5. REFUSE (raise) unless exactly 30 auto-number fields were found, the numbers
     come out 1..30, and no question table still holds a blue run.

Usage: python3 -m ingest.mi24_p1_prep <src_unz_dir> <dst_unz_dir>
"""
from __future__ import annotations

import copy
import re
import shutil
import sys
from pathlib import Path

from lxml import etree

from .oxml import NS

W = "{%s}" % NS["w"]
EXPECTED = 30
BLUE = "0000FF"


def _text(e) -> str:
    return "".join(e.itertext(W + "t")).strip()


def _has_blue_text(e) -> bool:
    for r in e.iter(W + "r"):
        c = r.find("w:rPr/w:color", NS)
        if c is not None and (c.get(W + "val") or "").upper() == BLUE \
                and "".join(r.itertext(W + "t")).strip():
            return True
    return False


def _field_rows(tbl):
    """[(row index, cell0)] for rows whose cell 0 carries an AUTONUMLGL field."""
    out = []
    for i, tr in enumerate(tbl.findall("w:tr", NS)):
        tcs = tr.findall("w:tc", NS)
        if tcs and any("AUTONUMLGL" in (it.text or "") for it in tcs[0].iter(W + "instrText")):
            out.append((i, tcs[0]))
    return out


def prepare(src_unz, dst_unz):
    src_unz, dst_unz = Path(src_unz), Path(dst_unz)
    if dst_unz.exists():
        shutil.rmtree(dst_unz)
    shutil.copytree(src_unz, dst_unz)
    doc = dst_unz / "word" / "document.xml"
    tree = etree.parse(str(doc))
    root = tree.getroot()
    body = root.find("w:body", NS)
    report = []

    all_fields = [it for it in root.iter(W + "instrText") if "AUTONUMLGL" in (it.text or "")]

    # 1 + 2a. the answer key paragraph and table
    for p in list(body.findall("w:p", NS)):
        if _text(p).startswith("Answer Key"):
            body.remove(p)
            report.append("removed the 'Answer Key:' paragraph")
    for tbl in list(body.findall("w:tbl", NS)):
        rows = tbl.findall("w:tr", NS)
        if rows and len(rows[0].findall("w:tc", NS)) >= 10 and all(
                re.fullmatch(r"\d{1,2}", _text(c)) for c in rows[0].findall("w:tc", NS)):
            body.remove(tbl)
            report.append("removed the answer-key table")

    # 1. write the numbers, in document order
    n = 0
    tables = [t for t in body.findall("w:tbl", NS) if _field_rows(t)]
    for tbl in tables:
        for ri, cell0 in _field_rows(tbl):
            n += 1
            p = cell0.find("w:p", NS)
            run = etree.SubElement(p, W + "r")
            rpr = etree.SubElement(run, W + "rPr")
            etree.SubElement(rpr, W + "b")
            etree.SubElement(run, W + "t").text = str(n)
    if n != EXPECTED or len(all_fields) != EXPECTED:
        raise RuntimeError("AUTONUMLGL fields: %d in question tables, %d in document, expected %d"
                           % (n, len(all_fields), EXPECTED))
    report.append("wrote auto-numbers 1..%d" % n)

    # 2b + 3. drop the Section A row, split at each question row
    qno = 0
    for tbl in tables:
        rows = tbl.findall("w:tr", NS)
        starts = [ri for ri, _c in _field_rows(tbl)]
        for r in rows[:starts[0]]:
            report.append("dropped a non-question row above Q%d: %r" % (qno + 1, _text(r)[:40]))
            tbl.remove(r)
        rows = tbl.findall("w:tr", NS)
        starts = [ri for ri, _c in _field_rows(tbl)]
        groups = [rows[s:(starts[k + 1] if k + 1 < len(starts) else len(rows))]
                  for k, s in enumerate(starts)]
        report.append("table holds questions %s" % list(range(qno + 1, qno + 1 + len(groups))))
        prev = tbl
        for gi, g in enumerate(groups):
            qno += 1
            # 4. drop blue answer rows, then trailing blank rows
            keep = [r for r in g if not _has_blue_text(r)]
            dropped = len(g) - len(keep)
            while keep and not _text(keep[-1]) and not list(keep[-1].iter(W + "drawing")) \
                    and not list(keep[-1].iter(W + "pict")):
                keep.pop()
                dropped += 1
            report.append("Q%d: dropped %d answer/blank row(s)" % (qno, dropped))
            if gi == 0:
                for r in g:
                    if r not in keep:
                        tbl.remove(r)
                continue
            new = etree.Element(W + "tbl")
            for child in tbl:
                if child.tag in (W + "tblPr", W + "tblGrid"):
                    new.append(copy.deepcopy(child))
            for r in g:
                if r not in keep:
                    tbl.remove(r)                       # an answer / blank row
            for r in keep:
                new.append(r)                           # moves the row
            prev.addnext(new)
            prev = new
    if qno != EXPECTED:
        raise RuntimeError("questions found %d, expected %d" % (qno, EXPECTED))

    # 5. final checks
    for tbl in body.findall("w:tbl", NS):
        if _field_rows(tbl) and _has_blue_text(tbl):
            raise RuntimeError("a question table still holds blue (answer) text: %r"
                               % _text(tbl)[:60])
    tree.write(str(doc), xml_declaration=True, encoding="UTF-8", standalone=True)
    report.append("OK: questions 1..%d each have their own table, no answer rows left" % EXPECTED)
    return report


if __name__ == "__main__":          # pragma: no cover
    for line in prepare(sys.argv[1], sys.argv[2]):
        print(line)
