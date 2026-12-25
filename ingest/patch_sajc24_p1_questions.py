"""SAJC 2024 H2 P1 (9729/01): patch the extractor output (declared, asserted).

usage:
  python3 -m ingest.sajc26_p1_prep <unz> <unz_prep>   # one 199-row table -> 30
  python3 -m ingest.extract_questions <unz_prep> <word.pdf> <out> \
      --school SAJC --level H2 --paper P1 --year 2024 --no-crops
  python3 -m ingest.crop_sajc24_p1_figures <word.pdf> <snips>
  python3 -m ingest.patch_sajc24_p1_questions <out> <build_dir>

Wording changes (told to the user before the SQL): Q20 "act as a reducing
agent"; Q23 "of an organic compound"; Q28 "is obtained"; Q8 "x" -> the times
sign. Q27: the "0.1" before the second "mol dm-3" is Word list numbering in the
docx and was lost in extraction; restored. Q1, Q6, Q29: option tables rebuilt
as opts-table so the answer highlights and the options are searchable.
"""
import json
import re
import sys
from pathlib import Path

SRC, DST = Path(sys.argv[1]), Path(sys.argv[2])
DST.mkdir(parents=True, exist_ok=True)
Q = {r["question_number"]: r for r in json.loads((SRC / "questions.json").read_text(encoding="utf-8"))}
PLAN = json.loads((SRC / "asset_plan.json").read_text(encoding="utf-8"))
FIG = '<div class="fig">figure</div>'
EN, MINUS = "\u2013", "\u2212"


def sub(qn, old, new, field="content_html", count=1):
    s = Q[qn][field]
    assert s.count(old) == count, (qn, field, old, s.count(old))
    Q[qn][field] = s.replace(old, new)


def both(qn, old, new):
    sub(qn, old, new)
    sub(qn, old, new, "content_text")


# ---- Q1, Q6, Q29: data table -> options table
for qn in (1, 6, 29):
    m = re.search(r'<table class="qt">(.*?)</table>', Q[qn]["content_html"], re.S)
    rows = [re.findall(r"<td>(.*?)</td>", r, re.S) for r in re.findall(r"<tr>(.*?)</tr>", m.group(1), re.S)]
    head, body = rows[0], rows[1:]
    assert head[0] == "" and [r[0] for r in body] == ["<b>%s</b>" % x for x in "ABCD"], qn
    clean = [[re.sub(r"<sup> </sup>", " ", c).replace(" </sup>", "</sup> ").strip() for c in r] for r in [head[1:]] + [r[1:] for r in body]]
    plain = lambda c: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", c)).strip()
    html = '<table class="opts-table"><tr><td class="ol"></td>%s</tr>' % "".join("<td>%s</td>" % c for c in clean[0])
    for L, r in zip("ABCD", clean[1:]):
        html += '<tr><td class="ol">%s</td>%s</tr>' % (L, "".join("<td>%s</td>" % c for c in r))
    Q[qn]["content_html"] = Q[qn]["content_html"].replace(m.group(0), html + "</table>")
    Q[qn]["options"] = {L: " | ".join(map(plain, r)) for L, r in zip("ABCD", clean[1:])}
    t = Q[qn]["content_text"]
    cut = t.rindex("?") + 1          # the stem ends at its last question mark
    Q[qn]["content_text"] = t[:cut] + " " + " | ".join(map(plain, clean[0])) + " " + " ".join(
        "%s %s" % (L, Q[qn]["options"][L]) for L in "ABCD")

# ---- per-question fixes
sub(1, '<p class="qstem"><i>Use of Data Booklet is relevant to this question.</i></p>',
    '<p class="qstem">Use of the data booklet is relevant to this question.</p>')
sub(1, "Use of Data Booklet", "Use of the data booklet", "content_text")
for old, new in (("3 x bond", "3 \u00d7 bond"), ("2 x enthalpy", "2 \u00d7 enthalpy")):
    both(8, old, new)
    for k, v in Q[8]["options"].items():
        assert old not in v
