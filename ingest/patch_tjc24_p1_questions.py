"""TJC 2024 H2 P1 (9729/01): patch the extractor output (declared, asserted).

usage:
  python3 -m ingest.tjc24_p1_prep <unz> <unz_prep>
  python3 -m ingest.extract_questions <unz_prep> <word.pdf> <out> \
      --school TJC --level H2 --paper P1 --year 2024 --no-crops
  python3 -m ingest.crop_tjc24_p1_figures <word.pdf> <snips>
  python3 -m ingest.patch_tjc24_p1_questions <out> <build_dir>

Wording changes to the school's text (told to the user before the SQL): Q1
"Chlorine radical is one of"; Q2 "a cation and an anion that have"; Q10 final
full stop; Q12 "negligible"; Q14 "remains unchanged when the reaction is";
Q15 "of A present", "Which of the following statements", "units ... are";
Q17 "chiral centres", "statements about compound S is"; Q22 "an addition
reaction", "energy profiles", standard data booklet line; Q29 "1, 2 and 3".
Typography: times sign, standard-state symbol, U+2212, arrow in Q27.

This builds all 30 questions.  Q8 (Charles' Law, not in syllabus: students need not know the laws by name)
was removed from the bank afterwards by a patch SQL, so the live paper has 29.
"""
import json
import re
import sys
from pathlib import Path

SRC, DST = Path(sys.argv[1]), Path(sys.argv[2])
DST.mkdir(parents=True, exist_ok=True)
Q = {r["question_number"]: r for r in json.loads((SRC / "questions.json").read_text(encoding="utf-8"))}
FIG = '<div class="fig">figure</div>'
MINUS, EN, PLIM = "\u2212", "\u2013", '<sup><span class="pl-sym">\u29b5</span></sup>'
DB = '<p class="qstem">Use of the data booklet is relevant to this question.</p>'


def stk(sup, sub_):
    return '<span class="stk post"><span>%s</span><span>%s</span></span>' % (sup, sub_)


def sub(qn, old, new, field="content_html", count=1):
    s = Q[qn][field]
    assert s.count(old) == count, (qn, field, old, s.count(old))
    Q[qn][field] = s.replace(old, new)


def both(qn, old, new):
    sub(qn, old, new)
    sub(qn, old, new, "content_text")


def opt(qn, letter, old, new):
    assert old in Q[qn]["options"][letter], (qn, letter, old)
    Q[qn]["options"][letter] = Q[qn]["options"][letter].replace(old, new)


def text_from(qn, stem):
    """content_text = stem text + the options."""
    Q[qn]["content_text"] = stem + " " + " ".join("%s %s" % (L, Q[qn]["options"][L]) for L in "ABCD")


# data booklet line
for qn in (1, 3, 7):
    Q[qn]["content_html"], n = re.subn(r'<p class="qstem">(?:<i>)?Use of (?:the )?<?i?>?Data Booklet.*?</p>',
                                       DB, Q[qn]["content_html"])
    assert n <= 1 and DB in Q[qn]["content_html"], qn
    Q[qn]["content_text"] = Q[qn]["content_text"].replace("Use of the Data Booklet", "Use of the data booklet")

both(1, "Chlorine radicals is one", "Chlorine radical is one")

# Q2: the four compounds are numbered statements
both(2, "composed of cation and anion that has", "composed of a cation and an anion that have")
Q[2]["content_html"], n = re.subn(
    r'<table class="qt center">.*?</table>',
    '<ol class="stmts"><li>K<sub>2</sub>O<sub>2</sub></li><li>NaN<sub>3</sub></li>'
    '<li>NH<sub>4</sub>F</li><li>K<sub>2</sub>CO<sub>3</sub></li></ol>', Q[2]["content_html"], flags=re.S)
assert n == 1

# Q6: option D is a picture inside the option table
sub(6, "\n" + FIG, "")
sub(6, '<td class="ol">D</td><td>,</td>',
    '<td class="ol">D</td><td><img data-asset="TJC_H2_P1_Q6_optD_2024.png" alt=""></td>')
Q[6]["options"]["D"] = "[structure D]"
sub(6, "D ,", "D [structure D]", "content_text")

