"""Hand transcription of NYJC 2024 H2 Prelim Paper 3 (9729/03, 5 structured) -> questions.json + asset_plan.json.
Same approach and output contract as build_nyjc26_p3.py (what gen_parts_migration.py reads). The school's PDF is the question
paper with the school's answers overlaid (blue 0000ff/3333ff, red marks, green notes); the question text below was read off
the NON-answer spans (black, and grey 2c2c2c on p13-17) of the Word PDF.
Run from the repo root:  python3 ingest/build_nyjc24_p3.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school NYJC --year 2024 --paper 3 --level H2

Marks: Q1-Q5 20 each = 100 (80 as sat: Section B is "answer one", Q4 or Q5). No Data-based flag (P3 rule).
Conventions as build_nyjc26_p3.py. Asset slots are listed per question in SLOTS (DOM order; the user's snip names):
Q4 starts with the inline ligand arc (img data-asset, matched by filename) then Fig 4.1.
Table captions printed ABOVE a table are typed above it; figure captions are typed under the snip.
Q3(c)(iv): "in page 18" in the printed question is dropped ("below"), since page numbers do not exist on the site.
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "NYJC", "H2", "P3", 2024
FIG = '<div class="fig">figure</div>'
M = "−"                                   # minus sign U+2212
def sub(s): return "<sub>%s</sub>" % s
def sup(s): return "<sup>%s</sup>" % s
def i(s): return "<i>%s</i>" % s
def b(s): return "<b>%s</b>" % s
def mk(n): return '<span class="mk">[%d]</span>' % n
def p(s): return "<p>%s</p>" % s
def c(s): return '<p class="c">%s</p>' % s
def ceqn(s): return '<p class="c eqn">%s</p>' % s
def ul(*items): return '<ul class="stmts">%s</ul>' % "".join("<li>%s</li>" % x for x in items)
def ol(*items): return '<ol class="stmts">%s</ol>' % "".join("<li>%s</li>" % x for x in items)
def cap(s): return c(b(s))
def th(s): return "<th>%s</th>" % s
def td(s): return "<td>%s</td>" % s
def tr(*cells): return "<tr>%s</tr>" % "".join(cells)
def table(*rows): return '<table class="qt">%s</table>' % "".join(rows)
def frac(n, d): return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (n, d)

L = '<i class="el">l</i>'                  # element l
CL = "C" + L
K = i("K")
MDM = "mol dm" + sup(M + "3")
DEL = "Δ"
EM = "&emsp;"
STD = sup('<span class="pl-sym">⦵</span>')
DOT = "•"
def F(s):
    """Formula string: subscript digits after a letter or ')', element l in Cl italic."""
    s = re.sub(r"(?<=[A-Za-z\)])(\d+)", lambda m: sub(m.group(1)), s)
    return s.replace("Cl", CL)
def pK(s): return "p" + K + sub(s)
def Ka(): return K + sub("a")
def Ksp(): return K + sub("sp")
def Kp(): return K + sub("p")
def dHr(): return DEL + i("H") + sub(i("r"))
def dGstd(): return DEL + i("G") + STD
def Ecell(): return i("E") + STD + sub("cell")
AL = "A" + L
ALCL3 = AL + CL + sub(3)
OHm = "OH" + sup(M)
def x10(a, n): return "%s × 10%s" % (a, sup(M + str(n)))
def chg(sym, ch): return F(sym) + sup(ch)


Q = {}
SUPM = lambda n: sup(M + str(n))
def kjmol(): return "kJ mol" + SUPM(1)
DH = DEL + i("H") + STD
DS = DEL + i("S") + STD
INLINE_ARC = '<img data-asset="NYJC_H2_P3_Q4_a2_2024.png" alt="">'
DB = i("Data Booklet")

# ---------------------------------------------------------------- Q1
Q[1] = dict(marks=20, intro=[p("Acrylic acid is a major building block used in the manufacture of a wide range of industrial and consumer products. In 2022, the global market for "
                               "acrylic acid was approximately 6.7 million tonnes valued at USD 14.1 billion."), FIG], parts=[
    ("(a)", p("One method of synthesising acrylic acid is by reacting propene and steam with palladium (Pd) catalyst in a fuel cell as shown in Fig. 1.1. Pd serves as both an "
              "electrode and a catalyst in the fuel cell.") +
            p("Propene is pumped in at the Pd electrode, while air (as a source of oxygen) is pumped in at the other electrode (platinum, Pt). The cell is operated in the gas phase "
              "at 365 K and atmospheric pressure. Electricity is generated during the reaction, making the process economically viable.") + FIG + cap("Fig. 1.1")),
    ("(a)(i)", p("Explain fully why Pd is suitable to serve " + b("both") + " roles in the fuel cell. " + mk(2))),
    ("(a)(ii)", p("Write half-equations for the reactions occurring at the cathode and the anode in the fuel cell. State the polarities of each electrode. " + mk(3)),
     p("The cell potential of the fuel cell was measured to be +0.70 V under the operating conditions.")),
    ("(a)(iii)", p("Use your answer in " + b("(a)(ii)") + " and the " + DB + " to determine the electrode potential of the acrylic acid/propene half-cell. " + mk(1))),
    ("(a)(iv)", p("Calculate " + DEL + i("G") + " for the following overall equation of the fuel cell.") + FIG + c(mk(2))),
    ("(a)(v)", p("Describe and explain how electrode potential of the oxygen/water half-cell will change when pH of the whole cell was increased slightly.") +
               p("Given electrode potential of the acrylic acid/propene half-cell will be affected similarly, deduce the overall effect on the cell potential of the fuel cell. "
                 "Explain your reasoning. " + mk(2))),
    ("(a)(vi)", p("Write an equation to show the acid-base reaction taking place in the cation exchange membrane when pH of the whole cell was increased via addition of OH" +
                  sup(M) + "(aq) ions. " + mk(1))),
    ("(b)", p("Acrylic acid can be treated with different reducing agents to form different products as shown in Fig. 1.2.") + FIG + cap("Fig. 1.2")),
    ("(b)(i)", p("Suggest reasons to explain Fig. 1.2. You may find it helpful to discuss strength of reducing agents and how the reducing agents work in your answer. " + mk(3))),
    ("(b)(ii)", p("Acrylic acid has a p" + K + sub("a") + " of 4.25, while propanoic acid has a p" + K + sub("a") + " of 4.72. Explain why the p" + K + sub("a") +
                  " of acrylic acid is lower than that of propanoic acid. " + mk(1))),
    ("(b)(iii)", p("Propanoic acid has the molecular formula " + F("C3H6O2") + ".") +
                 p("There are two isomeric esters with the same molecular formula as propanoic acid.") +
                 p("Draw the structures of the esters and suggest a simple chemical test to distinguish them. " + mk(3))),
    ("(c)", p("Polymerisation is a process through which a large number of monomer molecules react together to form a long chain known as a polymer. Acrylic acid can be readily "
              "polymerised to form poly(acrylic acid), PAA, a useful material for making thickening agents and super absorbent polymers for use in diapers.") + FIG),
    ("(c)(i)", p("There are two general types of polymerisation reactions: addition polymerisation and condensation polymerisation. Suggest, with explanation, the type of "
                 "polymerisation that has taken place in the formation of PAA. " + mk(1))),
    ("(c)(ii)", p("PAA is a very effective thickening agent. In aqueous solutions of pH > 6, the polymer chain stretches out from a random coil formation. This causes the polymer "
                  "to take up a lot more space, resisting the flow of the solvent molecules around it, hence, making the solution viscous.") +
                p("By considering the interaction between the polymer chains, explain why the polymer chain stretches out and take up more space at pH > 6. " + mk(1))),
])

# ---------------------------------------------------------------- Q2
Q[2] = dict(marks=20, intro=[p("Oxygen and sulfur belong to the same group. Although they share similar properties, they also behave differently due to different electronegativity.")], parts=[
    ("(a)(i)", p("Explain what is meant by the term " + i("electronegativity") + ". " + mk(1))),
    ("(a)(ii)", p("Descending down a group, the electronegativity of atoms decreases. Explain the trend of electronegativity. " + mk(1)),
     p("Sulfur forms many cyclic allotropes with different ring sizes. In the gas phase, all ring sizes from S" + sub(3) + " to S" + sub(12) + " have been detected.") +
     p("When dissolved in a gaseous organic solvent, S" + sub(6) + ", S" + sub(7) + " and S" + sub(8) + " were all detected in equilibrium in the following proportions by mass:") +
     table(tr(td("ring size"), td("S" + sub(6)), td("S" + sub(7)), td("S" + sub(8))),
           tr(td("percentage by mass"), td("0.32"), td("0.76"), td("98.92"))) +
     p("The equation for the equilibrium between S" + sub(7) + "(g) and S" + sub(8) + "(g) is given below:") + ceqn("8S" + sub(7) + "(g) ⇌ 7S" + sub(8) + "(g)")),
    ("(b)(i)", p("Calculate the amount, in moles, of S" + sub(7) + " and S" + sub(8) + " at equilibrium when 1.00 g of sulfur is dissolved in 1 dm" + sup(3) + " of an organic solvent. " + mk(2))),
    ("(b)(ii)", p("Write an expression for the equilibrium constant, " + K + sub("C") + ", and calculate its value for the above reaction between S" + sub(7) + " and S" + sub(8) + ". " + mk(2))),
    ("(b)(iii)", p("At constant volume, the pressure of the system was increased, and the system was allowed to reach equilibrium. State and explain the effect on the composition "
                   "of the reaction mixture, and the value of " + K + sub("C") + ". " + mk(2)),
     p("The shape of the S" + sub(7) + " and S" + sub(8) + " molecules are as follows.") + FIG),
    ("(c)(i)", p("Define the term " + i("bond energy") + " with reference to the S–S bonds in S" + sub(8) + ". " + mk(1))),
    ("(c)(ii)", p("Given that the S–S bond energy in S" + sub(7) + " is 260.0 " + kjmol() + " and that in S" + sub(8) + " is 263.3 " + kjmol() +
                  ", and considering the structures of the S" + sub(7) + " and S" + sub(8) + " molecules, calculate the enthalpy change for the reaction between S" + sub(7) + " and S" + sub(8) + ".") +
                ceqn("8S" + sub(7) + "(g) ⇌ 7S" + sub(8) + "(g)") + c(mk(1))),
    ("(c)(iii)", p("Using your answers in " + b("(b)(ii)") + " and " + b("(c)(ii)") + ", and given that:") + ceqn(DEL + i("G") + " = " + M + i("RT") + " ln " + K + sub("c")) +
                 p("calculate the entropy change of the reaction at 369 K. " + mk(2)),
     p("In organic chemistry, ethers are a class of compounds that contain an ether group; i.e. an oxygen atom connected to two alkyl or aryl groups. They have the general formula "
       "R–O–R’, where R and R’ represent alkyl or aryl groups. The C–O bonds in ethers are strong and are generally unreactive.") +
     p("However, on prolonged storage, ethers tend to form explosive hydroperoxides. This is due to a process called autoxidation. Autoxidation of ethers proceeds by a free-radical "
       "chain reaction consisting of a series of steps – initiation, propagation, and termination in repetitive cycles.") +
     p("A resonance form of the oxygen molecule can exist as a diradical. In this form, each oxygen has 7 electrons.") + FIG +
     p("The initiation and propagation steps of the autoxidation of an ether, diethyl ether, " + F("CH3CH2") + "–O–" + F("CH2CH3") + " is shown below. The hydroperoxide is mainly formed "
       "in the second propagation step.") +
     p(i("Initiation") + ": The alpha H (i.e. hydrogen atom on carbon adjacent to the oxygen) is abstracted by the radical.") + FIG + cap("Fig. 2.1")),
    ("(d)(i)", p("On Fig. 2.1, draw curly arrows in the steps above to complete the mechanism. " + mk(2))),
    ("(d)(ii)", p("Give the most stable carbon centered radicals and hydroperoxides formed when the following ethers undergoes autoxidation. " + mk(3)) + FIG +
                table(tr(th("Ether"), th("Carbon centered radical formed in initiation step"), th("Hydroperoxide")),
                      tr(td("first ether"), td(""), td("")), tr(td("second ether"), td(""), td("")))),
    ("(e)", p("The presence of peroxides in old samples of ethers may be detected by shaking them with a freshly prepared solution of acidified " + F("FeSO4") + " followed by addition of KSCN. "
              "The formation of a blood red complex, [Fe(H" + sub(2) + "O)" + sub(5) + "SCN]" + sup("2+") + " indicates that peroxides are present.")),
    ("(e)(i)", p("Identify the role of the peroxides when it reacts with acidified " + F("FeSO4") + ". Explain your answer. " + mk(1))),
    ("(e)(ii)", p("Suggest another simple chemical test to test for the presence of peroxides in ethers. State the observations for a positive test. " + mk(2))),
])

# ---------------------------------------------------------------- Q3
Q[3] = dict(marks=20, intro=[], parts=[
    ("(a)", p("Sketch a graph on the axis provided to show the variation in the boiling points of group 15 hydrides from nitrogen to antimony. Explain this variation in terms of "
              "the structure and bonding of the group 15 hydrides.") + FIG + c(mk(4))),
    ("(b)", p("The molecular shape of Group 15 hydrides from nitrogen to arsenic is the same. However, the bond angle decreases down the group.")),
    ("(b)(i)", p("Draw a diagram to show the shape of a Group 15 hydride of nitrogen. Indicate the bond angle in your diagram. " + mk(2))),
    ("(b)(ii)", p("Explain why the bond angle decreases down the group for Group 15 hydrides from nitrogen to arsenic by considering the electronegativity of the central atom. " + mk(2))),
    ("(c)", p("The p" + K + sub("a") + " values of two common organic arsenic compounds, dimethylarsinic acid and monomethylarsonic acid are shown in Table 3.1.") + cap("Table 3.1") + FIG),
    ("(c)(i)", p("Draw the structure of monomethylarsonic acid in its predominant form at pH 7. Hence, calculate the percentage of " + F("CH3AsO(OH)2") +
                 " present in a solution at pH 7, to 3 decimal places. " + mk(2)),
     p("5.00 cm" + sup(3) + " portions of 0.10 " + MDM + " NaOH solution are progressively added to 10.0 cm" + sup(3) + " of 0.10 " + MDM +
       " monomethylarsonic acid solution until a total of 25.00 cm" + sup(3) + " of NaOH solution has been added.")),
    ("(c)(ii)", p("Calculate the pH of a 0.10 " + MDM + " solution of monomethylarsonic acid. Ignore the effect of p" + K + sub(2) + " on the pH. " + mk(1))),
    ("(c)(iii)", p("Calculate the pH of the mixture for each 5.00 cm" + sup(3) + " addition of NaOH solution. " + mk(5))),
    ("(c)(iv)", p("Sketch the pH-volume added curve you would expect to obtain on Fig. 3.1 below and label the various key points of the curve using the pH values you have calculated in " +
                  b("(c)(ii)") + " and " + b("(c)(iii)") + ".") + FIG + cap("Fig. 3.1") + c(mk(1))),
    ("(d)", p(b("A") + " can act as an electrophile or as a Brønsted-Lowry acid. Fig. 3.2 and Fig. 3.3 show the reactions of " + b("A") + ".") + FIG + cap("Fig. 3.2") + FIG + cap("Fig. 3.3")),
    ("(d)(i)", p("On Fig. 3.2 and Fig. 3.3, draw curly arrows to show the mechanism for the respective reactions. Show all relevant dipoles in your answer. " + mk(2))),
    ("(d)(ii)", p("Hence state the role of " + b("A") + " for each reaction. " + mk(1))),
])

# ---------------------------------------------------------------- Q4
Q[4] = dict(marks=20, intro=[], parts=[
    ("(a)", p("The ions of transition elements form complexes with ligands.") + p(M + "OCH" + sub(2) + "CH" + sub(2) + "NH" + sub(2) + " is a bidentate ligand.") +
            p("The complex [Cr(OCH" + sub(2) + "CH" + sub(2) + "NH" + sub(2) + ")" + sub(3) + "] exhibits stereoisomerism. Using the 3-dimensional diagram in Fig. 4.1, draw four "
              "stereoisomers of [Cr(OCH" + sub(2) + "CH" + sub(2) + "NH" + sub(2) + ")" + sub(3) + "].") +
            p("Represent the ligand " + M + "OCH" + sub(2) + "CH" + sub(2) + "NH" + sub(2) + " by using " + INLINE_ARC + ".") + FIG + cap("Fig. 4.1") + c(mk(2))),
    ("(b)", p("The complex [Cr(OCH" + sub(2) + "CH" + sub(2) + "NH" + sub(2) + ")" + sub(3) + "] is formed by reacting " + chg("Cr", "3+") + "(aq) with the conjugate base of 2-aminoethanol. "
              "A synthesis of 2-aminoethanol is shown in Fig. 4.2.") + FIG + cap("Fig. 4.2")),
    ("(b)(i)", p("Suggest the mechanism for step 1 of the reaction of oxirane with ammonia in Fig. 4.3. Include all relevant curly arrows, lone pairs of electrons, charges and partial charges.") +
               p("Draw the structure of the organic intermediate.") + FIG + cap("Fig. 4.3") + c(mk(2))),
    ("(b)(ii)", p("A small amount of by-product " + b("E") + ", " + F("C4H11O2N") + ", is produced during the reaction shown in Fig. 4.2. Compound " + b("E") +
                  " is basic. Draw the structure of compound " + b("E") + " and suggest how its formation can be minimised. " + mk(2))),
    ("(c)", p("Copper forms two common series of compounds, one containing copper(II) ions and the other containing copper(I) ions.") +
            p("Copper(II) salts are usually coloured, whereas copper(I) salts are usually white or colourless.") +
            p("The complex ion [Cu(H" + sub(2) + "O)" + sub(6) + "]" + sup("2+") + " is blue, whereas the complex ion [Mn(H" + sub(2) + "O)" + sub(6) + "]" + sup("3+") +
              " is red. Both of these complexes are octahedral.") +
            p("In an octahedral complex, the d subshell of a transition metal ion is split into two energy levels.")),
    ("(c)(i)", p("State and explain why the d orbitals split into two energy levels in an octahedral complex, including which of the d orbitals are in each energy level. " + mk(2))),
    ("(c)(ii)", p("State the full electronic configurations of a copper(II) ion and a copper(I) ion. " + mk(1))),
    ("(c)(iii)", p("Explain why copper(II) salts are usually coloured, whereas copper(I) salts are usually white or colourless. " + mk(3))),
    ("(c)(iv)", p("Suggest why [Cu(H" + sub(2) + "O)" + sub(6) + "]" + sup("2+") + " and [Mn(H" + sub(2) + "O)" + sub(6) + "]" + sup("3+") + " have different colours. " + mk(1))),
    ("(d)", p("Copper(I) oxide and copper(II) oxide can both be used in the ceramic industry for imparting blue, green or red tints to glasses, glazes and enamels.")),
    ("(d)(i)", p("Copper(II) oxide can be produced in a pure form by heating copper(II) nitrate.") +
               ceqn("Cu(NO" + sub(3) + ")" + sub(2) + "(s) → CuO(s) + 2NO" + sub(2) + "(g) + " + frac(1, 2) + "O" + sub(2) + "(g)") +
               p("Table 4.1 lists the " + DEL + i("H") + sub("f") + STD + " values for some compounds.") + cap("Table 4.1") +
               table(tr(th("Compound"), th(DEL + i("H") + sub("f") + STD + " / " + kjmol())),
                     tr(td("Cu" + sub(2) + "O(s)"), td(M + "168.6")), tr(td("CuO(s)"), td(M + "157.3")),
                     tr(td("Cu(NO" + sub(3) + ")" + sub(2) + "(s)"), td(M + "302.9")), tr(td("NO" + sub(2) + "(g)"), td("+33.2"))) +
               p("Calculate the " + DH + " for this reaction, using suitable " + DEL + i("H") + sub("f") + STD + " values from Table 4.1. " + mk(1))),
    ("(d)(ii)", p("Copper(II) oxide can be formed by heating copper metal in oxygen. Depending on the temperature used, copper(II) oxide may decompose to copper(I) oxide as shown.") +
                ceqn("2CuO(s) ⇌ Cu" + sub(2) + "O(s) + " + frac(1, 2) + "O" + sub(2) + "(g)" + EM + EM + DH + " = +146 " + kjmol()) +
                p("Table 4.2 lists the " + i("S") + STD + " values for some compounds.") + cap("Table 4.2") +
                table(tr(th("Compound"), th(i("S") + STD + " / J mol" + SUPM(1) + " K" + SUPM(1))),
                      tr(td("Cu" + sub(2) + "O(s)"), td("92.4")), tr(td("CuO(s)"), td("42.6")), tr(td("O" + sub(2) + "(g)"), td("205.2"))) +
                ul("Calculate the " + DS + " for the reaction using suitable " + i("S") + STD + " values from Table 4.2. " + i("S") + STD + " can be used in the same manner as " +
                   DH + " in a Hess’ law cycle.",
                   "Hence, suggest whether the reaction is more spontaneous at a low or a high temperature. Explain your reasoning.") + c(mk(2))),
    ("(e)", p("Some transition element ions such as manganate(VII) and dichromate(VI) ions are highly oxidising and are often used as reagents for organic reactions as seen below.") +
            p("A hydrocarbon " + b("R") + ", " + F("C9H10") + ", does not exhibit stereoisomerism. When " + b("R") + " is reacted with steam and phosphoric acid at 300 °C and 60 atm, compound " + b("S") +
              ", " + F("C9H12O") + ", is obtained which gives a yellow solid when reacted with alkaline aqueous iodine.") +
            p("When compound " + b("S") + " is heated under reflux with acidified potassium manganate(VII) solution, it gives compound " + b("T") + ", " + F("C7H6O2") +
              ". Additionally, " + b("S") + " can be heated under reflux with acidified potassium dichromate(VI) solution to give compound " + b("U") + ", " + F("C9H10O") + ".") +
            p("Draw the structures of " + b("R") + ", " + b("S") + ", " + b("T") + " and " + b("U") + ". " + mk(4))),
])

# ---------------------------------------------------------------- Q5
Q[5] = dict(marks=20, intro=[], parts=[
    ("(a)", p("Amines are Lewis bases.")),
    ("(a)(i)", p("Explain what is meant by this statement. Illustrate your answer with an equation for a suitable reaction of an amine of your choice. " + mk(2))),
    ("(a)(ii)", p("Describe and explain the relative basicities of methylamine, dimethylamine, and trimethylamine in the gas phase. " + mk(2))),
    ("(b)", p("The " + K + sub("b") + " values of four bases, at 25 °C, are shown in Table 5.1.") + cap("Table 5.1") + FIG),
    ("(b)(i)", p("Write the " + K + sub("b") + " expression for hydroxylamine. " + mk(1))),
    ("(b)(ii)", p("Explain the relative magnitudes of the " + K + sub("b") + " values in Table 5.1. " + mk(4))),
    ("(c)", p("Hydroxamic acid can be produced by reacting hydroxylamine, " + F("NH2OH") + ", with ester.") + FIG +
            p("Using the above information, write a balanced equation for the reaction between methyl benzoate and hydroxylamine. State the type of reaction involved. " + mk(2))),
    ("(d)", p("Hydroxamic acid deprotonates to form hydroxamate anion.") + FIG),
    ("(d)(i)", p("Hydroxamate anion can act as a " + i("bidentate ligand") + " to form stable chelates. Explain the term in italics. " + mk(1)),
     p("The addition of benzohydroxamate anion, " + F("C6H5CONHO") + sup(M) + " to a solution of " + chg("Fe", "3+") + "(aq) produces a deep red solution which is a hexa-coordinated iron(III) complex.")),
    ("(d)(ii)", p("Draw a structure of the hexa-coordinated iron(III) complex. Suggest the type of reaction and write an equation for the reaction occurring. " + mk(3))),
    ("(e)", p("The Lossen rearrangement is the conversion of a hydroxamate ester to an isocyanate. The isocyanate can further react with water to produce an amine.") + FIG +
            p("The mechanism for the Lossen rearrangement is shown in Fig. 5.1.") + FIG + cap("Fig. 5.1") +
            p("Step 1:" + EM + "Hydroxamate ester is converted to its conjugate base by removing a proton using a base, OH" + sup(M) + ".") +
            p("Step 2:" + EM + "Spontaneous rearrangement of the conjugate base releases a carboxylate anion, R’CO" + sub(2) + sup(M) + ", to produce the isocyanate.") +
            p("Step 3:" + EM + "The isocyanate is hydrolysed by water to form an intermediate which undergoes proton transfer to produce a substituted carbamic acid, RNHCOOH.") +
            p("Step 4:" + EM + "The removal of a proton from the substituted carbamic acid, RNHCOOH, using a base, B, will result in the formation of an amine, RNH" + sub(2) + ", and CO" + sub(2) + ".")),
    ("(e)(i)", p("Using the above information, complete the mechanism for steps 1, 2 and 4 in the above reaction on Fig. 5.1. Show all curly arrows and lone pairs. " + mk(3))),
    ("(e)(ii)", p("Isocyanic acid, HN=C=O contains both σ bonds and π bonds.") +
                p("By reference to the hybridisation of the carbon atom and orbital overlap, describe the covalent bonding in isocyanic acid. Assume that both nitrogen and oxygen atoms in "
                  "HN=C=O are sp" + sup(2) + " hybridised. You may use a labelled diagram to illustrate your answer. " + mk(2))),
])

SLOTS = {1: ["intro", "a", "aiv", "b", "c"], 2: ["c", "d", "d2", "dii"], 3: ["a", "c", "civ", "d", "d2"],
         4: ["a2", "a", "b", "bi"], 5: ["b", "c", "d", "e", "ei"]}


def lead_inline(h):
    """A part's FIRST paragraph is left bare so its text continues the line the label sits on
    (render_parts._render_owner(lead_inline=True)); a <p> is a block and would drop below the label."""
    if h.startswith("<p>"):
        j = h.index("</p>")
        return h[3:j] + h[j + 4:]
    return h

NB = "&nbsp;"
def nbsp(h):
    """Bind a value to its unit (and the factors of a x 10^n) so a line never breaks between them."""
    h = re.sub(r"(\d) (?=(?:°C|K\b|g\b|kg\b|kPa\b|bar\b|atm\b|cm<sup>|dm<sup>|mol\b|kJ\b|J\b|nm\b|ppm\b|mg\b))", r"\1" + NB, h)
    h = re.sub(r"\b(mol|kJ|kg) (?=(?:dm|mol|kg)\b)", r"\1" + NB, h)
    h = re.sub(r"</sup> (?=(?:atm|dm|mol)\b)", "</sup>" + NB, h)
    h = re.sub(r"(\d) × (?=10)", r"\1" + NB + "×" + NB, h)
    return h

# ---------------------------------------------------------------- assemble
def strip(h):
    h = re.sub(r'<span class="frac"><span class="fnum">(.*?)</span><span class="fden">(.*?)</span></span>',
               lambda m: "%s/%s" % (re.sub(r"<[^>]+>", "", m.group(1)), re.sub(r"<[^>]+>", "", m.group(2))), h)
    h = h.replace(FIG, " ").replace("<br>", " ")
    h = re.sub(r"</(p|li|tr|div)>", " ", h)
    h = re.sub(r"</(td|th)>", " | ", h)
    h = re.sub(r"<span[^>]*>\s*</span>", " ", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = h.replace("&emsp;", " ").replace("&nbsp;", " ").replace("\u25ba", "→")
    return re.sub(r"\s+", " ", h).strip()

# Names printed in a snipped figure that content_text should still carry (search only).
EXTRA_TEXT = {(1, None): "acrylic acid", (1, "(a)"): "fuel cell palladium platinum propene steam", (1, "(b)"): "NaBH4 LiAlH4 H2 Ni 2-propen-1-ol propanoic acid reducing agents",
              (1, "(c)"): "poly(acrylic acid) PAA", (2, "(c)(iii)"): "diethyl ether hydroperoxide autoxidation initiation propagation radical",
              (2, "(d)(ii)"): "tetrahydrofuran propyl methyl ether", (3, "(c)"): "dimethylarsinic acid monomethylarsonic acid pKa",
              (3, "(d)"): "electrophile Bronsted-Lowry acid", (4, "(a)"): "Cr complex stereoisomers bidentate ligand 2-aminoethanol",
              (4, "(b)"): "oxirane ammonia 2-aminoethanol", (5, "(b)"): "ammonia hydroxylamine ethylamine phenylamine",
              (5, "(c)"): "hydroxamic acid methyl benzoate", (5, "(e)"): "Lossen rearrangement hydroxamate ester isocyanate amine"}

slot_for = lambda label, k: ("intro" if not label else label.replace("(", "").replace(")", "")) + ("" if k == 0 else str(k + 1))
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
    rows.append({"question_number": n, "type": "structured", "section": None, "marks": d["marks"],
                 "content_html": html, "content_text": re.sub(r"\s+", " ", " ".join(x for x in text_bits if x)).strip(),
                 "parts": [{"label": l} for l, _, _ in parts]})
    o = 1
    for label, h in [(None, "".join(d["intro"]))] + [(l, h + t) for l, h, t in parts]:
        if INLINE_ARC in h:                                   # inline ligand arc: first in DOM order of Q4
            plan.append({"question": n, "part": label, "slot": "a2", "ordinal": o, "kind": "inline",
                         "storage_path": "NYJC_H2_P3_Q4_a2_2024.png"})
            o += 1
        for k in range(h.count(FIG)):
            slot = SLOTS[n][o - 1]
            plan.append({"question": n, "part": label, "slot": slot, "ordinal": o, "kind": "block",
                         "storage_path": "%s_%s_%s_Q%d_%s_%d.png" % (SCHOOL, LEVEL, PAPER, n, slot, YEAR)})
            o += 1
    nph = html.count('class="fig"'); nas = sum(1 for a in plan if a["question"] == n and a["kind"] == "block")
    assert nph == nas == len(SLOTS[n]) - (1 if n == 4 else 0), (n, nph, nas)
(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks,", len(plan), "assets")
for a in plan: print("  Q%d %-6s ord %d  %s" % (a["question"], a["slot"], a["ordinal"], a["storage_path"]))
