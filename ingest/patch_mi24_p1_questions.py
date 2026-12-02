"""MI 2024 H2 P1 questions: patch the extractor output (declared, asserted)
and write the final questions.json / asset_plan.json for gen_question_migration.

usage:
  python3 -m ingest.mi24_p1_prep <unz> <unz_prep>
  python3 -m ingest.extract_questions <unz_prep> <word.pdf> <out> \
      --school MI --level H2 --paper P1 --year 2024 --no-crops
  python3 -m ingest.patch_mi24_p1_questions <out> <build_dir>

Table-shape paper, answers typed into the same file (stripped by mi24_p1_prep). Claude snipped
the 12 diagram assets (`crop_mi24_p1_figures.py`, user checked). Every edit asserts its match count.

Declared edits (standing rulings: typos/typography fixed, flagged in the log):
  Q1  "6.02 x 10^23" -> "6.02 × 10^23"
  Q4, Q10, Q15, Q20, Q27  hand-typed runs of spaces collapsed to one
  Q6  charge on P^3- : ASCII hyphen -> minus sign U+2212
  Q12 option C: a hard line break inside the sentence removed
  Q22 the titration graph is stored before the stem sentence but PRINTS below it: moved after it
  ALL unicode superscript runs in content_html -> <sup>..</sup> (minus U+2212)
  Q24 "is added gradually added" -> "is added gradually"
Left as printed: negative numbers in Q6/Q10 options (en dash), "º"/"˚" degree signs, Q22 "0.2 - 1.8".
"""
import json
import re
import sys
from pathlib import Path

SRC = Path(sys.argv[1])
DST = Path(sys.argv[2])
DST.mkdir(parents=True, exist_ok=True)
Q = {r["question_number"]: r for r in json.loads((SRC / "questions.json").read_text())}
PLAN = json.loads((SRC / "asset_plan.json").read_text())
LOG = []
FIG = '<div class="fig">figure</div>'


def sub(qn, old, new, field="content_html", count=1, rx=False):
    s = Q[qn][field]
    n = len(re.findall(old, s, flags=re.S)) if rx else s.count(old)
    assert n == count, "Q%d %s: expected %d got %d for %r" % (qn, field, count, n, old[:70])
    Q[qn][field] = re.sub(old, new, s, flags=re.S) if rx else s.replace(old, new)
    LOG.append("Q%d %s x%d: %s" % (qn, field, n, old[:60].replace("\n", " ")))


# ---- figure plan (declared)
EXPECT = {2: ["stem1"], 13: ["stem1"], 14: ["stem1"], 15: ["stem1", "A", "B", "C", "D"],
          18: ["stem1"], 22: ["stem1"], 25: ["stem1"], 30: ["stem1"]}
got = {}
for p in PLAN:
    got.setdefault(p["question"], []).append(p["slot"])
assert got == EXPECT, got

sub(1, "6.02 x 10²³", "6.02 × 10²³")
sub(1, "6.02 x 10²³", "6.02 × 10²³", field="content_text")
sub(6, "P<sup>3-</sup>", "P<sup>3−</sup>")
sub(12, "sufficient to <br>overcome", "sufficient to overcome")
sub(24, "is added gradually added", "is added gradually")
sub(24, "is added gradually added", "is added gradually", field="content_text")

# Q22: stem sentence first, then the graph
s = Q[22]["content_html"]
assert s.startswith(FIG + "\n") and s.count(FIG) == 1
m = re.search(r'<p class="qstem">[^<]*</p>\n', s)
assert m and "indicators" in m.group()
Q[22]["content_html"] = m.group() + FIG + "\n" + s[len(FIG) + 1:].replace(m.group(), "", 1)
LOG.append("Q22 graph moved after the stem sentence")

# collapse hand-typed runs of spaces (html and text)
for qn in (4, 10, 15, 20, 27):
    for field in ("content_html", "content_text"):
        Q[qn][field] = re.sub(r" {2,}", " ", Q[qn][field])
    LOG.append("Q%d spaces collapsed" % qn)

# Unicode superscript runs (school typed them as characters): the Latin-1 digits (1 2 3) and the
# U+207x signs/digits come from different font ranges and sit at different heights (user saw the
# minus of 10^-12 misaligned in Q24). Convert every run in content_html to <sup>, minus = U+2212.
_SUP = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789+−"))
_SUP_RX = re.compile("[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+")
for qn in sorted(Q):
    h = Q[qn]["content_html"]
    n = len(_SUP_RX.findall(h))
    if n:
        Q[qn]["content_html"] = _SUP_RX.sub(lambda m: "<sup>%s</sup>" % "".join(_SUP[c] for c in m.group()), h)
        LOG.append("Q%d: %d unicode superscript run(s) -> <sup>" % (qn, n))

# ---------------------------------------------------------------- GATE -----
by_q = {}
for p in PLAN:
    by_q.setdefault(p["question"], []).append(p)
bad = []
for qn, r in sorted(Q.items()):
    ph = r["content_html"].count(FIG)
    ps = by_q.get(qn, [])
    want = sum(1 for p in ps if p["kind"] == "block") + (1 if any(p["kind"] == "option" for p in ps) else 0)
    if ph != want:
        bad.append("Q%d: %d placeholders, plan wants %d" % (qn, ph, want))
    ords = [p["ordinal"] for p in sorted(ps, key=lambda p: p["ordinal"])]
    if ords != list(range(1, len(ords) + 1)):
        bad.append("Q%d: ordinals %r" % (qn, ords))
    for key in ("content_html", "content_text"):
        if "\x00" in r[key] or "\t" in r[key] or re.search(r" {2,}", r[key]):
            bad.append("Q%d: NUL/tab/double space in %s" % (qn, key))
    if "<br>" in r["content_html"]:
        bad.append("Q%d: <br>" % qn)
    if sorted(r["options"]) != list("ABCD"):
        bad.append("Q%d: options %r" % (qn, sorted(r["options"])))
assert not bad, "\n".join(bad)
assert len(PLAN) == 12, len(PLAN)
assert sorted(Q) == list(range(1, 31))
i22 = Q[22]["content_html"]
assert i22.index("indicators") < i22.index(FIG) < i22.index("opts-table")

PLAN.sort(key=lambda p: (p["question"], p["ordinal"]))
(DST / "questions.json").write_text(json.dumps([Q[k] for k in sorted(Q)], ensure_ascii=False, indent=1), encoding="utf-8")
(DST / "asset_plan.json").write_text(json.dumps(PLAN, ensure_ascii=False, indent=1), encoding="utf-8")
(DST / "patch_log.txt").write_text("\n".join(LOG), encoding="utf-8")
print("patched %d questions; %d assets" % (len(Q), len(PLAN)))
print("\n".join(LOG))
