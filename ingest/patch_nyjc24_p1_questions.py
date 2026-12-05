"""NYJC 2024 H2 P1 questions: patch the extractor output (declared, asserted) and write the
final questions.json / asset_plan.json for gen_question_migration.

usage:
  python3 -m ingest.nyjc24_p1_prep <unz> <unz_prep>
  python3 -m ingest.extract_questions <unz_prep> <word.pdf> <out> \
      --school NYJC --level H2 --paper P1 --year 2024 --no-crops
  python3 -m ingest.patch_nyjc24_p1_questions <out> <build_dir>
  python3 ingest/crop_nyjc24_p1_figures.py <word.pdf> <snips_dir>   (27 assets, Claude's snips)

Table-shape paper (question numbers and some option letters were Word auto-numbering; typed in
by nyjc24_p1_prep). Question paper only: no answers in this file.

Figures. The extractor's plan (36 pictures) is REPLACED by the 27 cropped assets below:
  Q13: the drawn equilibrium arrow is typed (⇌), no asset;
  Q5, Q14, Q16, Q18, Q20, Q26, Q27, Q28: one stem figure each;
  Q17: stem1 = the 2-methylbutane chlorination equation, stem2 = the energy profiles (the options
       A-D are labels inside stem2: options "[profile A]" ...);
  Q19: stem1 = the hydrolysis scheme, stem2 = the four-step mechanism;
  Q21, Q25: stem1 = the reaction scheme, options A-D as figures;
  Q22: the two compounds as ONE figure (the extractor's two-cell layout table is dropped);
  Q24: the four structures in the table's first row (slots 1-4, one per cell).

Declared edits (standing rulings: typos, grammar and typography fixed, flagged in the log):
  ALL  runs of spaces/tabs collapsed (tabs inside equations -> em spaces); element l written
       as <i class="el">l</i> in Cl, Al and (l); en dashes in superscripts -> U+2212; the
       standard-state sign as <span class="pl-sym">⦵</span> (Q10, Q28)
  Q5   "two distinct layers is observed" -> "are observed"
  Q8   "The contents of the boiling tube was shaken" -> "were shaken"
  Q11  ∆Hf printed with no standard-state sign: written ∆H<sub>f</sub>
  Q13  N2(g) + 3H2(g) ⇌ 2NH3(g)  ∆H < 0 typed on one line (drawn arrow)
  Q15  "magnitude of Ksp" made the options table's column header
  Q16  the two bullets -> ul.stmts; "Lenacapavir" caption centred
  Q24  "Which statement explains" -> "Which statements explain" (options combine statements)
  Q25  full stop added after "at 30 °C"
  Q26  "exist as" -> "exists as"; "α−carboxyl", "α−amino" hyphenated
  Q28  "Which of the step below" -> "Which of the steps below"
  Q29  the three bullets -> ul.stmts; "set up as follows" + colon; "At room temperature
       pressure" -> "At room temperature and pressure"; "universal indicator added" ->
       "universal indicator is added"
Left as printed (flagged to the user): Q17 step 1 "R−H + Cl• → R• + HX" (HCl intended?).
"""
import json
import re
import sys
from pathlib import Path

SRC = Path(sys.argv[1])
DST = Path(sys.argv[2])
DST.mkdir(parents=True, exist_ok=True)
Q = {r["question_number"]: r for r in json.loads((SRC / "questions.json").read_text())}
LOG = []
FIG = '<div class="fig">figure</div>'
EQ = "⇌"
MINUS = "−"
EM = "&emsp;&emsp;"
PL = '<span class="pl-sym">⦵</span>'


def sub(qn, old, new, field="content_html", count=1, rx=False):
    s = Q[qn][field]
    n = len(re.findall(old, s, flags=re.S)) if rx else s.count(old)
    assert n == count, "Q%d %s: expected %d got %d for %r" % (qn, field, count, n, old[:70])
    Q[qn][field] = re.sub(old, new, s, flags=re.S) if rx else s.replace(old, new)
    LOG.append("Q%d %s x%d: %s" % (qn, field, n, old[:60].replace("\n", " ")))


