"""Hand transcription of RVHS 2024 H2 Prelim Paper 2 (9729/02, 5 structured Q, 75 printed marks) -> questions.json +
asset_plan.json. The school sent a Word file (docx) plus a Word-exported PDF; the question text is typed here from the two
(they agree). Same output contract as extract_parts, i.e. what gen_parts_migration.py reads.

Run from the repo root:  python3 ingest/build_rvhs24_p2.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school RVHS --year 2024 --paper 2 --level H2

Conventions (claude/style-guide.md; same as build_rvhs26_p2.py / build_nyjc24_p2.py):
  * stem = intro blocks, then one div.qpart per part that has text of its own; a bare label that only
    introduces sub-parts is dropped;
  * [n] is a span.mk written in place where the paper prints it;
  * every figure is a block <div class="fig"> placeholder; the printed caption ("Fig. 1.1", "Table 4.1") is typed as a
    centred bold p.c and is NOT part of the crop;
  * answer lines and empty answer boxes are NOT reproduced; tables the candidate completes ARE typed with blank cells
    (Q2(a)(i), (b), (c) draw-in boxes, Q5(a)(iii) isomer boxes); the "Electrode in Tank A: ....." scaffold lines of
    Q5(d)(i) are kept (precedent RI 2026 P2, SAJC 2026 P3);
  * tables that hold structures (Q3 pKa table, Table 4.1, Table 4.2, the Q4(c)(ii) monomer / repeat-unit box) are
    snipped WHOLE as one figure (precedent NJC 2024 P3 Table 4.1); their words are carried in EXTRA_TEXT for search;
  * asset slot = part label without brackets ('bii'), 'intro' for a figure in the stem before the first part. A figure
    that sits BETWEEN two parts is a TAIL block of the earlier part and takes the slot of the part it belongs to
    (TAIL_SLOT below).

Text fixed on the standing typo / grammar ruling (listed in the paper's log entry):
  1(b)(ii) "element A show" -> "shows"; 1(d) "convertor" -> "converter"; 1(d)(ii) "the effect of catalyst" -> "of a catalyst";
  1(e) "another environmental consequences of atmosphere NO2" -> "another environmental consequence of atmospheric NO2";
  3(b)(i) "between 0 to 10.0 cm3" -> "between 0 and 10.0 cm3"; 3(c) "a similar experiment as (b)" -> "similar to (b)";
  4 intro "biodegradable polymer ... conventional polymer" -> plural; 4(b)(ii) "Use the information provided, predict ...
  play in" -> "Use the information provided to predict ... have on"; 4(c)(i) "polymerisation the lactams" -> "polymerisation
  of the lactams"; 4(e)(ii) "e(i)" -> "(e)(i)"; 4(e)(iii) "suitable diagram" -> "a suitable diagram";
  5(c) "was set-up" -> "was set up", "of 2.00 mol dm-3 of V2+" -> "of 2.00 mol dm-3 V2+", "energy (or charge) store" ->
  "stored", "current provided by per unit area" -> "provided per unit area", "Preliminary results shows" -> "show",
  "When VRFB undergoes" -> "When the VRFB undergoes", "to be fully discharge" -> "fully discharged", "with doubled the
  surface area" -> "with double the surface area".
5(a)(iii) "V?O bond" prints a Symbol-font glyph (Chemical font F024 -> an upside-down E in the PDF); typed as "V–O"
  (user ruling 2026-12-07: the school's answer draws V–O bonds to oxo ligands, so the stem means V–O).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "RVHS", "H2", "P2", 2024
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

# ---------------------------------------------------------------- Q1
Q[1] = dict(marks=19, intro=[], parts=[
    ("(a)", p("Use of the data booklet is relevant to this question.") +
            p("Deuteron is the nucleus of deuterium, " + nuc("2", "1", "D") + " .")),
    ("(a)(i)", p("Compare and account for the behaviour of protons in an electric field with hydrogen atoms and deuterons. " + mk(2))),
    ("(a)(ii)", p("Suggest a value for the enthalpy change to form 1 mole of deuteron from deuterium atoms. Explain your answer. " + mk(2))),
    ("(b)", p("Fig. 1.1 shows the first seven ionisation energies for nickel and two other main group elements, " + b("A") + " and " + b("B") + ".") +
            FIG + cap("Fig. 1.1")),
    ("(b)(i)", p("Write the electronic configuration of nickel. " + mk(1))),
    ("(b)(ii)", p("Element " + b("A") + " and nickel are found in the same period of the Periodic Table, but element " + b("B") + " is not.") +
                p("Explain the following features of Fig. 1.1.") +
                ul("same general trend for all atoms",
                   "element " + b("A") + " shows large jump in values from the 2nd to the 3rd ionisation energy but not nickel.") +
                p(mk(3))),
    ("(b)(iii)", p("State the identity of element " + b("B") + ". " + mk(1)),
                 p("Nickel, rhodium (Rh) and platinum (Pt) are commonly used as heterogeneous catalysts in various chemical reactions. "
                   "In a three-way catalytic converter fitted to the car exhaust, platinum is used to catalyse the oxidation of unburnt "
                   "hydrocarbons, and rhodium is used to catalyse the reactions that remove the other pollutants.") +
                 p("Fig. 1.2 shows the simplified diagram of a three-way catalytic converter.") + FIG + cap("Fig. 1.2") +
                 p("Each catalyst matrix consists of a porous, honey-comb structure to allow exhaust gases to pass through easily. "
                   "Finely divided catalysts are deposited on the wall of each pore.")),
    ("(c)(i)", p("Write an equation to show how an oxide of nitrogen is removed. " + mk(1))),
    ("(c)(ii)", p("Describe how rhodium speeds up the reaction. " + mk(3))),
    ("(d)", p("Fig. 1.3 shows how the rate of a catalysed reaction varies with the concentration of " + CXHY +
              " passing through the three-way catalytic converter.") + FIG + cap("Fig. 1.3")),
    ("(d)(i)", p("State and account for the change in order of reaction with respect to " + CXHY + " as its concentration increases. " + mk(2))),
    ("(d)(ii)", p("Explain, with the aid of a labelled Boltzmann distribution diagram, the effect of a catalyst on the rate constant. " + mk(2))),
    ("(d)(iii)", p("Sketch on Fig. 1.3, the graph obtained if the catalyst matrix is made more porous while the size of pores remained unchanged. " + mk(1))),
    ("(e)", p("Other than contributing to the formation of acid rain, state another environmental consequence of atmospheric " + NO2 + ". " + mk(1))),
])
Q[1]["parts"] = [x for x in Q[1]["parts"] if x[1]]

# ---------------------------------------------------------------- Q2
Q[2] = dict(marks=10, intro=[
    p("The following reaction scheme shows the reactions involving organic compounds " + b("A") + " to " + b("I") + "."),
    FIG,
], parts=[
    ("(a)", ""),
    ("(a)(i)", p("Draw the structures of " + b("A") + " and " + b("B") + ".") +
               table(tr(th(b("A")), th(b("B"))), tr(td(BR), td(""))) + p(mk(2))),
    ("(a)(ii)", p("State the type of reaction undergone by " + b("A") + " and " + b("B") + " to form " + b("C") + ". " + mk(1))),
    ("(b)", p("When " + b("A") + " is heated with excess concentrated sulfuric acid, a mixture of constitutional isomers " + b("D") + ", " + b("E") +
              " and " + b("F") + " are formed. " + b("F") + " is the most thermodynamically stable product.") +
            p("Draw the structures of " + b("E") + " and " + b("F") + ".") +
            table(tr(th(b("E")), th(b("F"))), tr(td(BR), td(""))) + p(mk(2))),
    ("(c)", p("Addition of hot, concentrated, acidified KMnO" + sub(4) + " to " + b("F") + " gives " + b("H") + " and " + b("I") + ", of which " + b("H") +
              " gives a positive iodoform reaction.") +
            p("Draw the structures of " + b("H") + " and " + b("I") + ".") +
            table(tr(th(b("H")), th(b("I"))), tr(td(BR), td(""))) + p(mk(2))),
    ("(d)", p(b("D") + " reacts with " + HCL + "(g) to give " + b("G") + ", which is the major product.") +
            p("Explain in detail why " + b("G") + " is formed in larger proportion than the other product. " + mk(1))),
    ("(e)", p("Describe a simple chemical test to distinguish between " + b("C") + " and its constitutional isomer " + b("J") +
              ". State the observations for each compound. " + mk(2))),
])
Q[2]["parts"] = [x for x in Q[2]["parts"] if x[1]]

# ---------------------------------------------------------------- Q3
Q[3] = dict(marks=10, intro=[
    p("Alanine is a non-essential amino acid that can be synthesised metabolically in the human body."),
    p("Values for the acid dissociation constants, p" + K + "<sub>a</sub>, for alanine and carbonic acid are shown below."),
    FIG,
], parts=[
    ("(a)", p("State what is meant by the term " + i("Arrhenius acid") + ". " + mk(1))),
    ("(b)", p("When 10.0 cm" + sup("3") + " of 0.100 " + MDM + " alanine solution is titrated with 0.100 " + MDM +
              " NaOH, the following titration curve was obtained.") + FIG),
    ("(b)(i)", p("When the volume of NaOH added is between 0 and 10.0 cm" + sup("3") + ", a buffer solution is obtained. "
                 "Use two equations to illustrate how the buffer solution works when a small volume of acid or base is added to the buffer solution. " + mk(2))),
    ("(b)(ii)", p("Calculate the pH of the solution when 30.0 cm" + sup("3") + " of NaOH has been added to the alanine solution. " + mk(2))),
    ("(b)(iii)", p("Draw the structural formula of the organic product that would be formed at the " + b("second") + " equivalence point. " + mk(1))),
    ("(b)(iv)", p("Suggest the structure of the organic product that would be formed if " + CO2 + " is bubbled through the solution at the " +
                  b("second") + " equivalence point.") + p("Explain your answer. " + mk(2))),
    ("(c)", p("A student attempted a similar experiment to (b). But instead of adding NaOH as a titrant, he placed 10.0 cm" + sup("3") + " of 0.100 " + MDM +
              " NaOH in the conical flask and added 0.100 " + MDM + " alanine solution as a titrant. He remarked that the titration curve looked "
              "very different from that obtained in (b).") +
            p("Sketch the shape of the titration curve that the student obtained. Indicate the volume(s) of alanine solution required at the "
              "equivalence point(s). " + mk(2))),
])

# ---------------------------------------------------------------- Q4
EN = "–"
Q[4] = dict(marks=15, intro=[
    p("This question is about several polymers and their monomers."),
    p("Industrial chemists have increasingly focused on developing biodegradable polymers to replace conventional polymers (plastics)."),
    p("Table 4.1 lists some monomers which can be used in polymerisation."),
    cap("Table 4.1"),
    FIG,
], parts=[
    ("(a)", p("Explain the difference in boiling points between:") +
            ul("lactic acid and lactide", "lactic acid and 1,4-butanediamine") + p(mk(3))),
    ("(b)", ""),
    ("(b)(i)", p("Draw a labelled diagram to show how the orbitals overlap to form the C=O bond in an ester functional group.") +
               p("Assume that the oxygen atoms in the ester functional group are sp" + sup(2) + " hybridised. " + mk(1))),
    ("(b)(ii)", p("The ring opening polymerisation of lactide can proceed via a mechanism catalysed by Sn(II), which is exothermic.") + FIG +
                p("The sign of entropy change of this polymerisation is negative.") +
                p("Use the information provided to predict the effect, if any, that increasing temperature will have on the spontaneity of the "
                  "polymerisation of lactide. " + mk(2))),
    ("(c)", p("Polyamides are commonly used for textiles and sportswear.") +
            p("Polyamides can be synthesised from lactams. A lactam is structurally similar to a lactone (cyclic carboxylic ester, e.g. lactide), "
              "being an amide instead of an ester.") +
            p("Table 4.2 compares the entropy changes, " + DEL + i("S") + sub("poly") + ", of ring opening polymerisation of different lactams to "
              "form polyamides.") + cap("Table 4.2") + FIG),
    ("(c)(i)", p("Suggest a reason for the trend in the entropy change of polymerisation of the lactams in Table 4.2. " + mk(1)),
               p("More sustainable polyamides can be obtained from biobased resources.") +
               p("1,4-butanediamine and ethylene brassylate, a plant oil-derived compound, react to form one repeat unit of a polyamide. "
                 "Ethane-1,2-diol, (CH" + sub(2) + "OH)" + sub(2) + ", is released as the condensation by-product.") + FIG),
    ("(c)(ii)", p("Use the " + i("Data Booklet") + " to calculate the standard enthalpy change when one repeat unit is formed. " + mk(2))),
    ("(d)", p("Norbornene is a highly strained, bridged cyclohexene. When norbornene undergoes ring opening metathesis polymerisation (ROMP), "
              "followed by further modification, polymer " + b("B") + " is formed.") + FIG +
            p("By considering the change in hybridisation of carbon-1, suggest and explain how the bond length of C" + sub(1) + M + "H in "
              "norbornene might differ from that in polymer " + b("B") + ". " + mk(1))),
    ("(e)", p("Compound " + b("X") + " is a derivative of cyclohexene. With hydrogen bromide, compound " + b("X") + " produces four isomeric "
              "products (" + b("J") + ", " + b("K") + ", " + b("L") + " and " + b("M") + "), which can be categorised as two constitutional isomers.") + FIG),
    ("(e)(i)", p("Suggest the mechanism to form the major constitutional isomer. Show all relevant charges, dipoles, lone pairs and curly arrows. " + mk(2))),
    ("(e)(ii)", p("In the reaction, " + b("J") + " and " + b("K") + " are formed as stereoisomers of each other. Explain, in terms of the mechanism in "
                  "(e)(i), how the two stereoisomeric compounds " + b("J") + " and " + b("K") + " are formed. " + mk(1))),
    ("(e)(iii)", p(b("L") + " and " + b("M") + " are also formed as a pair of stereoisomers, but " + b("L") + " does not rotate plane-polarised light.") +
                 p("With the aid of a suitable diagram, explain why " + b("L") + " is optically inactive. " + mk(2))),
])
Q[4]["parts"] = [x for x in Q[4]["parts"] if x[1]]

# ---------------------------------------------------------------- Q5
def cx(f, ch): return f + sup(ch)
Q[5] = dict(marks=21, intro=[
    p("Vanadium, a transition element, is known for its diverse oxidation states and ability to form stable compounds and coloured complexes. "
      "Table 5.1 shows the common ions containing vanadium and their colours. Fig. 5.1 shows the wavelength of light in the visible light spectrum."),
    cap("Table 5.1"),
    table(tr(th("vanadium ion"), th("aqueous complex"), th("colour")),
          tr(td(V2), td("[V(" + H2O + ")" + sub(6) + "]" + sup("2+")), td("violet")),
          tr(td(V3), td("[V(" + H2O + ")" + sub(6) + "]" + sup("3+")), td("green")),
          tr(td(VO2P), td("[VO(" + H2O + ")" + sub(5) + "]" + sup("2+")), td("blue")),
          tr(td(VO2PLUS), td("[VO" + sub(2) + "(" + H2O + ")" + sub(4) + "]" + sup("+")), td("yellow"))),
    FIG, cap("Fig. 5.1"),
], parts=[
    ("(a)", ""),
    ("(a)(i)", p("Explain what is meant by a transition element. " + mk(1))),
    ("(a)(ii)", p("Using Fig. 5.1, explain how different colours of " + V2 + "(aq) and " + V3 + "(aq) could arise. " + mk(3)),
                p(VO2PLUS + "(aq) complexes exhibit cis-trans isomerism.")),
    ("(a)(iii)", p("Draw and label the 3-dimensional structures of the pair of cis-trans isomers.") +
                 p("You may use a line, dash or wedge to represent the V–O bond.") +
                 table(tr(td(BR), td(BR)), tr(td("Type of isomer: " + DOTS), td("Type of isomer: " + DOTS))) + p(mk(2)),
                 p("Vanadium redox flow batteries (VRFBs) are a type of rechargeable flow battery that utilise vanadium ions in different oxidation "
                   "states to store chemical potential energy. Unlike conventional batteries, VRFBs use aqueous electrolytes stored in external tanks "
                   "and pumped through a cell stack during charge and discharge cycles. During a charge cycle, electrical current is passed through "
                   "the cell, allowing electrical energy to be stored as chemical potential energy. During a discharge cycle, chemical potential "
                   "energy is converted into electrical energy for use.") +
                 p("Fig. 5.2 shows a representation of the vanadium redox flow cell system.") + FIG + cap("Fig. 5.2")),
    ("(b)", p("Use of the data booklet is relevant to this question.")),
    ("(b)(i)", p("State the direction of electron flow during discharge for a VRFB that is set up as shown in Fig. 5.2. " + mk(1))),
    ("(b)(ii)", p("Calculate the standard cell potential, " + Ecell() + ", for the reaction in the VRFB. " + mk(1))),
    ("(b)(iii)", p("Explain the effect on " + i("E") + sub("cell") + " as the pH of the electrolytes is increased. " + mk(2))),
    ("(c)", p("In an experiment, a VRFB was set up using carbon electrodes with surface area of 50 cm" + sup(2) + ". At the start of discharge, the half-cell with "
              "Tank A contained 5.00 dm" + sup(3) + " of 2.00 " + MDM + " " + V2 + "(aq). The half-cell with Tank B contained an equal volume and "
              "concentration of " + VO2PLUS + "(aq).") +
            p("Some of the parameters used to evaluate the performance of this VRFB are as follows:") +
            ul("Capacity " + EN + " the amount of charge a battery can store in a single cycle of charge and discharge",
               "Energy density " + EN + " the ratio of energy (or charge) stored to the volume of a battery",
               "Current density " + EN + " current provided per unit area of the electrode surface") +
            p("Preliminary results show that this VRFB has a current density of 600 mA per cm" + sup(2) + " of electrode surface area and has an initial "
              "cell potential of +2.31 V. When the VRFB undergoes a full charge, initial concentrations of vanadium ions are restored. This VRFB "
              "consumes an average of 76.9% of the vanadium ions originally present before being considered fully discharged.")),
    ("(c)(i)", p("Describe the expected colour change in tank B from the start of discharge till the cell becomes flat. " + mk(1))),
    ("(c)(ii)", p("Calculate the capacity of the VRFB. " + mk(2))),
    ("(c)(iii)", p("Using the information provided and your answer in (c)(ii), calculate the time taken, in hours, for the battery to be fully discharged.") +
                 p("You should assume no change to any parameters that may affect the performance of VRFB for the entire duration of discharge. " + mk(2))),
    ("(c)(iv)", p("State the initial cell potential value if the VRFB in (c) is set up using another pair of carbon electrodes with double the surface area. " + mk(1))),
    ("(d)", p("Another way to set up a VRFB is as follows:") +
            ol("Fill both Tank A and Tank B with the same volume of 1.50 " + MDM + " " + VO2P + " in dilute sulfuric acid.",
               "Pass a current through the cell to provide an initial charge. During this initial charge, " + VO2P + "(aq) ions are converted to " +
               V2 + "(aq) ions in Tank A, and " + VO2P + "(aq) ions are converted to " + VO2PLUS + "(aq) ions in Tank B.",
               "Stop the flow of current when " + VO2P + "(aq) ions are completely depleted in either one of the tanks.") +
            p("At this point, the cell is charged to the maximum capacity for use. The cell is considered overcharged when the current continues to "
              "pass through the cell.")),
    ("(d)(i)", p("Write balanced half-equations, with state symbols, to show the reaction at each electrode in Tank A and Tank B respectively.") +
               p("Hence, state the ratio of charge required to convert all the " + VO2P + " in both tanks.") +
               p("Electrode in Tank A: " + DOTS + DOTS + DOTS) + p("Electrode in Tank B: " + DOTS + DOTS + DOTS) +
               p("Ratio of charge required for tank A to tank B: " + DOTS + " : " + DOTS + " " + mk(3))),
    ("(d)(ii)", p("During overcharging, a colourless and odourless gas is discharged at one of the electrodes.") +
                p("Identify this electrode and account for the formation of this gas. " + mk(2))),
])
Q[5]["parts"] = [x for x in Q[5]["parts"] if x[1]]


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
    (1, "(b)"): "ionisation energy kJ mol-1 number of electrons element A element B Ni",
    (1, "(b)(iii)"): "Rh matrix Pt matrix exhaust in exhaust out air gases CxHy CO NO NO2 H2O CO2 N2",
    (1, "(d)"): "rate [CxHy]/ mol dm-3",
    (2, None): "C2H4O2 PCl5 A B C D E F G H I excess conc H2SO4 heat hot concentrated acidified KMnO4 HCl(g) alkaline I2(aq) warm pale yellow ppt",
    (3, None): "acid structure pKa alanine pKa1 = 2.34 pKa2 = 9.87 carbonic acid H2CO3 3.49",
    (3, "(b)"): "pH V NaOH / cm3 1st equivalence point 2nd equivalence point",
    (4, None): "Monomers Boiling point/ °C lactic acid 227 lactide 286 1,4-butanediamine 158",
    (4, "(b)(ii)"): "n ROH lactide polylactide n",
    (4, "(c)"): "lactams polyamides butyrolactam δ-valerolactam caprolactam ΔSpoly/ J mol-1 K-1 −30.1 −27.6 +4.6",
    (4, "(c)(i)"): "1,4-butanediamine ethylene brassylate one repeat unit of the polyamide",
    (4, "(d)"): "n C1 ROMP norbornene polymer A polymer B",
    (4, "(e)"): "Compound X J and K L and M Cl Br",
    (5, None): "700 nm 400nm Red Orange Yellow Green Blue Violet",
    (5, "(a)(iii)"): "to external circuit carbon electrode A carbon electrode B ion-selective membrane storage tank A V2+ and V3+ in dilute sulfuric acid storage tank B VO2+ and VO2+ in dilute sulfuric acid pump pump",
}
# A figure between two parts is a TAIL of the earlier part; it is named for the part it belongs to.
TAIL_SLOT = {(1, "(b)(iii)"): "c", (4, "(c)(i)"): "cii", (5, "(a)(iii)"): "b"}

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
    blocks = [(None, "".join(d["intro"]), None)]
    for l, h, t in parts:
        blocks.append((l, h, None))
        if t:
            blocks.append((l, t, TAIL_SLOT.get((n, l))))
    seen = {}
    for label, h, override in blocks:
        for k in range(h.count(FIG)):
            if override:
                slot = override + ("" if k == 0 else str(k + 1))
            else:
                slot = slot_for(label, k)
            seen[slot] = seen.get(slot, 0) + 1
            assert seen[slot] == 1, ("duplicate slot", n, slot)
            plan.append({"question": n, "part": label, "slot": slot, "ordinal": o, "kind": "block",
                         "storage_path": "%s_%s_%s_Q%d_%s_%d.png" % (SCHOOL, LEVEL, PAPER, n, slot, YEAR)})
            o += 1
    nph = html.count('class="fig"'); nas = sum(1 for a in plan if a["question"] == n)
    assert nph == nas, (n, nph, nas)
(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks,", len(plan), "assets")
for a in plan: print("  Q%d %-6s ord %d  %s" % (a["question"], a["slot"], a["ordinal"], a["storage_path"]))
