"""Hand transcription of SAJC 2024 H2 Prelim Paper 2 (9729/02, 27 Aug 2024, 5 structured Q, 75 marks) -> questions.json +
asset_plan.json. The school sent only the ANSWER copy (docx + Word PDF); the question text is the black text of those files.

Run from the repo root:  python3 ingest/build_sajc24_p2.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school SAJC --year 2024 --paper 2 --level H2 --skip-assets=false

Conventions as build_rvhs24_p2.py (printed captions typed, not cropped; [n] as span.mk; answer spaces not reproduced,
but the Q4(e) boxes and the written scaffolds of Q5 are kept).

Wording fixed (user ruling 2026-12-27): 2(b) "iodate-iodine" -> "iodate-iodide"; 3(a)(ii) "A series of experiment was" ->
"A series of experiments was"; 5(a)(i) "kerosene" -> "diesel"; 5(c) "battery consist of" -> "consists of".
Fixed on the standing typo ruling: 5(c) "Fig. 5.2. where" -> "Fig. 5.2, where"; 5(c)(iii) "A LFP battery" -> "An LFP battery".
Kept as printed (user ruling 2026-12-27): 5(c) describes "discharge" with Fe2+ oxidised and Li+ reduced into graphite,
which in a real LFP cell happens on charging.
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "SAJC", "H2", "P2", 2024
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

# ---------------------------------------------------------------- Q1
Q[1] = dict(marks=8, intro=[
    p("Hydrogen sulfide, " + H2S + " is a toxic gas which is commonly formed as a by-product in oil and gas refining industries. "
      "The Claus process has been widely used to remove " + H2S + ". It involves two main reactions as shown."),
    ceqn("Reaction 1:" + EM + "2" + H2S + "(g) + 3O" + sub(2) + "(g) → 2" + SO2 + "(g) + 2" + H2O + LIQ + EM * 3 + H + sub(1)),
    ceqn("Reaction 2:" + EM + "2" + H2S + "(g) + " + SO2 + "(g) → " + frac("3", "8") + S8 + "(s) + 2" + H2O + LIQ + EM * 3 + H + sub(2) +
         " = " + M + "108 " + KJMOL),
], parts=[
    ("(a)", ""),
    ("(a)(i)", p("Use the data in Table 1.1 to calculate the standard enthalpy change of reaction for Reaction 1, " + H + sub(1) + ".") +
               cap("Table 1.1") +
               table(tr(th("Compound"), th(H + sub("f") + " / " + KJMOL)),
                     tr(td(H2S + "(g)"), td(M + "20.2")), tr(td(SO2 + "(g)"), td(M + "296.8")),
                     tr(td(H2O + LIQ), td(M + "285.8"))) + p(mk(2))),
    ("(a)(ii)", p("The standard Gibbs free energy, " + DEL + T("G") + STD + sub(2) + ", for Reaction 2 is " + M + "89.6 " + KJMOL + ".") +
                p("Calculate the entropy change, " + DEL + T("S") + STD + sub(2) + ", for Reaction 2 and explain the significance of its sign "
                  "with respect to the process that is occurring. " + mk(2))),
    ("(b)", p("Besides the Claus process, organic solvents like methanol can also be used to remove " + H2S + ".") +
            p("With reference to the intermolecular forces, explain why methanol is a good solvent to remove " + H2S + ". " + mk(2))),
    ("(c)", p("One of the key advantages of the Claus process is the recovery of " + S8 + ", which is a valuable product that can be used for "
              "other purposes.") +
            p(S8 + " consists of 8 sulfur atoms bonded to each other in a crown conformation as shown in Fig. 1.1.") +
            FIG + cap("Fig. 1.1") +
            p("Use the VSEPR theory to state and explain the shape and bond angle around each S atom in " + S8 + ". " + mk(2))),
])

# ---------------------------------------------------------------- Q2
Q[2] = dict(marks=17, intro=[
    p("Sulfur dioxide, " + SO2 + ", and sulfite, " + SO3 + ", are found in food and beverages as preservatives. Despite this, they may cause "
      "allergic reactions. Hence, the concentration of sulfur dioxide or sulfite in any food and beverages cannot exceed 10 parts per "
      "million (ppm)."),
    p("For this question, 1 ppm refers to 1 g of " + SO3 + " for every 1 000 000 g of food sample."),
], parts=[
    ("(a)", p("Magnesium oxide, aluminium oxide and sulfur dioxide are Period 3 oxides.") +
            p("Describe reactions that illustrate the variation in acid-base behaviour of these three oxides. Write equations for all the "
              "reactions described. " + mk(6))),
    ("(b)", p("To determine the concentration of " + SO3 + ", a food sample is treated to obtain the extracted solution, before being titrated "
              "against potassium iodate-iodide solution, with starch as the indicator.") +
            p("In the presence of strong acid, a solution of potassium iodate(V), KIO" + sub(3) + ", and potassium iodide, KI, will liberate "
              "iodine, " + I2 + ". The equation to represent this is as shown.") +
            ceqn("IO" + sub(3) + sup(M) + " + 5I" + sup(M) + " + 6H" + sup("+") + " → 3" + I2 + " + 3" + H2O) +
            p(SO3 + " which is present in the food sample will react with " + I2 + " to form iodide and sulfate ions. When " + SO3 +
              " has completely reacted, " + I2 + " will then combine with starch to form a blue-black complex, which is the colour seen at the "
              "end-point.") +
            p("The procedures for an experiment on " + SO3 + " analysis are as follows.") +
            table(tr(td("Step&nbsp;1"), td("1.0 kg of food sample was treated to obtain the extracted solution. The solution was diluted to 1 dm" +
                                      sup(3) + " in a volumetric flask.")),
                  tr(td("Step&nbsp;2"), td("0.010 g of KIO" + sub(3) + " was dissolved in water. Excess KI and excess aqueous acid were added to "
                                      "this solution, before making up to 250 cm" + sup(3) + " in a volumetric flask.")),
                  tr(td("Step&nbsp;3"), td("25.0 cm" + sup(3) + " of the food sample solution from Step 1 required 18.00 cm" + sup(3) +
                                      " of acidified potassium iodate-iodide solution to reach end-point.")))),
    ("(b)(i)", p("Write an ionic equation for the reaction between " + SO3 + " and " + I2 + ". " + mk(1))),
    ("(b)(ii)", p("Calculate the concentration, in " + MDM3 + ", of " + SO3 + " in 25.0 cm" + sup(3) + " of the food sample solution. " + mk(3))),
    ("(b)(iii)", p("Calculate the concentration of " + SO3 + " in the food sample in ppm. Hence, state whether the food sample is safe for "
                   "consumption. " + mk(2))),
    ("(c)", p("100 cm" + sup(3) + " of 0.106 " + MDM3 + " sodium sulfite, Na" + sub(2) + "SO" + sub(3) + "(aq), is added to 100 cm" + sup(3) +
              " of 0.500 " + MDM3 + " sodium hydrogensulfite, NaHSO" + sub(3) + "(aq), to produce a buffer solution " + b("X") +
              ". The pH of the resultant solution is 6.5.") +
            p("(" + K + sub("a") + " of HSO" + sub(3) + sup(M) + "(aq) = 6.73 × 10" + sup(M + "8") + " " + MDM3 + " at 298K)")),
    ("(c)(i)", p("Explain what is meant by the term " + T("buffer solution") + ". " + mk(1))),
    ("(c)(ii)", p("Write an equation to show what happens when small amounts of OH" + sup(M) + "(aq) are added to solution " + b("X") + ". " + mk(1))),
    ("(c)(iii)", p("5 cm" + sup(3) + " of 0.100 " + MDM3 + " of Ba(OH)" + sub(2) + " was added to 75.0 cm" + sup(3) + " of solution " + b("X") + ".") +
                 p("Calculate the pH of the resulting solution at 298K. " + mk(3))),
])

# ---------------------------------------------------------------- Q3
RBr = "[RCH" + sub(2) + "Br]"
AM = "[C(CH" + sub(3) + ")" + sub(3) + "NH" + sub(2) + "]"
def e3(x): return x + " × 10" + sup(M + "3")
Q[3] = dict(marks=11, intro=[
    p("Salbutamol is a drug that is commonly used to treat asthmatic symptoms. In recent times, it has been used to treat patients with "
      "mild COVID-19 symptoms. The structure of salbutamol is as shown."),
    FIG,
], parts=[
    ("(a)", p("A four-step synthesis of salbutamol is shown in Fig. 3.1.") + FIG + cap("Fig. 3.1")),
    ("(a)(i)", p("State the type of reaction in step 3. " + mk(1))),
    ("(a)(ii)", p("A series of experiments was carried out to investigate the kinetics of step 3.") +
                p("The following data was obtained.") +
                table(tr(th("Experiment"), th(RBr + " /<br>" + MDM3), th(AM + " /<br>" + MDM3), th("Rate /<br>" + MDM3 + " s" + sup(M + "1"))),
                      tr(td("1"), td("0.100"), td("0.100"), td(e3("2.0"))),
                      tr(td("2"), td("0.100"), td("0.200"), td(e3("4.0"))),
                      tr(td("3"), td("0.150"), td("0.200"), td(e3("6.0")))) +
                FIG +
                p("Using the data above, determine the order of reaction with respect to " + RBr + " and " + AM + ". " + mk(2))),
    ("(a)(iii)", p("Hence, write the rate equation for step 3, stating the units for the rate constant. " + mk(1))),
    ("(a)(iv)", p("Based on your answer in " + b("(a)(iii)") + ", outline the mechanism for step 3. Show relevant lone pairs of electrons, "
                  "dipoles and curly arrows. " + mk(2))),
    ("(a)(v)", p("Use data from the " + T("Data Booklet") + " to explain fully how the rate of synthesis of salbutamol will be affected when "
                 "RCH" + sub(2) + "C" + L + " is used in step 3 instead. " + mk(3))),
    ("(b)", p("The labels for the bottles containing aspirin and compound " + b("A") + " are misplaced.") + FIG +
            p("Suggest a chemical test to differentiate between the two compounds. " + mk(2))),
])

# ---------------------------------------------------------------- Q4
V, W, X, Y, Z = (b(x) for x in "VWXYZ")
C6H14O = "C" + sub(6) + "H" + sub(14) + "O"
C6H12O = "C" + sub(6) + "H" + sub(12) + "O"
H2SO4 = "H" + sub(2) + "SO" + sub(4)
Q[4] = dict(marks=14, intro=[
    p("The empirical formula of Compound " + V + " is C" + sub(8) + "H" + sub(15) + "O" + sub(2) + "."),
    p("A sample of " + V + " was analysed and the observations were noted in the following questions."),
], parts=[
    ("(a)", p(V + " was insoluble in both NaOH(aq) and " + H2SO4 + "(aq).") + p("State the nature of " + V + ". " + mk(1))),
    ("(b)", p("Upon heating with " + H2SO4 + "(aq), " + V + " forms two compounds " + W + " and " + X + ". The molecular formula of " + W +
              " and " + X + " are " + C6H14O + " and C" + sub(4) + "H" + sub(6) + "O" + sub(4) + " respectively.") +
            p("State the type of reaction that has taken place. Hence, state the functional group which could be found in " + V + ". " + mk(1))),
    ("(c)", p("Deduce the molecular formula of " + V + ". " + mk(2))),
    ("(d)", p(W + ", " + C6H14O + ", is optically active and reacts with hot acidified K" + sub(2) + "Cr" + sub(2) + "O" + sub(7) +
              " to form " + Y + ", " + C6H12O + ".") + p("State the deductions that can be made about " + W + " and " + Y + ". " + mk(2))),
    ("(e)", p(Y + ", " + C6H12O + ", is optically active and forms a yellow precipitate when it is warmed with alkaline aqueous iodine.") +
            p("Suggest the structures of " + Y + " and the yellow precipitate. " + mk(2)) +
            table(tr('<th style="width:50%%">%s</th>' % Y, th(b("Yellow precipitate"))), tr(td(BR), td("")))),
    ("(f)", p("Heating " + W + ", " + C6H14O + ", with concentrated " + H2SO4 + " produces " + Z + ", C" + sub(6) + "H" + sub(12) +
              " as one of the organic products. Vigorous oxidation of " + Z + " produces butanone as one of the products.") +
            p("State the type of reaction for the conversion of " + W + " to " + Z + ". Draw the " + b("skeletal") + " structures of " + W +
              " and " + Z + ". " + mk(3))),
    ("(g)", p(X + " can be produced from 1,2-dibromoethane in two steps.") +
            p("Step 1: Reaction of 1,2-dibromoethane with hot ethanolic NaCN.<br>"
              "Step 2: Heat the product from step 1 with dilute hydrochloric acid.") +
            p("Suggest the structure of " + X + " and write a balanced equation for step 2. " + mk(2))),
    ("(h)", p("Draw the structural formula of " + V + ". " + mk(1))),
])

# ---------------------------------------------------------------- Q5
CH4 = "CH" + sub(4)
C16 = "C" + sub(16) + "H" + sub(34)
O2 = "O" + sub(2)
LFP = "LiFePO" + sub(4)
LIC6 = "LiC" + sub(6)
NAC6 = "NaC" + sub(6)
KP = K + sub(i("p"))
Q[5] = dict(marks=25, intro=[
    p("Most public buses in Singapore run on diesel. To promote sustainability, Singapore targets to replace 400 diesel buses with electric "
      "buses by 2025. Almost all the electricity in Singapore is generated by natural gas (methane), which is a cleaner fuel than diesel."),
    cap("Table 5.1"),
    table(tr(th("Fuel"), th("Formula"), th("Density at 298K and 1 bar<br>/ g dm" + sup(M + "3")),
             th("Energy per gram released on combustion<br>/ kJ g" + sup(M + "1"))),
          tr(td("Diesel"), td(C16), td("850"), td("45")),
          tr(td("Natural gas"), td(CH4), td("0.65"), td("56"))),
    cap("Table 5.2"),
    table(tr(th("Bus"), th("Energy consumption per 100 km")),
          tr(td("diesel bus"), td("19 litres of diesel")), tr(td("electric bus"), td("130 kWh"))),
], parts=[
    ("(a)", ""),
    ("(a)(i)", p("When natural gas and diesel are burnt in an excess of air, carbon dioxide and water are formed. The following equation "
                 "represents the complete combustion of natural gas.") +
               ceqn(CH4 + "(g) + 2" + O2 + "(g) → " + CO2 + "(g) + 2" + H2O + LIQ) +
               p("Balance the following equation for the complete combustion of diesel.") +
               ceqn("……… " + C16 + " + ……… " + O2 + " → ……… " + CO2 + " + ……… " + H2O) + p(mk(1))),
    ("(a)(ii)", p("Use information from Tables 5.1 and 5.2 to show that a diesel bus requires 162 g of diesel per km, while an electric bus "
                  "requires 83.6 g of methane per km.") + p("[1 kWh = 3600 kJ] " + mk(2))),
    ("(a)(iii)", p("The Land Transport Authority claims that for the same distance travelled, an electric bus emits less than half the amount "
                   "of " + CO2 + " as compared to a diesel bus.") +
                 p("State and explain whether their claim is true. Show your working clearly. " + mk(3))),
    ("(a)(iv)", p("Besides reduced " + CO2 + " emissions, suggest another benefit of using electric buses over diesel buses. " + mk(1))),
    ("(b)", p("The most popular rechargeable battery used in electric vehicles today is that of lithium iron phosphate (LFP), " + LFP +
              ". LFP batteries are of lower cost and have a longer life cycle as compared to other options, such as the lithium cobalt oxide "
              "(LCO) and lithium nickel metal hydride (Li-NiMH) batteries.") +
            cap("Table 5.3") +
            table(tr(th("element"), th("abundance in earth’s crust / ppm")),
                  *[tr(td(e), td(v)) for e, v in (("Li", "20"), ("O", "461000"), ("P", "1050"), ("Fe", "56300"), ("Co", "25"), ("Ni", "84"))]) +
            p("[ppm = parts per million]")),
    ("(b)(i)", p("With reference to Table 5.3, suggest why LFP batteries are of lower cost than LCO and Li-NiMH batteries. " + mk(1))),
    ("(b)(ii)", p("Complete the electronic configuration of Fe" + sup("2+") + " in an LFP battery.") +
                p("1s" + sup(2) + " " + DOTL + " " + mk(1))),
    ("(b)(iii)", p("Draw a ‘dot-and-cross’ diagram to show the type(s) of bonding present within a formula unit of " + LFP +
                   ". This compound is made up of two cations and one polyatomic anion. " + mk(2))),
    ("(c)", p("The LFP battery consists of a lithium iron phosphate electrode and a graphite electrode separated by an electrolyte. When the "
              "battery discharges, iron(II) ions are oxidised and the electrons flow through an external circuit. Concurrently, the lithium "
              "ions travel through an ion-selective membrane (which only allows lithium ions to pass through) to the graphite electrode where "
              "they are reduced to form solid " + LIC6 + ".") +
            FIG + cap("Fig. 5.1") +
            p("The structure of solid " + LIC6 + " is given in Fig. 5.2, where lithium ions are found in between layers of carbon atoms. The "
              "hexagonal rings of carbon atoms resemble the structure of graphite.") +
            FIG + cap("Fig. 5.2")),
    ("(c)(i)", p("Label the polarity of each electrode in Fig. 5.1 and write the relevant half-equations during the discharge of the LFP "
                 "battery.") + p("Anode: " + DOTL) + p("Cathode: " + DOTL + " " + mk(3))),
    ("(c)(ii)", p(T("Use of the Data Booklet is relevant to this question.")) +
                p("The standard cell potential for the LFP battery is +3.20 V. Calculate the standard electrode potential for the Li" +
                  sup("+") + "/" + LIC6 + " half cell. " + mk(1))),
    ("(c)(iii)", p("An LFP battery, which contains 364 g of iron, is completely discharged.") +
                 p("Calculate the time, in hours, required to charge the battery to 80% using 125 A current. " + mk(2))),
    ("(c)(iv)", p("Suggest the type of bonding between the lithium ions and the layers of carbon atoms in " + LIC6 +
                  ". Explain your answer in terms of the particles present. " + mk(1))),
    ("(c)(v)", p("Scientists have been trying to replace lithium with sodium to develop a greener substitute for LFP batteries. However, "
                 "they have not succeeded as " + NAC6 + " is not stable. With reference to the " + T("Data Booklet") + ", suggest why " +
                 NAC6 + " is not stable. " + mk(2))),
    ("(d)", p("Besides electricity generation, natural gas can also be used in steam methane reforming. This is a process where methane "
              "from natural gas is heated with steam and a catalyst to produce a mixture of carbon monoxide and hydrogen, which are useful "
              "products for fuels and organic synthesis.") +
            ceqn(CH4 + "(g) + " + H2O + "(g) ⇌ CO(g) + 3H" + sub(2) + "(g)" + EM * 2 + DEL + T("H") + " &gt; 0")),
    ("(d)(i)", p("The pressures of the gases are measured in bar.") +
               p("Write an expression for " + KP + ", including units. " + mk(1))),
    ("(d)(ii)", p("1.00 mol of " + CH4 + " and 1.00 mol of " + H2O + " were added to a sealed vessel and heated to 500 K with a catalyst. "
                  "Fig. 5.3 shows the amount of H" + sub(2) + " in the vessel as the reaction progressed. The total pressure in the vessel "
                  "was 5.20 bar at equilibrium. Calculate the value of " + KP + " for this reaction.") +
                FIG + cap("Fig. 5.3") + p(mk(3))),
    ("(d)(iii)", p("On Fig. 5.3, sketch a graph to represent the reaction at 1000 K. " + mk(1))),
])
Q[1]["parts"] = [x for x in Q[1]["parts"] if x[1]]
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
    (1, "(c)"): "S8 crown",
    (3, None): "salbutamol",
    (3, "(a)"): "aspirin AlCl3 Step 1 Br2 / H+ Step 2 C(CH3)3NH2 Step 3 LiAlH4 dry ether Step 4 salbutamol",
    (3, "(a)(ii)"): "R =",
    (3, "(b)"): "Aspirin Compound A",
    (5, "(c)"): "external circuit LiFePO4 electrode graphite electrode electrolyte ion-selective membrane Side view Carbon Lithium ions",
    (5, "(d)(ii)"): "Amount of H2 / mol 2.40 time",
}
TAIL_SLOT = {}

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
