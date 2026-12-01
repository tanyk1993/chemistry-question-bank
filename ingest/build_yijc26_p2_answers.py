"""Hand transcription of the YIJC 2026 H2 Prelim Paper 2 (9476/02) worked solutions (24-page Word-exported PDF + docx twin; the
solutions are the question paper with the answers typed/drawn into bordered boxes: blue = answer, bold blue = the school's mark
keywords, red = [n] ticks and marking notes) -> worked_solutions.json + answer_assets.json (feeds gen_answers_migration.py
--type structured). The 14 drawn answers are snipped from the Word PDF by crop_yijc26_p2_answers.py.

Run from the repo root:
    python3 -I ingest/build_yijc26_p2_answers.py <outdir> <questions_dir>
(<questions_dir> = the folder holding questions.json from build_yijc26_p2.py; the worked-solution labels must be exactly the
question parts that carry a mark badge.)

Conventions (claude/style-guide.md SS6): div.worked-solution > div.part > (span.lab + div.body); answers in span.ans with <u> on the
school's BOLD keywords (this paper bolds, not underlines, its mark words); figures are bare img.ws-fig[data-asset]
(YIJC_H2_P2_Q<n>_ans-<slot>_2026.png); tables are table.cmp; the school's red marking notes are kept as p.mark-note.
Dropped: the [n] / tick marks and the "[Total: n]" lines.

FIXES made to the school's answers (listed to the user; veto-able):
  1(a)      "much lesser" / "lesser than" -> "much smaller" / "smaller than";
  1(d)(ii)  "Amount of iodide reacted with S2O3 2-" -> "iodine" (user ruled);
  1(d)(iii) "lt was" -> "It was";
  4(d)(ii)  "0.10 mol1 dm-3" -> "0.10 mol dm-3" (user ruled);  "(given in qns)" -> "(given in question)";
  4(b)(iii) "unhybridized" -> "unhybridised";  4(b)(iii) "pi electron cloud" -> "π electron cloud";  "(six)  electrons" -> "(six) π electrons";
  4(d)(iii) "favoring" -> "favouring";
  5(d)(iii) "This result in an decrease" -> "This results in a decrease", "decrease" -> "decreases";
  6(c)(ii)  "shift" -> "shifts", "become" -> "becomes", "hydrogen carbonate" kept.
5(a)(iii): the school's red note ("both given deltaH or overall deltaH: -392 kJ mol-1 labelled correctly") is kept as the marker's
note, no values are added to the drawn diagram (user ruled: either label the overall dH or the individual-step dH).
5(d)(i): the school's "10^-13" is a text-extraction artefact only; typed as 8.2 x 10^-13 / 2.37 x 10^-9.
Not changed, flagged: 6(c)(i) 1.10e-9 / 10^-6.88 = 0.00834 (school prints 0.00833).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "YIJC_H2_P2", 2026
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
ARROW = " → "
RARR = "⇌"
STD = sup('<span class="pl-sym">⦵</span>')
MDM = "mol dm" + sup(M + "3")
KJ = "kJ mol" + sup(M + "1")
def T(m, e):
    """m x 10^e with a real minus for negative e"""
    s = ("%s" % e).replace("-", M)
    return "%s × 10%s" % (m, sup(s))
def iso(a, sym, ch=""): return sup(a) + sym + (sup(ch) if ch else "")

ASSETS = []
def _path(qn, slot): return "%s_Q%d_ans-%s_%d.png" % (PFX, qn, slot, YEAR)
def IMG(qn, slot):
    ASSETS.append((qn, slot))
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % _path(qn, slot)

FE2, FE3, O2M = iso(56, "Fe", "2+"), iso(56, "Fe", "3+"), iso(16, "O", "2" + M)
W = {}
# ------------------------------------------------------------------ Q1
W[1] = [
 PART("(a)",
      P(A("O" + sup("2" + M) + " will be deflected the most to the positive plate.")),
      P(A("Both " + FE2 + " and " + FE3 + " ions will be deflected to the negative plate.")),
      P(A("The angle of deflection for " + FE3 + " will be much smaller than the angle of deflection for " + O2M + " and the angle of deflection for " +
          FE2 + " will be smaller than the angle of deflection for " + FE3 + ".")),
      N("correct direction of deflection: anions to positive plate, cations to negative plate"),
      N("correct angle of deflection: " + O2M + " > " + FE3 + " > " + FE2)),
 PART("(b)",
      P(A(i("A") + sub("r") + " = " + frac("53.94 × 2.38 + 55.93 × 37.62", "2.38 + 37.62"))),
      P(A("= 55.812 = 55.81 (4 s.f.)")),
      N("correct answer to 4 s.f.")),
 PART("(c)",
      P(A("Both oxides have a " + u("giant ionic structure") + " with strong " + u("electrostatic forces of attraction between oppositely charged iron cations and oxide anions") + ".")),
      P(A("Fe" + sup("3+") + " has a " + u("higher charge") + " and smaller cationic radius than Fe" + sup("2+") + ", resulting in greater charge and " + u("smaller interionic distance") +
          " between the ions of Fe" + sup("3+") + " and O" + sup("2" + M) + ".")),
      P(A("Hence, " + u("more energy") + " is needed to break the " + u("stronger") + " ionic bonds between Fe" + sup("3+") + " and O" + sup("2" + M) + "."))),
 PART("(d)(i)",
      P(A("Add " + u("starch") + " indicator to the titrant when the solution is (pale/light) yellow to form a blue-black solution as the " + u("colour change") +
          " without starch (from yellow to colourless) is " + u("not distinct/ clear") + ". Or " + u("colour change with starch is more distinct") + ".")),
      P(A("The end-point is reached when the " + u("blue-black solution turns colourless") + "."))),
 PART("(d)(ii)",
      P(A("Amount of S" + sub(2) + "O" + sub(3) + sup("2" + M) + " reacted = (0.0224)(0.0150) = " + T("3.36", -4) + " mol")),
      P(A("Mole ratio of S" + sub(2) + "O" + sub(3) + sup("2" + M) + " : I" + sub(2) + " = 2 : 1")),
      P(A("Amount of iodine reacted with S" + sub(2) + "O" + sub(3) + sup("2" + M) + " = ½ (" + T("3.36", -4) + ") = " + T("1.68", -4) + " mol")),
      P(A("Mole ratio of MnO" + sub(4) + sup(M) + " : I" + sub(2) + " = 2 : 5")),
      P(A("Amount of MnO" + sub(4) + sup(M) + " left = " + frac(2, 5) + " (" + T("1.68", -4) + ") = " + u(T("6.72", -5) + " mol"))),
      P(A("Amount of MnO" + sub(4) + sup(M) + " used initially = (0.050)(0.00500) = " + T("2.50", -4) + " mol")),
      P(A("Amount of MnO" + sub(4) + sup(M) + " reacted with Fe" + sup("2+") + " = " + T("2.50", -4) + " " + M + " " + T("6.72", -5) + " = " + T("1.828", -4) + " = " + u(T("1.83", -4) + " mol")))),
 PART("(d)(iii)",
      P(A("(Using MnO" + sub(4) + sup(M) + " : Fe" + sup("2+") + " = 1 : 5,)")),
      P(A("Amount of Fe" + sup("2+") + " in 25 cm" + sup(3) + " solution = 5 × (" + T("1.828", -4) + ") = " + T("9.14", -4) + " mol")),
      P(A("Amount of Fe" + sup("2+") + " from rust (in 250 cm" + sup(3) + " solution) = 10 × (" + T("9.14", -4) + " mol) = " + u(T("9.14", -3) + " mol"))),
      P(A("Mass of iron after rust removed = (" + T("9.14", -3) + ") × (55.8) = 0.5100 g")),
      P(A("Mass of iron rusted = 1.00 " + M + " 0.5100 = 0.4900 g")),
      P(A("Percentage by mass of iron rusted = " + frac("0.4900", "1.00") + " × 100% = 49.00% = " + u("49.0%"))),
      P(A("It was most likely placed in " + u("moist air") + ".")),
      N("If student uses " + T("2.20", -4) + " mol:"),
      N("Amount of Fe" + sup("2+") + " from rust = 0.011 mol"),
      N("Mass of iron after rust removed = 0.6138 g"),
      N("Mass of iron rusted = 0.3862 g"),
      N("Percentage = 38.6%; moist air")),
]
# ------------------------------------------------------------------ Q2
W[2] = [
 PART("(a)(i)", IMG(2, "ai"),
      N("standard conditions"),
      N("correct gas-ion half-cell and ion-ion half-cell"),
      N("salt bridge, voltmeter")),
 PART("(a)(ii)",
      P(A(i("E") + sub("cell") + STD + " = +1.89 " + M + " (+0.40) = +1.49 V")),
      P(A(DEL + i("G") + STD + " = " + M + i("nFE") + sub("cell") + STD + " = " + M + "(4)(96500)(+1.49) = " + M + "575 140 J mol" + sup(M + "1") + " = " + M + "575 " + KJ)),
      N("Accept answer in J mol" + sup(M + "1"))),
 PART("(b)(i)",
      P(A("A complex consists of a " + u("metal ion or atom") + " surrounded by " + u("ligands") + " bonded to the central ion or atom by " + u("dative bonds") + "."))),
 PART("(b)(ii)", IMG(2, "bii")),
 PART("(c)",
      P(A("The addition of concentrated hydrochloric acid to the pink solution of [Co(H" + sub(2) + "O)" + sub(6) + "]" + sup("2+") + " causes " + u("ligand exchange reaction") +
          ", resulting in a colour change from pink to blue observed.")),
      P(A("[Co(H" + sub(2) + "O)" + sub(6) + "]" + sup("2+") + "(aq) (pink) + 4C" + L + sup(M) + "(aq) " + RARR + " [CoC" + L + sub(4) + "]" + sup("2" + M) + "(aq) (blue) + 6H" + sub(2) + "O(l)")),
      P(A("Addition of H" + sub(2) + "O " + u("dilutes the solution") + "/ decreases concentration of " + u("aqueous species/ions") + ". " +
          u("Position of equilibrium shifts to the left") + " to " + u("increase the concentration of ions") + ", causing the pink colour to be seen again."))),
]
# ------------------------------------------------------------------ Q3
W[3] = [
 PART("(a)",
      P(A(i("pV") + " = " + i("nRT"))),
      P(A(i("pV") + " = " + frac("mass", i("M") + sub("r")) + " " + i("RT"))),
      P(A("(105 × 10" + sup(3) + ")(232 × 10" + sup(M + "6") + ") = " + frac("0.425", i("M") + sub("r")) + " × 8.31 × (127 + 273)")),
      P(A(i("M") + sub("r") + " = 58.0")),
      P(A("Molecular formula = " + u("C" + sub(3) + "H" + sub(6) + "O")))),
 PART("(b)(i)",
      P(A("For constitutional isomerism, the isomers have " + u("same molecular formula but different connectivity") + " of atoms."))),
 PART("(b)(ii)", IMG(3, "bii")),
 PART("(b)(iii)", IMG(3, "biii")),
 PART("(b)(iv)", IMG(3, "biv")),
]
# ------------------------------------------------------------------ Q4
W[4] = [
 PART("(a)",
      P(A("Electrophilic Substitution")),
      P(A("HNO" + sub(3) + " + 2H" + sub(2) + "SO" + sub(4) + " " + RARR + " NO" + sub(2) + sup("+") + " + 2HSO" + sub(4) + sup(M) + " + H" + sub(3) + "O" + sup("+"))),
      IMG(4, "a"),
      N("Correct mechanism name and balanced equation for generation of electrophile."),
      N("Correct step 1 – correct arrow from benzene ring to N of NO" + sub(2) + sup("+") + ", slow step, correct structure of arenium ion"),
      N("Correct step 2 – correct arrow from C" + "–" + "H bond to restore aromaticity, reaction with HSO" + sub(4) + sup(M) +
        ", correct products (nitrobenzene + H" + sub(2) + "SO" + sub(4) + " (catalyst regenerated))")),
 PART("(b)(i)", IMG(4, "bi"),
      N("Label + 3 sets + correct shape = trigonal planar")),
 PART("(b)(ii)", IMG(4, "bii")),
 PART("(b)(iii)",
      P(A("The (unhybridised) 2" + u("p orbitals") + " of the five C and one N in pyridine can " + u("overlap sideways") + " " + u("continuously around the ring") +
          " such that there can be " + u("delocalisation of ") + "(six) " + u("π electrons") + " over the 6 atoms, forming a π electron cloud above and below the plane."))),
 PART("(b)(iv)",
      P(A("The " + u("nitrogen atom in pyridine is electronegative (or electron-withdrawing)") + ", hence it " + u("decreases the electron density in the pyridine ring") +
          ", making it " + u("less susceptible towards electrophiles") + " as compared to benzene."))),
 PART("(b)(v)",
      P(A("The lone pair of electrons on N atom in phenylamine is " + u("delocalised into the benzene ring") + ", hence, they are " + u("less available for donation to H" + sup("+") + "/to accept H" + sup("+")) +
          " as compared to the lone pair of electrons on N atom in pyridine.")),
      P(A("In pyridine, " + u("the lone pair of electrons on N atom in pyridine is in the sp" + sup(2) + " hybrid orbital") + " so it cannot delocalise and is " + u("more available") +
          " for donation to H" + sup("+") + "/to accept H" + sup("+") + "."))),
 PART("(c)(i)", IMG(4, "ci")),
 PART("(c)(ii)", IMG(4, "cii")),
 PART("(c)(iii)", IMG(4, "ciii")),
 PART("(c)(iv)", IMG(4, "civ")),
 PART("(d)(i)",
      P(A(i("K") + sub("c") + " = " + frac("[PC" + L + sub(3) + "][C" + L + sub(2) + "]", "[PC" + L + sub(5) + "]") + " " + MDM))),
 PART("(d)(ii)",
      P(A("Let " + i("y") + " mol be the amount of PC" + L + sub(5) + " added into the system")),
      TBL(["", "PC" + L + sub(5), RARR, "PC" + L + sub(3), "+", "C" + L + sub(2)],
          ["Initial amt / mol", "0.30 + " + i("y"), "", "0.30", "", "0.20"],
          ["Change in amt / mol", M + "0.10", "", "+0.10", "", "+0.10"],
          ["Equilibrium / mol", "0.20 + " + i("y"), "", u("0.40") + " (given in question)", "", "0.30"]),
      P(A(i("K") + sub("c") + " is a constant as temperature remained constant.")),
      P(A("At equilibrium, " + frac("(" + frac("0.40", "2.00") + ")(" + frac("0.30", "2.00") + ")", "(" + frac(i("y") + " + 0.20", "2.00") + ")") + " = 0.10 " + MDM)),
      P(A("(2.00)(0.40)(0.30) = (4)(0.10)(" + i("y") + " + 0.20)")),
      P(A("0.24 = 0.40(" + i("y") + " + 0.20)")),
      P(A(i("y") + " + 0.20 = 0.60")),
      P(A(i("y") + " = " + u("0.400 mol")))),
 PART("(d)(iii)",
      P(A("At a higher temperature, more PC" + L + sub(5) + " has decomposed, indicating that " + u("position of equilibrium") + " has " + u("shifted to the right") + " to " + u("absorb excess heat") +
          " favouring the " + u("endothermic reaction") + ". Hence, the " + u("forward reaction is endothermic") + "."))),
]
# ------------------------------------------------------------------ Q5
W[5] = [
 PART("(a)(i)",
      P(A("Using the formula " + i("E") + " = " + frac(i("hc"), "λ"))),
      P(A("Energy of one photon with wavelength of 280 nm")),
      P(A("= [(" + T("6.63", -34) + " J s) × (" + "3.00 × 10" + sup(8) + " m s" + sup(M + "1") + ")] / (280 × 10" + sup(M + "9") + " m)")),
      P(A("≈ " + T("7.104", -19) + " J")),
      P(A("Energy of 1 mole of photons with wavelength of 280 nm")),
      P(A("= (" + T("7.104", -19) + " J) × (6.02 × 10" + sup(23) + " mol" + sup(M + "1") + ")")),
      P(A("= " + "4.276 × 10" + sup(5) + " J mol" + sup(M + "1") + " = " + u("428 " + KJ))),
      N("Correct substitution and calculation of energy per photon (" + T("7.104", -19) + " J) or correct intermediate value"),
      N("Correct multiplication by Avogadro's constant and conversion to " + KJ + ", giving 428 " + KJ)),
 PART("(a)(ii)",
      P(A("The " + u("energy of UV light") + " (428 " + KJ + ") is " + u("sufficient/large enough to break/overcome") + " the " + u("C–C" + L + " bond") + " energy of " + u("340 " + KJ) +
          " but not sufficient to break the C–F bond (467 " + KJ + ").")),
      N("Quote BE values and compare with energy of UV.")),
 PART("(a)(iii)", IMG(5, "aiii"),
      N("correctly show reactants, products, intermediates in the diagram"),
      N("2 “humps” in the diagram to show 2 steps that are exothermic"),
      N("both " + i("E") + sub("a") + " labelled correctly"),
      N("both given " + DEL + i("H") + "s or overall " + DEL + i("H") + ": " + M + "392 " + KJ + " labelled correctly")),
 PART("(b)(i)",
      P(A("There are " + u("more polar bonds in CF" + sub(3) + "CH" + sub(2) + "F") + " and therefore absorbs more infrared radiation, resulting in higher GWP.")),
      N("Alternative: C–F bonds in CF" + sub(3) + "CH" + sub(2) + "F are more polar than C=O")),
 PART("(b)(ii)",
      P(A(u("Shorter atmospheric lifetime") + " (as shown from the decreasing lifetime of 45 to 12 years from CFC" + L + sub(3) + " to CF" + sub(3) + "CH=CHC" + L + "), " + u("lower GWP") +
          " (as shown from the decreasing GWP of 4750 to 1 from CFC" + L + sub(3) + " to CF" + sub(3) + "CH=CHC" + L + ") as there is " + u("less time in atmosphere to absorb and re-emit heat") + ".")),
      N("Accept: CFC" + L + sub(3) + " has the longest atmospheric lifetime of 45 years and highest GWP of 4750, while CF" + sub(3) + "CH=CHC" + L +
        " has the shortest lifetime of 12 years and lowest GWP of 1, as compounds with longer lifetimes persist longer in the atmosphere, absorbing more infrared radiation.")),
 PART("(c)(i)",
      P(A("1-chloro-3,3,3-trifluoroprop-1-ene")),
      N("accept 1-chloro-3,3,3-trifluoropropene")),
 PART("(c)(ii)",
      N("Any of the points:"),
      N("Valid (one-sided): CF" + sub(3) + "CH=CHC" + L + " has the lowest GWP of 1 or short atmospheric lifetime of 12 years and/or small ODP value."),
      N("Not valid point (one-sided): CF" + sub(3) + "CH=CHC" + L + " has a non-zero ODP of " + T("3.0", -4) + ", meaning it still contributes to ozone depletion"),
      N("Balanced views – 2 marks"),
      P(A("If students provide balanced view with agree/disagree as conclusion: e.g. claim is not fully valid as CF" + sub(3) + "CH=CHC" + L +
          " still contributes to ozone depletion of " + T("3.0", -4) + ", despite having the lowest GWP of 1. Or claim is still valid as CF" + sub(3) + "CH=CHC" + L +
          " having lowest GWP of 1 but a small ODP of " + T("3.0", -4) + ", which is very insignificant in ozone depletion."))),
 PART("(d)(i)",
      P(A(i("k") + "' = " + i("k") + "[•OH] = 2.89 × 10" + sup(3) + " × " + T("8.2", -13) + " = " + T("2.37", -9) + " s" + sup(M + "1"))),
      P(A(i("t") + sub("½") + " = " + frac("ln 2", i("k") + "'") + " = " + frac("0.693", T("2.37", -9)) + " = " + u("2.92 × 10" + sup(8) + " s")))),
 PART("(d)(ii)",
      P(A("Proportion left = (" + frac(1, 2) + ")" + sup(i("n")) + " = 0.2")),
      P(A(i("n") + " = lg(0.2) / lg(½) = 2.3219")),
      P(A("time taken = (2.3219)(2.92 × 10" + sup(8) + ") = " + u("6.78 × 10" + sup(8) + " s"))),
      P(A("Or 80% of reactant broken down happens between 2" + sup("nd") + " – 3" + sup("rd") + " half-life.")),
      N("Answers within the range are accepted, i.e. 5.84 × 10" + sup(8) + " – 8.76 × 10" + sup(8) + " s")),
 PART("(d)(iii)",
      IMG(5, "diii"),
      P(A("When the temperature is decreased from " + i("T") + sub(1) + " to " + i("T") + sub(2) + ",")),
      P(A("• The " + u("average kinetic energy") + " of the particles " + u("decreases") + ".")),
      P(A("• As shown from the graph, there is a " + u("decrease") + " in the " + u("fraction of particles with energy equal to or greater than the activation energy, " + i("E") + sub("a")) +
          " (this is as shown by the " + u("smaller") + " " + u("shaded") + " area at a " + u("lower temperature") + " in the above diagram).")),
      P(A("• This results in a" + u(" decrease in the frequency of effective collisions") + ", hence " + u("rate of reaction decreases") + " and a " + u("smaller rate constant") + ".")),
      N("proper shape of graphs: start from origin for both correctly labelled graphs; at higher T, there is broadening of curve, lower peak and to the right, and curve does not touch x-axis/plateau off"),
      N("correct labels (" + i("E") + sub("a") + ", shading/legend), axes")),
]
# ------------------------------------------------------------------ Q6
CO3 = "CO" + sub(3) + sup("2" + M)
HCO3 = "HCO" + sub(3) + sup(M)
W[6] = [
 PART("(a)",
      P(A("As atmospheric CO" + sub(2) + " levels rise, " + u("more CO" + sub(2) + " dissolves/[CO" + sub(2) + "(aq)] increases") + " in seawater and " +
          u("position of equilibrium for reaction 6.1 shifts to the right") + ", " + u("increasing [H" + sup("+") + "]") + " and [" + HCO3 + "].")),
      P(A("The increase in [H" + sup("+") + "] causes " + u("position of equilibrium for reaction 6.2 to shift to the left") + ".")),
      P(A("This " + u("reduces the increase in [H" + sup("+") + "]") + " or the " + HCO3 + "/" + CO3 + " system acts as a buffer and " + u("resists large decreases in pH") + "."))),
 PART("(b)(i)",
      P(A(i("K") + sub("sp") + " = [Ca" + sup("2+") + "][" + CO3 + "]   units: mol" + sup(2) + " dm" + sup(M + "6")))),
 PART("(b)(ii)",
      P(A(T("3.40", -9) + " = 0.010 × [" + CO3 + "]")),
      P(A("[" + CO3 + "] = " + T("3.40", -9) + " / 0.010 = " + u(T("3.40", -7) + " " + MDM)))),
 PART("(b)(iii)",
      P(A("For condition A, ionic product = (0.010)(" + T("5.0", -7) + ") = " + T("5.0", -9) + " mol" + sup(2) + " dm" + sup(M + "6") + " " + u("> " + i("K") + sub("sp")))),
      P(A("CaCO" + sub(3) + " ppt formed.")),
      P(A("For condition B, ionic product = (0.010)(" + T("2.0", -7) + ") = " + T("2.0", -9) + " mol" + sup(2) + " dm" + sup(M + "6") + " " + u("< " + i("K") + sub("sp")))),
      P(A("No CaCO" + sub(3) + " ppt formed.")),
      P(A(u("Condition A") + " is more suitable for coral growth as " + u("IP > " + i("K") + sub("sp")) + " (precipitation of CaCO" + sub(3) + " can occur).")),
      N("calculate IP"),
      N("correct deduction with ref to " + i("K") + sub("sp"))),
 PART("(c)(i)",
      P(A("reaction 6.2: " + HCO3 + "(aq) " + RARR + " " + CO3 + "(aq) + H" + sup("+") + "(aq), " + i("K") + sub(2) + " = " + T("1.10", -9) + " " + MDM + " at 298 K")),
      P(A(i("K") + sub(2) + " = " + frac("[" + CO3 + "][H" + sup("+") + "]", "[" + HCO3 + "]") + ", " + frac("[" + CO3 + "]", "[" + HCO3 + "]") + " = " + frac(i("K") + sub(2), "[H" + sup("+") + "]"))),
      P(A("At pH 8.06, " + frac("[" + CO3 + "]", "[" + HCO3 + "]") + " = " + frac(T("1.10", -9), "10" + sup(M + "8.06")) + " = " + u("0.126"))),
      N("Alternative: ratio solved using pH = p" + i("K") + sub(2) + " + log([" + CO3 + "]/[" + HCO3 + "]) = 8.958 + log(0.125) = 8.06"),
      P(A("At pH 6.88, " + frac("[" + CO3 + "]", "[" + HCO3 + "]") + " = " + frac(T("1.10", -9), "10" + sup(M + "6.88")) + " = " + u("0.00833")))),
 PART("(c)(ii)",
      P(A("The ratio " + u("decreases") + " from 0.126 to 0.00833.")),
      P(A("This means the proportion of carbonate ions to hydrogen carbonate decreases in acidified seawater/" + u("carbonate is less abundant/ lower [" + CO3 + "]") +
          " relative to hydrogen carbonate under more acidic conditions. Position of equilibrium for reaction 6.3 shifts to the right.")),
      P(A("Hence, " + u("formation of CaCO" + sub(3) + "(s)") + " (which is needed for coral skeletons), becomes " + u("less favourable") + "."))),
]

out = {}
for qn in sorted(W):
    h = '<div class="worked-solution">' + "\n".join(W[qn]) + "</div>"
    assert not re.search(r"\[\d+\]", re.sub(r"<[^>]+>", "", h)), (qn, re.findall(r".{20}\[\d.{10}", h))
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
