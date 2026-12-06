"""Hand transcription of NYJC 2024 H2 Prelim Paper 2 (9729/02, 7 structured Q, 75 printed marks) -> questions.json +
asset_plan.json. The school's Word file is the question paper with the answers overlaid in blue and red, so the
question text is typed here from the black layer only: answer lines and boxes, blue answer drawings and tables,
red marking notes and the examiner's "For Examiner's Use" column are NOT reproduced. Same output contract as
extract_parts, i.e. what gen_parts_migration.py reads.

Run from the repo root:  python3 ingest/build_nyjc24_p2.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school NYJC --year 2024 --paper 2 --level H2

Conventions (see claude/style-guide.md; same as build_nyjc26_p2.py):
  * stem = intro blocks, then one div.qpart per part that has text of its own; a bare label that only
    introduces sub-parts is dropped;
  * [n] is a span.mk written in place where the paper prints it;
  * every figure is a block <div class="fig"> placeholder; the figure is cropped WITHOUT its printed caption and
    the caption is typed as a centred bold p.c (crop_nyjc24_p2_questions.py);
  * answer lines, answer boxes and empty answer cells are NOT reproduced; tables the candidate completes ARE typed
    with blank cells;
  * asset slot = part label without brackets ('aii'); 'intro' for a figure in the stem before the first part.

School text that was fixed on the standing typo ruling (flagged in the entry): "diazonio" -> "diazonium",
"results in" -> "result in", "an aluminium-based MOFs" -> "aluminium-based MOFs".
Marks are the BLACK printed [n]; the red [n] on the answer copy are marking annotations (Q7(c)(i) has one black [2]
covering the half-equations and the explanation).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "NYJC", "H2", "P2", 2024
FIG = '<div class="fig">figure</div>'
M = "−"                                   # minus sign U+2212
STD = '<sup><span class="pl-sym">⦵</span></sup>'   # standard-state sign, house form


def sub(s): return "<sub>%s</sub>" % s
def sup(s): return "<sup>%s</sup>" % s
def i(s): return "<i>%s</i>" % s
def b(s): return "<b>%s</b>" % s
def mk(n): return '<span class="mk">[%d]</span>' % n
def p(s): return "<p>%s</p>" % s
def c(s): return '<p class="c">%s</p>' % s
def ceqn(s): return '<p class="c eqn">%s</p>' % s
def cap(s): return c(b(s))
def th(s): return "<th>%s</th>" % s
def td(s): return "<td>%s</td>" % s
def tr(*cells): return "<tr>%s</tr>" % "".join(cells)
def table(*rows): return '<table class="qt">%s</table>' % "".join(rows)
def ul(*items): return "<ul>%s</ul>" % "".join("<li>%s</li>" % x for x in items)
def frac(n, d): return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (n, d)
def ion(sym, ch): return sym + sup(ch)
MDM = "mol dm" + sup(M + "3")
DEL = "Δ"
H2O = "H" + sub(2) + "O"
RARR = "→"
EM = "&emsp;"


def blank_rows(n, width):
    return [tr(*[td("") for _ in range(width)]) for _ in range(n)]


Q = {}   # qn -> dict(marks, intro=[blocks], parts=[(label, html[, tail])])

# ---------------------------------------------------------------- Q1
Q[1] = dict(marks=12, intro=[], parts=[
    ("(a)", p("The Periodic Table usually shows hydrogen on its own and not a member of a group.")),
    ("(a)(i)", p("Suggest why the element hydrogen could be placed at the top of Group 1. " + mk(1))),
    ("(a)(ii)", p("Suggest why the element hydrogen is " + b("not") + " placed at the top of Group 1, in terms of:") +
                ul("its structure", "one physical property related to its structure") + p(mk(2)),
                p("The trihydrogen complex cation, H" + sub(3) + sup("+") + ", was first discovered in 1911 when J.J. Thomson was performing his "
                  "cathode ray tube experiments. In 1989, H" + sub(3) + sup("+") + " was detected in the ionosphere of Jupiter.") +
                p("H" + sub(3) + sup("+") + " is mainly found in interstellar space where there is high cosmic radiation. In the presence of high energy "
                  "gamma radiation, hydrogen gas can lose an electron to form H" + sub(2) + sup("+") + ", which then reacts with molecular hydrogen to "
                  "form H" + sub(3) + sup("+") + ".") +
                ceqn("H" + sub(2) + " " + RARR + " H" + sub(2) + sup("+") + " + e" + sup(M)) +
                ceqn("H" + sub(2) + sup("+") + " + H" + sub(2) + " " + RARR + " H" + sub(3) + sup("+") + " + H")),
    ("(b)", p("Describe and explain how the behaviour of beams of the ions H" + sub(2) + sup("+") + ", H" + sub(3) + sup("+") +
              " and electrons differ in an electric field. " + mk(2))),
    ("(c)", p("Given that hydrogen can exist as isotopes " + sup(1) + "H, " + sup(2) + "H and " + sup(3) + "H, complete Table 1.1.") +
            cap("Table 1.1") +
            table(tr(th(""), th("number of protons"), th("number of neutrons"), th("number of electrons")),
                  tr(td(sup(2) + "H"), td(""), td(""), td("")),
                  tr(td(sup(1) + "H" + sub(2) + sup("+")), td(""), td(""), td("")),
                  tr(td(sup(3) + "H" + sub(3) + sup("+")), td(""), td(""), td(""))) +
            p(mk(3))),
    ("(d)", p("Describe the reactions, if any, of the chlorides NaCl, AlCl" + sub(3) + " and PCl" + sub(5) + " with water. Write equations for all the "
              "reactions that occur, and suggest the pH of the resulting solutions.") +
            p("Relate the reactivity of these chlorides to their structure and bonding. " + mk(4))),
])

# ---------------------------------------------------------------- Q2
Q[2] = dict(marks=7, intro=[
    p("Ozone, O" + sub(3) + ", is a non-linear molecule present in the Earth’s upper atmosphere. It absorbs ultraviolet radiation from the Sun and so "
      "protects living organisms from this type of radiation."),
], parts=[
    ("(a)(i)", p("Draw the dot-and-cross diagram for the ozone molecule. " + mk(1))),
    ("(a)(ii)", p("State one harmful consequence to a person of increased exposure to ultraviolet radiation. " + mk(1)),
                p("Nitrogen oxides in aircraft emissions result in the depletion of the ozone layer. The reaction of nitrogen monoxide with ozone is given below.") +
                ceqn("NO(g) + O" + sub(3) + "(g) " + RARR + " NO" + sub(2) + "(g) + O" + sub(2) + "(g)")),
    ("(b)(i)", p("Suggest and explain the following differences between NO" + sub(2) + " and O" + sub(3) + ".") +
               ul("Bond angle around central atom in O" + sub(3) + " is smaller than that in NO" + sub(2) + ". " + mk(1),
                  "Boiling point of O" + sub(3) + " is lower than that of NO" + sub(2) + ". " + mk(1))),
    ("(b)(ii)", p("Suggest why the release of nitrogen oxides by vehicles does not affect the ozone layer. " + mk(1))),
    ("(c)", p("On the axes given below, sketch two graphs to show how pV varies with T for O" + sub(3) + " and O" + sub(2) + " respectively. Assume "
              "ideal gas behaviour for both gases and a fixed mass of gas sample is used for each gas.") +
            FIG + c(mk(2))),
])

# ---------------------------------------------------------------- Q3
Q[3] = dict(marks=6, intro=[
    p("In heavily polluted air, nitrogen dioxide is often formed and it appears as a brown gas with a pungent odour."),
    ceqn("2NO(g) + O" + sub(2) + "(g) " + RARR + " 2NO" + sub(2) + "(g)" + EM + EM + DEL + i("H") + " &lt; 0"),
], parts=[
    ("(a)", p("The following results in Table 3.1 were obtained from a series of experiments carried out to investigate this reaction.") +
            cap("Table 3.1") +
            table(tr(th("experiment"), th("[NO] / mol dm" + sup(M + "3")), th("[O" + sub(2) + "] / mol dm" + sup(M + "3")),
                     th("initial rate / mol dm" + sup(M + "3") + " s" + sup(M + "1"))),
                  tr(td("1"), td("1.00 × 10" + sup(M + "3")), td("0.100"), td("7.00 × 10" + sup(M + "4"))),
                  tr(td("2"), td("2.00 × 10" + sup(M + "3")), td("0.100"), td("2.80 × 10" + sup(M + "3"))),
                  tr(td("3"), td("3.00 × 10" + sup(M + "3")), td("0.200"), td("1.26 × 10" + sup(M + "2"))))),
    ("(a)(i)", p("Deduce the order of reaction with respect to each reactant by showing your working clearly and hence write the rate equation for "
                 "the reaction. " + mk(3))),
    ("(a)(ii)", p("Suggest, with reasoning, how the value of the rate constant, " + i("k") + ", will be affected as the gases get cooler in the upper "
                  "part of the atmosphere. " + mk(1))),
    ("(b)", p("The removal of NO" + sub(2) + " is important because it has significant environmental consequences if emitted into the atmosphere.") +
            p("Describe and explain with the aid of suitable equations, the role of NO" + sub(2) + " in the oxidation of atmospheric sulfur dioxide. " +
              mk(2))),
])

# ---------------------------------------------------------------- Q4
Q[4] = dict(marks=6, intro=[
    p("The solubility product, " + i("K") + sub("sp") + ", values for some insoluble salts, at 25 °C, are listed in Table 4.1."),
    cap("Table 4.1"),
    table(tr(th("salt"), th(i("K") + sub("sp"))),
          tr(td("Ag" + sub(2) + "C" + sub(2) + "O" + sub(4)), td("1.1 × 10" + sup(M + "12"))),
          tr(td("CaC" + sub(2) + "O" + sub(4)), td("2.7 × 10" + sup(M + "9"))),
          tr(td("Zn(OH)" + sub(2)), td("2.0 × 10" + sup(M + "17")))),
], parts=[
    ("(a)", p("Write an expression for the " + i("K") + sub("sp") + ", of Ag" + sub(2) + "C" + sub(2) + "O" + sub(4) + " giving its units. " + mk(1))),
    ("(b)", p("Deduce whether Ag" + sub(2) + "C" + sub(2) + "O" + sub(4) + " is more or less soluble than CaC" + sub(2) + "O" + sub(4) +
              ". Show any working clearly. " + mk(2))),
    ("(c)", p("Describe and explain how the solubility of CaC" + sub(2) + "O" + sub(4) + " is affected by adding CaCl" + sub(2) + "(aq). " + mk(1))),
    ("(d)", p("Describe and explain with the aid of equations, how the solubility of Zn(OH)" + sub(2) + " is affected by adding excess NaOH(aq). " +
              mk(2))),
])

# ---------------------------------------------------------------- Q5
Q[5] = dict(marks=11, intro=[
    p("Tulobuterol is a drug used in the management of asthma."),
    p("It can be produced in three steps as shown in Fig. 5.1."),
    FIG, cap("Fig. 5.1"),
], parts=[
    ("(a)(i)", p("ClCOCH" + sub(2) + "Cl used in step 1 can be formed by reacting HOCOCH" + sub(2) + "OH with an excess of SOCl" + sub(2) +
                 ". Write an equation for this reaction. " + mk(1))),
    ("(a)(ii)", p("Explain why step 1 forms the isomer shown in Fig. 5.1 as the major product, and the isomer shown in Fig. 5.2 as the minor product.") +
                FIG + cap("Fig. 5.2") + c(mk(1))),
    ("(b)(i)", p("The reaction between " + b("X") + " and aqueous sodium borohydride in step 2 is a nucleophilic addition reaction. Draw the mechanism "
                 "for this reaction, assuming that sodium borohydride produces the hydride ion, :H" + sup(M) + ", as the reacting species. " + mk(3))),
    ("(b)(ii)", p("Many drug molecules are chiral but are often produced as a mixture of enantiomers. Suggest, in terms of the mechanism of step 2, and the "
                  "shape of molecule " + b("X") + ", why tulobuterol does not rotate the plane of polarised light. " + mk(2))),
    ("(b)(iii)", p("Suggest a problem that might arise as a result of producing drug molecules as a mixture of enantiomers. " + mk(1))),
    ("(c)(i)", p("Suggest reagents and conditions for step 3. " + mk(1))),
    ("(c)(ii)", p("Explain why step 3 proceeds mainly via an S" + sub("N") + "2 mechanism rather than an S" + sub("N") + "1 mechanism. " + mk(2))),
])

# ---------------------------------------------------------------- Q6
Q[6] = dict(marks=11, intro=[
    p("Phenol can be made by first reacting phenylamine and nitrosonium ion, NO" + sup("+") + ", to produce a diazonium salt. NO" + sup("+") +
      " is formed in situ from nitrous acid, HNO" + sub(2) + ", and concentrated hydrochloric acid, HCl. The diazonium salt then undergoes "
      "hydrolysis with water in the presence of copper salts to form phenol."),
    FIG,
], parts=[
    ("(a)", p("Step I of the reaction to obtain diazonium salt from phenylamine proceeds via the following mechanism shown in Fig. 6.1.") +
            FIG + cap("Fig. 6.1")),
    ("(a)(i)", p("The intermediate ion formed in Fig. 6.1 can be represented by two different structures, " + b("X") + " and " + b("Y") + ". The arrow "
                 "↔ indicates that the actual structure of the intermediate ion is somewhere in between these two structures, with the positive charge "
                 "dispersed over N" + sub(1) + ", N" + sub(2) + " and O atoms.") +
                 p("Suggest how dispersion of charge occurs in the intermediate ion. You may find it helpful to draw a diagram in your answer. " + mk(2))),
    ("(a)(ii)", p("Suggest why " + b("Y") + " is considered to most closely resemble the actual structure of the intermediate ion. " + mk(1))),
    ("(b)", p("In step II of the reaction, the diazonium salt reacted with copper(I) oxide in an aqueous solution of copper(II) nitrate to form phenol. "
              "This diazonium replacement reaction is believed to occur through homolytic fission instead of heterolytic fission of C–N bond.")),
    ("(b)(i)", p("Explain what is meant by " + i("heterolytic fission of C–N bond") + ". " + mk(1))),
    ("(b)(ii)", p("Suggest the different organic products formed after the C–N bond in diazonium salt undergoes homolytic and heterolytic fission "
                  "respectively.") +
                table(tr(th("product after homolytic fission"), th("product after heterolytic fission")),
                      tr(td('<span style="display:block;height:12em"></span>'), td('<span style="display:block;height:12em"></span>'))) +
                p(mk(2))),
    ("(c)", p("Compound " + b("G") + ", a phenolic ester, can be formed from benzene via a 5-step synthesis.") +
            FIG + cap("Fig. 5.2")),
    ("(c)(i)", p("Step 1 is an electrophilic substitution reaction. Explain why benzene undergoes substitution reactions. " + mk(1))),
    ("(c)(ii)", p("Draw the structure of the intermediate " + b("F") + " in the box above. " + mk(1))),
    ("(c)(iii)", p("Suggest the reagents and conditions for steps 1, 2 and 5. " + mk(2))),
    ("(c)(iv)", p("In a reaction discovered just over 100 years ago by German chemist Karl Fries, compound " + b("G") + " can be converted into compound " +
                  b("H") + " when heated with AlCl" + sub(3) + ". Compound " + b("H") + " is a constitutional isomer of " + b("G") + ".") +
                p("Compound " + b("H") + " is a 1,4-disubstituted benzene derivative. It gives a white precipitate with Br" + sub(2) +
                  "(aq), and a yellow precipitate with alkaline aqueous iodine.") +
                FIG +
                p("Deduce the structure of " + b("H") + ". " + mk(1))),
])

# ---------------------------------------------------------------- Q7
Q[7] = dict(marks=22, intro=[
    p("It is likely that hydrogen vehicles will play a significant role in the near future. Table 7.1 shows the specifications of a hydrogen vehicle."),
    cap("Table 7.1"),
    table(tr(th("number of tanks"), td("2")),
          tr(th("operating pressure of a tank / MPa"), td("70")),
          tr(th("volume of a tank / dm" + sup(3)), td("87"))),
], parts=[
    ("(a)(i)", p("Use Table 7.1 to calculate the total amount of hydrogen molecules in a hydrogen vehicle under room temperature.") +
               p("[1 MPa = 10" + sup(6) + " Pa]") + p(mk(2))),
    ("(a)(ii)", p("Explain fully why hydrogen does not behave like an ideal gas in a tank of the hydrogen vehicle. " + mk(2))),
    ("(a)(iii)", p("Suggest one disadvantage for using hydrogen as an alternative source of energy. " + mk(1))),
    ("(a)(iv)", p("Methanol is also a possible alternative source of energy. Write balanced equations for the combustion of methanol and hydrogen "
                  "respectively. Hence, state and explain which is a cleaner source of energy. " + mk(2))),
    ("(b)", p("In 2014, Jeffery Long, a chemist in University of California, Berkeley, and his colleagues reported a nickel-based Metal-Organic Framework "
              "(MOF). MOF is a class of porous polymers consisting of metal clusters coordinated to organic ligands. The organic ligands are largely made up "
              "of hydrocarbon chains.") +
            p("MOF acts as a molecular sponge that could hold significant amounts of hydrogen at low pressures. " + b("Fig. 7.1") +
              " shows how a hydrogen molecule is stored in a unit of a MOF.") +
            FIG + cap("Fig. 7.1")),
    ("(b)(i)", p("Suggest the type of bonding between MOF and hydrogen molecule. Explain your answer. " + mk(1))),
    ("(b)(ii)", p("An effective MOF not only needs to store hydrogen, it must also release hydrogen easily. Binding energy is the energy required to remove "
                  "one mole of hydrogen molecules from the MOF. The ideal binding energy is between 15 to 25 kJ per mole of hydrogen molecules for hydrogen "
                  "to be stored at room temperature. Below this range, the system must be cooled to prevent hydrogen from escaping the MOF. Above this range, "
                  "the system must be heated to release the hydrogen from the MOF.") +
                p("Table 7.2 lists some properties of a nickel-based and an aluminium-based MOF.") +
                cap("Table 7.2") +
                table(tr(th("property"), th("nickel-based MOF"), th("aluminium-based MOF")),
                      tr(th("binding energy"), td("14 kJ mol" + sup(M + "1")), td("8.6 kJ mol" + sup(M + "1"))),
                      tr(th("cost of 1 kg of MOF"), td("$20"), td("$2")),
                      tr(th("mass of hydrogen stored per m" + sup(3)), td("23 kg m" + sup(M + "3")), td("15 kg m" + sup(M + "3")))) +
                p("Use the information in Table 7.2 to suggest whether aluminium-based MOF is a viable alternative to nickel-based MOF for hydrogen "
                  "storage. Explain your answer. " + mk(2))),
    ("(c)", p("Hydrogen is also used as a fuel in hydrogen-oxygen fuel cells. A typical hydrogen-oxygen fuel cell is shown in Fig. 7.2.") +
            FIG + cap("Fig. 7.2")),
    ("(c)(i)", p("Write balanced half-equations to show the reactions occurring in a hydrogen-oxygen fuel cell.") +
               table(tr(th("electrode"), th("half-equation")), tr(td("negative"), td("")), tr(td("positive"), td(""))) +
               p("Hence, explain why the pH of the electrolyte remains constant. " + mk(2))),
    ("(c)(ii)", p("Based on your answer in (c)(i), calculate the E" + STD + sub("cell") + " for the hydrogen-oxygen fuel cell. " + mk(1))),
    ("(d)", p("When electricity produced is more than what is required, the excess electricity can be stored to prevent wastage. An iron redox flow cell "
              "is one method to store electrical energy. It employs Fe(II)/Fe(III) and Fe(II)/Fe redox couples for the positive and negative half-cells "
              "respectively.") +
            p("Stored electrical energy can be discharged when needed. During discharging, the following reactions occur.") +
            p("Positive half-cell: Fe" + sup("3+") + "(aq) + e" + sup(M) + " " + RARR + " Fe" + sup("2+") + "(aq)") +
            p("Negative half-cell: Fe(s) " + RARR + " Fe" + sup("2+") + "(aq) + 2e" + sup(M))),
    ("(d)(i)", p("Write the overall balanced equation when the iron redox flow cell is charging. Hence, suggest the observations at the respective "
                 "half-cells during charging. " + mk(3))),
    ("(d)(ii)", p("In 1 hour of charging, 6100 C of electricity was delivered to the iron redox flow cell. The Fe at the negative half-cell is then washed "
                  "and dried. The change in mass of Fe is 1.740 g.") +
                p("Using your answer in " + b("(d)(i)") + ", calculate the change in mass of Fe at the negative half-cell during 1 hour of charging, assuming "
                  "that the process is 100% efficient. Compare this theoretical value with the actual value and comment on the efficiency of the charging "
                  "process. " + mk(2))),
    ("(d)(iii)", p("The iron redox flow cell functions at an optimal pH value of 3. Otherwise, side products will be produced. Suggest a possible side product "
                   "for each of the following pH values of the electrolyte when the iron redox flow cell is charging.") +
                 table(tr(th(""), th("side product")), tr(td("pH 1"), td("")), tr(td("pH 13"), td(""))) +
                 p(mk(2))),
    ("(d)(iv)", p("When the concentrations of the ions in the electrolyte are not 1.0 mol dm" + sup(M + "3") + ", the potential, " + i("E") +
                  ", of a half-cell can be calculated using equation 7.1.") +
                ceqn("E = E" + STD + " + " + frac("0.0592", i("n")) + " lg " + frac("[oxid]", "[red]") + EM + "(equation 7.1)") +
                p(i("n") + " = number of electrons transferred during the electrode reaction") +
                p("[oxid] = the concentration of the oxidised species") +
                p("[red] = the concentration of the reduced species") +
                p("The concentration of Fe" + sup("2+") + " ions in each half cell in a fully discharged iron redox flow cell is 2 mol dm" + sup(M + "3") +
                  ". The two half-cells are separated by a cation-selective membrane.") +
                p("Use equation 7.1 to calculate the potential of each half-cell, and hence the total cell potential, when 80% of Fe" + sup("2+") +
                  " ions at the positive half-cell is converted during charging. You may assume the concentration of Fe to have a constant value of 1. " +
                  mk(2))),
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
    h = re.sub(r"(\d) (?=(?:°C|K\b|g\b|kg\b|kPa\b|bar\b|atm\b|cm<sup>|dm<sup>|mol\b|kJ\b|J\b|nm\b|ppm\b|mg\b))", r"\1" + NB, h)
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
    h = h.replace("&emsp;", " ").replace("&nbsp;", " ").replace("&lt;", "<").replace("►", "→")
    return re.sub(r"\s+", " ", h).strip()


EXTRA_TEXT = {}   # names printed in a snipped figure that content_text should still carry (search only)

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

(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks (printed),", len(plan), "assets")
for a in plan:
    print("  Q%d %-6s ord %d  %s" % (a["question"], a["slot"], a["ordinal"], a["storage_path"]))
