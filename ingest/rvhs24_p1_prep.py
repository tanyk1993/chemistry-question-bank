"""RVHS 2024 H2 P1 (9729/01, 30 MCQ): prepare the question paper for
`questions.py` (table shape: one Word table per question, numbered 1-30).

SHAPE. Every question is a two-column Word table whose first cell is the bare
question number, EXCEPT that two tables each hold TWO questions:

  * Q6 and Q7 share one table (Q7's number sits in row 2),
  * Q28 and Q29 share one table (Q29's number sits in row 6).

`questions.py` reads one question per table, so the extractor returned 28
questions (Q7 and Q29 silently absent: the anomaly list shows only the count).
This prep splits such a table, on a COPY of the unzipped docx, into one table
per question (each new table keeps the table's own properties and grid), and
REFUSES unless the question numbers it finds are exactly 1..30.

usage: python3 -m ingest.rvhs24_p1_prep <unz_dir> <unz_prep_dir>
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
_QNUM = re.compile(r"^\s*(\d{1,2})\s*$")


def _cell0(tr):
    tcs = tr.findall("w:tc", NS)
    return "".join(tcs[0].itertext(W + "t")).strip() if tcs else ""


def prep(unz_dir, out_dir):
    unz_dir, out_dir = Path(unz_dir), Path(out_dir)
    if out_dir.exists():
        shutil.rmtree(out_dir)
    shutil.copytree(unz_dir, out_dir)
    doc = out_dir / "word" / "document.xml"
    tree = etree.parse(str(doc))
    body = tree.getroot().find("w:body", NS)

    split = 0
    for tbl in list(body.findall("w:tbl", NS)):
        rows = tbl.findall("w:tr", NS)
        starts = [i for i, r in enumerate(rows) if _QNUM.match(_cell0(r))]
        if len(starts) < 2:
            continue
        # a table holding several questions: one new table per start row
        parent = tbl.getparent()
        pos = parent.index(tbl)
        bounds = starts + [len(rows)]
        for k in range(len(starts) - 1, 0, -1):
            new = etree.Element(W + "tbl")
            for child in tbl:
                if child.tag in (W + "tblPr", W + "tblGrid"):
                    new.append(copy.deepcopy(child))
            for r in rows[bounds[k]:bounds[k + 1]]:
                new.append(r)  # moves the row out of the original
            # a spacer paragraph keeps two adjacent tables from merging in Word
            spacer = etree.Element(W + "p")
            parent.insert(pos + 1, new)
            parent.insert(pos + 1, spacer)
            split += 1

    tree.write(str(doc), xml_declaration=True, encoding="UTF-8", standalone=True)

    nums = []
    for tbl in body.findall("w:tbl", NS):
        r0 = tbl.findall("w:tr", NS)[0]
        m = _QNUM.match(_cell0(r0))
        if m:
            nums.append(int(m.group(1)))
    assert nums == list(range(1, 31)), ("question numbers not 1..30", nums)
    return split


if __name__ == "__main__":
    n = prep(sys.argv[1], sys.argv[2])
    print("split %d extra question(s) out of shared tables" % n)
