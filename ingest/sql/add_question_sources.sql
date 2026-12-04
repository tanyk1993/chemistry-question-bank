-- question_sources: extra appearances of ONE bank question in other papers.
--
-- A recycled MCQ is stored once (in the paper it was first ingested from) and
-- carries one row here per later paper it also appeared in, so the card can show
-- every source stamp ("CJC 2024 H2 P1 MCQ 1", "HCI 2026 H2 P1 MCQ 1") instead of
-- the bank holding two copies. See claude/mcq-repeat-check-plan.md.
--
-- Safe to run more than once (IF NOT EXISTS; the policies are skipped if present).
-- Needs no deploy by itself: until index.html is updated nothing reads the table.
--
-- Access mirrors the other content tables (HANDOFF section 8): everyone allowed
-- can read; only reviewers can write.

BEGIN;

CREATE TABLE IF NOT EXISTS question_sources (
  id              uuid        PRIMARY KEY DEFAULT gen_random_uuid(),
  question_id     uuid        NOT NULL REFERENCES questions(id) ON DELETE CASCADE,
  paper_id        uuid        NOT NULL REFERENCES papers(id)    ON DELETE CASCADE,
  question_number integer     NOT NULL,
  section_label   text,
  created_at      timestamptz NOT NULL DEFAULT now()
);

-- the same appearance can only be recorded once
CREATE UNIQUE INDEX IF NOT EXISTS question_sources_uniq
  ON question_sources (question_id, paper_id, question_number);
CREATE INDEX IF NOT EXISTS question_sources_paper_idx ON question_sources (paper_id);

ALTER TABLE question_sources ENABLE ROW LEVEL SECURITY;

DO $pol$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_policies
                  WHERE schemaname = 'public' AND tablename = 'question_sources'
                    AND policyname = 'question_sources_read') THEN
    CREATE POLICY question_sources_read ON question_sources
      FOR SELECT USING (is_allowed());
  END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_policies
                  WHERE schemaname = 'public' AND tablename = 'question_sources'
                    AND policyname = 'question_sources_write') THEN
    CREATE POLICY question_sources_write ON question_sources
      FOR ALL USING (is_reviewer()) WITH CHECK (is_reviewer());
  END IF;
END
$pol$;

COMMIT;

-- Verification (the editor shows only the last result):
select count(*) as policies,
       (select count(*) from question_sources) as rows_now
  from pg_policies where schemaname = 'public' and tablename = 'question_sources';
-- Expect policies = 2, rows_now = 0 on a first run.
