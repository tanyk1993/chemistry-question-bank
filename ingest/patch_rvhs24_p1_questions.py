"""RVHS 2024 H2 P1 (9729/01, 30 MCQ) questions: patch the extractor output
(declared, asserted) and write the final questions.json / asset_plan.json for
gen_question_migration.

usage:
  python3 -m ingest.rvhs24_p1_prep <unz> <unz_prep>
  python3 -m ingest.extract_questions <unz_prep> <word.pdf> <out> \
      --school RVHS --level H2 --paper P1 --year 2024 --no-crops
  python3 -m ingest.crop_rvhs24_p1_figures <word.pdf> <snips>
  python3 -m ingest.patch_rvhs24_p1_questions <out> <build_dir>

Figures (19 snips by Claude at the user's request, crop_rvhs24_p1_figures.py):
Q17 one combined graph image, Q20, Q21, Q22, Q26 stem figures, Q27 stem1/stem2,
option sets Q24, Q25, Q27 (A-D). The extractor's own crops for Q2, Q3, Q6, Q18
are dropped: those expressions are typed (house .frac markup), so they stay
searchable. Every edit asserts its match count.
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
MINUS = "−"
FIGURE_DASH = "‒"
FIG = '<div class="fig">figure</div>'


def sub(qn, old, new, field="content_html", count=1, rx=False):
    s = Q[qn][field]
    n = len(re.findall(old, s, flags=re.S)) if rx else s.count(old)
    assert n == count, "Q%d %s: expected %d got %d for %r" % (qn, field, count, n, old[:70])
    Q[qn][field] = re.sub(old, new, s, flags=re.S) if rx else s.replace(old, new)
    LOG.append("Q%d %s x%d: %s" % (qn, field, n, old[:60].replace("\n", " ")))


def frac(n, d):
    return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (n, d)


def opts_table(rows):
    return '<table class="opts-table">' + "".join(
        '<tr><td class="ol">%s</td><td>%s</td></tr>' % (k, v) for k, v in rows) + "</table>"


# ------------------------------------------------ 1. asset plan ------------
KEEP = {17: ["stem1"], 20: ["stem1"], 21: ["stem1"], 22: ["stem1"], 26: ["stem1"],
        24: list("ABCD"), 25: list("ABCD"), 27: ["stem1", "stem2"] + list("ABCD")}
PLAN = [p for p in PLAN if p["slot"] in KEEP.get(p["question"], [])]
assert sorted((p["question"], p["slot"]) for p in PLAN) == sorted(
    (q, s) for q, ss in KEEP.items() for s in ss), "asset plan != 19 snips"
assert len(PLAN) == 19

# ------------------------------------------------ 2. typed expressions -----
# Q2: options B-D each carry an expression (fraction with a nested 1/12)
def one_twelfth(tail):
    return frac("1", "12") + " " + tail
EXPR = {
    "B": ("average mass of all isotopes of lithium", "the mass of one atom of carbon-12"),
    "C": ("average mass of one atom of oxygen", "the mass of one atom of carbon-12"),
    "D": ("average mass of one atom of E", "the mass of one molecule of carbon-12"),
}
html = Q[2]["content_html"]
assert html.count(FIG) == 1
html = html.replace("\n" + FIG, "")
for L, (num, den) in EXPR.items():
    cell = ('given by the following expression.</td></tr>')
    # rows are located by their letter cell
    m = re.search(r'(<td class="ol">%s</td><td>.*?given by the following expression\.)(</td>)' % L,
                  html, flags=re.S)
    assert m, L
    expr = '<p class="c">%s</p>' % frac(num, one_twelfth(den))
    html = html[:m.end(1)] + expr + html[m.end(1):]
    Q[2]["options"][L] += " %s / 1/12 %s" % (num, den)
    Q[2]["content_text"] = Q[2]["content_text"].replace(
        {"B": "lithium-7 is given by the following expression.",
         "C": "oxygen is given by the following expression.",
         "D": "compound E is given by the following expression."}[L],
        {"B": "lithium-7 is given by the following expression.",
         "C": "oxygen is given by the following expression.",
         "D": "compound E is given by the following expression."}[L] + " %s / 1/12 %s" % (num, den), 1)
Q[2]["content_html"] = html
LOG.append("Q2: expressions typed in options B-D, option crops dropped")

# Q3: stem fraction exists; options typed
sub(3, "\n" + FIG, "")
OPT3 = [("A", "1", "3"), ("B", "2", "3"), ("C", "3", "2"), ("D", "3", "1")]
Q[3]["content_html"] += "\n" + opts_table([(L, frac(n, d)) for L, n, d in OPT3])
for L, n, d in OPT3:
    Q[3]["options"][L] = "%s/%s" % (n, d)
sub(3, "A B C D", "A 1/3 B 2/3 C 3/2 D 3/1", field="content_text")
sub(3, "(y)/(x) ?", "y/x ?", field="content_text")
sub(3, '<p class="qstem"><i>Use of Data Booklet is relevant to this question.</i></p>',
    '<p class="qstem">Use of the data booklet is relevant to this question.</p>')
sub(3, "Use of Data Booklet is relevant", "Use of the data booklet is relevant", field="content_text")

# Q6: options B-D typed
sub(6, "\n" + FIG, "")
OPT6 = [("A", "3 kPa"), ("B", frac("5", "3") + " kPa"), ("C", frac("3", "2") + " kPa"),
        ("D", frac("4", "3") + " kPa")]
sub(6, r'<table class="opts-table">.*?</table>', opts_table(OPT6).replace("\\", "\\\\"), rx=True)
for L, t in zip("ABCD", ["3 kPa", "5/3 kPa", "3/2 kPa", "4/3 kPa"]):
    Q[6]["options"][L] = t
sub(6, "A 3 kPa B kPa C kPa D kPa", "A 3 kPa B 5/3 kPa C 3/2 kPa D 4/3 kPa", field="content_text")

# Q18: options typed (fractional exponents as 1/5, 1/2)
sub(18, "\n" + FIG, "")
OPT18 = [("A", "3(S/108)^(1/5)", "3(%s)<sup>1/5</sup>" % frac("S", "108")),
         ("B", "3(S/72)^(1/5)", "3(%s)<sup>1/5</sup>" % frac("S", "72")),
         ("C", "3(S/6)^(1/2)", "3(%s)<sup>1/2</sup>" % frac("S", "6")),
         ("D", "S^(1/5)", "S<sup>1/5</sup>")]
Q[18]["content_html"] += "\n" + opts_table([(L, h) for L, t, h in OPT18])
for L, t, h in OPT18:
    Q[18]["options"][L] = t
sub(18, "A B C D", "A 3(S/108)^(1/5) B 3(S/72)^(1/5) C 3(S/6)^(1/2) D S^(1/5)", field="content_text")

# Q17: the three graphs, their headings and captions are ONE image
sub(17, r'<table class="qt">.*?</table>', FIG, rx=True)
sub(17, "123 volume of water added volume of water added volume of water added",
    "1 2 3 volume of water added", field="content_text")

# ------------------------------------------------ 3. other edits -----------
# Q26: data booklet line to house form
sub(26, '<p class="qstem"><i>Use of Data Booklet is relevant to this question.</i></p>',
    '<p class="qstem">Use of the data booklet is relevant to this question.</p>')
sub(26, "Use of Data Booklet is relevant", "Use of the data booklet is relevant", field="content_text")

# Q13: statements 1-4 are a numbered list (house style ol.stmts)
m = re.search(r'((?:<p class="qstem eqn">[1-4]\t[^\n]*?</p>\n?){4})', Q[13]["content_html"])
assert m
items = re.findall(r'<p class="qstem eqn">[1-4]\t([^\n]*?)</p>', m.group(1))
assert len(items) == 4
sub(13, re.escape(m.group(1)),
    ("<ol class=\"stmts\">" + "".join("<li>%s</li>" % t for t in items) + "</ol>\n").replace("\\", "\\\\"),
    rx=True)

# Q8: a comma typed inside the subscript
sub(8, "Cd<sub>2</sub>SO<sub>4, </sub>are", "Cd<sub>2</sub>SO<sub>4</sub>, are")
# Q10: figure dash typed for the minus of the units
assert Q[10]["content_html"].count(FIGURE_DASH) == 2
sub(10, FIGURE_DASH, MINUS, count=2)
Q[10]["content_text"] = Q[10]["content_text"].replace(FIGURE_DASH, MINUS)
# Q14: the centred equation and its dH label were separated by a tab
sub(14, "CH<sub>3</sub>OH(g)\t  \u2206<i>H</i> = negative",
    "CH<sub>3</sub>OH(g)&emsp;\u2206<i>H</i> = negative")
# Q15: an italic space
sub(15, "At a<i> </i>body", "At a body")

# ------------------------------------------------ 3b. wording slips -------
# User ruling 2026-12-07: fix every wording slip flagged at ingest.
# (qn, old html, new html); the plain-text form (tags stripped) is applied to
# content_text and to the options JSON wherever it occurs.
SLIPS = [
    (23, "[CH<sub>3</sub>CH<sub>3</sub>CHO]", "[CH<sub>3</sub>CH<sub>2</sub>CHO]"),
    (16, "Which statements about the HCO", "Which statements about the HCO"),  # placeholder, see below
    (25, "Each of the following reactions are carried out", "Each of the following reactions is carried out"),
    (19, "to AgC<i class=\"el\">l</i> and Ag<sub>2</sub>CrO<sub>4</sub> precipitates results in",
         "to precipitates of AgC<i class=\"el\">l</i> and Ag<sub>2</sub>CrO<sub>4</sub> results in"),
    (20, "There are 3 possible constitutional isomeric form of R",
         "There are 3 possible constitutional isomeric forms of R"),
    (11, "at various time interval and titrate against", "at various time intervals and titrate them against"),
]
SLIPS = [x for x in SLIPS if x[1] != x[2]]
for qn, old, new in SLIPS:
    n_html = Q[qn]["content_html"].count(old)
    assert n_html == 1, (qn, old, n_html)
    Q[qn]["content_html"] = Q[qn]["content_html"].replace(old, new)
    plain = lambda t: re.sub(r"<[^>]+>", "", t)
    o, nw = plain(old), plain(new)
    assert Q[qn]["content_text"].count(o) == 1, (qn, "text", o)
    Q[qn]["content_text"] = Q[qn]["content_text"].replace(o, nw)
    for k, v in Q[qn]["options"].items():
        Q[qn]["options"][k] = v.replace(o, nw)
    LOG.append("Q%d slip fixed: %r -> %r" % (qn, o, nw))
# Q16: the stem asks about TWO ions: "statements ... is correct" -> "are correct"
sub(16, "ion is correct?", "ion are correct?", count=1)
sub(16, "ion is correct?", "ion are correct?", field="content_text")

# ------------------------------------------------ 4. global tidy ------------
def tidy(s, html):
    if html:
        s = re.sub(r" +</(i|b|sub|sup)>", r"</\1> ", s)
        s = re.sub(r"</(i|b)> +(?=[.,)])", r"</\1>", s)
        s = re.sub(r" +</(p|td|li)>", r"</\1>", s)
    s = re.sub(r"(?<=\S) {2,}(?=\S)", " ", s)
    return s.strip() if not html else s

for qn, r in Q.items():
    for key, h in (("content_html", True), ("content_text", False)):
        r[key] = tidy(r[key], h)
    for k, v in r["options"].items():
        r["options"][k] = tidy(v, False)

# ------------------------------------------------ GATE ----------------------
by_q = {}
for p in PLAN:
    by_q.setdefault(p["question"], []).append(p)
for qn, ps in by_q.items():
    blocks = sorted((p for p in ps if p["kind"] == "block"), key=lambda p: p["slot"])
    opts = sorted((p for p in ps if p["kind"] == "option"), key=lambda p: p["slot"])
    for o, p in enumerate(blocks + opts, start=1):
        p["ordinal"] = o
bad = []
for qn, r in sorted(Q.items()):
    ph = r["content_html"].count(FIG)
    ps = by_q.get(qn, [])
    want = sum(p["kind"] == "block" for p in ps) + (1 if any(p["kind"] == "option" for p in ps) else 0)
    if ph != want:
        bad.append("Q%d: %d placeholders, plan wants %d" % (qn, ph, want))
    if any(p["kind"] == "option" for p in ps) and not r["content_html"].rstrip().endswith(FIG):
        bad.append("Q%d: option figures but last element is not their placeholder" % qn)
    for key in ("content_html", "content_text"):
        if "\x00" in r[key]: bad.append("Q%d: NUL in %s" % (qn, key))
        if re.search("[-]", r[key]): bad.append("Q%d: private-use glyph in %s" % (qn, key))
        if FIGURE_DASH in r[key]: bad.append("Q%d: U+2012 in %s" % (qn, key))
        flat = re.sub(r'<p class="qstem eqn">[^\n]*</p>', "", r[key])  # eqn lines keep their tabs
        if re.search(r" {2,}", flat) or "\t" in flat:
            bad.append("Q%d: space run/tab in %s" % (qn, key))
    if sorted(r["options"]) != list("ABCD"):
        bad.append("Q%d: options %r" % (qn, sorted(r["options"])))
    if re.search(r"<(sub|sup|i|b)>\s*</\1>", r["content_html"]):
        bad.append("Q%d: empty inline element" % qn)
assert not bad, "GATE:\n" + "\n".join(bad)
assert sorted(Q) == list(range(1, 31))

PLAN.sort(key=lambda p: (p["question"], p["ordinal"]))
(DST / "questions.json").write_text(json.dumps([Q[k] for k in sorted(Q)], ensure_ascii=False, indent=1), encoding="utf-8")
(DST / "asset_plan.json").write_text(json.dumps(PLAN, ensure_ascii=False, indent=1), encoding="utf-8")
(DST / "patch_log.txt").write_text("\n".join(LOG), encoding="utf-8")
print("patched %d questions; %d assets" % (len(Q), len(PLAN)))
