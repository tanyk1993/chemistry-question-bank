"""Hand transcription of MI 2024 H2 Prelim Paper 3 (9729/03, Millennia Institute, 13 Sep 2024; Section A Q1-Q3 = 60 marks,
Section B answer ONE of Q4/Q5 = 20 marks, 80 as sat; 100 as ingested because both Section B questions are loaded, as SAJC 2026 P3)
-> questions.json + asset_plan.json. Typed from the school's Word file and the Word-exported PDF (QP with the school's answers
typed in, as MI 2024 P2). Same output contract as build_mi24_p2.py, i.e. what gen_parts_migration.py reads.
Run from the repo root:  python3 ingest/build_mi24_p3.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school MI --year 2024 --paper 3 --level H2 --skip-assets=false

QUESTION TEXT ONLY. Only the black (colour 0) text of the PDF is question text (blue 0000FF / 0000CC = answers, red = marks and
marking notes, green / magenta = working notes). Not typed: every coloured item.

Conventions (claude/style-guide.md; same as build_mi24_p2.py / build_sajc26_p3.py):
  * stem = intro blocks, then one div.qpart per part that has text of its own; a bare label that only introduces sub-parts is a
    lead-in part;
  * [n] is a span.mk written at the end of the instruction sentence that asks for the work (a mark printed beside a figure goes there
    too; 4(b)(i)/(ii) have no text of their own, so the mark follows the figure);
  * every figure is a block <div class="fig"> placeholder, caption typed as a centred bold p.c; a structure's own label is inside the
    snip (buta-1,3-diene, E, F, "preferred intermediate");
  * the 2(e) aldehyde table is typed; answer lines and drawing space are NOT reproduced; the blank rate-concentration axes of
    5(a)(iii) ARE a figure (the candidate sketches on them), with the school's answer lines removed;
  * the generic rate equation of 5(a) is one picture (the bracket holds a skeletal structure); content_text carries it as text;
  * 1(c) indicator colours printed under DPD / DPD2+ are typed as a second centred line (SAJC 2026 P3 Q3 precedent);
  * asset slot = part label without brackets ('b', 'dii', 'aiii'), 'd2' / 'a2' for a second figure in a part;
  * unlabelled text printed between two parts is a tail after the part before it (5(d)(i) -> the sulfate paragraph).
Typography as the other builders: x -> multiplication sign, hyphen / en dash minus -> U+2212, italic element l, italic K / k / Mr,
standard-state sign for E.
School slips corrected (standing "fix grammar/spelling" ruling; veto-able):
  1(a)(ii) label "ii)" -> "(ii)";  3(a)(iii) "Identify the type of reactions taking place for Steps I-IV" -> "the types of reaction";
  3(b) "1) Cut down ... and to 2) Capture" (mid-sentence capitals) -> "cut" / "capture";  3(c) "The electrolysis set up" -> "set-up";
  4(c) "Hoffman" -> "Hofmann" (both places);  4(c)(ii) "curly arrows in your answers" -> "in your answer".
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "MI", "H2", "P3", 2024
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
K = i("K")
KC = K + sub("c")
KSP = K + sub("sp")
MDM = "mol dm" + sup(M + "3")
STD = sup('<span class="pl-sym">⦵</span>')
EM = "&emsp;"
DBK = i("Data Booklet")
ARR = "→"
EQM = "⇌"
CL = "C" + L
CL2 = CL + sub(2)
CLM = CL + sup(M)
PCL3 = "PC" + L + sub(3)
PCL5 = "PC" + L + sub(5)
PCL6 = "[PC" + L + sub(6) + "]" + sup(M)
NH2CL = "NH" + sub(2) + CL
FE2 = "Fe" + sup("2+"); FE3 = "Fe" + sup("3+")
DPD2 = "DPD" + sup("2+")
CO2 = "CO" + sub(2)
H2O = "H" + sub(2) + "O"
FECO5 = "Fe(CO)" + sub(5)
HFECO4 = "[HFe(CO)" + sub(4) + "]" + sup(M)
H2FECO4 = "H" + sub(2) + "Fe(CO)" + sub(4)
SO4 = "SO" + sub(4) + sup("2" + M)
PBSO4 = "PbSO" + sub(4)
SRSO4 = "SrSO" + sub(4)
LICL = "Li" + CL

Q = {}   # qn -> dict(marks, intro=[blocks], parts=[(label, html[, tail])])

# ---------------------------------------------------------------- Q1  (19)
Q[1] = dict(marks=19, intro=[
    p("The halogens are elements in Group 17 of the Periodic Table. The name “halogen” translates to “salt producer”, due to their "
      "tendency to form salts readily in the presence of Group 1 metals such as sodium.")], parts=[
    ("(a)(i)", p("Citing relevant data values, state and explain the trend of reactivity of the halogens as oxidising agents. " + mk(3))),
    ("(a)(ii)", p("Outline a procedure to demonstrate the relative reactivities of chlorine and bromine, given only the following "
                  "reagents to choose from:") +
                c(CL2 + "(aq)" + EM + EM + CLM + "(aq)" + EM + EM + "Br" + sub(2) + "(aq)" + EM + EM + "Br" + sup(M) + "(aq)") +
                p(mk(2))),
    ("(b)", p("Gaseous " + PCL3 + " and " + PCL5 + " exist in an equilibrium.") +
            c(PCL3 + "(g) + " + CL2 + "(g) " + EQM + " " + PCL5 + "(g)") +
            p("At 250 °C, the " + KC + " for this equilibrium has a value of 26.0.")),
    ("(b)(i)", p("A sample of solid " + PCL5 + " is added into a sealed 2 dm" + sup(3) + " container at 250 °C, and the solid quickly "
                 "sublimes. After equilibrium was established, there was found to be 0.20 mol of " + CL2 + ".") +
               p("Determine the initial mass of solid " + PCL5 + " added. " + mk(4))),
    ("(b)(ii)", p("In a modified experiment, some Na(s) was present in the container initially before addition of solid " + PCL5 +
                  " (all other conditions were kept the same).") +
                p("Explain the effect of this on the position of equilibrium, and the value of " + KC + ". " + mk(3))),
    ("(b)(iii)", p("In the solid state, " + PCL5 + " exists as an ionic solid, with " + PCL6 + " as the anion.") +
                 p("Identify a formula unit of the ionic solid. " + mk(1))),
    ("(b)(iv)", p("Describe how " + PCL5 + " acts as an acid in the formation of " + PCL6 + ", writing an equation to explain your "
                  "answer. " + mk(1))),
    ("(b)(v)", p("Unlike " + PCL5 + ", PI" + sub(5) + " does not exist.") +
               p("Suggest an explanation for why this is the case. " + mk(1))),
    ("(c)", p("A 25.0 cm" + sup(3) + " sample of water contains chlorine, " + CL2 + ", and monochloramine, " + NH2CL + ".") +
            p("The amounts of chlorine and monochloramine in this sample can be analysed using the DPD-FAS titration method, where DPD "
              "serves as the indicator and " + FE2 + " the titrant.") +
            p("The concentration of chlorine is determined first:") +
            p("Step 1:") +
            p("Excess of indicator DPD (colourless) is added to the 25.0 cm" + sup(3) + " sample, turning the indicator magenta and "
              "reducing " + CL2 + ".") +
            c("DPD + " + CL2 + " " + ARR + " " + DPD2 + " + 2" + CLM) +
            c("colourless" + EM + EM + EM + "magenta") +
            p("Step 2:") +
            p("The resultant mixture is then titrated against " + FE2 + ".") +
            c(DPD2 + " + 2" + FE2 + " " + ARR + " DPD + 2" + FE3) +
            p("From the same mixture, the concentration of monochloramine is determined next:") +
            p("Step 3:") +
            p("A small amount of catalyst is added, catalysing the reduction of " + NH2CL + ".") +
            c("DPD + " + NH2CL + " + 2H" + sup("+") + " " + ARR + " " + DPD2 + " + NH" + sub(4) + sup("+") + " + " + CLM) +
            p("Step 4:") +
            p("The resultant mixture is then titrated against " + FE2 + ", same as Step 2.") +
            c(DPD2 + " + 2" + FE2 + " " + ARR + " DPD + 2" + FE3) +
            p("When 0.0010 " + MDM + " of " + FE2 + " was used as the titrant, the titres obtained at the end of Steps 2 and 4 are "
              "15.00 cm" + sup(3) + " and 5.00 cm" + sup(3) + " respectively.")),
    ("(c)(i)", p("Calculate the amount of " + CL2 + " in the 25.0 cm" + sup(3) + " water sample. " + mk(1))),
    ("(c)(ii)", p("Calculate the amount of " + NH2CL + " in the 25.0 cm" + sup(3) + " water sample. " + mk(1))),
    ("(c)(iii)", p("Hence, determine the total concentration of " + CL + " atoms (in g dm" + sup(M + "3") + ") in the water sample. " + mk(2))),
])

# ---------------------------------------------------------------- Q2  (23)
Q[2] = dict(marks=23, intro=[], parts=[
    ("(a)", p("Compound " + b("A") + ", C" + sub(5) + "H" + sub(8) + "O" + sub(2) + ", is neutral. An orange precipitate is observed when "
              "2,4-dinitrophenylhydrazine is added to it, but no precipitate is observed when Fehling’s reagent is added.") +
            p("1 mol of " + b("A") + " reacts with acidified KMnO" + sub(4) + " to produce " + CO2 + " gas and a single organic product " +
              b("X") + ". " + b("A") + " also turns orange acidified K" + sub(2) + "Cr" + sub(2) + "O" + sub(7) + " green, forming another "
              "organic product " + b("Y") + ".") +
            p("Effervescence of a gas that forms a white precipitate when bubbled through aqueous Ca(OH)" + sub(2) + " is observed when "
              "Na" + sub(2) + "CO" + sub(3) + "(s) is separately added to both organic products " + b("X") + " and " + b("Y") + ".") +
            p(b("A") + " also reacts with " + PCL5 + " to form " + b("B") + ", C" + sub(5) + "H" + sub(7) + "O" + CL + ". Addition of HCN "
              "with trace NaOH(aq) to " + b("B") + " results in the formation of " + b("C") + ".") +
            p("Deduce the structures of compounds " + b("A") + "–" + b("C") + ". " + mk(6))),
    ("(b)", p("Suggest a chemical test to distinguish between the following compounds. " + mk(2)) + FIG),
    ("(c)", p("Rank the following compounds in order of increasing acid strength, explaining your answer. " + mk(3)) + FIG),
    ("(d)", p("Double bonds are said to be conjugated when adjacent p-orbitals of one π bond can align with the p-orbitals of another "
              "π bond. Buta-1,3-diene is an example of one such compound with conjugation between its two C=C bonds.") + FIG +
            p("When 1 mol of Br" + sub(2) + " in CC" + L + sub(4) + " is added to 1 mol of buta-1,3-diene, electrophilic addition occurs "
              "and products " + b("E") + " and " + b("F") + " are formed in an approximate ratio of 50:50.") + FIG),
    ("(d)(i)", p("Draw a suitable diagram to illustrate the conjugation of the two C=C bonds in buta-1,3-diene. " + mk(1))),
    ("(d)(ii)", p("Although two carbocation intermediates could have led to the formation of " + b("E") + ", one is preferred over the "
                  "other.") + FIG +
                p("Explain why this intermediate is preferred. " + mk(2))),
    ("(d)(iii)", p("The carbocation intermediate leading to the formation of " + b("F") + " is produced from the same preferred intermediate "
                   "in " + b("(ii)") + ".") +
                 p("By means of suitable curly arrow(s), show the production of the carbocation intermediate leading to the formation of " +
                   b("F") + ". " + mk(1))),
    ("(d)(iv)", p("Draw all the stereoisomers of " + b("E") + ". " + mk(1))),
    ("(d)(v)", p("Draw all the stereoisomers of " + b("F") + ". " + mk(1))),
    ("(e)", p("Aldehydes have different solubilities in water.") +
            table(tr(th("aldehyde"), th("formula"), th("solubility in water")),
                  tr(td("ethanal"), td("CH" + sub(3) + "CHO"), td("very soluble")),
                  tr(td("pentanal"), td("CH" + sub(3) + "(CH" + sub(2) + ")" + sub(3) + "CHO"), td("slightly soluble")))),
    ("(e)(i)", p("By means of a suitable diagram, illustrate why ethanal is very soluble in water. " + mk(2))),
    ("(e)(ii)", p("Explain why pentanal is " + b("slightly") + " soluble in water. " + mk(2))),
    ("(e)(iii)", p("Explain whether the boiling point of ethanal is higher or lower than that of water. " + mk(2))),
])

# ---------------------------------------------------------------- Q3  (18)
STEP = b
Q[3] = dict(marks=18, intro=[], parts=[
    ("(a)", p("Carbon monoxide, CO, is a poisonous, neutral gas that is colourless and odourless. It is also a common ligand in metal "
              "complexes. Iron pentacarbonyl, " + FECO5 + ", is one such example.") +
            p("The reaction scheme below shows some reactions involving " + FECO5 + ".") + FIG),
    ("(a)(i)", p("Determine the oxidation state of the Fe atom in " + FECO5 + ". " + mk(1))),
    ("(a)(ii)", p("The " + HFECO4 + " complex contains a hydride ion, H" + sup(M) + ", and the " + H2FECO4 + " complex contains a H" +
                  sub(2) + " ligand.") +
                p("Given that " + H2FECO4 + " is still a penta-coordinate complex, draw the structure of " + H2FECO4 + ". " + mk(1))),
    ("(a)(iii)", p("Identify the types of reaction taking place for Steps " + STEP("I") + "–" + STEP("IV") + " in the reaction scheme, "
                   "focusing on the iron complex. " + mk(4))),
    ("(b)", p("CO reacts with oxygen to form " + CO2 + ", a known pollutant.") +
            p("To tackle the harmful effects of " + CO2 + " on the environment, two possible approaches are to") +
            p("1) cut down on " + CO2 + " emissions, such as from the burning of fossil fuels, and to") +
            p("2) capture " + CO2 + " from the atmosphere.")),
    ("(b)(i)", p("In some countries, environmentally-friendly electrolysis factories directly utilise electricity generated from windmills "
                 "to carry out the chemical reactions.") +
               p("Identify how energies are changed from one form to another in one such electrolysis factory. " + mk(1)),
     p("To capture " + CO2 + " from the atmosphere, a device called a “humidity-swing” can be used. It consists of a polymeric membrane "
       "with key organic functional groups on the carbon chain.") +
     p("The functional groups, together with " + H2O + " from the atmosphere, enable the reversible collection of " + CO2 + ".")),
    ("(b)(ii)", p("Write an equilibrium equation for the reaction of " + CO2 + " with " + H2O + ". Include state symbols in your answer. " + mk(1))),
    ("(b)(iii)", p("Suggest a possible functional group that enables the collection of " + CO2 + ". " + mk(1))),
    ("(b)(iv)", p("Explain the harmful effects of " + CO2 + " on the environment. " + mk(2))),
    ("(c)", p("A student carries out an electrolysis experiment at home using a high voltage battery as the power source, metal nails as "
              "the electrodes, and dilute sulfuric acid as the electrolyte.") +
            p("The electrolysis set-up is shown in Fig. 3.1.") + FIG + cap("Fig. 3.1") +
            p("The electrode reactions that took place are as follows.") +
            p("At nickel anode:" + EM + EM + "Ni " + ARR + " Ni" + sup("2+") + " + 2e" + sup(M)) +
            p("At copper cathode:" + EM + "2H" + sup("+") + " + 2e" + sup(M) + " " + ARR + " H" + sub(2))),
    ("(c)(i)", p("With reference to relevant electrode reactions from the " + DBK + " for " + b("all") + " species present in the "
                 "electrolysis set-up, explain why the above electrode reactions have taken place preferentially. " + mk(4))),
    ("(c)(ii)", p("Given that the high voltage battery generates an average current of 2 A, determine the amount of H" + sub(2) +
                  " gas produced in one day. " + mk(2))),
    ("(c)(iii)", p("The actual amount of H" + sub(2) + " gas produced in one day from the electrolysis reaction is lower than the value "
                   "calculated in " + b("(ii)") + ".") +
                 p("Suggest a likely reason for this. " + mk(1))),
])

# ---------------------------------------------------------------- Q4  (20)  Section B
Q[4] = dict(marks=20, intro=[], parts=[
    ("(a)", p("A 3-step reaction scheme is as shown.") + FIG +
            p("Identify the " + i("types of reaction") + " that are occurring in Steps 1, 2 and 3. " + mk(3))),
    ("(b)", p("For each of the reactions below, state the reagents and conditions required:")),
    ("(b)(i)", FIG + p(mk(1))),
    ("(b)(ii)", FIG + p(mk(1))),
    ("(c)", p("The Hofmann Degradation reaction converts amines into alkenes. An example of this reaction is shown below, with the "
              "beta (β) carbon labelled.") + FIG +
            p("The reaction mechanism consists of 2 steps:") +
            ul("In step 1, CH" + sub(3) + "I acts as the electrophile, reacting with the tertiary amine to form a quaternary ammonium "
               "cation and I" + sup(M) + ".",
               "In step 2, a hydroxide ion then removes a proton from the beta carbon of the quaternary ammonium cation, forming a C=C "
               "bond and releasing a tertiary amine in the process.")),
    ("(c)(i)", p("Define the term " + i("electrophile") + ". " + mk(1))),
    ("(c)(ii)", p("Draw the mechanism of the Hofmann Degradation reaction shown above, including relevant charges, dipoles, and curly "
                  "arrows in your answer. " + mk(3))),
    ("(c)(iii)", p("Suggest the structure of another carbon-containing product from this reaction. " + mk(1))),
    ("(d)", p("25.0 cm" + sup(3) + " of a 0.100 " + MDM + " monoprotic acid, HA, was titrated against NaOH(aq) to obtain the following pH "
              "curve. The p" + K + sub("a") + " value associated with HA is 3.75.") + FIG),
    ("(d)(i)", p("Calculate the pH at point " + b("G") + ". " + mk(1))),
    ("(d)(ii)", p("Representing the acid as HA, identify the two species present in high concentration at point " + b("H") + ". " + mk(1))),
    ("(d)(iii)", p("Hence, write two chemical equations to explain the shape of the pH curve at point " + b("H") + ". " + mk(2))),
    ("(d)(iv)", p("Determine the pH at point " + b("I") + ". " + mk(2))),
    ("(e)", p(SO4 + "(aq) was added dropwise to a 1 dm" + sup(3) + " solution containing 0.10 " + MDM + " Pb" + sup("2+") + "(aq) and "
              "0.20 " + MDM + " Sr" + sup("2+") + "(aq) ions. After some time, " + PBSO4 + " and " + SRSO4 + " are precipitated.") +
            p("The " + KSP + " values of " + PBSO4 + " and " + SRSO4 + " are 6.30 × 10" + sup(M + "7") + " and 3.20 × 10" + sup(M + "7") +
              " respectively.")),
    ("(e)(i)", p("Determine the concentration of " + SO4 + " in the solution when " + PBSO4 + " just begins to precipitate. " + mk(2))),
    ("(e)(ii)", p("Calculate the [Sr" + sup("2+") + "] remaining when " + PBSO4 + " just begins to precipitate. " + mk(1))),
    ("(e)(iii)", p("Hence, determine the mass of " + SRSO4 + " precipitated when " + PBSO4 + " just begins to precipitate. "
                   "(" + i("M") + sub("r") + " of " + SRSO4 + " = 183.7) " + mk(1))),
])

# ---------------------------------------------------------------- Q5  (20)  Section B
Q[5] = dict(marks=20, intro=[], parts=[
    ("(a)", p("Tertiary alkyl halides in ethanolic solvents can undergo elimination reactions to form alkenes. The 2-step reaction "
              "mechanism of a tertiary alkyl halide is as follows:") + FIG +
            p("The generic rate equation for the above reaction is:") + FIG +
            c("(where " + b("a") + " and " + b("b") + " are the respective orders of reactions)")),
    ("(a)(i)", p("Determine the values of " + b("a") + " and " + b("b") + " based on the reaction mechanism given. " + mk(1))),
    ("(a)(ii)", p("Explain how you arrived at your answer in " + b("(i)") + ". " + mk(1))),
    ("(a)(iii)", p("An experiment is conducted to verify the values of " + b("a") + " and " + b("b") + ".") +
                 p("Based on your answer in " + b("(i)") + ", sketch the corresponding rate-concentration graphs that would be obtained "
                   "for the tertiary alkyl bromide and water. " + mk(1)) + FIG),
    ("(b)", p("The second ionisation energies of consecutive Period 3 s-block and p-block elements " + b("J") + "–" + b("N") + " are "
              "given in the graph below.") + FIG),
    ("(b)(i)", p("Define " + i("second ionisation energy") + ". " + mk(1))),
    ("(b)(ii)", p("Identify element " + b("L") + " and write the equation to describe its second ionisation energy. " + mk(1))),
    ("(b)(iii)", p("By considering the electronic configurations of " + b("J") + sup("+") + " and " + b("K") + sup("+") + ", explain the "
                   "drastic decrease in second ionisation energy between element " + b("J") + " and " + b("K") + ". " + mk(2))),
    ("(c)", p(i("Hess’ Law") + " is frequently used to determine the enthalpy change of reactions that cannot be carried out simply via "
              "experiment.")),
    ("(c)(i)", p("Define " + i("Hess’ Law") + ". " + mk(1))),
    ("(c)(ii)", p("The " + i("enthalpy change of hydration") + " of an ion is defined as the energy released when 1 mol of the gaseous ion "
                  "dissolves in an infinite volume of water.") +
                p("Suggest why an “infinite volume of water” is required to determine the enthalpy change of hydration. " + mk(1))),
    ("(c)(iii)", p("Suggest why the standard enthalpy change of hydration of an ion is difficult to determine with an experiment. " + mk(1))),
    ("(c)(iv)", p("To determine the standard enthalpy change of solution of solid " + LICL + ", an experiment was conducted by dissolving "
                  "1.00 g of the solid into 20.0 cm" + sup(3) + " of water (assume “infinite”). The temperature of the solution increased "
                  "from 298 K to 308 K.") +
                p("Calculate a value for the standard enthalpy change of solution of solid " + LICL + ". " + mk(2))),
    ("(c)(v)", p("The lattice energy of " + LICL + " is " + M + "830 kJ mol" + sup(M + "1") + ".") +
               p("Draw an energy cycle to determine a value for the sum of standard enthalpy changes of hydration of Li" + sup("+") +
                 " and " + CLM + ". " + mk(3))),
    ("(d)", p("Magnesium reacts with steam but not cold water, while calcium reacts even in cold water.")),
    ("(d)(i)", p("Without reference to any data values, explain the difference in reactivities of magnesium and calcium with water. " + mk(2)),
     p("The reactivities of magnesium sulfate and calcium sulfate can be compared by determining their thermal decomposition "
       "temperatures. In this reaction, O" + sub(2) + ", SO" + sub(2) + " and SO" + sub(3) + " gases are evolved.")),
    ("(d)(ii)", p("It is known that the ratio of O" + sub(2) + ":SO" + sub(2) + " gas evolved is 1:2.") +
                p("Write a balanced chemical equation for the thermal decomposition of magnesium sulfate. " + mk(1))),
    ("(d)(iii)", p("Explain whether magnesium sulfate or calcium sulfate has a higher thermal decomposition temperature. " + mk(2))),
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
    h = re.sub(r"(\d) (?=(?:°C|K\b|g\b|kg\b|kPa\b|bar\b|atm\b|cm<sup>|dm<sup>|mol\b|kJ\b|J\b|nm\b|ppm\b|mg\b|V\b|A\b|h\b))", r"\1" + NB, h)
    h = re.sub(r"\b(mol|kJ|kg) (?=(?:dm|mol|kg)\b)", r"\1" + NB, h)
    h = re.sub(r"</sup> (?=(?:atm|dm|mol)\b)", "</sup>" + NB, h)
    h = re.sub(r"</sup> (?=(?:K|s)<sup>)", "</sup>" + NB, h)
    h = re.sub(r"(\d) × (?=10)", r"\1" + NB + "×" + NB, h)
    return h

# ---------------------------------------------------------------- assemble
def strip(h):
    h = h.replace(FIG, " ").replace("<br>", " ")
    h = re.sub(r"</(p|li|tr|div)>", " ", h)
    h = re.sub(r"</(td|th)>", " | ", h)
    h = re.sub(r"<span[^>]*>\s*</span>", " ", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = h.replace("&emsp;", " ").replace("&nbsp;", " ")
    return re.sub(r"\s+", " ", h).strip()

# Names printed in a snipped figure that content_text should still carry (search only).
EXTRA_TEXT = {(2, "(b)"): "propanamide NH2 amide N H",
              (2, "(c)"): "ethanoic acid ethanol phenol OH",
              (2, "(d)"): "buta-1,3-diene H C Br E F",
              (2, "(d)(ii)"): "carbocation preferred intermediate H C Br +",
              (3, "(a)"): "Fe(CO)5 OC CO Fe Na I Fe(CO)4- [HFe(CO)4]- IV Fe3(CO)12 (+ 3/2H2) III H+ H2Fe(CO)4 II buta-1,3-diene (+ 2CO)",
              (3, "(c)"): "nickel nail copper nail dilute H2SO4 battery",
              (4, "(a)"): "radical + Step 1 (C9H16O4) Step 2 (C8H12O3) Step 3 cyclohexenone O",
              (4, "(b)(i)"): "butanone O2N NO2 H N N 2,4-dinitrophenylhydrazone",
              (4, "(b)(ii)"): "methylbenzene O",
              (4, "(c)"): "N CH3I followed by Ag2O and OH- β but-2-ene",
              (4, "(d)"): "pH volume of NaOH(aq) added / cm3 0 7.5 15.0 30.0 G H I X",
              (5, "(a)"): "Br slow H :OH2 + fast + Br- + H3O+ rate = k [tertiary alkyl bromide]^a [H2O]^b",
              (5, "(a)(iii)"): "rate 0 [H2O] Br",
              (5, "(b)"): "second ionisation energy / kJ mol-1 J K L M N"}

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
assert [r["marks"] for r in rows] == [19, 23, 18, 20, 20]
assert sum(r["marks"] for r in rows) == 100
(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks,", len(plan), "assets")
for a in plan: print("  Q%d %-6s ord %d  %s" % (a["question"], a["slot"], a["ordinal"], a["storage_path"]))
