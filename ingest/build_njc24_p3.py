"""Hand transcription of NJC 2024 H2 Prelim Paper 3 (9729/03, Nanyang JC, 17 Sep 2024; Section A Q1-Q3 = 60 marks, Section B
answer ONE of Q4/Q5 = 20 marks, 80 as sat; 100 as ingested because both Section B questions are loaded, as MI 2024 P3)
-> questions.json + asset_plan.json. Typed from the school's "NJC_2024_H2_Chemistry_Prelim_P3_Ans" Word file and its Word PDF: the
question paper with the school's answers typed into boxes (blue = answers, red = marks). Only the black question text is typed.
Same output contract as build_njc24_p2.py / build_mi24_p3.py (what gen_parts_migration.py reads).
Run from the repo root:  python3 -I ingest/build_njc24_p3.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school NJC --year 2024 --paper 3 --level H2 --skip-assets=false

Conventions as build_njc24_p2.py (claude/style-guide.md): intro blocks, then one div.qpart per part; [n] is a span.mk at the end of
the instruction sentence (3(a)(iv) and 5(c)(v): after the instruction, before the table, as the mark is printed under the table);
every figure is a block <div class="fig"> placeholder, captions typed as centred bold p.c; Tables 2.1, 3.1, 3.2, 3.3, the 2(e)
composition table and the 5(c)(v) boiling-point table are typed; Table 4.1 holds structures, so it is a snip (caption typed);
unlabelled text printed between two parts is a tail of the part before it (1(b)(iii) Latimer paragraph, 2(e)(i) composition,
4(a)(ii) "Small portions ..."); slot = part label without brackets.

School slips corrected (standing "fix grammar/spelling" ruling; veto-able):
  part labels: 5(c) printed (i), (ii), (iii), (iv), (iv) -> (c)(v) for the last; 5(c)(iv) "Using your answer from (a)(i) - (iii)"
    -> "your answers from (c)(i) to (c)(iii)" (Q5's titration is part (c));
  1(a)(ii) "the reagent and condition for Reaction I and II" -> "the reagents and conditions for Reactions I and II";
  1(b) "for converting VO3- to V3+, is not" (stray comma) -> "to V3+ is not"; 2(b)(i) "for step I and II" -> "for steps I and II";
  2(c) "potential Bronsted-Lowry base" -> "bases"; 2(d)(i) "Gibb's free energy" -> "Gibbs"; 2(d)(ii) "hydrolysis of Ethyl
    ethanoate" -> "ethyl"; 2(e)(i) "when reaction is" -> "when the reaction is"; 2(e)(iv) "Suggest how would the addition of
    sulfuric acid affect" -> "how the addition of sulfuric acid would affect";
  3(a) "one such set up" -> "set-up"; 3(a)(ii) "5A" -> "5 A"; 3(a)(iv) "With the use of Data Booklet" -> "the Data Booklet";
  3(d) "the measurement are recorded" -> "measurements"; "300K" -> "300 K"; 3(d)(iv) "explain how would the value of k change" ->
    "how the value of k would change"; "at the same condition" -> "conditions";
  4(a)(iv) "on suitable axis" -> "axes"; "the pH value of the reaction mixture is at 12.5" -> "is 12.5";
  4(c) "2,4-dinitrophenyhydrazine" -> "dinitrophenylhydrazine"; 5(b) "When Y is warm with alkaline iodine, yellow precipitate is
    observed" -> "warmed ..., a yellow precipitate"; 5(a) "to give acidic solution" -> "an acidic solution";
  5(c) "0.10 moldm-3" -> "0.10 mol dm-3"; 5(c)(iv) "HCl. solution. Showing clearly" -> "HCl solution, showing clearly";
  5(c)(v) "account for the difference in the boiling point" -> "boiling points".
5(c)(iv) "0.100 mol dm-3 HCl" -> "0.10", as in the 5(c) stem (user 2026-12-04: standardise to the answer; the school's
  answer curve has equivalence at 20 cm3 for 10 cm3 of 0.20 mol dm-3 amine, i.e. 0.10).
Left as printed: 3(d) "[N2O5]/ moldm-3" header typed as "[N2O5] / mol dm-3".
Snips: crop_njc24_p3_questions.py (14 PNGs, Claude's).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "NJC", "H2", "P3", 2024
FIG = '<div class="fig">figure</div>'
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
def table(*rows): return '<table class="qt">%s</table>' % "".join(rows)

L = '<i class="el">l</i>'                  # element l
CL = "C" + L
STD = sup('<span class="pl-sym">⦵</span>')
EM = "&emsp;"
CEL = "°C"
DB = i("Data Booklet")
MOL1 = "mol" + sup(M + "1")
MDM = "mol dm" + sup(M + "3")
DG, DH, DS = "Δ" + i("G"), "Δ" + i("H"), "Δ" + i("S")
K = i("K")
VO3 = "VO" + sub("3") + sup(M)
V3 = "V" + sup("3+")
VO2p = "VO" + sup("2+")
N2O5 = "N" + sub(2) + "O" + sub(5)
PCL5 = "P" + CL + sub(5)
ARR = "→"

Q = {}   # qn -> dict(marks, intro=[blocks], parts=[(label, html[, tail])])
# ---------------------------------------------------------------- Q1  (20)
Q[1] = dict(marks=20, intro=[], parts=[
    ("(a)", p("Chlorinated phenols have seen growing applications as fungicides, herbicides, insecticides, and as starting materials "
              "in the production of various pesticides since the 1930s.") +
            p("It can be readily produced from compound " + b("A") + " using chlorine in water.") + FIG),
    ("(a)(i)", p("Write a balanced equation for the reaction between compound " + b("A") + " and excess aqueous chlorine. " + mk(1))),
    ("(a)(ii)", p("Compound " + b("A") + " undergoes a series of reactions shown in the reaction scheme below.") + FIG +
                p("State the reagents and conditions for Reactions " + b("I") + " and " + b("II") + ", and hence draw the structures of " +
                  b("B") + " and " + b("E") + ". " + mk(4))),
    ("(a)(iii)", p("Write a balanced equation for reaction " + b("III") + ". " + mk(1))),
    ("(b)", p("Vanadium is a transition element that exhibits variable oxidation states.")),
    ("(b)(i)", p("Explain why vanadium can form stable ions with varying oxidation states. " + mk(1))),
    ("(b)(ii)", p("Write the full electronic configuration for " + V3 + ". " + mk(1))),
    ("(b)(iii)", p("Draw a fully labelled diagram of the experimental set-up used to measure the standard electrode potential of the " +
                   VO2p + "(aq)/" + V3 + "(aq) half-cell. " + mk(3)),
     p("A Latimer diagram below summarises the standard electrode potential data of vanadium complexes in acidic medium.") + FIG +
     p("The standard electrode potential " + i("x") + " for converting " + VO3 + " to " + V3 + " is " + b("not") + " the sum of "
       "+1.00 V and +0.34 V. Instead, it can be calculated from " + DG + STD + ".")),
    ("(b)(iv)", p("Write the half-equation for the conversion of " + VO3 + " to " + V3 + ". " + mk(1))),
    ("(b)(v)", p("Calculate the standard electrode potential " + i("x") + ", given that " + DG + STD + " for the conversion of " + VO3 +
                 " to " + V3 + " is " + M + "129 kJ " + MOL1 + ". " + mk(1))),
    ("(c)", p("A vanadium redox battery is employed to store electrical energy produced at a wind farm in Tasmania.") +
            p("The diagram below illustrates the configuration of a cell in a vanadium redox battery. The reactants are dissolved in an "
              "acidic solution, stored in large tanks, and circulated through the cell. A polymer membrane facilitates the movement of "
              "specific ions.") +
            p("When discharging, the battery supplies electricity to the power grid on demand through a control switch. During "
              "charging, the battery uses electricity from the wind turbines to reverse the chemical reaction.") + FIG),
    ("(c)(i)", p("State the polarity of electrode " + b("A") + " when the cell is " + b("discharging") + ". Explain your answer. " + mk(2))),
    ("(c)(ii)", p("Write an equation for the reaction that occurs when the cell is being " + b("charged") + ". " + mk(1))),
    ("(d)", p("The exhaust from heavy-duty diesel engines emits considerable particulate matter (PM) and pollutant gases like nitrogen "
              "oxides. A Continuous Regenerating Trap (CRT) is a device intended for use in the exhaust systems of diesel-powered "
              "buses and trucks to eliminate PM and pollutant gases.")),
    ("(d)(i)", p("Explain, with the aid of an equation, why oxides of nitrogen are present in the engine exhaust. " + mk(1))),
    ("(d)(ii)", p("State one harmful effect of nitrogen oxides. " + mk(1))),
    ("(d)(iii)", p("Identify one other pollutant gas present in engine exhaust. Provide a chemical equation to illustrate its removal "
                   "in the catalytic chamber of a CRT. " + mk(2))),
])

# ---------------------------------------------------------------- Q2  (20)
Q[2] = dict(marks=20, intro=[], parts=[
    ("(a)", p("4-nitrobenzoyl chloride can be synthesized from benzene in four steps as shown in Fig 2.1.") + FIG + cap("Fig 2.1")),
    ("(a)(i)", p("Suggest the structures for compounds " + b("P") + ", " + b("Q") + " and " + b("R") + ". " + mk(3))),
    ("(a)(ii)", p("Suggest reagents and conditions for each of the steps 1, 2, 3 and 4. " + mk(2))),
    ("(b)", p("Procainamide is used for treating heart ventricular issues. Procainamide can be synthesized from 4-nitrobenzoyl "
              "chloride in 2 steps as shown in Fig 2.2.") + FIG + cap("Fig 2.2")),
    ("(b)(i)", p("State the reagents and conditions needed for steps I and II. " + mk(2))),
    ("(b)(ii)", p("An alternative synthesis pathway for procainamide is shown in Fig 2.3.") + FIG + cap("Fig 2.3") +
                p("Suggest why the yield of procainamide obtained from Fig 2.3 would be lower compared to that from Fig 2.2. " + mk(1))),
    ("(c)", p("Nitrogen atoms in organic compounds are potential Brønsted-Lowry bases.") +
            p("The 3 nitrogen atoms on procainamide have different basicity.") + FIG +
            p("Rank the three nitrogen atoms in order of increasing basicity. Explain your answer. " + mk(3))),
    ("(d)", p("Ethyl ethanoate can undergo the following hydrolysis.") + FIG),
    ("(d)(i)", p("The standard entropy change in a chemical reaction can be defined as shown in Equation 2.1.") +
               p("Equation 2.1 :" + EM + DS + STD + sub("reaction") + " = Σ " + i("S") + STD + "(products) " + M + " Σ " + i("S") + STD +
                 "(reactants)") +
               cap("Table 2.1") +
               table(tr(th("Species"), th("Standard enthalpy change of formation / kJ " + MOL1),
                        th("Standard Molar Entropy (" + i("S") + STD + ") / J K" + sup(M + "1") + " " + MOL1)),
                     tr(td("CH" + sub(3) + "COOCH" + sub(2) + "CH" + sub(3)), td(M + "479"), td("258")),
                     tr(td("CH" + sub(3) + "COOH"), td(M + "484"), td("160")),
                     tr(td("CH" + sub(3) + "CH" + sub(2) + "OH"), td(M + "287"), td("161")),
                     tr(td("H" + sub(2) + "O"), td(M + "286"), td("70"))) +
               p("Use the data in Table 2.1 and Equation 2.1, calculate the standard Gibbs free energy change for the hydrolysis of "
                 "ethyl ethanoate. " + mk(2))),
    ("(d)(ii)", p("With reference to the " + DB + ", calculate the enthalpy change of reaction for the hydrolysis of ethyl ethanoate. "
                  "Explain why this value is different from the answer in " + b("(i)") + ". " + mk(2))),
    ("(e)", p("Gibbs free energy under non-standard conditions (" + DG + ") is related to the standard Gibbs free energy (" + DG + STD +
              "), gas constant (" + i("R") + "), temperature (" + i("T") + ") and the reaction quotient (" + i("Q") + ").") +
            c(DG + " = " + DG + STD + " + " + i("RT") + " ln " + i("Q")) +
            p("Reaction quotient is the relative amounts of products and reactants present during a reaction at a particular instance "
              "and has the same expression as the equilibrium constant, " + K + ".")),
    ("(e)(i)", p("Prove that " + DG + STD + " = " + M + i("RT") + " ln " + K + ", when the reaction is at equilibrium. " + mk(1)),
     p("An aqueous solution at 30 " + CEL + " is known to have the following composition.") + FIG +
     table(tr(th("compound"), th("concentration / " + MDM)),
           tr(td("ethanol"), td("2.20")), tr(td("ethanoic acid"), td("3.10")),
           tr(td("ethyl ethanoate"), td("0.82")), tr(td("water"), td("55.3")))),
    ("(e)(ii)", p("Write an expression for the reaction quotient, " + i("Q") + ", for the reaction above and use the data to calculate " +
                  DG + " at this particular instance. " + mk(2))),
    ("(e)(iii)", p("Hence, suggest what the " + DG + " value in " + b("(e)(ii)") + " indicates about the direction of the reaction. " +
                   mk(1))),
    ("(e)(iv)", p("Sulfuric acid is added as catalyst for the reaction. Suggest how the addition of sulfuric acid would affect the "
                  "equilibrium constant for the hydrolysis of ethyl ethanoate. " + mk(1))),
])

# ---------------------------------------------------------------- Q3  (20)
AG = "Ag"
Q[3] = dict(marks=20, intro=[], parts=[
    ("(a)", p("Electroplating copper spoon with a layer of silver can improve the corrosion resistance of the spoon, ensuring a "
              "non-reactive surface when in contact with food and gain anti-microbial properties. Fig 3.1 shows one such set-up for "
              "the electroplating of copper spoon with a layer of silver.") + FIG + cap("Fig 3.1")),
    ("(a)(i)", p("Write the half equations for the reaction that happens at each electrode. " + mk(1))),
    ("(a)(ii)", p("A current of 5 A was passed through the system to electroplate the copper spoon with a total surface area of "
                  "100 cm" + sup(2) + ".") +
                p("Given the density of silver is 10.5 g cm" + sup(M + "3") + ", calculate the amount of time needed to coat the copper "
                  "spoon with 0.01 mm thickness of silver. " + mk(2))),
    ("(a)(iii)", p("A way to speed up the electroplating process is by increasing the current supplied. Suggest the disadvantage of "
                   "increasing the current supplied. " + mk(1))),
    ("(a)(iv)", p("Under suitable conditions, silver can be oxidised to silver(I) oxide, Ag" + sub(2) + "O. With the use of the " + DB +
                  " and information in Table 3.1, construct an energy cycle to calculate the lattice energy of silver(I) oxide. " +
                  mk(4)) +
                cap("Table 3.1") +
                table(tr(td(""), th("Δ" + i("H") + " / kJ " + MOL1)),
                      tr(td("Standard enthalpy change of atomisation of Ag(s)"), td("+285")),
                      tr(td("Standard enthalpy change of formation of Ag" + sub(2) + "O(s)"), td(M + "31")),
                      tr(td("First Electron Affinity of O(g)"), td(M + "141")),
                      tr(td("Second Electron Affinity of O(g)"), td("+744")))),
    ("(b)", p("The values of solubility product for some silver compounds are shown in Table 3.2.") +
            cap("Table 3.2") +
            table(tr(th("compound"), th("colour of precipitate"), th("solubility product")),
                  tr(td("Ag" + CL), td("white"), td("1.8 × 10" + sup(M + "10"))),
                  tr(td("AgBr"), td("cream"), td("5.2 × 10" + sup(M + "13"))),
                  tr(td("AgI"), td("yellow"), td("8.3 × 10" + sup(M + "17"))),
                  tr(td("Ag" + sub(2) + "CrO" + sub(4)), td("red"), td("1.1 × 10" + sup(M + "12"))))),
    ("(b)(i)", p("Describe what would be observed when aqueous AgNO" + sub(3) + " is added drop-wise into a solution containing "
                 "1 × 10" + sup(M + "4") + " " + MDM + " of " + CL + sup(M) + " and 1 × 10" + sup(M + "4") + " " + MDM + " of CrO" +
                 sub(4) + sup("2" + M) + ". Explain your answer. " + mk(2))),
    ("(b)(ii)", p("Ag" + CL + " is soluble in excess of NH" + sub(3) + "(aq) but AgI is insoluble in excess of NH" + sub(3) + "(aq). "
                  "Explain the observation. " + mk(2))),
    ("(c)", p("Write an equation to represent the thermal decomposition of hydrogen halide, HX. Hence, explain the thermal stability "
              "of hydrogen halide down Group 17. " + mk(2))),
    ("(d)", p("A sample of pure " + N2O5 + "(g) is placed in an evacuated container and allowed to decompose at a constant temperature "
              "of 300 K.") +
            c("2" + N2O5 + "(g) " + ARR + " 4NO" + sub(2) + "(g) + O" + sub(2) + "(g)") +
            p("The concentration of " + N2O5 + " in the container is measured over a period of time, and the measurements are recorded "
              "in Table 3.3. The rate equation for the reaction is found to be rate = " + i("k") + "[" + N2O5 + "].") +
            cap("Table 3.3") +
            table(tr(th("Time (min)"), th("[" + N2O5 + "] / " + MDM)),
                  *[tr(td(t), td(v)) for t, v in [("0", "0.480"), ("10", "0.381"), ("20", "0.302"), ("30", "0.240"),
                                                  ("40", "0.190"), ("50", "0.150")]])),
    ("(d)(i)", p("With the use of the data in Table 3.3, show that the order of reaction with respect to " + N2O5 + " is one. " + mk(1))),
    ("(d)(ii)", p("Determine the value of the rate constant, " + i("k") + ", for the reaction. Include units in your answer. " + mk(1))),
    ("(d)(iii)", p("The following mechanism is proposed in the decomposition of " + N2O5 + "(g).") +
                 p("Step 1 : " + N2O5 + "(g) " + ARR + " NO" + sub(2) + "(g) + NO" + sub(3) + "(g)") +
                 p("Step 2 : NO" + sub(2) + "(g) + NO" + sub(3) + "(g) " + ARR + " NO" + sub(2) + "(g) + NO(g) + O" + sub(2) + "(g)") +
                 p("Step 3 : " + N2O5 + "(g) + NO(g) " + ARR + " 3NO" + sub(2) + "(g)") +
                 p("Identify and explain which step of the proposed mechanism is the rate-determining step. " + mk(2))),
    ("(d)(iv)", p("If this experiment was repeated at the same conditions but with twice the concentration of " + N2O5 + ", explain how "
                  "the value of " + i("k") + " would change. " + mk(2))),
])

# ---------------------------------------------------------------- Q4  (20)
Q[4] = dict(marks=20, intro=[], parts=[
    ("(a)", p("Table 4.1 shows the p" + K + sub("a") + " values of glycolic acid and ethanedioic acid.") + cap("Table 4.1") + FIG),
    ("(a)(i)", p("Explain why p" + K + sub("a1") + " of glycolic acid is larger than that of ethanedioic acid. " + mk(2))),
    ("(a)(ii)", p("Calculate the pH of 0.100 " + MDM + " of glycolic acid. " + mk(1)),
     p("Small portions of 0.100 " + MDM + " NaOH(aq) are added to 25.0 cm" + sup(3) + " of 0.100 " + MDM + " of glycolic acid.")),
    ("(a)(iii)", p("Explain, with the aid of an equation, why the pH of the mixture is 7.6 when 25.0 cm" + sup(3) + " of NaOH(aq) is "
                   "added to glycolic acid. " + mk(2))),
    ("(a)(iv)", p("When 50.00 cm" + sup(3) + " of 0.100 " + MDM + " NaOH(aq) was added, the pH value of the reaction mixture is 12.5.") +
                p("Sketch the shape of the pH curve on suitable axes, using all the relevant information given or calculated. Indicate "
                  "the point at which a buffer of maximum capacity is formed. " + mk(2))),
    ("(b)", p("Glycolic acid undergoes reactions as shown in Fig. 4.2.") + FIG + cap("Fig. 4.2")),
    ("(b)(i)", p("Give the structures of compounds " + b("A") + " and " + b("B") + " in Fig. 4.2. " + mk(2))),
    ("(b)(ii)", p("Give the reagent and conditions for step 2 in Fig. 4.2. " + mk(1))),
    ("(c)", p("Compound " + b("D") + " is an ester with the molecular formula, C" + sub(15) + "H" + sub(20) + "O" + sub(3) + ".") +
            p("When " + b("D") + " was treated with different reducing agents, the following observations were made.") + FIG +
            p("On heating with acidified potassium manganate(VII), " + b("D") + " gives 3 organic products, " + b("E") + ", C" + sub(8) +
              "H" + sub(6) + "O" + sub(5) + ", " + b("F") + ", C" + sub(4) + "H" + sub(10) + "O and " + b("G") + ", C" + sub(3) + "H" +
              sub(6) + "O.") +
            ul("1 mole of " + b("E") + " reacts with 2 moles of SO" + CL + sub(2) + ".",
               b("E") + " reacts fully with aqueous bromine in the ratio 1:1.",
               b("G") + " gives an orange precipitate, " + b("H") + ", with 2,4-dinitrophenylhydrazine.") +
            p("Suggest structures for " + b("D") + " – " + b("H") + " and explain the observations described above. " + mk(10))),
])

# ---------------------------------------------------------------- Q5  (20)
PRA = "CH" + sub(3) + "CH" + sub(2) + "CH" + sub(2) + "NH" + sub(2)
Q[5] = dict(marks=20, intro=[], parts=[
    ("(a)", p(PCL5 + " dissolves in water to give an acidic solution. Write an equation for the reaction of " + PCL5 + " with water. " +
              mk(1))),
    ("(b)", p("When compound " + b("W") + ", C" + sub(12) + "H" + sub(12) + "O" + sub(3) + ", is mixed with 2,4-dinitrophenylhydrazine, "
              "an orange precipitate is formed. However, no precipitate is observed when " + b("W") + " is heated with Tollens’ "
              "reagent.") +
            p("When " + b("W") + " is heated with dilute hydrochloric acid, compounds " + b("X") + " and " + b("Y") + " are formed. "
              "Compound " + b("X") + " has the molecular formula C" + sub(3) + "H" + sub(4) + "O" + sub(2) + ".") +
            p("When " + b("Y") + " is warmed with alkaline iodine, a yellow precipitate is observed. Compound " + b("Z") + ", C" + sub(9) +
              "H" + sub(9) + "BrO" + sub(2) + ", is formed when " + b("Y") + " is mixed with excess Br" + sub(2) + "(aq).") +
            p("Deduce the structures of compounds " + b("W") + ", " + b("X") + ", " + b("Y") + " and " + b("Z") + ", and explain the "
              "observations described above. " + mk(6))),
    ("(c)", p("10 cm" + sup(3) + " of a 0.20 " + MDM + " propylamine solution, " + PRA + ", was titrated against the 0.10 " + MDM + " H" +
              CL + " solution.")),
    ("(c)(i)", p("The numerical value of " + K + sub("b") + " for propylamine is 4.8 × 10" + sup(M + "4") + ". Calculate the value of p" +
                 K + sub("b") + " for propylamine. " + mk(1))),
    ("(c)(ii)", p("Calculate the initial pH of the 0.20 " + MDM + " propylamine solution. " + mk(1))),
    ("(c)(iii)", p("Explain, with the aid of an equation, why the pH of the solution at the equivalence point is less than 7. " + mk(2))),
    ("(c)(iv)", p("Using your answers from " + b("(c)(i)") + " to " + b("(c)(iii)") + ", sketch the titration curve that would result "
                  "from this titration with the 0.10 " + MDM + " H" + CL + " solution, showing clearly the point of maximum buffering "
                  "capacity. " + mk(2))),
    ("(c)(v)", p("With reference to the structure and bonding, account for the difference in the boiling points of propylamine and "
                 "trimethylamine. " + mk(2)) +
               table(tr(th("Compound"), th("boiling point / " + CEL)),
                     tr(td("propylamine, " + PRA), td("49")),
                     tr(td("trimethylamine, (CH" + sub(3) + ")" + sub(3) + "N"), td("7")))),
    ("(d)", p("Ethene can be converted into propylamine via a three-step synthesis route.") +
            p("Suggest the reagents and conditions for the synthesis route, showing clearly the structure of the intermediate organic "
              "compounds. " + mk(3))),
    ("(e)", p("Propylamine can also be obtained from the reaction between 1-bromopropane and NH" + sub(3) + " under suitable "
              "conditions.") +
            p("Suggest a mechanism for the reaction between 1-bromopropane and NH" + sub(3) + ". Show all relevant dipoles, lone pair "
              "electrons and curly arrows. " + mk(2))),
])


def lead_inline(h):
    """A part's FIRST paragraph is left bare so its text continues the line the label sits on."""
    if h.startswith("<p>"):
        j = h.index("</p>")
        return h[3:j] + h[j + 4:]
    return h

