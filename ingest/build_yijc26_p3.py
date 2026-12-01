"""Hand transcription of YIJC 2026 H2 Prelim Paper 3 (9476/03, 28 Aug 2026; Section A Q1-Q3 = 15 + 20 + 20 marks, Section B answer ONE of
Q4 / Q5 = 20 marks, 75 as sat; 95 as ingested because both Section B questions are loaded) -> questions.json + asset_plan.json.
Typed from the school's Word file ("Worked Solutions": the question paper with the answers typed or drawn into bordered boxes in
blue / red / black) and its Word-exported PDF. Same output contract as build_yijc26_p2.py, i.e. what gen_parts_migration.py reads.
Run from the repo root:  python3 ingest/build_yijc26_p3.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school YIJC --year 2026 --paper 3 --level H2 --skip-assets=false

QUESTIONS ONLY (this stage). The answers, the worked solutions and the tags are NOT touched here.

Conventions (claude/style-guide.md; same as build_yijc26_p2.py / build_vjc26_p3.py):
  * stem = intro blocks, then one div.qpart per part that has text of its own; a bare label that only introduces sub-parts is typed
    as a lead-in part;
  * [n] is a span.mk written at the end of the instruction sentence (the paper prints it at the right margin of the last answer line);
  * every figure is a block <div class="fig"> placeholder, caption typed as a centred bold p.c; a structure's own name label (J, K, L,
    Q, R, S, T, U, V, W, "tyrosine", "salbutamol", "pyruvic acid" ...) is inside the snip;
  * Tables 2.1, 2.2, 2.3 (blank answer cells), 3.1, the pKa table, Tables 4.x are typed; the empty drawing box of 4(e)(ii) (S) is typed
    as a blank-cell table with its label under it (YIJC P2 / VJC P2 precedent);
  * answer lines are NOT reproduced; the two printed labels "step 1 / step 2" (3(c)(i)) and "step 2 / step 3" (4(e)(ii)) are kept as
    short labelled lines because the student writes against them;
  * asset slot = part label without brackets ('b', 'ci', 'aii'); 'd2' / 'e2' for a second figure in a part; 'intro' for the stem.

NOT a question figure (the school's ANSWER, drawn or typed in a box): 1(a)(ii) entropy graph, 1(a)(iii) ClF2-, 1(b) mechanism, 1(c)(i),
2(a)(ii) energy-level cycle (black text in a drawn box, with the blue working under it), the filled Table 2.3, 2(b)(ii) E-H structures,
2(b)(iii), 2(c)(i) I structure, 2(d) mechanism, 3(a) hydrogen bond, 3(b)(ii) PLA, 3(c)(ii) alanine, 3(d)(ii) zwitterion, 4(e)(i) arrows,
4(e)(ii) S, 5(a)(i) dot-and-cross, 5(c)(i) filled boxes, 5(c)(ii), 5(c)(iii), 5(e)(ii).

MARKS. Every part mark is printed at the right margin: Q1 15, Q2 20, Q3 20, Q4 20, Q5 20 (cover sheet 15 / 20 / 20 / 4 or 5 = 20), asserted
per question below. ONE MARK IS NOT PRINTED: 4(a)(i) "State three basic assumptions of the kinetic theory" carries no [n] in the school's
paper; it is entered as [2] (the mark scheme: "1 mark: 2 correct assumptions, 2 marks: all 3", and the other parts of Q4 sum to 18 of 20).

Typographic normalisation (declared; veto-able): the spaced en dash the school types in a minus / negative exponent / charge ("–732",
"dm–3", "F–", "ClF2–", "[CrCl6]3–") is written with U+2212; the bond dash in "RO–OR" and "CH2–CH2" is an en dash throughout (the school's
"RO-OR" in 1(c)(iii) is made the same); "oC" / "o" for degree and standard state is written "°C" and the standard-state sign (S⦵, G⦵, E⦵);
the school's "∆" is the Greek capital delta; element l is the house `<i class="el">l</i>`; the Times New Roman runs in the source (the element
I of iodate and iodine, "(V)", "(VII)" in the oxidation states, the compound label I in 2(c)) carry the upright `sr` mark.
School slips corrected in the question text (veto-able, listed in the hand-off message):
  1(c)(i) a full stop added after "RO–OR"; 1(c)(iii) "one of the radical involved" to "one of the radicals involved";
  3(c)(iii) "drawn in (d)(ii)" to "(c)(ii)" (the enantiomers are drawn in 3(c)(ii)); 3(e) "The pKa, for some other weak acids are" to
  "The pKa values for some other weak acids are"; 4(d) "a thick white fumes" to "thick white fumes"; 4(e) "ClCOCH2Cl, is a reactive" to
  "ClCOCH2Cl is a reactive" (stray comma between subject and verb).
Left as printed (flag only): 4(a)(ii) "pV / RT" spacing; 5(a)(i) "O-I-O"; the school's own Fig. 5.3 has the subscript 6 of [CrCl6]3-
clipped in the printed figure (the snip is faithful; the search text carries the full name).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "YIJC", "H2", "P3", 2026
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
def ul(*items): return '<ul class="stmts">%s</ul>' % "".join("<li>%s</li>" % x for x in items)
def cap(s): return c(b(s))
def th(s): return "<th>%s</th>" % s
def td(s, style=""): return "<td%s>%s</td>" % ((' style="%s"' % style) if style else "", s)
def tr(*cells): return "<tr>%s</tr>" % "".join(cells)
def table(*rows): return '<table class="qt">%s</table>' % "".join(rows)

L = '<i class="el">l</i>'                  # element l
CL = "C" + L
K = i("K")
MDM = "mol dm" + sup(M + "3")
DEL = "Δ"
STD = sup('<span class="pl-sym">⦵</span>')
EM = "&emsp;"
DBK = i("Data Booklet")
BOX = "height:7em"
CELL = "height:5em"
I_ = sr("I")                                # element I of iodate / iodine (Times New Roman in the source)
IO3 = I_ + "O" + sub(3)
CH2 = "CH" + sub(2)
def pka(): return "p" + K + sub("a")
def dS(): return DEL + i("S") + STD
def dG(): return DEL + i("G") + STD
CLF = CL + "F"
F_ = "F" + sup(M)
CLF2_ = CLF + sub(2) + sup(M)
CO2 = "CO" + sub(2); N2 = "N" + sub(2); H2O = "H" + sub(2) + "O"; BR2 = "Br" + sub(2)
CU6 = "[Cu(" + H2O + ")" + sub(6) + "]" + sup("2+")
CRNH3 = "[Cr(NH" + sub(3) + ")" + sub(6) + "]" + sup("3+")
CRCL6 = "[Cr" + CL + sub(6) + "]" + sup("3" + M)
POLY_END = CH2 + "–" + CH2 + "–OR"

Q = {}   # qn -> dict(marks, intro=[blocks], parts=[(label, html[, tail])])
# ---------------------------------------------------------------- Q1  (15)
Q[1] = dict(marks=15, intro=[], parts=[
    ("(a)(i)", p("Predict all possible intermolecular forces which could exist between chlorine monofluoride, " + CLF + ", molecules. "
                 "Explain how these forces arise. " + mk(3))),
    ("(a)(ii)", p("Chlorine monofluoride, " + CLF + ", has a melting point of 118 K and a boiling point of 173 K.") +
                p("Sketch a graph to show how the entropy of " + CLF + " changes between 0 K and 300 K.") +
                p("Explain your reasoning. " + mk(2))),
    ("(a)(iii)", p("A chemical species may react in various ways: as an acid, as a base, as an oxidising agent or as a reducing agent.") +
                 p("Chlorine monofluoride, " + CLF + ", reacts with " + F_ + " to form " + CLF2_ + ".") +
                 c(F_ + " + " + CLF + " → " + CLF2_) +
                 p("Draw the structure of the " + CLF2_ + " and identify the types of bond formed. Describe the role of " + F_ +
                   " in this reaction. " + mk(2))),
    ("(b)", p("Propene, CH" + sub(3) + "CH=" + CH2 + ", undergoes electrophilic addition with chlorine monofluoride, " + CLF +
              ", dissolved in an inert solvent, to form a mixture of two organic products.") +
            p("Identify the major organic product from the reaction of propene with " + CLF + ". Explain your reasoning.") +
            p("Draw the mechanism to show the formation of the major organic product. Include all relevant lone pairs, dipoles, curly "
              "arrows and charges. Include the structure of the organic intermediate. " + mk(5))),
    ("(c)", p("Polyethene can be formed from ethene via 4 reactions, " + b("A") + " to " + b("D") + ".") +
            p(b("A") + EM + "homolytic fission of RO–OR to produce two RO• radicals") +
            p(b("B") + EM + "RO• reacts with one " + CH2 + "=" + CH2 + " molecule to produce a new radical") +
            p(b("C") + EM + "repeated steps involving production of a series of new radicals to produce") +
            c("•" + CH2 + "–" + CH2 + "–[" + CH2 + "–" + CH2 + "]" + sub("n") + "–" + POLY_END) +
            p(b("D") + EM + "two radicals combine to form") +
            c("RO–" + CH2 + "–" + CH2 + "–[" + CH2 + "–" + CH2 + "]" + sub("(2n+2)") + "–" + POLY_END)),
    ("(c)(i)", p("Use curly arrow notation to illustrate the term homolytic fission with reference to RO–OR. " + mk(1))),
    ("(c)(ii)", p("Suggest a name for the overall mechanism in the formation of polyethene. " + mk(1))),
    ("(c)(iii)", p(b("X") + ", RO–" + CH2 + "–" + CH2 + "–[" + CH2 + "–" + CH2 + "]" + sub(12) + "–" + POLY_END +
                   ", is formed from the reaction of ethene with RO–OR.") +
                 p("In reaction " + b("D") + ", one of the radicals involved is •" + CH2 + "–" + CH2 + "–[" + CH2 + "–" + CH2 + "]" + sub(3) +
                   "–" + POLY_END + ".") +
                 p("Suggest the structure of the other radical that combines with this radical to form " + b("X") + ". " + mk(1))),
])

# ---------------------------------------------------------------- Q2  (20)
Q[2] = dict(marks=20, intro=[], parts=[
    ("(a)", p("Sodium azide, NaN" + sub(3) + ", is an ionic compound which can be found in some airbags.")),
    ("(a)(i)", p("Explain what is meant by the standard enthalpy change of formation of NaN" + sub(3) + "(s). " + mk(1))),
    ("(a)(ii)", p("Use the data in Table 2.1, together with data from the " + DBK + ", to calculate a value for the standard enthalpy "
                  "change of formation of NaN" + sub(3) + "(s). Show your working. " + mk(2)) +
                cap("Table 2.1") +
                table(tr(th(""), th("value / kJ mol" + sup(M + "1"))),
                      tr(td("standard enthalpy change of atomisation of Na(s)"), td("+107")),
                      tr(td("standard enthalpy change of 3/2 " + N2 + "(g) + e" + sup(M) + " → N" + sub(3) + sup(M) + "(g)"), td("+142")),
                      tr(td("standard lattice energy of NaN" + sub(3) + "(s)"), td(M + "732"))),
     p("Sodium azide can be stored safely inside a vehicle for many years. However, upon impact during a collision, sodium azide rapidly "
       "decomposes to give sodium and nitrogen, causing the airbag to be inflated.") +
     c("2NaN" + sub(3) + "(s) → 2Na(s) + 3" + N2 + "(g)") +
     p("The standard entropy change for a chemical reaction, " + dS() + ", can be calculated using the standard molar entropy, " + i("S") + STD +
       ", of each reactant and product.") +
     c(dS() + " = ∑n" + i("S") + STD + "(products) " + M + " ∑n" + i("S") + STD + "(reactants)") +
     p("where ∑ represents the sum of the standard molar entropy of species on the indicated side of the equation and n represents the "
       "stoichiometric coefficient of each species in the balanced equation.") +
     p("Some relevant standard molar entropy values are given in Table 2.2.") +
     cap("Table 2.2") +
     table(tr(th("substance"), th("NaN" + sub(3) + "(s)"), th("Na(s)"), th(N2 + "(g)")),
           tr(td("standard molar entropy, " + i("S") + STD + " / J K" + sup(M + "1") + " mol" + sup(M + "1")), td("+95.8"), td("+51.3"), td("+191.6")))),
    ("(a)(iii)", p("Calculate the standard entropy change, " + dS() + ", for the decomposition of sodium azide. " + mk(1))),
    ("(a)(iv)", p("Using your answer to " + b("(a)(ii)") + " and " + b("(a)(iii)") + ", calculate the standard Gibbs free energy change, " + dG() +
                  ", for the decomposition of sodium azide. " + mk(2))),
    ("(a)(v)", p("Hence, suggest why airbags in cars become inflated only upon impact during a collision. " + mk(1))),
    ("(b)", p("Acyl azides undergo rearrangement on heating to form primary amines, with the loss of " + N2 + " and " + CO2 + ".") + FIG +
            p("When " + b("E") + ", C" + sub(10) + "H" + sub(7) + "N" + sub(3) + "O" + sub(2) + ", a disubstituted aromatic compound is reacted this way, "
              "compound " + b("F") + ", C" + sub(9) + "H" + sub(9) + "NO, is formed. Compound " + b("F") + " does not exhibit stereoisomerism.") +
            p("A series of tests are carried out on " + b("F") + ". The tests and the results are recorded in Table 2.3.") +
            cap("Table 2.3") +
            table(tr(th("test on " + b("F")), th("observations / results"), th("type of reaction"), th("functional groups identified in " + b("F"))),
                  tr(td("addition of excess " + BR2 + "(aq)", CELL), td(b("G") + ", C" + sub(9) + "H" + sub(7) + "Br" + sub(4) + "NO, is formed."), td(""), td("")),
                  tr(td("addition of warm Fehling’s reagent", CELL), td("red-brown precipitate is formed."), td(""), td("")),
                  tr(td("addition of H" + sub(2) + ", Ni", CELL), td(b("H") + ", C" + sub(9) + "H" + sub(13) + "NO, is formed."), td(""), td("")))),
    ("(b)(i)", p("Complete Table 2.3 to give the type of reaction described and what the information tells you about the functional "
                 "groups present in " + b("F") + ". " + mk(3))),
    ("(b)(ii)", p("Suggest the structures for compounds " + b("E") + ", " + b("F") + ", " + b("G") + " and " + b("H") + ". " + mk(4))),
    ("(b)(iii)", p("Suggest the structure of one other product, apart from " + b("G") + ", that can be formed when " + b("F") +
                   " is added to excess " + BR2 + "(aq). " + mk(1))),
    ("(c)", p("Alkyl azides, RN" + sub(3) + ", are used in the synthesis of nitrogen-containing cyclic compounds.") +
            p("The reaction between an alkyl azide and an alkene forms a 3-membered cyclic ring via a cyclic intermediate as shown in "
              "Figure 2.1.") + FIG + cap("Figure 2.1")),
    ("(c)(i)", p("When alkyl azide " + b(sr("I")) + " is warmed alone, " + b(sr("I")) + " undergoes the reaction in Figure 2.1 to form a cyclic "
                 "intermediate, which subsequently reacts to give " + b("J") + ".") + FIG +
               p("Suggest the structure of " + b(sr("I")) + ". " + mk(1))),
    ("(c)(ii)", p("Suggest why compound " + b("J") + " is relatively unstable and readily decomposes on heating. " + mk(1))),
    ("(d)", p("Like some nitrogen-containing compounds, alkoxide ions, RO" + sup(M) + ", can act as a nucleophile in organic reactions.") +
            p("A single enantiomer of compound " + b("K") + " was warmed with sodium to give a sodium alkoxide which then formed a racemic "
              "mixture of compound " + b("L") + ".") + FIG +
            p("Describe the mechanism for the formation of compound " + b("L") + " from the alkoxide.") +
            p("Show all charges and relevant lone pairs and show the movement of electron pairs by using curly arrows. " + mk(3))),
])

# ---------------------------------------------------------------- Q3  (20)
Q[3] = dict(marks=20, intro=[
    p("Lactic acid is a weak acid and is soluble in water."),
    p("The structure of lactic acid is shown below."), FIG], parts=[
    ("(a)", p("Draw a labelled diagram to show the significant force of attraction between a lactic acid molecule and a water molecule. " + mk(2))),
    ("(b)", p("Lactic acid is also the monomer used to produce poly(lactic acid) (PLA), a biodegradable polymer used in medical materials "
             "such as wound-care products.")),
    ("(b)(i)", p("Define the term " + i("polymer") + ". " + mk(1))),
    ("(b)(ii)", p("Draw " + b("two") + " repeat units of PLA. " + mk(1))),
    ("(b)(iii)", p("PLA undergoes slow hydrolysis when exposed to body fluids. Suggest why this makes PLA suitable to use as a wound-care "
                   "material. " + mk(1))),
    ("(c)", p("Lactic acid can be oxidised to pyruvic acid which is a precursor in the synthesis of alanine, as shown below.") + FIG +
            p("In step 1, pyruvic acid reacts with ammonia to form an imine intermediate.")),
    ("(c)(i)", p("State the type of reaction for steps 1 and 2. " + mk(2)) + p("step 1") + p("step 2")),
    ("(c)(ii)", p("Draw the two enantiomers of alanine, showing the three-dimensional arrangement around the chiral centre. Label the chiral "
                  "centre with an asterisk (*). " + mk(2))),
    ("(c)(iii)", p("Explain why only one of the two enantiomers drawn in " + b("(c)(ii)") + " has the desired biological activity in the human "
                   "body. " + mk(1))),
    ("(d)", p("The " + pka() + " values of tyrosine, an α-amino acid, are given in Table 3.1.") + FIG + cap("Table 3.1") +
            table(tr(th("functional group on tyrosine"), th(pka() + " value")),
                  tr(td("α-carboxyl group"), td("2.20")), tr(td("α-amino group"), td("9.11")), tr(td("side-chain phenol group"), td("10.07"))) +
            p("A 10.0 cm" + sup(3) + " sample of the fully protonated form of 0.100 " + MDM + " tyrosine is titrated against 0.100 " + MDM +
              " NaOH at 25 °C. The titration curve is shown in Figure 3.2.") + FIG + cap("Figure 3.2")),
    ("(d)(i)", p("Calculate the pH of the solution at point " + b("A") + " (ignore the effects of the second and third acid dissociations on "
                 "the pH). " + mk(2))),
    ("(d)(ii)", p("Draw the structure of the species of tyrosine with no net charge. State the volume of NaOH required to produce this "
                  "species at its greatest proportion. " + mk(2))),
    ("(d)(iii)", p("Calculate the pH of the resulting solution when 35 cm" + sup(3) + " of NaOH was added. " + mk(2))),
    ("(e)", p("The " + pka() + " values for some other weak acids are given below.") +
            table(tr(th("compound"), th(pka() + " value")), tr(td("thiophenol"), td("6.50")), tr(td("phenol"), td("10.0")), tr(td("ethanol"), td("15.9"))) +
            p("Thiophenol, C" + sub(6) + "H" + sub(5) + "SH, is the sulfur analogue of phenol, C" + sub(6) + "H" + sub(5) + "OH, where the oxygen "
              "atom is replaced by a sulfur atom.")),
    ("(e)(i)", p("Describe and explain the relative acidity of ethanol and phenol. " + mk(2))),
    ("(e)(ii)", p("Using data from the " + DBK + ", suggest an explanation for the difference in acidic strength of thiophenol compared to "
                  "phenol. " + mk(2))),
])

# ---------------------------------------------------------------- Q4  (20)
Q[4] = dict(marks=20, intro=[], parts=[
    ("(a)(i)", p("State three basic assumptions of the kinetic theory as applied to an ideal gas. " + mk(2))),
    ("(a)(ii)", p("The behaviour of real gases, F" + sub(2) + " and " + CL + sub(2) + ", deviates from ideal gas behaviour at certain conditions.") +
                p("Figure 4.1 shows the values of " + i("pV/RT") + " produced when the volume of 1 mole of F" + sub(2) + " is measured at specific "
                  "pressures at a constant temperature.") + FIG + cap("Figure 4.1") +
                p("Label Figure 4.1 with a cross (x) to show the expected " + i("pV") + " / " + i("RT") + " value of " + CL + sub(2) + " at the very "
                  "high pressure Y at 300 K. Explain your reasoning. Your answer should " + b("not") + " refer to intermolecular forces. " + mk(2))),
    ("(b)", p("Group 17 elements, " + CL + sub(2) + ", Br" + sub(2) + " and " + I_ + sub(2) + ", react with hydrogen sulfide, H" + sub(2) + "S, in "
              "similar reactions. The reaction of " + CL + sub(2) + " with H" + sub(2) + "S is shown below.") +
            c(CL + sub(2) + " + H" + sub(2) + "S → 2H" + CL + " + S") +
            p("State how the reactivity of " + CL + sub(2) + ", Br" + sub(2) + " and " + I_ + sub(2) + " with H" + sub(2) + "S varies down Group 17. "
              "Use relevant " + i("E") + STD + " values to explain your reasoning. " + mk(2))),
    ("(c)", p("Describe and explain the trend in first ionisation energy across Period 3 elements from Na to " + CL + ". " + mk(3))),
    ("(d)", p("Four unknown chlorides and oxides are found as solids in a waste stream. It is known that the compounds are MgO, Mg" + CL + sub(2) +
              ", SiO" + sub(2) + " and PC" + L + sub(5) + ". The compounds are labelled " + b("M") + ", " + b("N") + ", " + b("O") + " and " + b("P") +
              " in no particular order.") +
            p("The following tests were conducted, and the observations were as follows.") +
            ul("Samples " + b("M") + " and " + b("N") + " are insoluble in water. However, " + b("M") + " dissolves readily in hydrochloric acid but "
               "not in aqueous sodium hydroxide, while sample " + b("N") + " dissolves in hot concentrated sodium hydroxide but not in hydrochloric acid.",
               "Sample " + b("O") + " is soluble in water, giving a weakly acidic solution.",
               "Sample " + b("P") + " reacts vigorously with water to form a solution containing a strong acid and gives off thick white fumes.")),
    ("(d)(i)", p("Suggest the identities of " + b("M") + " to " + b("P") + ". " + mk(2))),
    ("(d)(ii)", p("Explain the observations of the reactions of " + b("O") + " and " + b("P") + " with water. Include relevant equations. " + mk(3))),
    ("(e)", p("Like some Period 3 chlorides, " + CL + "CO" + CH2 + CL + " is a reactive chlorine-containing compound which can be used in the "
              "synthesis of salbutamol, a drug used in medicine.") + FIG +
            p("Salbutamol can be synthesised from compound " + b("Q") + " by the following route, as shown in Figure 4.2.") + FIG + cap("Figure 4.2")),
    ("(e)(i)", p("In step 1, " + CL + "CO" + CH2 + CL + " reacts with A" + L + "C" + L + sub(3) + " to form the intermediate " + sup("+") + "CO" + CH2 + CL +
                 ". The intermediate exists as two structures as shown in the diagram below. These two structures can be interconverted.") +
               p("Complete the diagram by adding relevant lone pairs and curly arrows to show the interconversion between the two structures. " + mk(1)) + FIG),
    ("(e)(ii)", p("Suggest the reagents and conditions for steps 2 and 3. Draw a structure for compound " + b("S") + ". " + mk(3)) +
                p("step 2") + p("step 3") +
                table(tr(td("", BOX)), tr(td(b("S"))))),
    ("(e)(iii)", p("An isomer of salbutamol, " + b("T") + ", has the following structure.") + FIG +
                 p("Suggest a chemical test to distinguish between salbutamol and " + b("T") + ". Include the reagents and conditions used, and the "
                   "observations for each compound. " + mk(2))),
])
# the school prints "A" + "l" as Al in AlCl3 with the element l in italic; written above as A + L + C + L (element l twice)

# ---------------------------------------------------------------- Q5  (20)
Q[5] = dict(marks=20, intro=[], parts=[
    ("(a)", p("When Group 2 iodate(" + sr("V") + "), M(" + IO3 + ")" + sub(2) + ", is heated, it behaves in a similar way to the Group 2 carbonates.") +
            p("Upon heating, it decomposes as shown.") +
            c("2M(" + IO3 + ")" + sub(2) + "(s) → 2MO(s) + 2" + I_ + sub(2) + "(g) + 5O" + sub(2) + "(g)" + EM + EM + "(where M is a Group 2 metal)")),
    ("(a)(i)", p("Draw the ‘dot-and-cross’ diagram for the " + IO3 + sup(M) + " ion.") +
               p("Use VSEPR theory to predict the shape of the " + IO3 + sup(M) + " ion and state the O-" + I_ + "-O bond angle. Explain your answer. " + mk(4))),
    ("(a)(ii)", p("To describe the trend in decomposition temperature of Group 2 iodates, the following explanation was provided by a student:") +
                p(i("“Decomposition temperature increases down the group because the electrostatic attraction between M" + sup("2+") + " and " +
                    IO3 + sup(M) + " is stronger, so more energy is required to break the ionic bonds.”")) +
                p("Comment on why the student’s answer is incorrect and hence suggest a more appropriate explanation for the trend in decomposition "
                  "temperature of Group 2 iodates. " + mk(3))),
    ("(b)", p("Transition elements, like copper, exhibit characteristic trends and properties that distinguish them from Group 2 metals.") +
            p("Explain why the atomic radii of the transition elements are relatively similar. " + mk(1))),
    ("(c)(i)", p("Complete Figure 5.1 to show the arrangement of electrons in Cu" + sup("2+") + "(g). " + mk(1)) + FIG + cap("Figure 5.1"),
     p("The five d orbitals in a gas-phase transition metal ion are degenerate, but are split into two levels when the ion is in an octahedral "
       "complex.") +
     p(CU6 + " is an octahedral complex ion present in Cu" + sup("2+") + "(aq).")),
    ("(c)(ii)", p("Using appropriate axes, draw and label one of the 3d orbitals at the upper energy level in " + CU6 + ". " + mk(1))),
    ("(c)(iii)", p("Draw a labelled diagram to show the energy levels of the five 3d orbitals in " + CU6 + ". " + mk(1))),
    ("(c)(iv)", p("Explain how the energy levels of the d orbitals in Cu" + sup("2+") + "(g) compare with the energy levels of the d orbitals in " +
                  CU6 + " and why the d orbitals split into two levels in " + CU6 + ". " + mk(2))),
    ("(c)(v)", p("Hence, explain why " + CU6 + " is coloured. " + mk(2))),
    ("(d)", p("Chromium forms coloured complexes. " + CRNH3 + " and " + CRCL6 + " have different colours.") +
            p("Figure 5.2 shows a partial spectrochemical series listing ligands in order of increasing " + DEL + i("E") + ", the energy gap "
              "between the split d-orbitals in an octahedral complex. Ligands on the left are generally regarded as weaker ligands and ligands on "
              "the right are stronger ligands.") + FIG + cap("Figure 5.2") +
            p("Figure 5.3 shows the absorption spectra of the complexes " + CRNH3 + " and " + CRCL6 + ".") + FIG + cap("Figure 5.3") +
            p("The wavelength at which the maximum absorbance is observed is inversely proportional to " + DEL + i("E") + ".") +
            p("Using Figures 5.2 and 5.3, deduce whether " + CL + sup(M) + " is a stronger or weaker ligand than NH" + sub(3) + ". Explain your "
              "answer. " + mk(2))),
    ("(e)", p("Compound " + b("U") + ", C" + sub(8) + "H" + sub(10) + ", contains a 6-membered ring.") +
            p("On treatment of compound " + b("U") + " with hot acidified manganate(" + sr("VII") + ") ions, two organic compounds " + b("V") + " and " +
              b("W") + " were formed.") + FIG),
    ("(e)(i)", p("Suggest the structure of compound " + b("V") + ". " + mk(1))),
    ("(e)(ii)", p("Suggest two structures of " + b("U") + " that are consistent with the information provided. " + mk(2))),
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

# Names printed in a snipped figure that content_text should still carry (search only). Keyed by (question, part label or None for the stem).
EXTRA_TEXT = {
    (2, "(b)"): "R N3 heat H2O RNH2 CO2 N2",
    (2, "(c)"): "N N+ N R R2 R1 heat heat -N2 intermediate",
    (2, "(c)(i)"): "J",
    (2, "(d)"): "K Cl OH Na warm L O",
    (3, None): "HO CH3 O OH H",
    (3, "(c)"): "CH3COCO2H pyruvic acid step 1 CH3C(NH)CO2H imine intermediate step 2 CH3CH(NH2)CO2H alanine",
    (3, "(d)"): "tyrosine HO OH NH2 O pH A Volume of NaOH(aq) / cm3 0 10 20 30",
    (4, "(a)(ii)"): "pV/RT 1 F2 at 300 K Y pressure/Pa",
    (4, "(e)"): "salbutamol HO OH NH ClCOCH2Cl AlCl3 step 1 step 2 step 3 Q R S",
    (4, "(e)(i)"): "O C CH2Cl",
    (4, "(e)(iii)"): "T HO OH NH2",
    (5, "(c)(i)"): "1s 2s 2p 3s 3p 3d 4s",
    (5, "(d)"): "small ΔE large ΔE CH3CN NH3 H2NCH2CH2NH2 relative absorbance wavelength / nm violet red [Cr(NH3)6]3+ [CrCl6]3-",
    (5, "(e)"): "U V C3H4O3 W CO2 HO OH O",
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
assert [r["marks"] for r in rows] == [15, 20, 20, 20, 20]
assert sum(r["marks"] for r in rows) == 95
(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks,", len(plan), "assets,",
      sum(len(r["parts"]) for r in rows), "labelled parts")
for a in plan: print("  Q%d %-6s ord %d  %s" % (a["question"], a["slot"], a["ordinal"], a["storage_path"]))
