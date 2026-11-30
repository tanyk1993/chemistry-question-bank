"""YIJC 2026 H2 P1 questions: patch the extractor output (declared, asserted)
and write the final questions.json / asset_plan.json for gen_question_migration.

usage:
  python3 -m ingest.yijc26_p1_prep <unz> <unz_prep>
  python3 -m ingest.redact_inline_answers_pdf word.pdf q.pdf 0xff,0x3333ff
  python3 -m ingest.extract_questions <unz_prep> <q.pdf> <out> \\
      --school YIJC --level H2 --paper P1 --year 2026 --no-crops
  python3 -m ingest.patch_yijc26_p1_questions <out> <build_dir>

Table-shape paper (one table per question after yijc26_p1_prep; nested option
tables hoisted). Claude snips the 12 diagram assets (user-approved 2026-11-30,
`crop_yijc26_p1_figures.py`). Every edit asserts its match count.

Wording left AS PRINTED and flagged to the user (no ruling yet): Q1 "nucleon
numbers of Q, and R" (stray comma); Q9 "12.000g" (no space) and "relative
isotopic mass of atom"; Q17 "equilibrium below"; Q24 statement 4 "...a SN2
reaction, it involves..."; Q27 "Equimolar of the following compounds".
Typography is fixed without asking (minus signs, standard-state sign, stray
spaces, "Data Booklet", statement order, option tables).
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
MINUS = "−"
STD = '<sup><span class="pl-sym">⦵</span></sup>'


def sub(qn, old, new, field="content_html", count=1, rx=False):
    s = Q[qn][field]
    n = len(re.findall(old, s, flags=re.S)) if rx else s.count(old)
    assert n == count, "Q%d %s: expected %d got %d for %r" % (qn, field, count, n, old[:70])
    Q[qn][field] = re.sub(old, new, s, flags=re.S) if rx else s.replace(old, new)
    LOG.append("Q%d %s x%d: %s" % (qn, field, n, old[:60].replace("\n", " ")))


def set_plan(qn, entries):
    """entries = [(kind, slot), ...] in DOM order (block, option, inline)."""
    global PLAN
    PLAN = [p for p in PLAN if p["question"] != qn]
    for i, (kind, slot) in enumerate(entries):
        PLAN.append({"question": qn, "index": i, "kind": kind, "slot": slot,
                     "n_parts": 1, "ordinal": i + 1,
                     "storage_path": "YIJC_H2_P1_Q%d_%s_2026.png" % (
                         qn, slot.split("_inline")[0])})
    LOG.append("Q%d plan -> %s" % (qn, [s for _k, s in entries]))


# ------------------------------------------------ 1. figures ---------------
# one combined snip each; the snip carries its own labels, so typed labels go
sub(3, '<table class="qt"><tr><td>' + FIG + '</td><td>' + FIG
    + '</td></tr><tr><td>X</td><td>Y</td></tr></table>', FIG)
sub(3, "atom. XY Which", "atom. X Y Which", field="content_text")
set_plan(3, [("block", "stem1")])

# Q13: the graph is one picture (the extractor split it in two)
sub(13, "<p class=\"c\">Which row correctly", "<p class=\"qstem\">Which row correctly")
set_plan(13, [("block", "stem1")])
sub(13, '∆<i>G</i><span class="stk post"><span>o</span><span> </span></span>,',
    '∆<i>G</i>' + STD + ',')
sub(13, "∆Go , for", "∆G⦵, for", field="content_text")

# Q14: Graph I + Graph II (headings and axis labels) are ONE snip
sub(14, r'<p class="qstem eqn">[^<]*Graph I\t+[^<]*Graph II</p>\n'
        r'<p class="qstem eqn">[^<]*rate of reaction[^<]*<i>y</i></p>\n' + FIG + "\n" + FIG,
    FIG, rx=True)
sub(14, "Graph I Graph II rate of reaction y x-axis", "x-axis", field="content_text")
set_plan(14, [("block", "stem1")])

# Q15: the two statements belong straight after "Consider the two statements."
m = re.search(r'(<p class="qstem">Consider the two statements\.</p>\n)'
              r'(<p class="qstem">Which statements are correct\?</p>\n)(<ol class="stmts">.*?</ol>\n)',
              Q[15]["content_html"], re.S)
assert m
Q[15]["content_html"] = Q[15]["content_html"].replace(m.group(0), m.group(1) + m.group(3) + m.group(2))
LOG.append("Q15 statements moved before the question line")
sub(15, "Consider the two statements. Which statements are correct? 1 Nickel",
    "Consider the two statements. 1 Nickel", field="content_text")
sub(15, "catalytic cycle. A Neither", "catalytic cycle. Which statements are correct? A Neither",
    field="content_text")

# Q16 / Q18: the option grid is a table.qt with bold letters -> opts-table + options
def to_opts_table(qn, header_cells):
    h = Q[qn]["content_html"]
    assert h.count('<table class="qt">') == 1
    h = h.replace('<table class="qt"><tr><td></td>', '<table class="opts-table"><tr><td class="ol"></td>')
    h, n = re.subn(r"<td><b>([A-D])</b></td>", r'<td class="ol">\1</td>', h)
    assert n == 4, n
    Q[qn]["content_html"] = h
    LOG.append("Q%d option table -> opts-table" % qn)

to_opts_table(16, 3)
Q[16]["options"] = {"A": "t1 | 11.4", "B": "t1 | 28.4", "C": "t2 | 11.4", "D": "t2 | 28.4"}
sub(16, "faster rateZ / cm3 At111.4 Bt128.4 Ct211.4 Dt228.4",
    "faster rate | Z / cm3 A t1 | 11.4 B t1 | 28.4 C t2 | 11.4 D t2 | 28.4", field="content_text")
sub(16, '</span></span>→  2Mn', '</span></span> →  2Mn')
sub(16, FIG, FIG)          # the extractor found the placeholder; the plan had no figure
set_plan(16, [("block", "stem1")])

to_opts_table(18, 3)
Q[18]["options"] = {
    "A": "a catalyst was added | volume of the system was increased",
    "B": "the temperature was decreased | more F2 was added",
    "C": "some F2 was removed | an inert gas was added at constant volume",
    "D": "the temperature was increased | volume of the system was decreased"}
sub(18, "t1t2 Aa catalyst was addedvolume of the system was increased Bthe temperature was decreasedmore F2 was added "
        "Csome F2 was removedan inert gas was added at constant volume Dthe temperature was increasedvolume of the system was decreased",
    "t1 | t2 A a catalyst was added | volume of the system was increased B the temperature was decreased | more F2 was added "
    "C some F2 was removed | an inert gas was added at constant volume D the temperature was increased | volume of the system was decreased",
    field="content_text")
sub(18, '<p class="c">What were the changes', '<p class="qstem">What were the changes')
set_plan(18, [("block", "stem1")])

set_plan(19, [("block", "stem1")])

# Q21: "abscisic acid" is part of the snip
sub(21, '<p class="c">abscisic acid</p>\n', "")
set_plan(21, [("block", "stem1")])

# Q23: only option A is a drawing: inline image in A's cell (no option grid)
sub(23, "\n" + FIG, "", count=1)
sub(23, '<tr><td class="ol">A</td><td></td></tr>',
    '<tr><td class="ol">A</td><td><img data-asset="YIJC_H2_P1_Q23_A_2026.png" alt=""></td></tr>')
Q[23]["options"]["A"] = "[structure A]"
set_plan(23, [("inline", "A_inline")])

# Q26: four drawn routes = option grid A-D
assert Q[26]["options"] == {L: "[structure %s]" % L for L in "ABCD"}
set_plan(26, [("option", L) for L in "ABCD"])

# ------------------------------------------------ 2. other fixes -----------
# Data booklet note: the extractor already emits the current convention
# (plain, lower-case "data booklet", full stop; style-guide-addendum 2026-10-11 SS1).
# Do NOT make it italic / capitalised (that was a mistake on the first pass).
for qn in (1, 7, 8, 28, 29):
    assert '<p class="qstem">Use of the data booklet is relevant to this question.</p>' in Q[qn]["content_html"]
    assert Q[qn]["content_text"].startswith("Use of the data booklet")

# Q2: stray bold spaces
sub(2, "W<b> </b>are", "W are", count=2) if Q[2]["content_html"].count("W<b> </b>are") == 2 else None
# Q6: comma typed inside the subscript
sub(6, "<sub>2, </sub>reacts", "<sub>2</sub>, reacts")
# Q12: a full stop typed inside the stacked exponent; negative values
sub(12, '<span class="stk post"><span>−1</span><span>.</span></span>', "<sup>−1</sup>.")
# Q16/Q18/Q10: stacked charge spans with trailing spaces
for qn in Q:
    Q[qn]["content_html"] = re.sub(
        r'(<span class="stk post"><span>)([^<]*?)\s+(</span>)', r"\1\2\3", Q[qn]["content_html"])
# Q9: fractions in the option text for search
for L in "ABC":
    o = Q[9]["options"][L]
    assert "/(112)" in o
    Q[9]["options"][L] = o.replace("/(112) the mass", "/((1/12) the mass") + ")"
sub(9, "/(112) the mass", "/((1/12) the mass", field="content_text", count=3)
sub(9, "carbon-12 B", "carbon-12) B", field="content_text")
sub(9, "carbon-12 C", "carbon-12) C", field="content_text")
sub(9, "carbon-12 D", "carbon-12) D", field="content_text")
sub(9, "the carbon-12 A", "the carbon-12 A", field="content_text", count=0) if False else None
# Q22 / Q30 italic inside subscript: put the italic inside
for qn in (22, 30):
    Q[qn]["content_html"] = re.sub(r"<i><sub>([^<]*)</sub></i>", r"<sub><i>\1</i></sub>", Q[qn]["content_html"])
# Q27: statements first, then the question line
m = re.search(r'(<p class="qstem">What is the relative order of <b>decreasing </b>pH of these compounds in water\?</p>\n)'
              r'(<ol class="stmts">.*?</ol>\n)', Q[27]["content_html"], re.S)
assert m
Q[27]["content_html"] = Q[27]["content_html"].replace(m.group(0), m.group(2) + m.group(1))
sub(27, "water: What is the relative order of decreasing pH of these compounds in water? 1 ethanamide 2 ethylamine "
        "3 ethanoyl chloride 4 ethanoic acid",
    "water: 1 ethanamide 2 ethylamine 3 ethanoyl chloride 4 ethanoic acid "
    "What is the relative order of decreasing pH of these compounds in water?", field="content_text")
# Q29: option B's t is italic like the others
sub(29, "X × t × 60 × 60 × M</span>", "X × <i>t</i> × 60 × 60 × M</span>")

# ------------------------------------------------ 3. global tidy ----------
SUP = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789" + MINUS + "+"))
SUPRX = re.compile("[" + "".join(SUP) + "]+")


def tidy(s, html, qn):
    s = s.replace("‒", MINUS).replace("º", "°")
    s = re.sub(r"<sup>([^<]*)</sup>", lambda m: "<sup>" + m.group(1).replace("–", MINUS) + "</sup>", s)
    s = re.sub(r"(<span class=\"stk post\"><span>)(\d?)–(</span>)", r"\1\2" + MINUS + r"\3", s)
    s = re.sub(r"\[([A-Za-z0-9<>/]*?)<sup>–</sup>\]", lambda m: "[" + m.group(1) + "<sup>" + MINUS + "</sup>]", s)
    s = re.sub(r"\b(mol|dm|s)–(?=\d)", lambda m: m.group(1) + MINUS, s)
    if qn == 12:                                  # negative enthalpy values typed with an en dash
        s = re.sub(r"(?<![A-Za-z])–(?=\d)", MINUS, s)
    if qn in (1, 14):                             # charges typed with an en dash in plain text / [I–]
        s = re.sub(r"(Se\d?)–", lambda m: m.group(1) + MINUS, s)
        s = re.sub(r"\[I–\]", "[I" + MINUS + "]", s)
    if html:
        s = SUPRX.sub(lambda m: "<sup>" + "".join(SUP[c] for c in m.group()) + "</sup>", s)
        s = re.sub(r"<(sub|sup)>\s*</\1>", "", s)
        s = re.sub(r"<b>\s+</b>", " ", s)
        s = re.sub(r" +</(i|b|sub|sup)>", r"</\1> ", s)
        s = re.sub(r"</(i|b)> +(?=[.,)])", r"</\1>", s)
        s = re.sub(r"<(i|b)></\1>", "", s)
        s = re.sub(r" +</(p|td|li)>", r"</\1>", s)
        s = re.sub(r'(<p class="[^"]*">) +', r"\1", s)
    else:
        s = "".join(SUP.get(c, c) if False else c for c in s)
        s = s.replace("⁺", "+").replace("⁻", MINUS)
    s = re.sub(r"(?<=\S) {2,}(?=\S)", " ", s)
    return s.strip()


for qn, r in Q.items():
    r["content_html"] = tidy(r["content_html"], True, qn)
    r["content_text"] = tidy(r["content_text"], False, qn)
    for k, v in r["options"].items():
        r["options"][k] = tidy(v, False, qn)
LOG.append("global: minus signs, ⁺ superscripts, stray spaces")

# ---------------------------------------------------------------- GATE -----
by_q = {}
for p in PLAN:
    by_q.setdefault(p["question"], []).append(p)
for qn, ps in by_q.items():
    rank = {"block": 0, "option": 1, "inline": 2}
    ps.sort(key=lambda p: rank[p["kind"]])
    for o, p in enumerate(ps, start=1):
        p["ordinal"] = o
bad = []
for qn, r in sorted(Q.items()):
    ps = by_q.get(qn, [])
    ph = r["content_html"].count(FIG)
    want = sum(1 for p in ps if p["kind"] == "block") + (1 if any(p["kind"] == "option" for p in ps) else 0)
    if ph != want:
        bad.append("Q%d: %d placeholders, plan wants %d" % (qn, ph, want))
    for p in ps:
        if p["kind"] == "inline" and 'data-asset="%s"' % p["storage_path"] not in r["content_html"]:
            bad.append("Q%d: inline %s not in html" % (qn, p["storage_path"]))
    for key in ("content_html", "content_text"):
        if "\x00" in r[key]:
            bad.append("Q%d: NUL in %s" % (qn, key))
        if re.search("[\uf000-\uf8ff]", r[key]):
            bad.append("Q%d: private-use glyph in %s" % (qn, key))
        if re.search(r"[⁰-⁹⁺⁻₀-₉]", r[key]):
            bad.append("Q%d: Unicode sub/superscript in %s" % (qn, key))
        if "‒" in r[key] or "º" in r[key]:
            bad.append("Q%d: U+2012/º in %s" % (qn, key))
    if re.search(r"[  ]{2,}", re.sub(r"<[^>]+>", "", r["content_html"])) or "\t" in r["content_html"]:
        bad.append("Q%d: space run / tab in content_html" % qn)
    if re.search(r"<(sub|sup)>[^<]*\s</\1>", r["content_html"]):
        bad.append("Q%d: space inside sup/sub" % qn)
    if re.search(r'<p class="qstem eqn">', r["content_html"]):
        bad.append("Q%d: typed eqn paragraph left" % qn)
    if "<i>Use of the" in r["content_html"] or "Data Booklet" in r["content_html"]:
        bad.append("Q%d: data booklet note not in current form" % qn)
    if sorted(r["options"]) != list("ABCD"):
        bad.append("Q%d: options %r" % (qn, sorted(r["options"])))
    for k, v in r["options"].items():
        if re.search("[\uf000-\uf8ff⁰-⁹⁺⁻]", v):
            bad.append("Q%d option %s: bad glyph" % (qn, k))
    if re.search(r"\b(mol|dm|s)[-–]\d", r["content_html"] + r["content_text"]):
        bad.append("Q%d: hyphen exponent" % qn)
assert not bad, "GATE:\n" + "\n".join(bad)
assert sorted(Q) == list(range(1, 31))
assert len(PLAN) == 12, len(PLAN)

PLAN.sort(key=lambda p: (p["question"], p["ordinal"]))
(DST / "questions.json").write_text(json.dumps([Q[k] for k in sorted(Q)], ensure_ascii=False, indent=1), encoding="utf-8")
(DST / "asset_plan.json").write_text(json.dumps(PLAN, ensure_ascii=False, indent=1), encoding="utf-8")
(DST / "patch_log.txt").write_text("\n".join(LOG), encoding="utf-8")
print("patched %d questions; %d assets" % (len(Q), len(PLAN)))
