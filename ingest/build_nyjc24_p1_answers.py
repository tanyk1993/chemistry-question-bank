"""NYJC 2024 H2 P1 (9729/01, 30 MCQ): typed worked solutions + answer key.

SOURCE: "2024_NYJC_H2_Chem_9729_P1_Answers_with_worked_soln" (8 pp, two columns; the docx twin holds the same). A key
table on page 1 (with a side box "A: 7 B: 7 C: 7 D: 9", the answer count, dropped), then each solution under a heading
"N  X" (some with a source tag "mod N22P1Q6" etc., dropped). Solutions are typed in house markup; only drawn answers are
snipped (14 answer snips, crop_nyjc24_p1_answers.py: Q4, Q16, Q17, Q18 x2, Q20, Q21 x2, Q22, Q23, Q24, Q25, Q26, Q27).

Run:  python3 -m ingest.build_nyjc24_p1_answers <answers.pdf> <outdir>
Writes worked_solutions.json, answer_assets.json, answer_key.json.

KEY = the printed key table: DBDAD BDCAB BDCDA DCCAB DCAAB CDCAB.
  Q10: the heading says "10 C"; the key table says B and the school's own working says B is correct. B used (ruled
       2026-12-05 "proceed").

Standing rulings applied (user): fix typos and grammar, spell short forms in full, keep state symbols; source tags and
the answer-count box dropped. Departures from the school's text (flagged 2026-12-05, "proceed"):
  Q7   the school's explanation was garbled ("down Group 2 ... charge density increases ... less polarised"); rewritten:
       Mg2+ is smaller with a higher charge density, polarises CO3 2- more, C-O weakened more, lower decomposition T
  Q8   "hexane" -> octane (the question uses octane)
  Q13  "500 °C (774 K)" -> 773 K
  Q28  "To increase E(std)cell" -> Ecell (the question asks about Ecell, non-standard)
  Q2   "G is Group 3" -> Group 13 (IUPAC numbering, consistent with "Group 16" for H)
  Typos: Q5 "do not mixed"; Q14 "reached", HO2CCH2CO- missing 2; Q19 "undergo"; Q24 "intensifying the negative" (charge);
  Q25 "four isomer" -> 4-isomer, "will deactivates"; "l2" -> I2; the ∏ glyph -> ⇌; "x" -> ×.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

PDF, OUT = sys.argv[1], Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

#        1-10          11-20         21-30
KEY = dict(enumerate("DBDADBDCAB" "BDCDADCCAB" "DCAABCDCAB", 1))
# the letter each school heading states (Q10's heading says C, ruled B)
STATED = dict(KEY)
STATED[10] = "C"
MINUS, DELTA = "−", "∆"


def fx(s):
    """mini-notation -> html:  H~2~O  x^2+^  <->  ->  @ (Delta)  (l)  Cl Al"""
    s = s.replace(" < ", " &lt; ")
    s = re.sub(r"~([^~]*)~", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([^^]*)\^", lambda m: "<sup>%s</sup>" % m.group(1).replace("-", MINUS), s)
    s = s.replace("<->", "⇌").replace("->", "→").replace("@", DELTA)
    s = s.replace("(l)", '(<i class="el">l</i>)')
    s = re.sub(r"Cl(?![a-z])", 'C<i class="el">l</i>', s)
    s = re.sub(r"(?<![A-Za-z])Al(?![a-z])", 'A<i class="el">l</i>', s)
    return s


def fr(n, d):
    return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (fx(n), fx(d))


def RT(x, n=None):
    """square root; an nth root is written with a leading <sup>n</sup> (no index support in .sqrt)"""
    pre = "<sup>%s</sup>" % n if n else ""
    return pre + '<span class="sqrt"><span class="rad">%s</span></span>' % fx(x)


def P(s):
    return '<p><span class="ans">%s</span></p>' % fx(s)


def PC(s):
    return '<p class="c"><span class="ans">%s</span></p>' % fx(s)


def UL(items):
    return '<ul>%s</ul>' % "".join("<li>%s</li>" % fx(i) for i in items)


def TBL(rows):
    return '<table class="cmp">%s</table>' % "".join(
        "<tr>%s</tr>" % "".join("<td>%s</td>" % fx(c) for c in r) for r in rows)


ASSETS = []


def IMG(q):
    k = 1 + sum(1 for a in ASSETS if a["question"] == q)
    path = "NYJC_H2_P1_Q%d_ans-%d_2024.png" % (q, k)
    ASSETS.append({"question": q, "slot": "ans-%d" % k, "path": path, "offset": k})
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % path


SUPSTD = '<sup><span class="pl-sym">⦵</span></sup>'
ES = "<i>E</i>" + SUPSTD
H = "@<i>H</i>"


def O(letter):
    return "Option <b>%s</b>" % letter


def ST(n):
    return "Statement <b>%s</b>" % n


def B(x):
    return "<b>%s</b>" % x


QM = fr("charge", "mass")
SOL = {}

# ============================================================== 1 - 10
SOL[1] = [
    PC("Angle of deflection, <i>θ</i> = <i>k</i> × " + QM),
    P("(Elements " + B("V") + " and " + B("W") + " are not their usual symbols in the Periodic Table.)"),
    P("Both Ca and " + B("V") + " form cations with a +2 charge. Since <i>θ</i>(Ca^2+^) > <i>θ</i>(" + B("V") +
      "^2+^), <i>A</i>~r~(Ca) < <i>A</i>~r~(" + B("V") + "), so " + B("V") + " must be below Ca in Group 2. "
      "Therefore " + B("V") + " is Sr, and " + B("W") + " is either Rb or Y."),
    P("From Ca^2+^, <i>k</i> = 240 (or 240.6 using <i>A</i>~r~)."),
    P("Using <i>k</i>, the " + QM + " ratio for " + B("W") + " is " + QM + "(" + B("W") + ") = 0.0337"),
    P("Comparing this with the " + QM + " ratios of Rb^+^ and Y^3+^:"),
    PC(QM + "(Rb^+^) = 0.0117 and " + QM + "(Y^3+^) = 0.0337"),
    P("Hence " + B("W") + " is yttrium (proton number 39)."),
]
SOL[2] = [
    P("Deduce the group numbers of " + B("G") + " and " + B("H") + " from the largest jump in ionisation energies."),
    P(B("G") + ": the largest jump is at the 4th IE, so the 4th electron is removed from an inner shell. " + B("G") +
      " has 3 valence electrons and is in Group 13."),
    P(B("H") + ": the largest jump is at the 7th IE, so the 7th electron is removed from an inner shell. " + B("H") +
      " has 6 valence electrons and is in Group 16."),
    P("From the Data Booklet, " + B("G") + " is likely to be Al, and " + B("H") + " is an element below S in Group 16 "
      "(the 1st IE of " + B("H") + " is less than the 1st IE of S, and 1st IE decreases down the group)."),
    P(B("H") + ": [noble gas] <i>n</i>s^2^ <i>n</i>p~<i>x</i>~^2^ <i>n</i>p~<i>y</i>~^1^ <i>n</i>p~<i>z</i>~^1^"),
    P(ST("1") + " is correct. There is only one p orbital with paired electrons in " + B("H") + "."),
    P(ST("2") + " is correct. " + B("G") + " is in Period 3 and " + B("H") + " is in at least Period 4, so " + B("H") +
      " has a larger nuclear charge than " + B("G") + ". The factors that affect IE are:"),
    UL(["nuclear charge (IE increases with increasing nuclear charge)",
        "shielding effect (IE decreases with increasing shielding)",
        "distance from the nucleus (IE decreases with increasing distance from the nucleus)"]),
    P("Hence the only factor that can explain why the 3rd IE of " + B("H") + " is larger than the 3rd IE of " + B("G") +
      " is the nuclear charge."),
    P(ST("3") + " cannot be deduced. " + B("H") + " is below S in Group 16 as its 1st IE (940 kJ mol^-1^) is smaller "
      "than that of S (1000 kJ mol^-1^). However, as the IEs of the Group 16 elements below S are not given, we cannot "
      "tell which of Se, Te or Po is " + B("H") + ". (For interest, " + B("H") + " is Se.)"),
    P("(Group 6 can be eliminated for " + B("H") + " as the 1st IE of Cr is less than 940 kJ mol^-1^; elements below Cr "
      "in Group 6 also have 1st IE less than 940 kJ mol^-1^.)"),
]
SOL[3] = [
    P("A quick way to deduce bond angles:"),
    UL(["The number of bond pairs around the central atom is the number of non-central atoms in the formula.",
        "For the number of lone pairs, give the charge to the central atom: for a − charge add one electron, for a + "
        "charge remove one. Subtract the valence electrons the central atom uses to bond to each non-central O (2 "
        "electrons each) or X (1 electron each), then pair up the remaining electrons."]),
    TBL([["", "<b>species</b>", "<b>bond pairs – lone pairs</b>", "<b>bond angle</b>"],
         ["<b>A</b>", "NO~3~^-^ vs BeCl~2~", "3–0 vs 2–0", "120° < 180°"],
         ["<b>B</b>", "BrO~3~^-^ vs PCl~4~^+^", "3–1 vs 4–0", "107° < 109°"],
         ["<b>C</b>", "AsF~6~^-^ vs XeF~4~", "6–0 vs 4–2", "90° = 90°"],
         ["<b>D</b>", "SO~2~ vs SO~4~^2-^", "2–1 vs 4–0", "118° > 109°"]]),
    P("Only in " + O("D") + " is the bond angle in the first species larger."),
]
SOL[4] = [
    IMG(4),
    P("The carbon is sp hybridised in C~2~H~2~, sp^2^ in C~2~H~4~ and sp^3^ in C~2~H~6~. As the s character of the "
      "hybrid orbital decreases, the C–H bond becomes longer and weaker: bond length increases and bond energy "
      "decreases."),
]
SOL[5] = [
    P("To explain solubility, we compare:"),
    UL(["the energy required to break the bonds between solute particles and between solvent particles",
        "the energy evolved when bonds are formed between solute and solvent particles"]),
    P("The strongest bonds to be broken are the hydrogen bonds between water molecules (statement 3)."),
    P("Because of the long alkyl chain of hexanol, the most extensive bonds formed between water and hexanol are the "
      "instantaneous dipole – induced dipole interactions between the hexanol alkyl chains and water molecules "
      "(statement 4)."),
    P("Therefore, water and hexanol do not mix because the energy evolved when id-id interactions form between water "
      "and hexanol is not sufficient to compensate for the energy required to break the hydrogen bonds between water "
      "molecules."),
]
SOL[6] = [
    P(O("A") + ": Na~2~O(s) dissolves in water to form NaOH(aq). Since dilute NaOH(aq) is not saturated, Na~2~O can "
      "still dissolve."),
    P(O("B") + ": MgO is a basic ionic oxide. It does not react with alkaline NaOH(aq). MgO is also only slightly "
      "soluble, giving a weakly alkaline solution of pH 9 with water."),
    P(O("C") + ": Al~2~O~3~ is an ionic oxide with high covalent character. It is amphoteric and dissolves in NaOH(aq) "
      "to form the soluble complex NaAl(OH)~4~."),
    P(O("D") + ": P~4~O~10~ is an acidic covalent oxide. It reacts with NaOH(aq) to form the soluble salt "
      "Na~3~PO~4~(aq)."),
]
SOL[7] = [
    P(ST("1") + " is correct. Mg^2+^ has a smaller ionic radius than Ba^2+^ and the same charge, so it has a higher "
      "charge density and a greater polarising power."),
    P(ST("2") + " is wrong. Mg^2+^ polarises the CO~3~^2-^ electron cloud <u>more</u>, not less."),
    P(ST("3") + " is wrong. The C–O bond in MgCO~3~ is weakened to a greater extent, so less energy is required to "
      "break it, and MgCO~3~ decomposes at a lower temperature than BaCO~3~."),
]
SOL[8] = [
    PC("Cl~2~(aq) + 2I^-^(aq) -> I~2~(aq) + 2Cl^-^(aq)"),
    P("Cl~2~, the stronger oxidising agent, oxidises I^-^ to iodine."),
    PC("I~2~(aq) <-> I~2~(org)"),
    PC("brown&emsp;&emsp;purple"),
    P(O("A") + " is false. I~2~ is purple in the non-polar organic solvent octane."),
    P(O("B") + " is false. I~2~ is a non-polar molecule with very low solubility in water. The equilibrium lies almost "
      "completely to the right."),
    P(O("C") + " is correct. Down Group 17, the incoming electron is added to a valence shell further away from the "
      "nucleus. Hence the attraction of the chlorine nucleus to an incoming electron is stronger."),
    P(O("D") + " is false. I^-^ is the stronger reducing agent since its valence electrons are less strongly attracted "
      "to the nucleus."),
]
SOL[9] = [
    TBL([["", "<i>n</i>(ReO~4~^-^)", "<i>n</i>(e^-^)", "<i>n</i>(Zn)"],
         ["amount / mol", "0.00800", "", fr("2.09", "65.4") + " = 0.0320"],
         ["mole ratio", "1", "", "4"],
         ["Zn : e^-^", "", "2", "1"],
         ["ratio", "1", "8", "4"]]),
    P("Each ReO~4~^-^ gains 8 electrons."),
    P("Change in oxidation state = final oxidation state − initial oxidation state"),
    PC("−8 = final oxidation state − (+7)"),
    PC("final oxidation state = −1"),
]
SOL[10] = [
    P(O("A") + " is wrong. @<i>H</i>" + SUPSTD + "~neut~ is per mole of water formed, but 2 mol of "
      "water is formed in this equation."),
    P(O("B") + " is correct. Na~2~O(s) is formed from Na(s) and O~2~(g), both in their elemental states."),
    P(O("C") + " is wrong. @<i>H</i>~hyd~ is for gaseous ions dissolving to form aqueous ions."),
    P(O("D") + " is wrong. The equation given is the reverse of lattice energy. Lattice energy is defined for the "
      "formation of an ionic solid from its constituent gaseous ions."),
]

# ============================================================== 11 - 20
SOL[11] = [
    P("@<i>S</i> < 0 as there are fewer gas particles in the product, so there are fewer ways of arranging the gas "
      "particles. @<i>H</i> < 0."),
    P("Using @<i>G</i> = @<i>H</i> − <i>T</i>@<i>S</i>: as <i>T</i> decreases, the positive −<i>T</i>@<i>S</i> term "
      "becomes smaller, so @<i>G</i> becomes more negative. Hence the reaction is more spontaneous at lower "
      "temperatures."),
]
SOL[12] = [
    P("Use the equation [Rn]~<i>t</i>~ = [Rn]~0~ × (½)^<i>n</i>^, where [Rn]~0~ is the initial concentration, "
      "[Rn]~<i>t</i>~ is the concentration at time <i>t</i> and <i>n</i> is the number of half-lives."),
    PC("0.4 = 15 × (½)^<i>n</i>^"),
    PC("<i>n</i> = 5.228"),
    PC("time taken = 5.228 × 3.82 = 19.97 days"),
]
SOL[13] = [
    P(ST("1") + " is wrong. A catalyst does not affect the relative rates of the forward and backward reactions; both "
      "rates increase to the same extent, so there is no change in the position of equilibrium."),
    P(ST("2") + " is correct. A moderately high temperature of 500 °C (773 K) is used. Lower temperatures such as "
      "227 °C (500 K), although favouring the forward exothermic reaction, give a low rate of reaction, hence are not "
      "used."),
    P(ST("3") + " is correct. A high pressure of 2.03 × 10^7^ Pa (200 atm) is used to shift the position of "
      "equilibrium to the right, reducing the total number of gas particles."),
]
SOL[14] = [
    P("Analysis of the graph shows:"),
    UL(["The volume of NaOH required to reach the second equivalence point is larger than that for the first, so the "
        "initial solution is already a buffer containing both HO~2~CCH~2~CO~2~H and HO~2~CCH~2~CO~2~^-^. If the "
        "initial solution contained only HO~2~CCH~2~CO~2~H, the volume of NaOH required for each step of the "
        "neutralisation would be the same.",
        "Volume of NaOH for the 1st neutralisation (HO~2~CCH~2~CO~2~H + OH^-^ -> HO~2~CCH~2~CO~2~^-^ + H~2~O) "
        "= 10 cm^3^",
        "Volume of NaOH for the 2nd neutralisation (HO~2~CCH~2~CO~2~^-^ + OH^-^ -> ^-^O~2~CCH~2~CO~2~^-^ + H~2~O) "
        "= 34 − 10 = 24 cm^3^",
        "Hence the volume of NaOH needed to neutralise only the HO~2~CCH~2~CO~2~^-^ originally present = 24 − 10 = "
        "14 cm^3^ (> 10 cm^3^), so in the initial solution [HO~2~CCH~2~CO~2~H] < [HO~2~CCH~2~CO~2~^-^]."]),
    P("When [HO~2~CCH~2~CO~2~H] = [HO~2~CCH~2~CO~2~^-^], the solution is at maximum buffer capacity and pH = "
      "p<i>K</i>~a1~ = 2.85. Therefore, when [HO~2~CCH~2~CO~2~^-^] > [HO~2~CCH~2~CO~2~H], pH > p<i>K</i>~a1~ (there "
      "is more of the weak base component, so the solution is more alkaline than at the mid-point)."),
    P("The only answer with pH > 2.85 is 3.00."),
]
SOL[15] = [
    P("Let <i>x</i> mol dm^-3^ be the solubility of the salt."),
    TBL([["<b>A</b>", "[CO~3~^2-^]", "<i>x</i> = " + RT("3.5 × 10^-8^") + " = 1.87 × 10^-4^"],
         ["", "pH", "14 + lg " + RT("2.1 × 10^-4^ × 1.87 × 10^-4^") + " = 10.3"],
         ["<b>B</b>", "[CO~3~^2-^]", "<i>x</i> = " + RT("1.8 × 10^-11^") + " = 4.24 × 10^-6^"],
         ["", "pH", "14 + lg " + RT("2.1 × 10^-4^ × 4.24 × 10^-6^") + " = 9.47"],
         ["<b>C</b>", "[OH^-^]", "<i>x</i> = " + RT(fr("2.0 × 10^-15^", "4"), 3) + "; 2<i>x</i> = 1.59 × 10^-5^"],
         ["", "pH", "14 + lg (1.59 × 10^-5^) = 9.20"],
         ["<b>D</b>", "[OH^-^]", "<i>x</i> = " + RT(fr("8.0 × 10^-31^", "27"), 4) + "; 3<i>x</i> = 3.94 × 10^-8^"],
         ["", "pH", "14 + lg (1 × 10^-7^ + 3.94 × 10^-8^) = 7.14"]]),
    P("MgCO~3~ gives the highest pH."),
]
SOL[16] = [
    P("All N atoms and halogen atoms bonded to sp^2^ carbon have a lone pair in a p orbital that overlaps with the p "
      "orbitals of the sp^2^ carbon. These lone pairs are delocalised and count as π electrons."),
    IMG(16),
    P("Adding the π electrons labelled in the structure gives a total of 52."),
]
SOL[17] = [
    P("Stability of alkyl radicals: 3° > 2° > 1°. More electron-donating alkyl groups increase the electron density on "
      "the electron-deficient carbon radical."),
    P("The four possible product radicals of 2-methylbutane:"),
    IMG(17),
    P("2-chloro-3-methylbutane is formed from the 2° radical, the second most stable of the four, so its profile is the "
      "second lowest in energy: profile C."),
]
SOL[18] = [
    IMG(18),
    P(B("N") + " undergoes elimination with NaOH in ethanol on heating to form a benzene ring in " + B("P") + ", which "
      "does not decolourise Br~2~(aq)."),
    P(ST("1") + " is wrong. The benzene ring in " + B("P") + " does not undergo electrophilic addition, so as to keep "
      "the resonance stabilisation energy of the delocalised 6π electron system."),
    P(ST("2") + " is correct."),
    P(ST("3") + " is correct. " + B("P") + " undergoes side-chain oxidation to produce 2 mol of CO~2~."),
    IMG(18),
]
SOL[19] = [
    P(ST("1") + " is correct. An H atom with its bond pair constitutes an H^-^ ion."),
    P(ST("2") + " is correct. The product is a 3° carbocation, which is more stable than the 2° carbocation reactant. "
      "More electron-donating alkyl groups bonded to the C^+^ increase the electron density on it and disperse the "
      "positive charge."),
    P(ST("3") + " is correct. Step II must be faster than step III. If step II were slower, the 2° carbocation formed "
      "in step I would react with water in a reaction similar to step III to form the minor product. However, the "
      "major product is formed via step II, implying that the carbocation from step I immediately undergoes the H^-^ "
      "shift (step II) before water can react with it (step III)."),
]
SOL[20] = [
    P("Two IUPAC rules are tested:"),
    UL(["The principal functional group is always given the smallest number in the carbon chain.",
        "Alkyl substituents are written in alphabetical order."]),
    IMG(20),
    P("The carbon with the −OH group is numbered carbon 1. 5-methyl is written before 2-(propan-2-yl)."),
]

# ============================================================== 21 - 30
SOL[21] = [
    P("In nucleophilic addition (NA) reactions, a neutral nucleophile H−Nu is added across the C=O double bond. The "
      "diagram below shows how to identify the product of an aldol addition:"),
    IMG(21),
    IMG(21),
    P(O("D") + " does not show the distinctive structure of an aldol addition product, so it is not formed."),
]
SOL[22] = [
    IMG(22),
    P("The tests with AgNO~3~, alkaline aqueous iodine and Fehling's solution each give a precipitate with only one of "
      "the compounds. Both compounds give an orange precipitate with 2,4-DNPH. Hence 3 observations can be used."),
]
SOL[23] = [
    IMG(23),
    P("Only the carbocation intermediate in " + O("A") + " is a trigonal planar carbon bonded to three different "
      "groups. The carbocation in " + O("B") + " carries two identical CH~3~ groups, and the intermediates in "
      + O("C") + " and " + O("D") + " are tetrahedral."),
]
SOL[24] = [
    P(ST("1") + " is correct. CH~3~CH~2~− is an electron-donating group that increases the electron density on the "
      "−O^-^, intensifying the negative charge, so CH~3~CH~2~O^-^ is not stable. Hence CH~3~CH~2~OH is the least "
      "acidic."),
    P(ST("2") + " is correct. In CH~3~COS^-^, S is sp^2^ hybridised with a lone pair in a p orbital overlapping with "
      "the p orbitals of C=O. Hence the negative charge on CH~3~COS^-^ is dispersed."),
    IMG(24),
    P(ST("3") + " is correct. The S−H bond is weaker than the O−H bond, so less energy is required to break it. Hence "
      "CH~3~CH~2~SH is a stronger acid than CH~3~CH~2~OH."),
]
SOL[25] = [
    P("From the Data Booklet:"),
    IMG(25),
    P("−NHCO− is an electron-donating group that is 2,4-directing. The 4-isomer, " + B("B") + ", is formed in higher "
      "yield: an electrophile attacking the 2-position faces greater steric hindrance, so attack at the 4-position "
      "gives the major product."),
    P(O("C") + " is wrong as −CONH− is an electron-withdrawing group that deactivates the ring towards electrophilic "
      "attack. " + O("D") + " is wrong as the amide functional group is not basic."),
]
SOL[26] = [
    P("The dominant forms of histidine at each pH are shown."),
    IMG(26),
]
SOL[27] = [
    P("For complete hydrolysis with 6 mol dm^-3^ HCl:"),
    UL(["all main-chain amide groups are hydrolysed", "any side-chain ester or amide groups are hydrolysed"]),
    IMG(27),
    P("Counting anticlockwise from pro (or simply naming the amino acids I, II, III, etc.):"),
    TBL([["<b>amino acid</b>", "<b>number</b>"],
         ["pro (I)", "1"], ["phe (II)", "2"], ["asp (III)", "3"], ["gly (IV)", "1"], ["ala (V)", "4"],
         ["glu (VI)", "1"], ["<b>total</b>", "<b>12</b>"]]),
    P("There are 12 amino acids in total, of 6 different kinds."),
]
SOL[28] = [
    TBL([["V^3+^ + e^-^ -> V^2+^", ES + "(V^3+^/V^2+^) = −0.26 V"],
         ["Cu^2+^ + 2e^-^ -> Cu", ES + "(Cu^2+^/Cu) = +0.34 V"]]),
    P("For " + ES + "~cell~ = +0.60 V: " + ES + "(Cu^2+^/Cu) − " + ES + "(V^3+^/V^2+^) = +0.34 − (−0.26) = "
      "+0.60 V. Hence Cu^2+^/Cu is the cathode and V^3+^/V^2+^ the anode."),
    PC("<i>E</i>~cell~ = <i>E</i>(Cu^2+^/Cu) − <i>E</i>(V^3+^/V^2+^)"),
    P("To increase <i>E</i>~cell~, we need:"),
    UL(["<i>E</i>(Cu^2+^/Cu) to become more positive, or", "<i>E</i>(V^3+^/V^2+^) to become more negative."]),
    PC("V^3+^ + e^-^ <-> V^2+^"),
    P("<i>E</i>(V^3+^/V^2+^) becomes more negative when the position of equilibrium shifts left, when either "
      "[V^3+^(aq)] decreases or [V^2+^(aq)] increases. Hence neither " + O("A") + " nor " + O("B") + " is correct."),
    PC("Cu^2+^ + 2e^-^ <-> Cu"),
    P("<i>E</i>(Cu^2+^/Cu) becomes more positive when the position of equilibrium shifts right, when [Cu^2+^(aq)] "
      "increases. Hence " + O("C") + " is correct."),
    P("Changing the size of the Cu electrode does not change the position of equilibrium of the Cu^2+^/Cu half-cell."),
]
SOL[29] = [
    P("At the anode:"),
    TBL([[ES + "(S~2~O~8~^2-^/SO~4~^2-^)", "+2.01 V"], [ES + "(O~2~/H~2~O)", "+1.23 V"]]),
    P("Since " + ES + "(O~2~/H~2~O) is less positive than " + ES + "(S~2~O~8~^2-^/SO~4~^2-^), water is oxidised to "
      "oxygen gas:"),
    PC("2H~2~O -> O~2~ + 4H^+^ + 4e^-^"),
    P("Using <i>Q</i> = <i>It</i> and <i>Q</i> = <i>neF</i>:"),
    PC("<i>V</i>(O~2~) = " + fr("0.8 × 81 × 60", "96500 × 4") + " × 24000 = 242 cm^3^ (3 s.f.)"),
    P(ST("1") + " is correct."),
    P("At the cathode:"),
    TBL([[ES + "(Na^+^/Na)", "−2.71 V"], [ES + "(H~2~O/H~2~)", "−0.83 V"]]),
    P("Since " + ES + "(H~2~O/H~2~) is less negative than " + ES + "(Na^+^/Na), water is reduced to hydrogen gas:"),
    PC("2H~2~O + 2e^-^ -> H~2~ + 2OH^-^"),
    P("The electrolyte turns alkaline (blue) at the cathode. " + ST("2") + " is correct."),
    PC(ES + "~cell~ = " + ES + "(red) − " + ES + "(ox) = " + ES + "(H~2~O/H~2~) − " + ES + "(O~2~/H~2~O) = −0.83 − "
       "(+1.23) = −2.06 V"),
    P(ES + "~cell~ for the reaction is negative, hence it is not spontaneous. To run the reaction, a voltage of at "
      "least 2.06 V is required. " + ST("3") + " is correct."),
]
SOL[30] = [
    TBL([["<b>J</b>", "white precipitate with AgNO~3~(aq)", "free Cl^-^ as anion in the ionic lattice"],
         ["", "no precipitate with Ba(NO~3~)~2~(aq)", "SO~4~^2-^ as a bound ligand in the Cr(III) complex"],
         ["<b>K</b>", "no precipitate with AgNO~3~(aq)", "Cl^-^ as a bound ligand in the Cr(III) complex"],
         ["", "white precipitate with Ba(NO~3~)~2~(aq)", "free SO~4~^2-^ as anion in the ionic lattice"]]),
    P(B("J") + " is [Cr(NH~3~)~5~(SO~4~)]^+^. " + ST("1") + " is correct."),
    P(B("K") + " is [Cr(NH~3~)~5~Cl]^2+^. " + ST("2") + " is wrong."),
]

# ------------------------------------------------------------------- output
assert sorted(SOL) == list(range(1, 31))
out = {}
for q in sorted(SOL):
    out[str(q)] = '<div class="worked-solution">\n%s\n</div>' % "\n".join(SOL[q])

# ------------------------------------------------------------------- checks
assert len(KEY) == 30 and all(v in "ABCD" for v in KEY.values())
lay = subprocess.run(["pdftotext", "-layout", PDF, "-"], capture_output=True, text=True, check=True).stdout
tab = lay.split("Paper 1 MCQ Answers and Comments")[1].split("mod N22P1Q6")[0]
pairs = dict((int(n), c) for n, c in re.findall(r"\b(\d{1,2})\s+([A-D])\b", tab))
assert pairs == KEY, ("printed key table", pairs)
heads = re.findall(r"(?m)(?:^|\s{3})(\d{1,2})\s{1,9}([A-D])(?=\s{3,}|\s*$)", lay.split("mod N22P1Q6")[0][-40:] +
                   lay.split("mod N22P1Q6", 1)[1])
found = {}
for n, c in heads:
    found.setdefault(int(n), c)
for n in range(2, 31):
    assert found.get(n) == STATED[n], ("heading", n, found.get(n), STATED[n])
for tok in ("0.0337", "0.0117", "240.6", "19.97", "5.228", "1.87 x 10", "4.24 x 10", "1.59 x 10", "3.94 x 10", "10.3",
            "9.47", "9.20", "7.14", "6.04+9.18", "242 cm3", "2.06V", "34 − 10 = 24", "24 − 10 = 14", "0.0319"):
    assert tok in lay, tok
print("key counts", {c: sum(1 for v in KEY.values() if v == c) for c in "ABCD"})
assert len(ASSETS) == 14, len(ASSETS)
for q, html in out.items():
    own = len(re.findall(r'data-asset="NYJC_H2_P1_Q%s_ans-' % q, html))
    assert own == sum(1 for a in ASSETS if a["question"] == int(q)), q
    bad = re.findall(r".{0,15}[~^@∏√Օ].{0,15}", re.sub(r"<[^>]+>", "", html))
    assert not bad, ("unconverted notation", q, bad[:3])
    assert "%s" not in html and "%%" not in html and "\x00" not in html, q
    assert "\t" not in html and "  " not in html, ("tab/double space", q)
    assert "<sup>o</sup>" not in html and "stk" not in html, q
    assert not re.search(r"\b(rxn|eqm|conc|soln|ppt|temp|amt|mins|POE|OS|LE)\b|L\.E\.", html), ("short form", q)
    assert not re.search(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻₀-₉]", html), ("unicode super/subscript", q)
    assert not re.search(r"<(?![/a-z])", html), ("bare <", q)
    assert not re.search(r"\d x \d|\bl2\b|hexane", html), ("x/l2/hexane", q)

(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(ASSETS, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_key.json").write_text(json.dumps({str(k): v for k, v in KEY.items()}, indent=1), encoding="utf-8")
print("OK: 30 solutions, key %s, %d answer snips" % ("".join(KEY[i] for i in range(1, 31)), len(ASSETS)))
