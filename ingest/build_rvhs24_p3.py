"""Hand transcription of RVHS 2024 H2 Prelim Paper 3 (9729/03, 5 structured Q, 100 printed marks: Section A Q1-Q3 and
both Section B questions) -> questions.json + asset_plan.json. The school sent a Word file plus its PDF; the question text
is typed here from the two (they agree). Same output contract as extract_parts, i.e. what gen_parts_migration.py reads.

Run from the repo root:  python3 ingest/build_rvhs24_p3.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school RVHS --year 2024 --paper 3 --level H2 --skip-assets=false

Conventions as build_rvhs24_p2.py. Q5(d)(iii) has one INLINE image (img data-asset, matched by filename); all other figures
are block placeholders. Data tables are typed. The Chemical-font glyphs of the Word file are typed as what they print in
Word: F03D = equilibrium arrow, F023 = minus / bond dash, F02C = standard-state sign.

Text fixed on the standing typo / grammar ruling:
  1(a) "to partially dissociates" -> "to partially dissociate"; 1(a)(iv) "to position of equilibrium" -> "to the position";
  4 Table 4.1 and 4(b) "Bromine containing" -> "Bromine-containing"; 4(b)(iv) "for reaction between" -> "for the reaction between";
  4(d) "where oxidation state" -> "where the oxidation state"; 5 intro "between the cation and anions" -> "cations and anions",
  "therefore exists" -> "therefore exist"; 5(a)(iii) "in two" -> "in the two"; 5(c) "cation-anion combination will" ->
  "combinations will"; 5(d) "polarity makes" -> "polarity make"; 5(d)(i) "compound D and E" -> "compounds D and E";
  5(d)(iii) "cleavage of C-F bond" -> "cleavage of the C-F bond".
School error corrected (patched after loading): 1(c) formula C6H6NBrCl -> C6H5NBrCl.
School error corrected (agreed with the user): 4(c) the printed equation is unbalanced, "+ Br-" -> "+ 5Br-".
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "RVHS", "H2", "P3", 2024
FIG = '<div class="fig">figure</div>'
M = "−"                              # minus sign U+2212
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
L = '<i class="el">l</i>'                  # element l
K = i("K")
MDM = "mol dm" + sup(M + "3")
DEL = "Δ"
STD = sup('<span class="pl-sym">⦵</span>')
def nuc(a, z, sym): return '<span class="stk"><span>%s</span><span>%s</span></span>%s' % (a, z, sym)
def Ecell(): return i("E") + STD + sub("cell")
H2O = "H" + sub(2) + "O"
CO2 = "CO" + sub(2)
NO2 = "NO" + sub(2)
HCL = "HC" + L
CXHY = "C" + sub(i("x")) + "H" + sub(i("y"))
V2 = "V" + sup("2+")
V3 = "V" + sup("3+")
VO2P = "VO" + sup("2+")               # VO2+ (vanadyl)
VO2PLUS = "VO" + sub(2) + sup("+")    # VO2+ (dioxovanadium)
DOTS = "………………"
BR = "<br>" * 7
EM = "&emsp;"

Q = {}   # qn -> dict(marks, intro=[blocks], parts=[(label, html[, tail])])

CL2 = "C" + L + sub(2)
DG = DEL + i("G")
DH = DEL + i("H")
HC = DH + sub("c")
HR = DH + sub("r")
KC = K + sub("c")
KSP = K + sub("sp")
PER = sup(M + "1")
KJ = "kJ mol" + PER
EQ = "⇌"
AR = "→"
def X(s): return b(s)
BRM = "Br" + sup(M)
BRO3 = "BrO" + sub(3) + sup(M)
HPLUS = "H" + sup("+")
BR2 = "Br" + sub(2)
INLINE_D = '<img data-asset="RVHS_H2_P3_Q5_diii_2024.png" alt="D drawn with a Kekulé benzene ring" style="vertical-align:middle">'

# ---------------------------------------------------------------- Q1
Q[1] = dict(marks=19, intro=[], parts=[
    ("(a)", p("15.4 g of hydrogen iodide was allowed to partially dissociate into hydrogen and iodine in a 2.00 dm" + sup(3) +
              " vessel. At equilibrium, 10.2 g of hydrogen iodide was left.") +
            ceqn("2HI(g) " + EQ + " H" + sub(2) + "(g) + I" + sub(2) + "(g)" + EM + EM + DEL + "H = +52 " + KJ)),
    ("(a)(i)", p("Explain what is meant by " + i("dynamic equilibrium") + ". " + mk(1))),
    ("(a)(ii)", p("Write an expression for the equilibrium constant, " + KC + ", for the dissociation of HI. " + mk(1))),
    ("(a)(iii)", p("Hence, calculate the value of " + KC + " of this reaction. " + mk(2))),
    ("(a)(iv)", p("With reference to the position of equilibrium, state and explain the effect of an increase in temperature on the value of " + KC + ". " + mk(2))),
    ("(b)", p("Describe and explain the relative basicities of benzylamine, phenylamine and 3-aminobenzonitrile. " + mk(4)) + FIG),
    ("(c)", p("3-bromophenylamine reacts with chlorine and iron to form three isomeric products, with the formula C" + sub(6) + "H" + sub(5) + "NBrC" + L + ".")),
    ("(c)(i)", p("Suggest the structure of the isomer produced in the highest amount. Explain your answer. " + mk(1))),
    ("(c)(ii)", p("Name and describe the mechanism to produce the major product. " + mk(3))),
    ("(d)", p("The set-up below shows a bomb calorimeter which is used to determine the enthalpy of combustion, " + HC + ", of benzene.") + FIG +
            p("In an experiment, 3.00 g of benzene was burned in a bomb calorimeter containing 0.600 kg of water. It was found that the "
              "temperature of the water changed from 25.0 °C to 40.0 °C. A layer of black solid was also observed in the bomb calorimeter.")),
    ("(d)(i)", p("Calculate the apparent " + HC + " of benzene from these figures. Ignore the heat capacity of the bomb calorimeter, and use the "
                 "figure of 4.18 J g" + PER + " K" + PER + " for the specific heat capacity of water. " + mk(2))),
    ("(d)(ii)", p("The bomb calorimeter is typically made of copper. Suggest a reason for doing so. " + mk(1))),
    ("(d)(iii)", p("The theoretical " + HC + " of benzene is reported to be " + M + "3268 " + KJ + ". With reference to the observation, comment "
                   "on the apparent value obtained and suggest a reason for the difference. " + mk(2))),
])

# ---------------------------------------------------------------- Q2
def row2(a, v): return tr(td(a), td(v))
Q[2] = dict(marks=21, intro=[], parts=[
    ("(a)", p("This question is about the oxides of Period 3 elements.")),
    ("(a)(i)", p("Describe the action of water on the oxides of sodium and phosphorus. Write equations for any reactions that occur, and suggest "
                 "the pH of each solution formed. " + mk(2))),
    ("(a)(ii)", p("The oxides MgO, A" + L + sub(2) + "O" + sub(3) + " and SiO" + sub(2) + " are all used as refractory materials due to their high melting points.") +
                p("A sample of white powder, containing only one of the oxides above, was provided. Describe simple chemical tests you would carry "
                  "out on the sample to determine which oxide was present. " + mk(2))),
    ("(b)", p("Magnesium silicofluoride, MgSiF" + sub(6) + ", is a white crystalline solid that is commonly used as a polishing agent for ceramic "
              "floors and a preservative of wood.")),
    ("(b)(i)", p("Define the term " + i("lattice energy of magnesium silicofluoride") + ". " + mk(1))),
    ("(b)(ii)", p("Using relevant data from the " + i("Data Booklet") + " and the following experimental data, construct an appropriate energy cycle "
                  "to calculate the lattice energy of magnesium silicofluoride. " + mk(4)) +
                table(row2("standard enthalpy change of formation of MgSiF" + sub(6) + "(s)", M + "2580 " + KJ),
                      row2("standard enthalpy change of atomisation of Mg", "+148 " + KJ),
                      row2("standard enthalpy change of atomisation of Si", "+456 " + KJ),
                      row2("bond dissociation energy of Si–F", "+565 " + KJ),
                      row2("SiF" + sub(4) + "(g) + F" + sub(2) + "(g) + 2e" + sup(M) + " " + AR + " SiF" + sub(6) + sup("2" + M) + "(g)", M + "639 " + KJ)),
                p("Titanium is a strong, low-density metal resistant to chemical attack. Although it is expensive to produce, it is highly in demand "
                  "in the aerospace and medical industries.")),
    ("(c)", p("At present, titanium is commonly produced by reducing titanium tetrachloride with magnesium. Titanium tetrachloride is a colourless "
              "liquid that boils at 400 K.") +
            p("To optimise this reduction process, it is necessary to know how " + DG + " of the reaction changes with temperature. Graphs of " + DG +
              " against " + i("T") + " are known as Ellingham diagrams. The Ellingham diagram below shows how " + DG + " changes for the following reactions.") +
            ceqn("reaction 1: ½Ti + " + CL2 + " " + AR + " ½TiC" + L + sub(4)) +
            ceqn("reaction 2: Mg + " + CL2 + " " + AR + " MgC" + L + sub(2)) + FIG),
    ("(c)(i)", p("Explain why the graph for reaction 1 becomes more positive between 300 K and 400 K but becomes almost independent of temperature "
                 "from 400 K to 2000 K. " + mk(2)),
               p("Industrially, the reduction of titanium tetrachloride by magnesium is carried out at 1100 K in an atmosphere of argon.")),
    ("(c)(ii)", p("Suggest a reason for the reduction to be carried out in an atmosphere of argon. " + mk(1))),
    ("(c)(iii)", p("Write a balanced equation for the reaction at this temperature. " + mk(1))),
    ("(c)(iv)", p("Calculate " + DG + " for the reaction in " + b("(iii)") + " at 1100 K. " + mk(2))),
    ("(c)(v)", p("State the temperature above which the reduction of TiC" + L + sub(4) + " with Mg becomes " + b("not") + " feasible. " + mk(1))),
    ("(d)", p("Similar to aluminium anodising, titanium anodising is an electrolytic process to increase the thickness of the titanium dioxide "
              "layer on the surface of titanium.") +
            p("Through anodising, titanium aeroplane parts become more protected from the effects of ageing, wear and corrosion. Likewise, anodised "
              "titanium parts are non-toxic and suitable for biomedical applications, such as orthopedic implants.")),
    ("(d)(i)", p("Draw a labelled diagram of an electrolysis setup during the anodising of titanium. " + mk(2))),
    ("(d)(ii)", p("Write half-equations, including state symbols, for the reactions taking place at the anode and cathode. " + mk(1))),
    ("(d)(iii)", p("Copper(II) sulfate was used as the electrolyte instead. State and explain any observations in the electrolytic cell after a few hours. " + mk(2))),
])

# ---------------------------------------------------------------- Q3
FE2 = "Fe" + sup("2+")
CU2 = "Cu" + sup("2+")
H2S = "H" + sub(2) + "S"
Q[3] = dict(marks=20, intro=[], parts=[
    ("(a)(i)", p("A 1000 cm" + sup(3) + " bulb weighs 51.083 g when it is empty and 52.248 g when filled with a diatomic gas at a pressure of 101.3 kPa and 20 °C.") +
               p("Calculate the molar mass of the gas and suggest two possible identities for the gas. " + mk(2))),
    ("(a)(ii)", p("State and explain which of the gases in " + b("(a)(i)") + " behaves more ideally. " + mk(1))),
    ("(b)(i)", p("An alloy contains iron and copper. A sample of the alloy was analysed and four different types of atom were identified – " +
                 X("A") + ", " + X("B") + ", " + X("C") + ", " + X("D") + ". Table 3.1 shows the information about the four types of atom found in the sample.") +
               cap("Table 3.1") +
               table(tr(th("atom"), th("relative mass"), th("relative abundance")),
                     tr(td(X("A")), td("53.9396"), td("5.85")), tr(td(X("B")), td("55.9349"), td("91.75")),
                     tr(td(X("C")), td("62.9296"), td("69.15")), tr(td(X("D")), td("64.9278"), td("30.85"))) +
               p("Calculate the relative atomic mass of iron in this sample. Leave your answer to four significant figures. " + mk(2))),
    ("(b)(ii)", p("State the electronic configuration of a " + CU2 + " ion. " + mk(1))),
    ("(c)", p("A solution containing 1 " + MDM + " each of " + FE2 + "(aq) and " + CU2 + "(aq) can be separated by selective precipitation. The "
              "procedure involves passing " + HCL + "(g) into the solution until a certain pH is reached and then saturating the solution with " + H2S +
              ". The solubility products of FeS and CuS are given below:") +
            ceqn(KSP + "(FeS) = 4.9 × 10" + sup(M + "21") + " mol" + sup(2) + " dm" + sup(M + "6") + ";") +
            ceqn(KSP + "(CuS) = 7.9 × 10" + sup(M + "30") + " mol" + sup(2) + " dm" + sup(M + "6")) +
            p("In a saturated solution of hydrogen sulfide, the ionic product of hydrogen sulfide can be represented by:") +
            ceqn("[" + HPLUS + "]" + sup(2) + "[S" + sup("2" + M) + "] = 1.0 × 10" + sup(M + "30") + " mol" + sup(3) + " dm" + sup(M + "9"))),
    ("(c)(i)", p("Define the term " + i("solubility") + ". " + mk(1))),
    ("(c)(ii)", p("Calculate the pH range that must be obtained from " + HCL + "(g) for an effective separation. " + mk(3))),
    ("(d)", p("A pink complex salt " + X("E") + " is subjected to elemental analysis and is found to have the following composition by mass: "
              "Co, 22.0%; N, 26.0%; H, 6.3%; O, 6.0% and C" + L + ", 39.7%.") +
            p("0.845 g of " + X("E") + " is dissolved in water and the solution is titrated with aqueous silver nitrate. The precipitate formed is "
              "filtered, washed and dried. The mass of the precipitate is found to be 1.354 g.")),
    ("(d)(i)", p("Determine the empirical formula of " + X("E") + ". " + mk(1))),
    ("(d)(ii)", p("Calculate the amount of free chloride ions per mole of " + X("E") + " and suggest the structural formula of the complex ion in " + X("E") + ". " + mk(2))),
    ("(e)", p("The dianion of " + X("F") + ", C" + sub(4) + "H" + sub(7) + "NO" + sub(4) + ", acts as a tridentate ligand to bind to the central metal ion in " +
              X("E") + ". " + X("F") + " is a straight chain molecule that does not rotate plane-polarised light. When 1 mole of " + X("F") +
              " is separately reacted with 1 mole of aqueous Na" + sub(2) + "CO" + sub(3) + " and 2 moles of ethanolic CH" + sub(3) + "Br, the following "
              "observations are obtained:") +
            table(tr(th("reagent"), th("observations")),
                  tr(td("aqueous Na" + sub(2) + "CO" + sub(3)), td("24 dm" + sup(3) + " of gas evolved")),
                  tr(td("ethanolic CH" + sub(3) + "Br"), td("quaternary ammonium bromide salt formed"))) +
            p(X("F") + " also reacts with limited ethanolic CH" + sub(2) + "(OH)CH(OH)C" + L + " to form " + X("G") + ", C" + sub(6) + "H" + sub(11) +
              "NO" + sub(6) + ". When heated with a small amount of concentrated H" + sub(2) + "SO" + sub(4) + ", " + X("G") + " forms bicyclic " +
              X("H") + ", C" + sub(6) + "H" + sub(7) + "NO" + sub(4) + ".") +
            p("Deduce the structures of " + X("F") + ", " + X("G") + " and " + X("H") + " and explain your reasoning. " + mk(6))),
    ("(f)", p("Draw the structure of the complex ion formed between the dianion of " + X("F") + " and the central metal ion in " + X("E") + ". " + mk(1))),
])

# ---------------------------------------------------------------- Q4
Q[4] = dict(marks=20, intro=[
    p("Bromine can form several compounds under suitable conditions:"),
    cap("Table 4.1"),
    table(tr(th("Bromine-containing species"), th("Oxidation number of Br")),
          tr(td(BRM), td(M + "1")), tr(td("BrO" + sup(M)), td("+1")), tr(td("BrF" + sub(4) + sup(M)), td("+3")),
          tr(td(BRO3), td("+5")), tr(td("BrO" + sub(4) + sup(M)), td("+7"))),
], parts=[
    ("(a)", p("Draw the dot-and-cross diagram for BrF" + sub(4) + sup(M) + ". Hence, deduce its shape and suggest a value for its bond angle. " + mk(3))),
    ("(b)", p("When 9.909 g of " + BR2 + "(" + L + ") was added to an excess of NaOH solution, a reaction took place, forming two different "
              "bromine-containing ions, " + X("X") + " and " + X("Y") + " (whose identities can be found in Table 4.1). This mixture was then made up "
              "to 250 cm" + sup(3) + " using deionised water, and labelled as solution " + X("Q") + ".") +
            p("The following steps were carried out on solution " + X("Q") + ".") +
            ol("When 25.0 cm" + sup(3) + " of solution " + X("Q") + " was mixed with an excess of acid followed by AgNO" + sub(3) + "(aq), a cream precipitate was formed.",
               "This precipitate was insoluble in NH" + sub(3) + "(aq), and its mass was found to be 1.942 g.",
               "To another 25.0 cm" + sup(3) + " portion of solution " + X("Q") + ", excess KI solution was added. The I" + sub(2) + " liberated required "
               "24.80 cm" + sup(3) + " of 0.500 " + MDM + " Na" + sub(2) + "S" + sub(2) + "O" + sub(3) + " for complete reaction as shown.") +
            ceqn("2S" + sub(2) + "O" + sub(3) + sup("2" + M) + " + I" + sub(2) + " " + AR + " S" + sub(4) + "O" + sub(6) + sup("2" + M) + " + 2I" + sup(M))),
    ("(b)(i)", p("Given that " + X("X") + " is responsible for the formation of the cream precipitate, state the identity of " + X("X") + ". " + mk(1))),
    ("(b)(ii)", p("Deduce the amount of " + X("X") + " in 25.0 cm" + sup(3) + " of solution " + X("Q") + ".") +
                p("Hence, show that there are 0.00206 mol of " + X("Y") + " in 25.0 cm" + sup(3) + " of solution " + X("Q") + ". " + mk(3))),
    ("(b)(iii)", p("In step 3, " + X("Y") + " reacts with KI to form " + X("X") + ".") +
                 p("Deduce the oxidation state of Br in " + X("Y") + ". " + mk(2))),
    ("(b)(iv)", p("Using your answers in " + b("(ii)") + " and " + b("(iii)") + ", construct the balanced equation for the reaction between " + BR2 + " and NaOH. " + mk(1))),
    ("(c)", p(BRM + " reacts with " + BRO3 + " in the presence of an acidic medium in the following manner:") +
            ceqn(BRO3 + " + 5" + BRM + " + 6" + HPLUS + " " + AR + " 3" + BR2 + " + 3" + H2O) +
            p("The following data is obtained from kinetic experiments:") +
            table(tr(th("Expt"), th("[" + BRO3 + "]/<br>" + MDM), th("[" + BRM + "]/<br>" + MDM), th("[" + HPLUS + "]/<br>" + MDM),
                     th("Overall rate/<br>" + MDM + " s" + PER)),
                  tr(td("1"), td("0.120"), td("0.100"), td("0.150"), td("1.00 × 10" + sup(M + "5"))),
                  tr(td("2"), td("0.240"), td("0.100"), td("0.150"), td("2.00 × 10" + sup(M + "5"))),
                  tr(td("3"), td("0.180"), td("0.200"), td("0.150"), td("3.00 × 10" + sup(M + "5"))),
                  tr(td("4"), td("0.300"), td("0.300"), td(X("a")), td("3.00 × 10" + sup(M + "4"))))),
    ("(c)(i)", p("Deduce the order of reaction with respect to [" + BRO3 + "] and [" + BRM + "]. " + mk(2))),
    ("(c)(ii)", p("Given that the reaction is 2" + sup("nd") + " order with respect to [" + HPLUS + "], deduce the value of " + X("a") + ". " + mk(2))),
    ("(c)(iii)", p("A solution containing " + BR2 + "(aq) is coloured. It is possible to use this property to determine the [" + BR2 + "] using the following method:") +
                 ul("A few cm" + sup(3) + " of " + BR2 + "(aq) solution is placed inside a machine, known as a " + i("spectrometer") + ".",
                    "This machine measures the amount of light that is absorbed when visible light is shone through the coloured " + BR2 + "(aq) solution.",
                    "The amount of light absorbed is expressed as " + i("absorbance value") + ".",
                    "A 0.200 " + MDM + " " + BR2 + " solution would have twice the absorbance value as 0.100 " + MDM + " " + BR2 + " solution.") +
                 p("Utilising the above method, briefly describe a series of experiments to deduce the order of reaction with respect to [" + HPLUS +
                   "] in the reaction described in " + b("(c)") + ".") +
                 p("Provide a sketch of a graph that can be used to confirm the reaction is 2" + sup("nd") + " order with respect to [" + HPLUS + "].") +
                 p("There is no need to provide detailed quantitative information in your answer. " + mk(4))),
    ("(d)", p("HBr(g) is another bromine compound where the oxidation state of Br is " + M + "1.") +
            p("When HBr(g) is heated, a red-brown gas is observed. Heating of " + HCL + "(g) however does not produce any gas.") +
            p("Explain this observation with reference to relevant data from the " + i("Data Booklet") + ". No calculation is required. " + mk(2))),
])

# ---------------------------------------------------------------- Q5
CAC = "CaC" + L + sub(2)
BAC = "BaC" + L + sub(2)
EO = i("E") + STD
CLM = "C" + L + sup(M)
PF6 = "PF" + sub(6) + sup(M)
BF4 = "BF" + sub(4) + sup(M)
Q[5] = dict(marks=20, intro=[
    p("Ionic salts have strong interactions between the cations and anions leading to a tightly packed ionic lattice structure. Many ionic salts, like " +
      CAC + " (m.p. 772 °C) and " + BAC + " (m.p. 962 °C) therefore exist as solids at room temperature and only melt at high temperatures."),
], parts=[
    ("(a)(i)", p("Define the term " + i("enthalpy change of reaction") + ". " + mk(1))),
    ("(a)(ii)", p("Use the " + i("Data Booklet") + " to calculate the enthalpy change, " + HR + ", for each of the following ionisation reactions. " + mk(2)) +
                ul("Ca(g) " + AR + " Ca" + sup("2+") + "(g) + 2e" + sup(M), "Ba(g) " + AR + " Ba" + sup("2+") + "(g) + 2e" + sup(M))),
    ("(a)(iii)", p("Briefly account for the difference in the two " + HR + " values obtained in " + b("(a)(ii)") + ". " + mk(1))),
    ("(b)", p("The standard electrode potentials quoted in the " + i("Data Booklet") + " for calcium and barium are:") +
            ceqn(EO + "(Ca" + sup("2+") + "/Ca) = " + M + "2.87 V") +
            ceqn(EO + "(Ba" + sup("2+") + "/Ba) = " + M + "2.90 V") +
            p("These " + EO + " values are closely similar but the " + HR + " values calculated in " + b("(a)") + " are not. Suggest a reason. " + mk(1))),
    ("(c)", p("Sodium chloride is a typical salt that has the following ionic lattice structure where the Na" + sup("+") + " and " + CLM + " ions can pack closely together.") + FIG +
            p("Ionic liquids, on the other hand, are salts that exist in the liquid state. Some examples of cations and anions that can form ionic "
              "liquids are shown in Table 5.1 below. The different cation-anion combinations will give rise to ionic liquids with different melting "
              "points and properties.") +
            cap("Table 5.1") +
            table(tr(th("cation"), th("anion")),
                  tr(td("(CH" + sub(3) + "CH" + sub(2) + ")" + sub(2) + "(CH" + sub(3) + ")" + sub(2) + "N" + sup("+") + "<br>diethyldimethylammonium ion"),
                     td(PF6 + "<br>hexafluorophosphate ion")),
                  tr(td("(CH" + sub(3) + "CH" + sub(2) + ")" + sub(2) + "(CH" + sub(3) + ")" + sub(2) + "P" + sup("+") + "<br>diethyldimethylphosphonium ion"),
                     td(BF4 + "<br>tetrafluoroborate ion")))),
    ("(c)(i)", p("With reference to Table 5.1, suggest a reason why the different cation-anion combinations exist as liquids. " + mk(1))),
    ("(c)(ii)", p("Predict and explain which pair of cation and anion in Table 5.1 will give the lowest melting point. " + mk(2))),
    ("(c)(iii)", p("Outline the principles of the Valence Shell Electron Pair Repulsion (VSEPR) theory. " + mk(3))),
    ("(c)(iv)", p("Draw the dot-and-cross diagram showing the bonding in " + BF4 + ". State and explain the shape of the ion. " + mk(2))),
    ("(d)", p("Due to their low melting points, ionic liquids have the potential to replace conventional organic solvents. Their high stability, "
              "non-volatility and customisable polarity make them suitable solvents for organic chemistry reactions that minimise environmental impact.") +
            p("An example of a nucleophilic substitution done in ionic liquid is shown below.") + FIG),
    ("(d)(i)", p("Outline a simple chemical test that could be carried out to distinguish between compounds " + X("D") + " and " + X("E") + ". " + mk(2))),
    ("(d)(ii)", p("Apart from the solvent used, suggest two reasons why this nucleophilic substitution is usually not expected to occur. " + mk(2))),
    ("(d)(iii)", p("The mechanism for this nucleophilic substitution is thought to involve three steps.") +
                 ul("Nucleophile " + X("E") + " attacks the benzene ring and a π bond breaks heterolytically. The intermediate generated has a "
                    "negative charge on a carbon atom and a positive charge on another atom.",
                    "To restore aromaticity, heterolytic cleavage of the C–F bond occurs.",
                    "Product " + X("F") + " is formed after deprotonation.") +
                 p("Describe the mechanism for the reaction. Show all relevant charges, lone pairs and movement of electron pairs by using curly arrows.") +
                 p("You may find it useful to represent " + X("D") + " as " + INLINE_D + " in your mechanism. " + mk(3))),
])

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
    h = re.sub(r"(\d) (?=(?:°C|K\b|g\b|kg\b|kPa\b|bar\b|atm\b|cm<sup>|dm<sup>|mol\b|kJ\b|J\b|nm\b|ppm\b|mg\b|mA\b|V\b|A\b))", r"\1" + NB, h)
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
    h = h.replace("&emsp;", " ").replace("&nbsp;", " ").replace("►", "→")
    return re.sub(r"\s+", " ", h).strip()

# Names and numbers printed INSIDE a snipped figure that content_text should still carry (search only).
EXTRA_TEXT = {
    (1, "(b)"): "3-aminobenzonitrile benzylamine NH2 CN",
    (1, "(d)"): "thermometer stirrer fuses water bomb calorimeter benzene",
    (2, "(c)"): "Ellingham diagram T/K ΔG / kJ mol-1 −374 −353 −345 −593 −475 −326 TiCl4 MgCl2",
    (5, "(c)"): "sodium chloride ionic lattice",
    (5, "(d)"): "D E F 2-fluoronitrobenzene 4-methoxyphenylamine NH2 NO2 heating with ionic liquid HF",
}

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
    assert "√" not in html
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
        if INLINE_D in h:                       # the inline D structure, after the Q5(d) scheme in DOM order
            plan.append({"question": n, "part": label, "slot": "diii", "ordinal": o, "kind": "inline",
                         "storage_path": "RVHS_H2_P3_Q5_diii_2024.png"})
            o += 1
    nph = html.count('class="fig"'); nas = sum(1 for a in plan if a["question"] == n and a["kind"] == "block")
    assert nph == nas, (n, nph, nas)
(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks,", len(plan), "assets")
for a in plan: print("  Q%d %-6s ord %d  %-6s %s" % (a["question"], a["slot"], a["ordinal"], a["kind"], a["storage_path"]))
