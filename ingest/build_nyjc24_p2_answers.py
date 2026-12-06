"""Hand transcription of the NYJC 2024 H2 Prelim Paper 2 (9729/02) suggested answers -> worked_solutions.json +
answer_assets.json (feeds gen_answers_migration.py --type structured).

Source: the school's "9729/02 Answers" Word file (the question paper with the mark scheme overlaid: answers in blue with the
mark-bearing keywords underlined, marking notes and [n] ticks in red, working / remarks in green, the school's drawn answers in
blue) and its Word-exported PDF. Text is typed from the docx (which carries the underlines); the 10 drawn answers are cut from the
PDF by crop_nyjc24_p2_answers.py.

Run from the repo root:
    python3 ingest/build_nyjc24_p2_answers.py <outdir> <questions_dir>
(<questions_dir> = the folder holding questions.json from build_nyjc24_p2.py; the worked-solution labels must be exactly the
question parts that carry a mark badge.)

Conventions (claude/style-guide.md SS6, as build_njc24_p2_answers.py): div.worked-solution > div.part > (span.lab + div.body); answers in
span.ans with <u> on the school's underlined keywords; figures are img.ws-fig[data-asset] (NYJC_H2_P2_Q<n>_ans-<slot>_2024.png; the
one inline picture, Q5(c)(i), carries the inline style); tables are table.cmp; bullets are plain paragraphs; the school's numbered
list at 1(d) is ol.stmts. Red marking notes are kept as p.mark-note ("[n]" rewritten as "n mark(s)"); short red remarks that sit
inside an answer line are span.note. Dropped: the bare [n] ticks and the "[Total: n]" lines; the yellow highlight; green is
typed as ordinary working except for the remarks "(amount of H2 in one tank)", "(i.e. 2 tanks)" and "[state symbols are required]",
which are kept as notes. The school's "OR" lines become P("Or"). Word equations (3(a)(i), 3(a)(ii), 7(d)(iv), the 1(b) table) are
typed with span.frac. The arrows that the school's font prints as "down arrow" / "Y" / "product sign" are typed as -> and the
equilibrium sign.

Kept although "not required in answer" (veto-able): the Explanation column of Table 1.1 (1(c)) and the "Explanation for
understanding" paragraphs at 2(c).

SPELLING / GRAMMAR FIXES (standing ruling; veto-able):
  1(a)(ii) "act as" -> "acts as"; "localized" -> "localised"; "mobile charged carriers" -> "mobile charge carriers"; "Hence does not conduct" ->
           "Hence it does not conduct";
  1(b)     "Both H2+, H3+ are deflected" -> "Both H2+ and H3+ are deflected"; "towards positive plate" -> "towards the positive plate";
  1(d)     "subjected to no major conceptual error" -> "subject to";
  2(a)(ii) "uv radiation" -> "UV radiation";
  2(b)(i)  "lone e exerts ... vs 0lp" -> "lone electron exerts ... vs no lone pair"; "contains permanent dipole-permanent dipole" -> "contain";
  2(b)(ii) "reacts readily" -> "react readily"; "N2" -> N2 (subscript); "aircrafts" -> "aircraft";
  3(a)(i)  "Expt 1 & 2" -> "experiments 1 and 2"; "increased by 2 times" -> "increases"; "second order of reaction with respect to NO" ->
           "second order with respect to NO" (likewise first order for O2);
  3(a)(ii) "means that there is a decrease" -> "there is a decrease"; "k also decreased" -> "decreases";
  4(c)     "to removed the added Ca2+" -> "to remove";
  5(c)(ii) "It can undergoes" -> "It can undergo";
  6(a)(i)  "This p orbital overlap sideways" -> "overlaps"; "pi e cloud" -> "pi electron cloud";
  6(a)(ii) "increasing the stability the intermediate ion Y" -> "of the"; "Positive change residing on O atom decrease" -> "Positive charge ... decreases";
  7(a)(iii) "Hydrogen makes it highly flammable/explosive" -> "Hydrogen is highly flammable/explosive";
  7(b)(i)  "instantaneous dipoles - induced dipoles forces of attraction" -> "instantaneous dipole-induced dipole forces of attraction";
  7(b)(ii) "1.5 times lesser" -> "1.5 times less"; "it costs 10 times much cheaper" -> "it costs 10 times less (much cheaper)";
  7(d)(iv) "When the cell is 80% of Fe2+ ions is converted" -> "When 80% of the Fe2+ ions are converted"; "log" -> "lg" (as in equation 7.1).
SCHOOL ERRORS CORRECTED (flagged to the user to rule):
  2(c)     the explanation line "pV = nRT = pV = (m/M)RT" repeats "pV =" -> "pV = nRT = (m/M)RT"; "gradient = mR/M is higher for NO2 that has a
           lower molar mass" -> O2 (it is O2 that has the lower molar mass);
  7(d)(i)  the green working "Negative half-cell: Fe2+(s) + 2e- -> Fe(aq)" has the state symbols swapped -> "Fe2+(aq) + 2e- -> Fe(s)".
Left as printed (flagged, unruled): 2(b)(i) third alternative calls O3 "non-polar" (O3 has a small dipole; the first alternative treats it as
  polar); 6(b)(i) "takes both bonding electrons to form an anion" (N2 is neutral); 7(d)(iv) E(negative) -0.4376 V (the rounded value is -0.4377 V;
  Ecell = +1.24 V either way).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "NYJC_H2_P2", 2024
M = "−"
def sub(s): return "<sub>%s</sub>" % s
def sup(s): return "<sup>%s</sup>" % s
def i(s): return "<i>%s</i>" % s
def b(s): return "<b>%s</b>" % s
def u(s): return "<u>%s</u>" % s
def frac(n, d): return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (n, d)
def A(t): return '<span class="ans">%s</span>' % t
def N(t): return '<p class="mark-note">%s</p>' % t        # standalone red marking note
def NI(t): return '<span class="note">%s</span>' % t       # short red remark inside an answer line
def P(*parts): return "<p>%s</p>" % "".join(parts)
def C(*parts): return '<p class="c">%s</p>' % "".join(parts)
def TBL(*rows): return '<table class="cmp">%s</table>' % "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)
def OL(*items): return '<ol class="stmts">%s</ol>' % "".join("<li>%s</li>" % x for x in items)
def _tidy(h):
    h = re.sub(r"<p>\s*</p>", "", h)
    return "\n".join(l for l in h.split("\n") if l.strip())
def PART(label, *blocks): return ('<div class="part"><span class="lab">%s</span><div class="body">%s</div></div>'
                                  % (label, _tidy("\n".join(blocks))))
ARROW = " → "
EQ = " ⇌ "
BR = "<br>"
BOND = "–"
STD = '<sup><span class="pl-sym">⦵</span></sup>'
ESUP = "e" + sup(M)
H2 = "H" + sub(2)
O2 = "O" + sub(2)
H2O = "H" + sub(2) + "O"
NO2 = "NO" + sub(2)
O3 = "O" + sub(3)
CO2 = "CO" + sub(2)
SN = "S" + sub("N")
def ch(n, ch_): return sup(str(n) + ch_)
def ion(f, c): return f + sup(c)
FE2 = "Fe" + sup("2+")
FE3 = "Fe" + sup("3+")
OHM = "OH" + sup(M)

ASSETS = []     # (question, slot) in per-question DOM order
def _path(qn, slot): return "%s_Q%d_ans-%s_%d.png" % (PFX, qn, slot, YEAR)
def IMG(qn, slot):
    ASSETS.append((qn, slot))
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % _path(qn, slot)
def IMG_INLINE(qn, slot):
    ASSETS.append((qn, slot))
    return ('<img class="ws-fig" data-asset="%s" alt="" style="display:inline;vertical-align:middle;height:2.6em;width:auto;margin:0 .15em;border:0">'
            % _path(qn, slot))

W = {}
# ------------------------------------------------------------------ Q1
W[1] = [
 PART("(a)(i)",
      P(A("Hydrogen atom has " + u("one valence electron") + " and it has a " + u("smaller number of protons than lithium")))),
 PART("(a)(ii)",
      P(A("Hydrogen has a " + u("simple molecular structure") + " with weak instantaneous dipole" + BOND + "induced dipole interaction between the molecules, "
          "while Group I elements have a " + u("giant metallic structure") + " with strong metallic bonds between the metallic cations and sea of "
          "delocalised valence electrons."), " ", NI("(Difference in structure of hydrogen and Group I elements)")),
      P(A("The " + u("sea of delocalised valence electrons") + " in Group I elements acts as " + u("mobile charge carriers") + " to " + u("conduct electricity") +
          ", while " + u("hydrogen does not contain mobile charge carriers / electrons are localised in covalent bonds. Hence it does not conduct electricity") + "."),
        " ", NI("(Difference in physical property for hydrogen and Group I elements, accept other physical properties like mpt/bpt etc)"))),
 PART("(b)",
      TBL(["<b>ion</b>", "H" + sub(2) + sup("+"), "H" + sub(3) + sup("+")],
          ["angle of deflection ∝ " + frac("charge", "mass"), frac(1, 2), frac(1, 3)],
          ["Simplest ratio", frac(3, 2), "1"]),
      P(A("Both H" + sub(2) + sup("+") + " and H" + sub(3) + sup("+") + " are deflected towards the negative plate. Angle of deflection of H" + sub(2) + sup("+") +
          " will be greater than that of H" + sub(3) + sup("+") + " (3/2 times).")),
      P(A("An electron will be deflected towards the positive plate by a " + u("much larger angle of deflection") + " compared to H" + sub(2) + sup("+") +
          " and H" + sub(3) + sup("+") + " due to the " + u("much smaller") + " mass of an electron compared to a proton."))),
 PART("(c)",
      TBL(["", "<b>number of protons</b>", "<b>number of neutrons</b>", "<b>number of electrons</b>", "<b>Explanation (not required in answer)</b>"],
          [sup(2) + "H", "1", "1", "1", "each " + sup(2) + "H atom has 1 electron, 1 proton and 1 neutron"],
          [sup(1) + "H" + sub(2) + sup("+"), "2", "0", "1", "each " + sup(1) + "H atom has 1 electron, 1 proton and 0 neutrons"],
          [sup(3) + "H" + sub(3) + sup("+"), "3", "3 atoms × 2 = 6", "2", "each " + sup(3) + "H atom has 1 electron, 1 proton and 2 neutrons"]),
      N("1 mark for any 3 boxes correct.")),
 PART("(d)",
      OL(A(u("NaCl has a giant ionic lattice structure where the Na" + sup("+") + " and Cl" + sup(M) + " ions are held together by strong ionic bonds.")),
         A("Hence the ions are able to form ion" + BOND + "dipole interactions with water, thus NaCl undergoes " + u("hydration") + " to form a neutral solution of hydrated ions."),
         A("pH = 7"),
         A("NaCl(s) + aq" + ARROW + "Na" + sup("+") + "(aq) + Cl" + sup(M) + "(aq)") + " " + NI("(state symbols are required)"),
         A(u("AlCl" + sub(3) + " has simple molecular structure with weak instantaneous dipole" + BOND + "induced dipole interactions between the molecules.")),
         A("AlCl" + sub(3) + " has a slight ionic character, allowing it to undergo " + u("hydration") + "."),
         A("AlCl" + sub(3) + "(s) + 6" + H2O + "(l)" + ARROW + "[Al(" + H2O + ")" + sub(6) + "]" + sup("3+") + "(aq) + 3Cl" + sup(M) + "(aq)") + BR +
         A("[Al(" + H2O + ")" + sub(6) + "]" + sup("3+") + " then undergoes " + u("hydrolysis") + " to give [Al(" + H2O + ")" + sub(5) + "OH]" + sup("2+") + "(aq)") + " " + NI("(part of marking pt 6)"),
         A("[Al(" + H2O + ")" + sub(6) + "]" + sup("3+") + "(aq) + " + H2O + "(l)" + EQ + "[Al(" + H2O + ")" + sub(5) + "OH]" + sup("2+") + "(aq) + H" + sub(3) + "O" + sup("+") + "(aq)") + BR +
         A("Al" + sup("3+") + " in [Al(" + H2O + ")" + sub(6) + "]" + sup("3+") + " has a small size and high charge, thus has a high charge density and is highly polarising. "
           "Thus it is able to polarise the O" + BOND + "H bond in " + H2O + ", causing H" + sup("+") + " to be released to give an acidic solution."),
         A("pH ≈ 2" + BOND + "3"),
         A(u("PCl" + sub(5) + " has simple molecular structure with weak instantaneous dipole" + BOND + "induced dipole interactions between the molecules.")),
         A("PCl" + sub(5) + " undergoes " + u("hydrolysis") + " to give a highly acidic solution and white fumes of HCl gas.") + BR +
         A("When PCl" + sub(5) + " dissolves, the slightly positive P atom attracts the slightly negative O atom from water, breaking the O" + BOND + "H bond and "
           "releasing a H" + sup("+") + " to make the solution acidic."),
         A("pH ≈ 1" + BOND + "2"),
         A("PCl" + sub(5) + "(s) + 4" + H2O + "(l)" + ARROW + "H" + sub(3) + "PO" + sub(4) + "(aq) + 5HCl(g)")),
      N("13 marking points in total. 3" + BOND + "4 marking pt – 1 mark, 5" + BOND + "8 marking pt – 2 marks, 9" + BOND + "11 marking pt – 3 marks, "
        "12" + BOND + "13 marking pt – 4 marks (also subject to no major conceptual error).")),
]
# ------------------------------------------------------------------ Q2
W[2] = [
 PART("(a)(i)", IMG(2, "ai")),
 PART("(a)(ii)",
      P(A("UV radiation can penetrate the skin and reach the cells, resulting in " + u("increased risk of skin cancer/sun burn") + "."))),
 PART("(b)(i)",
      P(A("There are " + u("2 bond pairs and 1 lone pair around central O in " + O3 + " while there is 1 lone electron and 2 bond pairs around N in " + NO2) +
          ". There is " + u("less repulsion between the lone electron and bond pairs") + " hence bond angle is >120° (and <180° since the lone electron exerts "
          "some repulsion vs no lone pair) while there is more repulsion between lone pair and bond pairs hence bond angle is <120°.")),
      P(A("FYI structure of " + NO2 + ":")),
      IMG(2, "bi"),
      P(A("Both have simple molecular structure and contain " + u("permanent dipole" + BOND + "permanent dipole interactions") + " between polar molecules. "
          "There is a " + u("larger difference in electronegativity between N and O") + " resulting in a " + u("larger dipole") + ". Hence " +
          u("more energy is needed to break") + " the " + u("stronger pd-pd between " + NO2 + " molecules") + ".")),
      P(A("Or")),
      P(A("Both have simple molecular structure. " + u(NO2 + " is able to dimerise") + " and form N" + sub(2) + "O" + sub(4) + " which has a " + u("larger electron cloud") +
          " that is " + u("more easily polarised/more polarisable") + ". Hence " + u("more energy is needed to break") + " the " +
          u("stronger instantaneous dipole" + BOND + "induced dipole interactions") + " between " + NO2 + " molecules than that between " + O3 + " molecules.")),
      P(A("Or")),
      P(A("Both have simple molecular structure and have similar " + i("M") + sub("r") + ". " +
          u("Less energy is required to break the weaker instantaneous dipole" + BOND + "induced dipole interactions") + " between non-polar " + O3 +
          " molecules compared to the " + u("strong permanent dipole" + BOND + "permanent dipole interactions") + " between polar " + NO2 + " molecules."))),
 PART("(b)(ii)",
      P(A("The " + u("free radicals NO/" + NO2) + " contain an unpaired electron and are " + u("highly reactive/ react readily with other species in the environment") +
          " and will not reach the ozone layer.")),
      P(A("Or")),
      P(A("NO/" + NO2 + " are reduced to non-toxic N" + sub(2) + " in catalytic converters installed in vehicles.")),
      N("BOD given as aircraft may also have similar catalytic converters too.")),
 PART("(c)",
      IMG(2, "c"),
      P(A("Explanation for understanding (not required in answer).")),
      P(A("pV = nRT = " + frac(i("m"), i("M")) + "RT. The graph of pV against T is a linear graph: " + i("y") + " = " + i("mx") + ".")),
      P(A("When temperature is expressed in °C instead of K, the graph is shifted left as 0 K = " + M + "273 °C. "), NI("The graph shouldn’t have a negative pV value (BOD) as the lowest temperature is 0 K. "),
        A("The units of " + i("V") + " (dm" + sup(3) + " instead of m" + sup(3) + ") will not affect shape of the graph.")),
      P(A("For a fixed mass of gas, " + i("n") + "(" + O2 + ") is higher than " + i("n") + "(" + O3 + ") hence the graph of " + O2 + " has a higher/steeper gradient (= " + i("nR") + ") OR gradient = " +
          frac(i("mR"), i("M")) + " is higher for " + O2 + " that has a lower molar mass " + i("M") + " than " + O3 + ".")),
      N("Check in graph all 3 points: 2 marks. Any 2: 1 mark.")),
]
# ------------------------------------------------------------------ Q3
EX = "10" + sup(M + "3")
def sci(m, e): return "%s × 10%s" % (m, sup(M + str(e)))
W[3] = [
 PART("(a)(i)",
      P(A("Comparing experiments 1 and 2,")),
      P(A("When [NO] increases by 2 times (doubles) (" + sci("2.00", 3) + "/" + sci("1.00", 3) + " = 2), the initial rate increases by 4 times (" +
          sci("2.80", 3) + "/" + sci("7.00", 4) + " = 4).")),
      P(A("Rate is directly proportional to [NO]" + sup(2) + ".")),
      P(A("Hence, the reaction is " + u("second order") + " with respect to " + u("NO") + ".")),
      P(A("Let the rate equation be rate = " + i("k") + " [NO]" + sup(2) + " [" + O2 + "]" + sup(i("n")))),
      P(A("Comparing experiments 2 and 3,")),
      C(A(frac(sci("2.80", 3), sci("1.260", 2)) + " = " + frac(i("k") + "(" + sci("2.00", 3) + ")" + sup(2) + "(0.100)" + sup(i("n")),
                                                          i("k") + "(" + sci("3.00", 3) + ")" + sup(2) + "(0.200)" + sup(i("n"))))),
      C(A(frac(2, 9) + " = (" + frac(4, 9) + ")(" + frac(1, 2) + ")" + sup(i("n")))),
      C(A(frac(1, 2) + " = (" + frac(1, 2) + ")" + sup(i("n")))),
      C(A(i("n") + " = 1")),
      P(A("Hence, the reaction is " + u("first order") + " with respect to " + O2 + ".")),
      P(A("∴ rate equation is rate = " + i("k") + " [NO]" + sup(2) + " [" + O2 + "]"))),
 PART("(a)(ii)",
      P(A("When the gases get cooler in the upper part of the atmosphere, there is a " + u("decrease in temperature") + ". The " + u("rate") + " of reaction will " + u("decrease") +
          " since concentration remains constant hence " + u("rate constant, " + i("k")) + " also " + u("decreases") + ".")),
      P(A("Or")),
      P(A("From the " + u("Arrhenius equation (" + i("k") + " = A e" + sup(M + i("E") + sub("a") + "/" + i("RT")) + ")") + ", when " + u("temperature decreases") +
          ", the value of " + u(i("k") + " decreases") + " exponentially, hence decreasing the rate greatly."))),
 PART("(b)",
      P(A(NO2 + " functions as a homogeneous " + u("catalyst") + " as it is in the same phase as the gaseous reactants (SO" + sub(2) + ") and products (SO" + sub(3) + " and NO).")),
      P(A("Step 1: SO" + sub(2) + " + " + NO2 + ARROW + "SO" + sub(3) + " + NO")),
      P(A("Step 2: NO + ½" + O2 + ARROW + NO2)),
      P(A("Overall: SO" + sub(2) + " + ½" + O2 + ARROW + "SO" + sub(3))),
      N("Role + step 1 + step 2 equations: 2 marks."),
      N("Role + step 1 or step 2 equation: 1 mark.")),
]
# ------------------------------------------------------------------ Q4
KSP = i("K") + sub("sp")
C2O4 = "C" + sub(2) + "O" + sub(4)
W[4] = [
 PART("(a)",
      P(A("Ag" + sub(2) + C2O4 + "(s)" + EQ + "2Ag" + sup("+") + "(aq) + " + C2O4 + sup("2" + M) + "(aq)")),
      P(A(KSP + " = [Ag" + sup("+") + "]" + sup(2) + "[" + C2O4 + sup("2" + M) + "] mol" + sup(3) + " dm" + sup(M + "9")))),
 PART("(b)",
      TBL([BR.join(["Let solubility of Ag" + sub(2) + C2O4 + " be " + i("x") + " mol dm" + sup(M + "3"),
                    KSP + " = [Ag" + sup("+") + "]" + sup(2) + "[" + C2O4 + sup("2" + M) + "]",
                    "1.1 × 10" + sup(M + "12") + " = (2" + i("x") + ")" + sup(2) + "(" + i("x") + ")",
                    "1.1 × 10" + sup(M + "12") + " = 4" + i("x") + sup(3),
                    i("x") + " = 6.502 × 10" + sup(M + "5") + " mol dm" + sup(M + "3"),
                    "≈ 6.50 × 10" + sup(M + "5") + " mol dm" + sup(M + "3")]),
           BR.join(["Let solubility of CaC" + sub(2) + "O" + sub(4) + " be " + i("y") + " mol dm" + sup(M + "3"),
                    KSP + " = [Ca" + sup("2+") + "][" + C2O4 + sup("2" + M) + "]",
                    "2.7 × 10" + sup(M + "9") + " = (" + i("y") + ")(" + i("y") + ")",
                    "2.7 × 10" + sup(M + "9") + " = " + i("y") + sup(2),
                    i("y") + " = 5.196 × 10" + sup(M + "5") + " mol dm" + sup(M + "3"),
                    "≈ 5.20 × 10" + sup(M + "5") + " mol dm" + sup(M + "3")])]),
      P(A("Ag" + sub(2) + C2O4 + " is " + u("more soluble") + " than CaC" + sub(2) + "O" + sub(4) + ".")),
      N("2 marks: both correct calculations + correct conclusion."),
      N("1 mark: 1 correct calculation + correct conclusion.")),
 PART("(c)",
      P(A("The solubility of CaC" + sub(2) + "O" + sub(4) + "(s) will " + u("decrease") + ". Due to the addition of " + u("common ion Ca" + sup("2+")) + ", the " +
          u("position of equilibrium") + " CaC" + sub(2) + "O" + sub(4) + "(s)" + EQ + "Ca" + sup("2+") + "(aq) + " + C2O4 + sup("2" + M) + "(aq) will shift to the " + u("left") +
          " to remove the added Ca" + sup("2+") + "."))),
 PART("(d)",
      P(A("Zn(OH)" + sub(2) + "(s)" + EQ + "Zn" + sup("2+") + "(aq) + 2OH" + sup(M) + "(aq)&emsp;(1)")),
      P(A("Zn(OH)" + sub(2) + "(s) + 2OH" + sup(M) + "(aq)" + EQ + "[Zn(OH)" + sub(4) + "]" + sup("2" + M) + "(aq)&emsp;(2) or")),
      P(A("Zn" + sup("2+") + "(aq) + 4OH" + sup(M) + "(aq)" + EQ + "[Zn(OH)" + sub(4) + "]" + sup("2" + M) + "(aq)")),
      P(A("The solubility of Zn(OH)" + sub(2) + " will " + u("increase") + ". The " + u("formation of soluble complex") + " [Zn(OH)" + sub(4) + "]" + sup("2" + M) +
          "(aq) causes the concentration of Zn" + sup("2+") + "(aq) in (1) to decrease.")),
      P(A("By Le Chatelier’s Principle, the position of equilibrium will shift right to compensate the decrease in [Zn" + sup("2+") + "(aq)] hence Zn(OH)" + sub(2) + " is more soluble.")),
      N("2 equations + explanation: 2 marks."),
      N("2 equations or 1 equation + explanation: 1 mark.")),
]
# ------------------------------------------------------------------ Q5
W[5] = [
 PART("(a)(i)",
      P(A("HOCOCH" + sub(2) + "OH + 2SOCl" + sub(2) + ARROW + "ClCOCH" + sub(2) + "Cl + 2SO" + sub(2) + " + 2HCl"))),
 PART("(a)(ii)",
      P(A("C atom in " + BOND + "COCl is attached to two highly electronegative atoms, O and Cl while C atom in C" + BOND + "Cl is attached to only one electronegative atom, Cl.")),
      P(A("C atom in " + BOND + "COCl is more electron deficient (i.e. carries a larger partial positive charge δ+) than C atom in C" + BOND + "Cl.")),
      P(A("Or")),
      IMG(5, "aii")),
 PART("(b)(i)",
      IMG(5, "bi"),
      N("labelling of slow step" + BR + "partial charges and lone pair" + BR + "correctly drawn intermediate" + BR + "curly arrows in both steps" + BR + "balanced equations" + BR +
        "(2 points – 1 mark; 3 to 4 points – 2 marks; 5 points – 3 marks)")),
 PART("(b)(ii)",
      P(A("The carbonyl carbon in " + b("X") + " is sp" + sup(2) + " hybridised and " + u("trigonal planar") + ".")),
      P(A("The " + u("H" + sup(M) + " nucleophile can attack this") + " electron deficient " + u("carbonyl carbon") + " from " +
          u("either above or below the plane in equal probabilities yielding equal quantities of both enantiomers") + ". Thus the product mixture is racemic.")),
      P(A("Tulobuterol is " + u("optically inactive") + " and unable to rotate plane-polarised light as " +
          u("each enantiomer rotates light in the opposite direction by the same magnitude hence their rotating powers cancel out") + "."))),
 PART("(b)(iii)",
      P(A("One enantiomer may cause harm or side effects to the body.")),
      P(A("Drug has lower biological efficiency.")),
      P(A("Larger dose is required as drug is less potent.")),
      N("Any one.")),
 PART("(c)(i)",
      P(A("ethanolic " + IMG_INLINE(5, "ci") + " / C(CH" + sub(3) + ")" + sub(3) + "NH" + sub(2) + " / 2-methylpropan-2-amine, heat under reflux"))),
 PART("(c)(ii)",
      P(A("Step 3 involves a primary alkyl halide.")),
      P(A("It can undergo " + SN + "2 mechanism since there is " + u("little steric hindrance") + " around the electron deficient (δ+) carbon as it is attached to " +
          u("only 1 bulky group") + " and hence the nucleophile can attack the electron deficient (δ+) carbon readily.")),
      P(A("There is " + u("absence of multiple electron donating alkyl groups that stabilise the carbocation intermediate") + ", thus " + SN + "1 mechanism is not favoured.")),
      N("3 marking points: 2 marks; 2 marking points: 1 mark.")),
]
# ------------------------------------------------------------------ Q6
N1, N2 = "N" + sub(1), "N" + sub(2)
W[6] = [
 PART("(a)(i)",
      P(A("In X, the nitrogen atom directly bonded to the benzene ring, " + u(N1) + " (is sp" + sup(2) + " hybridised) has its " + u("lone pair of electrons") + " in its " +
          u("unhybridised p orbital") + ". This " + u("p orbital overlaps sideways") + " with the " + u("π orbital/π electron cloud of " + N2 + "=O") + " resulting in the " +
          u("delocalisation") + " of the lone pair of electrons " + u("on " + N1 + " into the π orbital across " + N2 + "=O") + ", hence the charge on O atom is dispersed over both " +
          N1 + ", " + N2 + " and O.")),
      IMG(6, "ai")),
 PART("(a)(ii)",
      P(A("N atom is less electronegative than O atom. Hence, more likely for the positive charge to reside on the N atom, increasing the stability of the intermediate ion " + b("Y") + ".")),
      P(A("Or")),
      P(A("N atom is less electronegative than O atom. Positive charge residing on O atom decreases the stability of intermediate ion " + b("X") + "."))),
 PART("(b)(i)",
      P(A("When the covalent bond breaks, the " + u("more electronegative N atom") + " takes " + u("both of the bonding electrons to form an anion") +
          ", leaving a carbocation present in diazonium salt."))),
 PART("(b)(ii)", IMG(6, "bii")),
 PART("(c)(i)",
      P(A("Benzene undergoes substitution reaction to " + u("maintain the ring of delocalised π electrons, hence retaining its aromatic stability") + "."))),
 PART("(c)(ii)",
      P(A(b("F") + ":")),
      IMG(6, "cii")),
 PART("(c)(iii)",
      P(A("step 1: conc. H" + sub(2) + "SO" + sub(4) + ", conc. HNO" + sub(3) + ", 55 °C"), " ", NI("(accept heat)")),
      P(A("step 2: Sn, conc. HCl, heat under reflux, followed by NaOH(aq), room temperature")),
      P(A("step 5: CH" + sub(3) + "COCl, room temperature")),
      N("2 marks: 3 correct reagents and conditions."),
      N("1 mark: 2 correct reagents and conditions.")),
 PART("(c)(iv)", IMG(6, "civ")),
]
# ------------------------------------------------------------------ Q7
NE = i("n") + sub("e" + sup(M))
def slash(a, bb): return a + "/" + bb
W[7] = [
 PART("(a)(i)",
      P(A("pV = nRT")),
      P(A("(70 × 10" + sup(6) + ")(87/1000) = " + i("n") + " × 8.31 × 293")),
      P(A(i("n") + " = 2501 mol"), " ", NI("(amount of " + H2 + " in one tank)")),
      P(A("total amount of " + H2 + " in a car "), NI("(i.e. 2 tanks)"), A(" = 2501 × 2 = 5002 mol"))),
 PART("(a)(ii)",
      P(A("Due to high pressure, there are " + u("significant intermolecular forces of attraction between hydrogen molecules") + " as they are closer to one another.")),
      P(A("Therefore, the " + u("volume of the hydrogen gas molecules is significant") + " (not negligible) " + u("compared to the volume of the container") + "."))),
 PART("(a)(iii)",
      P(A("Disadvantage: Hydrogen is highly flammable/explosive.")),
      P(A("Or")),
      P(A("The tanks have high maintenance cost to withstand high pressure."))),
 PART("(a)(iv)",
      P(A("2CH" + sub(3) + "OH + 3" + O2 + ARROW + "2" + CO2 + " + 4" + H2O)),
      P(A("2" + H2 + " + " + O2 + ARROW + "2" + H2O)),
      P(A("Hydrogen is a better alternative as it combusts to produce water which is a non-pollutant while methanol combusts to produce carbon dioxide which is a greenhouse gas."))),
 PART("(b)(i)",
      P(A("MOF is largely non-polar due to its hydrocarbon chains. Hence, there is instantaneous dipole" + BOND + "induced dipole forces of attraction between MOF and the non-polar hydrogen molecule."))),
 PART("(b)(ii)",
      P(A("As the " + u("binding energy for aluminium-based MOF is lower (1.6 times lower) than that of nickel-based MOF") + ", " +
          u("higher cost will be incurred to continuously cool down the tanks") + " to prevent the release of hydrogen from MOF.")),
      P(A("It also " + u("stores less (1.5 times less) mass of hydrogen per m" + sup(3)) + ".")),
      P(A("Hence, aluminium-based MOF " + u("may not be a viable alternative") + " to nickel-based MOF for hydrogen storage.")),
      P(A("Or")),
      P(A("As the " + u("binding energy for aluminium-based MOF is slightly lower (1.6 times lower) than that of nickel-based MOF") + ", " +
          u("higher cost will be incurred to continuously cool down the tanks") + " to prevent the release of hydrogen from MOF."), " ",
        NI("Or"), " ", A("It also " + u("stores") + " 1.5 times " + u("less mass of hydrogen per m" + sup(3)) + ".")),
      P(A("However, " + u("it costs") + " 10 times " + u("less (much cheaper)") + ". Hence, " + u("overall cost may be much lower") + ".")),
      P(A("Hence, aluminium-based MOF " + u("could be used as a viable alternative") + " to nickel-based MOF for hydrogen storage.")),
      N("3 points: 2 marks; 2 points: 1 mark.")),
 PART("(c)(i)",
      TBL(["<b>electrode</b>", "<b>half-equation</b>"],
          ["negative", H2 + " + 2" + OHM + ARROW + "2" + H2O + " + 2" + ESUP],
          ["positive", O2 + " + 2" + H2O + " + 4" + ESUP + ARROW + "4" + OHM]),
      P(A("Since the amount of electrons (4 mol) transferred must be the same for both half-cells, there will be no net change in the amount of " + OHM +
          ". Hence, there is no net change to the concentration of " + OHM + ", causing the pH to remain constant.")),
      P(A("Or")),
      P(A("2" + H2 + " + " + O2 + ARROW + "2" + H2O)),
      P(A(OHM + " is not present in the above overall equation. Hence, there is no net change to the concentration of " + OHM + ", causing the pH to remain constant."))),
 PART("(c)(ii)",
      P(A(i("E") + STD + sub("cell") + " = (+0.40) " + M + " (" + M + "0.83) = +1.23 V"))),
 PART("(d)(i)",
      P(A("During charging:")),
      P(A("Positive half-cell: " + FE2 + "(aq)" + ARROW + FE3 + "(aq) + " + ESUP + " (×2)")),
      P(A("Negative half-cell: " + FE2 + "(aq) + 2" + ESUP + ARROW + "Fe(s)")),
      P(A("Hence, the overall balanced equation is")),
      P(A("3" + FE2 + "(aq)" + ARROW + "Fe(s) + 2" + FE3 + "(aq)")),
      P(A("At the positive half-cell, the electrolyte will change from pale green to yellow.")),
      P(A("At the negative half-cell, the black solid of iron metal will be deposited on the electrode."))),
 PART("(d)(ii)",
      P(A("Q = " + NE + " × F")),
      P(A("6100 = " + NE + " × 96500")),
      P(A(NE + " = 0.06321 mol")),
      P(A(i("n") + "(Fe) = ½ × " + NE + " = ½ × 0.06321 = 0.03160 mol")),
      P(A("Change in " + i("m") + "(Fe) = 0.03160 × 55.8 = 1.763 g")),
      P(A("Efficiency of the charging process = " + frac("1.740", "1.763") + " × 100% = 98.7%")),
      P(A("Hence, the charging process is considered to be efficient.")),
      N("4 points: 2 marks; 2 points: 1 mark.")),
 PART("(d)(iii)",
      TBL(["", "<b>side product</b>"],
          ["pH 1", H2],
          ["pH 13", O2 + " or Fe(OH)" + sub(2) + " or Fe(OH)" + sub(3)])),
 PART("(d)(iv)",
      P(A("Reaction during charging: 3" + FE2 + ARROW + "Fe + 2" + FE3)),
      P(A("When 80% of the " + FE2 + " ions are converted at the positive half-cell (anode), 20% " + FE2 + " remains and 80% is converted to " + FE3 + ".")),
      P(A("At the positive half-cell (i.e. anode during charging so oxidation taking place):")),
      TBL(["Conc./mol dm" + sup(M + "3"), "2" + FE2, ARROW.strip() + " 2" + FE3, "+ 2" + ESUP],
          ["Initial", "2", "0", "0"],
          ["Change", M + "0.8×2", "+0.8×2", "+0.8×2"],
          ["Final", "0.4", "1.6", "1.6"]),
      C(A(i("E") + " = " + i("E") + STD + " + (" + frac("0.0592", i("n")) + ") lg " + frac("[" + FE3 + "]", "[" + FE2 + "]") + " = +0.77 + (" + frac("0.0592", "1") + ") lg " +
          frac("1.6", "0.4") + " = +0.8056 V")),
      P(A("At the negative half-cell (i.e. cathode during charging so reduction taking place):")),
      TBL(["Conc./mol dm" + sup(M + "3"), FE2, "+ 2" + ESUP, ARROW.strip() + " Fe"],
          ["Initial", "2", "1.6", "1"],
          ["Change", M + "1.6/2", M + "1.6", M + " (" + ESUP + " gained at cathode = " + ESUP + " lost at anode)"],
          ["Final", "1.2", "0", "1"]),
      C(A(i("E") + " = " + i("E") + STD + " + (" + frac("0.0592", i("n")) + ") lg " + frac("[" + FE2 + "]", "[Fe]") + " = " + M + "0.44 + (" + frac("0.0592", "2") + ") lg " +
          frac("1.2", "1") + " = " + M + "0.4376 V")),
      P(A(i("E") + sub("cell") + " = (+0.8056) " + M + " (" + M + "0.4376) = +1.24 V"))),
]

# ---------------------------------------------------------------- assemble, check
def fix_el(h):
    """element l (C + l) -> <i class="el">l</i>, text nodes only"""
    parts = re.split(r"(<[^>]+>)", h)
    return "".join(p if p.startswith("<") else p.replace("Cl", 'C<i class="el">l</i>') for p in parts)

out = {}
for qn in sorted(W):
    h = '<div class="worked-solution">' + "\n".join(W[qn]) + "</div>"
    h = fix_el(h)
    text = re.sub(r"<[^>]+>", "", h)
    assert not re.search(r"\[\d+\]", text), (qn, re.findall(r".{20}\[\d.{10}", text))
    for bad in ("<sup>o</sup>", "<sup>⦵</sup>", "stk", "emsp;&emsp;"):
        assert bad not in h, (qn, bad)
    out[str(qn)] = h.replace("&emsp;", " ")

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
# every planned asset is referenced once in its question's html
for a in assets:
    assert out[str(a["question"])].count(a["path"]) == 1, a
(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(assets, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "worked solutions,", sum(h.count('class="lab"') for h in out.values()), "parts,", len(assets), "answer assets")
for a in assets: print("  Q%d %-10s offset %d  %s" % (a["question"], a["slot"], a["offset"], a["path"]))
