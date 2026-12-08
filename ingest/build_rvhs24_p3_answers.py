"""RVHS 2024 H2 P3 (9729/03, 5 structured questions, 100 marks): typed worked solutions + the 11 drawn answers.

SOURCE: "2024 JC 2 H2 Chemistry 9729 Prelim Paper 3 Suggested Solutions" (23-page PDF + docx twin). Text typed from the rendered
pages (the PDF text layer prints the Chemical-font minus / dash / "identical to" as "#" or "%"); the school's underlines are kept;
the 11 drawn answers are cut by crop_rvhs24_p3_answers.py.

Run from the repo root:
    python3 -I ingest/build_rvhs24_p3_answers.py <outdir> <questions_dir>
Writes worked_solutions.json, answer_assets.json.  Conventions as build_rvhs24_p2_answers.py (working lines left-aligned).
DROPPED: the school's "Marker's comments" blocks and the [tick] marks. Short marking notes are kept as p.mark-note.

CORRECTED (flagged to the user, approved with "proceed"):
  1(a)(iii)  the school took the fraction dissociated as 0.34 (0.3377) and got Kc = 0.0664; redone from 10.2 g left: Kc = 0.0650;
  4(c)       the school has an extra "(c)(i)" (definition of activation energy) that matches no question: dropped, and its (ii),
             (iii), (iv) are relabelled (c)(i), (c)(ii), (c)(iii);
  2(c)(iv)   "at 1110 K" -> "at 1100 K";   4(d) H-Cl bond energy +432 -> +431 (Data Booklet).
SPELLING / GRAMMAR FIXES (standing ruling):
  1(a)(iv) "absorb the some of the heat" -> "absorb some of the heat"; 1(b) "is the less basic", "delocalised into the the" ->
  "is less basic", "is delocalised into the"; "electron-withdrawing"; 1(d)(ii) "pump in" -> "pumped in"; 1(d)(iii) "which suggest"
  -> "which suggests"; 4(c)(iii) "known concentration" -> "known concentrations"; 5(a)(iii) "experience" -> "experiences";
  5(b) "values takes" -> "values take"; 5(c)(iii) "and or" -> "and/or", "central atoms" -> "central atom"; 5(d)(ii) "can
  delocalised" -> "can delocalise"; "ECF" written out; "I.P." -> "ionic product"; "LE" -> "lattice energy".
Checked and found correct: 1(d)(i), 2(b)(ii) -2790, 2(c)(iv)-(v), 3(a)(i), 3(b)(i), 3(c)(ii), 3(d), 4(b), 4(c) a = 0.300, 5(a)(ii).
"""
import json
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "RVHS_H2_P3", 2024

MINUS, DELTA = "−", "∆"


