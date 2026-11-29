"""VJC 2026 H2 P1 Q22 answer patch (2026-11-29): the first answers file was already run live with
R = "(C6H12)" and the school's hex-2-ene drawing. P is 3-chloropentane, so R is C5H10 / pent-2-ene.
UPDATE-ONLY (the answers file refuses a rerun: answer_key is already set):
  - questions.worked_solution of Q22: new HTML (text C5H10, picture VJC_H2_P1_Q22_ans-1b_2026.png)
  - question_assets Q22 slot ans-1: storage_path -> the NEW file name (Supabase caches the old one), width 55 pt
usage: python3 -m ingest.gen_vjc26_p1_q22_patch <worked_solutions.json> <dest.sql> [--commit]
"""
import json
import sys

ws = json.loads(open(sys.argv[1], encoding="utf-8").read())["22"]
dest = sys.argv[2]
commit = "--commit" in sys.argv
assert "C<sub>5</sub>H<sub>10</sub>" in ws and "Q22_ans-1b_2026.png" in ws and "C<sub>6</sub>H<sub>12</sub>" not in ws
assert "$ws$" not in ws
PAPER = ("p.school = 'VJC' and p.year = 2026 and p.paper_number = 1 and p.level = 'H2'")
HDR = "-- COMMIT version." if commit else "-- DRY RUN: ends in ROLLBACK."
END = "COMMIT" if commit else "ROLLBACK"
sql = """-- VJC 2026 H2 P1 Q22 answer patch: R is pent-2-ene (C5H10), not hex-2-ene (C6H12).
-- Update-only: one worked_solution and one question_assets row. @@HDR@@
BEGIN;

DO $preflight$
DECLARE n int;
BEGIN
  SELECT count(*) INTO n FROM questions q JOIN papers p ON p.id = q.paper_id
   WHERE @@PAPER@@ AND q.type = 'mcq' AND q.question_number = 22
     AND q.worked_solution LIKE '%C<sub>6</sub>H<sub>12</sub>%'
     AND q.worked_solution LIKE '%VJC_H2_P1_Q22_ans-1_2026.png%';
  IF n <> 1 THEN
    RAISE EXCEPTION 'Q22 worked_solution is not the expected old text (found % row(s)) -- already patched?', n;
  END IF;
  SELECT count(*) INTO n FROM question_assets a JOIN questions q ON q.id = a.question_id
    JOIN papers p ON p.id = q.paper_id
   WHERE @@PAPER@@ AND q.type = 'mcq' AND q.question_number = 22
     AND a.slot = 'ans-1' AND a.storage_path = 'VJC_H2_P1_Q22_ans-1_2026.png';
  IF n <> 1 THEN
    RAISE EXCEPTION 'expected exactly 1 old Q22 ans-1 asset row, found %', n;
  END IF;
END
$preflight$;

UPDATE questions q
   SET worked_solution = $ws$@@WS@@$ws$
  FROM papers p
 WHERE p.id = q.paper_id AND @@PAPER@@ AND q.type = 'mcq' AND q.question_number = 22
RETURNING q.question_number, length(q.worked_solution) AS chars;

UPDATE question_assets a
   SET storage_path = 'VJC_H2_P1_Q22_ans-1b_2026.png', display_width_pt = 55
  FROM questions q, papers p
 WHERE a.question_id = q.id AND q.paper_id = p.id AND @@PAPER@@ AND q.type = 'mcq' AND q.question_number = 22
   AND a.slot = 'ans-1' AND a.storage_path = 'VJC_H2_P1_Q22_ans-1_2026.png'
RETURNING q.question_number, a.slot, a.storage_path, a.display_width_pt;
-- Expect 1 row from each UPDATE.

@@END@@;
"""
sql = sql.replace("@@HDR@@", HDR).replace("@@PAPER@@", PAPER).replace("@@END@@", END).replace("@@WS@@", ws)
assert "@@" not in sql and "%%" not in sql
open(dest, "w", encoding="utf-8").write(sql)
print("wrote", dest)
