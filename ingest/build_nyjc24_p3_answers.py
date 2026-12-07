"""Hand transcription of the NYJC 2024 H2 Prelim Paper 3 (9729/03) suggested answers -> worked_solutions.json +
answer_assets.json (feeds gen_answers_migration.py --type structured).

Source: the school's "9729/03 Answers" Word file (the question paper with the answers overlaid: answers in blue with the
mark-bearing keywords underlined, marking notes and [n] ticks in red, remarks/Comments in green) and its Word-exported PDF.
Text is typed from the docx (which carries the underlines); formulas/fractions (OMML/MathType objects) were read from the PDF pages;
the 22 drawn answers are cut from the PDF by crop_nyjc24_p3_answers.py (red ticks whited out; NYJC_H2_P3_Q<n>_ans-<slot>_2024.png).

Run from the repo root:
    python3 ingest/build_nyjc24_p3_answers.py <outdir> <questions_dir>
(<questions_dir> = the folder holding questions.json from build_nyjc24_p3.py; the worked-solution labels must be exactly the
question parts that carry a mark badge.)

Conventions as build_nyjc24_p2_answers.py (div.worked-solution > div.part > span.lab + div.body; span.ans with <u> on the school's
underlined keywords; img.ws-fig[data-asset]; table.cmp; span.frac). Red marking notes kept as p.mark-note ("[n]" -> "n mark(s)");
bare [n] ticks, "[Total: 20]" and the green examiner "Comments" row at 1(c)(ii) dropped. Green remarks kept as span.note.
Q1(a)(ii) and Q1(b)(ii) carry inline structures; Q3(d)(i) carries two figures introduced by "Fig. 3.2" / "Fig. 3.3" (added, the snips
have no captions); the Q5(e)(ii) snip keeps the school's blue orbital labels (they point at the drawing) and its red notes are typed.

SPELLING / GRAMMAR FIXES (standing ruling; veto-able):
  1(a)(vi) none; 1(b)(i) "no reduction occur" -> "occurs"; 1(c)(i) "polymersiation" -> "polymerisation" (ruled);
  1(a)(v) red note "CH3CHCOOH" -> "CH2CHCOOH" (acrylic acid; ruled);
  3(a)     "simple molecular lattice structure" -> "simple molecular structure"; 3(b)(ii) "This caused" -> "This causes";
  4(b)(ii) "2 aminoethanol" -> "2-aminoethanol"; 4(c)(iii) "light energy is absorbed" kept; 5(a)(ii) "This resulted in" -> "This results in";
  5(d)(i)  "consists 2 lone pairs" -> "consists of 2 lone pairs".
SCHOOL ERRORS:
  3(d)(ii) "Fig. 1.2" / "Fig. 1.3" -> "Fig. 3.2" / "Fig. 3.3" (corrected; ruled).
  3(c)(iv) the school's graph carries a stray caption "Fig. 1.1" -> whited out of the snip.
Left as printed (flagged, unruled): 2(e)(ii) the KI test says "the Fe2+ will be oxidised to Fe3+, and Fe3+ will reduce iodide ions"
  although no iron is present in that test (the peroxide oxidises iodide directly).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "NYJC_H2_P3", 2024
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
CL = "Cl"
# ------------------------------------------------------------------ Q1
W[1] = [
 PART("(a)(i)",
      P(A("Pd is able to serve as an electrode as it is a good " + u("electrical conductor") + " due to " + u("presence of delocalised valence electrons which can act as charge carriers") + ".")),
      P(A("Pd is able to serve as a (heterogeneous) catalyst as it is a transition metal which " + u("contains partially filled (4)d subshell/orbitals") +
          " which can accept electrons from the reactant molecule / are able to form weak temporary bonds with reactant molecules during adsorption."))),
 PART("(a)(ii)",
      P(A("[R] Cathode (+ve): O" + sub(2) + " + 4H" + sup("+") + " + 4e" + ARROW + "2 " + H2O)),
      P(A("[O] Anode (" + M + "ve): ") + IMG_INLINE(1, "aii") + A(" + 2" + H2O + ARROW) + IMG_INLINE(1, "aii2") + A(" + 6H" + sup("+") + " + 6e")),
      P(A("OR CH" + sub(2) + "CHCH" + sub(3) + " + 2" + H2O + ARROW + "CH" + sub(2) + "CHCOOH + 6H" + sup("+") + " + 6e")),
      N("ecf 1 mark for equations if mixed up cathode and anode. BOD for C" + sub(3) + "H" + sub(6) + "."),
      N("1 mark for correct polarity. No ecf.")),
 PART("(a)(iii)",
      P(A(i("E") + sub("cell") + " = " + i("E") + sub("[R]") + " " + M + " " + i("E") + sub("[O]") + " = " + i("E") + "(O" + sub(2) + "/" + H2O + ") " + M + " " + i("E") + "(acrylic acid/propene)")),
      P(A("+0.70 = +1.23 " + M + " " + i("E") + "(acrylic acid/propene)")),
      P(A(i("E") + "(acrylic acid/propene) = +1.23 " + M + " 0.70 = +0.53 V"))),
 PART("(a)(iv)",
      P(A("Electrons transferred when 3 moles O" + sub(2) + " or 2 moles propene is reacted = 12"), " ", NI("ecf (ii)")),
      P(A("ΔG = " + M + " " + i("nFE") + sub("cell") + " = " + M + " (12)(96500)(+0.70) = " + M + "810600 J mol" + sup(M + "1"))),
      N("1 mark for sign and units for both (iii) and (iv).")),
 PART("(a)(v)",
      P(A("If pH is increased, " + u("[H" + sup("+") + "] decreases") + ",")),
      P(A(u("position of equilibrium of O" + sub(2) + " + 4H" + sup("+") + " + 4e" + EQ + "2 " + H2O + " shifts left") + " to produce more H" + sup("+") +
          " i.e. oxidation is more favoured")),
      P(A(u(i("E") + "(O" + sub(2) + "/" + H2O + ") becomes less positive."))),
      P(A("Since " + u("overall equation doesn’t contain H" + sup("+") + " on either side") + ", it will not be affected by changes in [H" + sup("+") + "] hence " +
          u(i("E") + sub("cell") + " remains unchanged") + ".")),
      P(A("Or")),
      P(A("Similarly, " + u(i("E") + "(acrylic acid/propene) becomes less positive") + " as POE of CH" + sub(2) + "CHCOOH + 6H" + sup("+") + " + 6e" + EQ +
          "CH" + sub(2) + "CHCH" + sub(3) + " + 2" + H2O + " shifts left when [H" + sup("+") + "] decreases.")),
      P(A(u(i("E") + sub("cell") + " = " + i("E") + "(O" + sub(2) + "/" + H2O + ") " + M + " " + i("E") + "(acrylic acid/propene)") + ". " +
          u("The effect on " + i("E") + "(O" + sub(2) + "/" + H2O + ") and " + i("E") + "(acrylic acid/propene) cancels out") + " " +
          u("as there are equal number of H" + sup("+") + " on either side of the overall equation") + ".")),
      N("Accept also if student recognises equal H" + sup("+") + " on either side of the overall equation AND CH" + sub(2) + "CHCOOH may react with OH" + sup(M) +
        " at higher pH hence POE of overall equation shifts right and " + i("E") + sub("cell") + " becomes more positive.")),
 PART("(a)(vi)",
      P(A("P" + sub(4) + "O" + sub(10) + " + 12 OH" + sup(M) + ARROW + "4 PO" + sub(4) + sup("3" + M) + " + 6 " + H2O), " ",
        NI("Note SiO" + sub(2) + " reacts only with " + u("conc") + " alkali."))),
 PART("(b)(i)",
      P(A(u("NaBH" + sub(4) + " is a weaker reducing agent") + " than LiAlH" + sub(4) + " as the " +
          u("B" + BOND + "H bond is shorter hence stronger than Al" + BOND + "H bond hence less easily broken") + " to form H" + sup(M) + " nucleophile OR " +
          u("B is more electronegative than Al hence B" + BOND + "H bond is less polar and H" + sup(M) + " nucleophile is formed less readily") +
          " hence no reduction occurs with NaBH" + sub(4) + ".")),
      P(A(u("LiAlH" + sub(4) + " supplies the H" + sup(M) + " nucleophile") + " which is able to " + u("attack the electron deficient carboxylic acid carbon") +
          " to reduce it to a primary alcohol. H" + sup(M) + " nucleophile does not reduce alkene as C=C bonds are non-polar / they are repelled by electron rich C=C.")),
      P(A("H" + sub(2) + " with Ni catalyst is able to reduce alkene as " +
          u("alkenes and hydrogen molecules can be adsorbed onto active sites of Ni catalyst for heterogeneous catalysis") + " to take place."))),
 PART("(b)(ii)",
      P(A("In ") + IMG_INLINE(1, "bii") + A(", the p orbital of oxygen overlaps with both the π electron cloud/orbital of the C=O and C=C bonds. "
          "This further disperses the negative charge, stabilising the conjugate base to a greater extent, making acrylic acid a stronger acid (with a lower p" + i("K") + sub("a") + ")."))),
 PART("(b)(iii)",
      IMG(1, "biii"),
      P(A("Test: I" + sub(2) + "(aq), NaOH(aq), warm")),
      P(A("CH" + sub(3) + "COOCH" + sub(3) + ": no yellow ppt formed. HCOOCH" + sub(2) + "CH" + sub(3) + ": yellow ppt formed.")),
      N("1 mark for both esters."),
      N("1 mark for a suitable test (note KMnO" + sub(4) + " cannot be used as both methanol and methanoic acid will form CO" + sub(2) + " but we can BOD/ecf observations)."),
      N("1 mark for observation.")),
 PART("(c)(i)",
      P(A(u("Addition polymerisation") + " as the " + u("monomer/acrylic acid") + " contains an " + u("unsaturated C=C/alkene") + " which becomes saturated in the polymer.")),
      N("Accept also it is not condensation polymerisation as there is no small molecule formed as a side product alongside the polymer.")),
 PART("(c)(ii)",
      P(A("At pH > 6 (above p" + i("K") + sub("a") + " of acrylic acid), most of the COOH groups on PAA are " + u("deprotonated to form COO" + sup(M)) + ". The " +
          u("negative charges on the chain") + " are in close proximity and they " + u("repel each other") + ", causing the chain to spread out.")),
      N("Accept also hydrogen bonds are broken.")),
]
# ------------------------------------------------------------------ Q2
W[2] = [
 PART("(a)(i)",
      P(A("Electronegativity of an atom is a measure of its ability to attract the bonding/shared pair of electrons (or electron density) in a covalent bond towards itself."))),
 PART("(a)(ii)",
      P(A("Down a group, atomic radius increases / there are more electron shells between the nucleus and the outer shell electrons,")),
      P(A("so there is less attraction by the nucleus for the bonding/shared electrons.")),
      N("Do not award “nuclear charge decreases” / reference to ions / ionic radius.")),
 PART("(b)(i)",
      P(A("n(S" + sub(7) + ") = " + frac(frac("0.76", "100") + " × 1.00", "7 × 32.1"))),
      P(A("= " + frac("0.0076", "224.7"))),
      P(A("= 3.38 × 10" + sup(M + "5") + " mol")),
      P(A("n(S" + sub(8) + ") = " + frac(frac("98.92", "100") + " × 1.00", "8 × 32.1"))),
      P(A("= " + frac("0.9892", "256.8"))),
      P(A("= 3.85 × 10" + sup(M + "3") + " mol"))),
 PART("(b)(ii)",
      P(A(i("K") + sub("c") + " = " + frac("[S" + sub(8) + "]" + sup(7), "[S" + sub(7) + "]" + sup(8)))),
      P(A("= " + frac("(3.85 × 10" + sup(M + "3") + ")" + sup(7), "(3.38 × 10" + sup(M + "5") + ")" + sup(8)))),
      P(A("= 7.36 × 10" + sup(18) + " mol" + sup(M + "1") + " dm" + sup(3)), " ", NI("(ecf from (b)(i))"))),
 PART("(b)(iii)",
      P(A("By Le Chatelier’s Principle, the " + u("equilibrium will shift right") + " where there are " + u("less gas particles") + ", so as " + u("to decrease the pressure") +
          " of the system. Hence the mixture will " + u("consist of more S" + sub(8)) + ".")),
      P(A(i("K") + sub("c") + " remains the same as temperature remains constant.")),
      N("The equation 8S" + sub(7) + "(g) " + EQ + " 7S" + sub(8) + "(g) is not necessary for the mark to be awarded.")),
 PART("(c)(i)",
      P(A("The energy required to break " + u("1 mole of covalent bonds between 2 sulfur atoms") + " in a " + u("gaseous S" + sub(8) + " molecule") + "."))),
 PART("(c)(ii)",
      P(A("Enthalpy change of reaction = (8 × 7 × 260.0) " + M + " (7 × 8 × 263.3)")),
      P(A("= 14560 " + M + " 14744.8")),
      P(A("= " + M + "185 kJ mol" + sup(M + "1")))),
 PART("(c)(iii)",
      P(A("ΔG = " + M + i("RT") + " ln " + i("K") + sub("c"))),
      P(A("= " + M + "8.31 × 369 × ln(7.36 × 10" + sup(18) + ")")),
      P(A("= " + M + "1.33 × 10" + sup(5) + " J mol" + sup(M + "1")), " ", NI("(correct value + units for the mark to be awarded)")),
      P(A("ΔG = ΔH " + M + " TΔS")),
      P(A("ΔS = (ΔH " + M + " ΔG)/T")),
      P(A("= " + frac(M + "185 × 10" + sup(3) + " " + M + " (" + M + "1.33 × 10" + sup(5) + ")", "369"))),
      P(A("= " + M + "141 J mol" + sup(M + "1") + " K" + sup(M + "1")), " ", NI("(correct value + units for the mark to be awarded)"))),
 PART("(d)(i)", IMG(2, "di"),
      N("2 marks for all 3 equations with correct half arrows."),
      N("1 mark for any 1 equation with correct half arrows.")),
 PART("(d)(ii)", IMG(2, "dii"),
      N("Row 1: 1 mark for both correct. Row 2: 1 mark for the carbon centred radical, 1 mark for the hydroperoxide."),
      N("More stable 2°  radical should be formed.")),
 PART("(e)(i)",
      P(A("The peroxides act as an " + u("oxidising agent") + ", the oxidation number of iron increases from +2 in FeSO" + sub(4) + " to +3 in [Fe(" + H2O + ")" + sub(5) + "SCN]" + sup("2+") + "."))),
 PART("(e)(ii)",
      P(A("Shaking the sample with an acidified aqueous solution of potassium iodide / KI(aq). Add CCl" + sub(4) + " (or any other organic solvent).")),
      P(A("If peroxides are present, the Fe" + sup("2+") + " will be oxidised to Fe" + sup("3+") + ", and Fe" + sup("3+") + " will reduce iodide ions to iodine. The CCl" + sub(4) + " solution will hence turn purple."))),
]
# ------------------------------------------------------------------ Q3
W[3] = [
 PART("(a)", IMG(3, "a"),
      P("Graph with appropriate labelling of the axis"),
      P("Shape of the graph should be similar to what is described and explained below."),
      P(A("Group 15 hydrides have simple molecular structure.")),
      P(A("Down the group from PH" + sub(3) + " to SbH" + sub(3) + ", the increase in number of electrons per molecule makes the molecule more polarisable and so "
          "instantaneous dipole" + BOND + "induced dipole, id" + BOND + "id forces between molecules become stronger. More energy is required to overcome the increasingly stronger id" + BOND + "id forces and boiling point increases.")),
      P(A("More energy is needed to break the stronger hydrogen bonds between NH" + sub(3) + " molecules than the weaker instantaneous dipole" + BOND + "induced dipole, id" + BOND + "id forces between PH" + sub(3) +
          " molecules, between AsH" + sub(3) + " molecules and between SbH" + sub(3) + " molecules.")),
      P(A("Hence the boiling point of NH" + sub(3) + " is much higher compared to the hydrides in its group.")),
      N("9 points – 4 marks; 6" + BOND + "8 points – 3 marks; 3" + BOND + "5 points – 2 marks; 2 points – 1 mark.")),
 PART("(b)(i)", IMG(3, "bi")),
 PART("(b)(ii)",
      P(A("The electronegativity of the central atom decreases from nitrogen to arsenic.")),
      P(A("As the less electronegative central atom tends to draw electron density of the bond-pair less towards itself, repulsion between bond pairs is increased by a decrease in the "
          "electronegativity of the central atom. This causes the bond pair of electrons to be further from the nucleus and exert less repulsion, causing the bond angle to be smaller."))),
 PART("(c)(i)", IMG(3, "ci"),
      P(A("CH" + sub(3) + "AsO(OH)" + sub(2) + " + " + H2O + EQ + "CH" + sub(3) + "AsO(OH)O" + sup(M) + " + H" + sub(3) + "O" + sup("+")), " ", NI("(" + i("K") + sub("a1") + ")")),
      P(A(i("K") + sub("a1") + " = " + frac("[CH" + sub(3) + "AsO(OH)O" + sup(M) + "][H" + sub(3) + "O" + sup("+") + "]", "[CH" + sub(3) + "AsO(OH)" + sub(2) + "]"))),
      P(A("Ratio of " + frac("[CH" + sub(3) + "AsO(OH)" + sub(2) + "]", "[CH" + sub(3) + "AsO(OH)O" + sup(M) + "]") + " = " + frac("[H" + sub(3) + "O" + sup("+") + "]", i("K") + sub("a1")))),
      P(A("% of CH" + sub(3) + "AsO(OH)" + sub(2) + " present at pH 7")),
      P(A("= " + frac("[H" + sub(3) + "O" + sup("+") + "]", "[H" + sub(3) + "O" + sup("+") + "] + " + i("K") + sub("a1")) + " × 100 = " +
          frac("10" + sup(M + "7"), "10" + sup(M + "7") + " + 10" + sup(M + "4.1")) + " × 100 = 0.126 %"))),
 PART("(c)(ii)",
      P(A("[H" + sup("+") + "] = √(10" + sup(M + "4.1") + " × 0.10) = 2.818 × 10" + sup(M + "3") + " mol dm" + sup(M + "3"))),
      P(A("pH = " + M + " lg 2.818 × 10" + sup(M + "3") + " = 2.55"))),
 PART("(c)(iii)",
      P(A("At 5 cm" + sup(3) + ", 1" + sup("st") + " maximum buffering capacity point where pH = p" + i("K") + sub(1) + " = 4.1")),
      P(A("At 10 cm" + sup(3) + ", 1" + sup("st") + " equivalence point, solution contains CH" + sub(3) + "AsO(OH)O" + sup(M) + " which is an (overall) acidic salt with p" + i("K") + sub("a") + " = p" + i("K") + sub(2)), " ",
        NI("(CH" + sub(3) + "AsO(OH)O" + sup(M) + " is amphoteric with p" + i("K") + sub("b") + " = 14 " + M + " 4.1 = 9.9 and p" + i("K") + sub("a") + " = 8.7; since its p" + i("K") + sub("a") + " < p" + i("K") + sub("b") + ", hence it is more likely to act as an acid)")),
      P(A("CH" + sub(3) + "AsO(OH)O" + sup(M) + " + " + H2O + EQ + "CH" + sub(3) + "AsO" + sub(3) + sup("2" + M) + " + H" + sub(3) + "O" + sup("+") + "   p" + i("K") + sub(2))),
      P(A("[CH" + sub(3) + "AsO(OH)O" + sup(M) + "] = " + frac(frac("10", "1000") + " × 0.10", frac("20", "1000")) + " = 0.05 mol dm" + sup(M + "3"))),
      P(A("pH = " + M + "lg √(0.05 × 10" + sup(M + "8.7") + ") = 5.00")),
      P(A("At 15 cm" + sup(3) + ", 2" + sup("nd") + " maximum buffering capacity point, pH = p" + i("K") + sub(2) + " = 8.7")),
      P(A("At 20 cm" + sup(3) + ", 2" + sup("nd") + " equivalence point, solution contains CH" + sub(3) + "AsO" + sub(3) + sup("2" + M) + " which is a basic salt with p" + i("K") + sub("b") + " = 14 " + M + " p" + i("K") + sub(2))),
      P(A("[CH" + sub(3) + "AsO" + sub(3) + sup("2" + M) + "] = " + frac(frac("10", "1000") + " × 0.10", frac("30", "1000")) + " = 0.03333 mol dm" + sup(M + "3"))),
      P(A("pOH = " + M + "lg √(0.03333 × 10" + sup(M + "(14" + M + "8.7)") + ") = 3.388")),
      P(A("pH = 14 " + M + " 3.388 = 10.61")),
      P(A("At 25 cm" + sup(3) + ", solution contains 5 cm" + sup(3) + " excess NaOH")),
      P(A("pH of the solution = pH of the excess 5 cm" + sup(3) + " of NaOH")),
      P(A("[OH" + sup(M) + "] = conc. of the 5 cm" + sup(3) + " of excess NaOH in a total solution volume of 35 cm" + sup(3))),
      P(A("= " + frac(frac("5", "1000") + " × 0.10", frac("35", "1000")) + " = 0.01428 mol dm" + sup(M + "3"))),
      P(A("pH = 14 " + M + " pOH = 14 " + M + " (" + M + "lg 0.01428) = 12.15")),
      N("1 mark for each of the 5 additions (5 cm" + sup(3) + ", 10 cm" + sup(3) + ", 15 cm" + sup(3) + ", 20 cm" + sup(3) + ", 25 cm" + sup(3) + ").")),
 PART("(c)(iv)", IMG(3, "civ"),
      N("1 mark for correct shape of the curve at various key points: curve starts at pH = 2.55 with a sharp increase before flattening off due to formation of buffer, "
        "likewise for the approach to the 2" + sup("nd") + " equivalence point.")),
 PART("(d)(i)",
      P("Fig. 3.2"), IMG(3, "di"),
      P("Fig. 3.3"), IMG(3, "di2"),
      N("1 mark each.")),
 PART("(d)(ii)",
      P(A("In Fig. 3.2, A acts as a Brønsted-Lowry acid.")),
      P(A("In Fig. 3.3, A acts as an electrophile."))),
]
# ------------------------------------------------------------------ Q4
W[4] = [
 PART("(a)", IMG(4, "a"),
      N("1 mark for two correct structures."),
      N("2 marks for two pairs of enantiomers drawn as mirror images.")),
 PART("(b)(i)", IMG(4, "bi"),
      N("1 mark for correct curly arrows, lone pairs of electrons, charges and partial charges."),
      N("1 mark for correct intermediate.")),
 PART("(b)(ii)",
      P(A("E:")), IMG(4, "bii"),
      P(A("(alternatively:)")), IMG(4, "bii2"),
      P("Explanation (not required): There is a lone pair on the nitrogen atom / oxygen atom of 2-aminoethanol, this allows it to act as a nucleophile to attack the electron deficient carbon atom of oxirane, forming compound E."),
      P(A("Its formation can be minimised by increasing the concentration of NH" + sub(3) + " / " + u("excess NH" + sub(3) + " / limited oxirane") + "."))),
 PART("(c)(i)",
      P(A("The " + u("d" + sub("x2" + M + "y2") + " and d" + sub("z2") + " orbitals have lobes directed along the x, y, and z axes") + " pointing toward the approaching ligands while " +
          u("d" + sub("xy") + ", d" + sub("yz") + " and d" + sub("xz") + " orbitals have lobes that are directed between the axes") + " along which the ligands approach.")),
      P(A("Hence, " + u("electrons in the d" + sub("x2" + M + "y2") + " and d" + sub("z2") + " orbitals experience stronger repulsions") +
          " from the lone pair of electrons in the ligands than those in the d" + sub("xy") + ", d" + sub("xz") + " and d" + sub("yz") + " orbitals.")),
      P(A("Therefore, " + u("d" + sub("x2" + M + "y2") + " and d" + sub("z2")) + " will be the " + u("higher energy") + " d-orbitals, while " +
          u("d" + sub("xy") + ", d" + sub("xz") + " and d" + sub("yz")) + " will be the " + u("lower energy") + " d-orbitals."))),
 PART("(c)(ii)",
      P(A("Cu" + sup("2+") + ": 1s" + sup(2) + " 2s" + sup(2) + " 2p" + sup(6) + " 3s" + sup(2) + " 3p" + sup(6) + " 3d" + sup(9))),
      P(A("Cu" + sup("+") + ": 1s" + sup(2) + " 2s" + sup(2) + " 2p" + sup(6) + " 3s" + sup(2) + " 3p" + sup(6) + " 3d" + sup(10)))),
 PART("(c)(iii)",
      P(A(u("Cu" + sup("+")) + " salt is white or colourless because its " + u("d orbitals are fully filled") + ", and d-d transitions are not possible. " +
          u("Cu" + sup("2+")) + " salt is coloured because its " + u("d orbitals are partially filled."))),
      P(A("The presence of " + u("ligands causes the energy level of the five 3d orbitals to be split into two different levels") + ".")),
      P(A("The energy difference, " + u("ΔE") + ", corresponds to wavelengths in the " + u("visible spectrum") + ".")),
      P(A("When " + u("light energy is absorbed") + " by the substance, " + u("an electron is promoted from a d orbital of lower energy to one of higher energy") + ". This is not possible for Cu" + sup("+") + ".")),
      P(A("Unabsorbed wavelengths are transmitted and the " + u("colour of the complex is complementary to the colour absorbed") + ".")),
      N("3 marks: 5 points; 2 marks: 3 to 4 points; 1 mark: 1 to 2 points.")),
 PART("(c)(iv)",
      P(A("The " + u("electronic configuration of Cu" + sup("2+") + " and Mn" + sup("3+") + " is different") + ", thus the extent of repulsion between the ligands and the electrons around the metal centre is different, "
          "resulting in an " + u("energy gap") + ", ΔE, of a " + u("different magnitude") + ". This implies that the " + u("light absorbed") + " by the manganese complex is " + u("different") +
          " from the light absorbed by the copper complex, thus the complement colour observed for each complex will be different."))),
 PART("(d)(i)", P("(Cycle optional)"), IMG(4, "di"),
      P(A("ΔH" + STD + " = ΔH" + sub("f") + STD + " (products) " + M + " ΔH" + sub("f") + STD + " (reactants)")),
      P(A("= (" + M + "157.3) + 2(+33.2) " + M + " (" + M + "302.9) = +212 kJ mol" + sup(M + "1")))),
 PART("(d)(ii)",
      P(A("ΔS" + STD + " = S" + STD + " (products) " + M + " S" + STD + " (reactants)")),
      P(A("= 92.4 + ½ (205.2) " + M + " 2(42.6) = +109.8 J mol" + sup(M + "1") + " K" + sup(M + "1") + " = +110 J mol" + sup(M + "1") + " K" + sup(M + "1"))),
      P(A("Given that " + u("ΔH" + STD + " is positive") + " and " + u("ΔS" + STD + " is positive") + ", using ΔG" + STD + " = ΔH" + STD + " " + M + " TΔS" + STD + ", when " + u("high temperature") + " is used, " +
          u("the magnitude of TΔS" + STD + " is greater than the magnitude of ΔH" + STD) + ", " + u("ΔG" + STD + " becomes negative") + " and the reaction is " + u("spontaneous") + ". "
          "Thus, high temperature favours the formation of Cu" + sub(2) + "O."))),
 PART("(e)", IMG(4, "e")),
]
# ------------------------------------------------------------------ Q5
W[5] = [
 PART("(a)(i)",
      P(A("Lewis bases are electron pair donors.")),
      P(A("Example: CH" + sub(3) + "CH" + sub(2) + "NH" + sub(2) + " + H" + sup("+") + ARROW + "CH" + sub(3) + "CH" + sub(2) + "NH" + sub(3) + sup("+"))),
      N("Do not accept NH" + sub(3) + ".")),
 PART("(a)(ii)",
      P(A("Increasing basicity: methylamine, dimethylamine, trimethylamine")),
      P(A("There are 3 electron-donating methyl groups in trimethylamine (tertiary amine), 2 electron-donating methyl groups in dimethylamine (secondary amine) and 1 electron-donating methyl group "
          "in methylamine (primary amine). As the " + u("number of electron-donating groups") + " present " + u("increases") + ", the electron density on N atom increases. "
          "This results in " + u("increasing availability of the lone pair of electrons for donation") + " to an empty orbital."))),
 PART("(b)(i)",
      P(A(i("K") + sub("b") + " = " + frac("[NH" + sub(3) + sup("+") + "OH][OH" + sup(M) + "]", "[NH" + sub(2) + "OH]")))),
 PART("(b)(ii)",
      P(A("Increasing basicity: phenylamine, hydroxylamine, ammonia, ethylamine")),
      P(A("CH" + sub(3) + "CH" + sub(2) + "NH" + sub(2) + " is a stronger base than NH" + sub(3) + ".")),
      P(A("In CH" + sub(3) + "CH" + sub(2) + "NH" + sub(2) + ", the electron-donating CH" + sub(3) + "CH" + sub(2) + BOND + " group increases the electron density on the N atom. "
          "Hence, lone pair of electrons on N atom is more available than the lone pair of electrons on N atom in NH" + sub(3) + " for dative bonding with H" + sup("+") + ".")),
      P(A("Phenylamine is a weaker base than NH" + sub(3) + ".")),
      P(A("In phenylamine, the p-orbital of the N atom overlaps with the π orbital of the benzene ring, resulting in the delocalisation of the lone pair of electrons on N atom into the benzene ring "
          "thus decreasing its availability for dative bonding with H" + sup("+") + ".")),
      P(A("Hydroxylamine is a weaker base than ammonia.")),
      P(A("The presence of electron-withdrawing " + BOND + "OH group will further decrease the electron density on N atom. So the lone pair of electrons on N atom is less available for dative bonding with H" + sup("+") +
          ". Hence hydroxylamine is less basic than ammonia.")),
      P(A("Phenylamine is a weaker base than hydroxylamine.")),
      P(A("The delocalisation of electrons in phenylamine is more significant compared to the electron-withdrawing " + BOND + "OH group in hydroxylamine. "
          "Hence the lone pair of electrons on N atom in phenylamine is less available for dative bonding with H" + sup("+") + "."))),
 PART("(c)", IMG(5, "c"),
      P(A("R = benzene ring, R’ = CH" + sub(3))),
      P(A("Nucleophilic substitution"))),
 PART("(d)(i)",
      P(A("Bidentate ligand consists of " + u("2 lone pairs of electrons") + " to form " + u("2 dative bonds") + " with central metal atom/ion to form complex."))),
 PART("(d)(ii)", IMG(5, "dii"),
      P(A(u("Ligand exchange") + " where H" + sub(2) + "O ligands are replaced by benzohydroxamate anion.")),
      P(A("[Fe(" + H2O + ")" + sub(6) + "]" + sup("3+") + " + 3C" + sub(6) + "H" + sub(5) + "CONHO" + sup(M) + EQ + "[Fe(C" + sub(6) + "H" + sub(5) + "CONHO)" + sub(3) + "] + 6" + H2O))),
 PART("(e)(i)", IMG(5, "ei"),
      N("Each step 1 mark × 3.")),
 PART("(e)(ii)", IMG(5, "eii"),
      N("Correct identification of orbitals for H, N, C and O. 1 mark."),
      N("Type of orbital overlap and bonds formed. 1 mark.")),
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