# Q7: stacked charges
sub(7, "VO" + stk("+", "2"), "VO<sub>2</sub><sup>+</sup>")
sub(7, "VO" + stk(EN + " ", "3"), "VO<sub>3</sub><sup>%s</sup>" % MINUS)
opt(7, "A", EN, MINUS)
Q[7]["content_text"] = Q[7]["content_text"].replace("VO3" + EN, "VO3" + MINUS)

# Q8: four graph options
Q[8]["content_html"], n = re.subn(r'<table class="qt center">.*?</table>', FIG, Q[8]["content_html"], flags=re.S)
assert n == 1
Q[8]["options"] = {L: "[structure %s]" % L for L in "ABCD"}
Q[8]["content_text"] = "Which graph is a correct representation of Charles\u2019 Law? A B C D"

# Q9: the typed arrow line becomes the table header
Q[9]["content_html"], n = re.subn(re.escape(FIG) + r'\n<p class="qstem">\s*best\s+worst</p>\n', "", Q[9]["content_html"])
assert n == 1
sub(9, '<table class="opts-table">',
    '<table class="opts-table"><tr><td class="ol"></td><td colspan="3">best \u2192 worst</td></tr>')

sub(10, "below 20</p>", "below 20.</p>")
sub(10, "below 20 ", "below 20. ", "content_text")
both(12, "negligibe", "negligible")

# Q13
Q[13]["content_html"] = re.sub(r" {3,}", " ", Q[13]["content_html"])
sub(13, " x 10", " \u00d7 10", count=5)
Q[13]["content_text"] = Q[13]["content_text"].replace(" x 10", " \u00d7 10")
opt(13, "C", " x 10", " \u00d7 10")

both(14, "remained unchanged when reaction is", "remains unchanged when the reaction is")
opt(14, "D", "remained unchanged when reaction is", "remains unchanged when the reaction is")

both(15, "What of the following statement ", "Which of the following statements ")
sub(15, "<b>A</b> was present at equilibrium", "<b>A</b> present at equilibrium")
sub(15, "A was present at equilibrium", "A present at equilibrium", "content_text")
both(15, "units of the equilibrium constant is", "units of the equilibrium constant are")
opt(15, "C", "constant is", "constant are")
sub(15, '<span class="sr">y </span>', '<span class="sr">y</span> ')

# Q17: drop the stray second figure and empty underline
sub(17, '</p>\n' + FIG + '\n<table', '</p>\n<table')
sub(17, "<u></u>", "")
sub(17, '<p class="c">Which', '<p class="qstem">Which')
both(17, "statements of compound", "statements about compound")
both(17, "chiral centers", "chiral centres")
opt(17, "A", "centers", "centres")


sub(19, 'BrC<i class="el">l </i>dissolved', 'BrC<i class="el">l</i> dissolved')
text_from(19, "The structure of compound X is shown. compound X What is the structure of the major product "
              "when X reacts with BrCl dissolved in tetrachloromethane?")
Q[19]["content_text"] = Q[19]["content_text"].split(" A [")[0] + " A B C D"

sub(20, "PC<i class=\"el\">l</i><sub>3 </sub>", "PC<i class=\"el\">l</i><sub>3</sub> ")

# Q22
Q[22]["content_html"], n = re.subn(r'<p class="qstem">The use of the <i>Data Booklet</i>.*?</p>', DB, Q[22]["content_html"])
assert n == 1
sub(22, "The use of the Data Booklet", "Use of the data booklet", "content_text")
both(22, "undergoes addition reaction", "undergoes an addition reaction")
both(22, "of the energy profile best", "of the energy profiles best")
sub(22, "<sup>%s</sup>CN" % EN, "<sup>%s</sup>CN" % MINUS)
sub(22, EN + "CN", MINUS + "CN", "content_text")

# Q24, Q25: each option is one picture
for qn, stem in ((24, "Which of the following shows the correct order of increasing acidity?"),
                 (25, "Which one of the following shows the given molecules arranged in order of decreasing pKb values?")):
    Q[qn]["options"] = {L: "[structure %s]" % L for L in "ABCD"}
    Q[qn]["content_text"] = stem + " A B C D"