sub(9, '<p class="c">Which statement is correct?</p>', '<p class="qstem">Which statement is correct?</p>')
sub(14, "ZnS<sub> </sub>will", "ZnS will")
sub(20, "act as reducing agent", "act as a reducing agent")
sub(20, "act as reducing agent", "act as a reducing agent", "content_text")
Q[20]["options"]["A"] = Q[20]["options"]["A"].replace("as reducing", "as a reducing")
both(23, "of organic compound", "of an organic compound")
both(28, "products are obtained", "products is obtained")
# Q26: the four drawn-arrow figures and the compound line are ONE snip
a = Q[26]["content_html"]
a, n = re.subn(r'<div class="fig">figure</div>\n<p class="qstem">CH<sub>3</sub>CH<sub>2</sub>OH .*?</p>', FIG, a, flags=re.S)
assert n == 1
Q[26]["content_html"] = a
# Q27: restore the lost "0.1"
sub(27, '(aq), </p>\n<p class="qstem">mol', '(aq), 0.1 mol')
sub(27, "(aq), mol", "(aq), 0.1 mol", "content_text")

for qn in (7, 29):
    sub(qn, "Use of the Data Booklet", "Use of the data booklet", "content_text")

# ---- global typography
def fix(s, html):
    s = s.replace("<sup> \u03bf</sup>C", " \u00b0C").replace("<sup>\u03bf</sup>C", "\u00b0C")
    s = s.replace("\u03bfC", "\u00b0C").replace("\u2070C", "\u00b0C")
    s = s.replace(EN, MINUS).replace("CO (g)", "CO(g)")
    if html:
        s = re.sub(r" +</(i|b|sub|sup)>", r"</\1> ", s)
        s = re.sub(r"<(i|b|sub|sup)> +</\1>", " ", s)
        s = re.sub(r"<(i|b|sub|sup)></\1>", "", s)
        s = re.sub(r"</(b)> +(?=[.,?])", r"</\1>", s)
        s = re.sub(r" +</(p|td|li)>", r"</\1>", s)
    return re.sub(r"(?<=\S) {2,}(?=\S)", " ", s).strip()

for r in Q.values():
    r["content_html"] = fix(r["content_html"], True)
    r["content_text"] = fix(r["content_text"], False)
    r["options"] = {k: fix(v, False) for k, v in r["options"].items()}

# ---- asset plan: exactly the 25 snips
KEEP = {3: ["stem1"], 8: ["stem1"], 9: ["stem1"], 14: list("ABCD"), 15: ["stem1", "stem2"],
        18: ["stem1", "stem2"], 19: ["stem1"], 21: ["stem1"], 22: list("ABCD"), 24: ["stem1"],
        25: ["stem1"], 26: ["stem1"], 28: ["stem1"] + list("ABCD")}
PLAN = [p for p in PLAN if p["slot"] in KEEP.get(p["question"], [])]
assert len(PLAN) == 25
for qn, slots in KEEP.items():
    ps = [p for p in PLAN if p["question"] == qn]
    ps.sort(key=lambda p: (p["kind"] == "option", p["slot"]))
    assert [p["slot"] for p in ps] == sorted(slots, key=lambda s: (len(s) == 1, s)), qn
    for i, p in enumerate(ps, 1):
        p["ordinal"] = i

# ---- gate
assert sorted(Q) == list(range(1, 31))
for qn, r in Q.items():
    ps = [p for p in PLAN if p["question"] == qn]
    want = sum(p["kind"] == "block" for p in ps) + any(p["kind"] == "option" for p in ps)
    assert r["content_html"].count(FIG) == want, (qn, r["content_html"].count(FIG), want)
    assert sorted(r["options"]) == list("ABCD"), (qn, r["options"])
    blob = r["content_html"] + r["content_text"] + "".join(r["options"].values())
    assert not re.search("[\x00\t\u221a\u03bf\u2070\u2013\ue000-\uf8ff]", blob), (qn, blob)

PLAN.sort(key=lambda p: (p["question"], p["ordinal"]))
(DST / "questions.json").write_text(json.dumps([Q[k] for k in sorted(Q)], ensure_ascii=False, indent=1), encoding="utf-8")
(DST / "asset_plan.json").write_text(json.dumps(PLAN, ensure_ascii=False, indent=1), encoding="utf-8")
print("30 questions, %d assets" % len(PLAN))
