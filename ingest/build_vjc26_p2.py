"""Hand transcription of VJC 2026 H2 Prelim Paper 2 (9476/02, 5 structured Q, 75 marks) -> questions.json +
asset_plan.json. Typed from the school's Word file ("Answers": the question paper with the mark scheme overlaid in blue /
red) and its Word-exported PDF. Same output contract as build_tmjc26_p2.py, i.e. what gen_parts_migration.py reads.
Run from the repo root:  python3 ingest/build_vjc26_p2.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school VJC --year 2026 --paper 2 --level H2 --skip-assets=false

QUESTIONS ONLY (this stage). The answers, the worked solutions and the tags are NOT touched here.

Conventions (claude/style-guide.md; same as build_tmjc26_p2.py):
  * stem = intro blocks, then one div.qpart per part that has text of its own; a bare label that only introduces sub-parts
    is dropped (1(c), 3(c) has text and is kept);
  * [n] is a span.mk written at the end of the instruction sentence (the paper prints it at the right margin of the last
    answer line, so for a part with a table or a figure it sits under it);
  * every figure is a block <div class="fig"> placeholder, caption typed as a centred bold p.c; Table 1.1, Table 2.1 and the
    empty answer boxes are typed (blank cells), the pKa table (Q3(a)) carries structures so it is ONE figure;
  * answer lines and the dotted answer blanks are NOT reproduced; printed answer LABELS are (Q1(b)(i) "number of protons:");
  * asset slot = part label without brackets ('cii', 'biii2'); a part's second / third figure gets a numeric suffix.
    A figure printed between two parts (a paragraph that follows a part's [n]) is the TAIL of the earlier part and takes
    its slot: Fig. 5.1 -> Q5 'aii', the Q3 scheme -> Q3 'di', Fig. 5.3 / the CO2 equation / Fig. 5.4 -> Q5 'biii', 'biii2', 'biii3'.

MARKS. The paper prints every part mark at the right margin: Q1 14, Q2 12, Q3 19, Q4 11, Q5 19 = 75 (the cover sheet
agrees), asserted per question below.

NOT a question figure (the school's ANSWER drawn in black): the three ClF3 structures inside Table 2.1 (the candidate draws
them), the answer drawings in Q3(a)(i), Q3(d)(iv), Q4(b)(i)/(ii)/(c) boxes, the lone pairs on Fig. 1.2 at 1(d)(i) (printed
again on page 4 as the answer), the 3d lobe on Fig. 1.1 and the 3d energy levels at 1(c)(ii).

Typographic normalisation (declared; veto-able): the school types a spaced en dash as a hyphen in words ("chromium–52",
"half–cell", "mono–anion", "2–hydroxybenzoic acid", "Ethane–1,2–diol", "three–step", "two–chamber", "ligand–exchange",
"nitrogen–containing"): all written with a plain hyphen. "dm–3", "10–4" style exponents are written with U+2212. "H–O–H"
is kept as printed. Element l is the house `<i class="el">l</i>`; oxidation-state numerals set in Times New Roman in the
source ("chromium(III)", "iron(III)") carry the upright `sr` mark.
No school slip was corrected in the question text.
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "VJC", "H2", "P2", 2026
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
def ul(*items): return '<ul class="stmts">%s</ul>' % "".join("<li>%s</li>" % x for x in items)
def th(s, attr=""): return "<th%s>%s</th>" % ((" " + attr) if attr else "", s)
def td(s, style=""): return ("<td%s>%s</td>" % (' style="%s"' % style if style else "", s))
def tr(*cells): return "<tr>%s</tr>" % "".join(cells)
def table(*rows): return '<table class="qt">%s</table>' % "".join(rows)

L = '<i class="el">l</i>'                  # element l
CL = "C" + L
K = i("K")
MDM = "mol dm" + sup(M + "3")
STD = sup('<span class="pl-sym">⦵</span>')
DBK = i("Data Booklet")
EQ = "⇌"
CM3 = "cm" + sup("3")
Q = {}   # qn -> dict(marks, intro=[blocks], parts=[(label, html[, tail])])

# ---------------------------------------------------------------- Q1  (14)
CR3 = "Cr" + sup("3+")
FECRN = "FeCr" + sub(i("n")) + "O" + sub(4)
CH3CO2H = "CH" + sub(3) + "CO" + sub(2) + "H"
BLANK = "height:2.4em"
Q[1] = dict(marks=14, intro=[
    p("Chromium, Cr, is a transition element. Chromium and its compounds are widely used in many chemical reactions, including its "
      "behaviour as a catalyst.")], parts=[
    ("(a)", p("Define transition element. " + mk(1))),
    ("(b)", p("Cr exists as four stable isotopes.")),
    ("(b)(i)", p("The most common isotope of Cr is chromium-52.") +
               p("Determine the number of protons, neutrons and electrons in an atom of chromium-52. " + mk(1)) +
               p("number of protons:") + p("neutrons:") + p("electrons:")),
    ("(b)(ii)", p("Describe how an atom of chromium-54 differs from an atom of chromium-52. Refer to numbers of particles in your answer. " + mk(1))),
    ("(b)(iii)", p("Atoms of " + sup("52") + "Cr, " + sup("53") + "Cr and " + sup("54") + "Cr make up more than 95% of naturally occurring "
                   "chromium atoms. The " + i("A") + sub("r") + " of naturally occurring Cr is 51.996.") +
                 p("Suggest a possible fourth stable isotope of chromium. " + mk(1))),
    ("(c)(i)", p("Complete Table 1.1 to show the total number of " + b("unpaired") + " electrons in the 3d and 4s orbitals of an isolated "
                 "gaseous Cr atom and a " + CR3 + " ion. " + mk(1)) +
               cap("Table 1.1") +
               table(tr(th("species", 'rowspan="2"'), th("number of " + b("unpaired") + " electrons", 'colspan="2"')),
                     tr(th("3d"), th("4s")),
                     tr(td("Cr", BLANK), td(""), td("")),
                     tr(td(CR3, BLANK), td(""), td("")))),
    ("(c)(ii)", p("Complete the diagram to show the relative energies of the 3d orbitals in an isolated " + CR3 + " ion and in " + CR3 +
                  " in an octahedral complex. " + mk(1)) + FIG),
    ("(c)(iii)", p("On Fig. 1.1, sketch the shape of " + b("one") + " 3d orbital in " + CR3 + " in an octahedral complex with the higher "
                   "energy. " + mk(1)) + FIG + cap("Fig. 1.1")),
    ("(d)", p("The dianion " + b("L") + " can act as a tridentate ligand.") + FIG + cap("Fig. 1.2")),
    ("(d)(i)", p("On Fig. 1.2, indicate the positions of the " + b("three") + " lone pairs of electrons on " + b("L") + " that can form dative "
                 "covalent bonds with transition metal ion. " + mk(1))),
    ("(d)(ii)", p("2 moles of dianion " + b("L") + ", C" + sub(4) + "H" + sub(5) + "NO" + sub(4) + sup("2" + M) + ", react with 1 mole of aqueous "
                  "chromium(" + sr("III") + ") ions, [Cr(H" + sub(2) + "O)" + sub(6) + "]" + sup("3+") + ", in a ligand-exchange reaction to form "
                  "1 mole of complex ion " + b("M") + ".") +
                p("Deduce the formula of the complex ion " + b("M") + ". " + mk(1))),
    ("(d)(iii)", p("Suggest the H–O–H bond angle in [Cr(H" + sub(2) + "O)" + sub(6) + "]" + sup("3+") + ". Explain your answer. " + mk(1))),
    ("(e)(i)", p("Explain why chromium forms compounds in both the +2 and the +3 oxidation states. " + mk(1)),
     p("The mineral chromite contains a compound which has the formula " + FECRN + ". The oxidation state of iron in " + FECRN + " is +2.") +
     p("A sample of 4.18 g of " + FECRN + " is dissolved in an excess of sulfuric acid. The resulting solution is made up to 250 " + CM3 +
       ". This is solution " + b("N") + ".") +
     p("All the Fe" + sup("2+") + " ions in 25.0 " + CM3 + " of solution " + b("N") + " are oxidised to Fe" + sup("3+") + " ions by 18.7 " + CM3 +
       " of 0.0200 " + MDM + " KMnO" + sub(4) + ".") +
     p("One MnO" + sub(4) + sup(M) + " ion reacts with five Fe" + sup("2+") + " ions. Assume no other oxidation reaction occurs.")),
    ("(e)(ii)", p("Calculate the number of moles of Fe" + sup("2+") + " ions in 25.0 " + CM3 + " of solution " + b("N") + ". " + mk(1))),
    ("(e)(iii)", p("Calculate the " + i("M") + sub("r") + " of " + FECRN + " and use your answer to deduce the value of " + i("n") + ". " + mk(2))),
])

# ---------------------------------------------------------------- Q2  (12)
CLF3 = CL + "F" + sub(3)
Q[2] = dict(marks=12, intro=[], parts=[
    ("(a)", p("Hydrogen iodide decomposes on heating.")),
    ("(a)(i)", p("Write an equation for this decomposition and describe the observation. " + mk(1))),
    ("(a)(ii)", p("State and explain the trend in thermal stability of the hydrogen halides, H" + CL + ", HBr and HI. " + mk(2))),
    ("(b)", p("Group 17 elements form many interhalogen compounds such as " + CLF3 + " and BrC" + L + ".") +
            p("The central atom in " + CLF3 + " is surrounded by five pairs of electrons arranged in a trigonal bipyramidal shape. A trigonal "
              "bipyramidal arrangement is shown in Fig. 2.1.") + FIG + cap("Fig. 2.1") +
            p("Three different molecular arrangements of " + CLF3 + " are possible.")),
    ("(b)(i)", p("Complete Table 2.1 and draw clear diagrams of these three molecular arrangements, each showing the five pairs of "
                 "electrons. Indicate with a tick (✓) the arrangement(s), if any, that would result in a molecule with no dipole moment. " + mk(2)) +
               cap("Table 2.1") +
               table(tr(th("arrangement"), th("1"), th("2"), th("3")),
                     tr(td("possible molecular arrangements of " + CLF3), td("", "height:7em"), td(""), td("")),
                     tr(td("molecular arrangement with no dipole moment"), td("", "height:4em"), td(""), td("")))),
    ("(b)(ii)", p("Apply the principles of Valence Shell Electron Pair Repulsion (VSEPR) theory to discuss the relative stabilities of these "
                  "three possible arrangements. " + mk(2))),
    ("(c)", p("Magnesium, aluminium and silicon are three adjacent elements in the Periodic Table.")),
    ("(c)(i)", p("Describe what you would observe when water is added to separate samples of the chlorides of these three elements.") +
               p("Suggest the pH of the resulting solutions and write equations where appropriate. " + mk(3))),
    ("(c)(ii)", p("By considering the behaviour of the chlorides in " + b("(c)(i)") + ", suggest the pH of the resultant solution when water "
                  "is added to iron(" + sr("III") + ") chloride. Explain your answer, using relevant data from the " + DBK + ". " + mk(2))),
])

# ---------------------------------------------------------------- Q3  (19)
H3O = "H" + sub(3) + "O" + sup("+")
OHM = "OH" + sup(M)
CH3CO2M = "CH" + sub(3) + "CO" + sub(2) + sup(M)
HOCH2 = "HOCH" + sub(2) + "CH" + sub(2) + "OH"
BOX = "height:7em"
Q[3] = dict(marks=19, intro=[], parts=[
    ("(a)", p("The values of the acid dissociation constant, " + K + sub("a") + ", for some acids are given below.") +
            p(b("These data are also relevant to question 4.")) + FIG),
    ("(a)(i)", p("Draw labelled diagrams to show how orbitals overlap to form a σ (sigma) bond and a π (pi) bond in C=O bond in "
                 "ethanoic acid. " + mk(2)) +
               table(tr(td("", BOX), td("", BOX)), tr(td("a σ (sigma) bond"), td("a π (pi) bond")))),
    ("(a)(ii)", p("Explain why fluoroethanoic acid has a lower p" + K + sub("a") + " value than ethanoic acid. " + mk(2))),
    ("(a)(iii)", p("Draw the displayed formula of the mono-anion produced when 2-hydroxybenzoic acid dissociates in water, and use your "
                   "formula to suggest an explanation why the p" + K + sub("a1") + " value of 2-hydroxybenzoic acid is lower than the p" + K +
                   sub("a1") + " value of 3-hydroxybenzoic acid. " + mk(2))),
    ("(a)(iv)", p("Suggest why benzoic acid has a very low solubility in water. " + mk(2))),
    ("(b)", p("Ethanoic acid, " + CH3CO2H + ", is a weak acid commonly found in vinegar. It is also widely used in the food and chemical "
              "industries.")),
    ("(b)(i)", p("Write an equation to show the reaction of ethanoic acid with water. " + mk(1))),
    ("(b)(ii)", p("Calculate the pH of a solution containing 0.0180 " + MDM + " " + CH3CO2H + ". " + mk(1))),
    ("(c)", p("A buffer solution containing a mixture of " + CH3CO2H + " and CH" + sub(3) + "CO" + sub(2) + "Na is prepared as follows. A "
              "solution of 300 " + CM3 + " of " + CH3CO2H + " is mixed with 200 " + CM3 + " of 0.125 " + MDM + " CH" + sub(3) + "CO" + sub(2) +
              "Na. The buffer solution prepared has pH 5.70.")),
    ("(c)(i)", p("Write two equations to show how the solution prepared behaves as a buffer when small amounts of " + H3O + "(aq) and " +
                 OHM + "(aq) are separately added to it. " + mk(1))),
    ("(c)(ii)", p("Calculate the initial concentration, in " + MDM + ", of " + CH3CO2H + " used. " + mk(2))),
    ("(d)", p("Ethane-1,2-diol has the following structure.") + c(HOCH2) + c("ethane-1,2-diol")),
    ("(d)(i)", p("Ethane-1,2-diol undergoes free radical substitution to form HOCH" + sub(2) + "CH(C" + L + ")(OH).") +
               p("State the type of isomerism exhibited by HOCH" + sub(2) + "CH(C" + L + ")(OH) and draw the isomers to illustrate this "
                 "isomerism. " + mk(2)),
     p("Ethane-1,2-diol can be converted to compound " + b("C") + " in a three-step process as shown below.") + FIG),
    ("(d)(ii)", p("Name the type of reaction in step I. " + mk(1))),
    ("(d)(iii)", p("Suggest reagents and conditions for step I. " + mk(1))),
    ("(d)(iv)", p("Draw the skeletal formulae of the intermediate " + b("B") + " and the organic product " + b("C") + ". " + mk(2)) +
                table(tr(td("", BOX), td("", BOX)), tr(td("intermediate " + b("B")), td("organic product " + b("C"))))),
])

# ---------------------------------------------------------------- Q4  (11)
Q[4] = dict(marks=11, intro=[
    p(b("Use of the data in question 3 is relevant to parts of this question."))], parts=[
    ("(a)", p("Compound " + b("X") + " has the following structure.") + FIG),
    ("(a)(i)", p("State the hybridisation of the carbon atom labelled with * in compound " + b("X") + ". " + mk(1))),
    ("(a)(ii)", p("Draw the structural formula of the organic product formed when compound " + b("X") + " reacts with HBr(g) under "
                  "heating. " + mk(1))),
    ("(a)(iii)", p("Write an equation for the reaction between compound " + b("X") + " with: " + mk(2)) +
                 ul("Na" + sub(2) + "CO" + sub(3) + "(aq)", "excess I" + sub(2) + "(aq), NaOH(aq), warm")),
    ("(b)", p(b("E") + " is an aromatic ester with molecular formula C" + sub(8) + "H" + sub(8) + "O" + sub(2) + ".") +
            p(b("E") + " is first hydrolysed with NaOH(aq) and the resulting mixture was then acidified with dilute sulfuric acid. "
              "Methanoic acid, HCO" + sub(2) + "H, is " + b("not") + " among the products.")),
    ("(b)(i)", p("Use this information to suggest " + b("two") + " possible structural formulae for the ester " + b("E") + ". " + mk(2)) +
               table(tr(td("", BOX), td("", BOX)), tr(td("structure " + b("E1")), td("structure " + b("E2"))))),
    ("(b)(ii)", p("For each of your compounds " + b("E1") + " and " + b("E2") + ", give the structural formulae of the organic products that "
                  "would be formed on heating it with an excess of NaOH(aq). " + mk(2)) +
                table(tr(td("mixture from " + b("E1") + " produces"), td("mixture from " + b("E2") + " produces")),
                      tr(td("", BOX), td("", BOX)))),
    ("(c)", p("Suggest what will be formed if CO" + sub(2) + " is bubbled through " + b("each") + " of the mixtures formed in " + b("(b)(ii)") +
              ". If nothing is formed, write ‘no reaction’.") +
            p("Draw the structural formulae of the products formed in each mixture. If nothing is formed, write “no reaction”. Explain your "
              "answers. " + mk(3)) +
            table(tr(td("mixture from " + b("E1") + " produces"), td("mixture from " + b("E2") + " produces")),
                  tr(td("", BOX), td("", BOX)))),
])

# ---------------------------------------------------------------- Q5  (19)
NACL = "NaC" + L
Q[5] = dict(marks=19, intro=[
    p("Modern submarines are able to remain underwater for months without the need to surface for air due to advanced air purification "
      "technologies, which provide the crew with a continuous supply of oxygen gas and remove carbon dioxide from the air.")], parts=[
    ("(a)", p("The primary source of oxygen gas comes from an electrical oxygen generator. It works by the electrolysis of seawater, which "
              "contains " + NACL + ". A membrane is present which prevents the mixing of the products formed at the anode and cathode.")),
    ("(a)(i)", p("Define the term standard electrode potential of a half-cell. " + mk(1))),
    ("(a)(ii)", p("Use relevant " + i("E") + STD + " data from the " + DBK + " to suggest why oxygen is formed preferentially at the "
                  "anode. Explain your answer. " + mk(1)),
     p("In an experiment, a sample of seawater was electrolysed over a period of 120 hours. During the experiment, no additional seawater "
       "was introduced.") +
     p("Fig. 5.1 shows how the concentration of dissolved chloride ions changes over this period of time.") + FIG + cap("Fig. 5.1")),
    ("(a)(iii)", p("Describe the trend observed in Fig. 5.1 when the sample of seawater was electrolysed from 0 to 90 h. " + mk(1))),
    ("(a)(iv)", p("By considering the reactions at the cathode and anode, suggest an explanation for the trend described in " + b("(a)(iii)") +
                  ". " + mk(1))),
    ("(a)(v)", p("Suggest and explain how the composition of the products at the anode will change as the experiment proceeds from 0 to "
                 "90 h. " + mk(2))),
    ("(a)(vi)", p("Apart from the evolution of gases, a white solid will be observed in the electrolytic setup from 90 h onwards when the "
                  "concentration of dissolved chloride ions remains unchanged.") +
                p("Suggest the identity of the solid. " + mk(1)),
     p("An advancement to this method involves adding NaOH to the sample of seawater prior to electrolysis. At a very high concentration "
       "of NaOH, two observations were made.") +
     p(b("Observation 1") + ": The concentration of dissolved chloride ions was significantly reduced.") +
     p(b("Observation 2") + ": Only oxygen gas was produced at the anode. No chlorine gas was produced.") +
     p("At sufficiently high concentration of ions, the following equilibrium is established.") +
     ceqn(NACL + "(s) " + EQ + " Na" + sup("+") + "(aq) + " + CL + sup(M) + "(aq)")),
    ("(a)(vii)", p("Explain " + b("Observation 1") + " using the information given. " + mk(1))),
    ("(a)(viii)", p("Use relevant " + i("E") + STD + " data from the " + DBK + " to suggest why the high concentration of NaOH favoured the "
                    "production of oxygen gas while preventing the production of chlorine gas, as seen in " + b("Observation 2") +
                    ". Explain your answer. " + mk(1))),
    ("(b)", p("In submarines, carbon dioxide is removed by treating the air with an aqueous solution of ethanolamine, HOCH" + sub(2) + "CH" +
              sub(2) + "NH" + sub(2) + ".") +
            p("Ethanolamine is produced industrially by the reaction between ammonia and ethylene oxide.") + FIG +
            p("A possible mechanism of the reaction is shown in Fig. 5.2.") + FIG + cap("Fig. 5.2")),
    ("(b)(i)", p("Suggest the rate equation for the reaction between ammonia and ethylene oxide. " + mk(1))),
    ("(b)(ii)", p("State the units of the rate constant for the equation you have written in " + b("(b)(i)") + ". " + mk(1))),
    ("(b)(iii)", p("When ammonia is not used in excess, the reaction between ammonia and ethylene oxide gives a mixture of nitrogen-containing "
                   "products.") +
                 p("Suggest the structure of one such product. " + mk(1)),
     p("The carbon dioxide in the air in the submarine is continuously removed by cycling the air through a two-chamber system containing "
       "aqueous ethanolamine, as shown in Fig. 5.3.") + FIG + cap("Fig. 5.3") +
     p("In the chambers, ethanolamine undergoes a reversible reaction with carbon dioxide as shown below.") + FIG +
     p("The equilibrium constant, " + K + sub("c") + ", of this reaction varies with temperature and is illustrated in Fig. 5.4.") + FIG +
     cap("Fig. 5.4")),
    ("(b)(iv)", p("Write an expression for " + K + sub("c") + ". " + mk(1))),
    ("(b)(v)", p("Determine the numerical value of " + K + sub("c") + " from the graph at 60 °C. " + mk(1))),
    ("(b)(vi)", p("Calculate the percentage of carbon dioxide removed in chamber " + b("A") + " at 60 °C. Assume the concentration of "
                  "ethanolamine remained constant at 5 " + MDM + ". " + mk(2))),
    ("(b)(vii)", p("Use information from Fig. 5.4 to deduce whether the reaction between ethanolamine and carbon dioxide is exothermic or "
                   "endothermic. " + mk(2))),
    ("(b)(viii)", p("The two chambers need to have a temperature difference of at least 40 °C to function optimally.") +
                  p("Suggest whether chamber " + b("B") + " should be at a higher or lower temperature. Explain your answer. " + mk(1))),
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
EXTRA_TEXT = {(1, "(c)(ii)"): "energy isolated Cr3+ ion Cr3+ in an octahedral complex",
              (1, "(c)(iii)"): "x y z",
              (1, "(d)"): "L O- O O- N H",
              (3, "(a)"): "acid formula pKa carbonic acid H2CO3 6.35 ethanoic acid CH3CO2H 4.76 fluoroethanoic acid CH2FCO2H 2.59 phenol 10.0 "
                          "benzoic acid 4.17 2-hydroxybenzoic acid pKa1 = 2.97 pKa2 = 13.4 3-hydroxybenzoic acid pKa1 = 3.85 pKa2 = 9.50",
              (3, "(d)(i)"): "step I HO2C-CO2H step II B step III H2NCH2NH2 C (C3H4O2N2) + 2HCl",
              (4, "(a)"): "OH CH(OH)CH3 CO2H compound X",
              (5, "(a)(ii)"): "[Cl-] / mol dm-3 time / h 0 90 120",
              (5, "(b)"): "NH3 ethylene oxide ethanolamine H2N OH Step 1 slow Step 2 fast H3N+ O-",
              (5, "(b)(iii)"): "CO2-free CO2 gas chamber A chamber B outlet for ethanolamine ethanolamine droplet air from submarine "
                               "aqueous ethanolamine with CO2 aqueous ethanolamine without CO2 HO NH2 (aq) CO2 (aq) HO N H C O OH (aq) "
                               "Kc / mol-1 dm3 temperature / °C"}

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
assert [r["marks"] for r in rows] == [14, 12, 19, 11, 19]
assert sum(r["marks"] for r in rows) == 75
(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks,", len(plan), "assets,",
      sum(len(r["parts"]) for r in rows), "labelled parts")
for a in plan: print("  Q%d %-6s ord %d  %s" % (a["question"], a["slot"], a["ordinal"], a["storage_path"]))
