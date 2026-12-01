"""Hand transcription of YIJC 2026 H2 Prelim Paper 2 (9476/02, 6 structured Q, 75 marks, 24 Aug 2026) -> questions.json +
asset_plan.json. Typed from the school's Word file and the Word-exported PDF (question paper only; no mark scheme yet).
Same output contract as build_sajc26_p2.py, i.e. what gen_parts_migration.py reads.
Run from the repo root:  python3 ingest/build_yijc26_p2.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school YIJC --year 2026 --paper 2 --level H2 --skip-assets=false

Conventions (claude/style-guide.md; same as build_sajc26_p2.py / build_vjc26_p2.py):
  * stem = intro blocks, then one div.qpart per part that has text of its own; a bare label that only
    introduces sub-parts is typed as a lead-in part;
  * [n] is a span.mk written in place where the paper prints it (a mark printed under a figure or table goes at the
    end of the instruction sentence that asks for the work);
  * every figure is a block <div class="fig"> placeholder, caption typed as a centred bold p.c; Table 4.1 (structures in
    its cells) is one picture with the caption typed;
  * answer lines and the Q2(a)(i) drawing space are NOT reproduced; the empty drawing boxes of 2(b)(ii) (Y / Z) and
    3(b)(ii) (B / C) are typed as blank-cell tables with their labels under them (VJC 2026 P2 precedent);
  * asset slot = part label without brackets ('b', 'bii', 'civ'); 'c2' for a second figure in a part.
  * unlabelled text printed between two parts is a tail after the part before it (Q4 "In step 4..." and "POCl3 can be
    obtained..."; Q5 ozone equation + step lines, Table 5.1 block, rate-equation block, cooling sentence).
Typography as the other 2026 builders: x -> multiplication sign, hyphen/en dash minus -> U+2212, "25 oC" -> "25 °C",
italic element l, the standard-state sign for the small raised o on E, delta G.
School slips corrected (veto-able):
  Q4(d) lead-in "phosphorous pentachloride" -> "phosphorus pentachloride";
  Q4(c) "the carbon adjacent to carbon atom bearing" -> "the carbon atom adjacent to the carbon atom bearing".
Printed as is (flag only): Q1(b) "Calculate ... to four significant figures" has relative masses to 4 s.f. (fine);
  Q5(a) "in the equation as shown" (kept).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "YIJC", "H2", "P2", 2026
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
def td(s, style=""): return "<td%s>%s</td>" % ((' style="%s"' % style) if style else "", s)
def tr(*cells): return "<tr>%s</tr>" % "".join(cells)
def table(*rows): return '<table class="qt">%s</table>' % "".join(rows)
def frac(n, d): return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (n, d)

L = '<i class="el">l</i>'                  # element l
K = i("K")
MDM = "mol dm" + sup(M + "3")
DEL = "Δ"
STD = sup('<span class="pl-sym">⦵</span>')
EM = "&emsp;"
DBK = i("Data Booklet")
BOX = "height:7em"
EO = i("E") + STD + sub("cell")
def iso(a, sym, ch=""): return sup(a) + sym + (sup(ch) if ch else "")
FE2 = "Fe" + sup("2+"); FE3 = "Fe" + sup("3+")
MNO4 = "MnO" + sub(4) + sup(M)
H2O = "H" + sub(2) + "O"
O2 = "O" + sub(2)
def cl(rest="", pre=""): return pre + "C" + L + rest
PCL5 = "PC" + L + sub(5); PCL3 = "PC" + L + sub(3); CL2 = "C" + L + sub(2)
CF3CH2F = "CF" + sub(3) + "CH" + sub(2) + "F"
OH_RAD = "•OH"

Q = {}   # qn -> dict(marks, intro=[blocks], parts=[(label, html[, tail])])
# ---------------------------------------------------------------- Q1  (13)
Q[1] = dict(marks=13, intro=[], parts=[
    ("(a)", p("Describe how the behaviour of beams of the ions of " + iso(56, "Fe", "2+") + " and " + iso(56, "Fe", "3+") + " and " +
              iso(16, "O", "2" + M) + ", differ in an electric field. " + mk(2))),
    ("(b)", p("A sample of iron(II) oxide was analysed, and four different types of atom were identified; " + b("U") + ", " + b("V") + ", " +
              b("W") + " and " + b("X") + ". Table 1.1 shows information about the four types of atom found in the sample.") +
            cap("Table 1.1") +
            table(tr(th("atom"), th("relative mass"), th("percentage abundance / %")),
                  tr(td(b("U")), td("15.99"), td("59.43")), tr(td(b("V")), td("17.99"), td("0.57")),
                  tr(td(b("W")), td("53.94"), td("2.38")), tr(td(b("X")), td("55.93"), td("37.62"))) +
            p("Calculate the relative atomic mass of iron in this sample to four significant figures. Show your working. " + mk(2))),
    ("(c)", p("Table 1.2 lists the melting points of iron(II) oxide and iron(III) oxide.") +
            cap("Table 1.2") +
            table(tr(th("substance"), th("melting point / K")), tr(td("iron(II) oxide"), td("1650")), tr(td("iron(III) oxide"), td("1838"))) +
            p("Explain the difference in melting points of iron(II) oxide and iron(III) oxide in terms of their structure and bonding. " + mk(2))),
    ("(d)", p("Redox titration can be used in corrosion analysis to determine the extent of rusting of iron. In quality control, this method can be "
              "used to compare the percentage of iron that has rusted under different environmental conditions.") +
            p("A clean iron nail of mass 1.00 g was exposed to an unknown environment for a fixed period of time, during which some of the iron rusted. "
              "The following experiment was used to determine the percentage of iron that had rusted.") +
            p("The rust was carefully removed from the nail. The remaining iron is dissolved in excess dilute sulfuric acid to form " + FE2 +
              "(aq) ions. The solution was made up to 250 cm" + sup(3) + " with distilled water.") +
            p("A 25.00 cm" + sup(3) + " sample of this solution was added to 50.00 cm" + sup(3) + " of 0.00500 " + MDM + " of excess acidified " +
              MNO4 + "(aq). All the " + FE2 + " ions are oxidised to " + FE3 + ".") +
            c(MNO4 + "(aq) + 8H" + sup("+") + "(aq) + 5" + FE2 + "(aq) → Mn" + sup("2+") + "(aq) + 4" + H2O + "(l) + 5" + FE3 + "(aq)") +
            p("An excess of iodide solution was then added to react with the remaining " + MNO4 + " to liberate iodine.") +
            c("2" + MNO4 + " + 10I" + sup(M) + " + 16H" + sup("+") + " → 2Mn" + sup("2+") + " + 5I" + sub(2) + " + 8" + H2O) +
            p("The iodine solution formed was titrated against 0.0150 " + MDM + " Na" + sub(2) + "S" + sub(2) + "O" + sub(3) + ". The end-point was "
              "reached when 22.40 cm" + sup(3) + " of Na" + sub(2) + "S" + sub(2) + "O" + sub(3) + " had been added.") +
            c("2S" + sub(2) + "O" + sub(3) + sup("2" + M) + " + I" + sub(2) + " → 2I" + sup(M) + " + S" + sub(4) + "O" + sub(6) + sup("2" + M)) +
            p("Table 1.3 shows the percentage of iron rusted when identical iron nails were exposed to different known environments for the same "
              "fixed period of time.") +
            cap("Table 1.3") +
            table(tr(th("environment"), th("percentage of iron rusted / %")), tr(td("dry air"), td("0.8")), tr(td("distilled water"), td("12.5")),
                  tr(td("moist air"), td("48.7")), tr(td("salt water"), td("67.3")))),
    ("(d)(i)", p("Suggest a suitable indicator for this titration and explain why it is necessary. Include the colour change at the end-point. " + mk(2))),
    ("(d)(ii)", p("Calculate the amount, in moles, of " + MNO4 + " that reacted with the " + FE2 + " ions in the 25.00 cm" + sup(3) + " sample. " + mk(2))),
    ("(d)(iii)", p("Use your answer to " + b("(d)(ii)") + " to calculate the percentage of iron in the original nail that had rusted. Hence, suggest the "
                   "environment in which the iron nail had likely been exposed, with reference to Table 1.3.") +
                 p("If you were unable to obtain an answer in " + b("(d)(ii)") + ", use the value of 2.20 × 10" + sup(M + "4") + " mol. This is " +
                   b("not") + " the correct answer. " + mk(3))),
])

# ---------------------------------------------------------------- Q2  (11)
Q[2] = dict(marks=11, intro=[], parts=[
    ("(a)", p("An electrochemical cell is set up to measure the standard cell potential, " + EO + ", between the Co" + sup("3+") + "(aq) / Co" +
              sup("2+") + "(aq) electrode and the " + O2 + "(g) / OH" + sup(M) + "(aq) electrode.")),
    ("(a)(i)", p("Draw a labelled diagram of this electrochemical cell set-up used to measure this " + EO + ".") +
               p("Include all necessary substances and relevant pieces of apparatus. " + mk(3))),
    ("(a)(ii)", p("When current flows in the electrochemical cell, a reaction occurs as shown below.") +
                c("4Co" + sup("3+") + "(aq) + 4OH" + sup(M) + "(aq) → 4Co" + sup("2+") + "(aq) + " + O2 + "(g) + 2" + H2O + "(l)") +
                p("Use values from the " + DBK + " to calculate " + EO + " and hence, calculate the standard Gibbs free energy change, " +
                  DEL + i("G") + STD + ", for this electrochemical reaction. " + mk(2))),
    ("(b)", p("Bubbling air through an aqueous mixture of CoC" + L + sub(2) + ", NH" + sub(4) + "C" + L + " and NH" + sub(3) +
              " produces a green complex ion " + b("Y") + " with formula [Co(NH" + sub(3) + ")" + sub(4) + "C" + L + sub(2) + "]" + sup("+") + ".")),
    ("(b)(i)", p("Explain what is meant by the term complex. " + mk(1))),
    ("(b)(ii)", p("Heating a solution containing " + b("Y") + " produces a violet complex ion " + b("Z") + " with the same structural formula.") +
                p(b("Y") + " has no dipole moment, whereas " + b("Z") + " does.") +
                p("In the boxes below, suggest the three-dimensional structures of complex ions " + b("Y") + " and " + b("Z") + ". " + mk(2)) +
                table(tr(td("", BOX), td("", BOX)), tr(td(b("Y")), td(b("Z"))))),
    ("(c)", p("In a separate experiment, when concentrated hydrochloric acid is added to an aqueous solution containing Co" + sup("2+") +
              "(aq) ions, the pink solution turns blue. When water is added to this resultant solution, the colour returns to pink. In these "
              "reactions, cobalt behaves like copper.") +
            p("Suggest by means of ionic equations, an explanation for these observations. " + mk(3))),
])

# ---------------------------------------------------------------- Q3  (8)
Q[3] = dict(marks=8, intro=[
    p(b("A") + ", " + b("B") + ", " + b("C") + " and " + b("D") + " are different organic compounds each of which contains only carbon, hydrogen "
      "and oxygen atoms.")], parts=[
    ("(a)", p("When a sample of 0.425 g of " + b("A") + " is vaporised, it occupies a volume of 232 cm" + sup(3) + " at 105 kPa and 127 °C.") +
            p("Use the general gas equation to determine the molecular formula of " + b("A") + ", given that " + b("A") +
              " contains one carbonyl functional group only. " + mk(3))),
    ("(b)", p("Compounds " + b("B") + ", " + b("C") + " and " + b("D") + " are constitutional isomers and have molecular mass of 74.") +
            p("Three chemical tests are carried out on portions of " + b("B") + ", " + b("C") + " and " + b("D") + " and the results are described in "
              "Table 3.1.") +
            cap("Table 3.1") +
            table(tr(th(""), th("with 2,4-dinitrophenylhydrazine"), th("with alkaline I" + sub(2) + "(aq)"), th("with NaHCO" + sub(3))),
                  tr(td(b("B")), td("orange precipitate"), td("no reaction"), td("no reaction")),
                  tr(td(b("C")), td("no reaction"), td("no reaction"), td("effervescence")),
                  tr(td(b("D")), td("orange precipitate"), td("yellow precipitate"), td("no reaction")))),
    ("(b)(i)", p("Explain what is meant by constitutional isomerism. " + mk(1))),
    ("(b)(ii)", p("Draw the skeletal structures of " + b("B") + " and " + b("C") + ". " + mk(2)) +
                table(tr(td("", BOX), td("", BOX)), tr(td(b("B")), td(b("C"))))),
    ("(b)(iii)", p("Write an equation to show the reaction of the " + b("functional group") + " of " + b("B") +
                   " with 2,4-dinitrophenylhydrazine. You may use R to represent the rest of the molecule. " + mk(1))),
    ("(b)(iv)", p(b("D") + " rotates plane-polarised light.") + p("Draw the displayed structure for " + b("D") + ". " + mk(1))),
])

# ---------------------------------------------------------------- Q4  (19)
Q[4] = dict(marks=19, intro=[
    p("Benzene and pyridine are aromatic molecules consisting of six π electrons each."),
    p("Both benzene and pyridine react with concentrated HNO" + sub(3) + " and concentrated H" + sub(2) + "SO" + sub(4) + ".")], parts=[
    ("(a)", p("Outline the mechanism of the reaction between benzene, concentrated HNO" + sub(3) + " and concentrated H" + sub(2) + "SO" + sub(4) +
             ". Show clearly any intermediates that may be formed and use curly arrows to indicate the movement of electron pairs. " + mk(3))),
    ("(b)", p("Unlike benzene, pyridine contains a nitrogen atom. Two representations of pyridine are shown in Figure 4.1.") + FIG + cap("Figure 4.1") +
            p("Nitrogen atoms undergo the same type of hybridisation as carbon atoms.")),
    ("(b)(i)", p("Draw and label the hybrid orbitals around the nitrogen atom in a pyridine molecule. " + mk(1))),
    ("(b)(ii)", p("Complete Figure 4.2 to show all the valence electrons in the orbitals of carbon and nitrogen atoms in pyridine that are involved in "
                  "the formation of π bonds. " + mk(1)) + FIG + cap("Figure 4.2")),
    ("(b)(iii)", p("Hence, explain why pyridine is aromatic. " + mk(1))),
    ("(b)(iv)", p("Suggest and explain why pyridine reacts with concentrated HNO" + sub(3) + " and concentrated H" + sub(2) + "SO" + sub(4) +
                  " at a higher temperature compared to benzene. " + mk(2))),
    ("(b)(v)", p("Pyridine and phenylamine can act as bases.") + p("Suggest why pyridine is a stronger base than phenylamine. " + mk(2))),
    ("(c)", p("The basic properties of pyridine are useful in organic synthesis.") +
            p("Pyridine is used with POC" + L + sub(3) + " to convert alcohols to alkenes as shown in Figure 4.3.") + FIG + cap("Figure 4.3") +
            p("Propan-1-ol is converted into propene in the reaction shown in Figure 4.3. The mechanism for the reaction is shown in Table 4.1.") +
            cap("Table 4.1") + FIG),
    ("(c)(i)", p("Complete the mechanism for step 1 in Table 4.1 by adding a lone pair, curly arrows and a dipole. " + mk(2)),
     p("In step 4, pyridine removes a hydrogen atom from the carbon atom adjacent to the carbon atom bearing the –OPOC" + L + sub(2) +
       " group. This is accompanied by the formation of a C=C bond and the loss of the –OPOC" + L + sub(2) + " group.")),
    ("(c)(ii)", p("Complete the mechanism for step 4 in Table 4.1 by adding a lone pair and curly arrows. " + mk(1))),
    ("(c)(iii)", p("Draw the structure of product " + b("F") + " formed in step 4. " + mk(1))),
    ("(c)(iv)", p("When compound " + b("G") + " was added to POC" + L + sub(3) + " in pyridine, only one product, compound " + b("H") + ", was formed.") +
                FIG + p("Suggest the structure of compound " + b("H") + ". " + mk(1)),
     p("POC" + L + sub(3) + " can be obtained from phosphorus pentachloride, " + PCL5 + ".")),
    ("(d)", p("When gaseous " + PCL5 + " is heated in a sealed container of 2.00 dm" + sup(3) + ", the following reaction reaches a state of dynamic "
              "equilibrium at 500 K.") +
            c(PCL5 + "(g) ⇌ " + PCL3 + "(g) + " + CL2 + "(g)" + EM + EM + K + sub("c") + " = 1 × 10" + sup(M + "1") + " " + MDM)),
    ("(d)(i)", p("Write the " + K + sub("c") + " expression for this reaction. " + mk(1))),
    ("(d)(ii)", p("Table 4.2 shows the amount of gases present in a sealed 2.00 dm" + sup(3) + " container at 500 K.") +
                cap("Table 4.2") +
                table(tr(th("substance"), th(PCL5), th(PCL3), th(CL2)), tr(td("amount / mol"), td("0.30"), td("0.30"), td("0.20"))) +
                p("Calculate the amount of " + PCL5 + " that must be added to the mixture to increase the amount of " + PCL3 +
                  ", at equilibrium, to 0.40 mol at the same temperature. " + mk(2))),
    ("(d)(iii)", p("The experiment was repeated at 1000 K. It was found that a greater percentage of the initial " + PCL5 +
                   " has decomposed at equilibrium.") +
                 p("Deduce, with reasoning, if the forward reaction is exothermic or endothermic. " + mk(1))),
])

# ---------------------------------------------------------------- Q5  (15)
Q[5] = dict(marks=15, intro=[
    p("Chlorofluorocarbons, CFCs, were widely used as refrigerant fluids before being phased out due to their role in the destruction of the ozone "
      "layer. In the stratosphere, CFCs absorb ultraviolet radiation and undergo photolysis, releasing chlorine radicals that initiate ozone "
      "depletion.")], parts=[
    ("(a)", p("During photolysis, the bond between two atoms is broken when a molecule absorbs a photon with sufficient energy.") +
            p("The relationship between the energy of a photon of light and its wavelength is shown.") +
            c(i("E") + " = " + frac(i("hc"), "λ")) +
            p(i("E") + " = energy of one photon, in J") +
            p(i("h") + " = Planck constant = 6.63 × 10" + sup(M + "34") + " J s") +
            p(i("c") + " = speed of light = 3.00 × 10" + sup(8) + " m s" + sup(M + "1")) +
            p("λ = wavelength, in m")),
    ("(a)(i)", p("Ultraviolet radiation in the stratosphere has a wavelength of approximately 280 nm. Calculate the energy, in kJ mol" + sup(M + "1") +
                 ", of one mole of photons at this wavelength.") +
               p("1 nm = 1 × 10" + sup(M + "9") + " m " + mk(2))),
    ("(a)(ii)", p("CC" + L + "F" + sub(3) + " is a chlorofluorocarbon that undergoes photolysis in the presence of ultraviolet radiation in the "
                  "stratosphere.") +
                p("Using your answer to " + b("(a)(i)") + " and relevant data from the " + DBK + ", suggest why chlorine radical, and not fluorine "
                  "radical, is released during the photolysis. " + mk(1)),
     p("Ozone decomposes exothermically to oxygen in the equation as shown.") + c("2O" + sub(3) + " → 3" + O2) +
     p("In the stratosphere, chlorine radicals catalyse the decomposition of ozone in a two-step mechanism. The energy changes associated with "
       "each step are shown.") +
     p("step 1" + EM + "O" + sub(3) + " + C" + L + "• → C" + L + "O• + " + O2 + EM + EM + DEL + i("H") + " = " + M + "122 kJ mol" + sup(M + "1")) +
     p("step 2" + EM + "C" + L + "O• + O" + sub(3) + " → C" + L + "• + 2" + O2 + EM + EM + DEL + i("H") + " = " + M + "270 kJ mol" + sup(M + "1"))),
    ("(a)(iii)", p("Complete the labelled energy profile diagram for the two-step mechanism in the catalytic decomposition of ozone, in Figure 5.1. " +
                   mk(2)) + FIG + cap("Figure 5.1"),
     p("The use of CFCs has since been phased out and alternatives have been developed. Table 5.1 shows the environmental properties of four "
       "refrigerants.") +
     cap("Table 5.1") +
     table(tr(th("compound"), th("atmospheric lifetime / year"), th("GWP"), th("ODP")),
           tr(td("CFC" + L + sub(3)), td("45"), td("4750"), td("1.00")),
           tr(td("CH" + sub(3) + "CC" + L + "F" + sub(2)), td("17"), td("2300"), td("6.5 × 10" + sup(M + "2"))),
           tr(td("CF" + sub(3) + "CH" + sub(2) + "F"), td("14"), td("1470"), td("0")),
           tr(td("CF" + sub(3) + "CH=CHC" + L), td("12"), td("1"), td("3.0 × 10" + sup(M + "4")))) +
     p("Key:") +
     ul("GWP: Global Warming Potential, relative to CO" + sub(2) + " over 100 years", "ODP: Ozone Depletion Potential, relative to CFC" + L + sub(3)) +
     p("The atmospheric lifetime of a compound refers to how long it persists in the atmosphere before being broken down.")),
    ("(b)", p("GWP is a measure of how much infrared radiation a gas absorbs relative to CO" + sub(2) + " over 100 years. Molecules with polar bonds "
              "can absorb infrared radiation. This energy is then re-emitted as heat, contributing to global warming.")),
    ("(b)(i)", p("Suggest a reason why " + CF3CH2F + " has a higher GWP value than that of CO" + sub(2) + ". " + mk(1))),
    ("(b)(ii)", p("Using data from Table 5.1, suggest and explain how the trend in atmospheric lifetime accounts for the trend in GWP values. " + mk(1))),
    ("(c)(i)", p("Give the systematic name for CF" + sub(3) + "CH=CHC" + L + ". " + mk(1))),
    ("(c)(ii)", p("A chemist claims:") +
                p(i("‘The most environmentally friendly refrigerant is CF" + sub(3) + "CH=CHC" + L + ".’")) +
                p("Evaluate whether this claim is valid, considering the information provided in Table 5.1. " + mk(2)),
     p("The breakdown of " + CF3CH2F + " in the lowest layer of the atmosphere begins with an " + OH_RAD + " radical abstracting a hydrogen atom, "
       "as shown.") +
     c(CF3CH2F + " + " + OH_RAD + " → CF" + sub(3) + "CHF• + " + H2O) +
     p("The rate equation for this reaction is") +
     c("rate = " + i("k") + "[" + CF3CH2F + "][" + OH_RAD + "]") +
     p("During the reaction, " + OH_RAD + " radicals are continuously regenerated at a rate that balances their consumption. As a result, the "
       "concentration of " + OH_RAD + " remains effectively constant over time.") +
     p("Since [" + OH_RAD + "] is constant, the rate equation simplifies to:") +
     c("rate = " + i("k") + "′[" + CF3CH2F + "], where " + i("k") + "′ = " + i("k") + "[" + OH_RAD + "]")),
    ("(d)(i)", p("The rate constant " + i("k") + " for the reaction is 2.89 × 10" + sup(3) + " mol" + sup(M + "1") + " dm" + sup(3) + " s" + sup(M + "1") +
                 " at 277 K and the concentration of " + OH_RAD + " is 8.2 × 10" + sup(M + "13") + " " + MDM + ".") +
               p("Calculate the half-life of " + CF3CH2F + " in the lowest layer of the atmosphere at 277 K. " + mk(1))),
    ("(d)(ii)", p("Hence, estimate the time taken for 80% of the " + CF3CH2F + " to be broken down. " + mk(1)),
     p("Scientists predict that certain atmospheric events could cause localised cooling of the lowest layer of the atmosphere from 277 K to 260 K.")),
    ("(d)(iii)", p("With the aid of a labelled Boltzmann distribution diagram, explain how the rate constant, " + i("k") +
                   ", changes on decreasing temperature from 277 K to 260 K. " + mk(3))),
])

# ---------------------------------------------------------------- Q6  (9)
CO32 = "CO" + sub(3) + sup("2" + M); HCO3 = "HCO" + sub(3) + sup(M); CA2 = "Ca" + sup("2+")
def rxn(n, body, kk): return p("reaction 6.%d:" % n + EM + body + EM + EM + kk)
Q[6] = dict(marks=9, intro=[
    p("Ocean acidification is caused by the absorption of atmospheric CO" + sub(2) + " by seawater."),
    p("Reactions 6.1 and 6.2 show how the dissolved CO" + sub(2) + " undergoes two sequential equilibria that regulate the concentrations of "
      "inorganic carbon species in the ocean and the values of their equilibrium constants."),
    p("Coral skeletons are composed largely of calcium carbonate, CaCO" + sub(3) + "(s), a sparingly soluble salt. Reaction 6.3 shows the "
      "dissolution of calcium carbonate in water and the value of the solubility product."),
    rxn(1, "CO" + sub(2) + "(aq) + " + H2O + "(l) ⇌ " + HCO3 + "(aq) + H" + sup("+") + "(aq)", K + sub(1) + " = 1.45 × 10" + sup(M + "6") + " " + MDM + " at 298 K"),
    rxn(2, HCO3 + "(aq) ⇌ " + CO32 + "(aq) + H" + sup("+") + "(aq)", K + sub(2) + " = 1.10 × 10" + sup(M + "9") + " " + MDM + " at 298 K"),
    rxn(3, "CaCO" + sub(3) + "(s) ⇌ " + CA2 + "(aq) + " + CO32 + "(aq)", K + sub("sp") + " = 3.40 × 10" + sup(M + "9") + " mol" + sup(2) + " dm" + sup(M + "6") + " at 298 K"),
    p("In healthy ocean water, [" + CA2 + "(aq)] = 0.010 " + MDM + ".")], parts=[
    ("(a)", p("Using information from reactions 6.1 and 6.2, suggest how the " + CO32 + "(aq) and " + HCO3 + "(aq) system acts as a buffer to maintain "
             "relatively constant ocean pH as atmospheric CO" + sub(2) + " levels rise. " + mk(2))),
    ("(b)(i)", p("Using reaction 6.3, write the expression for the solubility product, " + K + sub("sp") + " of CaCO" + sub(3) + "(s), stating its units. " + mk(1))),
    ("(b)(ii)", p("Hence, calculate the solubility of CaCO" + sub(3) + " in seawater where [" + CA2 + "(aq)] = 0.010 " + MDM + ". " + mk(1))),
    ("(b)(iii)", p("Scientists are assessing two ocean regions as potential relocation sites for corals from an acidified area.") +
                 p("Two possible ocean conditions, each with [" + CA2 + "] = 0.010 " + MDM + " are shown in Table 6.1.") +
                 cap("Table 6.1") +
                 table(tr(th("condition A"), th("condition B")),
                       tr(td("[" + CO32 + "] = 5.0 × 10" + sup(M + "7") + " " + MDM), td("[" + CO32 + "] = 2.0 × 10" + sup(M + "7") + " " + MDM))) +
                 p("Use your knowledge of solubility product, reaction 6.3 and the information in Table 6.1 to deduce which condition is more suitable "
                   "for coral growth.") +
                 p("Support your answer with relevant calculations. " + mk(2))),
    ("(c)", p("Ocean acidification threatens the structural integrity of coral reefs.") +
            p("The pH of two samples of seawater at 298 K is shown in Table 6.2.") +
            cap("Table 6.2") +
            table(tr(th(""), th("healthy seawater"), th("polluted seawater")), tr(td("pH"), td("8.06"), td("6.88")))),
    ("(c)(i)", p("Using reaction 6.2 and Table 6.2, calculate the ratio [" + CO32 + "(aq)] / [" + HCO3 + "(aq)] in each sample of seawater. " + mk(1))),
    ("(c)(ii)", p("Using your answers in " + b("(c)(i)") + " and reaction 6.3, explain why ocean acidification hinders the formation of coral skeletons. " + mk(2))),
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
    h = re.sub(r"</sup> (?=(?:K|s)<sup>)", "</sup>" + NB, h)          # mol-1 K-1, dm-3 s-1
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

# Names printed in a snipped figure that content_text should still carry (search only).
EXTRA_TEXT = {(4, "(b)"): "pyridine N",
              (4, "(b)(ii)"): "C C C C N",
              (4, "(c)"): "R OH POCl3 pyridine R step 1 step 2 The P=O bond reforms, eliminating Cl- step 3 Pyridine then reacts with the intermediate "
                          "formed from step 2 to form compound E step 4 pyridine E F",
              (4, "(c)(iv)"): "G POCl3 pyridine C11H18O H OH",
              (5, "(a)(iii)"): "energy / kJ mol-1 reaction progress"}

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
assert sum(r["marks"] for r in rows) == 75
(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks,", len(plan), "assets")
for a in plan: print("  Q%d %-6s ord %d  %s" % (a["question"], a["slot"], a["ordinal"], a["storage_path"]))

