"""MI 2024 H2 P1 (9729/01, 30 MCQ): typed worked solutions + answer key.

SOURCE: "MI 2024 Prelim H2 P1" Word PDF (25 pp; the docx twin holds the same). The school's key file is the question paper with
its working typed in BLUE under each question and the key option highlighted in yellow; the key table is printed on the last page
(AADCCBDDBB BAABBAAADD BCBDDDBAAC) and every solution ends "(Ans: X)" (STATED, asserted below). Solutions are typed in house
markup; only drawn answers are snipped (9 answer snips, crop_mi24_p1_answers.py: Q5, Q14 x2, Q16, Q20, Q22, Q25 x3).

Run:  python3 -m ingest.build_mi24_p1_answers <word.pdf> <outdir>
Writes worked_solutions.json, answer_assets.json, answer_key.json.

Standing rulings applied (user): fix typos and grammar, spell short forms in full (rxn, eqm, conc, soln, ppt, temp, LCP, IE, amt,
L.E., I.E., m.p., w.r.t.), keep state symbols and symbols; school source labels and the "(Ans: X)" lines dropped (the key is stored
separately). Departures from the school's text (CHANGES): Q9 "(105)V" -> (10^5^)V (lost superscript); Q27 "0.008188" -> 0.008118 (typo) and
"Q = nF = ... J" -> C (unit); Q17 ethene typed CH2=CH2 (school "CH2CH2"); Q8 aside "(which students should know)" dropped.
Left as printed: Q23's working gives the initial pH as 11.68 while option 3 says 11.84 (option 3 is false; key unchanged).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

PDF, OUT = sys.argv[1], Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

#        1-10          11-20         21-30
KEY = dict(enumerate("AADCCBDDBB" "BAABBAAADD" "BCBDDDBAAC", 1))
# the letter each school solution states ("Answer: X"); all 30 are stated
STATED = dict(KEY)
MINUS, TIMES, DELTA = "−", "×", "∆"
CHANGES = []


def fx(s):
    """mini-notation -> html:  H~2~O  x^2+^  ->  <->  @H  (l) Cl Al LiAlH"""
    s = re.sub(r"~([^~]*)~", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([^^]*)\^", lambda m: "<sup>%s</sup>" % m.group(1).replace("-", MINUS), s)
    s = s.replace("<->", "⇌").replace("->", "→").replace("@", DELTA)
    s = re.sub(r"Cl(?![a-z])", 'C<i class="el">l</i>', s)
    s = re.sub(r"(?<![A-Za-z])Al(?![a-z])", 'A<i class="el">l</i>', s)
    s = s.replace("LiAlH", 'LiA<i class="el">l</i>H')
    return s


def fr(n, d):
    return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (fx(n), fx(d))


def P(s):
    return '<p><span class="ans">%s</span></p>' % fx(s)


def PC(s):
    return '<p class="c"><span class="ans">%s</span></p>' % fx(s)


def TBL(rows):
    return '<table class="cmp">%s</table>' % "".join(
        "<tr>%s</tr>" % "".join("<td>%s</td>" % fx(c) for c in r) for r in rows)


ASSETS = []


def _reg(q, k):
    path = "MI_H2_P1_Q%d_ans-%d_2024.png" % (q, k)
    ASSETS.append({"question": q, "slot": "ans-%d" % k, "path": path,
                   "offset": 1 + sum(1 for a in ASSETS if a["question"] == q)})
    return path


def IMG(q, k):
    """figure on its own line"""
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % _reg(q, k)


INLINE_STYLE = "display:inline;vertical-align:middle;margin:0 .15em;border:0"


def IMGL(q, k):
    """figure inline in a sentence (the stylesheet makes img.ws-fig a block, so override it)"""
    return '<img class="ws-fig" data-asset="%s" alt="" style="%s">' % (_reg(q, k), INLINE_STYLE)


def IMGI(q, k):
    """figure inside a table cell or a sentence"""
    return '<img class="ws-fig" data-asset="%s" alt="">' % _reg(q, k)


OK = "✓"
NO = "✗"
STD = '<span class="pl-sym">⦵</span>'
E_STD = "<i>E</i>" + STD
DH = "@<i>H</i>"
DS = "@<i>S</i>"
DG = "@<i>G</i>"
KSP = "<i>K</i>~sp~"
LL = "<i>L</i>"


def O(letter):
    return "Option <b>%s</b>" % letter


def ST(n):
    return "Statement <b>%s</b>" % n




SUPSTD = '<sup>' + STD + '</sup>'
DH_ATOM = DH + SUPSTD + "~atom~"


def O(letter):
    return "Option <b>%s</b>" % letter


def ST(n):
    return "Statement <b>%s</b>" % n


PSO3 = "<i>p</i><sub>SO<sub>3</sub></sub>"
PSO2 = "<i>p</i><sub>SO<sub>2</sub></sub>"
PO2 = "<i>p</i><sub>O<sub>2</sub></sub>"

SOL = {}

# ============================================================== 1 - 10
SOL[1] = [
    P(ST("1") + " is true. 1 mol of carbon contains 1 × 6.02 × 10^23^ atoms (Avogadro's number)."),
    P(ST("2") + " is true. Mass of C = amount × <i>A</i>~r~ = 1 × 12.0 = 12.0 g."),
    P(ST("3") + " is not true. 1 mol of C contains 6 mol of protons and 6 mol of electrons."),
    P(ST("4") + " is not true. Carbon is a solid at room temperature and pressure and is not a gas (24.0 dm^3^ is the molar volume of "
      "a gas), so C occupies a volume that depends on the density of the allotrope."),
]
SOL[2] = [
    P("<i>M</i>~r~ of C~8~H~9~NO~2~ = 8(12.0) + 9(1.0) + 14.0 + 2(16.0) = 151.0"),
    P("Mass of nitrogen in one pill = " + fr("14.0", "151.0") + " × 0.500 g = 0.04636 g = 0.046 g"),
]
SOL[3] = [
    P("A Brønsted-Lowry acid is a H^+^ donor, while a Brønsted-Lowry base is a H^+^ acceptor."),
    P("The N atom in NH~3~ has a lone pair which can be donated (<u>Lewis base</u>) into the energetically accessible vacant 2p orbital "
      "of B in BF~3~ (Lewis acid)."),
]
SOL[4] = [
    P(O("A") + " is true. The oxidation number of I in IO~3~^-^ is +5 and it decreases to 0 in I~2~ (reduced)."),
    P(O("B") + " is true. The oxidation number of I in I^-^ is −1 and it increases to 0 in I~2~ (oxidised)."),
    P(O("C") + " is not true. Disproportionation is when one species is simultaneously oxidised and reduced. Here, two different "
      "species are oxidised and reduced separately (to form the same product), which is the reverse of disproportionation, called "
      "comproportionation."),
    P(O("D") + " is true. The oxidation numbers of both I atoms must be the same (no electronegativity difference between the two "
      "atoms) and must add up to 0 (no overall charge)."),
]
SOL[5] = [
    IMG(5, 1),
    P(O("A") + " is true. Spherically shaped orbitals are s orbitals, and an element in Period 3 has electrons in the 1s, 2s and 3s "
      "orbitals."),
    P(O("B") + " is true. The outermost shell of a Period 3 element contains the 3s, 3p and 3d subshells. The dumb-bell shaped orbitals "
      "are the three 3p orbitals, oriented perpendicularly to each other: 3p~x~, 3p~y~, 3p~z~."),
    P(O("C") + " is not true. The orbitals with four lobes are the 3d orbitals (3d~xy~, 3d~yz~, 3d~xz~, 3d~x^2^−y^2^~) and there are only "
      "4, not 5, of them. The 3d~z^2^~ orbital has two lobes and a ring."),
    P(O("D") + " is true. The outermost shell can contain 2 + 6 + 10 = 18 electrons (&gt; 8): 1 orbital × 2e^-^ = 2e^-^ in 3s, 3 orbitals "
      "× 2e^-^ = 6e^-^ in 3p, 5 orbitals × 2e^-^ = 10e^-^ in 3d."),
]
SOL[6] = [
    P("Angle of deflection ∝ " + fr("charge", "mass")),
    P("Angle of deflection = <i>k</i>(" + fr("charge", "mass") + ")"),
    P("+8.5 = <i>k</i>(" + fr("+1", "23") + "), so <i>k</i> = +195.5"),
    P("Angle of deflection = (+195.5)(" + fr("−3", "31") + ") = −18.9°"),
]
SOL[7] = [
    P(ST("1") + " is true. Carbon forms giant covalent structures such as graphite (each C covalently bonded to 3 other C atoms) or "
      "diamond (each C covalently bonded to 4 other C atoms)."),
    P(ST("2") + " is true. In graphite, each layer of C atoms (in a hexagonal repeating pattern) is not covalently bonded to the "
      "adjacent layers but has only weak instantaneous dipole–induced dipole attractions between them."),
    P(ST("3") + " is true. In diamond, the C atoms are arranged tetrahedrally in a giant repeating pattern (lattice)."),
]
SOL[8] = [
    P("Element J is electrically conductive in both the solid and liquid states, so it is a metal with delocalised electrons. Two such "
      "metals that are liquid at 35 °C are mercury and gallium."),
    P("Element K is a gas that does not conduct electricity, so it has a simple molecular structure (for example H~2~, N~2~, O~2~, F~2~ "
      "and Cl~2~)."),
    P("The compound is formed between a metal and a non-metal."),
    P(O("A") + " is true. The compound tends to be ionic, which can conduct electricity in the molten state due to the presence of "
      "mobile ions, which act as mobile charge carriers."),
    P(O("B") + " is true. AlCl~3~ is an example of a non-polar molecule formed between a metal and a non-metal. By extending the "
      "properties of Group 13 metals, GaCl~3~ should similarly be a non-polar simple molecule."),
    P(O("C") + " is true. Metals that form M^2+^ cations form an ionic compound with the formula JK~2~. In this case, mercury forms "
      "HgCl~2~."),
    P(O("D") + " is false. Both ionic compounds and simple covalent compounds do not contain delocalised electrons."),
]
SOL[9] = [
    P("Regardless of the identity of the gas, as long as the behaviour is ideal, it follows <i>pV</i> = <i>nRT</i>."),
    P(O("A") + " is false. 1 mol of an ideal gas occupies 24.0 dm^3^ at room temperature and pressure, not 22.7 dm^3^."),
    P("<i>pV</i> = <i>nRT</i><br>(101325)<i>V</i> = 1(8.31)(293)<br><i>V</i> = 0.0240 m^3^ = 24.0 dm^3^"),
    P(O("B") + " is true."),
    P("<i>pV</i> = <i>nRT</i><br>(10^5^)<i>V</i> = (1.06)(8.31)(273)<br><i>V</i> = 0.024047 m^3^ = 24.047 dm^3^ = 24.0 dm^3^ (3 s.f.)"),
    P(O("C") + " is false. For a gas to turn into a liquid, the molecules come closer together and attract each other, forming "
      "significant intermolecular forces of attraction and releasing energy. Ideal gases do not have intermolecular forces of "
      "attraction and theoretically remain as a gas even when approaching absolute zero (0 K)."),
    P(O("D") + " is false. <i>p</i> = <i>cRT</i>, so at constant <i>p</i>, <i>c</i> is inversely proportional to <i>T</i>. Hence the "
      "concentration of the gas decreases when the temperature increases."),
]
SOL[10] = [
    P(fr("<i>p</i>~1~<i>V</i>~1~", "<i>T</i>~1~") + " + " + fr("<i>p</i>~2~<i>V</i>~2~", "<i>T</i>~2~") + " = "
      + fr("<i>p</i>~t~<i>V</i>~t~", "<i>T</i>~t~")),
    P(fr("(80)(2.5)", "273 − 43") + " + " + fr("(39)(5.5)", "273 − 97") + " = " + fr("(59)(2.5 + 5.5)", "<i>T</i>~t~")),
    P("0.8696 + 1.219 = " + fr("472", "<i>T</i>~t~")),
    P("<i>T</i>~t~ = 226 K = 226 − 273 = −47 °C"),
]

# ============================================================== 11 - 20
SOL[11] = [
    P("The standard enthalpy change of atomisation, " + DH_ATOM + ", is the energy change when 1 mole of gaseous atoms is formed from its "
      "element in its standard state under standard conditions of 298 K and 1 bar."),
    P(O("A") + " is false. Br~2~ is a liquid, not a gas, as an element in its standard state."),
    P(O("B") + " is true. Mercury exists as a liquid metal."),
    P(O("C") + " is false. Liquid water is a compound, not an element, and it turned into gaseous molecules instead of atoms. This "
      "equation represents the enthalpy change of vaporisation."),
    P(O("D") + " is false. The product should be Na(g) atoms, not Na^+^(g) ions. This equation represents " + DH_ATOM
      + " + first ionisation energy."),
]
SOL[12] = [
    P(O("A") + " is true. LE + @<i>H</i>~soln~ = Σ@<i>H</i>~hyd~. Rearranging, @<i>H</i>~soln~ = Σ@<i>H</i>~hyd~ − LE."),
    P("Since both LE and @<i>H</i>~hyd~ are exothermic (negative in value), the term −LE is positive. For the overall value to be "
      "positive, −LE must be larger in magnitude than Σ@<i>H</i>~hyd~. Hence the lattice energy must be more exothermic than "
      "Σ@<i>H</i>~hyd~."),
    P(O("B") + " is false (see the explanation for A)."),
    P("Options <b>C</b> and <b>D</b> are false because this explanation is for why an ionic compound is soluble or insoluble in water, "
      "but not about why the dissolution is endothermic. It includes heat transfer from the surrounding water into the dissolution "
      "process, resulting in the temperature drop of the water (an endothermic process)."),
]
SOL[13] = [
    P("The lone pair of electrons on C of CH~2~N~2~ is donated (nucleophile / Lewis base) into the electrophilic carbon atom of R–COCl, "
      "resulting in heterolytic cleavage of the C–Cl bond and producing Cl^-^ as the leaving group (<b>substitution</b>)."),
    P("Hence the overall reaction is a nucleophilic substitution."),
]
SOL[14] = [
    P(ST("1") + " is true. A chiral carbon exists (*), which means orphenadrine can exist as enantiomers (non-superimposable mirror "
      "images of each other)."),
    IMG(14, 1),
    P(ST("2") + " is true. The tertiary amine group is basic (therefore p<i>K</i>~a~ &gt; 7, or p<i>K</i>~b~ &lt; 7, at 25 °C) as it has a "
      "lone pair of electrons on N which can be donated to a H^+^."),
    IMG(14, 2),
    P(ST("3") + " is not true. The molecular formula of orphenadrine is C~18~H~23~NO (not 16 carbons)."),
]
SOL[15] = [
    P("There are 3 types of reaction that could take place."),
    P("<b>Free radical substitution</b> of an H atom with Br on the alkyl side chain. This is possible as UV light is present."),
    P("<b>Electrophilic addition</b> of Br~2~ across the alkene C=C. This takes place the most readily, without heat or UV, so option "
      "<b>A</b> is eliminated. Br~2~ is in the non-polar organic solvent CCl~4~ and water (a nucleophile) is absent to interfere in "
      "the second step of the electrophilic addition, so option <b>D</b> is eliminated."),
    P("<b>Electrophilic substitution</b> of the benzene ring. In the absence of a halogen carrier (such as AlCl~3~ or FeBr~3~), Br~2~ is "
      "not sufficiently electrophilic (the induced δ^+^ is not electron deficient enough) for reaction with the benzene ring. "
      "Electrophilic substitution will not take place under the given conditions, so option <b>C</b> is eliminated."),
]
SOL[16] = [
    IMG(16, 1),
    P(ST("1") + " is true. The carbon–carbon bonds in benzene have identical lengths of 139 pm each. This is roughly between those of a "
      "C=C double bond (134 pm) and a C–C single bond (154 pm), which implies that the C–C bond in benzene is stronger than a C–C "
      "single bond but weaker than a C=C double bond."),
    P(ST("2") + " is not true. Benzene has a simple molecular structure. Although benzene has delocalised electrons across its six C "
      "atoms in one molecule, the delocalised electrons are unable to move from one molecule of benzene to another (the electrons "
      "are localised within the molecule). Therefore benzene is unable to conduct electricity."),
    P(ST("3") + " is true. All carbon atoms in benzene are sp^2^ hybridised (3 bond pairs and 0 lone pairs), which gives a trigonal "
      "planar shape, and all the atoms form a planar molecule."),
    P(ST("4") + " is not true. Benzene does not contain C=C double bonds but a delocalised π electron cloud of 6 electrons in a ring, "
      "which results in aromatic stability. Electrophilic addition would disrupt the aromatic stability (which requires extremely "
      "harsh conditions to achieve). Therefore benzene does not undergo electrophilic addition, but undergoes electrophilic "
      "substitution instead to maintain the aromatic stability."),
]
SOL[17] = [
    P("In aqueous NaOH, nucleophilic substitution takes place:"),
    PC("CH~3~CH~2~Cl + OH^-^ -> CH~3~CH~2~OH (<b>Q</b>) + Cl^-^"),
    P("In ethanolic NaOH, elimination takes place:"),
    PC("CH~3~CH~2~Cl -> CH~2~=CH~2~ (<b>T</b>) + HCl"),
    P(O("A") + " is true. CH~3~CH~2~OH (<b>Q</b>) has 2 more H atoms and 1 more O atom (an additional 18.0) than CH~2~=CH~2~ (<b>T</b>)."),
    P(O("B") + " is false. While both are simple covalent compounds, CH~3~CH~2~OH (<b>Q</b>) is polar but CH~2~=CH~2~ (<b>T</b>) is "
      "non-polar."),
    P(O("C") + " is false. CH~3~CH~2~OH (<b>Q</b>) does not contain a chiral carbon, so it does not exist as enantiomers. Each carbon "
      "in <b>Q</b> is bonded to at least two identical groups (at least two C–H)."),
    P(O("D") + " is false. CH~2~=CH~2~ (<b>T</b>) does not contain the highly electronegative F, O or N atoms and hence does not have "
      "hydrogen bonding between its molecules (only instantaneous dipole–induced dipole attractions)."),
]
SOL[18] = [
    P("Options <b>A</b> and <b>C</b>: both N~a~ and N~b~ have one lone pair (non-bonding)."),
    P("For atom N~a~, the orbitals can be thought of as either sp^3^ hybridised (3 single bonds + 1 lone pair = 4 electron domains) or "
      "sp^2^ hybridised with the lone pair in the p orbital. In this case, the sp^2^ orbitals lie in the plane with the p orbital "
      "extending out perpendicular to the plane, which can overlap sideways with the existing π electron clouds on both sides to "
      "form a continuous ring of delocalised π electrons. Since the lone pair can delocalise, it is less available for donation to "
      "H^+^, hence N~a~ is a weaker base."),
    P("For atom N~b~, the hybridisation is sp^2^ (2 bonds + 1 lone pair = 3 electron domains) with one unhybridised p orbital involved "
      "in the π bond. The lone pair therefore exists in one of the three sp^2^ orbitals that lie in the plane, pointing outwards from "
      "the ring. Since this sp^2^ orbital with the lone pair is not perpendicular to the plane, the lone pair is not delocalised and "
      "is more available for donation to H^+^, hence N~b~ is a stronger base than N~a~."),
    P("(For the A-level syllabus, hybridisation is only applied to carbon in organic chemistry and is usually not extended to atoms with "
      "lone pairs.)"),
    P(O("B") + " is not true. Nucleophilic substitution of Cl with OH^-^ does not take place because (a) the 3p orbital of Cl overlaps "
      "with the π electron cloud of the benzene ring, which strengthens the C–Cl bond so that the energy is insufficient to break it, "
      "and (b) the approach of the OH^-^ nucleophile is hindered by repulsion from the high electron density of the benzene ring."),
    P(O("D") + " is not true. The C–O–C ether functional group is not taught and is not the same as an ester. No product of hydrolysis "
      "or phenol is formed, so there is no reaction with neutral FeCl~3~."),
]
SOL[19] = [
    P("For 85% of the reaction to have taken place, it would have passed 50% (one half-life) and 75% (two half-lives) but not yet "
      "reached 87.5% (three half-lives)."),
    P("Students are only required to know that the time taken is more than 2 half-lives, i.e. more than 21.2 hours (2 × 10.6), to work "
      "out that <b>D</b> is the answer."),
    P("The calculation is as follows:"),
    P("[reactant]~remaining~ = [reactant]~initial~ × (½)^<i>n</i>^, where <i>n</i> = number of half-lives"),
    P("15 = 100 × (½)^<i>n</i>^"),
    P("lg(15 / 100) = <i>n</i> lg(½)"),
    P("<i>n</i> = lg(0.15) / lg(0.5) = 2.737"),
    P("Time elapsed = 2.737 × 10.6 = 29.0 hours"),
]
SOL[20] = [
    P("For a lactose-intolerant person (very low [lactase]) who drank milk, [lactose] ≫ [lactase], i.e. [substrate] ≫ [enzyme]. "
      "(Option <b>A</b> is true.)"),
    IMG(20, 1),
    P("At high [substrate], the graph is a horizontal straight line. This is because all the active sites of the enzyme are used up, so "
      "increasing [lactose] does not increase the rate of reaction. The order of reaction with respect to [lactose] is therefore 0 "
      "(the rate is independent of [lactose] in this region). (Option <b>B</b> is true.)"),
    P(O("C") + " is true. The activity of enzymes is usually specific, i.e. lactase only catalyses the hydrolysis of lactose and not "
      "other substrates or molecules."),
    P(O("D") + " is false. The average kinetic energy depends only on temperature and not on the lower [lactase]."),
]

# ============================================================== 21 - 30
SOL[21] = [
    P("<i>K</i>~p~ = " + fr(PSO3 + "^2^", PSO2 + "^2^" + PO2)),
    P("Let " + PO2 + " = <i>x</i>, therefore " + PSO2 + " = 2<i>x</i>."),
    P("5 = " + fr("(25.6)^2^", "(2<i>x</i>)^2^(<i>x</i>)")),
    P("4<i>x</i>^3^ = 131.072"),
    P("<i>x</i>^3^ = 32.768"),
    P("<i>x</i> = " + PO2 + " = 3.2 atm"),
    P(PSO2 + " = 2<i>x</i> = 2(3.2) = 6.4 atm"),
]
SOL[22] = [
    IMG(22, 1),
    P("The mid-point of the equivalence line on the titration curve is between pH 7 and 8, which falls within the working pH range of "
      "phenol red (6.4–8.0), where the colour change will be the most obvious."),
]
SOL[23] = [
    P("At ½<i>V</i>~eq~, half of the weak base has been neutralised to form the conjugate acid. At this point, the solution is a buffer "
      "at maximum buffer capacity, so pOH = p<i>K</i>~b~ = 3.32."),
    P("As the question does not state that the temperature was 25 °C, check p<i>K</i>~w~ to see whether it is 14 (<i>T</i> = 25 °C) or "
      "not."),
    P("p<i>K</i>~w~ = pH + pOH<br>= 10.54 + 3.32<br>= 13.84"),
    P("Since p<i>K</i>~w~ is lower than 14, water has self-ionised more at this temperature, so the temperature is higher than 25 °C "
      "(more energy is available for water to dissociate). <b>Statement 1 is true.</b>"),
    P("Amount of propylamine = 0.0300 × 0.100 = 0.00300 mol = amount of HCl required<br>Volume of HCl required = 0.00300 ÷ 0.150 = "
      "0.0200 dm^3^ = 20.0 cm^3^ <b>(statement 2 is true)</b>"),
    P("As propylamine is a weak base,<br>[OH^-^] ≈ √([propylamine]~initial~ × <i>K</i>~b~)<br>≈ √(0.100 × 10^-3.32^)<br>≈ "
      "√(10^-1^ × 10^-3.32^)<br>≈ √(10^-4.32^)<br>≈ 10^-2.16^"),
    P("Initial pH of propylamine = 13.84 − pOH<br>= 13.84 − (−lg 10^-2.16^)<br>= 13.84 − 2.16<br>= 11.68 <b>(statement 3 is not true, as "
      "p<i>K</i>~w~ is not 14)</b>"),
]
SOL[24] = [
    P("For precipitation to occur, ionic product ≥ <i>K</i>~sp~."),
    TBL([["MgCO~3~", "CaCO~3~", "Ag~2~CO~3~"],
         ["Ionic product = <i>K</i>~sp~ = [Mg^2+^][CO~3~^2-^]", "Ionic product = <i>K</i>~sp~ = [Ca^2+^][CO~3~^2-^]",
          "Ionic product = <i>K</i>~sp~ = [Ag^+^]^2^[CO~3~^2-^]"],
         ["3.6 × 10^-8^ = (0.002)[CO~3~^2-^]<br>[CO~3~^2-^] for precipitation<br>= 3.6 × 10^-8^ / 0.002<br>= 1.8 × 10^-5^ mol dm^-3^",
          "2.8 × 10^-9^ = (0.002)[CO~3~^2-^]<br>[CO~3~^2-^] for precipitation<br>= 2.8 × 10^-9^ / 0.002<br>= 1.4 × 10^-6^ mol dm^-3^",
          "8.4 × 10^-12^ = (0.002)^2^[CO~3~^2-^]<br>[CO~3~^2-^] for precipitation<br>= 8.4 × 10^-12^ / (0.002)^2^<br>= 2.1 × 10^-6^ mol dm^-3^"],
         ["Highest [CO~3~^2-^] for precipitation, so <b>last</b>", "Lowest [CO~3~^2-^] for precipitation, so <b>first</b>",
          "<b>second</b>"]]),
]
SOL[25] = [
    P("For <b>A</b>, electrical conductivity increases from Na to Al, then drops to semiconductor Si, and to 0 from phosphorus to chlorine "
      "(the graph goes up, then down and flatlines). The chlorides and oxides of Period 3 elements do not conduct electricity in "
      "their standard states."),
    P("For <b>B</b>, electronegativity increases across the period due to increasing nuclear charge and a negligible change in the "
      "shielding effect, so the effective nuclear charge increases and the attraction for the outermost electron increases (the graph "
      "is an increasing line)."),
    P("For <b>C</b>,"),
    TBL([["melting point trend for Period 3 elements<br>" + IMGI(25, 1),
          "From Na to Al, the strength of metallic bonding increases as the number of delocalised electrons increases. Si has the "
          "highest melting point due to the very strong covalent bonds in its giant covalent structure. P~4~, S~8~, Cl~2~ and Ar have "
          "very low melting points due to weak instantaneous dipole–induced dipole attractions."],
         ["melting point trend for Period 3 oxides<br>" + IMGI(25, 2),
          "From Na~2~O to MgO, the melting point increases as the magnitude of the lattice energy increases (higher charge and smaller "
          "ionic radius). The melting point drops after MgO, from Al~2~O~3~ to P~4~O~10~, due to the increase in covalent character "
          "(increasing charge density): Al~2~O~3~ is ionic with covalent character, SiO~2~ is giant covalent, and P~4~O~10~ and SO~3~ are "
          "simple molecular. SO~3~ has a smaller electron cloud than P~4~O~10~ and hence weaker instantaneous dipole–induced dipole "
          "attractions (hence the lowest melting point)."],
         ["melting point trend for Period 3 chlorides<br>" + IMGI(25, 3),
          "NaCl and MgCl~2~ are giant ionic, so have high melting points (dropping slightly due to the increase in covalent character "
          "from the increase in charge density of the cation).<br><br>AlCl~3~, SiCl~4~ and PCl~5~ are simple molecular, so have low "
          "melting points. The variation in melting point among these three is due to the strength of instantaneous dipole–induced "
          "dipole attractions (electron cloud size)."]]),
    P("For <b>D</b>, the pH of Period 3 oxides in water:<br>Na~2~O dissolves in water to form a solution of pH ≈ 13–14.<br>MgO dissolves "
      "slightly in water to form a solution of pH ≈ 8–9.<br>Al~2~O~3~ and SiO~2~ are insoluble in water, hence pH = 7 (neutral).<br>"
      "P~4~O~6~ / P~4~O~10~ dissolve readily in water to form H~3~PO~3~ / H~3~PO~4~ respectively, pH ≈ 3.<br>SO~2~ / SO~3~ dissolve "
      "readily in water to form H~2~SO~3~ / H~2~SO~4~ respectively, pH ≈ 2."),
]
SOL[26] = [
    P("X turns litmus red, so X is acidic (option <b>A</b> is eliminated as NaCl forms a neutral solution in water)."),
    P("X is highly soluble in water (option <b>B</b> is eliminated as MgO has low solubility in water)."),
    P("Y is slightly soluble in water (option <b>C</b> is eliminated as SiO~2~ is insoluble in water)."),
    P("Y turns litmus blue, so Y is basic (MgO fits, and AlCl~3~ is acidic and fits the description for X)."),
]
SOL[27] = [
    P("Volume of gold = 1381 × 6 × 10^-5^ = 0.08286 cm^3^"),
    P("Mass of gold = 19.3 × 0.08286 = 1.5992 g"),
    P("Amount of gold = 1.5992 / 197 = 0.008118 mol"),
    P("Amount of electrons = 0.008118 × 3 = 0.024353 mol"),
    P("<i>Q</i> = <i>nF</i> = 0.024353 × 96500 = 2350 C"),
    P("<i>t</i> = <i>Q</i> / <i>I</i> = 2350 / 1 = 2350 s"),
]
SOL[28] = [
    P("For the anodisation of aluminium, the reactions are:"),
    P("Reaction at the Al anode: 2H~2~O(l) -> 4H^+^(aq) + O~2~(g) + 4e^-^<br>4Al(s) + 3O~2~(g) -> 2Al~2~O~3~(s) "
      "<b>(statement 1 is true and statement 2 is not true)</b>"),
    P("Reaction at the Pt cathode: 2H^+^(aq) + 2e^-^ -> H~2~(g)"),
    P("Overall reaction: 2Al(s) + 3H~2~O(l) -> Al~2~O~3~(s) + 3H~2~(g)"),
    P("2 mol of Al(s) forms 1 mol of Al~2~O~3~(s). The mass increases from 2(27.0) = 54.0 to 2(27.0) + 3(16.0) = 102.0."),
    P("Percentage increase = " + fr("102.0 − 54.0", "54.0") + " × 100% = 88.9% <b>(statement 3 is true)</b>"),
]
SOL[29] = [
    P(O("A") + " is not true. Transition metals generally have high melting and boiling points due to strong metallic bonding between "
      "cations and delocalised d electrons."),
    P(O("B") + " is true. Variable oxidation states allow transition metals and their compounds to facilitate electron transfer in "
      "catalytic reactions."),
    P(O("C") + " is true. Partially filled d orbitals in transition metal ions lead to d–d electron transitions which absorb visible "
      "light, resulting in coloured compounds."),
    P(O("D") + " is true. Transition metals are less reactive than Group 1 metals towards air and water due to their higher "
      "ionisation energies."),
]
SOL[30] = [
    P("From C → D, it can be deduced that the orange solution C is neutral FeCl~3~ solution, as it gives a positive test with phenol and "
      "the reaction involves the Fe cation (options <b>A</b> and <b>B</b> can be eliminated)."),
    P("Solid A should be a form of Fe as a red solid (likely Fe~2~O~3~)."),
    P("Given that A → B uses concentrated HCl, the oxide is neutralised and the Fe^3+^ ion forms a complex in a solution containing a "
      "very high concentration of Cl^-^ ions. Therefore the complex should be [FeCl~4~]^-^ instead of [Fe(H~2~O)~6~]^3+^."),
    P("B → C is a slow neutralisation of the highly acidic environment until neutral, and ligand exchange takes place (also in part due "
      "to dilution)."),
    P("C → E results in the formation of a Fe(OH)~3~ precipitate."),
]

# ------------------------------------------------------------------- output
assert sorted(SOL) == list(range(1, 31))
out = {}
for q in sorted(SOL):
    out[str(q)] = '<div class="worked-solution">\n%s\n</div>' % "\n".join(SOL[q])

# ------------------------------------------------------------------- checks
assert len(KEY) == 30 and all(v in "ABCD" for v in KEY.values())
lay = subprocess.run(["pdftotext", "-layout", PDF, "-"], capture_output=True, text=True, check=True).stdout
last = lay.split("Answer Key:")[1]
printed = re.findall(r"\b([A-D])\b", last)
assert "".join(printed[:30]) == "".join(KEY[i] for i in range(1, 31)), ("printed key table", "".join(printed))
stated = re.findall(r"\(Ans:\s*([A-D])", lay)
assert "".join(stated) == "".join(KEY[i] for i in range(1, 31)), ("Ans lines", "".join(stated))
for tok in ("0.04636", "24.047", "226 K", "29.0", "2.737", "131.072", "32.768", "13.84", "88.9%", "2350", "0.008118"[:5],
            "1.4 × 10", "2.1 × 10", "1.8 × 10"):
    assert tok in lay, tok
counts = {c: sum(1 for v in KEY.values() if v == c) for c in "ABCD"}
print("key counts", counts)
assert len(ASSETS) == 9, len(ASSETS)
for q, html in out.items():
    own = len(re.findall(r'data-asset="MI_H2_P1_Q%s_ans-' % q, html))
    assert own == sum(1 for a in ASSETS if a["question"] == int(q)), q
    bad = re.findall(r".{15}[~^@].{15}", re.sub(r"<[^>]+>", "", html).replace("→", ""))
    assert not bad, ("unconverted notation", q, bad[:3])
    assert "%s" not in html and "%%" not in html and "\x00" not in html, q
    assert "\t" not in html and "  " not in html, ("tab/double space", q)
    assert "<sup>o</sup>" not in html and "<sup>⦵</sup>" not in html and "stk" not in html, q
    assert not re.search(r"\b(rxn|eqm|conc|soln|ppt|temp|amt|LCP)\b|w\.r\.t\.|m\.p\.|L\.E\.|I\.E\.", html.replace("<sub>soln</sub>", "")), ("short form", q)
    assert not re.search(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻₀-₉]", html), ("unicode super/subscript", q)

(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(ASSETS, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_key.json").write_text(json.dumps({str(k): v for k, v in KEY.items()}, indent=1), encoding="utf-8")
print("OK: 30 solutions, key %s, %d answer snips" % ("".join(KEY[i] for i in range(1, 31)), len(ASSETS)))