NB = "&nbsp;"
def nbsp(h):
    """Bind a value to its unit (and the factors of a x 10^n) so a line never breaks between them."""
    h = re.sub(r"(\d) (?=(?:°C|K\b|g\b|kg\b|kPa\b|Pa\b|bar\b|atm\b|cm<sup>|dm<sup>|mol\b|kJ\b|J\b|nm\b|ppm\b|mg\b|V\b|A\b|h\b))", r"\1" + NB, h)
    h = re.sub(r"\b(mol|kJ|kg|g) (?=(?:dm|mol|kg)\b)", r"\1" + NB, h)
    h = re.sub(r"</sup> (?=(?:atm|dm|mol|Pa|cm)\b)", "</sup>" + NB, h)
    h = re.sub(r"(\d) × (?=10)", r"\1" + NB + "×" + NB, h)
    return h

# ---------------------------------------------------------------- assemble
def strip(h):
    h = h.replace(FIG, " ").replace("<br>", " ")
    h = re.sub(r"</(p|li|tr|div)>", " ", h)
    h = re.sub(r"</(td|th)>", " | ", h)
    h = re.sub(r"<span[^>]*>\s*</span>", " ", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = h.replace("&emsp;", " ").replace("&nbsp;", " ").replace("&amp;", "&").replace("&gt;", ">").replace("&lt;", "<")
    return re.sub(r"\s+", " ", h).strip()

# Names printed in a snipped figure that content_text should still carry (search only).
EXTRA_TEXT = {(1, "(a)"): "OH CH2OH compound A",
              (1, "(a)(ii)"): "compound A Reaction I B Reaction II compound C C-OH CN Reaction III NaOH(aq), heat D PCl5 E",
              (1, "(b)(iii)"): "Latimer VO3- +1.00 V VO2+ +0.34 V V3+ x",
              (1, "(c)"): "wind turbine charging discharging power grid control switch VO2+/VO2+ storage tank V2+/V3+ pump "
                          "carbon electrode polymer membrane A B",
              (2, "(a)"): "benzene step 1 P step 2 Q step 3 R step 4 COCl NO2",
              (2, "(b)"): "COCl NO2 step I step II CONHCH2CH2N(CH2CH3)2 NH2 Procainamide",
              (2, "(b)(ii)"): "COCl NO2 step I NH2 step II Procainamide",
              (2, "(c)"): "Na Nb Nc procainamide",
              (2, "(d)"): "CH3COOCH2CH3 + H2O CH3COOH + CH3CH2OH",
              (2, "(e)(i)"): "CH3COOCH2CH3 + H2O CH3COOH + CH3CH2OH",
              (3, "(a)"): "Power Supply Copper Spoon Silver Metal Silver Nitrate solution",
              (4, "(a)"): "Acid glycolic acid HOCH2COOH ethanedioic acid HOOCCOOH pKa1 3.83 1.27 pKa2 - 4.28",
              (4, "(b)"): "glycolic acid Step 1 Excess PCl5 C2H2OCl2 A Step 2 C3H6OClN B",
              (4, "(c)"): "D C15H20O3 H2, Ni C15H22O3 NaBH4 No reaction"}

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
    assert "%%" not in html
    rows.append({"question_number": n, "type": "structured", "section": None, "marks": d["marks"],
                 "content_html": html, "content_text": re.sub(r"\s+", " ", " ".join(x for x in text_bits if x)).strip(),
                 "parts": [{"label": l} for l, _, _ in parts]})
    o = 1
    for label, h in [(None, "".join(d["intro"]))] + [(l, h + t) for l, h, t in parts]:
        for k in range(h.count(FIG)):
            slot = slot_for(label, k)
            plan.append({"question": n, "part": label, "slot": slot, "ordinal": o, "kind": "block",
                         "storage_path": "%s_%s_%s_Q%d_%s_%d.png" % (SCHOOL, LEVEL, PAPER, n, slot, YEAR)})
            o += 1
    nph = html.count('class="fig"'); nas = sum(1 for a in plan if a["question"] == n)
    assert nph == nas, (n, nph, nas)
assert sum(r["marks"] for r in rows) == 100
assert not any("√" in r["content_html"] for r in rows)          # sqrt check (paper-log-2024 stage 2)
(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks,", len(plan), "assets")
for a in plan: print("  Q%d %-6s ord %d  %s" % (a["question"], a["slot"], a["ordinal"], a["storage_path"]))
