"""NJC 2024 H2 P1 (9729/01, 30 MCQ, National Junior College): question-only copy of the
"QP + suggested answers in one docx" file, for `questions.py` (table shape).

SHAPE (first seen: NJC 2024 H2 P1, 2026-12-03):
  * one body-level Word table per question, the question number TYPED in cell 0 of row 0;
  * the school's worked answer is a BLUE (0000FF, a few 0070C0 runs) row at the end of each
    question's table, EXCEPT Q14 to Q19, whose answers sit in a separate one- or two-row table
    straight after the question table (cell 0 repeats the number: "14 | Ans: A ...");
  * a "Suggestion solution for P1 (MCQ)" paragraph + 6-row key table (red letters) sits
    between the cover page and Q1.

WHAT THIS DOES, on a COPY of the unzipped docx (the original is never touched):
  1. remove the "Suggestion solution" paragraph and the key table;
  2. drop every table row that carries blue answer text (and its drawings), then a table
     left with no rows (the Q14-Q19 answer tables);
  3. REFUSE (raise) unless 30 question tables numbered 1..30 remain and none holds blue text.

Usage: python3 -m ingest.njc24_p1_prep <src_unz_dir> <dst_unz_dir>
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

from lxml import etree

from .oxml import NS

W = "{%s}" % NS["w"]
EXPECTED = 30
BLUES = {"0000FF", "0070C0"}


def _text(e) -> str:
    return "".join(e.itertext(W + "t")).strip()


def _has_blue_text(e) -> bool:
    for r in e.iter(W + "r"):
        c = r.find("w:rPr/w:color", NS)
        if c is not None and (c.get(W + "val") or "").upper() in BLUES \
                and "".join(r.itertext(W + "t")).strip():
            return True
    return False


def _qnum(tbl):
    rows = tbl.findall("w:tr", NS)
    if not rows:
        return None
    tcs = rows[0].findall("w:tc", NS)
    m = re.fullmatch(r"(\d{1,2})", _text(tcs[0])) if tcs else None
    return int(m.group(1)) if m else None


def prepare(src_unz, dst_unz):
    src_unz, dst_unz = Path(src_unz), Path(dst_unz)
    if dst_unz.exists():
        shutil.rmtree(dst_unz)
    shutil.copytree(src_unz, dst_unz)
    doc = dst_unz / "word" / "document.xml"
    tree = etree.parse(str(doc))
    body = tree.getroot().find("w:body", NS)
    report = []

    # 1. key paragraph + key table
    for p in list(body.findall("w:p", NS)):
        if _text(p).startswith("Suggestion solution"):
            body.remove(p)
            report.append("removed the 'Suggestion solution' paragraph")
    keys = [t for t in body.findall("w:tbl", NS)
            if re.fullmatch(r"(?:\d{1,2}[ABCD]){30}", re.sub(r"\s", "", _text(t)))]
    assert len(keys) == 1, "key table: found %d" % len(keys)
    body.remove(keys[0])
    report.append("removed the answer-key table")

    # 2. blue answer rows, then empty tables
    for tbl in list(body.findall("w:tbl", NS)):
        n = 0
        for tr in tbl.findall("w:tr", NS):
            if _has_blue_text(tr):
                tbl.remove(tr)
                n += 1
        if n:
            report.append("table %r: dropped %d blue answer row(s)" % (_text(tbl)[:20], n))
        blank = not _text(tbl) and not any(True for tag in ("drawing", "object", "pict")
                                           for _ in tbl.iter(W + tag))
        if n and (not tbl.findall("w:tr", NS) or blank):
            body.remove(tbl)
            report.append("  -> the table is now empty (or holds only blank rows) and was removed")

    # 3. checks
    nums = [q for q in (_qnum(t) for t in body.findall("w:tbl", NS)) if q is not None]
    if nums != list(range(1, EXPECTED + 1)):
        raise RuntimeError("question tables numbered %s, expected 1..%d" % (nums, EXPECTED))
    for t in body.findall("w:tbl", NS):
        if _has_blue_text(t):
            raise RuntimeError("blue text left in %r" % _text(t)[:60])
    tree.write(str(doc), xml_declaration=True, encoding="UTF-8", standalone=True)
    report.append("OK: 30 question tables 1..30, no answer rows left")
    return report


if __name__ == "__main__":          # pragma: no cover
    for line in prepare(sys.argv[1], sys.argv[2]):
        print(line)
