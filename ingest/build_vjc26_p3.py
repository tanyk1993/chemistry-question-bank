"""Hand transcription of VJC 2026 H2 Prelim Paper 3 (9476/03, 14 Sept 2026; Section A Q1-Q3 = 55 marks, Section B answer ONE of
Q4/Q5 = 20 marks, 75 as sat; 95 as ingested because both Section B questions are loaded) -> questions.json + asset_plan.json.
Typed from the school's Word file ("Ans": the question paper with the mark scheme overlaid in blue / red) and its Word-exported
PDF. Same output contract as build_vjc26_p2.py, i.e. what gen_parts_migration.py reads.
Run from the repo root:  python3 ingest/build_vjc26_p3.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school VJC --year 2026 --paper 3 --level H2 --skip-assets=false

QUESTIONS ONLY (this stage). The answers, the worked solutions and the tags are NOT touched here.

Conventions (claude/style-guide.md; same as build_vjc26_p2.py):
  * stem = intro blocks, then one div.qpart per part that has text of its own; a bare label that only introduces sub-parts
    is dropped (1(e), 3 has none);
  * [n] is a span.mk written at the end of the instruction sentence (the paper prints it at the right margin of the last
    answer line);
  * every figure is a block <div class="fig"> placeholder, caption typed as a centred bold p.c; a structure's own name label
    (compound L, compound M, 2-methylpentanedioic acid, "3-bromo-2,2-dimethylpropan-1-ol" ...) is inside the snip;
  * Tables 1.1, 4.1, 4.2 and the Q5(b) data table are typed; the empty answer boxes (3(b)(iii) structures A-F, 3(c)(i)
    structures H and K) are typed as tables with blank cells and the printed letters under them;
  * answer lines are NOT reproduced; a printed answer TEMPLATE is (Q4(d)(i): "step 1: ... -> ..." with the printed N2O kept);
  * asset slot = part label without brackets ('a', 'd', 'b', 'c'); a figure printed between a part's label and its first
    sub-part belongs to that part.

MARKS. Every part mark is printed at the right margin: Q1 19, Q2 13, Q3 23, Q4 20, Q5 20 (cover sheet: Section A 19/13/23,
Section B 20/20), asserted per question below.

NOT a question figure (the school's ANSWER drawn / typed in blue): everything blue in the answer spaces, including the
2(c)(ii) equation, the 2(d) structures, the 3(b)(iii) and 3(c)(i) structures, the 4(b)(i) energy cycle, the 4(c)(ii) and
5(a)(ii) mechanisms.

Typographic normalisation (declared; veto-able): the spaced en dash the school types in a minus / negative exponent
("–36.2", "10–10", "dm–3", "[CuCl2]–", "I–") is written with U+2212; "oC" / "o" for degree and standard state is written "°C"
and the standard-state sign (E⦵); the school's "∆" is the Greek capital delta; element l is the house `<i class="el">l</i>`;
the Times New Roman runs in the source (oxidation-state numerals "(II)", "(VI)", the element I of iodate / iodide) carry the
upright `sr` mark; "Ni(IO3)2" etc. likewise.
School slips corrected in the question text (user: "correct the grammar and spelling errors", 2026-11-30): Q1(b)(i) "behavior" to
"behaviour"; Q4(a)(ii) "each of the temperature" to "temperatures"; Q4(b)(iii) "Under the conditions, used no other reduction
reaction occurs" to "Under the conditions used, no other reduction reaction occurs"; Q4(c)(i) "balance equation" to "balanced
equation"; Q5(b) the state symbol of water in the iodate equation "3H2O(aq)" to "3H2O(l)". Left as printed: Q5(c)(v) "the E_cell"
is typed with the standard-state sign (as the school's "Eocell").
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "VJC", "H2", "P3", 2026
FIG = '<div class="fig">figure</div>'
M = "−"                              # minus sign U+2212
def sub(s): return "<sub>%s</sub>" % s
def sup(s): return "<sup>%s</sup>" % s
def i(s): return "<i>%s</i>" % s
def b(s): return "<b>%s</b>" % s
def sr(s): return '<span class="sr">%s</span>' % s
def mk(n): return '<span class="mk">[%d]</span>' % n
def p(s): return "<p>%s</p>" % s
def c(s): return '<p class="c">%s</p>' % s
def ceqn(s): return '<p class="c eqn">%s</p>' % s
def cap(s): return c(b(s))
def th(s, attr=""): return "<th%s>%s</th>" % ((" " + attr) if attr else "", s)
def td(s, style=""): return ("<td%s>%s</td>" % (' style="%s"' % style if style else "", s))
def tr(*cells): return "<tr>%s</tr>" % "".join(cells)
def table(*rows): return '<table class="qt">%s</table>' % "".join(rows)

L = '<i class="el">l</i>'                  # element l
CL = "C" + L
K = i("k")                                # rate constant (lower case)
MDM = "mol dm" + sup(M + "3")
STD = sup('<span class="pl-sym">⦵</span>')
EM = "&emsp;"
DEL = "Δ"
DOTS = "………………"
CM3 = "cm" + sup("3")
EA = i("E") + STD
EQ = "⇌"
BOX = "height:7em"
IO3 = sr("I") + "O" + sub(3) + sup(M)           # iodate ion, upright I
IM = sr("I") + sup(M)                           # iodide ion
I2 = sr("I") + sub(2)
H2O = "H" + sub(2) + "O"
CO2 = "CO" + sub(2)
HALF = '<span class="frac"><span class="fnum">1</span><span class="fden">2</span></span>'
def ion(sym, ch): return sym + sup(ch)

Q = {}   # qn -> dict(marks, intro=[blocks], parts=[(label, html[, tail])])

# ---------------------------------------------------------------- Q1  (19)
CRO4 = "CrO" + sub(4) + sup("2" + M)
CR2O7 = "Cr" + sub(2) + "O" + sub(7) + sup("2" + M)
Q[1] = dict(marks=19, intro=[], parts=[
    ("(a)", p("Sodium to argon are elements in the third period of the Periodic Table.")),
    ("(a)(i)", p("Explain the variation in first ionisation energy of the elements, sodium to argon, across the period. Explain the difference "
                 "in the first ionisation energies between phosphorus and sulfur. " + mk(2))),
    ("(a)(ii)", p("Table 1.1 shows the melting points of silicon, phosphorus and sulfur.") +
                cap("Table 1.1") +
                table(tr(th("element"), th("melting point / °C")),
                      tr(td("silicon"), td("1414")),
                      tr(td("phosphorus"), td("44")),
                      tr(td("sulfur"), td("115"))) +
                p("Explain the variation of melting points of silicon, phosphorus and sulfur in terms of structure and bonding. " + mk(3))),
    ("(b)", p("A gaseous oxide of a period 3 element, " + b("X") + ", was analysed. 1.92 g of the gas occupied 594 " + CM3 +
              " at 25 °C and 1.0 × 10" + sup("5") + " Pa.")),
    ("(b)(i)", p("State " + b("two") + " properties of a gas necessary for it to approach ideal behaviour. " + mk(2))),
    ("(b)(ii)", p("Using the ideal gas equation, determine the molar mass of the gas and hence deduce the identity of element " + b("X") + ". " + mk(2))),
    ("(c)", p("Compounds containing Cu(" + sr("II") + ") form coloured solutions but those containing Cu(" + sr("I") + ") form colourless solutions.")),
    ("(c)(i)", p("Explain why transition metal complex ions are generally coloured. " + mk(2))),
    ("(c)(ii)", p("Suggest why a solution containing [Cu" + CL + sub(2) + "]" + sup(M) + " is colourless. " + mk(1))),
    ("(d)", p("Barium chromate(" + sr("VI") + "), BaCrO" + sub(4) + ", is sparingly soluble in water while barium dichromate(" + sr("VI") +
              "), BaCr" + sub(2) + "O" + sub(7) + ", is soluble in water.") +
            ceqn("BaCrO" + sub(4) + "(s) " + EQ + " Ba" + sup("2+") + "(aq) + " + CRO4 + "(aq)") +
            p("The solubility product of BaCrO" + sub(4) + " at 25 °C is 1.17 × 10" + sup(M + "10") + " mol" + sup("2") + " dm" + sup(M + "6") +
              ". An excess of solid barium chromate(" + sr("VI") + ") was stirred with 25 " + CM3 + " of 0.500 " + MDM + " Ba(NO" + sub(3) + ")" + sub(2) +
              " until equilibrium was established.")),
    ("(d)(i)", p("Write the expression for the solubility product of BaCrO" + sub(4) + ". " + mk(1))),
    ("(d)(ii)", p("Calculate the concentration of " + CRO4 + " in the resulting solution. " + mk(1)),
     p("When acid is added to aqueous chromate(" + sr("VI") + "), " + CRO4 + ", the solution changes colour from yellow to orange, and the following "
       "equilibrium 1.1 is established.") +
     p("equilibrium 1.1" + EM + "2" + CRO4 + "(aq) + 2H" + sup("+") + "(aq) " + EQ + " " + CR2O7 + "(aq) + " + H2O + "(l)") +
     p(EM + EM + EM + EM + EM + EM + EM + EM + EM + EM + EM + "yellow" + EM + EM + EM + EM + EM + EM + EM + EM + EM + EM + "orange")),
    ("(d)(iii)", p("What would be observed when aqueous sodium hydroxide is added to acidified " + CR2O7 + "(aq)? Explain your answer. " + mk(2))),
    ("(e)(i)", p("When hydrogen peroxide is added to acidified dichromate(" + sr("VI") + "), " + CR2O7 + ", effervescence of oxygen gas is observed and the "
                 "solution turns green.") +
               p("Write an equation for the reaction taking place. " + mk(1))),
    ("(e)(ii)", p("On adding NaOH(aq) to the green solution in " + b("(e)(i)") + ", a grey-green precipitate is initially formed.") +
                p("Write an equation for the reaction taking place. " + mk(1))),
    ("(e)(iii)", p("On adding excess NaOH(aq), the grey-green precipitate in " + b("(e)(ii)") + " dissolves to form a dark green solution.") +
                 p("State the name for the type of reaction taking place. " + mk(1))),
])

# ---------------------------------------------------------------- Q2  (13)
Q[2] = dict(marks=13, intro=[], parts=[
    ("(a)", p("Compound " + b("L") + " has the structure shown below.") + FIG),
    ("(a)(i)", p("Name all the functional groups in " + b("L") + ". " + mk(1))),
    ("(a)(ii)", p("State the number of stereoisomers in " + b("L") + ". " + mk(1))),
    ("(a)(iii)", p("Explain why different stereoisomers of " + b("L") + " may exhibit different biological properties. " + mk(1))),
    ("(b)", p("Describe the relative basicities of ethylamine and ethanamide. Explain your answer. " + mk(3))),
    ("(c)", p("An excess of Br" + sub(2) + "(aq) is added to separate samples of phenylamine and benzene. Phenylamine reacts readily with Br" + sub(2) +
              "(aq) but benzene does not react with Br" + sub(2) + "(aq).")),
    ("(c)(i)", p("Explain why Br" + sub(2) + "(aq) reacts with phenylamine but not with benzene. " + mk(1))),
    ("(c)(ii)", p("Write an equation for the reaction between phenylamine and Br" + sub(2) + "(aq). " + mk(1))),
    ("(d)", p("The structure of compound " + b("M") + " is shown below.") + FIG +
            p("When compound " + b("M") + " is heated with an excess of NaOH(aq), compound " + b("N") + ", C" + sub(3) + "H" + sub(5) + "O" + sub(3) +
              "Na is formed.")),
    ("(d)(i)", p("Draw the structure of " + b("N") + ". " + mk(1))),
    ("(d)(ii)", p("Write an equation for the reaction. " + mk(1)),
     p("When " + b("N") + " is acidified, the compound formed, C" + sub(3) + "H" + sub(6) + "O" + sub(3) + ", is the only monomer needed to form a polymer.")),
    ("(d)(iii)", p("What do you understand by " + i("polymer") + "? " + mk(1))),
    ("(d)(iv)", p("Draw a section of the polymer chain, showing " + b("two") + " repeat units in your answer. " + mk(1))),
    ("(d)(v)", p("The polymer is commonly used as threads in surgical stitches, which do not need to be removed after the wound has healed.") +
               p("Suggest why this polymer is suitable for this application. " + mk(1))),
])

# ---------------------------------------------------------------- Q3  (23)
def BOXROW(*labels):
    """An empty answer box with its printed letter under it; equal column widths (the label length must not size the column)."""
    w = "width:%d%%" % (100 // len(labels))
    return tr(*[td("", BOX + ";" + w) for _ in labels]) + tr(*[td(x, w) for x in labels])
Q[3] = dict(marks=23, intro=[], parts=[
    ("(a)", p("Describe the difference in reactivity between chlorobenzene and chloroethane with aqueous sodium hydroxide. Explain your answer. " + mk(3))),
    ("(b)", p("The Baeyer-Villiger oxidation reaction forms an ester from a ketone with a peroxyacid. An example is shown in equation 1 using "
              "peroxyethanoic acid, CH" + sub(3) + "CO" + sub(3) + "H.") +
            p("equation 1:" + EM + "RCOR′ + CH" + sub(3) + "CO" + sub(3) + "H → RCO" + sub(2) + "R′ + CH" + sub(3) + "CO" + sub(2) + "H") +
            p("Ketone " + b("A") + " has the molecular formula C" + sub(7) + "H" + sub(12) + "O and does not possess a plane of symmetry. When treated in "
              "this way, ester " + b("B") + ", C" + sub(7) + "H" + sub(12) + "O" + sub(2) + " was formed. Treatment of " + b("B") + " with hot HC" + L +
              "(aq) produced compound " + b("C") + ", C" + sub(7) + "H" + sub(14) + "O" + sub(3) + ".") +
            p("Compound " + b("C") + " gave a yellow precipitate when warmed with alkaline aqueous iodine and upon acidification, "
              "2-methylpentanedioic acid was formed.") + FIG +
            p("Compound " + b("C") + " produced three different alkenes, " + b("D") + ", " + b("E") + " and " + b("F") + " when heated with concentrated H" +
              sub(3) + "PO" + sub(4) + ". " + b("E") + " and " + b("F") + " are " + i("cis-trans") + " isomers.")),
    ("(b)(i)", p("Explain how " + i("cis-trans") + " isomerism arises in alkenes. " + mk(1))),
    ("(b)(ii)", p("State the type of reaction when compound " + b("C") + " is heated with concentrated H" + sub(3) + "PO" + sub(4) + ". " + mk(1))),
    ("(b)(iii)", p("Suggest structures for compounds " + b("A") + ", " + b("B") + ", " + b("C") + ", " + b("D") + ", " + b("E") + " and " + b("F") + ". " + mk(6)) +
                 table(BOXROW(b("A"), b("B"), b("C")), BOXROW(b("D"), b("E") + " (" + i("cis") + " isomer)", b("F") + " (" + i("trans") + " isomer)"))),
    ("(c)", p("Compound " + b("G") + " can be made from 3-bromo-2,2-dimethylpropan-1-ol by a four-step synthesis, via a key intermediate " + b("J") +
              " as shown in Fig. 3.1.") + FIG + cap("Fig. 3.1")),
    ("(c)(i)", p("Suggest structures for compounds " + b("H") + " and " + b("K") + ". " + mk(2)) + table(BOXROW(b("H"), b("K")))),
    ("(c)(ii)", p("Suggest reagents and conditions for steps 1, 2, 3 and 4 in Fig. 3.1. " + mk(4))),
    ("(c)(iii)", p("Write an equation for the reaction between " + b("J") + " and 2,4-dinitrophenylhydrazine. " + mk(1))),
    ("(c)(iv)", p("Suggest a chemical test which is able to distinguish between 2-chloroethanol, HOCH" + sub(2) + "CH" + sub(2) + "C" + L +
                  ", and 3-bromo-2,2-dimethylpropan-1-ol. Give the reagents and conditions, and the expected observations. " + mk(2)),
     p("Compound " + b("J") + " can be reduced by H" + sub(2) + "(g) in the presence of Ni catalyst.")),
    ("(c)(v)", p("Draw the structure of the product formed. " + mk(1))),
    ("(c)(vi)", p("Describe the mode of action of Ni catalyst for this reaction. " + mk(2))),
])

# ---------------------------------------------------------------- Q4  (20)  Section B
FE2O3 = "Fe" + sub(2) + "O" + sub(3)
DHF = DEL + i("H") + sub("f")
Q[4] = dict(marks=20, intro=[], parts=[
    ("(a)", p("Fig 4.1 shows how the entropy, " + i("S") + ", of a pure substance changes with temperature " + i("T") + ".") + FIG + cap("Fig 4.1")),
    ("(a)(i)", p("Define the term " + i("entropy") + ". " + mk(1))),
    ("(a)(ii)", p("Identify the process occurring at each of the temperatures, " + i("T") + sub(1) + " and " + i("T") + sub(2) + ". " + mk(1))),
    ("(a)(iii)", p("Explain why the entropy change at " + i("T") + sub(2) + " is greater than the entropy change at " + i("T") + sub(1) + ". " + mk(1)),
     p("Iron(" + sr("III") + ") oxide can be reduced by carbon monoxide at 450 °C as shown below.") +
     ceqn(FE2O3 + "(s) + 3CO(g) → 2Fe(s) + 3" + CO2 + "(g)" + EM + EM + DEL + i("G") + " = " + M + "36.2 kJ mol" + sup(M + "1")) +
     p("Table 4.1 shows the enthalpy change of formation and entropy for some substances.") +
     cap("Table 4.1") +
     table(tr(th(""), th(FE2O3 + "(s)"), th("CO(g)"), th("Fe(s)"), th(CO2 + "(g)")),
           tr(td(DHF + " / kJ mol" + sup(M + "1")), td(M + "824.2"), td(M + "110.5"), td("0.0"), td("To be calculated")),
           tr(td(i("S") + " / J K" + sup(M + "1") + " mol" + sup(M + "1")), td("87.4"), td("197.8"), td("27.3"), td("213.8"))) +
     p("The entropy change of a reaction can be determined by the following formula.") +
     ceqn(DEL + i("S") + sub("r") + " = Σ" + i("S") + "(products) " + M + " Σ" + i("S") + "(reactants)")),
    ("(a)(iv)", p("Use the data in Table 4.1 and the information above to calculate the enthalpy change of formation of carbon dioxide at 450 °C. " + mk(3))),
    ("(a)(v)", p("Iron(" + sr("II") + ") oxide can also be reduced to iron by carbon monoxide as shown.") +
               ceqn("FeO(s) + CO(g) → Fe(s) + " + CO2 + "(g)") +
               ceqn(DEL + i("H") + " = " + M + "11.1 kJ mol" + sup(M + "1") + EM + EM + DEL + i("S") + " = " + M + "15.2 J K" + sup(M + "1") + " mol" + sup(M + "1")) +
               p("State the effect of increasing temperature on the spontaneity of this reaction. Explain your answer. " + mk(2))),
    ("(b)", p("Table 4.2 shows various energy changes.") +
            cap("Table 4.2") +
            table(tr(th("energy change"), th("value / kJ mol" + sup(M + "1"))),
                  tr(td("lattice energy of Co" + CL + sub(2)), td(M + "2957")),
                  tr(td("enthalpy change of hydration of Co" + sup("2+")), td(M + "1926")),
                  tr(td("enthalpy change of hydration of " + CL + sup(M)), td(M + "505")))),
    ("(b)(i)", p("Use data from Table 4.2 to calculate the enthalpy change of solution, " + DEL + i("H") + sub("sol") + ", for Co" + CL + sub(2) +
                 "(s).") +
               p("It may be helpful to draw a labelled energy cycle. Show your working. " + mk(2))),
    ("(b)(ii)", p("Suggest the products formed at the anode and the cathode when Co" + CL + sub(2) + "(aq) is electrolysed using inert electrodes. " + mk(1))),
    ("(b)(iii)", p("A molten Co" + sup("2+") + " salt is electrolysed using a current of 0.50 A. 0.547 g of cobalt metal forms at the cathode. Under the "
                   "conditions used, no other reduction reaction occurs at the cathode.") +
                 p("Calculate the time, in minutes, for which the current flows to produce this mass of cobalt. Give your answer to three significant "
                   "figures. " + mk(2))),
    ("(c)", p("Acyl chloride, RCO" + CL + ", reacts readily with H" + sub(2) + "O. This reaction occurs in three steps.") +
            p("Step 1: It involves a nucleophilic attack between acyl chloride and water.") +
            p("Step 2: Elimination reaction occurs with the formation of a chloride ion.") +
            p("Step 3: Deprotonation occurs to form the products.")),
    ("(c)(i)", p("Write a balanced equation for the reaction between CH" + sub(3) + "CO" + CL + " and H" + sub(2) + "O. " + mk(1))),
    ("(c)(ii)", p("Suggest a mechanism for the reaction between CH" + sub(3) + "CO" + CL + " and H" + sub(2) + "O. Include all relevant lone pairs of electrons, "
                  "curly arrows, charges and dipoles. " + mk(3))),
    ("(d)", p("Nitrogen monoxide reacts with hydrogen as shown below.") +
            ceqn("2NO + 2H" + sub(2) + " → N" + sub(2) + " + 2H" + sub(2) + "O") +
            p("The rate equation for the above reaction is") +
            ceqn("rate = " + K + "[H" + sub(2) + "][NO]" + sup("2"))),
    ("(d)(i)", p("Suggest equations for the three steps of the reaction mechanism for this reaction. Each step involves a reaction between two molecules. " + mk(2)) +
               p("step 1:" + EM + DOTS + " → " + DOTS) +
               p("step 2:" + EM + DOTS + " + " + DOTS + " → N" + sub(2) + "O + " + DOTS) +
               p("step 3:" + EM + "N" + sub(2) + "O + " + DOTS + " → " + DOTS + " + " + DOTS)),
    ("(d)(ii)", p("Suggest the role of N" + sub(2) + "O in this mechanism. Explain your reasoning. " + mk(1))),
])

# ---------------------------------------------------------------- Q5  (20)  Section B
HPLUS = "H" + sup("+")
Q[5] = dict(marks=20, intro=[], parts=[
    ("(a)", p("Halogenoalkanes can react with aqueous sodium hydroxide to produce alcohols.") +
            p("A sample that contains one enantiomer of 2-bromobutane reacts completely with NaOH(aq) to produce only one enantiomer of butan-2-ol.")),
    ("(a)(i)", p("Name the mechanism for this reaction. " + mk(1))),
    ("(a)(ii)", p("Write the mechanism for this reaction. Use curly arrows to show the movement of electrons and include relevant dipoles. Show the "
                  "stereochemistry clearly in your answer. " + mk(3))),
    ("(b)", p("Iodate ions react with iodide ions in acid conditions as shown below.") +
            ceqn(IO3 + "(aq) + 5" + IM + "(aq) + 6" + HPLUS + "(aq) → 3" + I2 + "(aq) + 3" + H2O + "(l)") +
            p("The rate equation for this reaction is shown.") +
            ceqn("rate = " + K + "[" + IO3 + "][" + IM + "][" + HPLUS + "]" + sup("2")) +
            p("Three experiments were carried out. The initial concentrations are shown below.") +
            table(tr(th("experiment"), th("[" + IO3 + "] / " + MDM), th("[" + IM + "] / " + MDM), th("[" + HPLUS + "] / " + MDM)),
                  tr(td("1"), td("0.500"), td("1.00 × 10" + sup(M + "3")), td("0.100")),
                  tr(td("2"), td("0.500"), td("1.00 × 10" + sup(M + "3")), td("0.200")),
                  tr(td("3"), td("0.500"), td("1.00 × 10" + sup(M + "3")), td("1.00 × 10" + sup(M + "3")))) +
            p("The initial rate for experiment 1 is 0.0210 " + MDM + " s" + sup(M + "1") + ".")),
    ("(b)(i)", p("Describe the roles of " + IO3 + " and " + IM + " when they are added together in acid conditions. Explain your answer in terms of "
                 "electron transfer. " + mk(2))),
    ("(b)(ii)", p("Calculate the rate constant, " + K + ". State its units. " + mk(2))),
    ("(b)(iii)", p("Show clearly with working that the half-life for experiment 1 is 0.0330 s. " + mk(2))),
    ("(b)(iv)", p("State how the half-life in experiment 2 is when compared to that in experiment 1. " + mk(1))),
    ("(b)(v)", p("Explain why the half-life in experiment 3 is not constant. " + mk(1))),
    ("(c)", p("An electrochemical cell is set up as shown in Fig 5.1.") + FIG + cap("Fig 5.1") +
            p("The relevant standard electrode potentials, " + EA + ", for this electrochemical cell are shown.") +
            p(IO3 + "(aq) + 6" + HPLUS + "(aq) + 5e" + sup(M) + " " + EQ + " " + HALF + I2 + "(aq) + 3" + H2O + "(l)" + EM + EM + EA + " = +1.19 V") +
            p("Cu" + sup("2+") + "(aq) + 2e" + sup(M) + " " + EQ + " Cu(s)" + EM + EM + EM + EM + EM + EM + EM + EM + EM + EM + EM + EM + EA + " = +0.34 V")),
    ("(c)(i)", p("State which electrode, Cu or Pt, is the positive electrode. " + mk(1))),
    ("(c)(ii)", p("Use this information to calculate the value of " + EA + sub("cell") + ". " + mk(1))),
    ("(c)(iii)", p("Write a balanced equation for the reaction taking place in the cell. " + mk(1))),
    ("(c)(iv)", p("Determine the standard Gibbs free energy change for the reaction in " + b("(c)(iii)") + ". " + mk(2))),
    ("(c)(v)", p("The solubility of Ni(" + sr("I") + "O" + sub(3) + ")" + sub(2) + " is 2.30 × 10" + sup(M + "2") + " " + MDM + " at 298 K.") +
               p("Suggest how the measured " + i("E") + sub("cell") + " of this cell compares to the " + EA + sub("cell") +
                 " under standard conditions. Explain your answer. " + mk(1))),
    ("(c)(vi)", p("Suggest how the mass of Ni(" + sr("I") + "O" + sub(3) + ")" + sub(2) + "(s) changes in the " + IO3 + "|" + I2 +
                  " half-cell when the current starts to flow. Explain your answer. " + mk(2))),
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
    h = re.sub(r"(\d) (?=(?:°C|K\b|g\b|kg\b|kPa\b|bar\b|atm\b|cm<sup>|dm<sup>|mol\b|kJ\b|J\b|nm\b|ppm\b|mg\b|V\b|A\b|h\b|Pa\b|s\b))", r"\1" + NB, h)
    h = re.sub(r"\b(mol|kJ|kg) (?=(?:dm|mol|kg)\b)", r"\1" + NB, h)
    h = re.sub(r"</sup> (?=(?:atm|dm|mol)\b)", "</sup>" + NB, h)
    h = re.sub(r"</sup> (?=(?:K|s)<sup>)", "</sup>" + NB, h)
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
    h = h.replace("&emsp;", " ").replace("&nbsp;", " ")
    return re.sub(r"\s+", " ", h).strip()

# Names printed in a snipped figure that content_text should still carry (search only).
EXTRA_TEXT = {(2, "(a)"): "compound L CN O N H OH",
              (2, "(d)"): "compound M HO O Br",
              (3, "(b)"): "2-methylpentanedioic acid HO O O OH",
              (3, "(c)"): "step 1 step 2 step 3 step 4 H J K 3-bromo-2,2-dimethylpropan-1-ol compound G Br OH NC O HO OH",
              (4, "(a)"): "entropy, S temperature, T T1 T2",
              (5, "(c)"): "voltmeter V Cu(s) CuCl2(aq) Pt(s) Ni(IO3)2(aq) and I2(aq) Ni(IO3)2(s)"}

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
        for k in range(h.count(FIG)):
            slot = slot_for(label, k)
            plan.append({"question": n, "part": label, "slot": slot, "ordinal": o, "kind": "block",
                         "storage_path": "%s_%s_%s_Q%d_%s_%d.png" % (SCHOOL, LEVEL, PAPER, n, slot, YEAR)})
            o += 1
    nph = html.count('class="fig"'); nas = sum(1 for a in plan if a["question"] == n)
    assert nph == nas, (n, nph, nas)
assert [r["marks"] for r in rows] == [19, 13, 23, 20, 20]
assert sum(r["marks"] for r in rows) == 95
(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks,", len(plan), "assets,",
      sum(len(r["parts"]) for r in rows), "labelled parts")
for a in plan: print("  Q%d %-6s ord %d  %s" % (a["question"], a["slot"], a["ordinal"], a["storage_path"]))