def fx(s):
    s = s.replace(" < ", " &lt; ")
    s = re.sub(r"~([^~]*)~", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([^^]*)\^", lambda m: "<sup>%s</sup>" % m.group(1).replace("-", MINUS), s)
    s = s.replace("(l)", '(<i class="el">l</i>)')
    s = s.replace("<->", "⇌").replace("->", "→").replace("@", DELTA)
    s = re.sub(r"Cl(?![a-z])", 'C<i class="el">l</i>', s)
    return s


def fr(n, d):
    return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (fx(n), fx(d))


def u(x):
    return "<u>%s</u>" % x


def b(x):
    return "<b>%s</b>" % x


def A(s):
    """a school answer line (span.ans)"""
    return '<p><span class="ans">%s</span></p>' % fx(s)


def P(s):
    """plain line (the school's 'Or')"""
    return "<p>%s</p>" % fx(s)


def TBL(rows):
    return '<table class="cmp">%s</table>' % "".join(
        "<tr>%s</tr>" % "".join("<td>%s</td>" % fx(c) for c in r) for r in rows)


ASSETS = []     # (question, slot) in per-question DOM order


def _path(qn, slot):
    return "%s_Q%d_ans-%s_%d.png" % (PFX, qn, slot, YEAR)


def IMG(qn, slot):
    ASSETS.append((qn, slot))
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % _path(qn, slot)


def _tidy(h):
    h = re.sub(r"<p>\s*</p>", "", h)
    return "\n".join(l for l in h.split("\n") if l.strip())


def PART(label, *blocks):
    return ('<div class="part"><span class="lab">%s</span><div class="body">%s</div></div>'
            % (label, _tidy("\n".join(blocks))))


STD = '<sup><span class="pl-sym">⦵</span></sup>'
ES = "<i>E</i>" + STD
CXHY = "C~<i>x</i>~H~<i>y</i>~"

def NOTE(s):
    return '<p class="mark-note">%s</p>' % fx(s)


def UL(*items):
    return '<ul class="stmts">%s</ul>' % "".join('<li><span class="ans">%s</span></li>' % fx(x) for x in items)


def RT(x):
    return '<span class="sqrt"><span class="rad">%s</span></span>' % x


def it(x):
    return "<i>%s</i>" % x


KC = "<i>K</i>~c~"
KSP = "<i>K</i>~sp~"
DH, DS, DG = "@<i>H</i>", "@<i>S</i>", "@<i>G</i>"
HR = DH + "~r~"
KJ = "kJ mol^-1^"
MD = "mol dm^-3^"
OR = P("Or")

W = {}
# ------------------------------------------------------------------ Q1
W[1] = [
    PART("(a)(i)",
         A("Dynamic equilibrium refers to a " + u("reversible process") + " at equilibrium in a " + u("closed system") + ", in which the " +
           u("rate of forward reaction is equal to the rate of backward reaction") + ", where there is " +
           u("no net change in concentration of reactants and products") + ".")),
    PART("(a)(ii)", A(KC + " = " + fr("[H~2~][I~2~]", "[HI]^2^"))),
    PART("(a)(iii)",
         A("Initial amount of HI = " + fr("15.4", "127.9") + " = 0.12041 mol"),
         A("Initial [HI] = " + fr("0.12041", "2.00") + " = 0.060203 " + MD),
         A("Equilibrium [HI] = " + fr("10.2/127.9", "2.00") + " = 0.039875 " + MD),
         TBL([["", "2HI(g)", "⇌ H~2~(g)", "+ I~2~(g)"],
              ["initial concentration / " + MD, "0.060203", "0", "0"],
              ["change in concentration / " + MD, "−0.020328", "+0.010164", "+0.010164"],
              ["equilibrium concentration / " + MD, "0.039875", "0.010164", "0.010164"]]),
         A(KC + " = " + fr("(0.010164)^2^", "(0.039875)^2^") + " = 0.0650 (to 3 s.f.)")),
    PART("(a)(iv)",
         A("The " + KC + " value will " + u("increase") + ". " + u("Position of equilibrium will shift right") + " to " +
           u("favour the forward endothermic reaction") + " to " + u("absorb some of the heat") +
           ". (Hence the concentration of hydrogen and iodine will increase while the concentration of hydrogen iodide will decrease.)")),
    PART("(b)",
         IMG(1, "b"),
         A("Benzylamine is the most basic because the " + u("electron-donating benzyl group (−CH~2~C~6~H~5~)") + " makes the " +
           u("lone pair of electrons on the N atom the most available for donation/protonation") + "."),
         A("Phenylamine is less basic than benzylamine because the " + u("lone pair of electrons on the N atom is delocalised") +
           " into the benzene ring due to the " + u("overlap of the p-orbital of the N atom with the π-electron cloud of benzene") + "."),
         A("3-aminobenzonitrile is the least basic because the presence of the additional " +
           u("electron-withdrawing nitrile (CN) increases delocalisation of the lone pair of electrons on the N atom into the benzene ring") +
           ". This causes the " + u("lone pair of electrons to be least available for donation/protonation") + ".")),
    PART("(c)(i)",
         IMG(1, "ci"),
         A("Both −NH~2~ and −Br are 2,4-directing groups. Hence the incoming Cl group occupies the carbon atom that is 2- or 4- to the "
           "existing −NH~2~ and −Br groups.")),
    PART("(c)(ii)",
         A("Electrophilic substitution"),
         A("Fe + " + fr("3", "2") + "Cl~2~ -> FeCl~3~"),
         A("FeCl~3~ + Cl~2~ -> FeCl~4~^-^ + Cl^+^"),
         IMG(1, "cii")),
    PART("(d)(i)",
         A(DH + "~c~ = −" + fr("<i>mc</i>@<i>T</i>", "<i>n</i>")),
         A(DH + "~c~ = −" + fr("(0.600 × 1000)(4.18)(40.0 − 25.0)", "3.00/78.0")),
         A(DH + "~c~ = −978 " + KJ + " (to 3 s.f.)")),
    PART("(d)(ii)",
         A("Copper is a good conductor of heat and will"),
         UL(u("maximise heat transfer to the water") + ".", "allow " + u("more efficient transfer of heat") + "."),
         NOTE("Any logical answer that points to maximising transfer of heat to water."),
         A("Copper will allow the calorimeter to " + u("withstand high pressure of the oxygen pumped in") + ".")),
    PART("(d)(iii)",
         A("The apparent value obtained is " + u("less exothermic") + "."),
         A("The layer of black solid is " + u("soot/carbon") + " which suggests that " + u("incomplete combustion") +
           " of benzene took place.")),
]
# ------------------------------------------------------------------ Q2
W[2] = [
    PART("(a)(i)",
         A("Na~2~O(s) " + u("reacts vigorously") + " with water to give a strongly alkaline " + u("solution of pH = 12 to 14") + "."),
         A("Na~2~O(s) + H~2~O(l) -> 2NaOH(aq)"),
         A("P~4~O~10~(s) " + u("reacts vigorously") + " with water to give an acidic solution of " + u("pH = 2") + "."),
         A("P~4~O~10~(s) + 6H~2~O(l) -> 4H~3~PO~4~(aq)"),
         OR,
         A("P~4~O~6~(s) " + u("reacts vigorously") + " with water to give an acidic solution of " + u("pH = 2") + "."),
         A("P~4~O~6~(s) + 6H~2~O(l) -> 4H~3~PO~3~(aq)")),
    PART("(a)(ii)",
         A("Divide the powder into two portions. To one portion, " + u("add H~2~SO~4~(aq)") + ". To the other portion, " +
           u("add (concentrated) NaOH(aq)") + "."),
         A("If the powder " + u("reacts with acid only") + ", it is MgO."),
         A("MgO(s) + 2H^+^(aq) -> Mg^2+^(aq) + H~2~O(l)"),
         A("If the powder " + u("reacts with both acid and alkali") + ", it is Al~2~O~3~."),
         A("Al~2~O~3~(s) + 6H^+^(aq) -> 2Al^3+^(aq) + 3H~2~O(l)"),
         A("Al~2~O~3~(s) + 2OH^-^(aq) + 3H~2~O(l) -> 2[Al(OH)~4~]^-^(aq)"),
         A("If the powder " + u("reacts with alkali only") + ", it is SiO~2~."),
         A("SiO~2~(s) + 2OH^-^(aq) -> SiO~3~^2-^(aq) + H~2~O(l)")),
    PART("(b)(i)",
         A("Lattice energy is the " + u("enthalpy change") + " when " +
           u("one mole of MgSiF~6~ solid is formed from gaseous Mg^2+^ and SiF~6~^2-^ ions") + " under " + u("standard conditions") + "."),
         OR,
         A("Mg^2+^(g) + SiF~6~^2-^(g) -> MgSiF~6~(s), where " + DH + STD + " = lattice energy of MgSiF~6~")),
    PART("(b)(ii)",
         IMG(2, "bii"),
         A("By Hess’ Law,"),
         A("−2580 = +148 + 456 + 2(+158) + 736 + 1450 − 4(+565) + (−639) + lattice energy of MgSiF~6~(s)"),
         A("Lattice energy of MgSiF~6~ = −2787 = −2790 " + KJ)),
    PART("(c)(i)",
         A("Between 300 K and 400 K,"),
         A(u("½Ti(s) + Cl~2~(g) -> ½TiCl~4~(l)")),
         A(u(DS + " &lt; 0") + " due to a decrease in disorder as the " + u("amount of gaseous molecules decreases from 1 to 0 mol") +
           ". Since " + DH + " and " + DS + " are both negative, " + u("−<i>T</i>" + DS + " becomes more positive with increasing temperature") +
           ". Hence the graph for reaction 1 becomes more positive between 300 K and 400 K."),
         A("Between 400 K and 2000 K,"),
         A(u("½Ti(s) + Cl~2~(g) -> ½TiCl~4~(g)")),
         A(u(DS + " ≈ 0 / is less negative / has a smaller magnitude") + " as the " +
           u("amount of gaseous molecules decreases from 1 to ½ mol") + ", so " +
           u("−<i>T</i>" + DS + " remains relatively constant with increasing temperature") +
           ". Hence the graph for reaction 1 becomes almost independent of temperature from 400 K to 2000 K.")),
    PART("(c)(ii)",
         A("To prevent the hot titanium extracted from oxidising back to TiO~2~."),
         OR,
         A("To prevent the hot magnesium from getting oxidised to MgO.")),
    PART("(c)(iii)", A("½TiCl~4~ + Mg -> ½Ti + MgCl~2~")),
    PART("(c)(iv)",
         A("½Ti + Cl~2~ -> ½TiCl~4~: " + DG + " at 1100 K = −350 " + KJ),
         A("Mg + Cl~2~ -> MgCl~2~: " + DG + " at 1100 K = −460 " + KJ),
         A(DG + " = −460 − (−350) = −110 " + KJ),
         NOTE(DG + " will be doubled if the stoichiometric coefficients in the previous part are doubled.")),
    PART("(c)(v)", A("1870 K"), A("(when <i>T</i> > 1870 K, " + DG + " > 0)")),
    PART("(d)(i)",
         IMG(2, "di"),
         NOTE("Marking points: correctly labelled anode; correctly labelled cathode; correct electrolyte; complete circuit with battery.")),
    PART("(d)(ii)",
         A("Anode: 2H~2~O(l) -> O~2~(g) + 4H^+^(aq) + 4e^-^"),
         A("Cathode: 2H^+^(aq) + 2e^-^ -> H~2~(g)")),
    PART("(d)(iii)",
         A(u("Pink/red-brown Cu solid") + " will be deposited on the " + u("cathode") + ", and the " + u("blue CuSO~4~ solution will fade") + "."),
         NOTE("Accept brown."),
         A("Since " + u(ES + "(Cu^2+^/Cu) is more positive than " + ES + "(H^+^/H~2~), Cu^2+^ will be preferentially reduced") +
           " at the cathode.")),
]
# ------------------------------------------------------------------ Q3
W[3] = [
    PART("(a)(i)",
         A("Mass of gas = 52.248 − 51.083 = 1.165 g"),
         A("<i>pV</i> = <i>nRT</i>"),
         A("(101300)(1000 × 10^-6^) = <i>n</i>(8.31)(20 + 273)"),
         A("<i>n</i> = 0.04160 mol"),
         A("<i>M</i> = " + fr("1.165", "0.04160") + " = " + u("28.0 g mol^-1^")),
         A("The gas could be " + u("N~2~ or CO") + ".")),
    PART("(a)(ii)",
         A(u("N~2~ behaves more ideally") + ". The " +
           u("instantaneous dipole–induced dipole interactions between N~2~ molecules are less significant/weaker") + " than the " +
           u("permanent dipole–permanent dipole interactions between CO molecules") + ".")),
    PART("(b)(i)",
         A("<i>A</i>~r~ of iron = (" + fr("5.85", "5.85 + 91.75") + " × 53.9396) + (" + fr("91.75", "5.85 + 91.75") + " × 55.9349)"),
         A("= " + u("55.82"))),
    PART("(b)(ii)", A("1s^2^ 2s^2^ 2p^6^ 3s^2^ 3p^6^ 3d^9^")),
    PART("(c)(i)",
         A("Solubility of a substance is the " + u("maximum amount (or mass)") + " of the substance that will dissolve in a " +
           u("given volume of solvent") + " at a " + u("specified temperature") + "."),
         NOTE("Accept “in 1 dm^3^ / per unit volume of solvent”.")),
    PART("(c)(ii)",
         A("Since " + KSP + "(CuS) &lt; " + KSP + "(FeS), CuS will be precipitated first. To achieve effective separation, "
           "7.9 × 10^-30^ mol^2^ dm^-6^ &lt; ionic product (CuS) &lt; 4.9 × 10^-21^ mol^2^ dm^-6^."),
         A("7.9 × 10^-30^ " + MD + " &lt; [S^2-^] &lt; 4.9 × 10^-21^ " + MD),
         A("Let <i>x</i> be the maximum [H^+^] required."),
         A("(<i>x</i>)^2^(7.9 × 10^-30^) = 1.0 × 10^-30^"),
         A("<i>x</i> = [H^+^] = " + RT(fr("1.0 × 10^-30^", "7.9 × 10^-30^")) + " = 0.3558 " + MD),
         A("Minimum pH = −lg(0.3558) = " + u("0.449")),
         A("Let <i>y</i> be the minimum [H^+^] required."),
         A("(<i>y</i>)^2^(4.9 × 10^-21^) = 1.0 × 10^-30^"),
         A("<i>y</i> = [H^+^] = " + RT(fr("1.0 × 10^-30^", "4.9 × 10^-21^")) + " = 1.429 × 10^-5^ " + MD),
         A("Maximum pH = −lg(1.429 × 10^-5^) = " + u("4.85")),
         A("Hence, the pH range is 0.449 to 4.85.")),
    PART("(d)(i)",
         TBL([["", "Co", "N", "H", "O", "Cl"],
              ["mass ratio", "22.0", "26.0", "6.3", "6.0", "39.7"],
              ["mole ratio", fr("22.0", "58.9") + " = 0.3735", fr("26.0", "14.0") + " = 1.857", fr("6.3", "1.0") + " = 6.30",
               fr("6.0", "16.0") + " = 0.375", fr("39.7", "35.5") + " = 1.118"],
              ["simplest ratio", "1.00", "4.972", "16.87", "1.004", "2.993"],
              ["", "1", "5", "17", "1", "3"]]),
         A("Empirical formula of " + b("E") + " is CoN~5~H~17~OCl~3~.")),
    PART("(d)(ii)",
         A("Amount of " + b("E") + " = " + fr("0.845", "58.9 + (5 × 14.0) + (17 × 1.0) + 16.0 + (3 × 35.5)") + " = 0.003148 mol"),
         A("Amount of Cl^-^ = " + fr("1.354", "107.9 + 35.5") + " = 0.009442 mol"),
         A("Amount of Cl^-^ per mole of " + b("E") + " = " + fr("0.009442", "0.003148") + " = " + u("3.00 mol")),
         A("Complex ion: [Co(NH~3~)~5~(H~2~O)]^3+^")),
    PART("(e)",
         UL(b("F") + " does not rotate plane-polarised light ⇒ " + b("F") + " " +
            u("does not contain chiral carbon/has an internal plane of symmetry/achiral") + ".",
            "1 mole of " + b("F") + " undergoes " + u("acid-base") + " reaction with Na~2~CO~3~ to give 1 mole of CO~2~ ⇒ " + b("F") +
            " has " + u("2 −COOH") + " groups/is a " + u("dicarboxylic acid") + ".",
            "1 mole of " + b("F") + " undergoes " + u("nucleophilic substitution") + " with 2 moles of ethanolic CH~3~Br to give "
            "quaternary ammonium salt ⇒ " + b("F") + " is a " + u("secondary amine") + ".",
            b("F") + " undergoes " + u("nucleophilic substitution") + " with CH~2~(OH)CH(OH)Cl.",
            b("G") + " undergoes (intramolecular) " + u("condensation") + " to form " + b("H") + " ⇒ " + b("H") + " is a (cyclic) " +
            u("ester") + "."),
         IMG(3, "e")),
    PART("(f)", IMG(3, "f")),
]
# ------------------------------------------------------------------ Q4
BRM, BRO3, HP = "Br^-^", "BrO~3~^-^", "H^+^"
W[4] = [
    PART("(a)", IMG(4, "a"), A("Shape: square planar"), A("Bond angle: 90°")),
    PART("(b)(i)", A(BRM)),
    PART("(b)(ii)",
         A("Amount of " + BRM + " in 25.0 cm^3^ of solution " + b("Q") + " = " + fr("1.942", "79.9 + 107.9") + " = 0.01034 mol"),
         A("Amount of Br~2~ in 250.0 cm^3^ of solution " + b("Q") + " = " + fr("9.909", "2 × 79.9") + " = 0.06201 mol"),
         A("Amount of " + b("Y") + " in 250.0 cm^3^ of solution " + b("Q")),
         A("= (2)(0.06201) − (" + fr("250", "25.0") + ")(0.01034)"),
         A("= 0.02062 mol"),
         A("Amount of " + b("Y") + " in 25.0 cm^3^ of solution " + b("Q")),
         A("= (" + fr("25.0", "250") + ")(0.02062) = 0.002062 ≈ 0.00206 mol (shown)")),
    PART("(b)(iii)",
         A(b("Y") + " reacts with KI to form " + BRM + "."),
         A("Amount of S~2~O~3~^2-^ reacted = (" + fr("24.80", "1000") + ")(0.500) = 0.01240 mol"),
         A("2S~2~O~3~^2-^ ≡ I~2~ ≡ 2I^-^"),
         A("Amount of KI reacted with " + b("Y") + " in step 3 = 0.01240 mol"),
         A(fr("amount of KI", "amount of " + b("Y")) + " = " + fr("0.01240", "0.002062") + " ≈ " + fr("6", "1")),
         A("I^-^ ≡ e^-^"),
         A("i.e. each mole of " + b("Y") + " gained 6 moles of electrons to form " + BRM),
         A("Original oxidation state of Br in " + b("Y") + " = −1 + 6 = +5")),
    PART("(b)(iv)",
         A(b("Y") + " is " + BRO3 + "; 5" + BRM + " ≡ " + BRO3),
         A("3Br~2~ + 6OH^-^ -> 5Br^-^ + BrO~3~^-^ + 3H~2~O"),
         NOTE("Allow error carried forward from an incorrect answer in (ii) and (iii), but only if the equation is balanced, e.g. "
              "Br~2~ + 2OH^-^ -> Br^-^ + BrO^-^ + H~2~O")),
    PART("(c)(i)",
         A("Let the rate equation be: rate = <i>k</i>[" + BRO3 + "]^<i>p</i>^[" + BRM + "]^<i>q</i>^[" + HP + "]^<i>r</i>^"),
         A("Comparing experiments 1 and 2:"),
         A("When [" + BRO3 + "] is doubled, and [" + BRM + "] and [" + HP + "] are kept constant, rate of reaction doubles. Hence, "
           "reaction is 1st order with respect to " + BRO3 + "."),
         A("Comparing experiments 2 and 3:"),
         A(fr("(0.24)^1^(0.1)^<i>q</i>^(0.15)^<i>r</i>^", "(0.18)^1^(0.2)^<i>q</i>^(0.15)^<i>r</i>^") + " = " +
           fr("2.00 × 10^-5^", "3.00 × 10^-5^")),
         A(fr("(0.1)^<i>q</i>^", "(0.2)^<i>q</i>^") + " = (" + fr("3", "4") + ")" + fr("2.00 × 10^-5^", "3.00 × 10^-5^")),
         A("<i>q</i> = 1"),
         A("Hence, reaction is 1st order with respect to " + BRM + ".")),
    PART("(c)(ii)",
         A("From experiment 1:"),
         A("1.00 × 10^-5^ = <i>k</i>(0.120)(0.100)(0.150)^2^"),
         A("<i>k</i> = 0.03704"),
         A("Substituting into experiment 4:"),
         A("3.00 × 10^-4^ = (0.03704)(0.300)(0.300)" + b("a") + "^2^"),
         A(b("a") + " = 0.300 (" + MD + ")"),
         OR,
         A("Using experiments 3 and 4:"),
         A(fr("<i>k</i>(0.18)(0.20)(0.15)^2^", "<i>k</i>(0.30)(0.30)(" + b("a") + ")^2^") + " = " +
           fr("3.00 × 10^-5^", "3.00 × 10^-4^")),
         A(b("a") + "^2^ = 0.0900"),
         A(b("a") + " = 0.300")),
    PART("(c)(iii)",
         A("1) Set up an experiment where known concentrations and volumes of " + BRO3 + ", " + BRM + " and " + HP +
           " are prepared separately."),
         A("2) Mix these solutions and immediately start a stopwatch."),
         A("3) Place the mixture inside a spectrometer, and stop the timer when a fixed absorbance value is reached."),
         A("4) Repeat steps 1 to 3 using different [" + HP + "] while keeping [" + BRO3 + "] and [" + BRM + "] constant."),
         A("5) Plot a graph of 1/<i>t</i> against [" + HP + "]^2^."),
         IMG(4, "ciii")),
    PART("(d)",
         A("Bond energy of H–Cl = +431 " + KJ),
         A("Bond energy of H–Br = +366 " + KJ),
         A(u("Less energy") + " is needed to overcome the " + u("weaker H–Br bond") + ", resulting in a decomposition reaction and "
           "production of red-brown " + u("Br~2~(g)") + "."),
         A(u("Stronger H–Cl bond") + " is " + u("thermally stable/does not break easily") + " when heated.")),
]
# ------------------------------------------------------------------ Q5
PF6 = "PF~6~^-^"
W[5] = [
    PART("(a)(i)",
         A("Enthalpy change of reaction is the enthalpy change when " +
           u("molar quantities of reactants, as specified by the balanced chemical equation") + " react to form products.")),
    PART("(a)(ii)", A(HR + " = +590 + 1150 = +1740 " + KJ), A(HR + " = +502 + 966 = +1468 " + KJ)),
    PART("(a)(iii)",
         A(HR + " for Ba is " + u("less endothermic/positive") + " as less energy is required to remove the 1st and 2nd electrons from "
           "the larger principal quantum shell of Ba " +
           u("which is less attracted to the nucleus/further away from the nucleus/experiences lower (effective) nuclear charge") + ".")),
    PART("(b)",
         A("The " + HR + " and " + ES + " values are measured under " + u("different physical states") + ". The " + HR +
           " measurements occur when metal atoms and ions are in the gaseous state, while the " + ES + " measurements occur when the "
           "metal is in the solid state and ions are in the aqueous state."),
         OR,
         A("The " + ES + " values take into account the " + u("enthalpy change of hydration") + " and entropy factor.")),
    PART("(c)(i)",
         A(u("Bulky ions/irregular shaped ions") + " that prevent " + u("good packing of ions/uniform lattice structure from forming") +
           ", leading to lower melting point.")),
    PART("(c)(ii)",
         A("(CH~3~CH~2~)~2~(CH~3~)~2~P^+^ and " + PF6),
         A("Diethyldimethylphosphonium cation and hexafluorophosphate anion have the " + u("larger ionic radius") +
           ". As |lattice energy| ∝ |" + fr("<i>Z</i>^+^ × <i>Z</i>^-^", "<i>r</i>^+^ + <i>r</i>^-^") +
           "|, less energy will be required to overcome the electrostatic forces of attraction between the oppositely charged ions. The " +
           u("lattice energy will have the lowest magnitude") + " and the salt will have the lowest melting point.")),
    PART("(c)(iii)",
         A("VSEPR Theory is used to predict the shapes of molecules and/or polyatomic ions and applies to the outer shell of the central "
           "atom. " + u("The electron pairs around the central atom are arranged as far apart as possible to minimise inter-electron "
           "repulsions") + ". " + u("Lone pair–lone pair (lp–lp) repulsions are greater than bond pair–lone pair repulsions (bp–lp), "
           "which are greater than bond pair–bond pair (bp–bp) repulsions") + ". " + u("Triple/double bonds are treated as an electron pair") + ".")),
    PART("(c)(iv)",
         IMG(5, "civ"),
         A("Tetrahedral. 4 bond pairs and no lone pair around the B atom, arranged at 109.5° to minimise repulsion.")),
    PART("(d)(i)",
         A("Add Br~2~(aq)."),
         A(b("D") + " will " + u("not") + " decolourise orange Br~2~(aq)."),
         A(b("E") + " will " + u("decolourise orange Br~2~(aq)") + " to form a white precipitate.")),
    PART("(d)(ii)",
         UL("Aromatic halide is not expected to undergo nucleophilic substitution due to " + u("partial double bond character in C–X"),
            "reduced polarity of C–X bond",
            "Hinders nucleophilic attack (electronic repulsion between electrons in ring with approaching electron-rich nucleophile)",
            "C–F bonds are quite " + u("strong") + " and stable and are " + u("not expected to be broken") + " in nucleophilic substitution",
            "Phenylamine is a poor/weak nucleophile as the lone pair of electrons on N atom can delocalise into the benzene ring")),
    PART("(d)(iii)", IMG(5, "diii")),
]

# ---------------------------------------------------------------- assemble, check
out = {}
for qn in sorted(W):
    h = '<div class="worked-solution">' + "\n".join(W[qn]) + "</div>"
    text = re.sub(r"<[^>]+>", "", h)
    assert not re.search(r"\[\d+\]", text), (qn, re.findall(r".{20}\[\d.{10}", text))
    bad = re.findall(r".{0,15}[~^@∏√Օ].{0,15}", text)
    assert not bad, ("unconverted notation", qn, bad[:3])
    assert "\t" not in h and "  " not in h and "\x00" not in h, ("tab/double space", qn)
    assert not re.search(r"\b(rxn|eqm|conc|ppt|temp|amt|mins|POE|LE)\b|L\.E\.", text), ("short form", qn)
    assert not re.search(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻₀-₉]", h), ("unicode super/subscript", qn)
    assert not re.search(r"<(?![/a-z])", h), ("bare <", qn)
    assert not re.search(r"<u></u>|\bl2\b|#", h), ("slip", qn)
    out[str(qn)] = h

qs = {r["question_number"]: r for r in json.loads((QDIR / "questions.json").read_text())}
for qn in sorted(W):
    want = []
    for blk in qs[qn]["content_html"].split('<div class="qpart">')[1:]:
        m = re.match(r'<span class="pl">([^<]*)</span>', blk)
        body = blk[:blk.index('</div>\n') if '</div>\n' in blk else len(blk)]
        if 'class="mk"' in body:
            want.append(m.group(1))
    have = re.findall(r'<span class="lab">([^<]*)</span>', out[str(qn)])
    assert want == have, (qn, want, have)

assets, seen = [], {}
for qn, slot in ASSETS:
    seen[qn] = seen.get(qn, 0) + 1
    assets.append({"question": qn, "slot": "ans-" + slot, "path": _path(qn, slot), "offset": seen[qn]})
for a in assets:
    assert out[str(a["question"])].count(a["path"]) == 1, a
assert len(assets) == 11, len(assets)
(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(assets, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "worked solutions,", sum(h.count('class="lab"') for h in out.values()), "parts,", len(assets), "answer assets")
for a in assets:
    print("  Q%d %-10s offset %d  %s" % (a["question"], a["slot"], a["offset"], a["path"]))
