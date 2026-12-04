#!/usr/bin/env python3
"""Flag MCQs that already appear in the bank (report only; changes nothing).

WHY
---
Schools recycle prelim MCQs, so the same question can enter the bank twice, once
per paper. Nothing else catches it: the migration pre-flights only stop the SAME
paper being loaded twice. Scope is MCQ only (identical structured questions are
unlikely).

WHAT IT COMPARES
----------------
`content_text` and `options`, the two fields the extractor writes to
`questions.json` and the bank already stores. Each question becomes:

* a STEM: `content_text` with the trailing "A ... | B ..." option block cut off;
* an OPTION multiset: each option normalised, order ignored, so a reshuffled
  A-D list still matches;
* a NUMBER-MASKED copy of both (standalone numbers become `#`), which catches
  "same question, different values".

Normalising lowercases words but keeps formula-like tokens (two or more capitals,
or any digit: CO, NaCl, H2O) so CO and Co stay different.

VERDICTS (strongest first)
--------------------------
EXACT                      same stem and same options, any order
SAME, NUMBERS CHANGED      identical once standalone numbers are masked
NEAR                       stem similar and options similar
SAME OPTIONS, STEM DIFFERS long, content-bearing options match; stem reworded
SAME STEM, OPTIONS DIFFER  long stem matches; options changed
POSSIBLE (FIGURE OPTIONS)  options are images, so the text cannot confirm it: LOOK
                           AT THE FIGURES
POSSIBLE (GENERIC OPTIONS) options are generic ("1 and 2 only") and in a
                           different order, so the stem alone matched

Generic statement options ("1 only", "1 and 2 only") carry no content, because
the statements are in the stem. Two long matching stems with the options in the
same order are called EXACT/NEAR; image options are never more than POSSIBLE.

USAGE (run from the repo root)
------------------------------
1. Export the bank's MCQs once (the SQL editor shows few rows, so this returns
   ONE cell of JSON; copy that cell into bank.json):

       python3 -m ingest.mcq_repeat_check export-sql

2. Check a freshly extracted paper BEFORE generating its questions SQL:

       python3 -m ingest.mcq_repeat_check new <outdir | questions.json> \\
           --bank bank.json --label "TJC 2026 H2 P1" [-o report.md]

   (`--label` names the new paper so its own rows are not matched against
   themselves if it is already in the export.)

3. Audit the whole bank for repeats that are already live (groups, not pairs):

       python3 -m ingest.mcq_repeat_check audit --bank bank.json [-o audit.md]

Every hit names the SOURCE of the matching question (school, year, level, paper,
question number), so the user can rule item by item: ingest anyway, skip, or
ingest and link.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

EXPORT_SQL = """\
select jsonb_agg(jsonb_build_object(
         'school', p.school, 'year', p.year, 'level', p.level,
         'paper', p.paper_number, 'qn', q.question_number, 'id', q.id,
         'text', q.content_text, 'options', q.options, 'key', q.answer_key)
       order by p.school, p.year, p.paper_number, q.question_number)
  from questions q
  join papers p on p.id = q.paper_id
 where q.type = 'mcq' and q.status = 'approved';
