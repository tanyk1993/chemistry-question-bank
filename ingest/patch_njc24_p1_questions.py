"""NJC 2024 H2 P1 questions: patch the extractor output (declared, asserted) and write the final
questions.json / asset_plan.json for gen_question_migration.

usage:
  python3 -m ingest.njc24_p1_prep <unz> <unz_prep>
  python3 -m ingest.extract_questions <unz_prep> <word.pdf> <out> \
      --school NJC --level H2 --paper P1 --year 2024 --no-crops
  python3 -m ingest.patch_njc24_p1_questions <out> <build_dir>
  python3 ingest/crop_njc24_p1_figures.py <word.pdf> <snips_dir>      (18 assets, Claude's snips)

Table-shape paper, answers typed into the same file (stripped by njc24_p1_prep).

Figures. The extractor's plan (36 pictures) is REPLACED by the 18 cropped assets below:
  Q5, Q8, Q10, Q14: the drawn reaction arrows are typed (-> / ⇌), no asset;
  Q12: the three equilibria (Ka-labelled arrows) = stem1, the species graph = stem2;
  Q22, Q23, Q26, Q27, Q29: one stem figure each; Q24, Q25: option figures A-D;
  Q30: the three statement structures (slots 1, 2, 3, inside ol.stmts).

Declared edits (standing rulings: typos, grammar and typography fixed, flagged in the log):
  ALL  hand-typed runs of spaces/tabs collapsed; empty <b> </b> runs dropped; trailing spaces
       moved out of <sup>/<sub>; italic-wrapped subscripts un-italicised; "x" between numbers -> ×;
       en dash / hyphen inside superscripts -> minus U+2212; "<sup>o</sup>C" -> "°C"
  Q4   the two hand-bulleted criteria -> ul.stmts
  Q5   2H2O2(aq) -> 2H2O(l) + O2(g) typed (drawn arrow)
  Q7   "The equilibrium yield ... are shown" -> "is shown"; ∆H values with a true minus
  Q8   PCl5 ⇌ PCl3 + Cl2 typed (drawn arrow)
  Q10  H2O ⇌ H+ + OH− typed inline (drawn arrow); OH– -> OH−
  Q11  "1,2 and 3" -> "1, 2 and 3"
  Q12  equilibria + graph as two figures; options A-D rebuilt (Word auto-numbered letters are
       invisible to the parser)
  Q14  the four equilibria typed with ⇌ (drawn arrows); "Some relationship ... are" ->
       "Some relationships ... are"
  Q15  option A (B | Al) restored: the parser lost the highlighted row
  Q16  option D "Sulfuric acid act" -> "acts"
  Q17  "Equal amount of two" -> "Equal amounts of two"
  Q22  "nickel (II)" -> "nickel(II)"; option D "Increases" -> "Increase"
Left as printed (flagged to the user, not ruled yet): Q26 "to form a halohydrin" (the scheme and
the answer show a cyanohydrin).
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
CL = '<i class="el">l</i>'


def sub(qn, old, new, field="content_html", count=1, rx=False):
    s = Q[qn][field]
    n = len(re.findall(old, s, flags=re.S)) if rx else s.count(old)
    assert n == count, "Q%d %s: expected %d got %d for %r" % (qn, field, count, n, old[:70])
    Q[qn][field] = re.sub(old, new, s, flags=re.S) if rx else s.replace(old, new)
    LOG.append("Q%d %s x%d: %s" % (qn, field, n, old[:60].replace("\n", " ")))


def text_of(html):
    """Search text: inline tags vanish without a space (NH<sub>3</sub> -> NH3), block tags and
    table cells become a space; a figure placeholder leaves nothing."""
    t = html.replace('<div class="fig">figure</div>', " ")
    t = re.sub(r"</?(sub|sup|i|b|span)\b[^>]*>", "", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = t.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&").replace("&emsp;", " ")
    return re.sub(r"\s+", " ", t).strip()


def set_html(qn, html, why):
    Q[qn]["content_html"] = html
    Q[qn]["content_text"] = text_of(html)
    LOG.append("Q%d rebuilt: %s" % (qn, why))


def opts_table(opts):
    return '<table class="opts-table">' + "".join(
        '<tr><td class="ol">%s</td><td>%s</td></tr>' % (k, v) for k, v in opts) + "</table>"


# ------------------------------------------------------------ per-question edits ----
# Q4 criteria list
sub(4, '<p class="qstem">The first compound has a larger bond angle than the second compound. </p>\n'
       '<p class="qstem">The second compound is more polar than the first compound.</p>',
    '<ul class="stmts"><li>The first compound has a larger bond angle than the second compound.</li>'
    '<li>The second compound is more polar than the first compound.</li></ul>')

# Q5 equation
sub(5, FIG + '\n<p class="c">2H<sub>2</sub>O<sub>2</sub> (aq)             2H<sub>2</sub>O (<i class="el">l</i>) + O<sub>2</sub>(g)</p>',
    '<p class="c">2H<sub>2</sub>O<sub>2</sub>(aq) → 2H<sub>2</sub>O(<i class="el">l</i>) + O<sub>2</sub>(g)</p>')

# Q7
sub(7, "at different conditions are shown", "at different conditions is shown")
sub(7, "at different conditions are shown", "at different conditions is shown", field="content_text")
sub(7, "= –100", "= −100", count=2)
sub(7, "mol<sup>-1 </sup>", "mol<sup>−1</sup>", count=4)
for k in "ABCD":
    v = re.sub(r"\s+", " ", Q[7]["options"][k]).replace("–", "−").replace("mol-1", "mol−1")
    Q[7]["options"][k] = v

# Q8 equation
sub(8, FIG + '\n<p class="qstem">PC<i class="el">l</i><sub>5</sub> decomposes as shown.</p>\n'
       '<p class="c">PC<i class="el">l</i><i><sub>5</sub></i>(g)         PC<i class="el">l</i><i><sub>3</sub></i>(g) + C<i class="el">l</i><i><sub>2</sub></i>(g)</p>',
    '<p class="qstem">PC%s<sub>5</sub> decomposes as shown.</p>\n'
    '<p class="c">PC%s<sub>5</sub>(g) %s PC%s<sub>3</sub>(g) + C%s<sub>2</sub>(g)</p>' % (CL, CL, EQ, CL, CL))
sub(8, "PC<i class=\"el\">l</i><i><sub>3</sub></i><i>.</i>", "PC<i class=\"el\">l</i><sub>3</sub>.")

# Q10 inline equilibrium
sub(10, 'for the ionisation of water, H<sub>2</sub>O</p>\n' + FIG + '\n<p class="qstem"> H<sup>+</sup> + OH<sup>–</sup>, at different',
    'for the ionisation of water, H<sub>2</sub>O %s H<sup>+</sup> + OH<sup>−</sup>, at different' % EQ)
sub(10, "[OH<sup>–</sup>]", "[OH<sup>−</sup>]")
# the Kw table: one cell per value, not three values joined by <br> in one cell
sub(10, r"<tr><td>0<br>25<br>50</td><td>(.*?)<br>(.*?)<br>(.*?)</td></tr>",
    r"<tr><td>0</td><td>\1</td></tr><tr><td>25</td><td>\2</td></tr><tr><td>50</td><td>\3</td></tr>",
    rx=True)
Q[10]["options"]["A"] = Q[10]["options"]["A"].replace("OH–", "OH−")

# Q11
sub(11, "<td>1,2 and 3</td>", "<td>1, 2 and 3</td>")
Q[11]["options"]["A"] = "1, 2 and 3"

# Q12 rebuilt
q12_opts = [("A", "2.0 × 10<sup>−10</sup>"), ("B", "7.9 × 10<sup>−8</sup>"),
            ("C", "2.0 × 10<sup>−5</sup>"), ("D", "6.3 × 10<sup>−3</sup>")]
set_html(12, "\n".join([
    '<p class="qstem">Phosphoric acid is a tribasic acid.</p>',
    FIG,
    '<p class="qstem">The graph shows the fraction of each species at different pH.</p>',
    FIG,
    '<p class="qstem">What is the numerical value of <i>K</i><sub>a2</sub>?</p>',
    opts_table(q12_opts)]), "equilibria (stem1) + graph (stem2), options rebuilt")
Q[12]["options"] = {k: text_of(v) for k, v in q12_opts}
assert Q[12]["options"]["B"] == "7.9 × 10−8"
Q[12]["content_text"] = ("Phosphoric acid is a tribasic acid. H3PO4 ⇌ H2PO4− + H+ (Ka1) "
                         "H2PO4− ⇌ HPO42− + H+ (Ka2) HPO42− ⇌ PO43− + H+ (Ka3) "
                         "The graph shows the fraction of each species at different pH. "
                         "What is the numerical value of Ka2?")

# Q14 equilibria
old14 = Q[14]["content_html"]
i0 = old14.index('<p class="qstem">AgC<i class="el">l</i>(s)  </p>')
i1 = old14.index('<p class="qstem">Some relationship')
eqs = [
    "AgC%s(s) %s AgC%s(aq) &emsp;&emsp; ∆G<sub>1</sub>" % (CL, EQ, CL),
    "AgC%s(aq) + 2NH<sub>3</sub>(aq) %s Ag(NH<sub>3</sub>)<sub>2</sub>C%s(aq) &emsp;&emsp; ∆G<sub>2</sub>" % (CL, EQ, CL),
    "AgBr(s) %s AgBr(aq) &emsp;&emsp; ∆G<sub>3</sub>" % EQ,
    "AgBr(aq) + 2NH<sub>3</sub>(aq) %s Ag(NH<sub>3</sub>)<sub>2</sub>Br(aq) &emsp;&emsp; ∆G<sub>4</sub>" % EQ,
]
assert old14[i0:i1].count(FIG) == 4
Q[14]["content_html"] = old14[:i0] + "\n".join('<p class="qstem">%s</p>' % e for e in eqs) + "\n" + old14[i1:]
LOG.append("Q14 four equilibria typed with ⇌")
sub(14, "Some relationship between", "Some relationships between")

# Q15 option A
sub(15, '<tr><td class="ol">A</td><td></td><td></td></tr>',
    '<tr><td class="ol">A</td><td>B</td><td>A<i class="el">l</i></td></tr>')
Q[15]["options"]["A"] = "B | Al"

# Q16, Q17, Q22 wording
sub(16, "Sulfuric acid act as", "Sulfuric acid acts as")
Q[16]["options"]["D"] = Q[16]["options"]["D"].replace(" act as", " acts as")
sub(17, "Equal amount of two", "Equal amounts of two")
sub(17, "Equal amount of two", "Equal amounts of two", field="content_text")
sub(22, "nickel (II)", "nickel(II)")
sub(22, "<td>Increases the surface", "<td>Increase the surface")
Q[22]["options"]["A"] = Q[22]["options"]["A"].replace("nickel (II)", "nickel(II)")
Q[22]["options"]["D"] = Q[22]["options"]["D"].replace("Increases", "Increase")

# Q23: one picture
sub(23, (FIG + "\n") * 4, FIG + "\n")

# ------------------------------------------------------------ generic typography ----
for qn, r in Q.items():
    h = r["content_html"]
    h = re.sub(r"<b>\s*</b>", "", h)
    h = re.sub(r"<i>(<su[bp]>[^<]*</su[bp]>)</i>", r"\1", h)
    h = re.sub(r"(\s+)</(sup|sub)>", r"</\2>\1", h)
    h = re.sub(r"<(sup|sub)>(\s+)", r"\2<\1>", h)
    h = re.sub(r"\s*<sup>o</sup>\s*C\b", " °C", h)
    h = re.sub(r"(\d) x (10)", r"\1 × \2", h)
    h = re.sub(r"<sup>[–-](\d+)</sup>", r"<sup>−\1</sup>", h)
    h = re.sub(r"<sup>(\d*)[–-]</sup>", r"<sup>\1−</sup>", h)
    h = h.replace("\t", " ")
    h = re.sub(r"(?<=\S) {2,}", " ", h)
    h = re.sub(r"<(i|b)>\s*</\1>", "", h)
    h = re.sub(r"(\s+)</(i|b)>", r"</\2>\1", h)
    h = re.sub(r"(<(?:p|td|li)\b[^>]*>) +", r"\1", h)
    h = re.sub(r" +(?=</(p|td|li)>)", "", h)
    r["content_html"] = h
    if qn != 12:                     # Q12 keeps its hand-written text (equilibria are a figure)
        r["content_text"] = text_of(h)
    r["options"] = {k: re.sub(r"\s+", " ", v).strip() for k, v in r["options"].items()}

sub(10, "<sub>w</sub>/ mol", "<sub>w</sub> / mol")
Q[10]["content_text"] = text_of(Q[10]["content_html"])

# ------------------------------------------------------------ asset plan ----
ASSETS = {12: [("block", "stem1"), ("block", "stem2")],
          22: [("block", "stem1")], 23: [("block", "stem1")],
          24: [("option", s) for s in "ABCD"], 25: [("option", s) for s in "ABCD"],
          26: [("block", "stem1")], 27: [("block", "stem1")], 29: [("block", "stem1")],
          30: [("block", "1"), ("block", "2"), ("block", "3")]}
PLAN = []
for qn, items in sorted(ASSETS.items()):
    for i, (kind, slot) in enumerate(items):
        PLAN.append({"question": qn, "index": i, "kind": kind, "slot": slot, "n_parts": 1,
                     "ordinal": i + 1, "storage_path": "NJC_H2_P1_Q%d_%s_2024.png" % (qn, slot)})

# ---------------------------------------------------------------- GATE -----
bad = []
for qn, r in sorted(Q.items()):
    ps = [p for p in PLAN if p["question"] == qn]
    want = sum(1 for p in ps if p["kind"] == "block") + (1 if any(p["kind"] == "option" for p in ps) else 0)
    if r["content_html"].count(FIG) != want:
        bad.append("Q%d: %d placeholders, plan wants %d" % (qn, r["content_html"].count(FIG), want))
    for key in ("content_html", "content_text"):
        if "\x00" in r[key] or "\t" in r[key] or re.search(r"\S {2,}", r[key]):
            bad.append("Q%d: NUL/tab/double space in %s" % (qn, key))
    if "<br>" in r["content_html"] or re.search(r"<b>\s*</b>", r["content_html"]):
        bad.append("Q%d: <br> or empty <b>" % qn)
    if sorted(r["options"]) != list("ABCD") or not all(r["options"].values()):
        bad.append("Q%d: options %r" % (qn, r["options"]))
    if not r["content_text"]:
        bad.append("Q%d: empty content_text" % qn)
assert not bad, "\n".join(bad)
assert len(PLAN) == 18 and sorted(Q) == list(range(1, 31))

(DST / "questions.json").write_text(json.dumps([Q[k] for k in sorted(Q)], ensure_ascii=False, indent=1), encoding="utf-8")
(DST / "asset_plan.json").write_text(json.dumps(PLAN, ensure_ascii=False, indent=1), encoding="utf-8")
(DST / "patch_log.txt").write_text("\n".join(LOG), encoding="utf-8")
print("patched %d questions; %d assets" % (len(Q), len(PLAN)))
