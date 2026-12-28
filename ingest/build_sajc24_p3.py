"""Hand transcription of SAJC 2024 H2 Prelim Paper 3 (9729/03, 9 Sep 2024, 6 structured Q: Section A Q1-Q4 and BOTH
Section B questions, 100 marks in the bank) -> questions.json + asset_plan.json. The school sent only the ANSWER copy
(docx + Word PDF); the question text is the black text of those files.

Run from the repo root:  python3 ingest/build_sajc24_p3.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school SAJC --year 2024 --paper 3 --level H2 --skip-assets=false

Conventions as build_sajc24_p2.py. Q3(b)(v) has one INLINE image (img data-asset, matched by filename).

Fixed on the standing typo ruling: 2(a)(i) "melting point of ... are" -> "melting points"; 3(b)(iii) "identify of
complexes" -> "identity of"; 3(b)(iv) "The enthalpy change ... are" -> "changes"; 6(b) "Fig. 6.1. shows" -> "Fig. 6.1 shows";
6(c) "formation of Br- leaving group" -> "a Br- leaving group", "on oxygen atom" -> "on the oxygen atom";
6(c)(iv) "Fig 6.2" -> "Fig. 6.2"; "Data Booklet" note at 5(a)(i) in house form.
Kept as printed (user ruled 2026-12-28: questions assess application): 5(a)(i) "four ions in one cubic unit cell" (four formula units is meant);
5(c)(iii) SN2 at an aryl diazonium carbon.
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "SAJC", "H2", "P3", 2024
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


def frac(n, d): return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (n, d)
def T(x): return i(x)
H2S = "H" + sub(2) + "S"
SO2 = "SO" + sub(2)
SO3 = "SO" + sub(3) + sup("2" + M)
I2 = "I" + sub(2)
LIQ = "(" + L + ")"
H = DEL + T("H") + STD
MDM3 = "mol dm" + sup(M + "3")
KJMOL = "kJ mol" + sup(M + "1")
S8 = "S" + sub(8)
DOTL = DOTS * 3

Q = {}


O2 = "O" + sub(2)
QS = lambda s: p(s)
def X(s): return b(s)
CM3 = "cm" + sup("3")
BE2 = "Be" + sup("2+")
BEOH = "Be(OH)" + sub(2)
KSP = K + sub("sp")
KA = K + sub("a")
ES = i("E") + STD
CU2 = sup("2+")
CUEN = "[Cu(en)" + sub(2) + "(" + H2O + ")" + sub(2) + "]" + CU2
CUNH3 = "[Cu(NH" + sub(3) + ")" + sub(4) + "(" + H2O + ")" + sub(2) + "]" + CU2
CUAQ = "[Cu(" + H2O + ")" + sub(6) + "]" + CU2
NH3 = "NH" + sub(3)
IM = "I" + sup(M)
IO3M = "IO" + sub(3) + sup(M)
V5 = '<span class="sr">V</span>'
PBR3 = "PBr" + sub(3)
C6H5 = "C" + sub(6) + "H" + sub(5)
INLINE_EN = '<img data-asset="SAJC_H2_P3_Q3_bv_2024.png" alt="en, drawn as two NH2 groups joined by an arc" style="vertical-align:middle">'

Q = {}

# ---------------------------------------------------------------- Q1
C12 = sup("12") + "C"
C13 = sup("13") + "C"
def Cs(x): return "C" + sub("(" + x + ")")
Q[1] = dict(marks=8, intro=[], parts=[
    ("(a)(i)", p("Define the term " + T("relative atomic mass") + ". " + mk(1))),
    ("(a)(ii)", p("Diamond, which is made up of both " + C12 + " and " + C13 + " atoms, has a relative atomic mass of 12.011. With "
                  "reference to Table 1.1, calculate the percentage abundance of " + C13 + " in diamond. " + mk(1)) +
                cap("Table 1.1") +
                table(tr(th(""), th("Relative isotopic mass")), tr(td(C12), td("12.000")), tr(td(C13), td("13.003")))),
    ("(b)(i)", p("Define the term " + T("enthalpy change of atomisation") + " of " + Cs("graphite") + ". " + mk(1))),
    ("(b)(ii)", p("Some enthalpy change values are shown in Table 1.2.") + cap("Table 1.2") +
                table(tr(th(""), th("value / " + KJMOL)),
                      tr(td("enthalpy change of atomisation of " + Cs("diamond")), td("+717")),
                      tr(td("enthalpy change of combustion of " + Cs("diamond")), td("–395")),
                      tr(td("enthalpy change of combustion of " + Cs("graphite")), td("–393"))) +
                p("Using the data in Table 1.2, construct a suitable energy cycle to show that the enthalpy change of atomisation of " +
                  Cs("graphite") + " is +719 " + KJMOL + ". " + mk(3))),
    ("(b)(iii)", p("Even though graphite and diamond are allotropes of carbon, they have different enthalpy change of atomisation.") +
                 p("With reference to hybridisation of the carbon atoms, explain this difference. " + mk(2))),
])

# ---------------------------------------------------------------- Q2
OHM = "OH" + sup(M)
Q[2] = dict(marks=21, intro=[
    p("This question is on the chemistry of main group elements and their compounds."),
], parts=[
    ("(a)(i)", p("The melting points of beryllium and magnesium are shown in Table 2.1.") + cap("Table 2.1") +
               table(tr(th(""), th("melting point / " + sup("o") + "C")), tr(td("beryllium"), td("1287")), tr(td("magnesium"), td("650"))) +
               p("Explain, in terms of structure and bonding, the difference in melting point between beryllium and magnesium. " + mk(2))),
    ("(a)(ii)", p("Explain why beryllium is a weaker reducing agent than magnesium in terms of shielding and nuclear charge. " + mk(2))),
    ("(a)(iii)", p("Explain why the radius of beryllium ion is smaller than the radius of beryllium atom. " + mk(2))),
    ("(a)(iv)", p("Unlike other Group 2 carbonates, beryllium carbonate is unstable as it will quickly decompose to form beryllium "
                  "oxide and carbon dioxide.") +
                p("On Fig. 2.1, draw the mechanism for the decomposition of beryllium carbonate. Show the relevant lone pair and "
                  "movement of electron pairs by using curly arrows on the carbonate ion.") + FIG + cap("Fig. 2.1") + p(mk(1))),
    ("(b)", p("Beryllium can be extracted from ores. An ore containing beryllium is first heated to a very high temperature to form "
              "beryllium fluoride, BeF" + sub(2) + ", before it is dissolved in water. KOH pellets are then added to 1 " + MDM3 +
              " of aqueous BeF" + sub(2) + " to precipitate " + BEOH + ". The pH of the resultant solution is 12.4.") +
            p(BEOH + " is sparingly soluble in water. The " + KSP + " of " + BEOH + " is 2.55 × 10" + sup(M + "4") + " at 25 " +
              sup("o") + "C.")),
    ("(b)(i)", p("Write an expression for the " + KSP + " of " + BEOH + ", stating its units. " + mk(1))),
    ("(b)(ii)", p("Calculate the percentage of " + BE2 + " that has been precipitated. " + mk(2))),
    ("(b)(iii)", p(HCL + "(aq) and NaOH(aq) are added to separate saturated solutions containing " + BEOH + ", which is a white solid. "
                   "The observations are recorded in Table 2.2.") + cap("Table 2.2") +
                 table(tr(th("procedures"), th("observations")),
                       tr(td(HCL + "(aq) is added to " + BEOH + "."), td("White solid dissolves to form colourless solution.")),
                       tr(td("NaOH(aq) is added to " + BEOH + "."), td("White solid dissolves to form colourless solution."))) +
                 p("Explain how the solubility of " + BEOH + " is affected by the addition of " + HCL + " and NaOH. " + mk(2))),
    ("(b)(iv)", p("In the gaseous state, BeF" + sub(2) + " has the same number of σ and π bonds as " + CO2 + ".") +
                p("Draw the structure of BeF" + sub(2) + " in the gaseous state. " + mk(1))),
    ("(c)", p("25.0 " + CM3 + " of 0.100 " + MDM3 + " of benzoic acid, " + C6H5 + "COOH, was titrated with 0.100 " + MDM3 +
              " of KOH. The change in pH was monitored and shown in the graph below.") + FIG),
    ("(c)(i)", p("Show that " + KA + " of benzoic acid is 6.61 × 10" + sup(M + "5") + " " + MDM3 + ". " + mk(1))),
    ("(c)(ii)", p("Calculate the pH of the solution when 12.5 " + CM3 + " of KOH was added. " + mk(1))),
    ("(c)(iii)", p("Calculate the pH at equivalence point. " + mk(3))),
    ("(c)(iv)", p("Table 2.3 shows some data on six indicators.") + cap("Table 2.3") +
                table(tr(th("indicator"), th("colour in acid"), th("colour in alkali"), th("pH range of colour change")),
                      *[tr(*[td(v) for v in row]) for row in (
                          ("methyl orange", "red", "yellow", "3.2 – 4.4"), ("methyl red", "red", "yellow", "4.8 – 6.0"),
                          ("bromocresol purple", "yellow", "purple", "5.2 – 6.6"), ("bromocresol blue", "yellow", "blue", "6.0 – 7.6"),
                          ("phenolphthalein", "colourless", "pink", "8.2 – 10.0"), ("thymolphthalein", "colourless", "blue", "8.8 – 10.5"))]) +
                p("With reference to your answer in " + b("(c)(iii)") + " and Table 2.3, state and explain which indicator is the most "
                  "suitable for the neutralisation of benzoic acid by potassium hydroxide. " + mk(2))),
    ("(c)(v)", p("A primary standard is a reagent which can be used to accurately determine the concentration of an analyte. A "
                 "potassium hydroxide solution with unknown concentration can be standardised by carrying out acid-base titration with "
                 "the primary standard, benzoic acid.") +
               p("Suggest a property of benzoic acid which makes it suitable for use as a primary standard. " + mk(1))),
])

# ---------------------------------------------------------------- Q3
def half(lhs, rhs, e): return ceqn(lhs + " ⇌ " + rhs + EM * 3 + ES + " = " + e)
Q[3] = dict(marks=20, intro=[
    p("This question is on the chemistry and application of transition metals and their compounds."),
], parts=[
    ("(a)", p("Fig. 3.1 illustrates a cell used to purify copper. The impure copper electrode contains zinc and silver impurities.") +
            FIG + cap("Fig. 3.1") +
            p("Describe, with reference to relevant " + ES + " values, the electrode reactions that take place during this "
              "electrolysis. Explain how each of the two impurity metals is removed from the impure copper electrode. " + mk(3))),
    ("(b)", p("A solution of " + CUNH3 + " is made by dissolving CuSO" + sub(4) + "•5" + H2O + " in an excess of aqueous ammonia.") +
            p("This solution of " + CUNH3 + " is heated gently so that " + NH3 + " is released. Some " + NH3 + " remains in solution "
              "and some forms " + NH3 + " gas. The colour of the solution changes; a precipitate of Cu(OH)" + sub(2) + " forms and is "
              "collected. The precipitate is divided into two portions.") +
            p("The first portion is added to concentrated hydrochloric acid and a coloured copper complex, " + X("X") + ", is formed. "
              "The second portion is added to dilute sulfuric acid to form a different coloured copper complex, " + X("Y") + ".")),
    ("(b)(i)", p("Explain why a solution of " + CUNH3 + " is coloured. " + mk(3))),
    ("(b)(ii)", p("Suggest an equation for the heating of " + CUNH3 + " solution. " + mk(1))),
    ("(b)(iii)", p("State the identity of complexes " + X("X") + " and " + X("Y") + ". " + mk(2))),
    ("(b)(iv)", p("The enthalpy changes for the following reactions are similar.") +
                ceqn("Reaction 1" + EM * 2 + CUAQ + " + 2en ⇌ " + CUEN + " + 4" + H2O) +
                ceqn("Reaction 2" + EM * 2 + CUAQ + " + 4" + NH3 + " ⇌ " + CUNH3 + " + 4" + H2O) +
                p("However, reaction 1 occurs to a larger extent than reaction 2. Explain this observation. " + mk(1))),
    ("(b)(v)", p(CUEN + " is able to exhibit cis-trans isomerism, where " + H2O + " ligands can be found on either the same side or "
                 "opposite sides.") +
               p("On the diagram below, suggest structures of the cis and trans isomers of " + CUEN + ". You may use " + INLINE_EN +
                 " to represent en. " + mk(2)) + FIG),
    ("(c)", p("The decomposition of hydrogen peroxide can be catalysed by transition metal ions, such as Fe" + sup("3+") + ".") +
            ceqn("2" + H2O + sub(2) + " → 2" + H2O + " + " + O2) +
            p("With the aid of relevant data from the " + T("Data Booklet") + ", show how Fe" + sup("3+") + " can catalyse the "
              "decomposition of " + H2O + sub(2) + ".") +
            p("In your answer, give relevant equations for the reactions that occur. " + mk(3))),
    ("(d)", p("An alkaline manganese electrochemical cell is used to generate electricity.") +
            p("The half-equations for the cell are as given.") +
            half("ZnO(s) + " + H2O + LIQ + " + 2e" + sup(M), "Zn(s) + 2" + OHM + "(aq)", "–1.28V") +
            half("2MnO" + sub(2) + "(s) + " + H2O + LIQ + " + 2e" + sup(M), "Mn" + sub(2) + "O" + sub(3) + "(s) + 2" + OHM + "(aq)", "+0.15V")),
    ("(d)(i)", p("Construct a balanced equation for the reaction that takes place when the cell is discharged. " + mk(1))),
    ("(d)(ii)", p("Calculate the standard Gibbs free energy change, " + DEL + T("G") + STD + ", for this electrochemical reaction. " + mk(2))),
    ("(d)(iii)", p("State and explain what happens to the cell potential, " + i("E") + sub("cell") + ", when Mg" + sup("2+") +
                   " ions are added to the ZnO/Zn half-cell. " + mk(2))),
])

# ---------------------------------------------------------------- Q4
SOBR2 = "SOBr" + sub(2)
FEBR3 = "FeBr" + sub(3)
TB = "t-Butylbenzene"
Q[4] = dict(marks=11, intro=[], parts=[
    ("(a)", p("The reaction of ethylbenzene with thionyl bromide, " + SOBR2 + ", in the presence of " + FEBR3 + " catalyst is as shown. "
              "The mechanism of this reaction is similar to that of the bromination of benzene.") + FIG),
    ("(a)(i)", p("The first step of the mechanism involves the generation of electrophile from the reaction between thionyl bromide "
                 "and catalyst.") + p("Write an equation to represent the generation of electrophile. " + mk(1))),
    ("(a)(ii)", p("Describe the mechanism for the reaction between ethylbenzene and thionyl bromide, showing the structure of the "
                  "intermediate and the movement of electron pairs by using curly arrows. " + mk(2))),
    ("(a)(iii)", p("The reaction between ethylbenzene and thionyl bromide produces a by-product with the molecular formula C" + sub(16) +
                   "H" + sub(18) + "SO.") + p("Suggest a structure of this by-product. " + mk(1))),
    ("(a)(iv)", p("Benzene also undergoes the same type of reaction with thionyl bromide but is less reactive than methylbenzene.") +
                p("Explain why benzene is less reactive in reacting with thionyl bromide. " + mk(1))),
    ("(b)", p(TB + " is a colourless liquid widely used as a solvent for organic synthesis.") + FIG + cap("t-butylbenzene")),
    ("(b)(i)", p(TB + " may be synthesised from compound " + X("X") + " in 3 steps.") + FIG + cap("Compound X") +
               p("Give the systematic name of compound " + X("X") + ". " + mk(1))),
    ("(b)(ii)", p("Using compound " + X("X") + " as the starting material, suggest a 3-step synthesis of t-butylbenzene.") +
                p("You should state the reagents and conditions needed for each step and show clearly the structure of any intermediate "
                  "compounds. " + mk(3))),
    ("(b)(iii)", p("A constitutional isomer of t-butylbenzene has a chiral carbon and no internal plane of symmetry.") +
                 p("Draw this structure as a pair of enantiomers. " + mk(2))),
])

# ---------------------------------------------------------------- Q5
CL2 = "C" + L + sub(2)
I = "I"
def vi(s): return i(s)
NA = vi("N") + sub("A")
Q[5] = dict(marks=20, intro=[
    p("Potassium iodide, KI, is used as a reagent in both inorganic and organic chemistry."),
], parts=[
    ("(a)(i)", p("Use of the data booklet is relevant to this question.") +
               p("The cubic unit cell is the smallest repeat unit in an ionic lattice structure. An example of a cubic unit cell is the "
                 "simple cubic unit, as shown in Fig. 5.1.") + FIG + cap("Fig. 5.1") +
               p("The density of an ionic compound can be calculated using the following formula") +
               c("density = " + frac(vi("Z") + " × " + vi("M"), vi("a") + sup("3") + " × " + NA)) +
               p(vi("Z") + " = number of ions in one cubic unit cell<br>" + vi("a") + " = edge length of cubic unit cell in cm<br>" +
                 vi("M") + " = formula mass of one mole of ionic compound<br>" + NA + " = Avogadro’s constant") +
               p("Given that potassium iodide has an edge length of 705 pm and there are four ions in one cubic unit cell, calculate the "
                 "density of potassium iodide in g " + "cm" + sup(M + "3") + ".") +
               p("1 pm = 10" + sup(M + "10") + " cm " + mk(2))),
    ("(a)(ii)", p("Potassium iodide can be synthesised by heating iodine with concentrated potassium hydroxide. Besides potassium "
                  "iodide, potassium iodate(" + V5 + "), KIO" + sub(3) + ", and water are produced.") +
                p("Construct a balanced equation for this reaction. State the type of reaction. " + mk(2))),
    ("(a)(iii)", p("Iodine is known to sublime easily. A mass of 1.00 g of " + I2 + " solid was placed into a gas syringe at 79 " +
                   sup("o") + "C. The volume of iodine gas collected was 67 " + CM3 + ". The temperature was kept constant at 79 " +
                   sup("o") + "C and the pressure was 1 bar.") + p("Calculate the percentage of iodine that sublimed. " + mk(2))),
    ("(a)(iv)", p("Predict the colour of the solution that would be observed when the following pairs of solutions are mixed.") +
                ul("KI(aq) is added to " + CL2 + "(aq),", "KC" + L + "(aq) is added to " + I2 + "(aq).") +
                p("Write equations for any reactions that occur. Explain your answer using " + ES + " values from the " +
                  T("Data Booklet") + ". " + mk(2))),
    ("(b)", p("Potassium iodide is a common additive used to “iodise” salt, so as to prevent iodine deficiency in humans. However, when "
              "the iodised salts are exposed to air, oxidation of iodide ion occurs to cause a loss in iodine content. The equation for "
              "this reaction is as shown.") +
            ceqn("4KI(s) + 2" + CO2 + "(g) + " + O2 + "(g) → 2K" + sub(2) + "CO" + sub(3) + "(s) + 2" + I2 + "(s)")),
    ("(b)(i)", p("Suggest the appearance of an aged sample of iodised salt after exposure to moist air for some time. " + mk(1))),
    ("(b)(ii)", p("Potassium carbonate decomposes on strong heating in a similar manner to calcium carbonate.") +
                p("Suggest why very high temperatures are needed for the thermal decomposition of potassium carbonate. " + mk(2))),
    ("(b)(iii)", p("To prevent the loss of iodine by oxidation, potassium iodate, KIO" + sub(3) + ", is used to iodise some salts. " +
                   IO3M + " is resonance stabilised. Fig. 5.2 shows the resonance structures of " + IO3M + ".") + FIG + cap("Fig. 5.2") +
                 p("Draw the third resonance structure of " + IO3M + ". Hence, explain why " + IO3M + " is resonance stabilised. " + mk(2))),
    ("(c)", p("KI is used as a source of " + IM + " in organic synthesis.") + p("An example of this is shown in Fig. 5.3.") +
            FIG + cap("Fig. 5.3")),
    ("(c)(i)", p("For step 1, state the reagents and conditions, as well as the type of reaction. " + mk(1))),
    ("(c)(ii)", p("Step 2 occurs in two stages.") +
                table(tr(td("Stage&nbsp;I:"), td("NaNO" + sub(2) + " and " + HCL + " react to form HNO" + sub(2) + " and a salt.")),
                      tr(td("Stage&nbsp;II:"), td("HNO" + sub(2) + " reacts with phenylamine, " + C6H5 + "NH" + sub(2) + " and H" + sup("+") +
                                                  " to produce compound " + X("G") + ", " + C6H5 + "N" + sub(2) + sup("+") + " and water."))) +
                p("Write the equations for stage I and for stage II. " + mk(2))),
    ("(c)(iii)", p(IM + " from KI reacts with " + X("G") + " in step 3 via the S" + sub("N") + "2 mechanism.") +
                 p("Complete the mechanism for step 3 by adding curly arrows on Fig. 5.3. " + mk(1)),
     p("Step 3 does not happen via S" + sub("N") + "1 mechanism because the resulting carbocation shown in Fig. 5.4 is not stable.") +
     FIG + cap("Fig. 5.4")),
    ("(c)(iv)", p("Suggest the type of hybridisation of the positively charged carbon. " + mk(1))),
    ("(c)(v)", p("With reference to the carbocation in Fig. 5.4, draw a labelled diagram to show how the valence hybrid and "
                 "unhybridised orbitals are arranged around the positively charged carbon atom. " + mk(1))),
    ("(c)(vi)", p("With reference to " + b("(c)(v)") + ", suggest whether the hybrid or unhybridised orbital is empty. " + mk(1))),
])

# ---------------------------------------------------------------- Q6
BRM = "Br" + sup(M)
Q[6] = dict(marks=20, intro=[
    p("Glycine, H" + sub(2) + "NCH" + sub(2) + "COOH, is the simplest amino acid that exists."),
], parts=[
    ("(a)", p("Glycine exists as a zwitterion at pH 6.2.")),
    ("(a)(i)", p("State what is meant by the term " + T("zwitterion") + ". " + mk(1))),
    ("(a)(ii)", p("Draw the structure of the predominant species of glycine at pH 12.0. " + mk(1))),
    ("(a)(iii)", p("A molecule of glycine can react with a molecule of aspartic acid to form two dipeptides.") + FIG + cap("aspartic acid") +
                 p("Draw the structures of these dipeptides. The peptide bond formed in each dipeptide should be shown displayed. " + mk(2))),
    ("(a)(iv)", p("The melting points of glycine and aspartic acid are shown in Table 6.1.") + cap("Table 6.1") +
                table(tr(th("compound"), th("melting point/" + sup("o") + "C")), tr(td("glycine"), td("233")),
                      tr(td("aspartic acid"), td("270"))) +
                p("Explain, in terms of structure and bonding, the similarity in melting points of glycine and aspartic acid. " + mk(1))),
    ("(b)", p("Fig. 6.1 shows two syntheses starting with glycine.") + FIG + cap("Fig. 6.1")),
    ("(b)(i)", p("For reactions 1 and 2, state the type of reaction and the reagents and conditions needed. " + mk(2))),
    ("(b)(ii)", p("Draw the structure of compound " + X("J") + ". " + mk(1))),
    ("(b)(iii)", p("A student proposed the reaction of benzamide, " + C6H5 + "CONH" + sub(2) + ", with chloroethanoic acid to form "
                   "compound " + X("K") + ".") + p("Explain why this synthesis cannot work. " + mk(1))),
    ("(b)(iv)", cap("Table 6.2") +
                table(tr(th("compound"), th("p" + KA)), tr(td("chloroethanoic acid"), td("2.9")),
                      tr(td("3-chloropropanoic acid"), td("4.0"))) +
                p("Suggest a reason why the p" + KA + " of 3-chloropropanoic acid is higher than the p" + KA +
                  " of chloroethanoic acid. " + mk(2))),
    ("(c)", p("Phosphorus tribromide, " + PBR3 + ", is commonly used in the laboratory to convert alcohols into bromoalkanes. In the "
              "first step of this reaction, it involves the alcohol attacking phosphorus in phosphorus tribromide with its lone pair of "
              "electrons on the oxygen atom, resulting in the formation of a " + BRM + " leaving group.")),
    ("(c)(i)", p("Phenol does not react with " + PBR3 + ".") +
               p("Suggest why there is no reaction between these two compounds. " + mk(1)),
     p("The reagent used in reaction 3 of Fig. 6.1 can be produced from the reaction of butane-1,4-diol with " + PBR3 + ".<br>"
       "The mechanism for the reaction between butane-1,4-diol and " + PBR3 + " is shown in Fig. 6.2.") + FIG + cap("Fig. 6.2")),
    ("(c)(ii)", p("Draw a labelled diagram to show the significant force of attraction between butane-1,4-diol and a water molecule. "
                  "Include the name of the attraction in your diagram. " + mk(2))),
    ("(c)(iii)", p("Complete the mechanism for step 2 on Fig. 6.2 by adding a lone pair and curly arrows. " + mk(2))),
    ("(c)(iv)", p("The reaction in Fig. 6.2 must be done in anhydrous conditions. Otherwise, " + PBR3 + " will react readily with water "
                  "to give H" + sub(3) + "PO" + sub(3) + " and HBr. When this happens, H" + sub(3) + "PO" + sub(3) + " is collected and "
                  "used as a substrate for yeast to metabolise. During the metabolism, condensation takes place to form a compound with "
                  "molecular formula, H" + sub(3) + "P" + sub(3) + "O" + sub(6) + ".") +
                p("Suggest a structure for this compound. " + mk(1))),
    ("(c)(v)", p("Describe and explain the trend in the thermal stability of the hydrogen halides " + HCL + ", HBr and HI. Include an "
                 "equation for the thermal decomposition of hydrogen halides, HX, in your answer. " + mk(3))),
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
    (2, "(a)(iv)"): "BeCO3 carbonate Be2+ O2- CO2",
    (2, "(c)"): "pH 2.59 Volume of KOH / cm3 titration curve",
    (3, "(a)"): "Impure copper Pure Cu CuSO4(aq)",
    (3, "(b)(v)"): "en cis isomer trans isomer",
    (4, "(a)"): "ethylbenzene SOBr2 FeBr3 HBr",
    (5, "(b)(iii)"): "IO3- third resonance structure",
    (5, "(c)"): "nitrobenzene step 1 phenylamine NaNO2 and HCl step 2 G diazonium I- step 3 iodobenzene N2",
    (5, "(c)(iii)"): "SN1 N2 phenyl cation",
    (6, "(b)"): "glycine reaction 1 reaction 2 reaction 3 BrCH2CH2CH2CH2Br heat under pressure C6H11NO2 J K",
    (6, "(c)(i)"): "HO(CH2)4OH PBr3 step 1 step 2 Br(CH2)4Br multiple steps",
}
TAIL_SLOT = {(5, "(c)(iii)"): "c2", (6, "(c)(i)"): "c"}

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
    assert "√" not in html
    o = 1
    blocks = [(None, "".join(d["intro"]), None)]
    for l, h, t in parts:
        blocks.append((l, h, None))
        if t:
            blocks.append((l, t, TAIL_SLOT.get((n, l))))
    seen = {}
    for label, h, override in blocks:
        if INLINE_EN in h:                  # inline image comes before that part's block figure in DOM order
            plan.append({"question": n, "part": label, "slot": "bv", "ordinal": o, "kind": "inline",
                         "storage_path": "SAJC_H2_P3_Q3_bv_2024.png"})
            seen["bv"] = 1
            o += 1
        for k in range(h.count(FIG)):
            if override:
                slot = override + ("" if k == 0 else str(k + 1))
            else:
                slot = "bv2" if (n, label) == (3, "(b)(v)") else slot_for(label, k)
            seen[slot] = seen.get(slot, 0) + 1
            assert seen[slot] == 1, ("duplicate slot", n, slot)
            plan.append({"question": n, "part": label, "slot": slot, "ordinal": o, "kind": "block",
                         "storage_path": "%s_%s_%s_Q%d_%s_%d.png" % (SCHOOL, LEVEL, PAPER, n, slot, YEAR)})
            o += 1
    nph = html.count('class="fig"'); nas = sum(1 for a in plan if a["question"] == n and a["kind"] == "block")
    assert nph == nas, (n, nph, nas)
(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks,", len(plan), "assets")
for a in plan: print("  Q%d %-6s ord %d  %s" % (a["question"], a["slot"], a["ordinal"], a["storage_path"]))
