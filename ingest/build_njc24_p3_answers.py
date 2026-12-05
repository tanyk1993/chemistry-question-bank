"""Hand transcription of the NJC 2024 H2 Prelim Paper 3 (9729/03) worked solutions ("NJC_2024_H2_Chemistry_Prelim_P3_Ans": the
question paper with the answers typed into boxes; blue = answer, the school's bold and underline kept as <b> / <u>, red = [n] / ½
ticks and marking notes) -> worked_solutions.json + answer_assets.json (feeds gen_answers_migration.py --type structured).
The 15 drawn answers are cut by crop_njc24_p3_answers.py.

Run from the repo root:
    python3 -I ingest/build_njc24_p3_answers.py <outdir> <questions_dir>
(<questions_dir> = the folder holding questions.json from build_njc24_p3.py; the labels must be exactly the marked question parts.)

Conventions as build_njc24_p2_answers.py (claude/style-guide.md SS6): div.worked-solution > div.part > (span.lab + div.body); answers in
span.ans; figures are img.ws-fig[data-asset] (NJC_H2_P3_Q<n>_ans-<slot>_2024.png); tables are table.cmp; the school's marking notes are
p.mark-note with "[n]" rewritten as "n mark(s)"; bare [n] / [0.5] / ½ ticks are dropped. The deduction tables of 4(c) and 5(b) are
typed as table.cmp (red cells typed as answer text).

LABELS: the school's Q5 answers print "5(a)(i)-(iv)" for the titration part; they are 5(c)(i)-(v) here (the 5(c)(iv) curve prints as
"5(a)(iii)", 5(c)(v) as "5(a)(iv)").
SCHOOL ERRORS CORRECTED (user ruled 2026-12-04, "yes pls make the relevant changes"):
  2(d)(i) the school used -283 for the enthalpy of formation of ethanol (Table 2.1: -287) and the wrong sign for -T dS:
          dH = (-484 - 287) - (-479 - 286) = -6 kJ/mol (school -2); dG = -6 - (298)(-0.007) = -3.91 kJ/mol (school -4.09);
  2(e)(ii) uses -3.91 x 10^3: dG = -8680 J/mol (school -8860); the Q expression (school: "Expression for Q [1]" only) is typed;
  5(c)(iii) "Conjugate base of CH3(CH2)2NH2 undergoes hydrolysis" -> "The conjugate acid, CH3(CH2)2NH3+, ...".
SPELLING / GRAMMAR (standing ruling): 1(d)(i) "to from" -> "to form", "condition" -> "conditions"; 1(b)(iii) "each missing details"
  -> "each missing detail"; 2(b)(ii) "-COCl" with italic l; 3(b)(i) "ppt" -> "precipitate"; 3(d)(iii) "it correspond" ->
  "corresponds"; 4(c) table row "H, C3H6O + 2,4 DNPH" -> "G, C3H6O + 2,4-DNPH -> orange precipitate H"; 3(d)(iv) "Since no change to temperature no addition of catalyst" -> "Since there is no change in temperature and no
  catalyst is added"; 4(a)(i) "negatives charge" -> "negative charge", "there are one additional ... that disperse" -> "there is one
  additional ... that disperses", "the conjugate more stable" -> "the conjugate base more stable"; 4(a)(iii) "a conjugate base" ->
  "the conjugate base", "undergo hydrolysis" -> "undergoes"; 5(b) "Two of the 2/4/6 position" -> "positions"; 5(c)(v) "Propylamine
  have" / "trimethylamine have" -> "has"; x -> ×, E-o / G-o -> standard-state sign.
Checked: 1(b)(v) +0.67 V; 3(a)(ii) 1.05 g, 0.009731 mol, 188 s; 3(a)(iv) -2914 kJ/mol; 3(b)(i) 1.8e-6, 1.05e-4; 3(d)(ii) 0.0231;
  4(a)(ii) 1.48e-4, 3.85e-3, 2.41; 5(c)(i) 3.32; 5(c)(ii) 9.80e-3, 11.99; 4(c) D-H and 5(b) W-Z formulae.
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "NJC_H2_P3", 2024
M = "−"
def sub(s): return "<sub>%s</sub>" % s
def sup(s): return "<sup>%s</sup>" % s
def i(s): return "<i>%s</i>" % s
def b(s): return "<b>%s</b>" % s
def u(s): return "<u>%s</u>" % s
L = '<i class="el">l</i>'
CL = "C" + L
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
STD = sup('<span class="pl-sym">⦵</span>')
EO = lambda s: i("E") + STD + s
OR = P(A("OR"))
H2O = "H" + sub(2) + "O"
NO3 = "NO" + sub(3) + sup(M)
NO2 = "NO" + sub(2) + sup(M)
BECL2 = "Be" + CL + sub(2)
ALCL3 = "A" + L + CL + sub(3)
SO42 = "SO" + sub(4) + sup("2" + M)
CU2 = "Cu" + sup("2+"); CU1 = "Cu" + sup("+")
EM = "e" + sup(M)
MDM = "mol dm" + sup(M + "3")
def T(m, e): return "%s × 10%s" % (m, sup(str(e).replace("-", M)))
def pp(s): return i("p") + sub(s)          # partial pressure symbol

ASSETS = []
def _path(qn, slot): return "%s_Q%d_ans-%s_%d.png" % (PFX, qn, slot, YEAR)
def IMG(qn, slot):
    ASSETS.append((qn, slot))
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % _path(qn, slot)

VO2P = "VO" + sub(2) + sup("+"); VO2 = "VO" + sup("2+"); V3 = "V" + sup("3+"); V2 = "V" + sup("2+")
VO3 = "VO" + sub(3) + sup(M)
HP = "H" + sup("+")
EQ = " ⇌ "
GO = "Δ" + i("G") + STD
N2O5 = "N" + sub(2) + "O" + sub(5)
def SQRT(x): return '<span class="sqrt"><span class="rad">%s</span></span>' % x
def lab_t(h): return h

W = {}
# ------------------------------------------------------------------ Q1
W[1] = [
 PART("(a)(i)", IMG(1, "ai"),
      P(A("Note: similar to the reaction of phenol with Br" + sub(2) + "(aq). Electrophilic substitution at the 2,4,6 positions with "
          "respect to the phenol group."))),
 PART("(a)(ii)",
      P(A("Reaction " + b("I") + ": K" + sub(2) + "Cr" + sub(2) + "O" + sub(7) + ", H" + sub(2) + "SO" + sub(4) + "(aq), heat with "
          "distillation")),
      P(A("Reaction " + b("II") + ": HCN, trace amount of NaCN, cold")),
      IMG(1, "aii"),
      P(A("Note: for the reaction of " + b("C") + " to give " + b("D") + ", NaOH causes alkaline hydrolysis of −CN and neutralisation "
          "of the acidic phenol −OH. The alcohol group is neutral and remains unchanged.")),
      P(A("For the reaction of " + b("A") + " to give " + b("E") + ", the alcohol −OH undergoes substitution by −" + CL + "; the phenol "
          "−OH does not undergo substitution due to the partial double bond character of C−O."))),
 PART("(a)(iii)", IMG(1, "aiii")),
 PART("(b)(i)",
      P(A("Vanadium can exhibit a variety of oxidation states due to the " + u("close similarity in energy of the 3d and 4s electrons") +
          ". Both 3d and 4s electrons can be removed to form stable ions of different oxidation states."))),
 PART("(b)(ii)", P(A("1s" + sup(2) + " 2s" + sup(2) + " 2p" + sup(6) + " 3s" + sup(2) + " 3p" + sup(6) + " 3d" + sup(2)))),
 PART("(b)(iii)", IMG(1, "biii"),
      P(A("Note: for the " + VO2 + "/" + V3 + " half-cell, " + HP + " is required in the electrolyte.")),
      P(A(VO2 + " + 2" + HP + " + " + EM + EQ + V3 + " + " + H2O)),
      N("Minus ½ mark for each missing detail")),
 PART("(b)(iv)", P(A(VO3 + " + 6" + HP + " + 2" + EM + " → " + V3 + " + 3" + H2O))),
 PART("(b)(v)",
      P(A(GO + " = −" + i("nFE") + STD + ", where " + i("n") + " = 2 for this equation.")),
      P(A(EO("") + " = (−129 × 10" + sup(3) + ") / (−2 × 96500) = +0.67 V")),
      P(A("Note: " + GO + " has to be in J mol" + sup(M + "1") + "."))),
 PART("(c)(i)",
      P(A(VO2P + "(aq) + 2" + HP + "(aq) + " + EM + EQ + VO2 + "(aq) + " + H2O + "(" + L + ")&emsp;" + EO("") + " = +1.00 V")),
      P(A(V3 + "(aq) + " + EM + EQ + V2 + "(aq)&emsp;" + EO("") + " = −0.26 V")),
      P(A("When the cell is discharging, it is an electrochemical cell. Since " + EO("(" + VO2P + "/" + VO2 + ")") + " is more positive "
          "than " + EO("(" + V3 + "/" + V2 + ")") + ", " + VO2P + " will undergo reduction.")),
      P(A("Therefore, electrode " + b("A") + " is the cathode and is positive."))),
 PART("(c)(ii)",
      P(A(VO2 + " + " + H2O + " + " + V3 + " → " + VO2P + " + " + V2 + " + 2" + HP)),
      P(A("Note: during charging, the reverse reaction occurs, i.e. " + VO2 + " is oxidised to " + VO2P + " and " + V3 +
          " is reduced to " + V2 + "."))),
 PART("(d)(i)",
      P(A("Under the " + u("high temperature") + " conditions of the internal combustion engine, atmospheric nitrogen reacts with "
          "oxygen to form oxides of nitrogen.")),
      P(A("N" + sub(2) + "(g) + O" + sub(2) + "(g) → 2NO(g)&emsp;or&emsp;N" + sub(2) + "(g) + 2O" + sub(2) + "(g) → 2NO" + sub(2) +
          "(g)"))),
 PART("(d)(ii)",
      P(A("It leads to the formation of ozone at ground level.")),
      P(A("It leads to the formation of acid rain OR photochemical smog."))),
 PART("(d)(iii)",
      P(A("CO or hydrocarbons")),
      P(A("CO(g) + ½O" + sub(2) + "(g) → CO" + sub(2) + "(g)")),
      P(A("C" + sub(i("x")) + "H" + sub(i("y")) + "(g) + (" + i("x") + " + " + frac(i("y"), "4") + ")O" + sub(2) + "(g) → " + i("x") +
          "CO" + sub(2) + "(g) + " + frac(i("y"), "2") + H2O + "(" + L + ")")),
      N("1 mark for the gas; 1 mark for the equation")),
]

# ------------------------------------------------------------------ Q2
W[2] = [
 PART("(a)(i)", IMG(2, "ai"), N("1 mark each")),
 PART("(a)(ii)",
      P(A("Step 1: CH" + sub(3) + "X, anhydrous FeX" + sub(3) + " (X = " + CL + ", Br)")),
      P(A("Step 2: conc. H" + sub(2) + "SO" + sub(4) + ", conc. HNO" + sub(3) + ", 30 °C")),
      P(A("Step 3: KMnO" + sub(4) + ", H" + sub(2) + "SO" + sub(4) + "(aq), heat")),
      P(A("Step 4: anhydrous SO" + CL + sub(2) + ", P" + CL + sub(3) + " or P" + CL + sub(5))),
      N("½ mark for each step")),
 PART("(b)(i)",
      P(A("Step " + b("I") + ": H" + sub(2) + "NCH" + sub(2) + "CH" + sub(2) + "N(CH" + sub(2) + "CH" + sub(3) + ")" + sub(2))),
      P(A("Step " + b("II") + ": (1) Sn, conc. H" + CL + ", heat; (2) excess NaOH"))),
 PART("(b)(ii)",
      P(A("For Fig 2.3, the step I reagents (Sn, conc. H" + CL + ", heat, followed by excess NaOH) would also react with the −CO" + CL +
          " group via hydrolysis and a −COO" + sup(M) + " group is obtained. −COO" + sup(M) + " cannot react to give the amide group.")),
      OR,
      P(A("For Fig 2.3, step II would give another side product. The −NH" + sub(2) + " group on 4-aminobenzoyl chloride is nucleophilic "
          "and will also react with the −CO" + CL + " group of another 4-aminobenzoyl chloride molecule to form another amide instead."))),
 PART("(c)",
      P(A("N" + sub("b") + " &lt; N" + sub("a") + " &lt; N" + sub("c"))),
      P(A("The amide is neutral (the least basic), as the lone pair of electrons on " + b("N" + sub("b")) + " is delocalised significantly "
          "into the electronegative O atom in the C=O bond, making the lone pair on " + b("N" + sub("b")) + " not available to accept " +
          HP + ".")),
      P(A("Phenylamine is less basic than the tertiary amine as the lone pair of electrons on " + b("N" + sub("a")) + " is delocalised "
          "into the π electron cloud of the benzene ring, making the lone pair on " + b("N" + sub("a")) + " less available to accept " +
          HP + ".")),
      P(A("The tertiary amine is the most basic, as the electron-donating alkyl groups increase the electron density of the lone pair on " +
          b("N" + sub("c")) + ", making it more available to accept " + HP + " as compared to the amide and phenylamine.")),
      N("1 mark for the order; ½ mark for each explanation; ½ mark for “to accept H" + sup("+") + "” (Brønsted base definition)")),
 PART("(d)(i)",
      P(A("Δ" + i("H") + STD + " = (−484 − 287) − (−479 − 286) = −771 + 765 = −6 kJ mol" + sup(M + "1"))),
      P(A("Δ" + i("S") + STD + " = (160 + 161) − (258 + 70) = −7 J K" + sup(M + "1") + " mol" + sup(M + "1"))),
      P(A(GO + " = Δ" + i("H") + STD + " − " + i("T") + "Δ" + i("S") + STD + " = −6 − (298)(−0.007) = −3.91 kJ mol" + sup(M + "1"))),
      N("½ mark for Δ" + i("H") + STD + "; ½ mark for Δ" + i("S") + STD + "; 1 mark for " + GO)),
 PART("(d)(ii)",
      P(A("Δ" + i("H") + STD + " = (360 + 460) − (360 + 460) = 0 kJ mol" + sup(M + "1"))),
      P(A("Bond energy assumes the molecules in the hydrolysis are gaseous, but all 4 molecules in the equilibrium are liquid at standard "
          "conditions.")),
      N("1 mark for the value; 1 mark for the explanation")),
 PART("(e)(i)",
      P(A("At equilibrium, Δ" + i("G") + " = 0 and " + i("Q") + " = " + i("K") + ".")),
      P(A("0 = " + GO + " + " + i("RT") + " ln " + i("K"))),
      P(A(GO + " = −" + i("RT") + " ln " + i("K")))),
 PART("(e)(ii)",
      P(A(i("Q") + " = " + frac("[CH" + sub(3) + "COOH][CH" + sub(3) + "CH" + sub(2) + "OH]",
                                "[CH" + sub(3) + "COOCH" + sub(2) + "CH" + sub(3) + "][" + H2O + "]"))),
      P(A("Δ" + i("G") + " = " + GO + " + " + i("RT") + " ln " + i("Q"))),
      P(A("&emsp;= −3.91 × 10" + sup(3) + " + (8.31)(303) ln " + frac("2.20 × 3.10", "0.82 × 55.3") + " = −8680 J mol" + sup(M + "1"))),
      N("1 mark for the expression for " + i("Q") + "; 1 mark for Δ" + i("G"))),
 PART("(e)(iii)", P(A("Since Δ" + i("G") + " &lt; 0, the forward reaction is spontaneous."))),
 PART("(e)(iv)",
      P(A("The equilibrium constant is affected only by temperature and not by a catalyst. Hence, the addition of H" + sub(2) + "SO" +
          sub(4) + " will not affect the value of the equilibrium constant."))),
]

# ------------------------------------------------------------------ Q3
AGP = "Ag" + sup("+")
W[3] = [
 PART("(a)(i)",
      P(A(b("[Cathode]") + " Copper spoon: [R] " + AGP + " + " + EM + " → Ag")),
      P(A(b("[Anode]") + " Silver metal: [O] Ag → " + AGP + " + " + EM))),
 PART("(a)(ii)",
      P(A("Mass of silver required = 10.5 × 100 × 0.001 = 1.05 g")),
      P(A("Amount of silver required = 1.05 / 107.9 = 0.009731 mol")),
      P(A("Amount of electrons transferred = 0.009731 mol")),
      P(A(i("n") + sub("e") + " × " + i("F") + " = " + i("I") + " × " + i("t"))),
      P(A(i("t") + " = 0.009731 × 96500 / 5 = 188 s")),
      N("1 mark for the mass; ½ mark for the amount of silver; ½ mark for the time")),
 PART("(a)(iii)",
      P(A("A higher current will speed up the electroplating process, but the surface may be rough and the plating non-uniform."))),
 PART("(a)(iv)", IMG(3, "aiv"),
      P(A("By Hess’s Law,")),
      P(A("−31 = 2 × 285 + ½ × 496 + 2 × 731 + (−141 + 744) + L.E.")),
      P(A("L.E. = −2914 ≈ −2910 kJ mol" + sup(M + "1") + " (3 s.f.)")),
      N("2 marks for the energy cycle (balanced elements and charges, and coefficients of Δ" + i("H") + "): minus ½ mark for each "
        "mistake in the Δ" + i("H") + " processes"),
      N("1 mark for correct application of Hess’s Law"),
      N("1 mark for the correct final answer (no e.c.f.)")),
 PART("(b)(i)",
      P(A("A white precipitate is observed first, followed by a red precipitate.")),
      P(A("For Ag" + CL + ": 1.8 × 10" + sup(M + "10") + " = [" + AGP + "] × 1 × 10" + sup(M + "4") + ", [" + AGP + "] = 1.8 × 10" +
          sup(M + "6") + " " + MDM)),
      P(A("For Ag" + sub(2) + "CrO" + sub(4) + ": 1.1 × 10" + sup(M + "12") + " = [" + AGP + "]" + sup(2) + " × 1 × 10" + sup(M + "4") +
          ", [" + AGP + "]" + sup(2) + " = 1.1 × 10" + sup(M + "8") + ", [" + AGP + "] = 1.05 × 10" + sup(M + "4") + " " + MDM)),
      P(A("A higher concentration of " + AGP + " is required to precipitate Ag" + sub(2) + "CrO" + sub(4) + ".")),
      N("1 mark for the observations; ½ mark for each [" + AGP + "]")),
 PART("(b)(ii)",
      P(A(u("When dilute NH" + sub(3) + "(aq) is added") + " to Ag" + CL + " and AgI, the [Ag(NH" + sub(3) + ")" + sub(2) + "]" +
          sup("+") + " complex ion is formed in both cases and [" + AGP + "] decreases.")),
      P(A("But only the ionic product of Ag" + CL + " falls below its " + i("K") + sub("sp") + " value, causing the Ag" + CL +
          " precipitate to dissolve.")),
      P(A("The " + i("K") + sub("sp") + " value of AgI is very small, so its ionic product is still greater than its " + i("K") +
          sub("sp") + " and the AgI precipitate does not dissolve.")),
      N("1 mark for the complex and the decrease in [" + AGP + "]; ½ mark for each ionic product comparison")),
 PART("(c)",
      P(A("2HX → H" + sub(2) + " + X" + sub(2))),
      P(A("Down the group, the bond energy of H−X decreases. Less energy is required to decompose HX down the group, so thermal "
          "stability decreases.")),
      N("1 mark for the equation; 1 mark for the explanation")),
 PART("(d)(i)",
      P(A("The concentration of " + N2O5 + " decreases with a " + b(u("constant half-life of 30 min")) + ":")),
      P(A("0.480 to 0.240 takes 30 min; 0.381 to 0.190 takes 30 min.")),
      P(A("This shows that the reaction is first order with respect to " + N2O5 + "."))),
 PART("(d)(ii)",
      P(A(i("t") + sub("½") + " = 30 min")),
      P(A(i("t") + sub("½") + " = " + frac("ln 2", i("k")))),
      P(A(i("k") + " = " + frac("ln 2", "30") + " = 0.0231 min" + sup(M + "1"))),
      N("½ mark for the value; ½ mark for the units")),
 PART("(d)(iii)",
      P(A(b(u("Step 1 is")) + " the slow step.")),
      P(A("The reaction is " + b(u("first order with respect to " + N2O5)) + " as shown by the data above. There can " +
          b(u("only be one " + N2O5 + " as the only reactant in the slow step")) + ", and this corresponds to step 1.")),
      N("1 mark for step 1; 1 mark for the explanation")),
 PART("(d)(iv)",
      P(A(b(u("No change")) + ". The value of " + b(u(i("k") + " depends only on temperature and catalyst")) + ". Since there is no "
          "change in temperature and no catalyst is added, there will be no change to the value of " + i("k") + ".")),
      N("1 mark for no change; 1 mark for the reason")),
]

# ------------------------------------------------------------------ Q4
W[4] = [
 PART("(a)(i)",
      P(A("A lower p" + i("K") + sub("a") + " value shows greater acid strength.")),
      P(A("The conjugate bases of both acids are carboxylate ions.")),
      P(A("There is further dispersion of negative charge for HO" + sub(2) + "C−COO" + sup(M) + " via resonance, making the conjugate "
          "base more stable / there is one additional electronegative O atom that disperses the negative charge more than in HOCH" +
          sub(2) + "COO" + sup(M) + ", thus HO" + sub(2) + "C−COO" + sup(M) + " is more stable.")),
      P(A("Hence acid dissociation of the COOH is more favourable than dissociation of the alcohol −OH group.")),
      N("½ mark for each point")),
 PART("(a)(ii)",
      P(A(i("K") + sub("a") + " = 1.48 × 10" + sup(M + "4"))),
      P(A("1.48 × 10" + sup(M + "4") + " = " + frac("[H" + sup("+") + "]" + sup(2), "[acid]") + "&emsp;assume [H" + sup("+") +
          "] ≪ [acid]")),
      P(A("[H" + sup("+") + "] = 3.85 × 10" + sup(M + "3") + " " + MDM)),
      P(A("pH = 2.41"))),
 PART("(a)(iii)",
      P(A("Complete neutralisation takes place. At this point, only the salt, HOCH" + sub(2) + "COONa, is present.")),
      P(A("Being the conjugate base of a weak acid, it is a stronger base than water, and thus undergoes hydrolysis in water as shown:")),
      P(A("HOCH" + sub(2) + "COO" + sup(M) + " + " + H2O + EQ + "HOCH" + sub(2) + "COOH + OH" + sup(M))),
      N("½ mark for the salt; ½ mark for the conjugate base of a weak acid; 1 mark for the equation")),
 PART("(a)(iv)", IMG(4, "aiv"),
      N("Label the maximum buffer at the correct volume and pH; shape; initial pH = 2.41; pH = 7.6 at 25 cm" + sup(3) + "; pH = 12.5 at "
        "50 cm" + sup(3))),
 PART("(b)(i)", IMG(4, "bi"), IMG(4, "bi2")),
 PART("(b)(ii)", P(A("CH" + sub(3) + "NH" + sub(2)))),
 PART("(c)",
      TBL([b("Information"), b("Type of reaction, functional group")],
          [b("D") + ", C" + sub(15) + "H" + sub(20) + "O" + sub(3) + ". DOU = 6",
           "Benzene ring is likely to be present. The side chain has 2 double bonds; 1 is due to the ester functional group."],
          [b("D") + ", C" + sub(15) + "H" + sub(20) + "O" + sub(3) + " + H" + sub(2) + " → C" + sub(15) + "H" + sub(22) + "O" + sub(3) +
           "; NOT NaBH" + sub(4),
           "Reduction. " + b("D") + " must have one C=C, not a carbonyl C."],
          [b("D") + ", C" + sub(15) + "H" + sub(20) + "O" + sub(3) + " + acidified KMnO" + sub(4) + " → " + b("E") + ", C" + sub(8) + "H" +
           sub(6) + "O" + sub(5) + ", " + b("F") + ", C" + sub(4) + "H" + sub(10) + "O and " + b("G") + ", C" + sub(3) + "H" + sub(6) + "O",
           "Oxidation, C=C is cleaved. Hydrolysis of the ester. " + b("F") + " is a 3° alcohol, resistant to oxidation."],
          [b("E") + ", C" + sub(8) + "H" + sub(6) + "O" + sub(5) + " + 2SO" + CL + sub(2),
           "2 moles of COOH groups undergo nucleophilic acyl substitution to form CO" + CL + "."],
          [b("E") + ", C" + sub(8) + "H" + sub(6) + "O" + sub(5) + " + 1Br" + sub(2),
           "The 5th O is the phenol group. 2 of the 2,4,6 positions relative to the phenol group have substituents."],
          [b("G") + ", C" + sub(3) + "H" + sub(6) + "O + 2,4-DNPH → orange precipitate " + b("H"),
           "Condensation reaction. A ketone is present. It cannot be an aldehyde, as an aldehyde cannot be formed in the presence of the "
           "strong oxidising agent KMnO" + sub(4) + "."]),
      N("½ mark for each deduction"),
      IMG(4, "c"),
      N(b("D") + ": allow e.c.f."),
      IMG(4, "c2"),
      N(b("H") + ": allow e.c.f.")),
]

# ------------------------------------------------------------------ Q5
PRA = "CH" + sub(3) + "(CH" + sub(2) + ")" + sub(2) + "NH" + sub(2)
W[5] = [
 PART("(a)", P(A("P" + CL + sub(5) + " + 4" + H2O + " → H" + sub(3) + "PO" + sub(4) + " + 5H" + CL))),
 PART("(b)",
      TBL([b("Information"), b("Type of reaction, functional group")],
          [b("W") + ", C" + sub(12) + "H" + sub(12) + "O" + sub(3) + " + 2,4-DNPH → orange precipitate",
           "Condensation reaction. " + b("W") + " contains a carbonyl functional group."],
          [b("W") + " + Tollens’ → no reaction", b("W") + " is not an aldehyde; " + b("W") + " is a ketone."],
          [b("W") + " heated with H" + CL + "(aq) → " + b("X") + " + " + b("Y"), "Hydrolysis reaction. " + b("W") + " contains an ester."],
          [b("Y") + " + alkaline I" + sub(2), "Redox reaction. " + b("Y") + " contains a methyl carbonyl group (COCH" + sub(3) + ")."],
          [b("Y") + " + excess Br" + sub(2) + "(aq) → " + b("Z") + ", C" + sub(9) + "H" + sub(9) + "BrO" + sub(2),
           "Electrophilic substitution. " + b("Y") + " contains a phenol functional group. Two of the 2,4,6 positions of the phenol are "
           "occupied by other substituent groups. " + b("Y") + " is likely to contain 9 C as well."]),
      N("½ mark for the correct reaction and ½ mark for the correct functional group; max 2 marks for deductions"),
      IMG(5, "b")),
 PART("(c)(i)", P(A("p" + i("K") + sub("b") + " = −lg(4.8 × 10" + sup(M + "4") + ") = 3.32"))),
 PART("(c)(ii)",
      P(A("[OH" + sup(M) + "] = " + SQRT("4.8 × 10" + sup(M + "4") + " × 0.20") + " = 9.80 × 10" + sup(M + "3") + " " + MDM)),
      P(A("pOH = −lg(9.80 × 10" + sup(M + "3") + ") = 2.01")),
      P(A("pH = 14 − pOH = 14 − 2.01 = 11.99"))),
 PART("(c)(iii)",
      P(A("CH" + sub(3) + "(CH" + sub(2) + ")" + sub(2) + "NH" + sub(3) + sup("+") + " + " + H2O + EQ + PRA + " + H" + sub(3) + "O" +
          sup("+"))),
      P(A("The conjugate acid of " + PRA + ", CH" + sub(3) + "(CH" + sub(2) + ")" + sub(2) + "NH" + sub(3) + sup("+") + ", undergoes " +
          b(u("hydrolysis")) + " in water to form an acidic solution."))),
 PART("(c)(iv)",
      N("½ mark: the sketch shows the correct initial pH = 12"),
      N("½ mark: the sketch shows pH = 14 − 3.32 = 10.68 at 10 cm" + sup(3)),
      N("½ mark: the sketch shows the midpoint of the vertical section (equivalence point &lt; 7)"),
      N("½ mark: the sketch shows the final pH above 1"),
      IMG(5, "civ")),
 PART("(c)(v)",
      P(A("Both propylamine and trimethylamine have " + b(u("simple molecular structures")) + ". " + b(u("Propylamine has hydrogen "
          "bonding")) + " " + b(u("and instantaneous dipole-induced dipole (id-id) interactions between the molecules, while trimethylamine "
          "has permanent dipole-permanent dipole (pd-pd)")) + " " + b(u("and id-id interactions between the molecules.")) + " " +
          u("More energy") + " is needed to overcome the " + b(u("stronger")) + " " + b("hydrogen bonding in propylamine") + ", hence the "
          "boiling point of propylamine is higher.")),
      N("½ mark for each underlined point")),
 PART("(d)", IMG(5, "d")),
 PART("(e)",
      P(A("Nucleophilic substitution, S" + sub("N") + "2")),
      IMG(5, "e"),
      N("Name of mechanism; dipoles and lone pair electrons; correct use of curly arrows; show inversion; transition state (no net "
        "charge); loss of H" + sup("+") + " in the last step")),
]

out = {}
for qn in sorted(W):
    h = '<div class="worked-solution">' + "\n".join(W[qn]) + "</div>"
    txt = re.sub(r"<[^>]+>", "", h)
    assert not re.search(r"\[\d+\]|\[½\]", txt), (qn, re.findall(r".{20}\[\d.{10}", txt))
    assert "√" not in h and "%%" not in h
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
for a in assets: print("  Q%d %-10s offset %d  %s" % (a["question"], a["slot"], a["offset"], a["path"]))
