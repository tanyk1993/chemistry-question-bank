"""Extract worked solutions for YIJC 2026 H2 P1 (9476/01, 30 MCQ).

SOURCE: "2026_YIJC_Prelim_P1_Solution_For_Exchange" -- the question paper with
the solutions typed into the same Word tables (one table per question, a
second block per question holding "Answer: X" and the explanation). Same
family as ASRJC 2024 P1 (extract_asrjc_p1_answers.py) with three differences:

  * the answer row's cell wraps its content in NESTED tables (a one-cell
    wrapper table holding the paragraphs; Q7/Q8/Q11/Q13/Q17/Q19 also hold a
    real data table inside the wrapper). A one-cell table is flattened to its
    paragraphs; a table with several cells becomes `table.cmp`.
  * Q21's answer sits in a stand-alone one-row table after the Q1-Q21 table.
  * the key is printed three ways and all three are compared: the answer-key
    table on page 2 (XML), the PDF text of that page, and every "Answer: X".

Run on the ORIGINAL document.xml, never the prepared copy (the prepared copy
has had every answer row deleted).

  python3 -m ingest.extract_yijc26_p1_answers <document.xml> <word.pdf> <outdir>

Writes worked_solutions.json, answer_assets.json, answer_key.json.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

from lxml import etree

from . import corrections
from .oxml import NS, Wq, paragraph_html, paragraph_numid

SCOPE = ("YIJC", "H2", "P1", 2026)
FIG = "\x00FIG\x00"
CENTRE = "\x00C\x00"
W = "{%s}" % NS["w"]

LI = "\x00LI\x00"


def IMG(slot):
    return ("img", slot)


# Per-question plan for FIG sentinels, in document order AFTER the rules
# below. A question absent here must have no FIG; a shortfall or a leftover
# raises (a figure silently skipped is the costliest defect, HANDOFF s7).
FIG_PLAN = {
    12: [IMG("ans-1")],                                   # whole bond-energy cycle
    14: [IMG("ans-1")],                                   # rate line with y / x braces
    20: [IMG("ans-1"), IMG("ans-2")],                     # V's three routes, W's four
    21: [IMG("ans-1")],                                   # diol, 7 chiral centres circled
    24: [IMG("ans-1")],                                   # generic SN2 mechanism
    26: [IMG("ans-1"), IMG("ans-2"), IMG("ans-3"), IMG("ans-4")],   # D, then A, B, C
}

# Typed paragraphs that the user's/our snip already contains: dropped, each
# rule must match exactly once.
DROP_PARAS = {
    12: [r'^\x00C\x00C<sub>2</sub>H<sub>6</sub>\(g\) \+ <span class="frac">',   # top of the cycle
         r'^\x00C\x00\s*3H<sub>2</sub>O\(g\)\s*$',
         r'^\s*2C\(g\) \+ 7O\(g\) \+ 6H\(g\)\s*$'],
    14: [r'^\s+y\s+x\s*$'],
}
# A typed paragraph that the snip replaces whole: [(regex, ...)] -> becomes FIG.
TEXT_TO_FIG = {
    14: r'^(?:\x00FIG\x00)+Graph<span class="sr"> I</span> : rate',
}
# Questions whose numbered answer items are rebuilt as ol.stmts.
LIST_QS = {24}

# Declared text fixes: (qn, regex, replacement, expected count). Every one
# must match exactly that many times or the run raises.
SS = '<sup><span class="pl-sym">\u29b5</span></sup>'
TEXT_FIXES: list = [
    # (qn, regex, replacement, expected count)   -- typography / typos / grammar / short forms
    (1, r"80-34=46", "80 \u2212 34 = 46", 1),
    (2, r" IE\b", " ionisation energy", 6),
    (2, r"shell experience", "shell experiences", 2),
    (2, r"due to large jump", "due to the large jump", 2),
    (3, r"X is a s-orbital", "X is an s-orbital", 1),
    (3, r"subshell that are three 3p orbitals; ", "subshell there are three 3p orbitals: ", 1),
    (3, r"3p<sub>z</sub></span>", "3p<sub>z</sub>.</span>", 1),
    (4, r"with giant lattice", "with a giant lattice", 1),
    (4, r"energy needed to", "energy is needed to", 1),
    (4, r"As there is no mobile carrier being non-ionic compound,", "As there is no mobile carrier, being a non-ionic compound,", 1),
    (5, r"molecules itself", "molecules themselves", 2),
    (6, r"accepts a OH", "accepts an OH", 1),
    (8, r"more diffused", "more diffuse", 1),
    (9, r"relative_placeholder_never_matches", "", 0),
    (10, r"</span></span>=3 mol", "</span></span> = 3 mol", 1),
    (11, r"\u0394H<sub>hyd</sub>", "\u0394<i>H</i><sub>hyd</sub>", 1),
    (12, r"\u2013(?=\d)", "\u2212", 2),
    (12, r" \u2013 ", " \u2212 ", 3),
    (12, r"= - 126", "= \u2212126", 1),
    (12, r"kJmol", "kJ mol", 2),
    (13, r"\u0394([GHS])\u00b0", "\u0394<i>\\1</i>" + SS, 10),
    (15, r"Nickel provides", "nickel provides", 1),
    (16, r"\[2\.5 x ", "(2.5 \u00d7 ", 1),
    (16, r" x 10<sup>", " \u00d7 10<sup>", 1),
    (16, r"0\.01135dm", "0.01135 dm", 1),
    (16, r"</sup>= \(25", "</sup> = (25", 1),
    (17, r"at eqm:", "at equilibrium:", 1),
    (17, r"</span></span>=0\.33", "</span></span> = 0.33", 1),
    (19, r"N<sub>\.</sub>", "N.", 1),
    (21, r"No\. of stereoisomers", "number of stereoisomers", 1),
    (23, r"<i>\.</i>", ".", 1),
    (24, r"to stabilize the", "to stabilise the", 1),
    (24, r"rate = k\[halogenoalkane\]", "rate = <i>k</i>[halogenoalkane]", 1),
    (24, r"see option 4 for", "see statement 4 for", 1),
    (27, r"n<b>eutral </b>compound", "<b>neutral</b> compound", 1),
    (28, r"<sup>\u25cb</sup>", SS, 5),
    (28, r"\u21cc2C", "\u21cc 2C", 1),
    (28, r" - <i>E</i>", " \u2212 <i>E</i>", 1),
    (28, r", make the ", ", making the ", 1),
    (29, r" x ", " \u00d7 ", 11),
    (29, r"=<span", "= <span", 2),
]
TEXT_FIXES = [t for t in TEXT_FIXES if t[3]]


def asset_name(q, slot):
    return "YIJC_H2_P1_Q%d_%s_2026.png" % (q, slot)


# ---------------------------------------------------------------------------
def direct(el, tag):
    return [c for c in el if c.tag == W + tag]


def plain(el):
    return "".join(el.itertext())


_QNUM = re.compile(r"^\s*(\d{1,2})\s*$")
_ANS = re.compile(r"^\s*Answer\s*:\s*(?:<b>\s*)?([A-D])\b")


def cell_colspan(tc):
    tcPr = tc.find(Wq + "tcPr")
    if tcPr is None:
        return None
    gs = tcPr.find(Wq + "gridSpan")
    v = gs.get(Wq + "val") if gs is not None else None
    return int(v) if v and int(v) > 1 else None


def _cells(tbl):
    return [tc for tr in direct(tbl, "tr") for tc in direct(tr, "tc")]


def blocks_of(tcs):
    """[("p", html) | ("table", [[cellhtml, ...], ...])] for a list of w:tc.

    A table with ONE cell is a layout wrapper: its content is flattened in
    place. A table with several cells is real data (table.cmp)."""
    out = []
    for tc in tcs:
        for child in tc:
            if child.tag == W + "p":
                h = paragraph_html(child)
                if h and h.replace(CENTRE, "").replace(FIG, "").strip() or FIG in (h or ""):
                    if paragraph_numid(child) is not None:
                        h = LI + h
                    out.append(("p", h))
            elif child.tag == W + "tbl":
                cells = _cells(child)
                if len(cells) == 1:
                    out.extend(blocks_of(cells))
                else:
                    rows = []
                    for tr in direct(child, "tr"):
                        row = []
                        for c in direct(tr, "tc"):
                            paras = [paragraph_html(p).replace(CENTRE, "")
                                     for p in direct(c, "p")]
                            row.append(("<br>".join(x for x in paras if x.strip()), cell_colspan(c)))
                        rows.append(row)
                    out.append(("table", rows))
    return out


def groups(document_xml):
    """{qnum: [answer-side w:tr ...]} plus the key table letters."""
    tree = etree.parse(str(document_xml))
    body = tree.getroot().find("w:body", NS)
    tbls = direct(body, "tbl")
    out, last_missing, key_xml = {}, None, {}
    for tbl in tbls:
        rows = direct(tbl, "tr")
        starts = [i for i, r in enumerate(rows)
                  if direct(r, "tc") and _QNUM.match(plain(direct(r, "tc")[0]))]
        if not starts:
            # a stand-alone answer table (Q21's)
            if rows and re.match(r"\s*Answer\b", plain(rows[0])):
                if last_missing is None:
                    raise RuntimeError("stray answer table with no question waiting")
                out[last_missing] = rows
                last_missing = None
            continue
        # the answer-key table lives in the row ahead of Q1
        for r in rows[:starts[0]]:
            for t in r.iter(W + "tbl"):
                texts = [plain(c).strip() for c in _cells(t)]
                if len(texts) >= 60 and all(x.isdigit() for x in texts[:10]):
                    nums = [x for x in texts if x.isdigit()]
                    lets = [x for x in texts if x in "ABCD" and len(x) == 1]
                    for n, l in zip(nums, lets):
                        key_xml[int(n)] = l
        for n, s in enumerate(starts):
            e = starts[n + 1] if n + 1 < len(starts) else len(rows)
            grp = rows[s:e]
            qn = int(_QNUM.match(plain(direct(grp[0], "tc")[0])).group(1))
            ai = [i for i, r in enumerate(grp) if re.match(r"\s*Answer\b", plain(r))]
            if len(ai) > 1:
                raise RuntimeError("Q%d: %d answer rows" % (qn, len(ai)))
            if qn in out:
                raise RuntimeError("Q%d appears twice" % qn)
            if ai:
                out[qn] = grp[ai[0]:]
            else:
                last_missing = qn
    return out, key_xml


def fig_only(h):
    s = h.replace(CENTRE, "").replace(FIG, "").strip()
    return FIG in h and not s


def tidy(html):
    html = html.rstrip(" \t ")
    html = re.sub(r"^(?:[ \t ]|&nbsp;)*<br>", "", html)
    html = re.sub(r"\s*<br>\s*", " ", html)
    return html.strip()


def prepare(qn, rows):
    """Return (key, blocks) -- the 'Answer' paragraph removed."""
    blocks = blocks_of([tc for r in rows for tc in direct(r, "tc")])
    key, out = None, []
    for kind, payload in blocks:
        if kind == "p" and key is None and re.match(r"\s*(?:<b>)?\s*Answer\s*:", payload):
            m = re.match(r"\s*(?:<b>)?\s*Answer\s*:\s*(?:</b>)?\s*(?:<b>)?\s*([A-D])\b", payload)
            if not m:
                raise RuntimeError("Q%d: cannot read the letter from %r" % (qn, payload))
            key = m.group(1)
            rest = re.sub(r"^\s*(?:<b>)?\s*Answer\s*:\s*(?:</b>)?\s*(?:<b>)?\s*[A-D]\s*(?:</b>)?", "",
                          payload, count=1)
            if rest.replace(CENTRE, "").strip() and rest.replace(CENTRE, "").strip() != "":
                out.append(("p", rest))
            continue
        if kind == "table" and key is None:
            # the letter may head a real table's first cell -- not seen yet
            pass
        out.append((kind, payload))
    if key is None:
        raise RuntimeError("Q%d: no 'Answer: X' paragraph found" % qn)
    for pat in DROP_PARAS.get(qn, []):
        hit = [i for i, (k, p) in enumerate(out)
               if k == "p" and re.search(pat, p.replace(LI, ""))]
        if len(hit) != 1:
            raise RuntimeError("Q%d: drop rule %r matched %d paragraph(s), expected 1" % (qn, pat, len(hit)))
        del out[hit[0]]
    pat = TEXT_TO_FIG.get(qn)
    if pat:
        hit = [i for i, (k, p) in enumerate(out) if k == "p" and re.search(pat, p.replace(LI, ""))]
        if len(hit) != 1:
            raise RuntimeError("Q%d: text-to-figure rule matched %d, expected 1" % (qn, len(hit)))
        out[hit[0]] = ("p", FIG)
    if qn not in LIST_QS:
        out = [(k, p.replace(LI, "") if k == "p" else p) for k, p in out]
    merged = []
    for kind, payload in out:
        if kind == "p" and fig_only(payload.replace(LI, "")):
            if merged and merged[-1][0] == "p" and fig_only(merged[-1][1]):
                continue
            payload = FIG
        merged.append((kind, payload))
    return key, merged


def wrap_answer(h):
    h = h.strip()
    return '<span class="ans">%s</span>' % h if h else ""


_STK = re.compile(r'<span class="stk( post)?"><span>((?:<span class="pl-sym">[^<]*</span>)|[^<]*)</span>'
                  r'<span>([^<]*)</span></span>')


def inline_stk(html):
    """`.stk` CSS is scoped to .stem in index.html; in a worked solution use the same stacking
    as inline styles (as extract_alevel25_p1_answers.inline_stk)."""
    def f(m):
        post = bool(m.group(1))
        box = ("display:inline-block;vertical-align:middle;position:relative;top:-.06em;"
               "line-height:1;font-size:.72em;text-align:%s;margin:%s" %
               ("left" if post else "right", "0 0 0 .08em" if post else "0 .08em 0 0"))
        return ('<span style="%s"><span style="display:block">%s</span>'
                '<span style="display:block">%s</span></span>' % (box, m.group(2), m.group(3)))
    return _STK.sub(f, html)


SUBS = dict(zip("\u2080\u2081\u2082\u2083\u2084\u2085\u2086\u2087\u2088\u2089", "0123456789"))


def tidy_global(html):
    """Typography that is fixed everywhere without asking (style-guide)."""
    html = html.replace("\u00a0", " ")
    html = re.sub(r"<(sub|sup)>(\s*)</\1>", r"\2", html)                 # empty sub/sup keep their space
    html = re.sub(r"<(sub|sup)>([^<]*?)(\s+)</\1>", r"<\1>\2</\1>\3", html)  # space inside
    html = re.sub(r"<sup>([^<]*)</sup>", lambda m: "<sup>%s</sup>" % m.group(1).replace("-", "\u2212"), html)
    html = re.sub(r'(<span class="stk post"><span>[^<]*?)-(</span>)', "\\1\u2212\\2", html)
    html = re.sub(r"<sup>(\d)</sup>\u207b", "<sup>\\1\u2212</sup>", html)
    html = re.sub(r"(?<=[A-Za-z\)])\u207a", "<sup>+</sup>", html)
    html = re.sub(r"(?<=[A-Za-z\)])\u207b", "<sup>\u2212</sup>", html)
    html = re.sub("[\u2080-\u2089]+", lambda m: "<sub>%s</sub>" % "".join(SUBS[c] for c in m.group(0)), html)
    html = html.replace("\u2212\uf02d", "\u2212").replace("-\uf02d", "\u2212").replace("\uf02d", "\u2212").replace("\uf020", " ")
    html = html.replace('<sup class="pl-sym">\u29b5</sup>', '<sup><span class="pl-sym">\u29b5</span></sup>')
    html = re.sub(r"(\d)\u00d7(\d)", "\\1 \u00d7 \\2", html)
    html = inline_stk(html)
    html = re.sub(r"<b>\s*</b>", " ", html)
    html = html.replace("</b><b>", "")
    html = re.sub(r'(<span class="f(?:num|den)">)\s+', r"\1", html)
    html = re.sub(r'(<span class="ans">)\s+', r"\1", html)
    html = re.sub(r"[ \t]{2,}", " ", html)
    return html


def fix_text(qn, html):
    for fq, pat, rep, n in TEXT_FIXES:
        if fq != qn:
            continue
        html, k = re.subn(pat, rep, html)
        if k != n:
            if os.environ.get("YIJC_DISCOVER"):
                print("MISMATCH Q%d %r matched %d, expected %d" % (qn, pat, k, n))
                continue
            raise RuntimeError("Q%d: text fix %r matched %d time(s), expected %d" % (qn, pat, k, n))
    return html


def render(qn, blocks):
    plan = iter(FIG_PLAN.get(qn, []))
    assets = []

    def take():
        try:
            return next(plan)
        except StopIteration:
            raise RuntimeError("Q%d: more FIG placeholders than FIG_PLAN entries" % qn)

    def img(slot):
        path = asset_name(qn, slot)
        assets.append((slot, path))
        return '<img class="ws-fig" data-asset="%s" alt="">' % path

    def para_html(payload):
        """-> (centred, html with images resolved, [block images])"""
        centred = payload.startswith(CENTRE)
        text = tidy(payload.replace(CENTRE, "").replace(LI, ""))
        # a Symbol-font bullet typed as text at the start of a line (Q12's calculation) is
        # list decoration, not content
        text = re.sub(r"^[\uf000-\uf8ff]\s*", "", text)
        return centred, text

    out = []
    if qn in LIST_QS:
        items = []
        for kind, payload in blocks:
            if kind != "p":
                raise RuntimeError("Q%d: table inside a numbered list is not handled" % qn)
            if payload.startswith(LI):
                items.append([payload])
            elif items:
                items[-1].append(payload)
            else:
                out.append(("pre", payload))
        tail_figs = []
        for it in items:
            parts = []
            for payload in it:
                centred, text = para_html(payload)
                if FIG in text:
                    item = take()
                    parts.append(("fig", img(item[1])))
                elif text.strip():
                    parts.append(("txt", wrap_answer(text)))
            html = ""
            for k, v in parts:
                if k == "fig":
                    tail_figs.append(v)
                else:
                    html += ("<br>" if html else "") + v
            out.append(("li", html))
        body_parts = []
        li = [h for k, h in out if k == "li"]
        pre = [h for k, h in out if k == "pre"]
        for payload in pre:
            centred, text = para_html(payload)
            body_parts.append("<p>%s</p>" % wrap_answer(text))
        body_parts.append('<ol class="stmts">%s</ol>' % "".join("<li>%s</li>" % h for h in li))
        body_parts.extend("<p>%s</p>" % f for f in tail_figs)
        body = "\n".join(body_parts)
    else:
        for kind, payload in blocks:
            if kind == "table":
                rows_html = []
                for row in payload:
                    rows_html.append("<tr>%s</tr>" % "".join(
                        "<td%s>%s</td>" % (' colspan="%d"' % sp if sp else "", c.strip())
                        for c, sp in row))
                out.append('<table class="cmp">%s</table>' % "".join(rows_html))
                continue
            centred, text = para_html(payload)
            if FIG not in text:
                inner = wrap_answer(text)
                if inner:
                    out.append('<p class="c">%s</p>' % inner if centred else "<p>%s</p>" % inner)
                continue
            segs = text.split(FIG)
            pending = segs[0]
            for nxt in segs[1:]:
                item = take()
                if item[0] == "html":
                    pending += item[1] + nxt
                    continue
                if pending.strip():
                    out.append("<p>%s</p>" % wrap_answer(pending))
                out.append("<p>%s</p>" % img(item[1]))
                pending = nxt
            if pending.strip():
                out.append("<p>%s</p>" % wrap_answer(pending))
        body = "\n".join(out)
    left = list(plan)
    if left:
        raise RuntimeError("Q%d: %d FIG_PLAN entries unused: %r" % (qn, len(left), left))
    body = tidy_global(body)
    body = fix_text(qn, body)
    bad = re.findall(r"[\uf000-\uf8ff]|class=\"stk|<sup>o</sup>|<sup>\u29b5</sup>", body)
    if bad:
        raise RuntimeError("Q%d: unmapped glyph / .stk / bare sign left: %r" % (qn, bad[:5]))
    body, log = corrections.apply(body, SCOPE)
    if log:
        print("Q%d corrections applied: %s" % (qn, log))
    return '<div class="worked-solution">\n%s\n</div>' % body, assets


def pdf_key(pdf_path):
    import pymupdf
    d = pymupdf.open(pdf_path)
    toks = d[1].get_text().split()
    i = toks.index("key:")
    seq = [t for t in toks[i + 1:] if t.isdigit() or t in ("A", "B", "C", "D")]
    key, nums, lets = {}, [], []
    # printed in three blocks of 10 numbers followed by 10 letters
    pos = 0
    while pos + 20 <= len(seq) and len(key) < 30:
        ns, ls = seq[pos:pos + 10], seq[pos + 10:pos + 20]
        if all(x.isdigit() for x in ns) and all(x in "ABCD" for x in ls):
            key.update({int(a): b for a, b in zip(ns, ls)})
        pos += 20
    return key


def extract(document_xml, pdf_path):
    rows, key_xml = groups(document_xml)
    if sorted(rows) != list(range(1, 31)):
        raise RuntimeError("expected questions 1-30, got %s" % sorted(rows))
    keys, ws, assets = {}, {}, []
    for qn in sorted(rows):
        key, blocks = prepare(qn, rows[qn])
        keys[qn] = key
        html, a = render(qn, blocks)
        ws[qn] = html
        for off, (slot, path) in enumerate(a, start=1):
            assets.append({"question": qn, "slot": slot, "path": path, "offset": off})
    kp = pdf_key(pdf_path)
    if len(key_xml) != 30 or len(kp) != 30:
        raise RuntimeError("key table read %d (xml) / %d (pdf), expected 30" % (len(key_xml), len(kp)))
    bad = {q: (keys[q], key_xml[q], kp[q]) for q in keys
           if not (keys[q] == key_xml[q] == kp[q])}
    if bad:
        raise RuntimeError("answer key disagrees (stated, xml table, pdf): %r" % bad)
    return ws, assets, keys


if __name__ == "__main__":      # pragma: no cover
    doc, pdf, outdir = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    ws, assets, keys = extract(doc, pdf)
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "worked_solutions.json").write_text(
        json.dumps({str(q): h for q, h in ws.items()}, indent=2, ensure_ascii=False), encoding="utf-8")
    (outdir / "answer_assets.json").write_text(json.dumps(assets, indent=2), encoding="utf-8")
    (outdir / "answer_key.json").write_text(
        json.dumps({str(q): k for q, k in keys.items()}, indent=2), encoding="utf-8")
    print("worked solutions: %d" % len(ws))
    print("answer figures:   %d" % len(assets))
    print("answer keys:      %d, stated = xml key table = pdf" % len(keys))
