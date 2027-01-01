"""Hand transcription of TMJC 2024 H2 Prelim Paper 2 (9729/02, 12 Sep 2024, 5 structured Q, 75 marks) -> questions.json +
asset_plan.json. The school sent only the ANSWER copy (docx + Word PDF); the question text is the black text of those files.

Run from the repo root:  python3 ingest/build_tmjc24_p2.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school TMJC --year 2024 --paper 2 --level H2 --skip-assets=false

Conventions as build_tjc24_p2.py (printed "Fig." captions typed, not cropped; [n] as span.mk; answer spaces not
reproduced, except the blanks in Q1(c)(i) and Q3(c)(ii) and the boxes inside the Q5(d) scheme). The equation arrows in
2.1-2.3 and Ca3(PO4)2 are MathType objects (a box in the PDF): typed as the equilibrium sign.

Wording fixed: Q1 "such sapphires" -> "such as sapphires"; 1(c) "spilt" -> "split"; 1(c)(iv) "ions forms" -> "ions
form"; Q2(b) "The numerical value ... are" -> "The numerical values ... are"; Q3(a) "aldehyde can react with alcohol ...
to give hemiacetal" -> "an aldehyde ... an alcohol ... a hemiacetal"; Q3(b) the school's label "(iii)" -> "(ii)" (its
"(ii)" is an empty label); 3(d) "due to the ability" -> "due to their ability"; 3(e) "Compound K and L" -> "Compounds
K and L"; 5(a) "The use of Data Booklet" -> "Use of the data booklet ..." (house line); "Ag3Sn, and Sn8Hg layers each"
-> "The Ag3Sn and Sn8Hg layers each"; "Sn2+ ions ... reacts with the aluminum" -> "react with the aluminium";
"aluminum foil" -> "aluminium foil"; 5(c) "formed in the step 2" -> "formed in step 2"; 5(c)(i) full stop after
"(curly arrows are not required)"; figure label "stryene" -> "styrene" (crop script).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "TMJC", "H2", "P2", 2024
M = "−"                              # minus sign U+2212
def sub(s): return "<sub>%s</sub>" % s
def sup(s): return "<sup>%s</sup>" % s
def i(s): return "<i>%s</i>" % s
def b(s): return "<b>%s</b>" % s
def mk(n): return '<span class="mk">[%d]</span>' % n
def p(s): return "<p>%s</p>" % s
def c(s): return '<p class="c">%s</p>' % s
def ul(*items): return '<ul class="stmts">%s</ul>' % "".join("<li>%s</li>" % x for x in items)
def cap(s): return c(b(s))
def th(s): return "<th>%s</th>" % s
def td(s): return "<td>%s</td>" % s
def tr(*cells): return "<tr>%s</tr>" % "".join(cells)
def table(*rows): return '<table class="qt center">%s</table>' % "".join(rows)
def name(slot): return "%s_%s_%s_%s_%d.png" % (SCHOOL, LEVEL, PAPER, slot, YEAR)
def F(slot): return '<div class="fig" data-slot="%s">figure</div>' % slot
def IMG(slot, alt): return '<img data-asset="%s" alt="%s" style="vertical-align:middle">' % (name(slot), alt)


L = '<i class="el">l</i>'
CL = "C" + L
AL = "A" + L
H2O = "H" + sub(2) + "O"
KJ = "kJ mol" + sup(M + "1")
MDM3 = "mol dm" + sup(M + "3")
DB = i("Data Booklet")
PS = '<sup><span class="pl-sym">⦵</span></sup>'
DOT = "•"
EQ = "⇌"
TO = "→"
def SR(s): return '<span class="sr">%s</span>' % s
def frac(a, z): return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (a, z)
def eqn(label, body): return '<p class="eqn">%s        %s</p>' % (label, body)
def qs(s): return '<p class="qstem">%s</p>' % s
CR3 = "Cr" + sup("3+")
HCO3 = "HCO" + sub(3) + sup(M)
CO3 = "CO" + sub(3) + sup("2" + M)
KSP = i("K") + sub("sp")
CAP = "Ca" + sub(3) + "(PO" + sub(4) + ")" + sub(2)
CAC2 = "CaC" + sub(2)
C2H2 = "C" + sub(2) + "H" + sub(2)
NIT = "NH" + sub(4) + "NO" + sub(3)
SN2 = "Sn" + sup("2+")
AG3 = "Ag" + sub(3) + "Sn"
SN8 = "Sn" + sub(8) + "Hg"
CHCL3 = "CH" + CL + sub(3)
RAD = DOT + "CH" + CL + sub(2)
d = i("d")

E21 = eqn("equation 2.1", "2MgO(s)  +  2%s%s(g)  %s  2Mg%s%s(s)  +  O%s(g)" % (CL, sub(2), EQ, CL, sub(2), sub(2)))
E22 = eqn("equation 2.2", "2%s(aq)  %s  %s(aq)  +  CO%s(g)  +  %s(%s)" % (HCO3, EQ, CO3, sub(2), H2O, L))
E23 = eqn("equation 2.3", "M%s(aq)  +  %s(aq)  %s  MCO%s(s)    where M = Ca or Mg" % (sup("2+"), CO3, EQ, sub(3)))
E41 = eqn("equation 4.1", "%s(s) + 2%s(%s) %s Ca(OH)%s(s) + %s(g)" % (CAC2, H2O, L, TO, sub(2), C2H2))
E42 = eqn("equation 4.2", "%s(g) + %s O%s(g) %s 2CO%s(g) + %s(g)" % (C2H2, frac("5", "2"), sub(2), TO, sub(2), H2O))
E43 = eqn("equation 4.3", "4%s(s) %s 3N%s(g) + 2NO%s(g) + 8%s(g)" % (NIT, TO, sub(2), sub(2), H2O))

Q = {}
# ---------------------------------------------------------------- Q1
Q[1] = dict(marks=13, intro=[
    p("Some main group elements are similar to transition elements as they are capable of showing different oxidation states."),
], parts=[
    ("(a)", p("Fig. 1.1 shows a sketch of the nine successive ionisation energies of element " + b("A") + ", a main group element.")
            + F("Q1_a") + cap("Fig. 1.1")),
    ("(a)(i)", p("Write the equation for the third ionisation energy of element " + b("A") + ". " + mk(1))),
    ("(a)(ii)", p("Explain the general trend in successive ionisation energy shown in the graph of Fig. 1.1. " + mk(2))),
    ("(a)(iii)", p("Suggest, with reasoning, the group number of element " + b("A") + " and state its identity, given that it belongs "
                   "to Period 4. " + mk(2)),
                 p("Transition elements form complexes that are responsible for the colour of many gemstones such as sapphires and "
                   "rubies.")),
    ("(b)", p("Define the term " + i("transition element") + ". " + mk(1))),
    ("(c)", p("In an isolated gas phase transition metal ion, the " + d + "-orbitals have the same energy. However, in the octahedral "
              "complex ion, [Cr(" + H2O + ")" + sub(6) + "]" + sup("3+") + ", the " + d + " subshell is split into two energy levels.")),
    ("(c)(i)", p("Complete the electronic configuration of Cr and " + CR3 + ".") + p("Cr : 1s" + sup(2) + " ______________________")
               + p(CR3 + " : 1s" + sup(2) + " ______________________ " + mk(1))),
    ("(c)(ii)", p("Explain why the splitting of " + d + "-orbitals occurs in the presence of ligands. " + mk(1))),
    ("(c)(iii)", p("Draw and name the shape of one of the " + d + " orbitals in the lower energy level and one of the " + d +
                   " orbitals in the upper energy level for the octahedral complex ion. Indicate the axes labels clearly. " + mk(2))),
    ("(c)(iv)", p(CR3 + " ions form a complex that gives rise to the red colour of rubies. Explain how the colour arises. " + mk(2))),
    ("(d)", p("Chromium(" + SR("III") + ") picolinate, Cr(C" + sub(5) + "H" + sub(4) + "N(COO))" + sub(3) + ", another bright red "
              "complex, is used to treat Type 2 diabetes. Picolinate is bidentate and forms an octahedral complex ion with chromium(" +
              SR("III") + "). The nitrogen atom in the benzene ring of picolinate has a lone pair of electrons available for "
              "coordination.") + F("Q1_d") +
            p("Using the information provided, draw the octahedral structure of chromium(" + SR("III") + ") picolinate in the space "
              "below showing the coordinate bonds clearly. " + mk(1))),
])

# ---------------------------------------------------------------- Q2
ksp_rows = [("CaCO" + sub(3), "2.8 × 10" + sup(M + "9")), ("MgCO" + sub(3), "3.5 × 10" + sup(M + "8")),
            ("Ca(OH)" + sub(2), "5.5 × 10" + sup(M + "6")), ("Mg(OH)" + sub(2), "1.8 × 10" + sup(M + "11"))]
Q[2] = dict(marks=13, intro=[], parts=[
    ("(a)", p("Magnesium oxide reacts reversibly with chlorine according to the following equation.") + E21 +
            p("Under certain conditions, a dynamic equilibrium is established.")),
    ("(a)(i)", p("Explain what is meant by the term " + i("dynamic equilibrium") + ". " + mk(1))),
    ("(a)(ii)", p("At 1.00 × 10" + sup(5) + " Pa and 500 K, 70% of the initial amount of " + CL + sub(2) + "(g) has reacted with MgO.")
                + p("Calculate the equilibrium constant, " + i("K") + sub("p") + " for the reaction. " + mk(2))),
    ("(a)(iii)", p("Predict and explain the effect of decreasing the volume of the system in equation 2.1 on the") +
                 ul("composition of reactants and products " + mk(2),
                    "equilibrium constant, " + i("K") + sub("p") + ". " + mk(1))),
    ("(b)", p("Hard water is water that contains high concentrations of calcium and magnesium ions.") +
            p("Temporary hard water consists of dissolved hydrogencarbonate (" + HCO3 + ") ions. Heating " + HCO3 + " causes it to "
              "decompose according to equation 2.2. The carbonate then forms an insoluble metal carbonate with one of the metal ions "
              "according to equation 2.3, which gives the characteristic white ‘scales’ found in kettles used to boil such water.")
            + E22 + E23),
    ("(b)(i)", p("With reference to the equations given above, explain why the hardness of temporary hard water can be reduced by "
                 "boiling. " + mk(1)),
               p("The numerical values of the solubility products of some of the compounds involved in the processes in part " +
                 b("(b)") + " are shown in Table 2.1.") + cap("Table 2.1") +
               table(tr(th("Compound"), th("Solubility product, " + KSP + ", at 25 °C")), *[tr(td(x), td(y)) for x, y in ksp_rows])),
    ("(b)(ii)", p("Deduce whether calcium or magnesium ion is likely to be precipitated out first in equation 2.3. " + mk(1)),
                p("Hard water can be softened by raising the pH of the water to precipitate out some metal ions.") +
                p("A sample of hard water contained equal concentrations of calcium and magnesium ions at 8.00 × 10" + sup(M + "3") +
                  " " + MDM3 + " each. Its pH was raised to 10.0 at 25 °C.")),
    ("(b)(iii)", p("By considering the relevant ionic product, deduce which metal ion will be precipitated out. " + mk(2))),
    ("(c)", p("Phosphates from fertilizers used in agriculture could enter the water supply and combine with calcium ions present "
              "to form the sparingly soluble salt calcium phosphate, " + CAP + ". The value of " + KSP + " for calcium phosphate is "
              "1.0 × 10" + sup(M + "26") + ".")),
    ("(c)(i)", p("Write the " + KSP + " expression and calculate the solubility, in " + MDM3 + ", of calcium phosphate. " + mk(2))),
    ("(c)(ii)", p("Suggest why calcium phosphate is expected to be less soluble in phosphoric acid than it is in water. " + mk(1))),
])

# ---------------------------------------------------------------- Q3
Q[3] = dict(marks=17, intro=[], parts=[
    ("(a)", p("In the presence of a base catalyst, an aldehyde can react with an alcohol via nucleophilic addition to give a "
              "hemiacetal. An example involving propanal and methanol is shown below.") + F("Q3_a") +
            p("This reaction occurs via a three-step mechanism.") +
            table(tr(td("Step&nbsp;1"), td("The base removes a proton to form a methoxide anion, CH" + sub(3) + "O" + sup(M) + ".")),
                  tr(td("Step&nbsp;2"), td("The methoxide anion undergoes nucleophilic addition with the carbonyl group generating an "
                                      "anionic intermediate, in a rate determining step.")),
                  tr(td("Step&nbsp;3"), td("The anionic intermediate abstracts a proton from a CH" + sub(3) + "OH molecule."))) +
            p("Draw the mechanism for steps 2 and 3 of the reaction between propanal and methanol. In your answer, you should show "
              "all relevant charges, dipoles, and lone pairs; and show the movement of electrons using curly arrows. " + mk(3))),
    ("(b)", p("Butanone undergoes the same nucleophilic addition reaction with methanol.") + F("Q3_b") +
            p("Observations were made about the reactions as shown in Table 3.1.") + cap("Table 3.1") +
            table(tr(th(""), th("Reaction between propanal and methanol"), th("Reaction between butanone and methanol")),
                  tr(td("Relative rate of reaction"), td("faster"), td("slower")),
                  tr(td("Optical activity of product"), td("does not rotate plane polarised light"),
                     td("does not rotate plane polarised light")))),
    ("(b)(i)", p("Draw the structure of the product formed from the reaction between butanone and methanol. " + mk(1))),
    ("(b)(ii)", p("Explain the observations made about the two reactions in Table 3.1. Use the concepts of electronic and steric "
                  "effects, and stereochemistry in your answer. " + mk(3))),
    ("(c)", p("Paracetamol is an over-the-counter medication used to treat pain and fever. It can be prepared from phenol via a "
              "three-step synthesis as shown below.") + F("Q3_c")),
    ("(c)(i)", p("Suggest the structure of compound " + b("J") + ". " + mk(1))),
    ("(c)(ii)", p("Suggest the reagents and conditions for steps " + b("II") + " and " + b("III") + ".") +
                p("step " + b("II") + ": ______________________") + p("step " + b("III") + ": ______________________ " + mk(2))),
    ("(c)(iii)", p("Identify one possible organic side product with the molecular formula, C" + sub(6) + "H" + sub(4) + "N" + sub(2)
                   + "O" + sub(5) + ", formed in step " + b("I") + ". Suggest the reaction conditions to minimise its formation. "
                   + mk(2))),
    ("(d)", p("Amino acids are soluble in both dilute acids and dilute alkalis due to their ability to exist as zwitterions.")),
    ("(d)(i)", p("Explain what is meant by the term zwitterion. " + mk(1))),
    ("(d)(ii)", p("There are three p" + i("K") + sub("a") + " values associated with glutamic acid: 2.1, 4.1 and 9.5.") + F("Q3_dii") +
                p("Use the given p" + i("K") + sub("a") + " values to suggest") +
                '<ol class="stmts"><li>the structure of the major species present in a solution of glutamic acid at pH 6.0, and</li>'
                '<li>a pH at which the predominant species of glutamic acid is a zwitterion.</li></ol>' + p(mk(2))),
    ("(e)", p("Compounds " + b("K") + " and " + b("L") + " are isomers.") +
            table(tr(td("CH" + sub(3) + "COCH" + sub(2) + "N(CH" + sub(3) + ")" + sub(2)),
                     td("CH" + sub(3) + "CH" + sub(2) + "CON(CH" + sub(3) + ")" + sub(2))),
                  tr(td("Compound " + b("K")), td("Compound " + b("L")))) +
            p("Which of the isomers is a stronger base? Explain. " + mk(2))),
])

# ---------------------------------------------------------------- Q4
def dH(x, s): return "Δ" + i("H") + sub(x) + PS + " (" + s + ")"
Q[4] = dict(marks=16, intro=[
    p("Two fatal explosions occurred at a hazardous chemical storage facility in Tianjin, China, almost a decade ago in August "
      "2015. The chain of events which happened on that day is described below."),
    p(b("Stage 1: Fire")),
    p("An overheated container of dry nitrocellulose was reported to cause the initial fire. Firefighters arrived at the scene "
      "to douse the flames with water."),
    p(b("Stage 2: Reaction between water and calcium carbide")),
    p("Without prior knowledge of calcium carbide, " + CAC2 + "(s), also being stored in the facility, the firefighters continued "
      "spraying water on the chemical which quickly fizzled and released an explosive gas, ethyne, " + C2H2 + "(g)."),
    E41,
    p(b("Stage 3: First explosion")),
    p("After the ethyne had mixed sufficiently with the surrounding air, one part of this explosive gas mixture was ignited by "
      "the pre-existing flames, causing the first explosion."),
    E42,
    p(b("Stage 4: Second explosion")),
    p("The heat from the first explosion initiated a runaway decomposition of about 800 tonnes (1 tonne = 1000 kg) of ammonium "
      "nitrate, " + NIT + "(s), which was stored nearby. This decomposition reaction produced a large quantity of gases under high "
      "temperatures and pressures. The rapid expansion of the gases outwards destroyed almost everything in their path."),
    E43,
    p(b("The aftermath")),
    p("This was one of the worst industrial disasters in China that caused many deaths and injuries due to improper storage of "
      "explosive chemicals."),
], parts=[
    ("(a)", p("The carbon atoms in " + CAC2 + " and " + C2H2 + " have similar hybridisation and hence they have similar bonding "
              "between the two carbon atoms.")),
    ("(a)(i)", p("State the hybridisation of the carbon atoms in " + CAC2 + " and " + C2H2 + ". " + mk(1))),
    ("(a)(ii)", p("Using structure and bonding, explain why " + CAC2 + " is a solid at room temperature and pressure while " + C2H2 +
                  " is a gas. " + mk(2))),
    ("(a)(iii)", p("The anion in calcium carbide has an approximate " + i("M") + sub("r") + " of 24 and the cation has an approximate "
                   + i("A") + sub("r") + " of 40. Draw a dot-and-cross diagram to show the type of bonding present within a formula "
                   "unit of calcium carbide. " + mk(1))),
    ("(b)", p("The reaction of calcium carbide with water is exothermic and spontaneous.")),
    ("(b)(i)", p("Using the data in Table 4.1, calculate the enthalpy change of reaction for equation 4.1. " + mk(2)) +
               cap("Table 4.1") +
               table(tr(th(""), th("enthalpy change / " + KJ)),
                     tr(td(dH("f", CAC2 + "(s)")), td(M + "59.0")),
                     tr(td(dH("f", H2O + "(" + L + ")")), td(M + "285.8")),
                     tr(td(dH("f", "Ca(OH)" + sub(2) + "(s)")), td(M + "985.2")),
                     tr(td(dH("f", C2H2 + "(g)")), td("+226.6")))),
    ("(b)(ii)", p("Explain why the reaction in equation 4.1 is spontaneous at all temperatures. " + mk(1))),
    ("(c)", p("The first explosion was due to the combustion of ethyne, which is given in equation 4.2.") + E42),
    ("(c)(i)", p("Using bond energy values from the " + DB + ", show that the enthalpy change of combustion of ethyne is " + M +
                 "1240 " + KJ + ". " + mk(2))),
    ("(c)(ii)", p("Calculate the mass of ethyne needed to be completely burnt to raise the temperature of 1 kg of water from 30 °C "
                  "to its boiling point, assuming 80% efficiency. " + mk(2))),
    ("(d)", p("The second explosion caused by the decomposition of ammonium nitrate created an orange-brown fireball larger than "
              "the first one.")),
    ("(d)(i)", p("Suggest a reason why this second explosion was more detrimental than the first. " + mk(1))),
    ("(d)(ii)", p("Calculate the total volume of gases produced, in m" + sup(3) + ", when all the ammonium nitrate decomposed at "
                  "1000 °C and 1 atm. Hence, show that the diameter of the fireball is 186 m, assuming that the gases occupy a sphere. "
                  + mk(3)) +
                p("[Volume of sphere = " + frac("4", "3") + " π" + i("r") + sup(3) + "; where " + i("r") + " = radius; diameter = 2" +
                  i("r") + "]")),
    ("(d)(iii)", p("The diameter of the fireball was measured to be about 180 m, which was smaller than the calculated value in " +
                   b("(d)(ii)") + ". Suggest a reason why this was so. " + mk(1))),
])

# ---------------------------------------------------------------- Q5
ECELL = i("E") + PS + sub("cell")
KC = i("K") + sub("c")
Q[5] = dict(marks=16, intro=[qs("Use of the data booklet is relevant to this question.")], parts=[
    ("(a)", p("The materials used for filling dental cavities have evolved significantly over the centuries. French dentists were "
              "among the first to innovate by mixing mercury with other metals to create a material that could be used to fill "
              "cavities effectively.") +
            p("About a hundred years ago, a common filling material was copper amalgam, comprising roughly 30% copper and 70% "
              "mercury. However, this copper amalgam proved to be unstable and corroded over time. The copper in the amalgam oxidised "
              "while oxygen was reduced, leading to the generation of Cu" + sup("2+") + " ions, which caused teeth to develop a stain.")),
    ("(a)(i)", p("Construct the overall equation for the oxidation of copper by oxygen in the air in an acidic medium. " + mk(1))),
    ("(a)(ii)", p("Calculate the standard cell potential, " + ECELL + ", for this reaction. " + mk(1))),
    ("(a)(iii)", p("Given that " + ECELL + " = " + frac("RT", i("n") + "F") + " ln " + KC + ", determine the " + KC +
                   " value for the corrosion of the copper amalgam. " + mk(1)),
                 p("In contrast, modern dental amalgams are composed of a mixture of silver, tin, and mercury. This amalgam contains "
                   "three distinct solid layers: Ag" + sub(2) + "Hg" + sub(3) + ", " + AG3 + ", and " + SN8 + ".") +
                 p("The " + AG3 + " and " + SN8 + " layers each have their specific reduction potentials.") +
                 table(tr(th(""), th(i("E") + PS)), tr(td(SN2 + " / " + AG3), td(M + " 0.05 V")),
                       tr(td(SN2 + " / " + SN8), td(M + " 0.13 V")))),
    ("(a)(iv)", p("Suggest and explain which of these layers is more likely to be corroded by oxygen. " + mk(1)),
                p("The electrochemical properties of dental amalgams can cause discomfort in some unexpected situations. For instance, "
                  "if a person accidentally bites down on a piece of aluminium foil used in candy wrappers and it comes into contact "
                  "with a dental filling, an electrochemical cell is created in the mouth. This “cell” generates a small electric "
                  "current that can result in a sharp, sudden pain. In this electrochemical reaction, the " + SN2 + " ions formed "
                  "from the amalgam react with the aluminium and this leads to the formation of tin metal.")),
    ("(a)(v)", p("Write the overall equation for the electrochemical reaction between the " + SN2 + " ions in the amalgam and "
                 "aluminium. " + mk(1)),
               p("Small pieces of gold leaf can be used to decorate luxurious desserts. Unlike aluminium, gold does not induce pain "
                 "when bitten.")),
    ("(a)(vi)", p("Suggest why biting on a piece of gold metal does not cause the pain that aluminium foil does. " + mk(1))),
    ("(b)", p("Scientists are studying 2,3,3,4-tetramethylpentane, which has a molecular formula of C" + sub(9) + "H" + sub(20) +
              ". During the investigation, they study the free radical substitution chlorination of this alkane to understand the "
              "distribution of chlorinated products.") + F("Q5_b")),
    ("(b)(i)", p("Draw the structures for all possible monochlorinated isomers of 2,3,3,4-tetramethylpentane. " + mk(2))),
    ("(b)(ii)", p("It is found by experiment that during this type of reaction, primary, secondary and tertiary hydrogen atoms are "
                  "replaced by chlorine atoms at different rates as shown in Table 5.1.") + cap("Table 5.1") +
                table(tr(th("Reaction"), th("relative rate")),
                      tr(td("RCH" + sub(3) + " " + TO + " RCH" + sub(2) + CL), td("1")),
                      tr(td("R" + sub(2) + "CH" + sub(2) + " " + TO + " R" + sub(2) + "CH" + CL), td("4")),
                      tr(td("R" + sub(3) + "CH " + TO + " R" + sub(3) + "C" + CL), td("5"))) +
                p("Calculate the expected relative ratio of the monochlorinated isomers produced from the chlorination of "
                  "2,3,3,4-tetramethylpentane, using the information in Table 5.1 and the number of hydrogen atoms of each (primary, "
                  "secondary or tertiary) within the molecule. " + mk(1))),
    ("(c)", p("The Kharasch addition is a copper-catalysed free radical addition reaction where compounds such as excess " + CHCL3 +
              " are added to terminal alkenes.") + F("Q5_c") +
            p("The reaction proceeds via the following steps.") +
            ul("The initiation step involves the formation of a dichloromethyl free radical (" + RAD + ") from " + CHCL3 +
               " by the abstraction of the chlorine atom.",
               "The first propagation step involves " + RAD + " adding to a terminal alkene molecule to form a free radical "
               "intermediate. The relative stabilities of free radical intermediates are similar to the relative stabilities of "
               "carbocations.",
               "In the second propagation step, the free radical intermediate formed in step 2 reacts with " + b("excess") + " " +
               CHCL3 + " to form the final product and regenerate " + RAD + ".")),
    ("(c)(i)", p("Write equations for the first and second propagation steps in this reaction between " + RAD + " and styrene. "
                 "(curly arrows are not required). In your answer, show clearly the structure of the free radical intermediate that "
                 "is formed in the first propagation step. " + mk(2)) +
               p("You can represent styrene as Ph–CH=CH" + sub(2) + " in your drawing.") + F("Q5_ci") +
               p("In the above reaction, more than one possible free radical intermediate can be generated. Explain why one free "
                 "radical intermediate is likely to be formed in greater proportion. " + mk(1)),
               p("If excess styrene is used, the free radical intermediate formed in the first propagation step will react with "
                 "styrene to generate another radical of larger molecular mass.")),
    ("(c)(ii)", p("Compound " + b("B") + " with a molecular formula of C" + sub(17) + "H" + sub(17) + CL + sub(3) + " is formed in a "
                  "reaction that involves excess styrene reacting with " + CHCL3 + " in 2:1 mole ratio.") +
                p("Suggest the structure of compound " + b("B") + ". " + mk(1))),
    ("(d)", p("Benzocyclobutenone can be synthesised from styrene in three steps.") +
            p("Suggest reagents and conditions for each step. Draw the structures of the intermediate compounds. " + mk(3)) +
            F("Q5_d")),
])


# Names printed INSIDE a snipped figure that content_text should still carry (search only).
EXTRA_TEXT = {
    (1, "(a)"): "log (IE) number of electrons removed",
    (1, "(d)"): "picolinate ligand",
    (3, "(a)"): "propanal methanol strong base hemiacetal",
    (3, "(b)"): "butanone",
    (3, "(c)"): "phenol J 4-aminophenol paracetamol",
    (3, "(d)(ii)"): "glutamic acid pKa1 = 2.1 pKa2 = 4.1 pKa3 = 9.5",
    (5, "(b)"): "2,3,3,4-tetramethylpentane",
    (5, "(c)"): "R CH=CH2 + CHCl3 Cu",
    (5, "(c)(i)"): "styrene PhCH=CH2",
    (5, "(d)"): "styrene 3 steps benzocyclobutenone reagents and conditions",
}
def lead_inline(h):
    """A part's FIRST paragraph is left bare so its text continues the line the label sits on."""
    if h.startswith("<p>"):
        j = h.index("</p>")
        return h[3:j] + h[j + 4:]
    return h


