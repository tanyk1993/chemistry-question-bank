"""Hand transcription of TMJC 2024 H2 Prelim Paper 3 (9729/03, 17 Sep 2024, 5 questions; Section B: answer one of Q4/Q5,
both loaded, 100 marks in all) -> questions.json + asset_plan.json. Text is taken from the school's question paper.

Run from the repo root:  python3 ingest/build_tmjc24_p3.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school TMJC --year 2024 --paper 3 --level H2 --skip-assets=false

Conventions as build_tmjc24_p2.py (printed "Fig." captions typed, not cropped; [n] as span.mk; answer spaces not
reproduced). The arrow in the Co3O4 equation is a box in the PDF: typed as an arrow.

Changed by user ruling (2027-01-02): 2(a)(ii) "complex A is square planar" -> "tetrahedral" ([CoCl4]2-).

Wording fixed: 1(b) "0.200 mol dm-3 of ethanoic acid" -> "0.200 mol dm-3 ethanoic acid"; 1(b)(i) "at equivalence point"
-> "at the equivalence point"; 2(b) "listed in the Table 2.1" -> "listed in Table 2.1"; 2(d)(ii) "Use relevant
information ..., suggest" -> "Using relevant information ..., suggest"; 3(a) "The kinetics ... is" -> "are"; "An
[BP]-time graph" -> "A [BP]-time graph"; 4(a) "Equation 1 ... 12e" -> "12e-"; "consumed, and products" -> "consumed and
products"; 4(a)(i) "two half-equations, for" (comma removed) and "ethanoic acid, ethanal" -> "ethanoic acid and
ethanal"; 4(b)(i) "298K" -> "298 K"; 4(d)(i) "for each of the step from steps 1-2" -> "for each of steps 1-2"; 5(a)
"into its diazonium salts" -> "into their"; 5(d)(ii) stray comma after "SiF4" removed.
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "TMJC", "H2", "P3", 2024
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
L = '<i class="el">l</i>'
CL = "C" + L
AL = "A" + L
H2O = "H" + sub(2) + "O"
KJ = "kJ mol" + sup(M + "1")
MDM3 = "mol dm" + sup(M + "3")
CM3 = "cm" + sup(3)
DB = i("Data Booklet")
PS = '<sup><span class="pl-sym">⦵</span></sup>'
EQ = "⇌"
TO = "→"
MN = sup(M)
def qs(s): return '<p class="qstem">%s</p>' % s
def eqp(s): return '<p class="c">%s</p>' % s
def ol(*items): return '<ol class="stmts">%s</ol>' % "".join("<li>%s</li>" % x for x in items)
KA = i("K") + sub("a")
def dH(x): return "Δ" + i("H") + PS + sub(x)
def co(l, ch): return "[Co(" + l + ")" + sub(6) + "]" + sup(ch)
FE = "[Fe(" + H2O + ")" + sub(6) + "]" + sup("3+")
CO2 = "CO" + sub(2)
CO3O4 = "Co" + sub(3) + "O" + sub(4)
HSO3p = "HSO" + sub(3) + sup("+")
HSO3m = "HSO" + sub(3) + MN
SO3 = "SO" + sub(3)
H2SO4 = "H" + sub(2) + "SO" + sub(4)
ETOH = "CH" + sub(3) + "CH" + sub(2) + "OH"
B = b

Q = {}
# ---------------------------------------------------------------- Q1
Q[1] = dict(marks=15, intro=[
    p("Ethanoic acid, CH" + sub(3) + "COOH, is a common precursor used in industries to synthesise more complex compounds."),
], parts=[
    ("(a)", p("Ethanoic acid has a " + KA + " value of 1.74 × 10" + sup(M + "5") + ".")),
    ("(a)(i)", p("Calculate the pH of 0.200 " + MDM3 + " ethanoic acid to 1 decimal place. " + mk(1))),
    ("(a)(ii)", p("Write the " + KA + " expression for ethanoic acid. " + mk(1))),
    ("(b)", p("An aliquot of 25.0 " + CM3 + " of 0.200 " + MDM3 + " ethanoic acid is titrated with 25.0 " + CM3 + " of 0.200 "
              + MDM3 + " NaOH solution.")),
    ("(b)(i)", p("Explain, with the aid of a chemical equation, why the pH at the equivalence point is alkaline. " + mk(2))),
    ("(b)(ii)", p("A buffer was formed during this titration. Write a chemical equation to show how the buffer solution resists "
                  "pH change when a small amount of NaOH is added. " + mk(1))),
    ("(b)(iii)", p("By using the " + KA + " value from " + B("(a)") + ", calculate the pH of the solution to 2 decimal places "
                   "when 15.0 " + CM3 + " of NaOH was added. " + mk(3))),
    ("(c)", p("A sample of industrial waste contains only hydrochloric acid and ethanoic acid. 50.0 " + CM3 + " of the industrial "
              "waste was collected in a volumetric flask and topped up to 250 " + CM3 + ". A 25.0 " + CM3 + " sample of the "
              "resultant solution was then titrated using 0.200 " + MDM3 + " NaOH solution, giving two equivalence points at "
              "12.40 " + CM3 + " and 23.55 " + CM3 + ". The first equivalence point is for the neutralisation reaction with HC"
              + L + ".")),
    ("(c)(i)", p("Both hydrochloric acid and ethanoic acid are Brønsted-Lowry acids.") +
               p("Define the term " + i("Brønsted-Lowry acid") + ". " + mk(1))),
    ("(c)(ii)", p("Calculate the concentration of hydrochloric acid present in the 50.0 " + CM3 + " sample of industrial waste. "
                  + mk(3))),
    ("(c)(iii)", p("Hence, calculate an approximate value for the pH of the industrial waste. Give your answer to 1 decimal "
                   "place. " + mk(1))),
    ("(c)(iv)", p("Sketch the shape of the titration curve and circle the portion that represents a buffer solution. No "
                  "numerical pH values are needed. " + mk(2))),
])

# ---------------------------------------------------------------- Q2
Q[2] = dict(marks=21, intro=[
    p("Cobalt is a critical component in lithium-ion batteries, which are essential for powering electric vehicles and portable "
      "electronics due to their high energy density and reliability."),
], parts=[
    ("(a)", p("The following sequence of reactions in Fig. 2.1 involves cobalt and its complexes.") + F("Q2_a") + cap("Fig. 2.1")),
    ("(a)(i)", p("State the type of reaction that occurred in step 3 and the role of H" + sub(2) + "O" + sub(2) + " in step 8. "
                 + mk(2))),
    ("(a)(ii)", p("Given that complex " + B("A") + " is tetrahedral in shape, suggest the identities of complexes " + B("A") +
                  " and " + B("B") + ". " + mk(2))),
    ("(a)(iii)", p("When solutions of " + co(H2O, "2+") + " and " + FE + " are each mixed with sodium carbonate solution, "
                   "different reactions occur. " + FE + " produces effervescence of " + CO2 + " but not " + co(H2O, "2+") + ".") +
                 p("Explain why " + FE + " results in the evolution of carbon dioxide gas when reacted with carbonate ions. "
                   + mk(2))),
    ("(b)", p(CO3O4 + ", also known as cobalt tetroxide, is a black ionic compound that contains both Co" + sup("2+") + " and Co"
              + sup("3+") + " ions.")),
    ("(b)(i)", p("Suggest the ratio of the two different cobalt ions in " + CO3O4 + ". " + mk(1)),
               p("Cobalt tetroxide can be reduced to cobalt oxide at 900 °C.") +
               eqp(CO3O4 + "(s)  " + TO + "  3CoO(s) + ½O" + sub(2) + "(g)" + "&nbsp;" * 8 + dH("rxn") + " 1") +
               p("Some relevant thermochemical data is listed in Table 2.1 below.") + cap("Table 2.1") +
               table(tr(th("enthalpy change"), th("value / " + KJ)),
                     tr(td(dH("at") + " Co(s)"), td("+426")),
                     tr(td(dH("f") + " O" + sup("2" + M) + "(g)"), td("+850")),
                     tr(td("Lattice energy of CoO(s)"), td(M + "3910")),
                     tr(td(dH("f") + " " + CO3O4 + "(s)"), td(M + "910")))),
    ("(b)(ii)", p("Using the data given in Table 2.1 and relevant information from the " + DB + ", show that the standard "
                  "enthalpy change of formation of CoO, " + dH("f") + " CoO, is " + M + "237 " + KJ + ". " + mk(3))),
    ("(b)(iii)", p("Hence, determine the enthalpy change of reaction, " + dH("rxn") + " 1. " + mk(1))),
    ("(c)", p("Cobalt oxide exhibits behaviour like aluminium oxide in its chemical properties and reactions, displaying both "
              "acidic and basic characteristics depending on the reaction environment.")),
    ("(c)(i)", p("In your laboratory, you have three unidentified substances: magnesium oxide, silicon oxide and aluminium "
                 "oxide. Describe a method to identify each substance based on their reactions with acids and bases. Provide "
                 "relevant chemical equations for these reactions, describing the differences in their observable behaviours. "
                 + mk(4))),
    ("(c)(ii)", p("Draw a melting point trend graph for period 3 oxides. Explain why MgO has a higher melting point than Na"
                  + sub(2) + "O. " + mk(3))),
    ("(d)(i)", p("Describe the trend observed in the decomposition temperatures of Group 2 carbonates. " + mk(2))),
    ("(d)(ii)", p("Using relevant information from the " + DB + ", suggest which carbonate in Group 2 has a thermal "
                  "decomposition temperature similar to that of CoCO" + sub(3) + ". " + mk(1))),
])

# ---------------------------------------------------------------- Q3
RO = "RO" + MN
Q[3] = dict(marks=24, intro=[], parts=[
    ("(a)", p("Butylparaben (BP) is a member of the parabens family of organic compounds. Direct exposure to elevated levels of "
              "parabens is known to be harmful for human health.") +
            p("The kinetics of the hydrolysis of BP are investigated.") + F("Q3_a") +
            p("Two experiments at different pH levels were used to study the kinetics of the reaction. The pH of the reaction "
              "mixture was maintained throughout each experiment.") +
            p("A [BP]–time graph was plotted using the results obtained from the experiments.") + F("Q3_a2")),
    ("(a)(i)", p("Suggest why the pH of the reaction mixture was maintained throughout each experiment. " + mk(1))),
    ("(a)(ii)", p("Using the graph provided, show that the reaction is first order with respect to BP and first order with "
                  "respect to hydroxide ion. Hence, write the rate equation for this reaction. " + mk(4))),
    ("(a)(iii)", p("Suggest how the half-life for Experiment 1 would change when the initial concentration of BP is increased "
                   "to 2.00 × 10" + sup(M + "4") + " " + MDM3 + ". Explain your answer. " + mk(1)),
                 p("The basic hydrolysis of BP follows a nucleophilic acyl substitution mechanism.") + F("Q3_aiv") +
                 p("This mechanism occurs via three steps.") +
                 table(tr(td("Step&nbsp;1"), td("The hydroxide ion attacks the carbonyl carbon of the ester to form a tetrahedral "
                                              "intermediate.")),
                       tr(td("Step&nbsp;2"), td("This is followed by the removal of an alkoxide, " + RO + " from the tetrahedral "
                                              "intermediate to give a carboxylic acid.")),
                       tr(td("Step&nbsp;3"), td("The carboxylic acid is then quickly deprotonated by the alkoxide to give a "
                                              "carboxylate salt.")))),
    ("(a)(iv)", p("Draw the mechanism. In your answer, you should show all relevant charges, dipoles, and lone pairs; and show "
                  "the movement of electrons by curly arrows. " + mk(3))),
    ("(b)", p("Paracetamol can be synthesised by reacting ethanoic anhydride, (CH" + sub(3) + "CO)" + sub(2) + "O and the amino "
              "group of 4-aminophenol to form an amide via a nucleophilic acyl substitution mechanism.") + F("Q3_b")),
    ("(b)(i)", p("Phenols can also react with ethanoic anhydride. However, the amino group of 4-aminophenol reacts faster with "
                 "ethanoic anhydride than the hydroxy group, and the paracetamol product is isolated before the hydroxy group "
                 "reacts.") +
               p("Suggest a reason why the amino group reacts faster than the hydroxy group in the reaction between 4-aminophenol "
                 "and ethanoic anhydride. " + mk(1))),
    ("(b)(ii)", p("One of the factors that affect the rate of nucleophilic acyl substitution is the nature of the leaving group, "
                  "L.") + F("Q3_bii") +
                p("Leaving groups that form more stable anions, L" + MN + ", can be substituted more easily, leading to faster "
                  "reactions.") +
                p("Suggest why the synthesis of paracetamol should be carried out using ethanoic anhydride, (CH" + sub(3) + "CO)"
                  + sub(2) + "O instead of ethyl ethanoate, CH" + sub(3) + "CO" + sub(2) + "CH" + sub(2) + "CH" + sub(3) + ". "
                  + mk(2))),
    ("(c)", p("Esters can also be formed via Baeyer-Villiger reactions. A ketone is reacted with a peroxyacid, RCO" + sub(3) +
              "H and this involves inserting an O atom into a C–C bond adjacent to a carbonyl group. For example, methyl "
              "ethanoate can be synthesised from propanone.") + F("Q3_c")),
    ("(c)(i)", p("Name an ester that can be formed by reacting pentan-2-one with peroxyacid, RCO" + sub(3) + "H. " + mk(1))),
    ("(c)(ii)", p("The following reaction scheme involves using Baeyer-Villiger reaction to synthesise a cyclic ester, compound "
                  + B("C") + ".") + F("Q3_cii") +
                p("State the reagents and conditions required for step 1 and suggest structures for the organic compounds " +
                  B("A") + ", " + B("B") + " and " + B("D") + ". " + mk(4))),
    ("(d)", p("Compound " + B("E") + " has a molecular formula of C" + sub(6) + "H" + sub(9) + "O" + sub(3) + CL + " and is a "
              "neutral molecule. Compound " + B("E") + " reacts with hot sodium hydroxide, followed by acidification to yield two "
              "organic compounds, " + B("F") + " and " + B("G") + " in a 1:1 ratio.") +
            p("Compound " + B("F") + ", C" + sub(2) + "H" + sub(2) + "O" + sub(3) + ", gives an observation with Tollens’ "
              "reagent. It also reacts with hot acidified KMnO" + sub(4) + " to form carbon dioxide gas only.") +
            p("Compound " + B("G") + " contains 2 chiral carbon atoms and has a molecular formula of C" + sub(4) + "H" + sub(10) +
              "O" + sub(2) + ". Compound " + B("G") + " gives a negative test with 2,4–dinitrophenylhydrazine but reacts with "
              "hot aluminium oxide to form " + B("only") + " three isomers with the molecular formula of C" + sub(4) + "H" + sub(8)
              + "O. Only one of the three isomers, " + B("H") + " exhibits enantiomerism.") +
            p("Suggest structures for compounds " + B("E") + ", " + B("F") + ", " + B("G") + " and " + B("H") +
              ", showing your reasoning clearly. " + mk(7))),
])

# ---------------------------------------------------------------- Q4
Q[4] = dict(marks=20, intro=[
    p("Ethanol has numerous important applications across various industries, making it a vital compound in our daily lives."),
], parts=[
    ("(a)", p("Ethanol was electrolysed at different voltages in one research experiment. To achieve high energy efficiencies in "
              "cells, the yield of carbon dioxide in Equation 1 must be high.") +
            eqp("Equation 1: " + ETOH + " + 3" + H2O + " " + TO + " 2" + CO2 + " + 12e" + MN + " + 12H" + sup("+")) +
            p("However, in practice, low yields of " + CO2 + " have generally been reported, with the major products being ethanal "
              "and ethanoic acid. The three products at the anode, ethanoic acid, ethanal and carbon dioxide, were collected and "
              "analysed.") +
            p("The amounts of ethanol consumed and products were determined by proton nuclear magnetic resonance (NMR) "
              "spectroscopy while " + CO2 + " was measured with a non-dispersive infrared " + CO2 + " monitor.") +
            F("Q4_a") + cap("Fig. 4.1")),
    ("(a)(i)", p("Write the two half-equations for the reactions involving ethanol occurring at the anode to account for the two "
                 "major products, ethanoic acid and ethanal. " + mk(2))),
    ("(a)(ii)", p("Draw and label the direction of electron flow in the cell on Fig. 4.1. " + mk(1)),
                p("The percentages of products (ethanoic acid, ethanal and carbon dioxide) using catalyst mounted on a carbon "
                  "anode, platinum (Pt/C) are shown in Fig. 4.2.") + F("Q4_a2") + cap("Fig. 4.2") +
                p("[Source: Product Distributions and Efficiencies for Ethanol Oxidation in a Proton Exchange Membrane "
                  "Electrolysis Cell, Rakan M. Altarawneh and Peter G. Pickup, Journal of the Electrochemical Society, 2017, "
                  "volume 164, issue 7, http://jes.ecsdl.org/]")),
    ("(a)(iii)", p("Describe what happens to the chemical yield of ethanal using Pt/C as a catalyst when the voltage increases. "
                   + mk(1))),
    ("(a)(iv)", p("With reference to Fig. 4.2 and Equation 1, calculate the rate of reaction of carbon dioxide, in molecules per "
                  "minute, that produces a current of 1.00 A at 0.50 V using Pt/C as a catalyst. " + mk(3))),
    ("(b)", p("Ethanol is also being investigated as a fuel in fuel cells.") +
            p("The equation for the complete combustion of 1 mol of ethanol is shown below.") +
            eqp(ETOH + "(" + L + ") + 3O" + sub(2) + "(g) " + TO + " 2" + CO2 + "(g) + 3" + H2O + "(" + L + ")")),
    ("(b)(i)", p("The standard enthalpy change of combustion of ethanol, " + dH("c") + ", has a value of " + M + "1367 " + KJ +
                 ", and the entropy change for the same process is " + M + "140 J mol" + sup(M + "1") + " K" + sup(M + "1") + ".") +
               p("Calculate the standard Gibbs free energy change, Δ" + i("G") + PS + ", for the combustion of ethanol at 298 K. "
                 + mk(1))),
    ("(b)(ii)", p("Account for the negative sign of Δ" + i("S") + " for the complete combustion reaction of ethanol. " + mk(1))),
    ("(b)(iii)", p("Hence, comment on the effect of decreasing temperature on the spontaneity of the reaction. State any "
                   "assumption that must be made for your comment to be valid. " + mk(2))),
    ("(c)", p("The mechanism for the reaction of ethanol with SOC" + L + sub(2) + " in the presence of base is shown in "
              "Fig. 4.3.") + F("Q4_c") + cap("Fig. 4.3") +
            p("The reaction of " + B("V") + " with C" + L + MN + " ions in step 4 proceeds via an S" + sub("N") + "2 mechanism. "
              "Sulfur dioxide is a by-product of this reaction.")),
    ("(c)(i)", p("Complete the mechanism for step 1 on Fig. 4.3 by adding a lone pair, curly arrows and a dipole. " + mk(2))),
    ("(c)(ii)", p("Complete the mechanism for step 4 on Fig. 4.3 by adding " + B("three") + " curly arrows. " + mk(2))),
    ("(d)", p("Compound " + B("W") + " can be used to synthesise compound " + B("Z") + " by the four–step route shown in "
              "Fig. 4.4.") + F("Q4_d") + cap("Fig. 4.4")),
    ("(d)(i)", p("State the reagents and conditions required for each of steps 1–2 and suggest structures for the organic "
                 "compounds " + B("W") + ", " + B("X") + ", and " + B("Y") + ". " + mk(3))),
    ("(d)(ii)", p("Oxygen was accidentally added to " + B("step 4") + " in Fig. 4.4.") + cap("Table 4.1") +
                table(tr(th("Electrode reaction"), th(i("E") + PS + " / V")),
                      tr(td(HSO3m + " + 5H" + sup("+") + " + 4e" + MN + " " + EQ + " HS" + MN + " + 3" + H2O), td(M + "0.11")),
                      tr(td("SO" + sub(4) + sup("2" + M) + " + 3H" + sup("+") + " + 2e" + MN + " " + EQ + " " + HSO3m + " + " + H2O),
                         td("+0.54"))) +
                p("Use data from the " + DB + " and Table 4.1 to predict whether a side reaction between oxygen and " + HSO3m +
                  " can occur. Explain your reasoning. " + mk(2))),
])

# ---------------------------------------------------------------- Q5
RI = B("reaction I")
NACL, ALCL3, PCL5 = "NaC" + L, AL + CL + sub(3), "PC" + L + sub(5)
Q[5] = dict(marks=20, intro=[], parts=[
    ("(a)", p("Methyl orange is an azo dye which is commonly used as a pH indicator in titrations because of its clear and "
              "distinct colour change at different pH values and its structure is given below.") + F("Q5_a") +
            p("A precursor compound used in the synthesis of methyl orange is benzenesulfonic acid, which is produced by heating "
              "benzene with fuming sulfuric acid under reflux in " + RI + " shown in Fig. 5.1. Fuming sulfuric acid is a "
              "concentrated solution of sulfur trioxide, " + SO3 + ", in sulfuric acid, " + H2SO4 + ".") +
            F("Q5_a2") + cap("Fig. 5.1") +
            p(B("Reaction I") + " is an electrophilic substitution reaction which involves the following steps.") +
            ul("The first step involves the protonation of " + SO3 + " by " + H2SO4 + " to form " + HSO3p + ". The structure of "
               + HSO3p + " is shown.") + F("Q5_a3") +
            ul("In the second step, benzene reacts with " + HSO3p + " to form an intermediate.",
               "In the last step, the stable benzene ring is restored to form benzenesulfonic acid and " + H2SO4 +
               " is regenerated at the end of the reaction.")),
    ("(a)(i)", p("Outline the mechanism occurring in " + RI + " to form benzenesulfonic acid. Include all relevant charges, lone "
                 "pairs of electrons and curly arrows. " + mk(3)),
               p("Diazotization is the process of converting primary aromatic amines into their diazonium salts. Diazonium salts "
                 "are important synthetic intermediates that can undergo “coupling reactions” to form azo dyes.") +
               p("Fig. 5.2 shows the reaction scheme of how methyl orange can be formed from a primary aromatic amine.") +
               F("Q5_a4") + cap("Fig. 5.2")),
    ("(a)(ii)", p("Suggest the type of reaction for step 1 and step 3. " + mk(2))),
    ("(b)", p("When compound " + B("L") + " is reacted with C" + L + sub(2) + " dissolved in CC" + L + sub(4) + ", compounds " +
              B("M") + " and " + B("N") + " are two of the products formed, as shown in Fig. 5.3.") + F("Q5_b") + cap("Fig. 5.3") +
            p("Suggest why compound " + B("M") + " will be formed in a greater proportion. " + mk(1))),
    ("(c)", p("Fig. 5.4 shows the synthesis of compound " + B("Q") + " from but-2-ene.") + F("Q5_c") + cap("Fig. 5.4")),
    ("(c)(i)", p("Describe the C=C bond in but-2-ene with reference to the hybridisation of the carbon atoms and orbital "
                 "overlap. " + mk(2))),
    ("(c)(ii)", p("Suggest the reagents and conditions required for step II. " + mk(1)),
                p("There are three different types of compound " + B("Q") + " molecules, namely " + B("R") + ", " + B("S") +
                  " and " + B("T") + " molecules.") +
                ul("molecule " + B("R") + " has no effect on plane-polarised light",
                   "molecule " + B("S") + " rotates plane-polarised light by 15° to the left",
                   "molecule " + B("T") + " rotates plane-polarised light by 15° to the right")),
    ("(c)(iii)", p("Explain why molecule " + B("R") + " has no effect on plane-polarised light. " + mk(1))),
    ("(c)(iv)", p("Draw the structures of molecules " + B("S") + " and " + B("T") + ". " + mk(1))),
    ("(d)(i)", p("Describe the reactions, if any, of the chlorides " + NACL + ", " + ALCL3 + ", and " + PCL5 + ", with water. "
                 "Write equations for all reactions that occur, and suggest the pH of the resulting solutions. Relate the "
                 "reactivity of these chlorides to their structure and bonding. " + mk(5))),
    ("(d)(ii)", p("Table 5.1 gives the melting points, in °C, of the fluorides and chlorides of three elements in Period 3.") +
                cap("Table 5.1") +
                table(tr(th(""), th("sodium"), th("magnesium"), th("silicon")),
                      tr(td("fluoride"), td("993"), td("1261"), td(M + "90")),
                      tr(td("chloride"), td("801"), td("714"), td(M + "70"))) +
                p("Explain the differences in melting points between") +
                ul(NACL + " and Mg" + CL + sub(2) + " " + mk(1), "MgF" + sub(2) + " and SiF" + sub(4) + " " + mk(2))),
    ("(d)(iii)", p("Unlike magnesium fluoride which is highly insoluble in water, magnesium sulfate exhibits high solubility in "
                   "water. When magnesium sulfate dissolves, the anions and cations are each surrounded by water molecules.") +
                 p("Draw a simple diagram to show how a water molecule can be attached to a sulfate anion. Label the diagram to "
                   "show the type of interaction involved. " + mk(1))),
])


# Names printed INSIDE a snipped figure that content_text should still carry (search only).
EXTRA_TEXT = {
    (2, "(a)"): "cobalt complexes Co(H2O)6 2+ CoCO3 Co3O4 Co(NH3)6 en ethylenediamine",
    (3, "(a)"): "butylparaben hydrolysis OH- catalytic; [BP]-time graph Experiment 1 pH = 13.00 Experiment 2 pH = 12.52",
    (3, "(b)"): "4-aminophenol ethanoic anhydride paracetamol",
    (3, "(b)(ii)"): "nucleophile acyl substitution leaving group",
    (3, "(c)"): "propanone peroxyacid methyl ethanoate",
    (3, "(c)(ii)"): "A C7H12, B C6H10O, RCO3H, C C6H10O2 cyclic ester lactone, LiAlH4, D",
    (4, "(a)"): "electrolysis cell ethanol N2 electrode CO2 monitor sample for NMR coolant",
    (4, "(a)(ii)"): "Pt/C chemical yields against voltage",
    (4, "(c)"): "ethanol thionyl chloride mechanism",
    (4, "(d)"): "W C4H8, X, Y, K2Cr2O7 ethanal, HSO3- Z",
    (5, "(a)"): "methyl orange benzene SO3 benzenesulfonic acid",
    (5, "(a)(i)"): "Na2CO3 NaNO2 HCl diazonium salt methyl orange",
    (5, "(b)"): "L M N chlorination",
    (5, "(c)"): "but-2-ene 2,3-dichlorobutane Q",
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
            full, kind = m.group(2)[len("TMJC_H2_P3_"):-len("_2024.png")], "inline"
        if full in seen:
            assert kind == "inline", ("duplicate block slot", full)
            continue
        seen.append(full)
        qs, slot = full.split("_", 1)
        assert qs == "Q%d" % n, full
        plan.append({"question": n, "part": None, "slot": slot, "ordinal": len(seen), "kind": kind, "storage_path": name(full)})

assert sum(r["marks"] for r in rows) == 100
(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks,", len(plan), "assets")
for a in plan: print("  Q%d %-6s ord %d  %s" % (a["question"], a["slot"], a["ordinal"], a["storage_path"]))
