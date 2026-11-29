"""VJC 2026 H2 P1 (9476/01, 30 MCQ) questions: patch the extractor output (declared,
asserted) and write the final questions.json / asset_plan.json for
gen_question_migration.

usage:
  python3 -m ingest.vjc26_p1_prep <unz> <unz_prep>
  python3 -m ingest.extract_questions <unz_prep> <word.pdf> <out> \
      --school VJC --level H2 --paper P1 --year 2026 --no-crops
  python3 -m ingest.patch_vjc26_p1_questions <out> <build_dir>

Paragraph-flow paper (questions_flow.py). Claude snips all 29 diagrams
(crop_vjc26_p1_figures.py) at the user's request. The extractor could not read Q11
(data table between stem and the tab-inline options), Q12 (graph options), Q23 (scheme
plus structure options) and left Q14 / Q24 half-built, so those five are BUILT HERE from
the printed page; every other edit asserts its match count (a silent miss is how a
fix ships unapplied).

Figure plan (29 assets): Q1, Q5, Q15, Q16, Q20, Q22, Q25, Q27 one block each; Q12 four
option graphs; Q14 one block + four option graphs; Q23 one block (Wittig scheme) +
four option structures + two INLINE reactant structures in the "Which is formed when"
line; Q24 one block (scheme) + four INLINE structures-of-T in the answer table.

School wording is NOT changed here (typos for the user to rule on): Q16 "used to make
in perfumes", Q19 "2-3-dihdroxypropanal" x2 and "regeant", Q23 figure label
"phosphorous ylide", Q26 closing full stop, Q27 "sulphuric" vs "sulfuric".
Typography (minus signs, degree signs, stray tabs/spaces, typed statements ->
ol.stmts) is fixed without asking.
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
FIG = '<div class="fig">figure</div>'
EL = '<i class="el">l</i>'
STD = '<sup><span class="pl-sym">⦵</span></sup>'


def sub(qn, old, new, field="content_html", count=1, rx=False):
    s = Q[qn][field]
    n = len(re.findall(old, s, flags=re.S)) if rx else s.count(old)
    assert n == count, "Q%d %s: expected %d got %d for %r" % (
        qn, field, count, n, old[:70])
    Q[qn][field] = re.sub(old, new, s, flags=re.S) if rx else s.replace(old, new)
    LOG.append("Q%d %s x%d: %s" % (qn, field, n, old[:60].replace("\n", " ")))


def set_plan(qn, entries):
    """Replace question `qn`'s asset plan: entries = [(kind, slot), ...] in
    block < option < inline order; ordinal = position."""
    global PLAN
    PLAN = [p for p in PLAN if p["question"] != qn]
    for i, (kind, slot) in enumerate(entries):
        PLAN.append({"question": qn, "index": i, "kind": kind, "slot": slot,
                     "n_parts": 1, "ordinal": i + 1,
                     "storage_path": "VJC_H2_P1_Q%d_%s_2026.png" % (qn, slot)})
    LOG.append("Q%d plan -> %s" % (qn, [s for _k, s in entries]))


def build(qn, html, text, opts):
    Q[qn]["content_html"] = html.strip()
    Q[qn]["content_text"] = text
    Q[qn]["options"] = opts
    LOG.append("Q%d BUILT by hand from the printed page" % qn)


def opt_rows(rows):
    return '<table class="opts-table">%s</table>' % "".join(
        '<tr><td class="ol">%s</td><td>%s</td></tr>' % (L, v) for L, v in zip("ABCD", rows))


# ------------------------------------------------ 1. figure plan + hand builds ----
# Q1: the plates diagram is ONE picture, printed after "Which pair of arrows ..."
sub(1, FIG + "\n" + FIG + "\n", "")
sub(1, '<p class="qstem">Which pair of arrows correctly describes the path of each particle?</p>\n',
    '<p class="qstem">Which pair of arrows correctly describes the path of each particle?</p>\n'
    + FIG + "\n")
set_plan(1, [("block", "stem1")])

# Q5: one picture
set_plan(5, [("block", "stem1")])

# Q11: stem + bond-energy table + tab-inline options (not read by the extractor)
build(11,
      '<p class="qstem">The standard enthalpy change of combustion of methane is '
      + MINUS + '890 kJ mol<sup>' + MINUS + '1</sup>.</p>\n'
      '<p class="c">CH<sub>4</sub>(g) + 2O<sub>2</sub>(g) → CO<sub>2</sub>(g) + 2H<sub>2</sub>O(' + EL + ')</p>\n'
      '<p class="qstem">Values of the relevant average bond energies are given in the table.</p>\n'
      '<table class="qt center"><tr><td></td><td>average bond energy / kJ mol<sup>' + MINUS + '1</sup></td></tr>'
      '<tr><td>C' + MINUS + 'H</td><td>410</td></tr><tr><td>C=O</td><td>805</td></tr>'
      '<tr><td>O' + MINUS + 'H</td><td>460</td></tr><tr><td>O=O</td><td>496</td></tr></table>\n'
      '<p class="qstem">What is the value of the standard enthalpy change of vaporisation of water?</p>\n'
      '<p class="c">H<sub>2</sub>O(' + EL + ') → H<sub>2</sub>O(g)</p>\n'
      + opt_rows(["+36 kJ mol<sup>" + MINUS + "1</sup>", "+72 kJ mol<sup>" + MINUS + "1</sup>",
                  MINUS + "36 kJ mol<sup>" + MINUS + "1</sup>", MINUS + "72 kJ mol<sup>" + MINUS + "1</sup>"]),
      "The standard enthalpy change of combustion of methane is " + MINUS + "890 kJ mol" + MINUS + "1. "
      "CH4(g) + 2O2(g) → CO2(g) + 2H2O(l) Values of the relevant average bond energies are given "
      "in the table. average bond energy / kJ mol" + MINUS + "1 C" + MINUS + "H 410 C=O 805 O" + MINUS
      + "H 460 O=O 496 What is the value of the standard enthalpy change of vaporisation of water? "
      "H2O(l) → H2O(g) A +36 kJ mol" + MINUS + "1 B +72 kJ mol" + MINUS + "1 C " + MINUS
      + "36 kJ mol" + MINUS + "1 D " + MINUS + "72 kJ mol" + MINUS + "1",
      {"A": "+36 kJ mol" + MINUS + "1", "B": "+72 kJ mol" + MINUS + "1",
       "C": MINUS + "36 kJ mol" + MINUS + "1", "D": MINUS + "72 kJ mol" + MINUS + "1"})

# Q12: four graphs are the option set
build(12,
      '<p class="qstem">The reaction of iodine and propanone in the presence of aqueous acid is zero order '
      'with respect to iodine.</p>\n'
      '<p class="qstem">Which diagram represents the variation of [I<sub>2</sub>] with time?</p>\n' + FIG,
      "The reaction of iodine and propanone in the presence of aqueous acid is zero order with respect to "
      "iodine. Which diagram represents the variation of [I2] with time? "
      "A [structure A] B [structure B] C [structure C] D [structure D]",
      {L: "[structure %s]" % L for L in "ABCD"})
set_plan(12, [("option", L) for L in "ABCD"])

# Q14: stem graph (block) + four graphs as the option set
sub(14, "X<sub>2</sub>(g) ⇌ 2X(g);      ", "X<sub>2</sub>(g) ⇌ 2X(g); ")
sub(14, r'<p class="qstem eqn"><b>\t</b>Which graph best represents the <i>p</i>–<i>T</i> relationship of the gas\?</p>'
        r'\n<div class="fig">figure</div>\n<div class="fig">figure</div>\n<table class="opts-table">.*?</table>',
    '<p class="qstem">Which graph best represents the <i>p</i>–<i>T</i> relationship of the gas?</p>\n' + FIG,
    rx=True)
# the helium graph is printed right after the first sentence, before "Similar ..."
sub(14, 'enclosed volume.</p>\n', 'enclosed volume.</p>\n' + FIG + '\n')
sub(14, '</p>\n' + FIG + '\n<p class="qstem">Which graph', '</p>\n<p class="qstem">Which graph')
Q[14]["options"] = {L: "[structure %s]" % L for L in "ABCD"}
sub(14, "of the gas? A B C D", "of the gas? A [structure A] B [structure B] C [structure C] D [structure D]",
    field="content_text")
set_plan(14, [("block", "stem1")] + [("option", L) for L in "ABCD"])

# Q15: one graph; y^2 as the plain-text form
set_plan(15, [("block", "stem1")])
Q[15]["options"]["C"] = "y^2"
sub(15, "C y2 D", "C y^2 D", field="content_text")

# Q16: ONE structure (J, label included); K is not drawn
sub(16, FIG + "\n" + FIG + "\n", FIG + "\n")
set_plan(16, [("block", "stem1")])

# Q20, Q25, Q27: one picture each
set_plan(20, [("block", "stem1")])
set_plan(25, [("block", "stem1")])
set_plan(27, [("block", "stem1")])

# Q22: the whole scheme (labels included) is one snip; typed "compound P" removed
sub(22, FIG + "\n" + FIG + "\n", FIG + "\n")
sub(22, r'<p class="qstem">\s+compound P\s*</p>\n', "", rx=True)
set_plan(22, [("block", "stem1")])

# Q23: Wittig scheme (block), four product structures (options), two inline reactants
build(23,
      '<p class="qstem">The Wittig reaction involves the reaction of a carbonyl compound with a phosphorus '
      'ylide to give an alkene. The reaction occurs via an oxaphosphetane intermediate.</p>\n' + FIG + '\n'
      '<p class="qstem">Which is formed when <img data-asset="VJC_H2_P1_Q23_stem2_2026.png" alt=""> '
      'reacts with <img data-asset="VJC_H2_P1_Q23_stem3_2026.png" alt=""> ?</p>\n' + FIG,
      "The Wittig reaction involves the reaction of a carbonyl compound with a phosphorus ylide to give an "
      "alkene. The reaction occurs via an oxaphosphetane intermediate. Which is formed when CH3COCO2CH3 "
      "reacts with (Ph)3P=CHCH2C6H11 ? A [structure A] B [structure B] C [structure C] D [structure D]",
      {L: "[structure %s]" % L for L in "ABCD"})
set_plan(23, [("block", "stem1")] + [("option", L) for L in "ABCD"]
         + [("inline", "stem2"), ("inline", "stem3")])

# Q24: scheme (block) + answer table whose "structure of T" cells are inline images
rows = [("A", "alcoholic KCN"), ("B", "excess ammonia in ethanol"),
        ("C", "alcoholic KCN"), ("D", "excess ammonia in ethanol")]
build(24,
      '<p class="qstem">Compound S reacts with HBr to form the major product, T. T undergoes a further '
      'reaction in step 2 to form V.</p>\n' + FIG + '\n'
      '<p class="qstem">Which row about the reaction scheme is correct?</p>\n'
      '<table class="opts-table"><tr><td class="ol"></td><td>structure of T</td><td>reagent for step 2</td></tr>'
      + "".join('<tr><td class="ol">%s</td><td><img data-asset="VJC_H2_P1_Q24_T%s_2026.png" alt=""></td>'
                '<td>%s</td></tr>' % (L, L, t) for L, t in rows) + '</table>',
      "Compound S reacts with HBr to form the major product, T. T undergoes a further reaction in step 2 "
      "to form V. Which row about the reaction scheme is correct? structure of T | reagent for step 2 "
      + " ".join("%s [structure %s] | %s" % (L, L, t) for L, t in rows),
      {L: "[structure %s] | %s" % (L, t) for L, t in rows})
set_plan(24, [("block", "stem1")] + [("inline", "T" + L) for L in "ABCD"])

# ------------------------------------------------ 2. per-question edits ----------
# Q10: the bracketed note is a stem line, not a statement
sub(10, r'<p class="qstem eqn">\[Assume the lattice structure of all the following salts is identical\.\]<b>\t</b></p>',
    '<p class="qstem">[Assume the lattice structure of all the following salts is identical.]</p>', rx=True)

# Q28: the three half-equations are a two-column data table
sub(28, r'<p class="qstem"><i>E</i><sup class="pl-sym">⦵</sup> / V</p>\n'
        r'<p class="qstem eqn">(Mn.*?)\t(−1\.18)</p>\n'
        r'<p class="qstem eqn">(MnO.*?)\t(\+0\.95)</p>\n'
        r'<p class="qstem eqn">(Mn<sup>3\+.*?)\t(\+1\.54)</p>',
    r'<table class="qt center"><tr><td></td><td><i>E</i>' + STD + r' / V</td></tr>'
    r'<tr><td>\1</td><td>\2</td></tr><tr><td>\3</td><td>\4</td></tr><tr><td>\5</td><td>\6</td></tr></table>',
    rx=True)
sub(28, "e<sup>–</sup>", "e<sup>" + MINUS + "</sup>", count=3)
sub(28, "e–", "e" + MINUS, field="content_text", count=3)
sub(28, "E⦵ / V Mn2+(aq) + 2e" + MINUS + " ⇌ Mn(s) −1.18 MnO2(s) + 4H+(aq) + e" + MINUS
        + " ⇌ Mn3+(aq) + 2H2O(l) +0.95 Mn3+(aq) + e" + MINUS + " ⇌ Mn2+(aq) +1.54",
    "E⦵ / V Mn2+(aq) + 2e" + MINUS + " ⇌ Mn(s) | −1.18 MnO2(s) + 4H+(aq) + e" + MINUS
    + " ⇌ Mn3+(aq) + 2H2O(l) | +0.95 Mn3+(aq) + e" + MINUS + " ⇌ Mn2+(aq) | +1.54",
    field="content_text")

# ------------------------------------------------ 3. typed statements -> ol.stmts ----
STMT = re.compile(r'<p class="qstem eqn">(\d)(?:<b>\t</b>|\t)(.*?)</p>', re.S)
for qn in (6, 7, 8, 20, 22, 28):
    h = Q[qn]["content_html"]
    ms = list(STMT.finditer(h))
    nums = [int(m.group(1)) for m in ms]
    assert nums == list(range(1, len(ms) + 1)) and len(ms) in (3, 4), (qn, nums)
    # the statements must be consecutive paragraphs
    first, last = ms[0].start(), ms[-1].end()
    block = h[first:last]
    assert STMT.sub("", block).strip() == "", (qn, "non-statement text between statements")
    ol = '<ol class="stmts">' + "".join("<li>%s</li>" % m.group(2).strip() for m in ms) + "</ol>"
    Q[qn]["content_html"] = h[:first] + ol + h[last:]
    LOG.append("Q%d: %d typed statements -> ol.stmts" % (qn, len(ms)))

# ------------------------------------------------ 4. global tidy ----------
SUP = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789" + MINUS))
SUB = dict(zip("₀₁₂₃₄₅₆₇₈₉", "0123456789"))


def tidy(s, html):
    s = s.replace("‒", MINUS).replace("º", "°")
    s = re.sub(r"\b(mol|dm|s)[-–](?=\d)", lambda m: m.group(1) + MINUS, s)
    if html:
        s = s.replace('<sup class="pl-sym">⦵</sup>', STD)
        s = re.sub(r"<sup>[-–](?=\d)", "<sup>" + MINUS, s)
        s = re.sub(r"<sup>(\d?)–</sup>", lambda m: "<sup>" + m.group(1) + MINUS + "</sup>", s)
        s = s.replace("<b>\t</b>", "").replace("<b></b>", "")
        s = re.sub(r"<(sub|sup)>\s*</\1>", "", s)
        s = re.sub(r" +</(i|b|sub|sup)>", r"</\1> ", s)
        s = re.sub(r"</(i|b)> +(?=[.,)])", r"</\1>", s)
        s = re.sub(r" +</(p|td|li)>", r"</\1>", s)
        s = re.sub(r'(<p class="[^"]*">) +', r"\1", s)
        s = re.sub(r"<td>\t", "<td>", s)
    s = s.replace("\t", " ")
    s = re.sub(r"(?<=\S) {2,}(?=\S)", " ", s)
    return s.strip() if not html else s


for qn, r in Q.items():
    for key, html in (("content_html", True), ("content_text", False)):
        r[key] = tidy(r[key], html)
    for k, v in r["options"].items():
        r["options"][k] = tidy(v, False)
LOG.append("global: minus signs, degree sign, stray tabs, empty inline elements, space runs, "
           "standard-state sign markup")

# ---------------------------------------------------------------- GATE -----
bad = []
rank = {"block": 0, "option": 1, "inline": 2}
by_q = {}
for p in PLAN:
    by_q.setdefault(p["question"], []).append(p)
for qn in sorted(Q):
    r = Q[qn]
    ps = sorted(by_q.get(qn, []), key=lambda p: p["ordinal"])
    ks = [rank[p["kind"]] for p in ps]
    if ks != sorted(ks):
        bad.append("Q%d: plan order breaks block<option<inline" % qn)
    if [p["ordinal"] for p in ps] != list(range(1, len(ps) + 1)):
        bad.append("Q%d: ordinals not 1..n" % qn)
    nblock = sum(1 for p in ps if p["kind"] == "block")
    nopt = sum(1 for p in ps if p["kind"] == "option")
    nph = r["content_html"].count(FIG)
    if nph != nblock + (1 if nopt else 0):
        bad.append("Q%d: %d placeholders for %d block + %d option assets" % (qn, nph, nblock, nopt))
    if nopt and not r["content_html"].rstrip().endswith(FIG):
        bad.append("Q%d: option figures but the last element is not their placeholder" % qn)
    for p in ps:
        if p["kind"] == "inline" and 'data-asset="%s"' % p["storage_path"] not in r["content_html"]:
            bad.append("Q%d: inline %s is not in the html" % (qn, p["storage_path"]))
    for key in ("content_html", "content_text"):
        v = r[key]
        if "\x00" in v:
            bad.append("Q%d: NUL in %s" % (qn, key))
        if re.search("[-]", v):
            bad.append("Q%d: private-use glyph left in %s" % (qn, key))
        if "‒" in v or "º" in v:
            bad.append("Q%d: U+2012 / ordinal sign left in %s" % (qn, key))
        if re.search(r" {2,}", v) or "\t" in v:
            bad.append("Q%d: space run / tab left in %s" % (qn, key))
        if re.search(r"\b(mol|dm|s)[-–]\d", v):
            bad.append("Q%d: hyphen exponent left in %s" % (qn, key))
    for k, v in r["options"].items():
        if re.search("[-]", v) or re.search(r"\b(mol|dm|s)[-–]\d", v) or "\t" in v:
            bad.append("Q%d option %s: stray glyph / tab / hyphen exponent" % (qn, k))
    if sorted(r["options"]) != list("ABCD"):
        bad.append("Q%d: options %r" % (qn, sorted(r["options"])))
    if re.search(r"<(sub|sup|i|b)>\s*</\1>", r["content_html"]):
        bad.append("Q%d: empty inline element left" % qn)
    if re.search(r'<p class="qstem eqn">', r["content_html"]):
        bad.append("Q%d: typed statement left as a paragraph" % qn)
    if re.search(r"[₀-₉⁰-⁹]", r["content_html"] + r["content_text"]):
        bad.append("Q%d: Unicode sub/superscript left" % qn)
    if re.search(r'<sup class="pl-sym">', r["content_html"]):
        bad.append("Q%d: bare-sup standard-state sign left" % qn)
    if not r["content_text"].strip():
        bad.append("Q%d: empty content_text" % qn)
assert not bad, "GATE:\n" + "\n".join(bad)
assert sorted(Q) == list(range(1, 31))
assert len(PLAN) == 29, len(PLAN)
assert {p["storage_path"] for p in PLAN} == {
    f.name for f in Path(sys.argv[3]).glob("VJC_H2_P1_*.png")} if len(sys.argv) > 3 else True

PLAN.sort(key=lambda p: (p["question"], p["ordinal"]))
(DST / "questions.json").write_text(
    json.dumps([Q[k] for k in sorted(Q)], ensure_ascii=False, indent=1), encoding="utf-8")
(DST / "asset_plan.json").write_text(json.dumps(PLAN, indent=1), encoding="utf-8")
(DST / "patch_log.txt").write_text("\n".join(LOG), encoding="utf-8")
print("patched %d questions; %d assets (%d block, %d option, %d inline)" % (
    len(Q), len(PLAN), sum(p["kind"] == "block" for p in PLAN),
    sum(p["kind"] == "option" for p in PLAN), sum(p["kind"] == "inline" for p in PLAN)))
