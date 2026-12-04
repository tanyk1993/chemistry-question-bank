#!/usr/bin/env python3
"""Emit the paper + questions + assets migration for an MCQ question paper.

Kept separate from `gen_migration.py`, which attaches worked solutions to
questions that ALREADY EXIST. This one creates them, so its guards are
different and its failure modes are worse: `gen_migration.py` can at worst
overwrite a worked solution, this can silently create a second copy of a whole
paper.

THE GUARDS, AND WHY EACH ONE IS THERE (handoff SS8, SS11)
--------------------------------------------------------
* `papers` has NO unique constraint on (school, year, paper_number) and neither
  does `questions` on (paper_id, question_number), so `ON CONFLICT` is not
  available and a second run duplicates everything in silence. Hence an
  explicit RAISE EXCEPTION pre-flight.

* RI 2024 **H1** P1 is already live. School, year and paper_number are all
  identical to the paper being inserted here; only `level` differs. A guard
  that forgot `level` would either refuse the insert or, worse, be written
  loosely enough to attach 30 H2 questions to the H1 paper.

* `papers.status` and `questions.status` both DEFAULT to 'pending', and the
  read policy is `is_allowed() AND (status='approved' OR is_reviewer())`. Left
  at the default the paper inserts, reports success, and is invisible to every
  colleague who is not a reviewer. Both are set explicitly.

* `content_text` must be non-null or the question is invisible to search:
  content_search is generated from (content_text, keywords, options) and
  `content_html` is NOT an input.

* The whole thing is ONE statement built from data-modifying CTEs, so the paper,
  its questions and their assets cannot be partially applied. Supabase's linter
  warns "creates a table without enabling RLS" for this shape -- a known false
  positive (handoff SS4), no table is created.

Usage:
  python3 -m ingest.gen_question_migration <outdir> <answer_key.json | -> <dest.sql> \
      [--school RI] [--year 2024] [--paper 1] [--level H2] [--assessment prelim]

School/year/paper/level/assessment default to the values this script was
originally written for (RI 2024 H2 P1) so an old invocation keeps working
unchanged; a new paper passes its own values explicitly, following the same
--school/--year/--level/--paper convention as gen_parts_answers_migration.py
and its siblings, rather than a second hardcoded copy of this file.

If `asset_plan.json` has no rows (figures not yet cropped -- diagrams is a
separate phase from loading question text), the whole `question_assets`
INSERT is omitted rather than emitted with an empty VALUES list, which is not
valid SQL. A later migration attaches assets once they exist, the same way
`gen_parts_answers_migration.py` attaches worked-solution figures after the
fact.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

TAG = "$qh$"


def _lit(s: str) -> str:
    """Dollar-quote a value, having checked the delimiter is not inside it.

    Handoff SS11: test for the ACTUAL tag, not a substring of it.
    """
    if TAG in s:
        raise SystemExit("dollar-quote tag %s occurs inside a value" % TAG)
    return TAG + s + TAG


def main(outdir: str, keyfile: str, dest: str, *,
        school: str = "RI", year: int = 2024, paper: int = 1, level: str = "H2",
        assessment: str = "prelim", is_prelim: bool = True,
        links: dict | None = None):
    SCHOOL, YEAR, PAPER, LEVEL, ASSESSMENT = school, year, paper, level, assessment
    out = Path(outdir)
    rows = json.loads((out / "questions.json").read_text(encoding="utf-8"))
    plan = json.loads((out / "asset_plan.json").read_text(encoding="utf-8"))
    # LINKS: questions this paper repeats from a paper already in the bank. They
    # get NO question row of their own: a `question_sources` row points at the
    # original instead, so the card shows both source stamps (see
    # claude/mcq-repeat-check-plan.md). Keyed by this paper's question number.
    links = {int(k): v for k, v in (links or {}).items()}
    unknown = sorted(set(links) - {r["question_number"] for r in rows})
    if unknown:
        raise SystemExit("--link names questions this paper does not have: %s" % unknown)
    for qn, o in links.items():
        bad = {"school", "year", "level", "paper", "qn"} - set(o)
        if bad:
            raise SystemExit("link for Q%d is missing %s" % (qn, sorted(bad)))
    n_all = len(rows)
    rows = [r for r in rows if r["question_number"] not in links]
    dropped_assets = [a for a in plan if a["question"] in links]
    plan = [a for a in plan if a["question"] not in links]
    # keyfile "-" = NO answer keys at all: `answer_key` is inserted as NULL and
    # set later, at the answers stage (ACJC 2024 H2 P1 precedent --
    # gen_answers_migration.py's --answer-key, whose pre-flight asserts the
    # column IS still NULL). Used when the user says "do not touch the answers".
    no_keys = keyfile in ("-", "")
    keys = {} if no_keys else json.loads(Path(keyfile).read_text(encoding="utf-8"))

    missing = [] if no_keys else [r["question_number"] for r in rows
                                  if str(r["question_number"]) not in keys]
    if missing:
        raise SystemExit("no answer key for questions %s" % missing)

    L: list = []
    add = L.append
    add("-- %s %d %s Paper %d -- paper + %d questions + %d assets"
        % (SCHOOL, YEAR, LEVEL, PAPER, len(rows), len(plan)))
    if links:
        add("-- %d of the paper's %d questions are REPEATS of questions already in the"
            % (len(links), n_all))
        add("-- bank: no question row is created for them, a question_sources row links"
            " each to its original:")
        for qn in sorted(links):
            o = links[qn]
            add("--   Q%d = %s %s %s P%s Q%s" % (qn, o["school"], o["year"], o["level"],
                                                   o["paper"], o["qn"]))
    add("-- Generated by gen_question_migration.py. DRY RUN: ends in ROLLBACK.")
    add("-- Flip ROLLBACK to COMMIT once the output looks right, then confirm")
    add("-- with the SEPARATE verification SELECT at the bottom (SS9: a dry run")
    add("-- and a real commit print identical output).")
    add("")
    add("BEGIN;")
    add("")
    add("-- ---------------------------------------------------------------")
    add("-- PRE-FLIGHT. No unique constraint exists on papers or questions,")
    add("-- so a second run would duplicate the entire paper in silence.")
    add("-- ---------------------------------------------------------------")
    add("DO $preflight$")
    add("DECLARE n int;")
    add("BEGIN")
    add("  -- 1. this exact paper must not already be loaded. LEVEL is part of")
    add("  --    the key: some schools' H1 paper of the same number shares")
    add("  --    school, year and paper_number with this one (see guard 2).")
    add("  SELECT count(*) INTO n FROM papers")
    add("   WHERE school = %s AND year = %d AND paper_number = %d"
        % (_lit(SCHOOL), YEAR, PAPER))
    add("     AND level = '%s';" % LEVEL)
    add("  IF n <> 0 THEN")
    add("    RAISE EXCEPTION '%s %d %s P%d is already loaded (%% paper row(s)) "
        "-- re-running would duplicate it', n;" % (SCHOOL, YEAR, LEVEL, PAPER))
    add("  END IF;")
    add("")
    add("  -- 2. the H1 paper of the same number must be left alone. This is a")
    add("  --    tripwire, not a requirement: if it is missing, something about")
    add("  --    the data is not what this migration was written against.")
    add("  SELECT count(*) INTO n FROM papers")
    add("   WHERE school = %s AND year = %d AND paper_number = %d AND level = 'H1';"
        % (_lit(SCHOOL), YEAR, PAPER))
    add("  IF n <> 1 THEN")
    add("    RAISE WARNING 'expected exactly 1 %s %d H1 P%d paper, found %%', n;"
        % (SCHOOL, YEAR, PAPER))
    add("  END IF;")
    if links:
        add("")
        add("  -- 3. every ORIGINAL a repeat is linked to must exist exactly once, as an")
        add("  --    approved MCQ, and must itself be a real row (not another link).")
        add("  --    question_sources must exist (ingest/sql/add_question_sources.sql).")
        add("  IF to_regclass('public.question_sources') IS NULL THEN")
        add("    RAISE EXCEPTION 'question_sources does not exist: run "
            "add_question_sources.sql first';")
        add("  END IF;")
        for qn in sorted(links):
            o = links[qn]
            add("  SELECT count(*) INTO n FROM questions q JOIN papers p ON p.id = q.paper_id")
            add("   WHERE p.school = %s AND p.year = %d AND p.paper_number = %d"
                " AND p.level = %s" % (_lit(o["school"]), int(o["year"]),
                                       int(o["paper"]), _lit(o["level"])))
            add("     AND q.question_number = %d AND q.type = 'mcq' AND q.status = 'approved';"
                % int(o["qn"]))
            add("  IF n <> 1 THEN")
            add("    RAISE EXCEPTION 'link Q%d: expected exactly 1 original (%s %s %s P%s Q%s), "
                "found %%', n;" % (qn, o["school"], o["year"], o["level"], o["paper"], o["qn"]))
            add("  END IF;")
    add("END")
    add("$preflight$;")
    add("")
    add("-- ---------------------------------------------------------------")
    add("-- One statement: paper, questions and assets, or none of them.")
    add("-- status is set EXPLICITLY on both paper and questions -- the column")
    add("-- defaults to 'pending', which inserts fine and is then invisible to")
    add("-- every non-reviewer.")
    add("-- ---------------------------------------------------------------")
    add("WITH p AS (")
    add("  INSERT INTO papers (school, year, paper_number, level, paper_name,")
    add("                      is_prelim, assessment_type, status, source_type)")
    add("  VALUES (%s, %d, %d, '%s', NULL, %s, '%s', 'approved', 'docx')"
        % (_lit(SCHOOL), YEAR, PAPER, LEVEL, "true" if is_prelim else "false",
           ASSESSMENT))
    add("  RETURNING id")
    add(")")
    if links:
        add(", s AS (")
        add("  INSERT INTO question_sources (question_id, paper_id, question_number)")
        add("  SELECT oq.id, p.id, l.new_qn")
        add("    FROM p,")
        add("         (VALUES")
        lv = []
        for qn in sorted(links):
            o = links[qn]
            lv.append("           (%d, %s, %d, %s, %d, %d)"
                      % (qn, _lit(o["school"]), int(o["year"]), _lit(o["level"]),
                         int(o["paper"]), int(o["qn"])))
        add(",\n".join(lv))
        add("         ) AS l(new_qn, school, year, level, paper, qn)")
        add("    JOIN papers op ON op.school = l.school AND op.year = l.year")
        add("                  AND op.level = l.level AND op.paper_number = l.paper")
        add("    JOIN questions oq ON oq.paper_id = op.id AND oq.question_number = l.qn")
        add("                     AND oq.type = 'mcq' AND oq.status = 'approved'")
        add("  RETURNING question_id")
        add(")")
    if plan:
        add(", q AS (")
    add("  INSERT INTO questions (paper_id, type, question_number, content_html,")
    add("                         content_text, options, answer_key, marks, status)")
    add("  SELECT p.id, 'mcq', v.qn, v.html, v.txt, v.opts::jsonb, v.akey, 1, 'approved'")
    add("    FROM p, (VALUES")
    vals = []
    for r in sorted(rows, key=lambda r: r["question_number"]):
        qn = r["question_number"]
        vals.append("      (%d, %s, %s, %s, %s)"
                    % (qn, _lit(r["content_html"]), _lit(r["content_text"]),
                       _lit(json.dumps(r["options"], ensure_ascii=False)),
                       "NULL::text" if no_keys else _lit(keys[str(qn)])))
    add(",\n".join(vals))
    add("    ) AS v(qn, html, txt, opts, akey)")
    if plan:
        add("  RETURNING id, question_number")
        add(")")
        add("INSERT INTO question_assets (question_id, slot, storage_path, ordinal)")
        add("SELECT q.id, a.slot, a.path, a.ord")
        add("  FROM q JOIN (VALUES")
        arows = []
        for a in sorted(plan, key=lambda a: (a["question"], a["ordinal"])):
            arows.append("    (%d, %s, %s, %d)"
                         % (a["question"], _lit(a["slot"]),
                            _lit(a["storage_path"]), a["ordinal"]))
        add(",\n".join(arows))
        add("  ) AS a(qn, slot, path, ord) ON a.qn = q.question_number")
        add("RETURNING question_id, slot, storage_path, ordinal;")
    else:
        # No figures cropped yet -- diagrams is a separate phase (see module
        # docstring). An INSERT with an empty VALUES list is not valid SQL, so
        # the whole assets clause is omitted rather than emitted broken; a
        # later migration attaches question_assets once the images exist.
        add("  RETURNING id;")
    add("")
    if links:
        add("-- Expect %d question row(s) inserted and %d question_sources row(s) linking "
            "the repeats." % (len(rows), len(links)))
    if plan:
        add("-- Expect %d asset rows returned." % len(plan))
    else:
        add("-- No question_assets inserted -- figures not yet cropped "
            "(diagrams is a separate phase); a later migration attaches them.")
    add("")
    add("-- Flip to COMMIT when the above looks right.")
    add("ROLLBACK;")
    add("")
    add("-- ---------------------------------------------------------------")
    add("-- VERIFICATION -- run SEPARATELY, after COMMIT.")
    add("-- ---------------------------------------------------------------")
    add("-- select q.question_number, q.answer_key, q.marks,")
    add("--        length(q.content_html)              as html_chars,")
    add("--        length(q.content_text)              as text_chars,")
    add("--        q.content_search is not null        as searchable,")
    add("--        count(a.id)                         as assets,")
    add("--        string_agg(a.slot, ',' order by a.ordinal) as slots")
    add("--   from questions q")
    add("--   left join question_assets a on a.question_id = q.id")
    add("--   join papers p on p.id = q.paper_id")
    add("--  where p.school = '%s' and p.year = %d" % (SCHOOL, YEAR))
    add("--    and p.paper_number = %d and p.level = '%s'" % (PAPER, LEVEL))
    add("--  group by q.question_number, q.answer_key, q.marks,")
    add("--           q.content_html, q.content_text, q.content_search")
    add("--  order by q.question_number;")
    add("-- Expect %d rows, every searchable = true, %d assets in total."
        % (len(rows), len(plan)))
    if links:
        add("--")
        add("-- select s.question_number as this_paper_qn, op.school, op.year, op.level,")
        add("--        op.paper_number, oq.question_number as original_qn")
        add("--   from question_sources s")
        add("--   join papers np on np.id = s.paper_id")
        add("--   join questions oq on oq.id = s.question_id")
        add("--   join papers op on op.id = oq.paper_id")
        add("--  where np.school = '%s' and np.year = %d and np.paper_number = %d"
            " and np.level = '%s'" % (SCHOOL, YEAR, PAPER, LEVEL))
        add("--  order by s.question_number;")
        add("-- Expect %d rows." % len(links))
    bad = [l for l in L if "%%" in l]
    if bad:
        raise SystemExit("emitted SQL contains a literal %%%% -- see "
                         "gen_tag_migration.py:\n  " + "\n  ".join(bad))
    Path(dest).write_text("\n".join(L) + "\n", encoding="utf-8")
    print("wrote", dest)
    print("  1 paper, %d questions, %d assets" % (len(rows), len(plan)))
    if links:
        print("  %d repeat(s) linked, not inserted: Q%s"
              % (len(links), ", Q".join(str(q) for q in sorted(links))))
        if dropped_assets:
            print("  note: %d figure asset(s) planned for the repeats were left out "
                  "(do not upload or size them)" % len(dropped_assets))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    ap.add_argument("keyfile")
    ap.add_argument("dest")
    ap.add_argument("--school", default="RI")
    ap.add_argument("--year", type=int, default=2024)
    ap.add_argument("--paper", type=int, default=1)
    ap.add_argument("--level", default="H2")
    ap.add_argument("--assessment", default="prelim")
    ap.add_argument("--not-prelim", action="store_true",
                    help="papers.is_prelim = false (e.g. a real A Level paper)")
    ap.add_argument("--link", metavar="LINKS.json", default=None,
                    help='repeats of questions already in the bank: {"14": {"school": '
                         '"EJC", "year": 2024, "level": "H2", "paper": 1, "qn": 7}} '
                         "(this paper's question number -> the original). No row is "
                         "inserted for them; a question_sources row links each.")
    a = ap.parse_args()
    links = json.loads(Path(a.link).read_text(encoding="utf-8")) if a.link else None
    main(a.outdir, a.keyfile, a.dest, school=a.school, year=a.year,
        paper=a.paper, level=a.level, assessment=a.assessment,
        is_prelim=not a.not_prelim, links=links)