# Q26: stacked charges
sub(26, "NH" + stk("+", "2"), "NH<sub>2</sub><sup>+</sup>")
sub(26, ")" + stk("+", "2"), ")<sub>2</sub><sup>+</sup>")
sub(26, "<sup>%s</sup>" % EN, "<sup>%s</sup>" % MINUS)
opt(26, "D", EN, MINUS)
Q[26]["content_text"] = Q[26]["content_text"].replace("RCOO" + EN, "RCOO" + MINUS)

# Q27
sub(27, "E" + stk("\u03b8", "cell"), "E" + PLIM + "<sub>cell</sub>")
sub(27, "E\u03b8cell", "E\u29b5cell", "content_text")
sub(27, FIG + "\n", "")
sub(27, "NO" + stk(EN, "3"), "NO<sub>3</sub><sup>%s</sup>" % MINUS)
sub(27, "<sup>%s</sup> (aq)" % EN, "<sup>%s</sup>(aq)" % MINUS)
Q[27]["content_html"], n = re.subn(r"\(aq\) {4,}2NO", "(aq) \u2192 2NO", Q[27]["content_html"])
assert n == 1
sub(27, "<i><sub>2</sub></i>", "<sub>2</sub>")
sub(27, "<b>not </b>", "<b>not</b> ")
t = Q[27]["content_text"].replace(EN, MINUS).replace("Cl%s (aq)" % MINUS, "Cl%s(aq)" % MINUS)
t, n = re.subn(r"\(aq\) +2NO \(g\)", "(aq) \u2192 2NO(g)", t)
assert n == 1
Q[27]["content_text"] = t
sub(27, "2NO (g)", "2NO(g)")

both(29, "1,2 and 3", "1, 2 and 3")
opt(29, "A", "1,2", "1, 2")


def tidy(s):
    return re.sub(r"(?<=\S) {2,}(?=\S)", " ", s).strip()


for r in Q.values():
    h = tidy(r["content_html"])
    h = re.sub(r" +</(p|td|li)>", r"</\1>", h)
    r["content_html"] = h
    r["content_text"] = tidy(r["content_text"])

# ---- asset plan: exactly the 32 snips, ordinals in DOM order
KEEP = {4: ["stem1"], 6: ["optD"], 8: list("ABCD"), 10: ["stem1"], 14: ["stem1"], 16: ["stem1"],
        17: ["stem1"], 18: ["stem1"], 19: ["stem1"] + list("ABCD"), 20: ["stem1"], 22: list("ABCD"),
        23: ["stem1"], 24: list("ABCD"), 25: list("ABCD"), 26: ["stem1"], 30: ["stem1"]}
PLAN = []
for qn, slots in KEEP.items():
    for i, s in enumerate(slots, 1):
        kind = "option" if len(s) == 1 else ("inline" if s == "optD" else "block")
        PLAN.append({"question": qn, "slot": s, "kind": kind, "ordinal": i,
                     "storage_path": "TJC_H2_P1_%s_2024.png" % ("Q%d_%s" % (qn, s))})
assert len(PLAN) == 32

# ---- gate
assert sorted(Q) == list(range(1, 31))
for qn, r in Q.items():
    ps = [p for p in PLAN if p["question"] == qn]
    want = sum(p["kind"] == "block" for p in ps) + any(p["kind"] == "option" for p in ps)
    assert r["content_html"].count(FIG) == want, (qn, r["content_html"].count(FIG), want)
    for p in ps:
        if p["kind"] == "inline":
            assert 'data-asset="%s"' % p["storage_path"] in r["content_html"]
    assert sorted(r["options"]) == list("ABCD"), (qn, r["options"])
    blob = r["content_html"] + r["content_text"] + "".join(r["options"].values())
    assert not re.search("[\x00\t\u221a\u03b8\u2070\u2013\ue000-\uf8ff]|class=\"stk|class=\"frac", blob), (qn, blob)

(DST / "questions.json").write_text(json.dumps([Q[k] for k in sorted(Q)], ensure_ascii=False, indent=1), encoding="utf-8")
(DST / "asset_plan.json").write_text(json.dumps(PLAN, ensure_ascii=False, indent=1), encoding="utf-8")
print("30 questions, %d assets" % len(PLAN))
