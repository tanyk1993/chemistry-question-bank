"""Hand transcription of the VJC 2026 H2 Prelim Paper 2 (9476/02) suggested answers -> worked_solutions.json +
answer_assets.json (feeds gen_answers_migration.py --type structured).

Source: the school's Word file / Word-exported PDF "Answers" (question paper with the mark scheme overlaid: answers in blue, marking
notes in red; underlining marks the keywords, bold is the whole overlay). Text is typed from the page images; the 15 answer figures are
snipped from the PDF by crop_vjc26_p2_answers.py. The question text is NOT touched here (build_vjc26_p2.py).

Run from the repo root:
    python3 ingest/build_vjc26_p2_answers.py <outdir> <questions_dir>
(<questions_dir> = the folder holding questions.json from build_vjc26_p2.py; the worked-solution labels must be exactly the question
parts that carry a mark badge.)

Conventions (claude/style-guide.md SS6): div.worked-solution > div.part > (span.lab + div.body); answers in span.ans with <u> on the
school's underlined keywords; marking notes in span.note; figures are bare img.ws-fig[data-asset]
(VJC_H2_P2_Q<n>_ans-<slot>_2026.png); tables are table.cmp; the school's bullets and "1. / 2." lists are plain paragraphs (bullets
render flush right in answers). Dropped from the school's pages: the [n] marks and the ticks. Red MARKING notes (accept / ecf /
"Any 1 reason below") are kept as span.note.

Drawn answers (snipped, ans-* assets, 15): Q1(c)(ii), (c)(iii), (d)(i); Q2(b)(i) (Table 2.1 completed); Q3(a)(i), (a)(iii), (d)(i), (d)(iv);
Q4(a)(ii), (a)(iii) x2, (b)(i), (b)(ii), (c) (the E1 "no reaction" is inside that snip); Q5(b)(iii).

Typographic normalisation (declared; veto-able): hyphen for the school's en-dash-as-hyphen in words ("chromium-54", "electron-withdrawing",
"non-polar", "mono-anion", "half-cell", "ligand-exchange", "2-hydroxybenzoic"); "pair-pair" / "H-X" / "dipole-induced dipole" keep an
en dash; element l is the house italic l; exponents use U+2212. Short forms: "conc" -> "concentration", "Eqm conc" -> "Equilibrium
concentration", "wheareas" -> "whereas". The school's tick marks and "[1]" are not typed.
Change to the school's wording (veto-able):
  Q5(b)(vi): "x be the percentage of CO2 removed" -> "x be the fraction of CO2 removed" (the working uses x as a fraction: x = 0.99, then 99%).
Left exactly as the school wrote (NOT changed): Q2(a)(ii) "bond energy of H-X is less endothermic"; Q2(c)(ii) "the pH is 3.5";
Q5(a)(ii) "less positive E value" (reads as the half-reaction with the less positive E); Q5(a)(v) "equilibrium position of Cl2|Cl-"
(the Cl2/Cl- half-equilibrium); the school's "E(Cl2|Cl-)" with no standard-state sign in Q5(a)(v) and (a)(viii) (not standard conditions).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "VJC_H2_P2", 2026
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
def N(t): return '<span class="note">%s</span>' % t
def P(*parts): return "<p>%s</p>" % "".join(parts)
def C(*parts): return '<p class="c">%s</p>' % "".join(parts)
NB = "&nbsp;"
def nbsp(h):
    """Bind a value to its unit so a line never breaks between them (same rule as build_vjc26_p2.py)."""
    h = re.sub(r"(\d) (?=(?:°C|K\b|g\b|kg\b|kPa\b|bar\b|atm\b|cm<sup>|dm<sup>|mol\b|kJ\b|J\b|nm\b|V\b|h\b))", r"\1" + NB, h)
    h = re.sub(r"\b(mol|kJ|kg) (?=(?:dm|mol|kg)\b)", r"\1" + NB, h)
    h = re.sub(r"</sup> (?=(?:atm|dm|mol)\b)", "</sup>" + NB, h)
    h = re.sub(r"</sup> (?=(?:K|s)<sup>)", "</sup>" + NB, h)
    h = re.sub(r"(\d) × (?=10)", r"\1" + NB + "×" + NB, h)
    return h
def _tidy(h):
    h = re.sub(r"<p>\s*</p>", "", h)
    return "\n".join(l for l in h.split("\n") if l.strip())
def PART(label, *blocks): return ('<div class="part"><span class="lab">%s</span><div class="body">%s</div></div>'
                                  % (label, _tidy(nbsp("\n".join(blocks)))))
def th(s): return "<th>%s</th>" % s
def td(s): return "<td>%s</td>" % s
def tr(*c): return "<tr>%s</tr>" % "".join(c)
def table(*rows): return '<table class="cmp">%s</table>' % "".join(rows)
ARROW = " → "
EQ = " ⇌ "
MDM = "mol dm" + sup(M + "3")
STD = sup('<span class="pl-sym">⦵</span>')
ESTD = i("E") + STD
EMINUS = "e" + sup(M)
H2O = "H" + sub(2) + "O"
CO2 = "CO" + sub(2)
CLM = CL + sup(M)
CL2 = CL + sub(2)
H3O = "H" + sub(3) + "O" + sup("+")
CR3 = "Cr" + sup("3+")
FECRN = "FeCr" + i(sub("n")) + "O" + sub(4)
CM3 = "cm" + sup("3")
def hx(a, c_): return a + "–" + c_

ASSETS = []     # (question, slot) in per-question DOM order
def _path(qn, slot): return "%s_Q%d_ans-%s_%d.png" % (PFX, qn, slot, YEAR)
def IMG(qn, slot):
    ASSETS.append((qn, slot))
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % _path(qn, slot)

W = {}
# ------------------------------------------------------------------ Q1
W[1] = [
 PART("(a)",
      P(A("A transition element is a d block element whose atom has an incomplete d subshell, or which can give rise to cations with an "
          "incomplete d subshell."))),
 PART("(b)(i)",
      P(A("number of protons: 24")), P(A("neutrons: 28")), P(A("electrons: 24"))),
 PART("(b)(ii)",
      P(A("Chromium-54 has two " + u("more neutrons") + " than chromium-52."))),
 PART("(b)(iii)",
      P(A(sup("51") + "Cr (or any Cr isotope with mass number less than 52)"))),
 PART("(c)(i)",
      table(tr(th("species"), th("number of unpaired electrons in 3d"), th("number of unpaired electrons in 4s")),
            tr(td("Cr"), td(A("5")), td(A("1"))),
            tr(td(CR3), td(A("3")), td(A("0")))),
      P(N("4 correct entries."))),
 PART("(c)(ii)", IMG(1, "cii"),
      P(N("Correct energies of 3d orbitals in isolated " + CR3 + " ion and " + CR3 + " in an octahedral complex."))),
 PART("(c)(iii)", IMG(1, "ciii"),
      P(N("Alternative answer: draw 3d" + sub("x" + sup("2") + M + "y" + sup("2")) + "."))),
 PART("(d)(i)", IMG(1, "di"),
      P(N("Accept lone pair on uncharged O instead of O" + sup(M) + ", but cannot be on both O" + sup(M) + " and O for each CO" + sub(2) + sup(M) +
          " group."))),
 PART("(d)(ii)",
      P(A("[Cr(C" + sub(4) + "H" + sub(5) + "NO" + sub(4) + ")" + sub(2) + "]" + sup(M)))),
 PART("(d)(iii)",
      P(A("107°. One lone pair on O is donated to " + CR3 + " to form a dative bond, with " + u("3 bond pairs and 1 lone pair") + " around the O atom."))),
 PART("(e)(i)",
      P(A("Due to the " + u("close similarity in energy of 3d and 4s electrons") + ", Cr can " + u("make use of electrons of both subshells") +
          " in bond formation when it forms compounds, hence exhibiting variable oxidation states."))),
 PART("(e)(ii)",
      P(A("Number of moles of Fe" + sup("2+") + " ions in 25.0 " + CM3 + " of solution N")),
      P(A("= 5 × 0.0200 × " + frac("18.7", "1000"))),
      P(A("= 0.00187 mol"))),
 PART("(e)(iii)",
      P(A("Number of moles of " + FECRN + " in 250 " + CM3 + " of solution N")),
      P(A("= 0.00187 × " + frac("250", "25.0"))),
      P(A("= 0.0187 mol")),
      P(A(i("M") + sub("r") + " of " + FECRN)),
      P(A("= " + frac("4.18", "0.0187"))),
      P(A("= 224")),
      P(A("55.8 + 52" + i("n") + " + 4(16.0) = 224")),
      P(A(i("n") + " = 2"))),
]
# ------------------------------------------------------------------ Q2
W[2] = [
 PART("(a)(i)",
      P(A("2HI" + ARROW + "H" + sub(2) + " + I" + sub(2))),
      P(A("HI decomposes to give " + u("purple vapour") + " of I" + sub(2) + ".")),
      P(N("Accept thick purple fumes of I" + sub(2) + "."))),
 PART("(a)(ii)",
      P(A("Increase in atomic radius from " + CL + " to I leads to a " + u("smaller extent of overlap between the orbital of H and the orbital of the halogen") + ".")),
      P(A("Hence the " + u("bond energy of H–X is less endothermic") + ". Thus, " + u("less energy is needed to overcome H–X bond") +
          ". So thermal stability " + u("decreases") + " from H" + CL + " to HI."))),
 PART("(b)(i)", IMG(2, "bi"),
      P(N("2 marks for three correct structures with correct corresponding dipole moments. 1 mark for any two correct structures with "
          "correct corresponding dipole moments."))),
 PART("(b)(ii)",
      P(A("The electron pairs arrange themselves as far apart as possible to minimise repulsion. The repulsion between lone pair–lone pair &gt; "
          "lone pair–bond pair &gt; bond pair–bond pair.")),
      P(A("In increasing stability: 2 &lt; 3 &lt; 1")),
      P(A(u("Arrangement 2 is the least stable because of the greatest repulsion caused by the one 90° lone pair–lone pair repulsion, which are "
            "closest to each other whereas arrangements 1 and 3 do not have any 90° lone pair–lone pair repulsions."))),
      P(A(u("Arrangement 3 is less stable than 1") + " as it has " + u("more 90° lone pair–bond pair repulsions") + " than arrangement 1."))),
 PART("(c)(i)",
      P(A("MgC" + L + sub(2) + " " + u("dissolves") + " in water with slight hydrolysis to form a slightly acidic solution of " + u("pH 6.5") + ".")),
      P(A("MgC" + L + sub(2) + " + 6" + H2O + ARROW + "[Mg(" + H2O + ")" + sub(6) + "]" + sup("2+") + " + 2" + CLM)),
      P(A("[Mg(" + H2O + ")" + sub(6) + "]" + sup("2+") + " + " + H2O + EQ + "[Mg(" + H2O + ")" + sub(5) + "(OH)]" + sup("+") + " + " + H3O)),
      P(A("A" + L + "C" + L + sub(3) + " " + u("dissolves") + " in water with appreciable hydrolysis to form an acidic solution of " + u("pH 3") + ".")),
      P(A("A" + L + "C" + L + sub(3) + " + 6" + H2O + ARROW + "[A" + L + "(" + H2O + ")" + sub(6) + "]" + sup("3+") + " + 3" + CLM)),
      P(A("[A" + L + "(" + H2O + ")" + sub(6) + "]" + sup("3+") + " + " + H2O + EQ + "[A" + L + "(" + H2O + ")" + sub(5) + "(OH)]" + sup("2+") + " + " + H3O)),
      P(A("SiC" + L + sub(4) + " " + u("reacts") + " in water with complete hydrolysis to form a strongly acidic solution of " + u("pH 2") + ".")),
      P(A("SiC" + L + sub(4) + " + 2" + H2O + ARROW + "SiO" + sub(2) + " + 4HC" + L))),
 PART("(c)(ii)",
      P(A("Ionic radius of Mg" + sup("2+") + " = " + u("0.065 nm"))),
      P(A("Ionic radius of A" + L + sup("3+") + " = " + u("0.050 nm"))),
      P(A("Ionic radius of Fe" + sup("3+") + " = " + u("0.055 nm"))),
      P(A("Charge density of Fe" + sup("3+") + " is " + u("larger") + " than Mg" + sup("2+") + " but " + u("smaller") + " than that of A" + L + sup("3+") + ".")),
      P(A("Fe" + sup("3+") + " undergoes " + u("hydrolysis") + " in water to a larger extent than Mg" + sup("2+") + " but to a smaller extent than A" + L +
          sup("3+") + ". Hence, the pH is " + u("3.5") + "."), " ", N("Accept any value between 3.0 and 6.5."))),
]
# ------------------------------------------------------------------ Q3
CH3CO2H = "CH" + sub(3) + "CO" + sub(2) + "H"
CH3CO2M = "CH" + sub(3) + "CO" + sub(2) + sup(M)
CH2FCO2M = "CH" + sub(2) + "FCO" + sub(2) + sup(M)
KA = i("K") + sub("a")
W[3] = [
 PART("(a)(i)", IMG(3, "ai")),
 PART("(a)(ii)",
      P(A("F is very " + u("electronegative") + " and exerts an " + u("electron-withdrawing inductive effect, dispersing the negative charge in " + CH2FCO2M) + ".")),
      P(A(u(CH2FCO2M + " is more stable") + " than " + CH3CO2M + ". Hence, " + u("CH" + sub(2) + "FCO" + sub(2) + "H is a stronger acid and dissociates to a greater extent") +
          " (or position of equilibrium for dissociation of acid lies more to the right) and has a lower p" + KA + " than " + CH3CO2H + "."))),
 PART("(a)(iii)", IMG(3, "aiii"),
      P(A("Intramolecular hydrogen bond can only be formed between the carboxylate group and the –OH group in the monoanion of 2-hydroxybenzoic acid. "
          "This " + u("disperses the negative charge") + " on the mono-anion which helps to " + u("stabilise") + " the mono-anion.")),
      P(A("Hence, 2-hydroxybenzoic acid has a lower p" + i("K") + sub("a1") + " value than 3-hydroxybenzoic acid."))),
 PART("(a)(iv)",
      P(A("Although the –CO" + sub(2) + "H group can form hydrogen bonds with water, the " + u("large non-polar benzene ring") + " interacts with water through " +
          u("weak permanent dipole–induced dipole interactions") + ".")),
      P(A("These weak interactions " + u("release insufficient energy to overcome the strong hydrogen bonds between water molecules") +
          ". Hence, benzoic acid has a very low solubility in water."))),
 PART("(b)(i)",
      P(A(CH3CO2H + "(aq) + " + H2O + "(" + L + ")" + EQ + CH3CO2M + "(aq) + " + H3O + "(aq)"))),
 PART("(b)(ii)",
      P(A(KA + " = " + frac("[" + CH3CO2M + "][H" + sup("+") + "]", "[" + CH3CO2H + "]"))),
      P(A("10" + sup(M + "4.76") + " = " + frac("[H" + sup("+") + "]" + sup("2"), "0.0180"))),
      P(A("[H" + sup("+") + "] = 5.59 × 10" + sup(M + "4") + " " + MDM)),
      P(A("pH = " + M + "lg(5.59 × 10" + sup(M + "4") + ")")),
      P(A("= 3.25"))),
 PART("(c)(i)",
      P(A(CH3CO2M + " + " + H3O + ARROW + CH3CO2H + " + " + H2O)),
      P(A(CH3CO2H + " + OH" + sup(M) + ARROW + CH3CO2M + " + " + H2O)),
      P(N("2 correct equations."))),
 PART("(c)(ii)",
      P(A("[" + CH3CO2H + "] in buffer = " + frac("[" + CH3CO2M + "][H" + sup("+") + "]", KA))),
      P(A("= " + frac("(0.125 × " + frac("2", "5") + ")(10" + sup(M + "5.70") + ")", "(10" + sup(M + "4.76") + ")"))),
      P(A("= 5.74 × 10" + sup(M + "3") + " " + MDM)),
      P(A("Initial [" + CH3CO2H + "] = 5.74 × 10" + sup(M + "3") + " × " + frac("5", "3"))),
      P(A("= 9.57 × 10" + sup(M + "3") + " " + MDM))),
 PART("(d)(i)",
      P(A("Enantiomerism")), IMG(3, "di")),
 PART("(d)(ii)", P(A("Oxidation"))),
 PART("(d)(iii)",
      P(A("K" + sub(2) + "Cr" + sub(2) + "O" + sub(7) + "(aq), H" + sub(2) + "SO" + sub(4) + "(aq), heat under reflux"))),
 PART("(d)(iv)", IMG(3, "div")),
]
# ------------------------------------------------------------------ Q4
W[4] = [
 PART("(a)(i)", P(A("sp" + sup("2")))),
 PART("(a)(ii)", IMG(4, "aii")),
 PART("(a)(iii)", IMG(4, "aiii"), IMG(4, "aiii2")),
 PART("(b)(i)", IMG(4, "bi")),
 PART("(b)(ii)", IMG(4, "bii"), P(N("Allow ecf, max 1 mark."))),
 PART("(c)", IMG(4, "c"),
      P(A("When CO" + sub(2) + " dissolves in water, H" + sub(2) + "CO" + sub(3) + " is formed. " +
          u("H" + sub(2) + "CO" + sub(3) + " is a stronger acid than phenol") + ", so proton transfer from H" + sub(2) + "CO" + sub(3) + " to C" + sub(6) + "H" + sub(5) + "O" + sup(M) +
          " is favoured, forming the weaker acid, C" + sub(6) + "H" + sub(5) + "OH. However, " + u("H" + sub(2) + "CO" + sub(3) + " is a weaker acid than benzoic acid and ethanoic acid") +
          ". Hence, proton transfer from H" + sub(2) + "CO" + sub(3) + " to C" + sub(6) + "H" + sub(5) + "CO" + sub(2) + sup(M) + " or " + CH3CO2M +
          " is not favoured, so C" + sub(6) + "H" + sub(5) + "CO" + sub(2) + "H and " + CH3CO2H + " are not formed.")),
      P(N("Allow ecf."))),
]
# ------------------------------------------------------------------ Q5
KC = i("K") + sub("c")
EAM = "HOCH" + sub(2) + "CH" + sub(2) + "NH" + sub(2)
CARB = "HOCH" + sub(2) + "CH" + sub(2) + "NHCO" + sub(2) + "H"
W[5] = [
 PART("(a)(i)",
      P(A("Standard electrode potential of a half-cell is defined as the " + u("potential difference between the electrode of the half-cell and the standard hydrogen electrode") +
          " measured under " + u("standard conditions") + " of " + u("298 K, 1 bar for each gas, and 1 " + MDM + " for each aqueous ion") + "."))),
 PART("(a)(ii)",
      P(N("Correct values chosen.")),
      P(A(CL2 + " + 2" + EMINUS + EQ + "2" + CLM + "&emsp;" + ESTD + " = +1.36 V")),
      P(A("O" + sub(2) + " + 4H" + sup("+") + " + 4" + EMINUS + EQ + "2" + H2O + "&emsp;" + ESTD + " = +1.23 V")),
      P(A(H2O + " will undergo oxidation to form O" + sub(2) + " preferentially due to a " + u("less positive " + ESTD) + " value."))),
 PART("(a)(iii)",
      P(A("The concentration of dissolved " + CLM + " " + u("increases") + " as the time of electrolysis increases."))),
 PART("(a)(iv)",
      P(A(u("Water is used at both the anode and cathode."))),
      P(A(u("With less water in the mixture, the concentration of dissolved " + CLM + " increases.")))),
 PART("(a)(v)",
      P(A("By Le Chatelier’s Principle, a " + u("higher [" + CLM + "] will cause equilibrium position of " + CL2 + "|" + CLM + " to shift to the left") +
          " to reduce the concentration of " + CLM + ". Since the difference in " + ESTD + "(" + CL2 + "|" + CLM + ") and " + ESTD + "(O" + sub(2) + "|" + H2O + ") is small, " +
          u(i("E") + "(" + CL2 + "|" + CLM + ") will likely become less positive than +1.23 V") + ".")),
      P(A("Thus, " + u(CLM + " will undergo oxidation preferentially") + " to produce a " + u("greater proportion of chlorine gas") + "."))),
 PART("(a)(vi)", P(A("NaC" + L))),
 PART("(a)(vii)",
      P(A("Increasing the concentration of NaOH increases the concentration of the common ion, Na" + sup("+") + ". This causes the position of equilibrium of NaC" + L +
          "(s)" + EQ + "Na" + sup("+") + "(aq) + " + CLM + "(aq) to shift to the left, precipitating NaC" + L + "(s), reducing the concentration of dissolved " + CLM + " ions."))),
 PART("(a)(viii)",
      P(N(u("Any 1 reason below:"))),
      P(A("1.&emsp;The oxidation of OH" + sup(M) + " is favoured over the oxidation of " + CLM + " at the anode since " + ESTD + "(O" + sub(2) + "/OH" + sup(M) + ") is less positive than " +
          ESTD + "(" + CL2 + "/" + CLM + ").")),
      P(A(CL2 + " + 2" + EMINUS + EQ + "2" + CLM + "&emsp;" + ESTD + " = +1.36 V")),
      P(A("O" + sub(2) + " + 2" + H2O + " + 4" + EMINUS + EQ + "4OH" + sup(M) + "&emsp;" + ESTD + " = +0.40 V")),
      P(A("2.&emsp;The concentration of chloride in solution is significantly decreased, causing " + i("E") + "(" + CL2 + "/" + CLM + ") to become much more positive, "
          "preventing " + CLM + " from being oxidised."))),
 PART("(b)(i)", P(A("rate = " + i("k") + "[ammonia][ethylene oxide]"))),
 PART("(b)(ii)", P(A("mol" + sup(M + "1") + " dm" + sup("3") + " s" + sup(M + "1")))),
 PART("(b)(iii)", IMG(5, "biii")),
 PART("(b)(iv)",
      P(A(KC + " = " + frac("[" + CARB + "]", "[" + EAM + "][" + CO2 + "]")))),
 PART("(b)(v)", P(A("20"))),
 PART("(b)(vi)",
      P(A("Let " + i("c") + " be the initial concentration of " + CO2 + " in " + MDM + " and " + i("x") + " be the fraction of " + CO2 + " removed.")),
      table(tr(th(""), th(EAM), th("+ " + CO2), th("⇌"), th(CARB.replace("CO" + sub(2) + "H", "CO" + sub(2) + "H"))),
            tr(td(b("Initial concentration")), td(""), td(i("c")), td(""), td("0")),
            tr(td(b("Change")), td(""), td(M + i("xc")), td(""), td("+" + i("xc"))),
            tr(td(b("Equilibrium concentration")), td("5"), td(i("c") + " (1 " + M + " " + i("x") + ")"), td(""), td(i("xc")))),
      P(A("20 = " + frac(i("xc"), "5" + i("c") + "(1 " + M + " " + i("x") + ")"))),
      P(A(i("x") + " = 0.99")),
      P(A("= 99%"), " ", N("Allow ecf from (b)(v)."))),
 PART("(b)(vii)",
      P(A("Since " + KC + " decreases with temperature, the position of equilibrium lies to the left, i.e. backward reaction is favoured.")),
      P(A("By Le Chatelier’s Principle, an " + u("increase in temperature favours the backward endothermic reaction") + " to counter the increase in temperature by absorbing the excess heat.")),
      P(A("Hence the forward reaction is " + u("exothermic") + "."))),
 PART("(b)(viii)",
      P(A("Chamber B should be at a " + u("higher") + " temperature.")),
      P(N(u("Any 1 reason below:"))),
      P(A("1.&emsp;" + u("To release " + CO2 + ", the position of equilibrium must shift to the left.") + " As the forward reaction is exothermic, increasing the temperature " +
          u("decreases " + KC) + ".")),
      P(A("2.&emsp;" + u("To release carbon dioxide, the equilibrium must shift to the left.") + " Since the forward reaction is exothermic, increasing the temperature " +
          u("favours the backward (endothermic) reaction") + "."))),
]

out = {}
for qn in sorted(W):
    h = '<div class="worked-solution">' + "\n".join(W[qn]) + "</div>"
    plain = re.sub(r"<[^>]+>", "", h)
    assert not re.search(r"\[\d+\]", plain), (qn, re.findall(r".{20}\[\d.{10}", plain))
    for bad in ('<sup>o</sup>', 'class="stk', '<sup>⦵</sup>'):
        assert bad not in h, (qn, bad)
    out[str(qn)] = h

# labels = the question parts that carry a mark badge (answerable parts)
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