NB = "&nbsp;"
def nbsp(h):
    """Bind a value to its unit (and the factors of a x 10^n) so a line never breaks between them."""
    h = re.sub(r"(\d) (?=(?:°C|K\b|g\b|kg\b|cm<sup>|dm<sup>|mol\b|kJ\b|J\b|V\b|A\b))", r"\1" + NB, h)
    h = re.sub(r"\b(mol|kJ|g) (?=(?:dm|mol|cm)\b)", r"\1" + NB, h)
    h = re.sub(r"(\d) × (?=10)", r"\1" + NB + "×" + NB, h)
    return h


def strip(h):
    h = re.sub(r'<div class="fig"[^>]*>figure</div>', " ", h)
    h = re.sub(r'<img [^>]*alt="([^"]*)"[^>]*>', r"\1", h)
    h = h.replace("<br>", " ")
    h = re.sub(r"</(p|li|tr|div)>", " ", h)
    h = re.sub(r"</(td|th)>", " | ", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = h.replace("&nbsp;", " ")
    return re.sub(r"\s+", " ", h).strip()


rows, plan = [], []
for n in sorted(Q):
    d = Q[n]
    parts = [(x + ("",))[:3] for x in d["parts"]]
    html_blocks = list(d["intro"])
    text_bits = [strip(" ".join(d["intro"])), EXTRA_TEXT.get((n, None), "")]
    for label, h, tail in parts:
        text_bits += [label, strip(h), EXTRA_TEXT.get((n, label), ""), strip(tail)]
        html_blocks.append('<div class="qpart"><span class="pl">%s</span> %s</div>' % (label, lead_inline(h)))
        if tail:
            html_blocks.append(tail)
    text_bits.append("[Total: %d]" % d["marks"])
    html = nbsp("\n".join(html_blocks))
    got = sum(int(x) for x in re.findall(r'class="mk">\[(\d+)\]', html))
    assert got == d["marks"], (n, got, d["marks"])
    assert "√" not in html
    rows.append({"question_number": n, "type": "structured", "section": None, "marks": d["marks"],
                 "content_html": html, "content_text": re.sub(r"\s+", " ", " ".join(x for x in text_bits if x)).strip(),
                 "parts": [{"label": l} for l, _, _ in parts]})
    # assets in DOM order: block placeholders by data-slot, inline images by filename (first use only)
    seen = []
    for m in re.finditer(r'data-slot="([^"]+)"|data-asset="([^"]+)"', html):
        if m.group(1):
            full, kind = m.group(1), "block"
        else:
            full, kind = m.group(2)[len("TMJC_H2_P2_"):-len("_2024.png")], "inline"
        if full in seen:
            assert kind == "inline", ("duplicate block slot", full)
            continue
        seen.append(full)
        qs, slot = full.split("_", 1)
        assert qs == "Q%d" % n, full
        plan.append({"question": n, "part": None, "slot": slot, "ordinal": len(seen), "kind": kind, "storage_path": name(full)})

assert sum(r["marks"] for r in rows) == 75
(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks,", len(plan), "assets")
for a in plan: print("  Q%d %-6s ord %d  %s" % (a["question"], a["slot"], a["ordinal"], a["storage_path"]))
