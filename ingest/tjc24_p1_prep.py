"""TJC 2024 H2 P1 (9729/01): question-only copy of the QP+answers docx.

Same shape as TJC 2026 P1, except that there is no answer-key table and Q2's
body-level answer table (header "Cation ...", rows numbered 1-4) sits between
the question tables; it must go before splitting or its rows read as questions.

usage: python3 -m ingest.tjc24_p1_prep <src_unz_dir> <dst_unz_dir>
"""
import shutil
import sys
import tempfile
from pathlib import Path

from lxml import etree

from .oxml import NS
from .tjc26_p1_prep import _text, prepare

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
with tempfile.TemporaryDirectory() as t:
    mid = Path(t) / "unz"
    shutil.copytree(src, mid)
    doc = mid / "word" / "document.xml"
    tree = etree.parse(str(doc))
    body = tree.getroot().find("w:body", NS)
    drop = [tb for tb in body.findall("w:tbl", NS)
            if _text(tb.find("w:tr", NS)).startswith("Cation")]
    assert len(drop) == 1, len(drop)
    body.remove(drop[0])
    n = 0  # answer rows that start with stray asterisks from floating labels
    for row in body.findall("w:tbl/w:tr", NS):
        if _text(row).startswith("*") and _text(row).lstrip("* ").startswith("Answer"):
            row.getparent().remove(row)
            n += 1
    assert n >= 1, n
    tree.write(str(doc), xml_declaration=True, encoding="UTF-8", standalone=True)
    for line in prepare(mid, dst):
        print(line)
