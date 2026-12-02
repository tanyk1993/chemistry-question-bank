"""Hand transcription of MI 2024 H2 Prelim Paper 2 (9729/02, 5 structured Q, 75 marks, Millennia Institute, 10 Sep 2024)
-> questions.json + asset_plan.json. Typed from the school's Word file and the Word-exported PDF (QP with the school's answers
typed in, answers painted blue / red / yellow). Same output contract as build_yijc26_p2.py, i.e. what gen_parts_migration.py reads.
Run from the repo root:  python3 ingest/build_mi24_p2.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school MI --year 2024 --paper 2 --level H2 --skip-assets=false

QUESTION TEXT ONLY. The Word PDF carries the school's answers; only the black (colour 0) text of the PDF is question text
(checked by extracting spans by colour: blue 0000CC = answers, red = marks, magenta = tick notes, yellow = answer pictures).
Not typed: every blue / red / yellow item (answers, mark notes, answer drawings).

Conventions (claude/style-guide.md; same as build_yijc26_p2.py):
  * stem = intro blocks, then one div.qpart per part that has text of its own; a bare label that only introduces sub-parts is a lead-in part;
  * [n] is a span.mk written at the end of the instruction sentence that asks for the work (a mark printed under a figure or table
    goes there too);
  * every figure is a block <div class="fig"> placeholder, caption typed as a centred bold p.c; a structure's own label is inside the snip;
  * answer lines and drawing space are NOT reproduced (2(a)(i) dot-and-cross space, 2(c)(i) mechanism space, 3(b)(ii) none);
    blank answer cells ARE typed (Table 1.2 [H+] column, Table 2.1 oxidation numbers, the F / G boxes of 5(g)); the step 2 /
    step 3 / rate-determining step lines of 1(b) are printed in the paper and typed;
  * asset slot = part label without brackets ('c', 'ciii', 'dii'), 'd2' for a second figure in a part;
  * unlabelled text printed between two parts is a tail after the part before it.
Typography as the other builders: x -> multiplication sign, hyphen / en dash minus -> U+2212, "25 oC" -> "25 °C", italic element l,
standard-state sign for the small raised o on E.
School grammar / spelling slips corrected (user: "make grammar/spelling changes", 2026-12-02; veto-able):
  1(b) "below are some information" -> "below is some information" (+ full stop after "reaction");
  1(c) "hence used as a food additive" -> "hence is used as a food additive";
  1(c)(i) "isomerism that ... acid shows" -> "show";  1(c)(iii) "In the industry" -> "In industry";
  3(a)(v) "potassium(VII) manganate" -> "potassium manganate(VII)";  3(b) comma added before "which are commonly used";
  3(b) "vapourised" -> "vaporised";  3(b)(iv) subscripted comma in "NO(NR2)3," -> normal comma;
  4(b)(iii) "Gibbs Free Energy" -> "Gibbs free energy";  5 "very diffused" -> "very diffuse", "properties as d–block" -> "properties to d-block".
Snips (crop_mi24_p2_questions.py): the yellow answer pictures of 1(c)(iii) (the empty box) and 3(a)(v) (the B and C boxes) are whited
out so the snip shows the empty boxes; Fig. 4.2 is the school's raster with the dotted NH3 answer curve and its label removed.
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "MI", "H2", "P2", 2024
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
H2O = "H" + sub(2) + "O"
O2 = "O" + sub(2)
CO2 = "CO" + sub(2)
IO3 = "IO" + sub(3) + sup(M)
IM = "I" + sup(M)
FE2 = "Fe" + sup("2+"); FE3 = "Fe" + sup("3+")
PCL5 = "PC" + L + sub(5); PCL3 = "PC" + L + sub(3)
HCL = "HC" + L
AGCL = "AgC" + L
NH3 = "NH" + sub(3)
HCN = "HCN"
CEL = "°C"
def conc(sp): return "[" + sp + "] / " + MDM

Q = {}   # qn -> dict(marks, intro=[blocks], parts=[(label, html[, tail])])
# ---------------------------------------------------------------- Q1  (15)
Q[1] = dict(marks=15, intro=[], parts=[
    ("(a)", p("Table salt can be fortified with iodine to supplement the diet. Common iodine chemicals used to fortify salt are sodium or "
              "potassium iodate(V).") +
            p("Aqueous acidified iodate(V) ions, " + IO3 + ", react with iodide ions, as shown.") +
            c(IO3 + " + 6H" + sup("+") + " + 5" + IM + " → 3I" + sub(2) + " + 3" + H2O) +
            p("The initial rate of this reaction is investigated. Table 1.1 shows the results obtained.") +
            cap("Table 1.1") +
            table(tr(th("Expt"), th(conc(IO3)), th(conc("H" + sup("+"))), th(conc(IM)),
                     th("initial rate / mol dm" + sup(M + "3") + " min" + sup(M + "1"))),
                  tr(td("1"), td("0.0400"), td("0.0150"), td("0.0250"), td("4.20 × 10" + sup(M + "2"))),
                  tr(td("2"), td("0.0200"), td("0.0150"), td("0.0250"), td("2.10 × 10" + sup(M + "2"))),
                  tr(td("3"), td("0.0200"), td("0.0150"), td("0.0500"), td("8.40 × 10" + sup(M + "2")))) +
            p("It is known that the reaction is second order with respect to hydrogen ions.")),
    ("(a)(i)", p("Determine the order of the reaction with respect to " + IO3 + " and " + IM + " ions. Explain your reasoning. " + mk(2))),
    ("(a)(ii)", p("Hence, write the rate equation for the reaction. " + mk(1)),
     p("The reaction is then repeated at the same temperature but at different pH.") +
     p("Table 1.2 lists the concentrations of " + IO3 + ", " + IM + " and the pH at which the experiments are carried out.") +
     cap("Table 1.2") +
     table(tr(th("Expt"), th(conc(IO3)), th(conc(IM)), th("pH"), th(conc("H" + sup("+")))),
           tr(td("4"), td("0.0400"), td("0.0250"), td("1.0"), td("")),
           tr(td("5"), td("0.0400"), td("0.0250"), td("2.0"), td("")))),
    ("(a)(iii)", p("Complete Table 1.2 with the concentrations of H" + sup("+") + " ions in experiments 4 and 5. " + mk(1))),
    ("(a)(iv)", p("Calculate the value of " + frac("rate at pH 1.0", "rate at pH 2.0") + ". " + mk(1))),
    ("(b)", p("In an aqueous solution, iron(III) ions react with iodide ions as shown.") +
            c("2" + FE3 + " + 2" + IM + " → 2" + FE2 + " + I" + sub(2)) +
            p("The kinetics of this reaction were investigated and below is some information about the reaction.") +
            ul("The reaction is first order with respect to " + FE3 + " and second order with respect to " + IM + ".",
               "The mechanism for this reaction has three steps.",
               "Each step involves only two ions reacting together.") +
            p("The first step of the mechanism has been written for you.") +
            p("Suggest equations for the remaining two steps of this mechanism and identify the rate-determining step. " + mk(3)) +
            p("step 1: " + FE3 + " + " + IM + " ⇌ FeI" + sup("2+")) +
            p("step 2:") + p("step 3:") + p("rate-determining step:")),
    ("(c)", p("Fumaric acid is a white solid that occurs widely in nature and has a fruit-like taste and hence is used as a food additive. "
              "Maleic acid is a stereoisomer of fumaric acid.") + FIG),
    ("(c)(i)", p("State the type of isomerism that fumaric acid and maleic acid show. " + mk(1))),
    ("(c)(ii)", p("Fumaric acid has a melting point of 286 " + CEL + " while maleic acid has a melting point of 131 " + CEL + ".") +
                p("With the aid of a suitable diagram, suggest why maleic acid has a lower melting point than fumaric acid. " + mk(2))),
    ("(c)(iii)", p("In industry, maleic acid is obtained by reacting maleic anhydride, C" + sub(4) + "H" + sub(2) + "O" + sub(3) +
                   ", with water.") +
                 p("Suggest a possible structure of maleic anhydride. " + mk(1)) + FIG,
     p("The atom economy of a reaction is a measure of the amount of starting materials that end up as useful products. It is important "
       "for sustainable development and for economic reasons to use reactions with high atom economy.") +
     p("The percentage atom economy of a reaction is calculated with the following equation.") +
     c("atom economy = " + frac("mass of desired product", "total mass of products") + " ×100%") +
     p("Maleic anhydride can be obtained industrially by the oxidation of butane (reaction 1.1) or benzene (reaction 1.2).") +
     p(b("reaction 1.1") + EM + "C" + sub(4) + "H" + sub(10) + " + 3½ " + O2 + " → C" + sub(4) + "H" + sub(2) + "O" + sub(3) + " + 4" + H2O) +
     p(b("reaction 1.2") + EM + "C" + sub(6) + "H" + sub(6) + " + 4½ " + O2 + " → C" + sub(4) + "H" + sub(2) + "O" + sub(3) + " + 2" + H2O + " + 2" + CO2)),
    ("(c)(iv)", p("Calculate the atom economy for each reaction and suggest which reaction is preferred. " + mk(2))),
    ("(c)(v)", p("Suggest another reason why the reaction you selected in " + b("(iv)") + " is preferred. " + mk(1))),
])

# ---------------------------------------------------------------- Q2  (17)
Q[2] = dict(marks=17, intro=[
    p("The Andrussow process involves heating a mixture of methane, ammonia and oxygen over a platinum catalyst at 1200 " + CEL +
      " to generate hydrogen cyanide."),
    c("2CH" + sub(4) + " + 2" + NH3 + " + 3" + O2 + " → 2HCN + 6" + H2O)], parts=[
    ("(a)(i)", p("Draw a dot-and-cross diagram of HCN and state its shape. " + mk(2))),
    ("(a)(ii)", p("Given that the oxidation number of hydrogen remains at +1 throughout the reaction, complete Table 2.1 with the oxidation "
                  "numbers of carbon, nitrogen and oxygen in the reactants and products. " + mk(2)) +
                cap("Table 2.1") +
                table(tr(th(""), th("carbon"), th("nitrogen"), th("oxygen")),
                      tr(td("oxidation number of element in reactant"), td(""), td(""), td("")),
                      tr(td("oxidation number of element in product"), td(""), td(""), td("")))),
    ("(b)", p("Hydrogen cyanide is a weak acid in aqueous solution.")),
    ("(b)(i)", p("State what is meant by the term " + i("weak acid") + ". " + mk(1))),
    ("(b)(ii)", p("The pH of a solution of 0.10 " + MDM + " HCN is 5.10.") +
                p("Calculate the acid dissociation constant, " + K + sub("a") + ", of HCN. " + mk(2))),
    ("(c)", p("The reaction between propanone and HCN produces 2-hydroxy-2-methylpropanenitrile.") +
            c("(CH" + sub(3) + ")" + sub(2) + "CO + HCN → (CH" + sub(3) + ")" + sub(2) + "C(OH)CN")),
    ("(c)(i)", p("Describe the mechanism for this reaction between propanone and HCN.") +
               p("Show all charges and relevant lone pairs and show the movement of electron pairs by using curly arrows. " + mk(3))),
    ("(c)(ii)", p("State the hybridisation state of the carbonyl carbon in propanone. " + mk(1))),
    ("(c)(iii)", p("Suggest whether 2-hydroxy-2-methylpropanenitrile produced through this reaction will rotate plane-polarised light. " + mk(1))),
    ("(d)", p("Sodium thiosulfate, Na" + sub(2) + "S" + sub(2) + "O" + sub(3) + ", is administered as a treatment of cyanide poisoning. It converts the "
              "cyanide ion to the less toxic thiocyanate ion. This process is facilitated by the enzyme rhodanese found in the kidney and "
              "liver via a two-step process.") +
            p("In the first step, thiosulfate is reduced by the thiol group present on cysteine-247 of rhodanese to form a persulfide.") + FIG +
            p("In the second step, the persulfide reacts with cyanide to produce thiocyanate.") + FIG),
    ("(d)(i)", p("Explain why the reaction between thiosulfate and cyanide ions occurs slowly in the absence of rhodanese. " + mk(1))),
    ("(d)(ii)", p("Fig. 2.1 shows how the rate of the reaction varies with increasing concentrations of sodium thiosulfate.") + FIG + cap("Fig. 2.1") +
                p("Explain why the graph in Fig. 2.1 levels off at high concentrations of sodium thiosulfate. " + mk(1))),
    ("(e)", p("Hydrogen cyanide can be oxidised to form cyanogen, a highly toxic gas.") +
            p("Cyanogen is composed of 46.2% carbon and 53.8% nitrogen by mass.")),
    ("(e)(i)", p("Determine the empirical formula for cyanogen. " + mk(1))),
    ("(e)(ii)", p("At 25 " + CEL + " and 101 kPa, 1.05 g of cyanogen occupies 0.500 dm" + sup(3) + ".") +
                p("Calculate the relative molecular mass of cyanogen, and hence deduce its molecular formula. " + mk(2))),
])

# ---------------------------------------------------------------- Q3  (15)
Q[3] = dict(marks=15, intro=[], parts=[
    ("(a)", p("The following is a procedure for the preparation of potassium chlorochromate (KCC), KCrO" + sub(3) + "C" + L + ", also called "
              "Péligot’s salt in recognition of the French chemist who discovered it.") +
            table(tr(td("Place 6.0 g of potassium dichromate(VI) in a 100 cm" + sup(3) + " beaker. Slowly add 8.0 g of concentrated hydrochloric "
                        "acid and 1.0 cm" + sup(3) + " water and warm the mixture gently. If this is done carefully, the dichromate(VI) will "
                        "dissolve without the evolution of chlorine. On cooling the beaker in an ice bath, orange-red crystals of Péligot’s "
                        "salt will be deposited."))) +
            p("However, the procedure suggests that strong heating may cause chlorine gas to be formed.")),
    ("(a)(i)", p("Write an overall ionic equation for the production of chlorine gas from the reaction between K" + sub(2) + "Cr" + sub(2) + "O" +
                 sub(7) + " and " + HCL + ". " + mk(1))),
    ("(a)(ii)", p("Calculate the standard cell potential, " + EO + ", for the reaction in " + b("a(i)") + ". " + mk(1))),
    ("(a)(iii)", p("Using dilute " + HCL + "(aq) in the above process will prevent the production of chlorine gas. Suggest why this is so. " + mk(1))),
    ("(a)(iv)", p("Predict if it is possible to prepare the bromine equivalent of Péligot’s salt by using HBr in place of " + HCL + ". " + mk(1)),
     p("KCC supported on silica gel is used to selectively oxidise alcohols to their carbonyl compounds without further oxidation to "
       "carboxylic acids.")),
    ("(a)(v)", p("Compound " + b("A") + " can undergo oxidation with KCC on silica and acidified potassium manganate(VII) but the organic "
                 "product formed in each reaction is different.") +
               p("Compound " + b("B") + " has the molecular formula C" + sub(11) + "H" + sub(10) + "O" + sub(2) + " and compound " + b("C") +
                 " has the molecular formula C" + sub(8) + "H" + sub(6) + "O" + sub(4) + ".") +
               p("Deduce the structures of " + b("B") + " and " + b("C") + ". " + mk(2)) + FIG),
    ("(b)", p("Phosphorus is an element in Group 15. It forms two chlorides, " + PCL3 + " and " + PCL5 + ", which are commonly used in "
              "qualitative analysis to test for specific organic functional groups.")),
    ("(b)(i)", p("With the aid of a relevant equation, describe what would be observed when " + PCL5 + " is added to a beaker of water "
                 "containing a few drops of methyl orange. " + mk(2)),
     p("An organic compound, " + b("D") + ", C" + sub(i("n")) + "H" + sub("2" + i("n") + "+2") + "O, was vaporised and 10 cm" + sup(3) +
       " of the vapour was burnt in excess oxygen and cooled to room temperature and pressure. A contraction of 20 cm" + sup(3) +
       " in volume was observed as the reaction mixture was shaken with sodium hydroxide. White fumes are produced when " + b("D") +
       " reacted with " + PCL5 + ".")),
    ("(b)(ii)", p("State the identity of compound " + b("D") + ". " + mk(1))),
    ("(b)(iii)", p("Hence write a balanced equation for the reaction between " + PCL5 + " and " + b("D") + ". " + mk(1)),
     p("Phosphoramides are compounds in which one or more of the OH groups of phosphoric acid, H" + sub(3) + "PO" + sub(4) + ", have been "
       "replaced with an amino or substituted amino group. A common example is phosphoric triamides, PO(NR" + sub(2) + ")" + sub(3) +
       ", where R represents an alkyl group.")),
    ("(b)(iv)", p("Explain why the nitrogen equivalent of phosphoric triamides, NO(NR" + sub(2) + ")" + sub(3) + ", does not exist. " + mk(1))),
    ("(b)(v)", p("Explain why phosphoric triamides, PO(NR" + sub(2) + ")" + sub(3) + ", cannot be produced by reacting phosphoric acid with an "
                 "amine. " + mk(1))),
    ("(c)", p("Silver nitrate is commonly used to test for the presence of halides. In the presence of halides, a precipitate of sparingly "
              "soluble silver halide would be formed.") +
            p("A mixture of water and solid silver chloride is shaken and left to equilibrate at 25 " + CEL + ". The resulting mixture was then "
              "filtered to obtain a saturated solution of silver chloride.")),
    ("(c)(i)", p("Write an expression for the solubility product, " + K + sub("sp") + ", of " + AGCL + ". " + mk(1))),
    ("(c)(ii)", p("Given that the concentration of the saturated solution is 1.33 × 10" + sup(M + "5") + " " + MDM + " at 25 " + CEL +
                  ", calculate the value of " + K + sub("sp") + " for " + AGCL + " at 25 " + CEL + " and state its units. " + mk(2))),
])

# ---------------------------------------------------------------- Q4  (13)
def rxn(label, body, extra=""): return p(b(label) + EM + body + ((EM + EM + extra) if extra else ""))
Q[4] = dict(marks=13, intro=[
    p("Hydrogen is considered a clean fuel because it only produces water upon combustion."),
    p("The current method of large-scale production of hydrogen is through steam methane reforming followed by the water-gas shift reaction."),
    p("Methane, the main component of natural gas, is first reacted with steam (reaction 4.1)."),
    rxn("reaction 4.1", "CH" + sub(4) + "(g) + " + H2O + "(g) → CO(g) + 3H" + sub(2) + "(g)", DEL + i("H") + " = +206 kJ mol" + sup(M + "1")),
    p("The carbon monoxide generated is then reacted with more steam in the water-gas shift reaction (reaction 4.2)."),
    rxn("reaction 4.2", "CO(g) + " + H2O + "(g) → " + CO2 + "(g) + H" + sub(2) + "(g)")], parts=[
    ("(a)", p("State the total amount of hydrogen that can be obtained per mole of methane through this entire process. " + mk(1))),
    ("(b)(i)", p("Explain what is meant by the term " + i("entropy") + ". " + mk(1))),
    ("(b)(ii)", p("The value of " + DEL + i("S") + " for reaction 4.1 is +111 J mol" + sup(M + "1") + " K" + sup(M + "1") + ".") +
                p("Explain why the sign of " + DEL + i("S") + " for reaction 4.1 is positive. " + mk(1))),
    ("(b)(iii)", p("Calculate the Gibbs free energy, " + DEL + i("G") + " for reaction 4.1 at 298 K and explain the significance of its sign. " + mk(2)),
     p("Hydrogen that is produced by the method described in reactions 4.1 and 4.2 is referred to as “grey” hydrogen as carbon dioxide is "
       "released during production. However, if the carbon dioxide can be significantly removed, it is then referred to as “blue” hydrogen.") +
     p("Fig. 4.1 shows how calcium oxide is used to capture carbon dioxide to be utilised in industry and how the calcium oxide can be "
       "reused.") + FIG + cap("Fig. 4.1")),
    ("(c)", p("By considering the carbon dioxide capturing process above, suggest if magnesium oxide should be used instead of calcium oxide. "
              "Explain your answer.") +
            p("You may assume that both magnesium oxide and calcium oxide react in the same way with carbon dioxide. " + mk(2)),
     p("In the search for alternatives to hydrogen, ammonia emerged as a promising substitute. Ammonia combusts to form nitrogen gas and water.") +
     p("In March 2024, Fortescue successfully conducted trials involving the use of ammonia, in combination with diesel, as a marine fuel "
       "onboard the Singapore-flagged Fortescue Green Pioneer.")),
    ("(d)", p("State one advantage of using a combination of ammonia and diesel as fuel. " + mk(1))),
    ("(e)", p("State one disadvantage of using ammonia as a fuel. " + mk(1)),
     p("Ammonia can also be used directly in fuel cells.") +
     p("Solid oxide fuel cells (SOFCs) employ a solid oxide material as the electrolyte to transport oxide ions from the cathode to the anode. "
       "Oxygen is fed through the cathode while the chosen fuel is fed through the anode. SOFCs typically operate at high temperatures "
       "ranging from 800 to 1000 " + CEL + ".") +
     p("In SOFCs that utilise ammonia, the ammonia supplied is first thermally decomposed over a catalyst to form nitrogen and hydrogen.") +
     c("2" + NH3 + " → 3H" + sub(2) + " + N" + sub(2)) +
     p("The hydrogen produced from the decomposition of ammonia is then oxidised to form water.")),
    ("(f)", p("Write the equations for the reactions at the cathode and anode. " + mk(2))),
    ("(g)", p("One advantage of ammonia over hydrogen as a fuel in SOFCs is that it can be easily liquefied by applying pressure at room "
              "temperature making transportation much easier.")),
    ("(g)(i)", p("Suggest why ammonia can be easily liquefied at room temperature by compressing it under pressure. " + mk(1))),
    ("(g)(ii)", p("The values of " + i("pV") + " are plotted against " + i("p") + " for an ideal gas and H" + sub(2) + " on Fig. 4.2, where " +
                  i("p") + " is the pressure of the gas and " + i("V") + " is the volume occupied by the gas.") + FIG + cap("Fig. 4.2") +
                p("Sketch a graph on Fig. 4.2, to illustrate how the " + i("pV") + " of " + NH3 + " changes with " + i("p") + ". " + mk(1))),
])

# ---------------------------------------------------------------- Q5  (15)
def cfg(*terms): return " ".join(terms)
def so(n, e): return n + sup(e)
XE = "[Xe]"
LN3 = "Ln" + sup("3+")
Q[5] = dict(marks=15, intro=[
    p("The lanthanoids (Ln) form a series in the Periodic Table comprising the elements from lanthanum to lutetium. They play a vital role in the "
      "manufacturing of smartphones, be it in the phone circuitry or speakers. The vivid red, blue and green colours on the screens can also be "
      "attributed to these metals. In fact, the vibration unit of the phone utilises neodymium, terbium and dysprosium. These elements have "
      "some similar properties to d-block elements."),
    ul("Many of the lanthanoid elements are obtained through heating their trichlorides or trifluorides with calcium at 1000 " + CEL + ".",
       "The electronic configuration of the atoms of lanthanoid elements consists of the electronic configuration of xenon followed by "
       "electrons in the 4f and 6s orbitals and sometimes the 5d orbitals.",
       "There are a total of 7 orbitals in the 4f subshell. As the 4f orbitals are very diffuse, the shielding effect from electrons in these "
       "orbitals is negligible.",
       "All lanthanoids are known to form " + LN3 + " ions and form complex ions such as [Sm(H" + sub(2) + "O)" + sub(9) + "]" + sup("3+") +
       " and [Yb(H" + sub(2) + "O)" + sub(8) + "]" + sup("3+") + ".",
       "While some lanthanoids can occasionally exist in the +4 oxidation state, these are rare and typically unstable. Cerium, however, is "
       "notable for its stable +4 oxidation state, which exists even in aqueous solution.",
       "Many of the complex ions formed from the elements in the lanthanoid series are coloured and this colour can be attributed to f–f "
       "transitions."),
    p("Table 5.1 lists the electronic configurations and ionic radii of eight lanthanoids."),
    cap("Table 5.1"),
    table(tr(th("element"), th("atomic number"), th("electronic configuration"), th("ionic radius, " + LN3 + "/nm")),
          tr(td("Lanthanum, La"), td("57"), td(XE + " " + so("5d", 1) + " " + so("6s", 2)), td("0.115")),
          tr(td("Cerium, Ce"), td("58"), td(XE + " " + so("4f", 2) + " " + so("6s", 2)), td("0.111")),
          tr(td("Gadolinium, Gd"), td("64"), td(XE + " " + so("4f", 7) + " " + so("5d", 1) + " " + so("6s", 2)), td("0.102")),
          tr(td("Terbium, Tb"), td("65"), td(XE + " " + so("4f", 9) + " " + so("6s", 2)), td("0.100")),
          tr(td("Holmium, Ho"), td("67"), td(XE + " " + so("4f", 10) + " " + so("6s", 2)), td("0.097")),
          tr(td("Thulium, Tm"), td("69"), td(XE + " " + so("4f", 13) + " " + so("6s", 2)), td("0.095")),
          tr(td("Ytterbium, Yb"), td("70"), td(XE + " " + so("4f", 14) + " " + so("6s", 2)), td("0.094")),
          tr(td("Lutetium, Lu"), td("71"), td(XE + " " + so("4f", 14) + " " + so("5d", 1) + " " + so("6s", 2)), td("0.093"))),
    p("The electronic configuration of xenon is " + " ".join([so("1s", 2), so("2s", 2), so("2p", 6), so("3s", 2), so("3p", 6), so("3d", 10),
                                                             so("4s", 2), so("4p", 6), so("4d", 10), so("5s", 2), so("5p", 6)]) + ".")], parts=[
    ("(a)", p("The lanthanoids can be described as being in a ‘block’ of the Periodic Table.") +
            p("State the name of this block. " + mk(1))),
    ("(b)", p("Write a balanced equation for the reduction of holmium(III) fluoride, HoF" + sub(3) + ", by calcium. " + mk(1))),
    ("(c)(i)", p("State the electronic configuration of a La" + sup("3+") + " ion. " + mk(1))),
    ("(c)(ii)", p("Hence, suggest why solutions containing [La(H" + sub(2) + "O)" + sub(9) + "]" + sup("3+") + " are colourless. " + mk(1))),
    ("(c)(iii)", p("Suggest a reason why gadolinium has the electronic configuration " + XE + " " + so("4f", 7) + " " + so("5d", 1) + " " + so("6s", 2) +
                   " rather than " + XE + " " + so("4f", 8) + " " + so("6s", 2) + ". " + mk(1))),
    ("(c)(iv)", p("State and explain the trend observed for the ionic radii of the " + LN3 + " ions. " + mk(2))),
    ("(d)", p("Suggest why the complex ions of the lanthanoids can contain more ligands than those of transition metals. " + mk(1))),
    ("(e)", p("Cerium(IV) oxide in catalytic converters helps decrease harmful gas emissions by oxidising carbon monoxide to carbon dioxide "
              "and reducing nitrogen monoxide to oxygen and nitrogen.") +
            p("State a chemical property exhibited by cerium which allows it to behave as a catalyst. " + mk(1))),
    ("(f)", p("Cerium ammonium nitrate (CAN) is used in organic chemistry as a test for alcohol functional groups as it forms a red complex in "
              "the presence of alcohols.") +
            c("(NH" + sub(4) + ")" + sub(2) + "[Ce(NO" + sub(3) + ")" + sub(6) + "] + 3ROH → [Ce(NO" + sub(3) + ")" + sub(4) + "(ROH)" + sub(3) +
              "] + 2NH" + sub(4) + "NO" + sub(3)) +
            c("red complex")),
    ("(f)(i)", p("Given that the nitrate ions act as bidentate ligands, calculate the coordination number of Ce in [Ce(NO" + sub(3) + ")" + sub(6) + "]" +
                sup("2" + M) + ". " + mk(1))),
    ("(f)(ii)", p("An organic compound, " + b("E") + ", with the molecular formula C" + sub(7) + "H" + sub(16) + "O did not react with acidified "
                  "potassium dichromate(VI) solution but gave a red colour with CAN. " + b("E") + " exists as a pair of enantiomers.") +
                p("Deduce a possible structure of " + b("E") + ". " + mk(3))),
    ("(g)", p("The Paal-Knorr reaction involves the reaction of a 1,4-diketone with an amine to form a pyrrole and CAN is used as a catalyst.") + FIG +
            p("where R and R’ are alkyl or aryl groups.") +
            p("Predict the structures of the pyrroles " + b("F") + " and " + b("G") + " formed when the following reactants undergo the "
              "Paal-Knorr reaction. " + mk(2)) + FIG +
            table(tr(td(b("F")), td("", BOX)), tr(td(b("G")), td("", BOX)))),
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
EXTRA_TEXT = {(1, "(c)"): "fumaric acid maleic acid",
              (1, "(c)(iii)"): "maleic anhydride + H2O maleic acid",
              (2, "(d)"): "thiol thiosulfate S2O32- persulfide SH S-SH + CN- cyanide thiocyanate SCN- persulfide thiol",
              (2, "(d)(ii)"): "rate [Na2S2O3]",
              (3, "(a)(v)"): "A KCC on silica heat with KMnO4 + dilute H2SO4 compound B compound C",
              (4, "(b)(iii)"): "CO2 (produced in reaction 4.2) CO2 capture (CaO + CO2 → CaCO3) Transport CaCO3 CO2 utilised "
                               "(e.g. production of urea for fertiliser) CO2 Heating (CaCO3 → CaO + CO2) CaO recycled",
              (4, "(g)(ii)"): "pV p H2 ideal gas",
              (5, "(g)"): "R R 1,4-diketone R'-NH2 CAN R R' pyrrole + R'-NH2 CAN F + NH2 G"}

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
