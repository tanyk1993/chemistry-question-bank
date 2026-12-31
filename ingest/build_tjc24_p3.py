"""Hand transcription of TJC 2024 H2 Prelim Paper 3 (9729/03, 11 Sep 2024, 5 structured Q, 100 marks: 19/19/22/20/20; both
Section B questions loaded) -> questions.json + asset_plan.json. The school sent only the ANSWER copy (docx + Word PDF); the
question text is the black text of those files. The cover's mark grid (18/20/22) does not match the printed totals
(19/19/22); the printed part marks and [Total] lines are used.

Run from the repo root:  python3 -I ingest/build_tjc24_p3.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school TJC --year 2024 --paper 3 --level H2 --skip-assets=false

Conventions as build_tjc24_p2.py. Q1(e)(i) has one INLINE image (indane), matched by filename.

Wording fixed: 1(a) "In Periodic Table" -> "In the Periodic Table"; Table 1.1 unit "οC" (omicron) -> "°C"; 2(b) "table 2.1"
-> "Table 2.1"; 2(c)(ii) "plot of pV = nRT" -> "plot of pV/nRT", "Fig 2.1" -> "Fig. 2.1"; 3(b) "Compounds W is" ->
"Compound W is"; 3(e) full stop after "Fig. 3.1"; 3(e)(iv) "remained unchanged" -> "remain unchanged"; 3(e)(vi) rate
constant given its unit, min^-1; 4(a) "an X-ray imaging" -> "X-ray imaging", "100 cm3 water" -> "100 cm3 of water";
4(b)(ii) "Figure 4.1" / "Fig 4.1" -> "Fig. 4.1"; 4(c)(iii) "Compound P and Q" -> "Compounds P and Q"; 5(a) "The use of
Data Booklet" -> "Use of the Data Booklet"; 5(a)(iii) "A few drops ... is added" -> "are added".
User edit in the app, mirrored here: 1(c) "magnesium to strontium" -> "magnesium to calcium" (the school answer lists Mg and Ca only).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "TJC", "H2", "P3", 2024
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

L = '<i class="el">l</i>'                  # element l
CL = "C" + L
def c_(*x): return c("".join(x))
H2O = "H" + sub(2) + "O"
CO2 = "CO" + sub(2)
CH3OH = "CH" + sub(3) + "OH"
KHCO3 = "KHCO" + sub(3)
K2CO3 = "K" + sub(2) + "CO" + sub(3)
CM3 = "cm" + sup(3)
MDM3 = "mol dm" + sup(M + "3")
KJ = "kJ mol" + sup(M + "1")
DB = i("Data Booklet")
STD = sup('<span class="pl-sym">⦵</span>')
C22 = "C" + sub(2) + sup("2" + M)
FE2 = "Fe" + sup("2+")
FE3 = "Fe" + sup("3+")
PCL3 = "P" + CL + sub(3)
FECL3 = "Fe" + CL + sub(3)
DIAZ = "C" + sub(6) + "H" + sub(5) + "N" + sub(2) + CL
UV = i("uv")
def B(x): return b(x)

Q = {}

# ---------------------------------------------------------------- Q1
Q[1] = dict(marks=19, intro=[], parts=[
    ("(a)", p("In the Periodic Table, Group 14 consists of 5 elements. The elements at the top of the group, carbon to germanium, "
              "have very different properties from those at the bottom, tin and lead. For instance, carbon to germanium tend to "
              "adopt oxidation states of +4, whereas the heavier elements, such as tin and lead, exhibit the +2 oxidation state "
              "due to the inert pair effect.")),
    ("(a)(i)", p("Table 1.1 shows the melting points of the elements of Group 14.") + cap("Table 1.1") +
               table(tr(th("element"), *[th(x) for x in ("C", "Si", "Ge", "Sn", "Pb")]),
                     tr(td("melting point / °C"), *[td(x) for x in ("&gt;3550", "1410", "937", "232", "327")])) +
               p("Carbon, silicon and germanium each forms a solid with the same type of structure. Using structure and bonding "
                 "and the information from the " + DB + ", suggest why the melting points of these elements decrease from carbon "
                 "to germanium. " + mk(2)),
               p("Carbon forms many allotropes such as graphite and diamond. Recent scientific research has found that replacing "
                 "the graphite electrodes with graphene in lithium-ion batteries can extend battery life. Graphene is a " +
                 B("single, one atom thick") + " layer of graphite.")),
    ("(a)(ii)", p("Explain why graphene can conduct electricity along the plane. " + mk(1))),
    ("(a)(iii)", p("State and explain how you would expect the bond strength of carbon-carbon bonds in graphene to differ when "
                   "compared with that in diamond. " + mk(2))),
    ("(b)", p("Carbon forms carbide anion, " + C22 + " in calcium carbide while silicon mostly forms Si" + sup("4+") + " ions. "
              "Calcium carbide is a crystalline solid with a melting point of approximately 2160 °C.")),
    ("(b)(i)", p("Draw the dot-and-cross diagram of " + C22 + ". " + mk(1))),
    ("(b)(ii)", p("When some calcium carbide is added to excess water with a drop of Universal Indicator, ethyne gas, C" + sub(2) +
                  "H" + sub(2) + ", is produced. The solution changes from green to blue after the reaction is complete.") +
                p("Write an equation, with state symbols, for this reaction. " + mk(2))),
    ("(b)(iii)", p("In a particular experimental set-up, a beam of " + sup(12) + C22 + " ions was deflected by an angle of " + M +
                   "2.45°. Assuming an identical set of conditions, calculate the angle of deflection for " + sup(28) + "Si" +
                   sup("4+") + " ions. " + mk(2))),
    ("(c)", p("Using the data from " + DB + ", describe and explain the reducing strength of Group 2 elements from magnesium to "
              "calcium. " + mk(3))),
    ("(d)", p("Aluminium chloride is used as a catalyst for the reaction between methylbenzene and 2-chloropropane to form two "
              "constitutional isomers " + B("L") + " and " + B("M") + " with the formula C" + sub(10) + "H" + sub(14) + ".")),
    ("(d)(i)", p("Suggest the mechanism for this reaction to form the major product, " + B("L") + ". Show all charges and relevant "
                 "lone pairs and show the movement of electron pairs using curly arrows. " + mk(3))),
    ("(d)(ii)", p(B("L") + " and " + B("M") + " are formed in a 60:40 ratio. Suggest why " + B("L") + " is the major product. " +
                  mk(1))),
    ("(e)", ""),
    ("(e)(i)", p("Write an equation for the reaction of " + IMG("Q1_ei", "indane") + " with acidified KMnO" + sub(4) + ". " +
                 mk(1))),
    ("(e)(ii)", p("Name the oxidised product formed in " + B("(e)(i)") + ". " + mk(1))),
])

# ---------------------------------------------------------------- Q2
def dH(n): return "Δ" + i("H") + sub(n)
Q[2] = dict(marks=19, intro=[
    p("Many chemical processes release waste products into the atmosphere. Scientists are developing new catalysts to convert "
      "these emissions into useful products, such as methanol which can be used as a fuel."),
    p("An equation for the synthesis of methanol is given below."),
    c_(CO2 + "(g) + 3H" + sub(2) + "(g) ⇌ " + CH3OH + "(g) + " + H2O + "(g)&emsp;Δ" + i("H") + " = " + M + "49 " + KJ),
], parts=[
    ("(a)", ""),
    ("(a)(i)", p("State and explain the effect on the position of equilibrium when the temperature is increased. " + mk(2))),
    ("(a)(ii)", p("State and explain the effect on the position of equilibrium when the pressure is increased. " + mk(1))),
    ("(a)(iii)", p("Write an expression for " + i("K") + sub("p") + " of the reaction. " + mk(1)),
                 p("1.0 mol of carbon dioxide and 3.0 mol of hydrogen were sealed in a container. After the mixture had reached "
                   "equilibrium, at a pressure of 500 kPa, the amount of methanol produced was 0.86 mol.")),
    ("(a)(iv)", p("Determine the mole fraction of methanol when the system reached equilibrium. " + mk(2))),
    ("(a)(v)", p("Hence, calculate the " + i("K") + sub("p") + " value, stating its units. " + mk(2))),
    ("(a)(vi)", p("Suggest one possible environmental advantage of this reaction. Explain your answer. " + mk(1))),
    ("(b)", p("The standard enthalpy change of formation of some species are given in Table 2.1.") + cap("Table 2.1") +
            table(tr(th("compound"), th("Δ" + i("H") + sub("f") + STD + " / " + KJ)),
                  tr(td(CO2 + "(g)"), td(M + "394")), tr(td(H2O + "(g)"), td(M + "242")))),
    ("(b)(i)", p("Define " + i("standard enthalpy change of formation") + ". " + mk(1))),
    ("(b)(ii)", p("Write an equation to represent the standard enthalpy change of formation of " + CH3OH + "(g). " + mk(1))),
    ("(b)(iii)", p("Use the enthalpy change of reaction for the synthesis of methanol and data provided in Table 2.1 to calculate "
                   "the standard enthalpy change of formation of " + CH3OH + "(g). " + mk(1))),
    ("(c)", ""),
    ("(c)(i)", p("State two assumptions of ideal gas behaviour. " + mk(1))),
    ("(c)(ii)", p("Fig. 2.1 shows the graphical plot of " + i("pV") + "/" + i("nRT") + " for " + CO2 + "(g) at 500 K as a function "
                  "of pressure. On the same axes provided in Fig. 2.1, sketch the graph for " + H2O + "(g) at 500 K. " + mk(1)) +
                F("Q2_cii") + cap("Fig. 2.1")),
    ("(d)", p("Carbon dioxide can be formed by thermal decomposition of carbonates and hydrogen carbonates. The thermal "
              "decomposition of potassium hydrocarbonate, " + KHCO3 + ", proceeds according to reaction 1.") +
            p("Reaction 1: 2" + KHCO3 + "(s) → " + K2CO3 + "(s) + " + CO2 + "(g) + " + H2O + "(l)&emsp;" + dH(1)) +
            p("The enthalpy change of this reaction cannot be measured directly. It is calculated from the enthalpy changes of "
              "other reactions, as shown in reactions 2 and 3.") +
            p("Reaction 2: " + K2CO3 + "(s) + 2HC" + L + "(aq) → 2KC" + L + "(aq) + " + CO2 + "(g) + " + H2O + "(l)&emsp;" +
              dH(2) + " = " + M + "34.0 " + KJ) +
            p("Reaction 3: " + KHCO3 + "(s) + HC" + L + "(aq) → KC" + L + "(aq) + " + CO2 + "(g) + " + H2O + "(l)&emsp;" +
              dH(3) + " = +32.8 " + KJ)),
    ("(d)(i)", p("Suggest why it is not possible to measure " + dH(1) + " for the decomposition reaction directly. " + mk(1))),
    ("(d)(ii)", p("Construct a suitable energy cycle to determine the enthalpy change of reaction 1. " + mk(2))),
    ("(d)(iii)", p("State and explain the sign of entropy change of reaction 2. " + mk(1))),
    ("(d)(iv)", p("Hence, state and explain whether reaction 2 is spontaneous at all temperatures. " + mk(1))),
])

# ---------------------------------------------------------------- Q3
SUPER = "[superoxide]"
Q[3] = dict(marks=22, intro=[], parts=[
    ("(a)", p("Singapore is one of 197 countries that signed the Montreal Protocol, a treaty to reduce the production and "
              "consumption of chlorofluorocarbons (CFCs).") +
            p("Outline the environmental consequence of releasing chlorofluorocarbons into the atmosphere. " + mk(1))),
    ("(b)", p("Pentane has many applications, including acting as a replacement for CFCs.") +
            p("When pentane is reacted with chlorine in the presence of " + UV + " light, three mono-chlorinated compounds, " +
              B("W") + ", " + B("X") + " and " + B("Y") + " are formed.") + F("Q3_b") +
            p("Compound " + B("W") + " is not chiral while compound " + B("Y") + " is produced as a racemic mixture.")),
    ("(b)(i)", p("Compound " + B("W") + " only forms pent-1-ene in an elimination reaction.") +
               p("Deduce the structure of " + B("W") + " and state the reagent and condition for the elimination reaction. " +
                 mk(2))),
    ("(b)(ii)", p("Draw three-dimensional structures for the enantiomers of compound " + B("Y") + " and suggest why a racemic "
                  "mixture is formed. " + mk(2))),
    ("(b)(iii)", p("Suggest how the pair of enantiomers differ in their physical properties. " + mk(1))),
    ("(c)", p("Pent-1-ene also reacts with chlorine in the presence of " + UV + " light. Two of the products are "
              "3-chloropent-1-ene and 4-chloropent-1-ene.") + F("Q3_c")),
    ("(c)(i)", p("Draw the structures of the organic radical intermediates leading to the formation of 3-chloropent-1-ene and "
                 "4-chloropent-1-ene. " + mk(1))),
    ("(c)(ii)", p("Hence, suggest why 3-chloropent-1-ene is formed in larger quantity. " + mk(1))),
    ("(c)(iii)", p("1-chloropent-1-ene is an isomer of 3-chloropent-1-ene.") +
                 p("Suggest an identification test to distinguish 1-chloropent-1-ene from 3-chloropent-1-ene. State the positive "
                   "observation for this test. " + mk(2))),
    ("(d)", p("In biological systems, oxygen accepts an electron to form superoxide. An enzyme regulates the level of superoxide "
              "by catalysing its decomposition to hydrogen peroxide and oxygen.") +
            p("Explain how the rate of this enzyme-catalysed reaction varies with " + SUPER + ". " + mk(2))),
    ("(e)", p("Benzenediazonium chloride, " + DIAZ + ", decomposes in water as shown in the following equation.") +
            c_(DIAZ + "(aq) + " + H2O + "(l) → C" + sub(6) + "H" + sub(5) + "OH(aq) + N" + sub(2) + "(g) + HC" + L + "(aq)") +
            p("A solution of 0.0750 " + MDM3 + " of " + DIAZ + "(aq) decomposes at a constant temperature of 50 °C.") +
            p("The volume of nitrogen gas, N" + sub(2) + "(g), collected is recorded every 5 minutes for 45 minutes as shown in "
              "the graph in Fig. 3.1.") + F("Q3_e") + cap("Fig. 3.1")),
    ("(e)(i)", p("Determine the order of reaction with respect to [" + DIAZ + "]. " + mk(2))),
    ("(e)(ii)", p("Hence, calculate the concentration of " + DIAZ + "(aq) at 32 min. " + mk(1))),
    ("(e)(iii)", p("Calculate the rate constant for the reaction and include its units. " + mk(1))),
    ("(e)(iv)", p("On Fig. 3.1, draw the graph produced if the same volume of half the concentration of " + DIAZ + "(aq) "
                  "decomposes at a constant temperature of 50 °C. All other conditions remain unchanged. " + mk(1))),
    ("(e)(v)", p("The reaction was repeated at 20 °C.") +
               p("Sketch the Boltzmann distribution and explain how a decrease in temperature affects the rate. " + mk(3))),
    ("(e)(vi)", p("The effect of temperature on the rate of the reaction is given by the Arrhenius equation:") +
                c_("k = A" + i("e") + sup(M + "E" + sub("a") + "/RT")) +
                p("where k = rate constant, E" + sub("a") + " = activation energy, R = molar gas constant, T = temperature in "
                  "Kelvin and A = Arrhenius constant") +
                p("The value of the rate constant at 20 °C is 2.58 × 10" + sup(M + "3") + " min" + sup(M + "1") + ". Using your "
                  "answer to " + B("(iii)") + ", calculate the activation energy of this reaction. " + mk(2)) +
                p("If you were unable to obtain an answer in " + B("(e)(iii)") + ", use the value of 0.06.")),
])

# ---------------------------------------------------------------- Q4
BASO4 = "BaSO" + sub(4)
X, Y, Z, P_, Qq, V, A, Bb, C = (B(k) for k in "XYZPQVABC")
def F_(c_no, h, o): return "C" + sub(c_no) + "H" + sub(h) + "O" + (sub(o) if o > 1 else "")
Q[4] = dict(marks=20, intro=[], parts=[
    ("(a)", p("Barium meals are given to patients prior to receiving X-ray imaging. The main component in barium meals is barium "
              "sulfate.") +
            p("At 30 °C, 0.285 mg of barium sulfate is found to dissolve in 100 " + CM3 + " of water to form a saturated solution.")),
    ("(a)(i)", p("Calculate the solubility product, " + i("K") + sub("sp") + ", of barium sulfate at 30 °C. " + mk(2))),
    ("(a)(ii)", p("A small amount of sodium sulfate is added to the saturated solution in " + B("(a)") + ".") +
                p("Explain how the solubility of barium sulfate would change. " + mk(1))),
    ("(b)", p("Imines are a group of organic molecules which are common intermediates in many biological reactions, where they "
              "are often referred to as Schiff bases.") +
            p("Imines can be synthesised from the reaction between carbonyl compounds and primary amines, in the presence of acid "
              "catalyst.") + F("Q4_b") +
            c_("where R" + sub(1) + ", R" + sub(2) + " and R" + sub(3) + " are H, alkyl or aryl groups") +
            p("The mechanism for the formation of imines follows a 3-step reaction.") +
            table(tr(td("Step 1"), td("Nucleophilic addition between the carbonyl compound and primary amine occurs, producing a "
                                      "dipolar intermediate.")),
                  tr(td("Step 2"), td("The dipolar intermediate undergoes proton transfer, forming a neutral molecule, followed by "
                                      "protonation of an oxygen atom")),
                  tr(td("Step 3"), td("Expulsion of water (a good leaving group) and forming of C=N bond, followed by regeneration "
                                      "of the acid catalyst to form the imine.")))),
    ("(b)(i)", p("Using appropriate curly arrows, illustrate the 3-step mechanism for the formation of the imine when butanone "
                 "reacts with ethylamine.") +
               p("Show clearly the charges and lone pair of electrons as well as structure of intermediate formed. " + mk(3))),
    ("(b)(ii)", p("The mechanism above is highly sensitive to pH of the reaction medium. Fig. 4.1 below shows the rate of "
                  "formation of imine at various pH.") + F("Q4_bii") + cap("Fig. 4.1") +
                p("With reference to the mechanism and information above, suggest explanations why the rate of reaction is very "
                  "slow at very low pH and at very high pH. " + mk(2))),
    ("(c)", p("Under certain conditions, an imine undergoes tautomerisation to form an enamine.") + F("Q4_c") +
            p("Imine and enamine are known as tautomers of each other.") +
            p("In the presence of an acid catalyst, dicarbonyl compound " + X + " reacts with hydrazine, N" + sub(2) + "H" + sub(4) +
              ", in a similar reaction as " + B("(b)") + " to form intermediate " + Y + ", which tautomerises to form " + Z + ".") +
            p(Y + " and " + Z + " are tautomers of each other.") + F("Q4_c2")),
    ("(c)(i)", p("Draw the structure of intermediate " + Y + ". " + mk(1))),
    ("(c)(ii)", p("Hence, deduce the structure of dicarbonyl compound " + X + ". " + mk(1))),
    ("(c)(iii)", p("Compounds " + P_ + " and " + Qq + " are isomers of " + X + ".") + F("Q4_ciii") +
                 p("Suggest a simple chemical test which could be used to give a positive observation for " + P_ + ". " + mk(1)),
                 p("The 5-membered ring structure of " + Z + " behaves like a benzene ring.")),
    ("(c)(iv)", p("With reference to the structure of " + Z + ", suggest why " + Z + " is more likely to exist than its tautomer. " +
                  mk(1))),
    ("(c)(v)", p(Z + " reacts with hot alkaline potassium manganate(VII) to form a single ionic product " + V + ", C" + sub(5) +
                 "H" + sub(2) + "N" + sub(2) + "O" + sub(4) + "Na" + sub(2) + ".") +
               p("Draw the structure of product " + V + ". " + mk(1))),
    ("(d)", p(A + ", " + F_(5, 8, 1) + ", and " + Bb + ", " + F_(5, 6, 4) + ", are cyclic compounds. Both give " + C + ", " +
              F_(5, 6, 5) + ", upon heating with acidified potassium manganate(VII).") +
            p(A + " and " + Bb + " each exists as a pair of enantiomers but not " + C + ". 1 mole of " + A + " and " + Bb +
              " each produces 0.5 mole of H" + sub(2) + " gas while 1 mole of " + C + " produces 1 mole of H" + sub(2) +
              " gas when excess sodium metal is added.") +
            p(A + " decolourises aqueous bromine in the dark. " + Bb + " reacts with sodium carbonate to form C" + sub(5) + "H" +
              sub(5) + "O" + sub(4) + "Na and reacts with hot aqueous NaOH to form C" + sub(5) + "H" + sub(6) + "O" + sub(5) +
              "Na" + sub(2) + ". Only " + C + " gives orange solid with Brady’s reagent.") +
            p("Deduce the structures of " + A + ", " + Bb + " and " + C + " and explain your reasoning. " + mk(7))),
])

# ---------------------------------------------------------------- Q5
Xc, Yc, Zc = B("X"), B("Y"), B("Z")
ETOH = "CH" + sub(3) + "CH" + sub(2) + "OH"
FEHALF = FE3 + "(aq)/" + FE2 + "(aq)"
Q[5] = dict(marks=20, intro=[], parts=[
    ("(a)", p("Use of the " + DB + " is relevant to this question.") +
            p("When iron is heated with chlorine, " + FECL3 + " is produced. However, when heated with iodine, FeI" + sub(2) +
              " is produced instead.")),
    ("(a)(i)", p("Explain why when iron is heated with iodine, FeI" + sub(2) + " is produced but not FeI" + sub(3) + ". " + mk(2))),
    ("(a)(ii)", p("Draw a fully labelled diagram to show how the standard electrode potential of the " + FEHALF + " system could "
                  "be measured. Show the direction of electron flow in the circuit. " + mk(3))),
    ("(a)(iii)", p("A few drops of acidified potassium manganate(VII) are added to the " + FEHALF + " half-cell. Predict and "
                   "explain how the cell potential would change. " + mk(2)),
                 p(FECL3 + " is a dark brown solid which dissolves in water to give an acidic solution. This solution is often used, "
                   "in the electronics industry, to dissolve the copper used in printed circuit boards.")),
    ("(a)(iv)", p("Explain, with the aid of a chemical equation, why aqueous " + FECL3 + " is acidic. " + mk(2))),
    ("(b)", p("Chloroethane can be made by reacting " + PCL3 + " with ethanol, via nucleophilic substitution mechanism.") +
            c_(PCL3 + " + " + ETOH + " → CH" + sub(3) + "CH" + sub(2) + CL + " + HOP" + CL + sub(2))),
    ("(b)(i)", p("The mechanism is thought to involve these steps:") +
               ul("The first step involves a nucleophilic attack on P by the oxygen atom of ethanol with simultaneous P–" + CL +
                  " bond cleavage to form a positively charged intermediate.",
                  "The second step involves a nucleophilic attack on a carbon atom by the " + CL + sup(M) + " ion with "
                  "simultaneous C–O bond cleavage to form the products.") +
               p("Use the information given above to suggest a mechanism to show how chloroethane is formed. Show relevant lone "
                 "pairs and dipoles and use curly arrows to indicate the movement of electron pairs. " + mk(3))),
    ("(b)(ii)", p("Explain why chlorobenzene cannot be made in the same way using phenol and " + PCL3 + ". " + mk(1))),
    ("(c)", p("Compound " + Xc + ", C" + sub(9) + "H" + sub(11) + "NO" + sub(2) + ", rotates plane polarised light and reacts "
              "with the following reagents:") +
            ul("aqueous bromine to give compound " + Yc + ", C" + sub(9) + "H" + sub(9) + "NO" + sub(2) + "Br" + sub(2),
               "sodium carbonate to give a salt",
               "P" + CL + sub(5) + " to give a 5-membered cyclic compound " + Zc) +
            p("Compound " + Xc + " does not react with neutral " + FECL3 + ".") +
            p("Deduce the structural formulae of compounds " + Xc + ", " + Yc + " and " + Zc + ". " + mk(7))),
])
for n in Q:
    Q[n]["parts"] = [x for x in Q[n]["parts"] if x[1]]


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


# Names printed INSIDE a snipped figure that content_text should still carry (search only).
EXTRA_TEXT = {
    (2, "(c)(ii)"): "pV/nRT 1.0 p / atm",
    (3, "(b)"): "pentane -> W + X + Y",
    (3, "(c)"): "3-chloropent-1-ene 4-chloropent-1-ene",
    (3, "(e)"): "Volume of N2 / cm3 Time / min",
    (4, "(b)"): "R3NH2 H+ imine H2O",
    (4, "(b)(ii)"): "Rate pH",
    (4, "(c)"): "imine enamine X H2NNH2 H+ Y Z",
    (4, "(c)(iii)"): "P Q",
}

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
            full, kind = m.group(2)[len("TJC_H2_P3_"):-len("_2024.png")], "inline"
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
