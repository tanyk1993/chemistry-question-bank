"""Hand transcription of the MI 2024 H2 Prelim Paper 3 (9729/03) worked solutions (22-page Word-exported PDF + docx twin; the solutions
are the question paper with the answers typed into it: blue = answer, underline = the school's mark keywords, red = [n] ticks and
marking notes, green / magenta = the Q2(a) working ticks, brown = a marker aside) -> worked_solutions.json + answer_assets.json (feeds
gen_answers_migration.py --type structured). The 17 drawn answers are snipped from the Word PDF by crop_mi24_p3_answers.py.

Run from the repo root:
    python3 -I ingest/build_mi24_p3_answers.py <outdir> <questions_dir>
(<questions_dir> = the folder holding questions.json from build_mi24_p3.py; the worked-solution labels must be exactly the question
parts that carry a mark badge.)

Conventions (claude/style-guide.md SS6, as build_mi24_p2_answers.py): div.worked-solution > div.part > (span.lab + div.body); answers in
span.ans with <u> on the school's underlined mark keywords; figures are bare img.ws-fig[data-asset] (MI_H2_P3_Q<n>_ans-<slot>_2024.png);
tables are table.cmp; the school's red marking notes are kept as p.mark-note ("[1] for ..." -> "1 mark for ..."). Dropped: the [n] / tick
marks, the magenta [✓] ticks in the Q2(a) table, and the "[Total: n]" lines. The green working in the Q2(a) table and the 1(b)(i) ICE
table is typed as ordinary answer text.

SPELLING / GRAMMAR FIXES made to the school's answers (standing ruling; listed to the user, veto-able):
  "x" as a multiplication sign -> "×"; hyphen minus -> U+2212; E^o -> the standard-state sign;
  1(b)(iv)  "lone-pair" -> "lone pair";
  2(c)      "The lone pair on the O atom of ethanoate and phenoxide are both able" -> "The lone pairs on the O atoms ... are both able";
  2(d)(ii)  "not possible in other intermediate" -> "in the other intermediate";
  3(c)(iii), 4(e)(i)/(ii)  "ppt" -> "precipitate" / "precipitated";
  5(d)(i)   "both nuclear charge and shielding increases" -> "increase".
Checked and left as printed (no error found): 1(b)(i) y = 0.36, 150 g; 1(c) 7.5 × 10^-6, 2.5 × 10^-6, 0.0249 g dm^-3; 3(c)(ii) 1.790,
  0.895 mol; 4(d)(i) 2.38; 4(d)(iv) 1.874 × 10^-6, 8.27; 4(e) 6.30 × 10^-6, 0.05079, 27.4 g; 5(c)(iv) 836 J, −35.4; 5(c)(v) −865;
  5(d)(ii) equation balanced; the three alternative A-C schemes of 2(a).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "MI_H2_P3", 2024
M = "−"
def sub(s): return "<sub>%s</sub>" % s
def sup(s): return "<sup>%s</sup>" % s
def i(s): return "<i>%s</i>" % s
def b(s): return "<b>%s</b>" % s
def u(s): return "<u>%s</u>" % s
L = '<i class="el">l</i>'
CL = "C" + L
DEL = "Δ"
def frac(n, d): return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (n, d)
def A(t): return '<span class="ans">%s</span>' % t
def N(t): return '<p class="mark-note">%s</p>' % t
def P(*parts): return "<p>%s</p>" % "".join(parts)
def TBL(*rows): return '<table class="cmp">%s</table>' % "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)
def _tidy(h):
    h = re.sub(r"<p>\s*</p>", "", h)
    return "\n".join(l for l in h.split("\n") if l.strip())
def PART(label, *blocks): return ('<div class="part"><span class="lab">%s</span><div class="body">%s</div></div>'
                                  % (label, _tidy("\n".join(blocks))))
EQM = "⇌"
STD = sup('<span class="pl-sym">⦵</span>')
EO = i("E") + STD
MDM = "mol dm" + sup(M + "3")
KJ = "kJ mol" + sup(M + "1")
def T(m, e): return "%s × 10%s" % (m, sup(("%s" % e).replace("-", M)))
OR = P(A("OR"))
CL2 = CL + sub(2)
CLM = CL + sup(M)
PCL3 = "PC" + L + sub(3); PCL5 = "PC" + L + sub(5); PCL6 = "[PC" + L + sub(6) + "]" + sup(M)
CO2 = "CO" + sub(2)
H2O = "H" + sub(2) + "O"
SO4 = "SO" + sub(4) + sup("2" + M)
PBSO4 = "PbSO" + sub(4); SRSO4 = "SrSO" + sub(4)
SR = "Sr" + sup("2+")
KSP = i("K") + sub("sp")
LICL = "Li" + CL
X = i("x")
def DH(s, sp=""): return DEL + i("H") + STD + sub(s) + sp

ASSETS = []
def _path(qn, slot): return "%s_Q%d_ans-%s_%d.png" % (PFX, qn, slot, YEAR)
def IMG(qn, slot):
    ASSETS.append((qn, slot))
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % _path(qn, slot)

W = {}
# ------------------------------------------------------------------ Q1
W[1] = [
 PART("(a)(i)",
      TBL(("electrode reaction", EO + " / V"),
          ("F" + sub(2) + " + 2e" + sup(M) + " " + EQM + " 2F" + sup(M), "+2.87"),
          (CL2 + " + 2e" + sup(M) + " " + EQM + " 2" + CLM, "+1.36"),
          ("Br" + sub(2) + " + 2e" + sup(M) + " " + EQM + " 2Br" + sup(M), "+1.07"),
          ("I" + sub(2) + " + 2e" + sup(M) + " " + EQM + " 2I" + sup(M), "+0.54")),
      N("any 3, equation not required"),
      P(A("Down Group 17, reactivity of the halogens " + u("decreases") + ".")),
      P(A("Down the group, " + u(EO + " value becomes less positive") + " and the halogens are " + u("less readily reduced") + "."))),
 PART("(a)(ii)",
      P(A("To a test tube containing 1 cm" + sup(3) + " of " + u("Br" + sup(M) + "(aq)") + ", add 1 cm" + sup(3) + " of " + u(CL2 + "(aq)") + ".")),
      N("sufficient, but can also do the reaction between " + CLM + " and Br" + sub(2)),
      P(A("The " + u("colourless") + " solution will " + u("turn orange") + " as the more reactive " + CL2 + " displaces Br" + sup(M) +
          " to produce Br" + sub(2) + "."))),
 PART("(b)(i)",
      P(A("Let " + i("y") + " be the initial [" + PCL5 + "(g)].")),
      TBL(("[ ] / " + MDM, PCL3 + "(g)", "+", CL2 + "(g)", EQM, PCL5 + "(g)"),
          ("initial", "0", "", "0", "", i("y")),
          ("change", "+" + X, "", "+" + X, "", M + X),
          ("equilibrium", X + "<br>= 0.10", "", X + "<br>= 0.10", "", i("y") + M + X + "<br>= " + i("y") + M + "0.10")),
      N("ICE table with correct algebraic formulas"),
      P(A(X + " = 0.20 / 2 = 0.10 " + MDM)),
      P(A(i("K") + sub("c") + " = " + frac("[" + PCL5 + "(g)]", "[" + PCL3 + "(g)][" + CL2 + "(g)]"))),
      P(A("26.0 = " + frac(i("y") + " " + M + " 0.1", "0.1" + sup(2)))),
      P(A(i("y") + " = 0.36 " + MDM)),
      P(A("initial mass of " + PCL5 + "(g) = (0.36 × 2) × [31.0 + 5(35.5)] = 150 g (3 s.f.)"))),
 PART("(b)(ii)",
      P(A(u("Na(s) reacts with " + CL2 + "(g)") + " produced, " + u("decreasing [" + CL2 + "(g)]") + ".")),
      P(A("By Le Chatelier’s Principle, " + u("position of equilibrium shifts to the left") + " to " + u("increase [" + CL2 + "(g)]") + ".")),
      P(A(u("No change to " + i("K") + sub("c")) + " as " + u("temperature remains constant") + "."))),
 PART("(b)(iii)",
      P(A("[PC" + L + sub(4) + "]" + sup("+") + PCL6))),
 PART("(b)(iv)",
      P(A(PCL5 + " is a " + u("Lewis acid") + " as the " + u("P atom accepts a lone pair from " + CLM) + ".")),
      P(A(PCL5 + " + " + CLM + " → " + PCL6))),
 PART("(b)(v)",
      P(A("The " + u("size / atomic radius of I is larger than " + CL) + ", leading to very " +
          u("large and unfavourable steric hindrance around the P atom") + "."))),
 PART("(c)(i)",
      P(A(i("n") + sub("Fe2+") + " = 0.0010 × " + frac("15.00", "1000") + " = " + T("1.5", -5) + " mol")),
      P(A(i("n") + sub("Cl2") + " = " + frac(T("1.5", -5), "2") + " = " + T("7.5", -6) + " mol"))),
 PART("(c)(ii)",
      P(A(i("n") + sub("Fe2+") + " = 0.0010 × " + frac("5.00", "1000") + " = " + T("5.0", -6) + " mol")),
      P(A(i("n") + sub("NH2Cl") + " = " + frac(T("5.0", -6), "2") + " = " + T("2.5", -6) + " mol"))),
 PART("(c)(iii)",
      P(A("total " + i("n") + sub("Cl") + " = 2(" + T("7.5", -6) + ") + (" + T("2.5", -6) + ") = " + T("1.75", -5) + " mol")),
      P(A("[" + CL + "] = " + frac("(" + T("1.75", -5) + ") × 35.5", "25/1000") + " = 0.0249 g dm" + sup(M + "3") + " (3 s.f.)"))),
]
# ------------------------------------------------------------------ Q2
W[2] = [
 PART("(a)",
      TBL((b("observation"), b("deduction (type of reaction and functional group)")),
          (b("A") + " has MF C" + sub(5) + "H" + sub(8) + "O" + sub(2) + ".",
           "DoU / DBE = 5 " + M + " " + frac("8", "2") + " + 1 = 2<br>" + b("A") + " contains 2 double bonds or rings."),
          (b("A") + " is neutral.", b("A") + " does not contain –COOH / carboxylic acid."),
          ("Orange precipitate for 2,4-dinitrophenylhydrazine but no precipitate for Fehling’s reagent.",
           "Condensation.<br>" + b("A") + " contains ketone.<br>" + b("A") + " does not contain aldehyde."),
          (b("A") + " reacts with acidified KMnO" + sub(4) + " to produce " + CO2 + " gas and a single organic product.",
           "Vigorous oxidation / oxidative cleavage.<br>" + b("A") + " contains terminal C=C / produces ethanedioic acid."),
          (b("A") + " turns orange acidified K" + sub(2) + "Cr" + sub(2) + "O" + sub(7) + " green.",
           "Oxidation.<br>" + b("A") + " contains a 1° alcohol / 2° alcohol."),
          ("Addition of Na" + sub(2) + "CO" + sub(3) + "(s) causes effervescence of a gas that forms a white precipitate in aqueous Ca(OH)" + sub(2) + ".",
           "Acid-carbonate reaction.<br>Both organic products contain –COOH / carboxylic acid, " + b("A") + " contains a 1° alcohol (cannot be 2° alcohol)."),
          (b("A") + " reacts with " + PCL5 + " to form C" + sub(5) + "H" + sub(7) + "O" + CL + ".",
           "Nucleophilic substitution.<br>" + b("B") + " contains a 1° alkyl halide (accept 2° if previous part not deduced)."),
          ("Addition of HCN with trace NaOH(aq) to " + b("B") + " forms " + b("C") + ".",
           "Nucleophilic addition.<br>" + b("C") + " contains hydroxynitrile / cyanohydrin.")),
      N("12 ticks for 3 marks, 8 ticks for 2 marks, 4 ticks for 1 mark (one tick per point in the table)"),
      IMG(2, "a"), OR, IMG(2, "a2"), OR, IMG(2, "a3"),
      N("3 marks for the structures")),
 PART("(b)",
      P(A("R&amp;C: dilute NaOH, heat")),
      P(A("Observations: Pungent gas that turns damp red litmus blue is evolved for 1° amide, but not for 2° amide."))),
 PART("(c)", IMG(2, "c"),
      P(A("Strength of acid is determined by " + u("stability of conjugate base") + ".")),
      P(A("Ethoxide is the " + u("least stable") + " as it has an " +
          u("electron-donating alkyl group which intensifies the negative charge on the O atom") + ".")),
      P(A("The " + u("lone pairs on the O atoms") + " of ethanoate and phenoxide are both able to " + u("delocalise into the C=O") + " and " +
          u("π electron cloud of benzene ring") + " respectively, due to " + u("p orbital overlap") + ". This " +
          u("disperses the negative charge on the O atom, stabilising them") + ". Ethanoate is the " + u("most stable") + " as this " +
          u("delocalisation is across 2 highly electronegative O atoms") + ", compared to the " + u("less electronegative C atoms") +
          " for phenoxide."))),
 PART("(d)(i)", IMG(2, "di"),
      N("4 parallel p orbitals")),
 PART("(d)(ii)",
      P(A("The preferred intermediate is " + u("more stable") + " as it has " +
          u("two electron-donating alkyl groups (as opposed to one for the other intermediate)") + ",")),
      P(A("and its " + u("positive charge on C is dispersed") + " due to " + u("delocalisation from p-orbital overlap") +
          " with the adjacent C=C (" + u("which is not possible in the other intermediate") + ")."))),
 PART("(d)(iii)", IMG(2, "diii"),
      N("curly arrow and intermediate")),
 PART("(d)(iv)", IMG(2, "div")),
 PART("(d)(v)", IMG(2, "dv")),
 PART("(e)(i)", IMG(2, "ei")),
 PART("(e)(ii)",
      P(A("Pentanal is soluble in water as it is also able to form " + u("energetically favourable hydrogen bonds with water") +
          ". Energy released from this is sufficient to overcome hydrogen bonds between water molecules.")),
      P(A("However, pentanal is " + u("only slightly / not very soluble") + " due to its " + u("long(er) non-polar alkyl chain") +
          ", making its " + u("instantaneous dipole-induced dipole interactions with water significant") +
          " as compared to its hydrogen bonding."))),
 PART("(e)(iii)",
      P(A(u("Lower") + ".")),
      P(A(u("Less energy") + " is required to overcome the " +
          u("weaker permanent dipole-permanent dipole interactions between ethanal molecules") + " compared to the " +
          u("stronger hydrogen bonding between water molecules") + "."))),
]
# ------------------------------------------------------------------ Q3
W[3] = [
 PART("(a)(i)", P(A("0"))),
 PART("(a)(ii)", IMG(3, "aii")),
 PART("(a)(iii)",
      P(A(b("I") + ": reduction")),
      P(A(b("II") + ": ligand exchange")),
      P(A(b("III") + ": acid-base / neutralisation")),
      P(A(b("IV") + ": condensation"))),
 PART("(b)(i)", P(A("Kinetic / Wind → Electric → Chemical"))),
 PART("(b)(ii)", P(A(CO2 + "(g) + " + H2O + "(g or " + L + ") " + EQM + " H" + sub(2) + "CO" + sub(3) + "(aq)"))),
 PART("(b)(iii)",
      P(A("Amine")),
      P(A("Functional group should be basic to react with H" + sub(2) + "CO" + sub(3) + ".")),
      P(A("R" + sub(3) + "N + H" + sub(2) + "CO" + sub(3) + " → R" + sub(3) + "NH" + sup("+") + "HCO" + sub(3) + sup(M) +
          " (resultant ionic product holds the “" + CO2 + "” in membrane)"))),
 PART("(b)(iv)",
      P(A(CO2 + " is a " + u("greenhouse gas") + " which " + u("traps heat on earth / prevents heat from escaping earth") + ".")),
      P(A("This then leads to " + u("global warming / a rise in temperatures worldwide") + ", which results in harmful effects such as " +
          u("melting of ice caps and rising sea levels") + " (which floods low-lying coastal regions) / " +
          u("killing of biodiversity which are unable to adapt to the higher temperatures") + "."))),
 PART("(c)(i)",
      P(A(b("At nickel anode (positive terminal):"))),
      P(A("Only anions (cations do not migrate to positive anode), " + H2O + ", and the electrode are considered.")),
      N("Species must appear on RHS of " + i("Data Booklet") + " for [O]"),
      TBL((b("electrode reaction"), b(EO + " / V"), b("remarks")),
          ("S" + sub(2) + "O" + sub(8) + sup("2" + M) + " / " + SO4, "+2.01", ""),
          ("O" + sub(2) + ", H" + sup("+") + " / " + H2O, "+1.23", ""),
          ("Ni" + sup("2+") + " / Ni", M + "0.25", "most negative, preferentially oxidised")),
      N("1 mark for citing the correct 3 reactions and " + EO + " values (penalty for extra contradictions)"),
      P(A(b("At copper cathode (negative terminal):"))),
      P(A("Only cations (anions do not migrate to negative cathode) and " + H2O + " are considered (metal electrode cannot undergo reduction).")),
      N("Species must appear on LHS of " + i("Data Booklet") + " for [R]"),
      TBL((b("electrode reaction"), b(EO + " / V"), b("remarks")),
          ("H" + sup("+") + " / H" + sub(2), "0.00", "most positive, preferentially reduced"),
          (H2O + " / H" + sub(2) + ", OH" + sup(M), M + "0.83", "")),
      N("1 mark for citing the correct 2 reactions and " + EO + " values (penalty for extra contradictions)")),
 PART("(c)(ii)",
      P(A(i("Q") + " = " + i("It") + " = " + i("n") + sub("e" + M) + i("F"))),
      P(A(i("n") + sub("e" + M) + " = " + frac("(2 × 24 × 60 × 60)", "96500") + " = 1.790 mol")),
      P(A(i("n") + sub("H2") + " = ½ × 1.79 = 0.895 mol (3 s.f.)"))),
 PART("(c)(iii)",
      P(A("The nickel nail reacts directly with H" + sup("+") + " in the electrolyte (" + EO + sub("cell") + " = +0.25 V &gt; 0) "
          "[note that this actually produces H" + sub(2) + " too].")),
      OR,
      P(A("The Ni" + sup("2+") + " produced at the anode could have formed an insoluble precipitate of NiSO" + sub(4) +
          ", coating the nickel anode and stopping the electrolysis reaction.")),
      N(i("(not actually true as NiSO" + sub(4) + " is very soluble, but students are not expected to know this)")),
      N("Do not accept H" + sub(2) + "SO" + sub(4) + " being too dilute / insufficient H" + sup("+") + " as " + H2O +
        " will then be reduced with the same e" + sup(M) + " to H" + sub(2) + " mole ratio."),
      N("Do not accept battery run flat / unsteady current as the average current was given for the one day elapsed.")),
]
# ------------------------------------------------------------------ Q4
W[4] = [
 PART("(a)",
      P(A("Step 1: (radical) addition")),
      N("do not accept “termination” as not FRS mech"),
      P(A("Step 2: condensation / nucleophilic (acyl) substitution")),
      P(A("Step 3: elimination"))),
 PART("(b)(i)", IMG(4, "bi"),
      P(A("/ 2,4-dinitrophenylhydrazine, heat"))),
 PART("(b)(ii)", IMG(4, "bii"),
      P(A("/ ethanoyl chloride, A" + L + "C" + L + sub(3) + " / FeC" + L + sub(3) + " catalyst, r.t."))),
 PART("(c)(i)",
      P(A(u("Cations") + " or " + u("electron deficient molecules") + " that can form a new covalent bond by " +
          u("accepting an electron pair") + "."))),
 PART("(c)(ii)",
      P(A("Step 1:")), IMG(4, "cii"),
      N("1 mark for lp + curly arrows + partial charges (TS not required)"),
      N("1 mark for the intermediate"),
      P(A("Step 2:")), IMG(4, "cii2"),
      N("1 mark for lp + curly arrows")),
 PART("(c)(iii)", IMG(4, "ciii")),
 PART("(d)(i)",
      P(A("Initial [H" + sup("+") + "] = √((0.100)(10" + sup(M + "3.75") + ")) = 0.004216 " + MDM)),
      P(A("Initial pH = " + M + "lg(0.004216) = 2.38 (3 s.f.)"))),
 PART("(d)(ii)", P(A("HA and A" + sup(M)))),
 PART("(d)(iii)",
      P(A("HA + OH" + sup(M) + " → A" + sup(M) + " + " + H2O)),
      P(A("A" + sup(M) + " + H" + sup("+") + " → HA")),
      P(A("Since " + u("small quantities of acid or base added are reacted away") + ", the solution is able to " +
          u("resist pH changes") + ", leading to the " + u("relatively flat curve / smaller gradient") + " at point " + b("H") + "."))),
 PART("(d)(iv)",
      P(A("At EP, major species present is A" + sup(M) + ".")),
      P(A(i("n") + sub("A" + M) + " = " + i("n") + sub("HA") + " = 0.100 × " + frac("25", "1000") + " = 0.0025 mol")),
      P(A("[A" + sup(M) + "] at EP = " + frac("0.0025", "(25 + 15)/1000") + " = 0.0625 " + MDM)),
      TBL(("concentration / " + MDM, "A" + sup(M), "+", H2O, EQM, "HA", "+", "OH" + sup(M)),
          ("initial", "0.0625", "", "–", "", "0", "", "0"),
          ("change", M + X, "", "–", "", "+" + X, "", "+" + X),
          ("equilibrium", "0.0625 " + M + " " + X + "<br>≈ 0.0625", "", "–", "", X, "", X)),
      P(A(i("K") + sub("b") + " = " + frac("[HA][OH" + sup(M) + "]", "[A" + sup(M) + "]"))),
      P(A(frac("1 × 10" + sup(M + "14"), "10" + sup(M + "3.75")) + " = " + frac(X + sup(2), "0.0625"))),
      P(A(X + " = " + T("1.874", -6) + " " + MDM + " = [OH" + sup(M) + "]")),
      P(A("pH = 14 + lg(" + T("1.874", -6) + ") = 8.27 (3 s.f.)"))),
 PART("(e)(i)",
      P(A("For precipitate to begin to form, " + i("Q") + "(" + PBSO4 + ") = " + KSP + "(" + PBSO4 + ")")),
      N("1 mark for understanding of " + i("Q") + " &gt; " + KSP + " for precipitation"),
      P(A("[Pb" + sup("2+") + "][" + SO4 + "] = " + T("6.30", -7))),
      P(A("(0.10)[" + SO4 + "] = " + T("6.30", -7))),
      P(A("[" + SO4 + "] = " + T("6.30", -6) + " " + MDM))),
 PART("(e)(ii)",
      P(A("[" + SO4 + "] = " + T("6.30", -6) + " " + MDM)),
      P(A("Some " + SRSO4 + " would have already precipitated before " + PBSO4 + " due to its lower solubility, so [" + SR +
          "] would have changed.")),
      P(A("For saturated " + SRSO4 + " solution, " + i("Q") + "(" + SRSO4 + ") = " + KSP + "(" + SRSO4 + ")")),
      P(A("[" + SR + "]" + sub("remaining") + "[" + SO4 + "] = " + T("3.20", -7))),
      P(A("[" + SR + "]" + sub("remaining") + "(" + T("6.30", -6) + ") = " + T("3.20", -7))),
      P(A("[" + SR + "]" + sub("remaining") + " = 0.05079 " + MDM))),
 PART("(e)(iii)",
      P(A("[" + SR + "]" + sub("ppt") + " = 0.20 " + M + " 0.05079 = 0.1492 " + MDM)),
      P(A(i("n") + sub("Sr2+ ppt") + " = 0.1492 mol")),
      P(A(i("m") + sub("SrSO4 ppt") + " = 0.1492 × 183.7 = 27.4 g (3 s.f.)"))),
]
# ------------------------------------------------------------------ Q5
W[5] = [
 PART("(a)(i)", P(A(b("a") + " = 1, " + b("b") + " = 0"))),
 PART("(a)(ii)",
      P(A("The " + u("rate-determining slow step") + " contains " + u("1 molecule of the tertiary alkyl bromide") + " and " +
          u("no molecules of water") + "."))),
 PART("(a)(iii)", IMG(5, "aiii"),
      N("ecf from (i)")),
 PART("(b)(i)",
      P(A("The " + u("energy required") + " to " + u("remove") + " " + u("1 mol of electrons") + " from " +
          u("1 mol of singly-charged gaseous cations") + " to form " + u("1 mol of doubly-charged gaseous cations") + "."))),
 PART("(b)(ii)",
      P(A(b("L") + " is A" + L + ".")),
      P(A("A" + L + sup("+") + "(g) → A" + L + sup("2+") + "(g) + e" + sup(M))),
      N("no double penalty from (i) for state symbols")),
 PART("(b)(iii)",
      P(A(b("J") + sup("+") + ": 1s" + sup(2) + " 2s" + sup(2) + " 2p" + sup(6))),
      P(A(b("K") + sup("+") + ": 1s" + sup(2) + " 2s" + sup(2) + " 2p" + sup(6) + " 3s" + sup(1))),
      N("no ecf from (ii)"),
      P(A("The valence (3s" + sup(1) + ") electron of " + b("K") + sup("+") + " experiences a " + u("stronger shielding effect") +
          " due to it having an " + u("additional filled inner shell of electrons") + ". " +
          u("Attraction between the nucleus and the valence electron is lower") + " and less energy is required to remove the electron."))),
 PART("(c)(i)",
      P(A("The " + u("enthalpy change for a reaction") + " " + u("depends only on the initial and final states of the system") +
          ", and is " + u("independent of the reaction pathway taken") + "."))),
 PART("(c)(ii)",
      P(A("There must be " + u("sufficient water molecules") + " to " +
          u("fully form ion-dipole interactions with all the 1 mol of gaseous ions") +
          " such that there are no longer any interactions between the ions themselves."))),
 PART("(c)(iii)",
      P(A("It is " + u("difficult/dangerous/expensive") + " to " + u("handle/produce free gaseous ions") + ".")),
      OR,
      P(A("A " + u("complex calorimeter") + " will be required to perform the experiment."))),
 PART("(c)(iv)",
      P(A(i("Q") + " = " + i("mc") + DEL + i("T") + " = (20.0)(4.18)(308 " + M + " 298) = 836 J")),
      P(A(DH("sol", "(" + LICL + ")") + " = " + M + frac(i("Q"), i("n") + sub("LiCl")) + " = " + M +
          frac("836/1000", "1.00 / (6.9 + 35.5)") + " = " + M + "35.4 " + KJ + " (3 s.f.)"))),
 PART("(c)(v)", IMG(5, "cv"),
      N("1 mark for species + closed cycle; 1 mark for values + arrow direction"),
      P(A(DH("hyd", "(Li" + sup("+") + ")") + " + " + DH("hyd", "(" + CLM + ")") + " = " + M + "830 + (" + M + "35.4) = " + M +
          "865 " + KJ + " (3 s.f.)"))),
 PART("(d)(i)",
      P(A("M + 2" + H2O + " → M(OH)" + sub(2) + " + H" + sub(2))),
      N("equation not required, mark for demonstrating understanding that M" + sup("2+") + " is product"),
      P(A("Down Group 2, both nuclear charge and shielding increase, so effective nuclear charge does not change significantly. Number "
          "of filled principal quantum shells increases and " + u("valence electrons are further") + " from the nucleus, leading to " +
          u("weaker attraction") + " between the nucleus and electrons. " + u("Less energy is required to remove the valence electrons") +
          " to form Ca" + sup("2+") + " than Mg" + sup("2+") + ", thus Ca is more reactive."))),
 PART("(d)(ii)",
      P(A("3MgSO" + sub(4) + " → 3MgO + O" + sub(2) + " + 2SO" + sub(2) + " + SO" + sub(3)))),
 PART("(d)(iii)",
      P(A(u("CaSO" + sub(4)) + " has the higher thermal decomposition temperature.")),
      P(A("Ca" + sup("2+") + " has a " + u("larger ionic radius") + " than Mg" + sup("2+") + " and thus a " + u("lower charge density") +
          ", " + u("polarising the " + SO4 + " electron cloud less") + ". The " + u("S–O bond is weakened to a smaller extent") +
          " and requires " + u("more energy") + " to break."))),
]

out = {}
for qn in sorted(W):
    h = '<div class="worked-solution">' + "\n".join(W[qn]) + "</div>"
    assert not re.search(r"\[\d+\]", re.sub(r"<[^>]+>", "", h)), (qn, re.findall(r".{20}\[\d.{10}", h))
    assert " x " not in re.sub(r"<[^>]+>", "", h), qn
    out[str(qn)] = h

qs = {r["question_number"]: r for r in json.loads((QDIR / "questions.json").read_text())}
for qn in sorted(W):
    want = []
    for blk in qs[qn]["content_html"].split('<div class="qpart">')[1:]:
        m = re.match(r'<span class="pl">([^<]*)</span>', blk)
        body = blk[:blk.index('</div>\n') if '</div>\n' in blk else len(blk)]
        if 'class="mk"' in body: want.append(m.group(1))
    have = re.findall(r'<span class="lab">([^<]*)</span>', out[str(qn)])
    assert want == have, (qn, want, have)

assets, seen = [], {}
for qn, slot in ASSETS:
    seen[qn] = seen.get(qn, 0) + 1
    assets.append({"question": qn, "slot": "ans-" + slot, "path": _path(qn, slot), "offset": seen[qn]})
(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(assets, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "worked solutions,", sum(h.count('class="lab"') for h in out.values()), "parts,", len(assets), "answer assets")
for a in assets: print("  Q%d %-8s offset %d  %s" % (a["question"], a["slot"], a["offset"], a["path"]))
