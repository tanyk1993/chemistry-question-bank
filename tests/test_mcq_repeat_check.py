"""Tests for ingest/mcq_repeat_check.py (the MCQ repeat detector).

Fixtures are built the way the extractor builds them: `content_text` is the
stem followed by "A <text> B <text> ...", and `options` is {"A": "...", ...}.
The first fixture is the real CJC 2024 / HCI 2026 P1 Q1 pair.

Each negative test is the one that proves the detector can FAIL to match
(handoff SS9: a check that cannot fail is not a check).

Run:  python3 -m pytest tests/test_mcq_repeat_check.py -q
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ingest import mcq_repeat_check as M          # noqa: E402


def mk(school, year, paper, qn, stem, opts, level="H2"):
    text = stem + " " + " ".join("%s %s" % (k, v) for k, v in sorted(opts.items()))
    return {"school": school, "year": year, "level": level, "paper": paper,
            "qn": qn, "id": "%s-%s-%s" % (school, year, qn),
            "text": text, "options": opts}


BOND_STEM = ("Which of the following statements about the properties associated "
             "with ionic and covalent bonds is correct?")
BOND_OPTS = {
    "A": "The only covalent compounds with high melting points are those in which hydrogen bonds occur.",
    "B": "Any covalent compound that contains both oxygen and hydrogen in its molecule forms hydrogen bonds.",
    "C": "Both ionic bonds and covalent bonds cannot occur in the same compound.",
    "D": "Ionic compounds differ from metals in that ionic compounds do not conduct electricity in the solid state.",
}
CJC = mk("CJC", 2024, 1, 1, BOND_STEM, BOND_OPTS)

UNRELATED = mk("RI", 2024, 1, 9,
               "Hydrogen peroxide decomposes in the presence of manganese(IV) oxide "
               "as a catalyst. What is the oxidation state change of oxygen in this reaction?",
               {"A": "-1 to 0 only", "B": "-1 to -2 only", "C": "-1 to 0 and -2",
                "D": "0 to -2 only"})


def one(new, bank):
    return M.compare(M.Q(new), M.Q(bank))


def test_real_pair_with_reordered_options_is_exact():
    shuffled = dict(zip("ABCD", [BOND_OPTS[k] for k in "CADB"]))
    hci = mk("HCI", 2026, 1, 1, BOND_STEM, shuffled)
    h = one(hci, CJC)
    assert h["verdict"] == "EXACT"
    assert "options reordered" in h["differs"]


def test_identical_after_punctuation_and_case_is_exact():
    hci = mk("HCI", 2026, 1, 1, BOND_STEM.replace("?", " ?").lower(), BOND_OPTS)
    assert one(hci, CJC)["verdict"] == "EXACT"


def test_unrelated_questions_do_not_match():
    assert one(UNRELATED, CJC) is None


def test_changed_option_text_is_not_exact():
    opts = dict(BOND_OPTS, D="Ionic compounds conduct electricity in the molten state only.")
    h = one(mk("HCI", 2026, 1, 1, BOND_STEM, opts), CJC)
    assert h is not None and h["verdict"] != "EXACT"
    assert "options differ" in h["differs"]


def test_same_question_with_numbers_changed():
    a = mk("AAA", 2024, 1, 5,
           "A 25.0 cm3 sample of 0.50 mol dm-3 hydrochloric acid is titrated against "
           "sodium hydroxide solution until the indicator changes colour. "
           "What is the volume of sodium hydroxide needed?",
           {"A": "12.5 cm3 of NaOH solution is needed to neutralise the sample",
            "B": "25.0 cm3 of NaOH solution is needed to neutralise the sample",
            "C": "50.0 cm3 of NaOH solution is needed to neutralise the sample",
            "D": "75.0 cm3 of NaOH solution is needed to neutralise the sample"})
    b = mk("BBB", 2026, 1, 7,
           "A 20.0 cm3 sample of 0.25 mol dm-3 hydrochloric acid is titrated against "
           "sodium hydroxide solution until the indicator changes colour. "
           "What is the volume of sodium hydroxide needed?",
           {"A": "10.0 cm3 of NaOH solution is needed to neutralise the sample",
            "B": "20.0 cm3 of NaOH solution is needed to neutralise the sample",
            "C": "40.0 cm3 of NaOH solution is needed to neutralise the sample",
            "D": "60.0 cm3 of NaOH solution is needed to neutralise the sample"})
    h = one(b, a)
    assert h["verdict"] == "SAME, NUMBERS CHANGED"
    assert "numbers differ" in h["differs"]


def test_generic_statement_options_do_not_false_match():
    opts = {"A": "1 only", "B": "1 and 2 only", "C": "2 and 3 only", "D": "1, 2 and 3"}
    a = mk("AAA", 2024, 1, 2, "The following statements are made about the periodic table "
           "and the elements of Period 3. 1 Sodium is a metal. 2 Chlorine is a gas. "
           "3 Argon forms many compounds. Which statements are correct?", opts)
    b = mk("BBB", 2026, 1, 3, "Three statements are made about the transition elements "
           "in the d block of the table. 1 They form coloured ions. 2 They show variable "
           "oxidation states. 3 They have low melting points. Which are correct?", opts)
    assert one(a, b) is None


_RELATIONSHIPS = (
    "Relationship 1 Ksp is the product of the ion concentrations. Relationship 2 the "
    "complex formation constant equals the ratio of complex to free ions. Relationship 3 "
    "the overall equilibrium constant is the product of the two. Relationship 4 the "
    "standard Gibbs free energy change is related to the natural logarithm of the "
    "constant. Which combination of relationships correctly describes the dissolving of "
    "silver chloride in the solution?")
_GENERIC = {"A": "1 and 2 only", "B": "2 and 3 only", "C": "1, 2 and 3 only",
            "D": "1, 2, 3 and 4"}


def test_real_ejc_njc_pair_is_exact():
    """EJC 2024 P1 Q7 / NJC 2024 P1 Q14, the REAL text from the bank export (found by
    hand 2026-12-04, flagged only POSSIBLE until the audit showed why): generic options
    in the same order, but NJC dropped the word "only", plus a comma, "NH3(aq)" vs
    "NH3." and "dilute NH3(aq)"."""
    common = ("In this question{c} the symbol \u2018<\u2019 means \u2018less positive than\u2019 or "
              "\u2018more negative than\u2019. Silver chloride dissolves in dilute NH3(aq) whereas "
              "silver bromide is only soluble in concentrated NH3{aq}. The following equations "
              "represent the equilibria involved. AgCl(s) \u21cc AgCl(aq) \u2206G1 AgCl(aq) + 2NH3(aq) "
              "\u21cc Ag(NH3)2Cl(aq) \u2206G2 AgBr(s) \u21cc AgBr(aq) \u2206G3 AgBr(aq) + 2NH3(aq) "
              "\u21cc Ag(NH3)2Br(aq) \u2206G4 Some relationships between the free energies of these "
              "four reactions are as follows. (\u2206G1 + \u2206G2) < (\u2206G3 + \u2206G4) \u2206G2 = "
              "\u2206G4 \u2206G2 < \u2206G4 \u2206G1 < \u2206G3 Which relationships are correct?")
    ejc = mk("EJC", 2024, 1, 7, common.format(c=",", aq="(aq)"),
             {"A": "1, 2 and 4 only", "B": "1 and 3 only", "C": "2 and 4 only", "D": "3 only"})
    njc = mk("NJC", 2024, 1, 14, common.format(c="", aq=""),
             {"A": "1, 2 and 4", "B": "1 and 3", "C": "2 and 4", "D": "3 only"})
    h = one(njc, ejc)
    assert h["verdict"] == "EXACT" and "generic" in h["differs"]
    # a few extra words in one stem: still flagged, as NEAR
    wordy = mk("EJC", 2024, 1, 7, common.format(c=",", aq="(aq)") + " Choose carefully.",
               {"A": "1, 2 and 4 only", "B": "1 and 3 only", "C": "2 and 4 only", "D": "3 only"})
    assert one(njc, wordy)["verdict"] in ("NEAR", "EXACT")


def test_the_word_only_is_ignored_for_generic_options_but_order_still_counts():
    stem = "In this question AgCl dissolves in concentrated NH3. " + _RELATIONSHIPS
    a = mk("EJC", 2024, 1, 7, stem, {"A": "1 and 2 only", "B": "2 and 3 only",
                                     "C": "1, 2 and 3 only", "D": "3 only"})
    b = mk("NJC", 2024, 1, 14, stem, {"A": "1 and 2", "B": "2 and 3",
                                      "C": "1, 2 and 3", "D": "3 only"})
    assert one(b, a)["verdict"] == "EXACT"
    swapped = mk("NJC", 2024, 1, 14, stem, {"A": "2 and 3", "B": "1 and 2",
                                            "C": "1, 2 and 3", "D": "3 only"})
    assert one(swapped, a)["verdict"] == "POSSIBLE (GENERIC OPTIONS)"


def test_generic_options_in_a_different_order_are_only_possible():
    shuffled = dict(zip("ABCD", [_GENERIC[k] for k in "DCBA"]))
    stem = "In this question AgCl dissolves in concentrated NH3. " + _RELATIONSHIPS
    h = one(mk("NJC", 2024, 1, 14, stem, shuffled), mk("EJC", 2024, 1, 7, stem, _GENERIC))
    assert h["verdict"] == "POSSIBLE (GENERIC OPTIONS)"


def test_state_symbols_are_ignored_in_stems_and_options():
    a = mk("AAA", 2024, 1, 3, BOND_STEM + " Consider NaCl(s) and HCl(aq) here.", BOND_OPTS)
    b = mk("BBB", 2026, 1, 3, BOND_STEM + " Consider NaCl and HCl here.", BOND_OPTS)
    assert one(a, b)["verdict"] == "EXACT"


def test_statement_type_options_do_not_false_match():
    """Both statements are correct / Statement 1 only ... are generic: the content is
    in the stem (A Level 2024 Q12 vs Q16 vs YIJC 2026 Q15 were flagged before this)."""
    opts = {"A": "Both statements are correct.", "B": "Statement 1 only is correct.",
            "C": "Statement 2 only is correct.", "D": "Neither statement is correct."}
    a = mk("AAA", 2024, 1, 12, "Iron is a suitable catalyst for the industrial synthesis of "
           "ammonia. Consider the two statements. 1 Iron is a good catalyst for this "
           "process. 2 Iron provides a surface on which nitrogen adsorbs. Which is right?", opts)
    b = mk("BBB", 2026, 1, 15, "Nickel is used as a catalyst in the hydrogenation of ethene. "
           "Consider the two statements. 1 Nickel is a suitable catalyst because it is cheap "
           "and abundant. 2 Nickel is a heterogeneous catalyst here. Which is right?", opts)
    assert M.Q(a).generic
    assert one(a, b) is None


def test_a_variant_with_one_changed_option_is_near_but_different_options_are_not():
    stem = ("Which of the following shows the correct shape and bond angle of the molecule "
            "given? molecule | shape | bond angle |")
    a = mk("CJC", 2024, 1, 2, stem, {"A": "OF2 | bent | 117o", "B": "BH3 | trigonal pyramidal | 120o",
                                     "C": "XeF4 | tetrahedral | 109o", "D": "SF6 | octahedral | 90o"})
    b = mk("EJC", 2024, 1, 4, stem, {"A": "OF2 | bent | 117o", "B": "BF3 | trigonal pyramidal | 120o",
                                     "C": "XeF4 | tetrahedral | 109.5o", "D": "SF6 | octahedral | 90o"})
    h = one(a, b)
    assert h["verdict"] == "NEAR" and "options differ" in h["differs"]
    other = mk("XXX", 2026, 1, 6, stem, {"A": "PCl3 | trigonal planar | polar", "B": "XeF4 | square planar | non-polar",
                                         "C": "BrF3 | T-shaped | polar", "D": "SeF6 | octahedral | non-polar"})
    h2 = one(other, a)
    assert h2 is None or h2["verdict"] == "SAME STEM, OPTIONS DIFFER"   # never a NEAR repeat


def test_options_sharing_chemistry_words_are_not_the_same_options():
    """Fuzzy option overlap must not trigger SAME OPTIONS (it flooded the real audit)."""
    a = mk("AAA", 2024, 1, 3, "A reaction of ammonia with platinum chloride is carried out in a closed "
           "vessel at constant temperature and the product is isolated and weighed carefully.",
           {"A": "Pt(NH3)6Cl2 is formed with coordination number six", "B": "Pt(NH3)4Cl4 is formed with coordination number four",
            "C": "Pt(NH3)6Cl4 is formed with coordination number six", "D": "Pt(NH3)2Cl4 is formed with coordination number two"})
    b = mk("BBB", 2026, 1, 9, "Which complex ion is the most likely product when a platinum salt dissolves "
           "in excess aqueous ammonia and is then evaporated to dryness in the laboratory?",
           {"A": "Pt(NH3)6Cl2 is formed with coordination number four", "B": "Pt(NH3)4Cl4 is formed with coordination number six",
            "C": "Pt(NH3)6Cl4 is formed with coordination number two", "D": "Pt(NH3)2Cl4 is formed with coordination number six"})
    h = one(a, b)
    assert h is None or h["verdict"] != "SAME OPTIONS, STEM DIFFERS"


def test_figure_options_are_possible_not_confirmed():
    figs = {k: "[structure %s]" % k for k in "ABCD"}
    stem = ("Which skeletal formula represents the major organic product formed when "
            "but-2-ene reacts with hydrogen bromide under room temperature conditions?")
    h = one(mk("AAA", 2024, 1, 4, stem, figs), mk("BBB", 2026, 1, 8, stem, figs))
    assert h["verdict"] == "POSSIBLE (FIGURE OPTIONS)"
    assert h["opt_sim"] is None
    # same figure placeholders but a different stem must NOT match
    other = "Which graph shows how the rate of reaction changes with concentration of the reactant?"
    assert one(mk("AAA", 2024, 1, 4, stem, figs), mk("BBB", 2026, 1, 8, other, figs)) is None


def test_formula_case_is_kept_co_is_not_cobalt():
    a = mk("AAA", 2024, 1, 6, "Which statement about CO is correct for the gas formed here?",
           {"A": "it is a toxic gas that binds to haemoglobin in the blood stream of humans",
            "B": "it is a liquid at room temperature and a good solvent for ionic compounds",
            "C": "it is a basic oxide that dissolves readily in water to give an alkali",
            "D": "it is an acidic oxide that reacts with aqueous sodium hydroxide at once"})
    b = mk("BBB", 2026, 1, 6, "Which statement about Co is correct for the gas formed here?",
           a["options"])
    assert M.Q(a).stem != M.Q(b).stem
    h = one(a, b)
    assert h is None or h["verdict"] != "EXACT"


def test_new_paper_already_in_bank_is_not_matched_to_itself():
    bank = [CJC, mk("TJC", 2026, 1, 1, BOND_STEM, BOND_OPTS)]
    new = [{"school": "TJC", "year": 2026, "level": "H2", "paper": 1, "qn": 1,
            "text": CJC["text"], "options": BOND_OPTS}]
    res = M.check_new(new, bank, "TJC 2026 H2 P1")
    assert [h["source"] for h in res[0]["hits"]] == ["CJC 2024 H2 P1 MCQ 1"]


def test_audit_groups_repeats_and_names_every_source():
    shuffled = dict(zip("ABCD", [BOND_OPTS[k] for k in "DCBA"]))
    bank = [CJC, mk("HCI", 2026, 1, 1, BOND_STEM, shuffled), UNRELATED]
    groups, _weak = M.audit(bank)
    assert len(groups) == 1
    assert sorted(q.label for q in groups[0]) == ["CJC 2024 H2 P1 MCQ 1",
                                                  "HCI 2026 H2 P1 MCQ 1"]


def test_stem_split_leaves_stem_only():
    q = M.Q(CJC)
    assert q.stem_text == BOND_STEM


def test_load_bank_accepts_a_pasted_quoted_cell(tmp_path):
    inner = json.dumps([CJC])
    f = tmp_path / "bank.json"
    f.write_text(json.dumps(inner), encoding="utf-8")      # a JSON string holding JSON
    assert M.load_bank(str(f))[0]["qn"] == 1
    f.write_text(inner, encoding="utf-8")
    assert M.load_bank(str(f))[0]["qn"] == 1
    # the Supabase editor's own download: a list holding {"jsonb_agg": [...]}
    f.write_text(json.dumps([{"jsonb_agg": [CJC]}]), encoding="utf-8")
    assert M.load_bank(str(f))[0]["qn"] == 1
    f.write_text(json.dumps({"jsonb_agg": [CJC]}), encoding="utf-8")
    assert M.load_bank(str(f))[0]["qn"] == 1


def test_extractor_shape_round_trip(tmp_path):
    """questions.json from the extractor -> report, end to end."""
    (tmp_path / "questions.json").write_text(json.dumps([{
        "question_number": 1, "content_text": CJC["text"], "options": BOND_OPTS,
        "content_html": "<p>x</p>"}]), encoding="utf-8")
    bank = tmp_path / "bank.json"
    bank.write_text(json.dumps([CJC]), encoding="utf-8")
    out = tmp_path / "r.md"
    assert M.main(["new", str(tmp_path), "--bank", str(bank),
                   "--label", "HCI 2026 H2 P1", "-o", str(out)]) == 0
    text = out.read_text(encoding="utf-8")
    assert "CJC 2024 H2 P1 MCQ 1" in text and "EXACT" in text