"""

# thresholds (tunable from the CLI)
STEM_NEAR = 0.60      # stem similarity for NEAR
OPT_NEAR = 0.60       # option similarity for NEAR
STEM_SAME = 0.85      # "same stem" for the options-differ verdict
OPT_SAME = 0.75       # "same options" for the stem-differs verdict
MIN_STEM_TOKENS = 12  # a shorter stem ("Which statement is correct?") is generic
MIN_OPT_TOKENS = 12   # fewer option words than this carry too little content

_FIG = re.compile(r"^\[structure [A-E]\]$", re.I)
_GENERIC_OPT = re.compile(r"^[\d\s,&]*(and|only|or|all|none|of|the|above)?[\d\s,&]*"
                          r"((and|only|or)[\d\s,&]*)*$", re.I)
# "Both statements are correct." / "Statement 1 only is correct." / "Neither ..." carry
# no content of their own either: the statements are in the stem
_STATEMENT_OPT = re.compile(
    r"^(both|neither|statement \d( and \d)?|statements \d( and \d)?)( statements?)?"
    r"( only)?( (is|are))?( not)? (in)?correct\.?$", re.I)
_NUM = re.compile(r"^[+-]?\d+(\.\d+)?$")


# ---------------------------------------------------------------- normalising
def _tokens(text: str) -> list[str]:
    s = unicodedata.normalize("NFKC", text or "").replace("−", "-")
    # state symbols are formatting, not content: "NH3(aq)" == "NH3"
    s = re.sub(r"\((?:s|l|g|aq)\)", "", s)
    s = re.sub(r"[^\w+\-=→⇌.]", " ", s.replace("_", " "))
    out = []
    for t in s.split():
        t = t.strip(".,;:")
        if not t:
            continue
        keep = any(c.isdigit() for c in t) or sum(c.isupper() for c in t) >= 2
        out.append(t if keep else t.lower())
    return out


def _mask(tokens: list[str]) -> list[str]:
    return ["#" if _NUM.match(t) else t for t in tokens]


def _split_stem(text: str, options: dict) -> str:
    """content_text = stem + " A opt | B opt ..." ; cut the option block off.

    Looks for the LAST "A <option A text>" chunk and cuts there. If it is not
    found (a transformed option), the whole text is kept as the stem: slightly
    worse for reordered options, never wrong.
    """
    text = re.sub(r"\s+", " ", text or "").strip()
    letters = sorted(options)
    if not letters:
        return text
    first = letters[0]
    chunk = ("%s %s" % (first, options[first])).strip()
    pos = text.rfind(chunk)
    if pos > 0 and (len(text) - pos) < 4000:
        return text[:pos].strip()
    return text


def _shingles(tokens: list[str]) -> set:
    if len(tokens) < 4:
        return {(t,) for t in tokens}
    return {tuple(tokens[i:i + 2]) for i in range(len(tokens) - 1)}


def _jacc(a: set, b: set) -> float:
    if not a and not b:
        return 1.0
    return len(a & b) / len(a | b)


def _fuzzy_opts(a: list, b: list) -> float:
    """Average best-match token overlap between two option lists (order ignored).

    Lets "BH3 | trigonal pyramidal" and "BF3 | trigonal pyramidal" count as mostly
    alike, where the exact multiset test calls them wholly different.
    """
    sa, sb = [set(o) for o in a], [set(o) for o in b]
    if not sa or not sb:
        return 0.0
    def best(xs, ys):
        return sum(max(len(x & y) / len(x | y) if (x | y) else 1.0 for y in ys)
                   for x in xs) / len(xs)
    return (best(sa, sb) + best(sb, sa)) / 2


def _multi_jacc(a: Counter, b: Counter) -> float:
    inter = sum((a & b).values())
    union = sum((a | b).values())
    return inter / union if union else 1.0


class Q:
    """One MCQ reduced to what the comparison needs."""

    def __init__(self, row: dict):
        self.row = row
        opts = row.get("options") or {}
        if isinstance(opts, str):
            try:
                opts = json.loads(opts)
            except ValueError:
                opts = {}
        self.options = {k: str(v or "") for k, v in opts.items()}
        self.letters = sorted(self.options)
        self.stem_text = _split_stem(row.get("text") or "", self.options)
        self.stem = _tokens(self.stem_text)
        self.stem_m = _mask(self.stem)
        self.opt_seq = [tuple(_tokens(self.options[k])) for k in self.letters]
        self.opt_seq_m = [tuple(_mask(list(o))) for o in self.opt_seq]
        # for generic options "1 and 2" and "1 and 2 only" mean the same (NJC 2024 P1
        # Q14 dropped the "only" the EJC original has), so compare them without it
        self.gen_seq = [tuple(t for t in o if t != "only") for o in self.opt_seq]
        self.fig = bool(self.options) and all(
            _FIG.match(v.strip()) or not v.strip() for v in self.options.values())
        self.generic = bool(self.options) and all(
            _GENERIC_OPT.match(v.strip()) or _STATEMENT_OPT.match(v.strip())
            for v in self.options.values())
        # options with no usable text of their own
        self.opts_blank = self.fig or self.generic
        self.opt_words = sum(len(o) for o in self.opt_seq)
        self.stem_sh = _shingles(self.stem)
        self.opt_ctr = Counter(self.opt_seq)
        self.opt_ctr_m = Counter(self.opt_seq_m)
        self.label = source_label(row)


def source_label(row: dict) -> str:
    p = row.get("paper")
    bits = [row.get("school"), row.get("year"), row.get("level"),
            ("P%s" % p) if p else None]
    return "%s MCQ %s" % (" ".join(str(b) for b in bits if b), row.get("qn"))


# ------------------------------------------------------------------ comparing
def compare(a: Q, b: Q, names: tuple = ("new", "bank")) -> dict | None:
    """Return a hit dict, or None when the pair is unrelated."""
    stem_eq = a.stem == b.stem
    stem_sim = 1.0 if stem_eq else _jacc(a.stem_sh, b.stem_sh)
    # opt_exact: whole options matched as strings. opt_sim also credits an option that
    # differs by a word or two (BH3 vs BF3); only NEAR may use that softer score,
    # because options drawn from the same chemistry vocabulary overlap by chance.
    blank = a.opts_blank or b.opts_blank
    opt_exact = None if blank else _multi_jacc(a.opt_ctr, b.opt_ctr)
    opt_sim = None if blank else max(opt_exact, _fuzzy_opts(a.opt_seq, b.opt_seq))
    long_stem = min(len(a.stem), len(b.stem)) >= MIN_STEM_TOKENS
    long_opts = min(a.opt_words, b.opt_words) >= MIN_OPT_TOKENS

    verdict = None
    if opt_sim is not None:
        exact = stem_eq and a.opt_ctr == b.opt_ctr
        masked = (a.stem_m == b.stem_m and a.opt_ctr_m == b.opt_ctr_m)
        if exact:
            verdict = "EXACT"
        elif masked and long_stem:
            verdict = "SAME, NUMBERS CHANGED"
        elif stem_sim >= STEM_NEAR and opt_sim >= OPT_NEAR and (long_stem or long_opts):
            verdict = "NEAR"
        elif opt_exact >= OPT_SAME and long_opts:
            verdict = "SAME OPTIONS, STEM DIFFERS"
        elif stem_sim >= STEM_SAME and long_stem:
            verdict = "SAME STEM, OPTIONS DIFFER"
    elif a.fig or b.fig:
        # image options: nothing to compare, the stem must carry it all
        if stem_sim >= 0.90 and long_stem:
            verdict = "POSSIBLE (FIGURE OPTIONS)"
    else:
        # generic options ("1 and 2 only"): the statements live in the stem, so a
        # long stem that matches, with the options in the same order, is a repeat
        if long_stem and a.gen_seq == b.gen_seq:
            if stem_eq:
                verdict = "EXACT"
            elif stem_sim >= 0.85:
                verdict = "NEAR"
        elif stem_sim >= 0.90 and long_stem:
            verdict = "POSSIBLE (GENERIC OPTIONS)"
    if verdict is None:
        return None
    return {"verdict": verdict, "stem_sim": round(stem_sim, 2),
            "opt_sim": None if opt_sim is None else round(opt_sim, 2),
            "differs": _differs(a, b, stem_eq, stem_sim, names)}


def _differs(a: Q, b: Q, stem_eq: bool, stem_sim: float, names=("new", "bank")) -> str:
    notes = []
    if a.fig or b.fig:
        notes.append("options are images: check the figures by eye")
    elif a.opts_blank or b.opts_blank:
        notes.append("options are generic" + (
            " and in the same order" if a.gen_seq == b.gen_seq else " but in a different order"))
    else:
        if a.opt_ctr == b.opt_ctr and a.opt_seq != b.opt_seq:
            notes.append("options reordered")
        elif a.opt_ctr != b.opt_ctr:
            gone = [" ".join(o) for o in (a.opt_ctr - b.opt_ctr).elements()]
            new = [" ".join(o) for o in (b.opt_ctr - a.opt_ctr).elements()]
            if a.opt_ctr_m == b.opt_ctr_m:
                notes.append("option numbers differ")
            else:
                notes.append("options differ: %s has %s; %s has %s" % (
                    names[0], _clip("; ".join(gone) or "none", 60),
                    names[1], _clip("; ".join(new) or "none", 60)))
    if not stem_eq:
        if a.stem_m == b.stem_m:
            nums = [(x, y) for x, y in zip(a.stem, b.stem) if x != y]
            notes.append("stem numbers differ: " + ", ".join(
                "%s>%s" % (x, y) for x, y in nums[:4]))
        else:
            notes.append("stem wording differs (%.0f%% alike)" % (stem_sim * 100))
    return "; ".join(notes) or "identical"


def _clip(s: str, n: int) -> str:
    return s if len(s) <= n else s[:n - 1] + "…"


# ---------------------------------------------------------------------- I/O
def load_bank(path: str) -> list[dict]:
    raw = Path(path).read_text(encoding="utf-8").strip()
    data = json.loads(raw)
    # Unwrap whatever the export came wrapped in: a quoted JSON string (a pasted
    # cell), {"jsonb_agg": [...]}, or [{"jsonb_agg": [...]}] (the SQL editor's own
    # result download). A bank row has a "text" key; a wrapper has just one other key.
    for _ in range(4):
        if isinstance(data, str):
            data = json.loads(data)
        elif isinstance(data, dict) and "text" not in data and len(data) == 1:
            data = next(iter(data.values()))
        elif (isinstance(data, list) and len(data) == 1 and isinstance(data[0], dict)
              and "text" not in data[0] and len(data[0]) == 1):
            data = next(iter(data[0].values()))
        else:
            break
    if not isinstance(data, list):
        raise SystemExit("bank file is not a list of questions")
    return data


def load_new(path: str, label: str) -> list[dict]:
    p = Path(path)
    if p.is_dir():
        p = p / "questions.json"
    rows = json.loads(p.read_text(encoding="utf-8"))
    paper = parse_label(label)
    return [{**paper, "qn": r.get("question_number"),
             "text": r.get("content_text"), "options": r.get("options")}
            for r in rows]


def parse_label(label: str) -> dict:
    """"TJC 2026 H2 P1" -> {school, year, level, paper}."""
    parts = label.split()
    if len(parts) != 4 or not parts[1].isdigit() or not parts[3][1:].isdigit():
        raise SystemExit('--label must look like "TJC 2026 H2 P1", got %r' % label)
    return {"school": parts[0], "year": int(parts[1]), "level": parts[2],
            "paper": int(parts[3][1:])}


def _same_paper(row: dict, label: str) -> bool:
    """True when a bank row belongs to the paper being checked."""
    if not label:
        return False
    want = parse_label(label)
    return (str(row.get("school")) == want["school"]
            and str(row.get("year")) == str(want["year"])
            and str(row.get("level")) == want["level"]
            and str(row.get("paper")) == str(want["paper"]))


# ------------------------------------------------------------------ commands
_ORDER = {"EXACT": 0, "SAME, NUMBERS CHANGED": 1, "NEAR": 2,
          "SAME OPTIONS, STEM DIFFERS": 3, "SAME STEM, OPTIONS DIFFER": 4,
          "POSSIBLE (GENERIC OPTIONS)": 5, "POSSIBLE (FIGURE OPTIONS)": 6}


def check_new(new_rows: list[dict], bank_rows: list[dict], label: str,
              keep: int = 3) -> list[dict]:
    bank = [Q(r) for r in bank_rows if not _same_paper(r, label)]
    results = []
    for r in new_rows:
        nq = Q(r)
        hits = []
        for bq in bank:
            h = compare(nq, bq)
            if h:
                h["source"] = bq.label
                h["bank_id"] = bq.row.get("id")
                h["bank_key"] = bq.row.get("key")
                hits.append(h)
        hits.sort(key=lambda h: (_ORDER[h["verdict"]], -h["stem_sim"]))
        if hits:
            results.append({"qn": r.get("qn"), "stem": nq.stem_text,
                            "hits": hits[:keep], "n_hits": len(hits)})
    return results


def report_new(results: list[dict], label: str, total: int) -> str:
    out = ["# MCQ repeat check: %s" % label, "",
           "%d of %d questions have a possible match in the bank. "
           "Rule on each: ingest anyway / skip / ingest and link." % (len(results), total),
           ""]
    if not results:
        out.append("No repeats found.")
        return "\n".join(out) + "\n"
    out += ["| New Q | Matches (source) | Verdict | Stem | Options | What differs |",
            "|---|---|---|---|---|---|"]
    for r in results:
        for i, h in enumerate(r["hits"]):
            out.append("| %s | %s | %s | %s | %s | %s |" % (
                ("Q%s: %s" % (r["qn"], _clip(r["stem"], 70))) if i == 0 else "",
                h["source"], h["verdict"], h["stem_sim"],
                "n/a" if h["opt_sim"] is None else h["opt_sim"],
                h["differs"].replace("|", "/")))
        if r["n_hits"] > len(r["hits"]):
            out.append("| | (+%d weaker matches not shown) | | | | |"
                       % (r["n_hits"] - len(r["hits"])))
    return "\n".join(out) + "\n"


def audit(bank_rows: list[dict]) -> tuple[list[list[Q]], list[tuple]]:
    qs = [Q(r) for r in bank_rows]
    parent = list(range(len(qs)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    weak = []
    strong = {"EXACT", "SAME, NUMBERS CHANGED", "NEAR"}
    for i in range(len(qs)):
        for j in range(i + 1, len(qs)):
            if qs[i].label == qs[j].label:
                continue
            h = compare(qs[i], qs[j])
            if not h:
                continue
            if h["verdict"] in strong:
                parent[find(i)] = find(j)
            else:
                weak.append((qs[i], qs[j], h))
    groups: dict[int, list[Q]] = {}
    for i, q in enumerate(qs):
        groups.setdefault(find(i), []).append(q)
    return [g for g in groups.values() if len(g) > 1], weak


def _short(q: "Q") -> str:
    r = q.row
    return "%s %s" % (r.get("school"), r.get("year"))


def report_audit(groups, weak, total: int) -> str:
    out = ["# MCQ repeat audit of the bank", "",
           "%d MCQs checked. %d repeated question(s) found (%d weaker pair(s) "
           "listed separately). Report only: nothing is changed." %
           (total, len(groups), len(weak)), ""]
    for n, g in enumerate(sorted(groups, key=lambda g: g[0].label), 1):
        g = sorted(g, key=lambda q: q.label)
        out.append("## Repeat %d: %s" % (n, _clip(g[0].stem_text, 90)))
        for q in g:
            out.append("- %s (key %s)" % (q.label, q.row.get("key") or "?"))
        best = None
        for q in g[1:]:
            h = compare(g[0], q, (_short(g[0]), _short(q)))
            if h and (best is None or _ORDER[h["verdict"]] < _ORDER[best[1]["verdict"]]):
                best = (q, h)
        if best:
            q, h = best
            out.append("  - %s vs %s: %s, stem %s, options %s; %s" % (
                g[0].label, q.label, h["verdict"], h["stem_sim"],
                "n/a" if h["opt_sim"] is None else h["opt_sim"], h["differs"]))
        out.append("")
    if weak:
        out += ["## Weaker pairs (check by eye)", "",
                "| A | B | Verdict | Stem | Options |", "|---|---|---|---|---|"]
        for a, b, h in weak:
            out.append("| %s | %s | %s | %s | %s |" % (
                a.label, b.label, h["verdict"], h["stem_sim"],
                "n/a" if h["opt_sim"] is None else h["opt_sim"]))
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("export-sql", help="print the SQL that exports the bank's MCQs")
    n = sub.add_parser("new", help="check a freshly extracted MCQ paper")
    n.add_argument("paper", help="extractor outdir or questions.json")
    n.add_argument("--bank", required=True)
    n.add_argument("--label", required=True, help='e.g. "TJC 2026 H2 P1"')
    n.add_argument("-o", "--out")
    a = sub.add_parser("audit", help="find repeats already in the bank")
    a.add_argument("--bank", required=True)
    a.add_argument("-o", "--out")
    args = ap.parse_args(argv)

    if args.cmd == "export-sql":
        print(EXPORT_SQL)
        return 0
    bank = load_bank(args.bank)
    if args.cmd == "new":
        new = load_new(args.paper, args.label)
        text = report_new(check_new(new, bank, args.label), args.label, len(new))
    else:
        groups, weak = audit(bank)
        text = report_audit(groups, weak, len(bank))
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print("wrote", args.out)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
