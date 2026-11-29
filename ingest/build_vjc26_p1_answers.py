"""VJC 2026 H2 P1 (9476/01, 30 MCQ): typed worked solutions + answer key.

SOURCE: "Victoria Junior College 2026 JC2 H2 Chemistry Prelim Paper 1 Suggested Answers"
(4-page Word PDF; the docx twin holds the same). The key table is printed on page 1; every
solution starts with its own letter (both asserted below). Solutions are typed in house markup;
only drawn structures / diagrams are snipped (14 answer snips, crop_vjc26_p1_answers.py).

Run:  python3 -m ingest.build_vjc26_p1_answers <ans.pdf> <outdir>
Writes worked_solutions.json, answer_assets.json, answer_key.json.

Standing rulings applied (user): fix typos and grammar, spell short forms in full
(amt, wrt, ppt, rxn ...), keep state symbols and symbols; school source labels dropped.

User rulings on this paper (2026-11-29, "make all changes"):
  Q10  radius chain re-ordered Ca > Zn > Cr > Fe (school printed Cr 0.073 > Zn 0.074)
  Q14  "as shown in graph 1" -> "graph A" (the graphs are lettered A-D)
  Q18  the school's underlining of the formed products dropped; doubled arrow fixed
  Q19  "1,3-dihydroxypropane" -> "propanone"; dihydroxylpropnal / dihyroxy... / regeant etc fixed
  Q22  P is 3-chloropentane (C5), so R is pent-2-ene, C5H10 as the school's text says; the school's
       DRAWING of R is hex-2-ene (an extra carbon), so the drawing is redrawn as pent-2-ene (crop script)
Other departures (typography / wording, not ruled): see CHANGES.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

PDF, OUT = sys.argv[1], Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

#        1-10          11-20         21-30
KEY = dict(enumerate("CCBAAD" "BDBCAD" "ADDBBC" "BCCCBC" "DBDADC", 1))
MINUS, TIMES, DELTA = "−", "×", "∆"
CHANGES = [
    "short forms spelt in full (amt, wrt, ppt ...); 'Option 1-4' labels in the statement questions (Q6, Q7, Q8, "
    "Q20, Q22, Q28) become 'Statement n'; the '(1 only)' style tags after the key letter dropped",
    "Q1  nuclide symbols typed as mass-number superscripts (no atomic number), as the question does for Si",
    "Q5  P1V1/T1 working typed with italic symbols; the units on P2 kept",
    "Q8/Q16/Q19/Q21 'cotains', 'contans', 'dihyroxylpropanone' etc fixed (see user rulings)",
    "Q10 Cr/Zn order (user ruling)", "Q14 'graph 1' -> 'graph A' (user ruling)",
    "Q18 products no longer underlined; '→ →' fixed (user ruling)",
    "Q19 propanone / spelling (user ruling)", "Q22 R redrawn as pent-2-ene; text C5H10 kept (user spotted the school drawing error)",
    "Q25 the school's blue circle dropped; the caption 'two repeat units of the polymer' kept below the figure",
    "Q27 'sulphuric' kept out: the answer uses 'sulfuric' (the question's own 'sulphuric' left as printed)",
    "Q29 'group II' -> 'Group 2'; Q30 'tallies' sentence tidied",
]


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


RENAMED = {(22, 1): "ans-1b"}      # Q22's snip was replaced: new file name (Supabase caches), slot stays ans-1


def _reg(q, k):
    path = "VJC_H2_P1_Q%d_%s_2026.png" % (q, RENAMED.get((q, k), "ans-%d" % k))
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
    """figure inside a table cell"""
    return '<img class="ws-fig" data-asset="%s" alt="">' % _reg(q, k)


STD = '<span class="pl-sym">⦵</span>'
E_STD = "<i>E</i><sup>" + STD + "</sup>"
ECELL = "<i>E</i>" + '<span class="stk post"><span>%s</span><span>cell</span></span>' % STD
DH = "@<i>H</i>"
KSP = "<i>K</i>~sp~"


def OX(r):
    """oxidation state in brackets, small-caps roman: manganate(VII)"""
    return '(<span class="sr">%s</span>)' % r


def O(letter):
    return "Option <b>%s</b>" % letter


def ST(n):
    return "Statement <b>%s</b>" % n


SOL = {}

# ============================================================== 1 - 10
SOL[1] = [
    P("<sup>4</sup>He^+^ has " + fr("charge", "mass") + " ratio = +" + fr("1", "4")),
    P("<sup>1</sup>H^+^ has " + fr("charge", "mass") + " ratio = +" + fr("1", "1")),
    P("Hence, there is a greater angle of deflection towards the negative plate for H^+^, as it has a higher " +
      fr("charge", "mass") + " ratio than He^+^."),
]
SOL[2] = [
    P("There are four 3d orbitals having four lobes, as follows:"),
    IMG(2, 1),
]
SOL[3] = [
    P("BF~3~ is trigonal planar with an F–B–F bond angle of 120°. NH~3~ is trigonal pyramidal with an H–N–H bond angle of 107°."),
    P("A dative bond is formed from the N atom to the B atom in F~3~B–NH~3~. Both B and N have a tetrahedral shape, with an "
      "F–B–F bond angle and an H–N–H bond angle of 109.5°."),
]
SOL[4] = [
    P("Both sodium and potassium have giant metallic structures, with electrostatic attraction between a lattice of cations and "
      "delocalised electrons, i.e. metallic bonds."),
    P("As the sodium ion has a smaller ionic radius, it has a higher charge density and stronger metallic bonds than the "
      "potassium ion."),
]
SOL[5] = [
    P("Let the volume of M be <i>v</i>; hence the volume of N is 3<i>v</i>. Total volume = 4<i>v</i>"),
    P(fr("<i>P</i>~1~<i>V</i>~1~", "<i>T</i>~1~") + " = " + fr("<i>P</i>~2~<i>V</i>~2~", "<i>T</i>~2~") + " ;  " +
      fr("10^5^ × <i>v</i>", "293") + " = " + fr("<i>P</i>~2~ × 4<i>v</i>", "373")),
    P("<i>P</i>~2~ = 3.18 × 10^4^ Pa"),
]
SOL[6] = [
    P("A Brønsted acid is a proton donor, while a Brønsted base is a proton acceptor."),
    P(ST("1") + " is correct.<br>H~2~SO~4~(aq) → 2H^+^(aq) + SO~4~^2-^(aq)<br>NH~3~(aq) + H~2~O(l) <-> NH~4~^+^(aq) + OH^-^(aq)<br>"
      "Sulfuric acid is a Brønsted acid and ammonia is a Brønsted base."),
    P(ST("2") + " is incorrect.<br>KCl(aq) → K^+^(aq) + Cl^-^(aq)<br>NaOH(aq) → Na^+^(aq) + OH^-^(aq)<br>"
      "Potassium chloride is neither a Brønsted acid nor a Brønsted base. Sodium hydroxide is a Brønsted base."),
    P(ST("3") + " is incorrect.<br>HNO~3~(aq) → H^+^(aq) + NO~3~^-^(aq)<br>CaCl~2~(aq) → Ca^2+^(aq) + 2Cl^-^(aq)<br>"
      "Nitric acid is a Brønsted acid. Calcium chloride is neither a Brønsted acid nor a Brønsted base."),
]
SOL[7] = [
    P(ST("1") + " is correct. The reactivity of Group 2 metals as reducing agents increases down the group. Although the "
      "nuclear charge increases as the number of protons increases down the group, the impact is almost offset by the "
      "corresponding increase in shielding effect due to the increasing number of inner shell electrons."),
    P("Moreover, the distance between the nucleus and the valence electrons increases due to the increasing number of "
      "electronic shells down the group. Hence, there are weaker electrostatic forces of attraction between the nucleus and "
      "the valence electrons, making it easier for electrons to be removed for the metals to be oxidised."),
    P(ST("2") + " is correct. The thermal stability of Group 2 carbonates increases down the group. The cationic charge "
      "remains constant but the cationic radius increases. Hence, the charge density of the cation (∝ " +
      fr("<i>q</i>^+^", "<i>r</i>^+^") + ") decreases, causing the polarising power to decrease."),
    P("As a result, there is less distortion of the anionic charge cloud, so the bond in the carbonate ion is weakened to a "
      "smaller extent and the carbonate becomes more stable to heat down the group. Hence, more energy is needed to "
      "decompose the carbonate or nitrate down the group."),
    P(ST("3") + " is incorrect. Charge density ∝ " + fr("<i>q</i>^+^", "<i>r</i>^+^") + "<br>Going down Group 2, the charge "
      "remains as 2+ but the cationic radii increase. Thus, the charge density decreases down the group."),
]
SOL[8] = [
    P("To have 3.01 × 10^23^ particles, the amount of particles must be 0.5 mol."),
    P(ST("1") + " is correct.<br>Amount of H~2~ molecules = 1.00 ÷ (2 × 1.00) = 0.500 mol"),
    P(ST("2") + " is incorrect.<br>Amount of CH~4~ molecules = 16.0 ÷ (12.0 + 4 × 1.00) = 1.00 mol"),
    P(ST("3") + " is incorrect.<br>Amount of O~2~ molecules = 8 ÷ (2 × 16.0) = 0.250 mol"),
    P(ST("4") + " is correct.<br>Amount of Cr atoms = 26.0 ÷ 52.0 = 0.500 mol"),
]
SOL[9] = [
    P("28 × " + fr("92.2", "100") + " + 29 × " + fr("4.7", "100") + " + 30 × " + fr("3.1", "100") + " = 28.109"),
]
SOL[10] = [
    P("|Lattice energy| ∝ | " + fr("<i>q</i>^+^ × <i>q</i>^-^", "<i>r</i>^+^ + <i>r</i>^-^") + " |"),
    P("All four solids have the same <i>q</i>^+^, <i>q</i>^-^ and <i>r</i>^-^; hence only <i>r</i>^+^ needs to be compared."),
    P("From the Data Booklet: Ca^2+^ (0.099 nm) > Zn^2+^ (0.074 nm) > Cr^2+^ (0.073 nm) > Fe^2+^ (0.061 nm)"),
    P("Hence, FeCl~2~ has the most exothermic lattice energy, since <i>r</i>^+^ is the smallest."),
]

# ============================================================== 11 - 20
SOL[11] = [
    IMG(11, 1),
    PC("−890 = 4(410) + 2(496) − [2(805) + 4(460) + 2" + DH + "~vap~]"),
    PC(DH + "~vap~ = +36 kJ mol^-1^"),
]
SOL[12] = [
    P("Since the reaction is zero order with respect to I~2~, the rate of reaction is independent of the concentration of I~2~."),
    P("Hence, the gradient of the graph of [I~2~] against time, which represents the rate of reaction, is constant and is "
      "represented by a straight line with a negative gradient."),
]
SOL[13] = [
    P(O("A") + " is correct. An increase in temperature increases the average kinetic energy of N~2~ and H~2~ molecules. The "
      "proportion of N~2~ and H~2~ molecules possessing energy greater than or equal to the activation energy during "
      "collisions increases. The frequency of effective collisions increases. The rate of reaction is increased."),
    P(O("B") + " is incorrect. By Le Chatelier's principle, when pressure increases, the side with the smaller number of moles "
      "of gaseous molecules is favoured to reduce the pressure, so the position of equilibrium shifts to the right."),
    P(O("C") + " is incorrect. The use of an iron catalyst increases the rates of the forward and backward reactions to the "
      "same extent. The position of equilibrium will not shift. Therefore, the percentage of ammonia in the equilibrium "
      "mixture will not change."),
    P(O("D") + " is incorrect. The forward reaction of the Haber process is exothermic. When the temperature increases, by "
      "Le Chatelier's principle, the endothermic reaction is favoured to remove the excess heat, so the backward reaction is "
      "favoured. Therefore, the equilibrium yield of ammonia decreases when the temperature increases."),
]
SOL[14] = [
    P("Assuming an ideal gas at constant enclosed volume, <i>p</i> ∝ <i>T</i>."),
    P("If there is no change in the position of equilibrium, the <i>p</i>–<i>T</i> graph should show a straight line with a "
      "positive gradient, and the gradient reflects " + fr("<i>nR</i>", "<i>V</i>") + ", as shown in graph A."),
    P("When the temperature increases, the endothermic reaction is favoured to remove the excess heat; this is the forward reaction."),
    PC("X~2~(g) <-> 2X(g)"),
    P("The total number of moles of gaseous particles increases when the temperature increases, leading to a much greater "
      "increase in pressure."),
    P("After all the X~2~ has dissociated, the amount of gas particles remains the same, leading to a linear increase in "
      "<i>p</i> as <i>T</i> increases."),
]
SOL[15] = [
    P("The solubility product, " + KSP + ", is the product of the maximum concentrations of Ag^+^ and Cl^-^ that can be "
      "dissolved to form a saturated solution."),
    P("At the point just before AgCl precipitate is formed, the amount of NaCl is <i>y</i> mol in the 1 dm^3^ solution.<br>"
      "Hence, [Cl^-^] = <i>y</i> mol dm^-3^; [Ag^+^] = <i>z</i> mol dm^-3^<br>" + KSP + " = <i>yz</i> mol^2^ dm^-6^"),
]
SOL[16] = [
    P("Total number of stereoisomers = 2^(<i>a</i> + <i>b</i>)^, where <i>a</i> is the number of chiral carbon atoms and "
      "<i>b</i> is the number of C=C bonds that can display <i>cis</i>-<i>trans</i> isomerism."),
    TBL([["J", "K"],
         [IMGI(16, 1), IMGI(16, 2)],
         ["J contains 1 chiral carbon atom and 1 C=C bond that can display <i>cis</i>-<i>trans</i> isomerism.",
          "K contains 5 chiral carbon atoms."],
         ["Total number of stereoisomers = 2^2^ = 4", "Total number of stereoisomers = 2^5^ = 32"]]),
]
SOL[17] = [
    IMG(17, 1),
    P("There are 5 different types of hydrogen for substitution."),
]
SOL[18] = [
    P("Propagation:<br>CH~2~Cl~2~ + Cl• → •CHCl~2~ + HCl<br>•CHCl~2~ + Cl~2~ → CHCl~3~ + Cl•<br>"
      "CHCl~3~ + Cl• → •CCl~3~ + HCl<br>•CCl~3~ + Cl~2~ → CCl~4~ + Cl•"),
    P("Termination:<br>•Cl + •Cl → Cl~2~<br>•CHCl~2~ + •CHCl~2~ → CHCl~2~CHCl~2~<br>•CCl~3~ + •CCl~3~ → CCl~3~CCl~3~<br>"
      "•CHCl~2~ + •CCl~3~ → CHCl~2~CCl~3~<br>•Cl + •CCl~3~ → CCl~4~<br>•CHCl~2~ + •Cl → CHCl~3~"),
    P("Products can be formed from both the propagation and termination steps."),
    P("CH~2~ClCCl~3~ in option <b>C</b> cannot be formed, as each C should be bonded to at least 2 Cl atoms."),
]
SOL[19] = [
    P(O("A") + " is incorrect."),
    TBL([[IMGI(19, 1), IMGI(19, 2)],
         ["2,3-dihydroxypropanal", "1,3-dihydroxypropanone"]]),
    P("Only 2,3-dihydroxypropanal has a chiral centre, while 1,3-dihydroxypropanone does not have a chiral centre."),
    P(O("B") + " is correct. The molecular formula for both 2,3-dihydroxypropanal and 1,3-dihydroxypropanone is "
      "C~3~H~6~O~3~, and they have the same empirical formula of CH~2~O."),
    P(O("C") + " is incorrect. Only 2,3-dihydroxypropanal, which contains the aldehyde functional group, reduces silver ions "
      "in Tollens' reagent to elemental silver, the silver precipitate."),
    P(O("D") + " is incorrect. " + IMGL(19, 3) + " and " + IMGL(19, 4) + " structural fragments are absent in "
      "2,3-dihydroxypropanal and 1,3-dihydroxypropanone. Both molecules will not undergo oxidation in the presence of "
      "aqueous iodine to form CHI~3~, a yellow precipitate."),
]
SOL[20] = [
    P(ST("1") + " is correct. Purple acidified potassium manganate" + OX("VII") + " will oxidise the alkene and cleave the C=C "
      "bond, and oxidise the secondary alcohol in Y. Thus, purple acidified potassium manganate" + OX("VII") + " is reduced "
      "to colourless manganese" + OX("II") + " ions."),
    P(ST("2") + " is incorrect. A carboxylic acid needs to be converted to a more reactive acyl chloride for Y to condense "
      "with phenol."),
    P(ST("3") + " is correct. Y contains a C=C bond, which undergoes electrophilic addition with liquid bromine. Hence, "
      "reddish brown liquid bromine turns colourless."),
    P(ST("4") + " is correct. Na metal reacts with both the carboxylic acid and the alcohol groups to produce hydrogen gas."),
]

# ============================================================== 21 - 30
SOL[21] = [
    P(O("A") + " is incorrect. The molecule only contains a tertiary alcohol, which cannot be oxidised."),
    P(O("B") + " is incorrect. The molecule contains a ketone, which cannot be oxidised."),
    P(O("C") + " is correct. The molecule contains a primary alcohol, which can be oxidised, turning orange potassium "
      "dichromate" + OX("VI") + " green."),
    P(O("D") + " is incorrect. The molecule contains an alkylbenzene, which only undergoes side-chain oxidation of the "
      "benzene ring by acidified potassium manganate" + OX("VII") + " instead of potassium dichromate" + OX("VI") + "."),
]
SOL[22] = [
    P("Since a hydrocarbon is formed, R is the following alkene (C~5~H~10~):"),
    IMG(22, 1),
    P("This elimination reaction requires alcoholic NaOH."),
    P(ST("1") + " is correct. A π bond is formed, so it is an elimination reaction."),
    P(ST("2") + " is incorrect. The elimination of a halogenoalkane to form an alkene is carried out with NaOH in ethanol "
      "with heating, and not with NaOH(aq) with heating."),
    P(ST("3") + " is correct. An alkene has an empirical formula of CH~2~."),
]
SOL[23] = [
    P(O("A") + " is incorrect. From the reaction scheme, the reaction involves the carbonyl carbon of a ketone and does not "
      "involve the C=O of the ester. The product shows that the carbonyl group of the ester is involved."),
    P(O("B") + " is correct. The structure is correct."),
    P(O("C") + " is incorrect. The molecule has one missing –CH~2~."),
    P(O("D") + " is incorrect. The molecule has the double bond at the wrong position."),
]
SOL[24] = [
    P("During electrophilic addition in step 1, the more stable tertiary and secondary carbocations are formed."),
    TBL([[IMGI(24, 1), IMGI(24, 2)], ["Intermediate", "T"]]),
    P("After the carbocation is formed, Br^-^ reacts with the carbocation to form T."),
    P("After step 2, from the change in molecular formula from T (C~15~H~26~Br~2~) to V (C~17~H~26~N~2~), it can be deduced "
      "that nucleophilic substitution occurred when the 2 Br atoms are replaced by CN^-^. Thus, the reagent for step 2 is "
      "KCN in ethanol, with heating."),
]
SOL[25] = [
    IMG(25, 1),
    P("Two repeat units of the polymer"),
    P("From the above repeat units, it can be deduced that this is an addition polymer."),
    P("The monomer should be as follows."),
    IMG(25, 2),
    P("As each monomer contains 4 carbon atoms, a molecule which contains a total of 400 carbon atoms should be made of "
      "100 monomers."),
]
SOL[26] = [
    P("With the dimension of 0.1 m, the number of Ag atoms = 0.1 ÷ (3.0 × 10^-12^) = 3.33 × 10^10^"),
    P("On one side of the electrode, the number of Ag atoms = 1000 × (3.33 × 10^10^)^2^"),
    P("Since the electrode has two sides, the total number of Ag atoms = 2 × 1000 × (3.33 × 10^10^)^2^ = 2.22 × 10^24^<br>"
      "Amount of Ag = 2.22 × 10^24^ ÷ (6.02 × 10^23^) = 3.69 mol"),
    PC("Ag^+^ + e^-^ → Ag"),
    P("Amount of e^-^ = 3.69 × 1 = 3.69 mol"),
    P("Charge transferred = 3.69 × 96 500 = 356 085 C"),
    P("Time = 356 085 ÷ 4.0 = 89 021.25 s<br>= 89 021.25 ÷ 3600<br>= 24.7 h"),
]
SOL[27] = [
    P("For the standard potential of a half-cell to be measured, the gas involved has a partial pressure of 1 bar and the "
      "aqueous ions involved need to have a concentration of 1.00 mol dm^-3^. As sulfuric acid is a dibasic acid, its "
      "concentration has to be 0.500 mol dm^-3^ to produce 1.00 mol dm^-3^ of H^+^ ions."),
    P("The electrode used must be an inert element. Therefore, only platinum can be used as the metal electrode."),
]
SOL[28] = [
    P(ST("1") + " is correct.<br>" + ECELL + " = " + E_STD + "(Mn^3+^|Mn^2+^) − " + E_STD + "(MnO~2~|Mn^3+^)<br>"
      "= +1.54 − (+0.95) = +0.59 V > 0 (spontaneous)<br>Mn^3+^ can be reduced to Mn^2+^ and oxidised to MnO~2~ "
      "simultaneously. Mn^3+^ disproportionates to form Mn^2+^ and MnO~2~."),
    P(ST("2") + " is correct.<br>" + ECELL + " = " + E_STD + "(Mn^3+^|Mn^2+^) − " + E_STD + "(Mn^2+^|Mn)<br>"
      "= +1.54 − (−1.18) = +2.72 V > 0 (spontaneous)<br>Mn preferentially undergoes oxidation to form Mn^2+^. Mn donates "
      "electrons to reduce Mn^3+^ to Mn^2+^."),
    P(ST("3") + " is incorrect.<br>" + ECELL + " = " + E_STD + "(MnO~2~|Mn^3+^) − " + E_STD + "(Mn^2+^|Mn)<br>"
      "= +0.95 − (−1.18) = +2.13 V > 0 (spontaneous)<br>MnO~2~ preferentially undergoes reduction to form Mn^3+^. MnO~2~ "
      "gains electrons from Mn to oxidise it to Mn^2+^. Thus, MnO~2~ can oxidise Mn to Mn^2+^."),
]
SOL[29] = [
    P("Typical transition elements like vanadium have a higher density and a higher melting point than Group 2 elements."),
]
SOL[30] = [
    P("The oxidation number of Pt in the new compound = +4. In the cation, Pt can be bonded to either NH~3~ or Cl^-^ ligands."),
    P("Let the number of Cl^-^ ligands be <i>x</i>.<br>Since the co-ordination number is 6, the number of NH~3~ ligands = "
      "6 − <i>x</i>.<br>Since the overall charge of the cation is +2, the formula is [PtCl~<i>x</i>~(NH~3~)~6−<i>x</i>~]^2+^."),
    P("Hence +4 + <i>x</i>(−1) + (6 − <i>x</i>)(0) = +2<br>⇒ <i>x</i> = 2, i.e. there are two Cl^-^ ligands and four NH~3~ "
      "ligands surrounding the Pt" + OX("IV") + "."),
    P("Hence the formula of the new compound is [Pt(NH~3~)~4~Cl~2~]^2+^ 2Cl^-^, which tallies with Pt(NH~3~)~4~Cl~4~."),
]

# ------------------------------------------------------------------- output
assert sorted(SOL) == list(range(1, 31))
out = {}
for q in sorted(SOL):
    out[str(q)] = '<div class="worked-solution">\n%s\n</div>' % "\n".join(SOL[q])

# ------------------------------------------------------------------- checks
assert len(KEY) == 30 and all(v in "ABCD" for v in KEY.values())
import pymupdf

doc = pymupdf.open(PDF)
page1 = doc[0].get_text()
head = page1.split("Suggested Answers")[1]
printed = re.findall(r"^\s*(\d+)\s*\n\s*([A-D])\s*$", head.split("\n1 C")[0], flags=re.M)
tab = {int(n): c for n, c in printed}
assert len(tab) == 30, ("printed key table", tab)
assert all(tab[i] == KEY[i] for i in range(1, 31)), ("printed key table disagrees", tab)
# every solution starts with its own letter
alltext = "\n".join(p.get_text() for p in doc)
stated = {}
for m in re.finditer(r"(?m)^\s*(\d{1,2})\s*\n?\s*([A-D])\b(?:\s*\(|\s*$)", alltext):
    stated.setdefault(int(m.group(1)), m.group(2))
for m in re.finditer(r"(?m)^(\d{1,2}) ([A-D])\b", alltext):
    stated.setdefault(int(m.group(1)), m.group(2))
for i in range(1, 31):
    assert stated.get(i) == KEY[i], ("solution heading", i, stated.get(i), KEY[i])
for tok in ("3.18", "28.109", "0.061 nm", "+36", "24.7", "2.22", "356085", "+2.72", "+2.13", "+0.59"):
    assert tok.replace("+", "").replace(" ", "") in alltext.replace(" ", "").replace("+", ""), tok
counts = {c: sum(1 for v in KEY.values() if v == c) for c in "ABCD"}
print("key counts", counts)
assert len(ASSETS) == 14, len(ASSETS)
for q, html in out.items():
    own = len(re.findall(r'data-asset="VJC_H2_P1_Q%s_ans-' % q, html))
    assert own == sum(1 for a in ASSETS if a["question"] == int(q)), q
    bad = re.findall(r".{15}[~^@].{15}", re.sub(r"<[^>]+>", "", html).replace("→", ""))
    assert not bad, ("unconverted notation", q, bad[:3])
    assert "%s" not in html and "%%" not in html and "\x00" not in html, q
    assert re.search("[-]", html) is None, ("private-use glyph", q)
    assert "\t" not in html, q
    assert not re.search(r"\b(rxn|eqm|conc|soln|ppt|temp|amt|wrt|LCP)\b", html), ("short form", q)
    assert not re.search(r"dihydroxyl|dihyro|regeant|propnal|1,3-dihydroxypropane\b", html), ("school typo left", q)
    assert not re.search(r"[0-9]o\b", re.sub(r"<[^>]+>", "", html)) or q in ("5",), ("degree as letter o", q)
    assert "Option 1" not in html and "Option 2" not in html and "Option 3" not in html and "Option 4" not in html, q

(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(ASSETS, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_key.json").write_text(json.dumps({str(k): v for k, v in KEY.items()}, indent=1), encoding="utf-8")
print("OK: 30 solutions, key %s, %d answer snips" % ("".join(KEY[i] for i in range(1, 31)), len(ASSETS)))
