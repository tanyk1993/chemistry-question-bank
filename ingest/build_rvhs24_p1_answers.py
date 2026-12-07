"""RVHS 2024 H2 P1 (9729/01, 30 MCQ): typed worked solutions + answer key.

SOURCE: "2024 JC 2 H2 Chemistry Prelim Exam Paper 1 Worked Solutions" (13-page PDF + docx twin).  One table per
question: [number | key letter | explanation].  There is NO separate key table; the key is the letter column.  The
solutions are typed here in house markup; only drawn answers are snipped (10 snips, crop_rvhs24_p1_answers.py:
Q7 Hess cycle, Q20 x2, Q21 x2, Q24, Q26, Q27 x3).

Run:  python3 -m ingest.build_rvhs24_p1_answers <answers.pdf> <outdir>
Writes worked_solutions.json, answer_assets.json, answer_key.json.

KEY = the school's letter column: DCCDADBBAA CBACDACADB ABDBBDDCAD.  Every letter agrees with the question wording.

Standing rulings applied (user): fix typos and grammar, spell short forms in full (POE -> position of equilibrium),
keep state symbols; fractions typed; working lines left-aligned (no p.c).  Departures from the school's text (flagged 2026-12-07, "proceed"):
  Q8   dHsoln "-238" -> -283 (2127 - 1250 - 1160; option B says 283)
  Q20  option C: the question says C24H32; the school's text said C24H30 -> "the dimer of R. is C24H30, not C24H32"
  Q29  [Cu(Cl)6]4- -> [CuCl4]2-
  Q30  VO2 2+ -> VO2+ (the yellow ion), "Oxidaiton" fixed
  Q11  "ethanamide" -> ethylamide (the question's wording)
  Q2   the "(Ar)" label on relative isotopic mass / "(Mr)" dropped
  Q21  "Ethanedioic acid be oxidised" -> can be oxidised
  Added (derived, correct): Q1 option B eliminated (Na to Ne lowers the proton number); Q26 the Mr sum 187.5.
The stray 2015 lecture-note text hidden behind Q8's formula picture is ignored.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

PDF, OUT = sys.argv[1], Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

#        1-10          11-20         21-30
KEY = dict(enumerate("DCCDADBBAA" "CBACDACADB" "ABDBBDDCAD", 1))
MINUS, DELTA = "−", "∆"


def fx(s):
    s = s.replace(" < ", " &lt; ")
    s = re.sub(r"~([^~]*)~", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([^^]*)\^", lambda m: "<sup>%s</sup>" % m.group(1).replace("-", MINUS), s)
    s = s.replace("<->", "⇌").replace("->", "→").replace("@", DELTA)
    s = re.sub(r"Cl(?![a-z])", 'C<i class="el">l</i>', s)
    s = re.sub(r"(?<![A-Za-z])Al(?![a-z])", 'A<i class="el">l</i>', s)
    s = s.replace("LiAlH", 'LiA<i class="el">l</i>H')
    return s


def fr(n, d):
    return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (fx(n), fx(d))


def RT(x):
    return '<span class="sqrt"><span class="rad">%s</span></span>' % fx(x)


def P(s):
    return '<p><span class="ans">%s</span></p>' % fx(s)


def PC(s):
    # left-aligned on the user's ruling (2026-12-07): working lines are NOT centred in this paper
    return '<p><span class="ans">%s</span></p>' % fx(s)


def UL(items):
    return '<ul>%s</ul>' % "".join("<li>%s</li>" % fx(i) for i in items)


def TBL(rows):
    return '<table class="cmp">%s</table>' % "".join(
        "<tr>%s</tr>" % "".join("<td>%s</td>" % fx(c) for c in r) for r in rows)


ASSETS = []


def IMG(q):
    k = 1 + sum(1 for a in ASSETS if a["question"] == q)
    path = "RVHS_H2_P1_Q%d_ans-%d_2024.png" % (q, k)
    ASSETS.append({"question": q, "slot": "ans-%d" % k, "path": path, "offset": k})
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % path


SUPSTD = '<sup><span class="pl-sym">⦵</span></sup>'
ES = "<i>E</i>" + SUPSTD
HS = "∆<i>H</i>" + SUPSTD


def O(letter):
    return "Option <b>%s</b>" % letter


def ST(n):
    return "Statement <b>%s</b>" % n


def B(x):
    return "<b>%s</b>" % x


SOL = {}

# ============================================================== 1 - 10
SOL[1] = [
    P("The decomposition is n → p^+^ + e^-^. The newly formed proton stays in the nucleus, so the proton number of "
      "the atom increases by 1 and the element is no longer the same. Options " + B("A") + " and " + B("C") +
      " are eliminated as the element stays the same. Option " + B("B") + " is eliminated as the proton number "
      "decreases from Na to Ne."),
    P(O("D") + " has an increase in proton number by 1, from K to Ca, hence it is correct."),
]
SOL[2] = [
    P(O("A") + ": by definition, one mole of a substance contains exactly 6.02 × 10^23^ (the Avogadro number of) "
      "elementary entities. Option " + B("A") + " is incorrect because of the phrase “same number of atoms as there "
      "are in 12.000 g of carbon-12”."),
    P(O("B") + ": by definition, relative isotopic mass is the mass of one mole of atoms of an isotope (of a certain "
      "element) relative to " + fr("1", "12") + " the mass of one mole of ^12^C atoms. Option " + B("B") +
      " is incorrect because in the expression given, the numerator used is “average mass of all isotopes of "
      "lithium”."),
    P(O("C") + ": by definition, relative atomic mass (<i>A</i>~r~) is the average mass of one mole of atoms of an "
      "element relative to " + fr("1", "12") + " the mass of one mole of ^12^C atoms."),
    P("Note that some textbooks define relative atomic mass as “the average mass of one atom of an element relative "
      "to " + fr("1", "12") + " the mass of one ^12^C atom”. Hence option " + B("C") + " is correct."),
    P(O("D") + ": by definition, relative molecular mass (<i>M</i>~r~) is the average mass of one mole of molecules "
      "relative to " + fr("1", "12") + " the mass of one mole of ^12^C atoms. Option " + B("D") + " is incorrect "
      "because in the expression given, the numerator used is “average mass of one atom of E”."),
]
SOL[3] = [
    PC("Amount of CO~2~ = " + fr("48.0", "24 000") + " = 0.00200 mol"),
    PC("Amount of sodium percarbonate = 0.100 × " + fr("10.0", "1000") + " = 0.00100 mol"),
    PC("(Na~2~CO~3~)~<i>x</i>~•<i>y</i>(H~2~O~2~) : CO~2~"),
    PC("<i>x</i> : 1"),
    PC("0.00200 : 0.00100"),
    PC("2 : 1"),
    P("Therefore <i>x</i> = 2."),
    PC("Amount of H~2~O~2~ = 0.00100<i>y</i> mol"),
    PC("Amount of KMnO~4~ = 0.0500 × " + fr("24.0", "1000") + " = 0.00120 mol"),
    P("Given the mole ratio of KMnO~4~ : H~2~O~2~ is 2 : 5,"),
    PC(fr("0.00120", "0.00100<i>y</i>") + " = " + fr("2", "5")),
    PC("<i>y</i> = 3"),
    PC("Therefore " + fr("<i>y</i>", "<i>x</i>") + " = " + fr("3", "2")),
]
SOL[4] = [
    P(B("A") + ": due to the overlap of unhybridised 2p orbitals, mobile delocalised electrons are found in the "
      "lattice structure."),
    P(B("B") + ": each carbon atom forms 3 sigma bonds with 3 other carbon atoms."),
    P(B("C") + ": instantaneous dipole-induced dipole interactions exist between the graphite layers."),
    P(B("D") + ": conduction of electricity occurs due to the overlap of unhybridised 2p orbitals. The overlapping "
      "occurs <u>perpendicular</u> to the axis of the unhybridised 2p orbitals, so conduction does not take place "
      "parallel to the axis. This statement is incorrect."),
]
SOL[5] = [
    P(B("A") + ": there is an unpaired electron on the N atom in the NO~2~ molecule."),
    P(B("B") + ": the Cu^+^ ion has the electronic configuration 1s^2^2s^2^2p^6^3s^2^3p^6^3d^10^4s^0^."),
    P(B("C") + ": the Li^+^ ion has the electronic configuration 1s^2^2s^0^."),
    P(B("D") + ": after heterolytic fission, Cl^+^ and Cl^-^ ions are formed, which do not have a single unpaired "
      "electron."),
]
SOL[6] = [
    P("Using Boyle’s law, <i>p</i>~1~<i>V</i>~1~ = <i>p</i>~2~<i>V</i>~2~."),
    P("Upon connecting, the total volume of the container becomes 3 dm^3^."),
    P("Helium: (2)(1) = <i>p</i>~2~(3), so <i>p</i>~2~ = " + fr("2", "3") + " kPa"),
    P("Neon: (1)(2) = <i>p</i>~2~(3), so <i>p</i>~2~ = " + fr("2", "3") + " kPa"),
    PC("Final pressure = " + fr("2", "3") + " + " + fr("2", "3") + " = " + fr("4", "3") + " kPa"),
]
SOL[7] = [
    P(O("B") + " is correct."),
    IMG(7),
    P("Using Hess’ law,"),
    PC("−1561 = −(−85) + 2(−394) + 3(−243) − 3@<i>H</i>~vap~(H~2~O)"),
    PC("@<i>H</i>~vap~(H~2~O) = +43 kJ mol^-1^"),
]
SOL[8] = [
    P(O("A") + " is incorrect. " + HS + "~soln~ does not accurately predict the solubility of a substance. "
      "Generally, the more negative " + HS + "~soln~ is, the more soluble the substance; the more positive "
      + HS + "~soln~ is, the less soluble the substance."),
    P(O("B") + " is correct."),
    PC(HS + "~soln~ = −(lattice energy) + 2" + HS + "~hyd~(Hg^+^) + " + HS + "~hyd~(SO~4~^2-^)"),
    PC("= −(−2127) + 2(−625) + (−1160)"),
    PC("= −283 kJ mol^-1^"),
    P(O("C") + " is incorrect. Magnitude of lattice energy ∝ |" +
      fr("<i>Z</i>^+^ × <i>Z</i>^-^", "<i>r</i>^+^ + <i>r</i>^-^") + "|"),
    P("Since the ionic radius of Hg^+^ is larger than that of Cd^+^, the lattice energy of Hg~2~SO~4~ should be less "
      "exothermic than that of Cd~2~SO~4~."),
    P(O("D") + " is incorrect. The magnitude of " + HS + "~hyd~ depends on the charge density of the ion. Since the "
      "ionic radius of Hg^+^ is larger than that of Cd^+^, Hg^+^ has a lower charge density and a less exothermic "
      + HS + "~hyd~ than Cd^+^."),
]
SOL[9] = [
    P(ST("1") + " is correct. @<i>S</i> > 0 due to mixing of particles. When ionic solids dissolve in water, "
      "entropy increases because the ordered ionic lattice is broken up and the ions are then free to move in "
      "solution."),
    P(ST("2") + " is correct. @<i>S</i> > 0 due to the change in phase. When the solvent evaporates (a liquid "
      "becomes a gas), particles move randomly in all directions, and there are more ways to arrange the particles "
      "and distribute the energy. Furthermore, the large increase in volume going from liquid to gas also leads to "
      "an increase in entropy."),
    P(ST("3") + " is correct. @<i>S</i> > 0 due to mixing of particles. When pure solvent particles pass through "
      "the membrane into the solution, the particles mix together, giving increased disorder."),
]
SOL[10] = [
    P("Let the initial [A] and [B] each be <i>x</i>."),
    PC("Rate = <i>k</i>[A][B]^2^ = <i>k</i>(<i>x</i>^3^) = <i>y</i>"),
    P("After compression to 0.25<i>V</i>:"),
    PC("[A] = [B] = 4<i>x</i>"),
    PC("Rate = <i>k</i>(4<i>x</i>)(4<i>x</i>)^2^ = <i>k</i>(64<i>x</i>^3^) = 64<i>y</i>"),
]

# ============================================================== 11 - 20
SOL[11] = [
    P(B("A") + " (theoretically possible, but not the best answer): this could be used to determine the change in "
      "[H^+^] over time. When [H^+^] is plotted against time, we can detect whether the reaction is 0th order "
      "(straight line) or 1st order (curve with constant half-life), but we cannot determine 2nd or higher orders "
      "of reaction."),
    P(B("B") + " (incorrect): this lets us determine the order of reaction with respect to ethylamide, and not "
      "H^+^, since [H^+^] is the same for all experiments."),
    P(B("C") + " (best answer): this allows us to determine the initial rate of reaction at different [H^+^]. "
      "These data allow us to determine the order of reaction with respect to H^+^."),
    P(B("D") + " (theoretically possible, but not the best answer): similar to option " + B("A") +
      ", this can be used to determine the change in [H^+^] over time."),
]
SOL[12] = [
    P(O("A") + " is correct. Anionic size decreases in the order P^3-^ > S^2-^ > Cl^-^."),
    P(O("B") + " is incorrect. The element with the highest melting point is silicon, which has a giant covalent "
      "structure."),
    P(O("C") + " is correct. Aluminium has a giant metallic lattice structure. Due to the highest number of "
      "delocalised valence electrons (per atom), aluminium has the highest electrical conductivity."),
    P(O("D") + " is correct. Sulfur exists as S~8~ molecules."),
]
SOL[13] = [
    P(ST("2") + " is correct and statement " + B("3") + " is incorrect. Since Cl^-^ and Br^-^ are spectator ions, "
      "the ionic equation is the same for both, Ag^+^(aq) + 2NH~3~(aq) ⇌ [Ag(NH~3~)~2~]^+^(aq). Therefore "
      "@<i>G</i>~2~ = @<i>G</i>~4~."),
    P(ST("4") + " is correct. AgCl is soluble in dilute NH~3~(aq) while AgBr is only soluble in concentrated "
      "NH~3~(aq). Therefore @<i>G</i>~1~ < @<i>G</i>~3~."),
    P(ST("1") + " is correct. This follows from combining the results above."),
]
SOL[14] = [
    P(B("Pressure:") + " there are three moles of gaseous reactants and only one mole of gaseous product. An "
      "increase in pressure shifts the position of equilibrium to the right, favouring the forward reaction, to "
      "reduce the number of gas particles and so reduce the pressure. Hence an increase in pressure increases the "
      "amount of methanol."),
    P(B("Temperature:") + " given that @<i>H</i> is negative, the forward reaction is exothermic. A decrease in "
      "temperature shifts the position of equilibrium to the right, favouring the forward exothermic reaction, to "
      "increase the temperature. Hence a decrease in temperature increases the amount of methanol."),
]
SOL[15] = [
    PC("[OH^-^] = <i>K</i>~w~/[H^+^] = 2.42 × 10^-14^ ÷ 10^-7.40^ = 6.08 × 10^-7^ mol dm^-3^"),
]
SOL[16] = [
    P(B("A") + " is correct. H^+^ does not contain any electrons, so the total number of electrons in CO~3~^2-^ and "
      "HCO~3~^-^ is the same (32 electrons)."),
    P(B("B") + " is incorrect. The blood buffer system consists of H~2~CO~3~ and HCO~3~^-^."),
    P(B("C") + " is incorrect. CO~3~^2-^ can only exhibit basic properties (as the conjugate base of HCO~3~^-^), "
      "but HCO~3~^-^ can exhibit both acidic properties (as the conjugate acid of CO~3~^2-^) and basic properties "
      "(as the conjugate base of H~2~CO~3~)."),
    P(B("D") + " is incorrect. They are a conjugate acid-base pair because they differ by one proton (H^+^). A "
      "random combination of a weak acid and a weak base does not make a conjugate acid-base pair."),
]
SOL[17] = [
    P("Graph " + B("1") + " is correct. α increases as the volume of water increases, as the position of "
      "equilibrium of HA(aq) ⇌ H^+^(aq) + A^-^(aq) shifts right (the side with more species is favoured on "
      "dilution). α tapers off near 1."),
    P("Graph " + B("2") + " is correct. pH increases as the volume of water increases, as [H^+^] decreases. As it "
      "is an acidic solution, the pH tapers off near pH 7."),
    P("Graph " + B("3") + " is incorrect. <i>K</i>~a~ does not vary with dilution; it is only affected by "
      "temperature."),
]
SOL[18] = [
    P("Let the solubility of the salt be <i>y</i> mol dm^-3^."),
    PC("Ca~3~X~2~(s) ⇌ 3Ca^2+^(aq) + 2X^3-^(aq)"),
    P("At equilibrium, [Ca^2+^] = 3<i>y</i> mol dm^-3^ and [X^3-^] = 2<i>y</i> mol dm^-3^."),
    PC("<i>K</i>~sp~ = [Ca^2+^]^3^[X^3-^]^2^"),
    PC("<i>S</i> = (3<i>y</i>)^3^(2<i>y</i>)^2^"),
    PC("<i>S</i> = 108<i>y</i>^5^"),
    PC("<i>y</i> = (" + fr("<i>S</i>", "108") + ")<sup>1/5</sup>"),
    PC("[Ca^2+^(aq)] = 3<i>y</i> = 3(" + fr("<i>S</i>", "108") + ")<sup>1/5</sup>"),
]
SOL[19] = [
    P(B("Statement 1:") + " let the concentrations of Cl^-^ and CrO~4~^2-^ each be <i>x</i> mol dm^-3^."),
    PC("<i>K</i>~sp~(AgCl) = [Ag^+^][Cl^-^]"),
    PC("1.0 × 10^-20^ = [Ag^+^](<i>x</i>)"),
    PC("[Ag^+^] required for precipitation = " + fr("1.0 × 10^-20^", "<i>x</i>") + " mol dm^-3^"),
    PC("<i>K</i>~sp~(Ag~2~CrO~4~) = [Ag^+^]^2^[CrO~4~^2-^]"),
    PC("2.5 × 10^-22^ = [Ag^+^]^2^(<i>x</i>)"),
    PC("[Ag^+^] required for precipitation = " + RT(fr("2.5 × 10^-22^", "<i>x</i>")) + " mol dm^-3^"),
    P("The [Ag^+^] required for precipitation of AgCl is lower, so AgCl should precipitate first. Hence statement "
      + B("1") + " is incorrect."),
    P(B("Statement 2:") + " incorrect, as <i>K</i>~sp~ is only affected by temperature."),
    P(B("Statement 3:") + " correct, as NH~3~ forms the soluble complex [Ag(NH~3~)~2~]^+^, resulting in a decrease "
      "in [Ag^+^]. The positions of equilibrium of AgCl ⇌ Ag^+^ + Cl^-^ and Ag~2~CrO~4~ ⇌ 2Ag^+^ + CrO~4~^2-^ "
      "shift right, favouring the dissolution of both precipitates."),
]
SOL[20] = [
    P(O("A") + " is incorrect. Homolytic fission of C–H bonds occurred."),
    P(O("B") + " is correct. There are 3 possible constitutional isomeric forms of R•."),
    IMG(20),
    P(O("C") + " is incorrect. The dimer of R• is C~24~H~30~, not C~24~H~32~. The dimer is a trace product formed "
      "from R• in the termination step."),
    P(O("D") + " is incorrect. There are two pairs of enantiomers."),
    IMG(20),
]

# ============================================================== 21 - 30
SOL[21] = [
    IMG(21),
    P("Organic products from the parts labelled a, b and d after oxidation:"),
    IMG(21),
    P("Inorganic products from the part labelled c: CO~2~, H~2~O"),
    P("Note: ethanedioic acid can be oxidised by hot acidified KMnO~4~."),
    P("Hence 3 different organic molecules are formed."),
]
SOL[22] = [
    P(ST("1") + " is incorrect. C3 is sp^3^ hybridised with a tetrahedral arrangement, so the molecule is not "
      "planar."),
    P(ST("2") + " is correct. The p orbital of C2 overlaps sideways with both the p orbital of the oxygen atom and "
      "the π delocalised system of the benzene ring. Total delocalised π electrons = 6 electrons from the benzene "
      "ring + 4 electrons from the two C=O bonds."),
    P(ST("3") + " is correct. An sp^2^ hybrid orbital is smaller than an sp^3^ hybrid orbital due to its higher "
      "s-character. Therefore the C1–C2 sigma bond, involving sp^2^–sp^2^ orbital overlap, is shorter and stronger "
      "than the C2–C3 sigma bond, involving sp^2^–sp^3^ orbital overlap."),
]
SOL[23] = [
    P(ST("1") + " is incorrect. The trigonal planar arrangement around the aldehyde carbon allows CN^-^ to attack "
      "from either side of the plane, giving rise to a pair of enantiomeric products."),
    P(ST("2") + " is correct."),
    P("Nucleophilic addition: CH~3~CH~2~CHO + HCN -> CH~3~CH~2~CH(OH)CN"),
    P("Nucleophilic substitution: CH~3~CH~2~CH(OH)Cl + CN^-^ -> CH~3~CH~2~CH(OH)CN + Cl^-^"),
    P(ST("3") + " is incorrect. Ketones are less reactive than aldehydes for both steric and electronic reasons. "
      "The presence of one more electron-donating alkyl group makes the carbonyl carbon less electron deficient, "
      "so it is less attractive to nucleophiles. It also results in greater steric hindrance to nucleophilic "
      "attack."),
]
SOL[24] = [
    P(B("A") + " gives a positive iodoform test."),
    P(B("B") + " undergoes alkaline hydrolysis, but gives a negative iodoform test. " + B("B") + " is compound " +
      B("X") + "."),
    P(B("C") + " undergoes alkaline hydrolysis, and the alcohol formed gives a positive iodoform test."),
    P(B("D") + " undergoes alkaline hydrolysis, and the alcohol formed gives a positive iodoform test."),
    IMG(24),
]
SOL[25] = [
    P(O("A") + " is incorrect. LiAlH~4~ in dry ether does <u>not reduce alkenes</u>."),
    P(O("B") + " is correct. Bromoethane undergoes elimination to give an alkene using ethanolic NaOH, heating "
      "under reflux."),
    P(O("C") + " is incorrect. To obtain an aldehyde from a primary alcohol requires <u>acidified K~2~Cr~2~O~7~</u>, "
      "heating with immediate distillation."),
    P(O("D") + " is incorrect. To obtain a primary amine from bromoethane requires heating with excess ethanolic "
      "NH~3~ <u>in a sealed tube</u>."),
]
SOL[26] = [
    P("Acidic hydrolysis of the amide functional group in mezlocillin gives the following product, with molecular "
      "formula C~8~H~10~O~2~NCl."),
    IMG(26),
    P("<i>M</i>~r~ = 8(12.0) + 10(1.0) + 2(16.0) + 14.0 + 35.5 = 187.5"),
]
SOL[27] = [
    IMG(27),
    IMG(27),
    IMG(27),
    P(O("D") + ": this product is not formed via pinacol rearrangement."),
]
SOL[28] = [
    PC("<i>Q</i> = <i>It</i>"),
    P("Based on this equation, a larger current or a longer time increases the amount of copper deposited. The "
      "concentration of Cu^2+^ does not affect the amount of copper deposited."),
]
SOL[29] = [
    P("Cu^2+^ in water: [Cu(H~2~O)~6~]^2+^, blue colour (absorbs yellow)."),
    P("Cu^2+^ in concentrated HCl: [CuCl~4~]^2-^, yellow colour (absorbs purple)."),
    P("Visible light and energy:"),
    TBL([["red", "orange", "yellow", "green", "blue", "purple"],
         ["least energy", "", "", "", "", "most energy"]]),
    P("Energy gap in the blue complex, [Cu(H~2~O)~6~]^2+^, corresponds to yellow visible light:"),
    UL(["smaller energy gap between d orbitals", "weaker repulsion between ligands and d orbitals"]),
    P("Energy gap in the yellow complex, [CuCl~4~]^2-^, corresponds to purple visible light:"),
    UL(["larger energy gap between d orbitals", "stronger repulsion between ligands and d orbitals"]),
]
SOL[30] = [
    P("From the Data Booklet:"),
    P("Reduction processes:"),
    PC(ES + "(V^3+^/V^2+^) = −0.26 V"),
    PC(ES + "(VO^2+^/V^3+^) = +0.34 V"),
    PC(ES + "(VO~2~^+^/VO^2+^) = +1.00 V"),
    P("Oxidation processes:"),
    P(ES + "(Pb^2+^/Pb) = −0.13 V. Since Pb is added in excess and this is the most negative " + ES +
      " value, we only consider this process and ignore the others."),
    P(ES + "(Mn^2+^/Mn) = −1.18 V. Since Mn is added in excess and this is the most negative " + ES +
      " value, we only consider this process and ignore the others."),
    P(B("For addition of excess Pb:")),
    TBL([["<b>Oxidation process and " + ES + " value</b>", "<b>Reduction process and " + ES + " value</b>",
          "<b>" + ES + "~cell~ (" + ES + "~red~ − " + ES + "~ox~)</b>", "<b>Result</b>"],
         [ES + "(Pb^2+^/Pb) −0.13 V", ES + "(VO~2~^+^/VO^2+^) +1.00 V", "+1.13 V", "Spontaneous: VO^2+^ formed"],
         [ES + "(Pb^2+^/Pb) −0.13 V", ES + "(VO^2+^/V^3+^) +0.34 V", "+0.47 V", "Spontaneous: V^3+^ formed"],
         [ES + "(Pb^2+^/Pb) −0.13 V", ES + "(V^3+^/V^2+^) −0.26 V", "−0.13 V", "Not spontaneous: V^2+^ not formed"]]),
    P("Hence the final colour is green (V^3+^)."),
    P(B("For addition of excess Mn:")),
    TBL([["<b>Oxidation process and " + ES + " value</b>", "<b>Reduction process and " + ES + " value</b>",
          "<b>" + ES + "~cell~ (" + ES + "~red~ − " + ES + "~ox~)</b>", "<b>Result</b>"],
         [ES + "(Mn^2+^/Mn) −1.18 V", ES + "(VO~2~^+^/VO^2+^) +1.00 V", "+2.18 V", "Spontaneous: VO^2+^ formed"],
         [ES + "(Mn^2+^/Mn) −1.18 V", ES + "(VO^2+^/V^3+^) +0.34 V", "+1.52 V", "Spontaneous: V^3+^ formed"],
         [ES + "(Mn^2+^/Mn) −1.18 V", ES + "(V^3+^/V^2+^) −0.26 V", "+0.92 V", "Spontaneous: V^2+^ formed"]]),
    P("Hence the final colour is violet (V^2+^)."),
]

# ------------------------------------------------------------------- output
assert sorted(SOL) == list(range(1, 31))
out = {}
for q in sorted(SOL):
    out[str(q)] = '<div class="worked-solution">\n%s\n</div>' % "\n".join(SOL[q])

# ------------------------------------------------------------------- checks
assert len(KEY) == 30 and all(v in "ABCD" for v in KEY.values())
txt = subprocess.run(["pdftotext", "-layout", PDF, "-"], capture_output=True, text=True, check=True).stdout
heads = {}
for n, c in re.findall(r"(?m)^\s*(\d{1,2})\s+([A-D])\b", txt):
    heads.setdefault(int(n), c)
assert heads == KEY, ("school letter column", {q: (heads.get(q), KEY[q]) for q in KEY if heads.get(q) != KEY[q]})
for tok in ("0.00200", "0.00120", "+43 kJ", "−2127", "−238", "6.08", "64y", "5.228" if False else "108y", "187" if False else "C8H10O2NCl",
            "+1.13 V", "+0.47 V", "+2.18 V", "+1.52 V", "+0.92 V", "perpendicular", "C24H30"):
    assert tok in txt, tok
print("key counts", {c: sum(1 for v in KEY.values() if v == c) for c in "ABCD"})
assert len(ASSETS) == 10, len(ASSETS)
for q, html in out.items():
    own = len(re.findall(r'data-asset="RVHS_H2_P1_Q%s_ans-' % q, html))
    assert own == sum(1 for a in ASSETS if a["question"] == int(q)), q
    bad = re.findall(r".{0,15}[~^@∏√Օ].{0,15}", re.sub(r"<[^>]+>", "", html))
    assert not bad, ("unconverted notation", q, bad[:3])
    assert "%s" not in html and "%%" not in html and "\x00" not in html, q
    assert "\t" not in html and "  " not in html, ("tab/double space", q)
    assert not re.search(r"\b(rxn|eqm|conc|ppt|temp|amt|mins|POE|LE)\b|L\.E\.", re.sub(r"<[^>]+>", "", html)), ("short form", q)
    assert not re.search(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻₀-₉]", html), ("unicode super/subscript", q)
    assert not re.search(r"<(?![/a-z])", html), ("bare <", q)
    assert not re.search(r"\d x \d|\bl2\b|ethanamide|238|Oxidaiton|Cu\(Cl\)", html), ("school slip left", q)
assert "−283" in out["8"] and '[CuC<i class="el">l</i><sub>4</sub>]' in out["29"] and "VO<sub>2</sub><sup>2+</sup>" not in out["30"]

(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(ASSETS, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_key.json").write_text(json.dumps({str(k): v for k, v in KEY.items()}, indent=1), encoding="utf-8")
print("OK: 30 solutions, key %s, %d answer snips" % ("".join(KEY[i] for i in range(1, 31)), len(ASSETS)))