def text_of(html):
    """Search text: inline tags vanish without a space (NH<sub>3</sub> -> NH3), block tags and
    table cells become a space; a figure placeholder leaves nothing."""
    t = html.replace(FIG, " ")
    t = re.sub(r'<span class="fnum">([^<]*)</span><span class="fden">([^<]*)</span>', r"\1/\2", t)
    t = re.sub(r"</?(sub|sup|i|b|span)\b[^>]*>", "", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = t.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&").replace("&emsp;", " ")
    return re.sub(r"\s+", " ", t).strip()


def on_text(html, fn):
    """Apply fn to the text between tags only (never inside a tag)."""
    return re.sub(r"(?<=>)([^<]+)", lambda m: fn(m.group(1)), ">" + html)[1:]


# ------------------------------------------------------------ per-question edits ----
sub(5, "two distinct layers is observed", "two distinct layers are observed")
sub(8, "The contents of the boiling tube was shaken", "The contents of the boiling tube were shaken")

# Q10 standard-state signs (stacked over the subscript)
sub(10, "<span><sup>Ɵ</sup></span>", "<span>%s</span>" % PL, count=3)
Q[10]["options"] = {k: v.replace("Ɵ", "⦵") for k, v in Q[10]["options"].items()}

# Q11 no standard-state sign printed
sub(11, '<span class="stk post"><span></span><span>f</span></span>', "<sub>f</sub>", count=2)
sub(11, "\t\t", EM)

# Q13 equation on one line, arrow typed
sub(13, '<p class="qstem">N<sub>2</sub>(g)  +  3H<sub>2</sub>(g)  </p>\n' + FIG + "\n"
        '<p class="qstem eqn">  2NH<sub>3</sub>(g)\t∆<i>H</i> &lt; 0</p>',
    '<p class="qstem eqn">N<sub>2</sub>(g) + 3H<sub>2</sub>(g) %s 2NH<sub>3</sub>(g)%s∆<i>H</i> &lt; 0</p>'
    % (EQ, EM))

sub(14, "\t", EM, count=2)

# Q15 column header into the options table
sub(15, '<p class="c">magnitude of <i>K</i><sub>sp</sub></p>\n<table class="opts-table">',
    '<table class="opts-table"><tr><td class="ol"></td><td></td>'
    '<td>magnitude of <i>K</i><sub>sp</sub></td></tr>')

# Q16 bullets and caption
sub(16, '<p class="qstem">Lenacapavir</p>', '<p class="c">Lenacapavir</p>')
sub(16, '<p class="qstem eqn">•\tall N atoms in Lenacapavir are sp<sup>2</sup> hybridised, </p>\n'
        '<p class="qstem eqn">•\thalogen atoms bonded to sp<sup>2</sup> carbon atoms are sp<sup>2</sup> hybridised.</p>',
    '<ul class="stmts"><li>all N atoms in Lenacapavir are sp<sup>2</sup> hybridised,</li>'
    '<li>halogen atoms bonded to sp<sup>2</sup> carbon atoms are sp<sup>2</sup> hybridised.</li></ul>')

# Q17 steps; options are labels inside the energy-profile figure
sub(17, "step 1\t", "step 1" + EM)
sub(17, "step 2\t", "step 2" + EM)
Q[17]["options"] = {L: "[profile %s]" % L for L in "ABCD"}
LOG.append("Q17 options -> [profile A-D] (labels are inside the figure)")

# Q22 two structures -> one figure
sub(22, '<table class="qt"><tr><td>%s</td><td>%s</td></tr></table>' % (FIG, FIG), FIG)

sub(24, "Which statement explains the trend", "Which statements explain the trend")
sub(25, "at 30 °C</p>", "at 30 °C.</p>")
sub(26, "exist as a triprotic", "exists as a triprotic")
sub(26, "α−carboxyl", "α-carboxyl")
sub(26, "α−amino group", "α-amino group")

sub(28, '<span class="stk post"><span>Ɵ</span><span>cell</span></span>',
    '<span class="stk post"><span>%s</span><span>cell</span></span>' % PL)
sub(28, "Which of the step below", "Which of the steps below")

sub(29, '<p class="qstem">An electrolytic cell is set up as follows</p>\n'
        '<p class="qstem">Platinum cathode</p>\n<p class="qstem">Platinum anode</p>\n'
        '<p class="qstem">Electrolyte of 2 mol dm<sup>−3</sup> Na<sub>2</sub>SO<sub>4</sub>(aq)</p>',
    '<p class="qstem">An electrolytic cell is set up as follows:</p>\n'
    '<ul class="stmts"><li>platinum cathode</li><li>platinum anode</li>'
    '<li>electrolyte of 2 mol dm<sup>−3</sup> Na<sub>2</sub>SO<sub>4</sub>(aq)</li></ul>')
sub(29, "At room temperature pressure", "At room temperature and pressure")
sub(29, "and universal indicator added", "and universal indicator is added")

# ------------------------------------------------------------ generic typography ----
def el_l(t):
    t = re.sub(r"(?<![A-Za-z])Cl(?![a-z])", 'C<i class="el">l</i>', t)
    t = re.sub(r"(?<![A-Za-z])Al(?![a-z])", 'A<i class="el">l</i>', t)
    t = t.replace("(l)", '(<i class="el">l</i>)')
    return t


for qn, r in Q.items():
    h = r["content_html"]
    h = on_text(h, el_l)
    h = re.sub(r"<b>\s*</b>", "", h)
    h = re.sub(r"(\s+)</(sup|sub)>", r"</\2>\1", h)
    h = re.sub(r"<sup>[–-](\d+)</sup>", r"<sup>−\1</sup>", h)
    h = re.sub(r"<sup>(\d*)[–-]</sup>", r"<sup>\1−</sup>", h)
    h = h.replace("\t", " ")
    h = re.sub(r"(?<=\S) {2,}", " ", h)
    h = re.sub(r"(<(?:p|td|li)\b[^>]*>) +", r"\1", h)
    h = re.sub(r" +(?=</(p|td|li)>)", "", h)
    r["content_html"] = h
    r["content_text"] = text_of(h)
    r["options"] = {k: re.sub(r"\s+", " ", v).replace("–", MINUS).strip()
                    for k, v in r["options"].items()}

# ------------------------------------------------------------ asset plan ----
B = lambda *s: [("block", x) for x in s]
ASSETS = {5: B("stem1"), 14: B("stem1"), 16: B("stem1"), 17: B("stem1", "stem2"),
          18: B("stem1"), 19: B("stem1", "stem2"), 20: B("stem1"),
          21: B("stem1") + [("option", s) for s in "ABCD"], 22: B("stem1"),
          24: B("1", "2", "3", "4"),
          25: B("stem1") + [("option", s) for s in "ABCD"],
          26: B("stem1"), 27: B("stem1"), 28: B("stem1")}
PLAN = []
for qn, items in sorted(ASSETS.items()):
    for i, (kind, slot) in enumerate(items):
        PLAN.append({"question": qn, "index": i, "kind": kind, "slot": slot, "n_parts": 1,
                     "ordinal": i + 1, "storage_path": "NYJC_H2_P1_Q%d_%s_2024.png" % (qn, slot)})

# ---------------------------------------------------------------- GATE -----
bad = []
for qn, r in sorted(Q.items()):
    ps = [p for p in PLAN if p["question"] == qn]
    want = sum(1 for p in ps if p["kind"] == "block") + (1 if any(p["kind"] == "option" for p in ps) else 0)
    if r["content_html"].count(FIG) != want:
        bad.append("Q%d: %d placeholders, plan wants %d" % (qn, r["content_html"].count(FIG), want))
    for key in ("content_html", "content_text"):
        if "\x00" in r[key] or "\t" in r[key] or re.search(r"\S {2,}", r[key]) or "Ɵ" in r[key]:
            bad.append("Q%d: NUL/tab/double space/Ɵ in %s" % (qn, key))
    if "<br>" in r["content_html"] or "√" in r["content_html"]:
        bad.append("Q%d: <br> or literal √" % qn)
    if re.search(r'stk post"><span></span>', r["content_html"]):
        bad.append("Q%d: empty stacked superscript" % qn)
    if sorted(r["options"]) != list("ABCD") or not all(r["options"].values()):
        bad.append("Q%d: options %r" % (qn, r["options"]))
    if "data booklet" in r["content_html"].lower():
        assert '<p class="qstem">Use of the data booklet is relevant to this question.</p>' in r["content_html"], qn
assert not bad, "\n".join(bad)
assert len(PLAN) == 27 and sorted(Q) == list(range(1, 31))

(DST / "questions.json").write_text(json.dumps([Q[k] for k in sorted(Q)], ensure_ascii=False, indent=1), encoding="utf-8")
(DST / "asset_plan.json").write_text(json.dumps(PLAN, ensure_ascii=False, indent=1), encoding="utf-8")
(DST / "patch_log.txt").write_text("\n".join(LOG), encoding="utf-8")
print("patched %d questions; %d assets" % (len(Q), len(PLAN)))
