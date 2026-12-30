"""Hand transcription of TJC 2024 H2 Prelim Paper 2 (9729/02, 21 Aug 2024, 5 structured Q, 75 marks) -> questions.json +
asset_plan.json. The school sent only the ANSWER copy (docx + Word PDF); the question text is the black text of those files.

Run from the repo root:  python3 ingest/build_tjc24_p2.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school TJC --year 2024 --paper 2 --level H2 --skip-assets=false

Conventions as build_sajc24_p2.py (printed captions typed, not cropped; [n] as span.mk; answer spaces not reproduced, but the
Q4(a)(v) blank axes and the box for P inside Fig. 3.1 are kept). Q5 has two INLINE images (acyl chloride in (a)(ii); KOtBu,
used twice, in (a)(v)), matched by filename.

Wording fixed (listed to the user before the SQL, 2026-12-30, "ok pls proceed"): 1(b)(i) "diagram. describe" -> "diagram,
describe"; 1(b)(iii) "The density of magnesium and barium is" -> "The densities of magnesium and barium are"; 1(b)(iv) "2.0g"
-> "2.0 g"; 2(a)(ii) "phosphorous form" -> "phosphorus forms", "write equation" -> "write an equation"; Q3 "enthalpy change of
combustion and hydrogenation" -> "enthalpy changes of ..."; 3(c) "conjugated effect" -> "conjugation effect"; 3(d)(ii)
"Fig 3.1" -> "Fig. 3.1"; 3(d)(iii) "a chemical test between" -> "a chemical test to distinguish between"; 4(a)(v)
"ions, SCN-, is added" -> "are added"; 4(b) "formula of complex ion" -> "formula of the complex ion"; 4(b)(ii) "what is mean
by" -> "what is meant by".
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "TJC", "H2", "P2", 2024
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
def table(*rows): return '<table class="qt center">%s</table>' % "".join(rows)
def name(slot): return "%s_%s_%s_%s_%d.png" % (SCHOOL, LEVEL, PAPER, slot, YEAR)
def F(slot): return '<div class="fig" data-slot="%s">figure</div>' % slot
def IMG(slot, alt): return '<img data-asset="%s" alt="%s" style="vertical-align:middle">' % (name(slot), alt)

L = '<i class="el">l</i>'                  # element l
CL = "C" + L
H2O = "H" + sub(2) + "O"
FE3 = "Fe" + sup("3+")
SCN = "SCN" + sup(M)
NH3 = "NH" + sub(3)
MDM3 = "mol dm" + sup(M + "3")
KJ = "kJ mol" + sup(M + "1")
CM3 = "cm" + sup(3)
DB = i("Data Booklet")
MG3N2 = "Mg" + sub(3) + "N" + sub(2)
BRO = "BrO" + sub(i("m")) + sup(M)
FENO = "Fe(NO" + sub(3) + ")" + sub(3) + ".9" + H2O
SAL = "C" + sub(6) + "H" + sub(4) + "(OH)CO" + sub(2)

Q = {}

# ---------------------------------------------------------------- Q1
ORD = [sup(x) for x in ("st", "nd", "rd")] + [sup("th")] * 7
Q[1] = dict(marks=14, intro=[], parts=[
    ("(a)", p("Table 1.1 shows the successive ionisation energies of an element " + b("A") + ".") + cap("Table 1.1") +
            table(tr(th("ionisation energies<br>/ " + KJ), *[th("%d%s" % (k + 1, ORD[k])) for k in range(10)]),
                  tr(td("element " + b("A")), *[td(v) for v in "945 1794 2735 4839 6056 11690 14180 17370 20550 23830".split()]))),
    ("(a)(i)", p("Explain why the successive ionisation energies of an element always increase. " + mk(1))),
    ("(a)(ii)", p("Element " + b("A") + " is in Period 4.") +
                p("Using information from Table 1.1 and the " + DB + ", identify element " + b("A") + ".") +
                p("Explain your answer clearly. " + mk(2))),
    ("(a)(iii)", p("State and explain how the first ionisation energy of element " + b("A") + " will compare to that of the element "
                   "to its right in the Periodic Table. " + mk(2))),
    ("(b)", ""),
    ("(b)(i)", p("With the aid of a labelled diagram, describe the structure and bonding of barium. " + mk(2))),
    ("(b)(ii)", p("Explain the trend in atomic radii down Group 2. " + mk(2))),
    ("(b)(iii)", p("The densities of magnesium and barium are 1.7 g " + "cm" + sup(M + "3") + " and 3.6 g cm" + sup(M + "3") +
                   " respectively.") + p("Explain why the density of barium is significantly greater than that of magnesium. " + mk(1))),
    ("(b)(iv)", p("When magnesium is burned in air, a mixture of the ionic solids magnesium oxide and magnesium nitride, " + MG3N2 +
                  ", is formed. Adding water to " + MG3N2 + " produces an alkaline gas and a white insoluble solid.") +
                p("Suggest an equation for the reaction between " + MG3N2 + " and water, and use it to calculate the mass of white "
                  "insoluble solid that would be formed from 2.0 g of " + MG3N2 + ". " + mk(2))),
    ("(c)", p("The scientific community was shocked at the recent claim of the discovery of an isotope of a new element, " +
              i("unbibium") + ", with a mass number of 292. This is over 50 mass units higher than uranium, the heaviest known "
              "naturally-occurring element. There is a possibility that there is an ‘island of stability’ beyond the known "
              "Periodic Table at some very high atomic numbers.")),
    ("(c)(i)", p("The scientists suggested that the atomic number of " + i("unbibium") + " is 122. How many neutrons are there in "
                 "this isotope? " + mk(1))),
    ("(c)(ii)", p("If " + i("unbibium") + " really exists then it will require a new block of the Periodic Table, corresponding to "
                  "the occupancy of another type of subshell, beyond the " + b(i("s")) + ", " + b(i("p")) + ", " + b(i("d")) +
                  " and " + b(i("f")) + ". This would be a " + b(i("g")) + " subshell, which is predicted to be found in the 5" +
                  sup("th") + " shell of an atom, i.e. the " + b(i("5g")) + " subshell.") +
                p("Based on the sequence of subshells in the Periodic Table, " + b(i("s")) + ", " + b(i("p")) + ", " + b(i("d")) +
                  ", " + b(i("f")) + ", predict how many orbitals there are in a " + b(i("g")) + " subshell. " + mk(1))),
])

# ---------------------------------------------------------------- Q2
Q[2] = dict(marks=15, intro=[], parts=[
    ("(a)", p("The halogens and their compounds have many applications.")),
    ("(a)(i)", p("Explain, in terms of structure and bonding, the trend in the volatility of the halogens. " + mk(2))),
    ("(a)(ii)", p("When heated in chlorine, phosphorus forms phosphorus pentachloride, P" + CL + sub(5) + ".") +
                p("Explain the reaction of P" + CL + sub(5) + " with water. Include the pH value of the resulting solution and write "
                  "an equation for the reaction that occurs. " + mk(2)),
                p("There is said to be a diagonal relationship between elements of the second and third periods of the Periodic "
                  "Table.")),
    ("(a)(iii)", p("By analogy with the reaction of Si" + CL + sub(4) + ", suggest a balanced equation for the hydrolysis of B" +
                   CL + sub(3) + ". " + mk(1))),
    ("(a)(iv)", p("Explain why B" + CL + sub(3) + " can undergo hydrolysis like Si" + CL + sub(4) + ". " + mk(1))),
    ("(b)", p("Oxoanions of Group 17 elements have the general formula XO" + sub(i("m")) + sup(M) + ", where " + i("m") +
              " = 1, 2, 3 or 4. These oxoanions are strong oxidising agents.")),
    ("(b)(i)", p("Suggest why fluorine does not form higher oxoanions where " + i("m") + " ≥ 2. " + mk(1))),
    ("(b)(ii)", p("Draw the structure of the " + CL + "O" + sub(3) + sup(M) + " ion to show its shape. " + mk(1)),
                p("1.25 × 10" + sup(M + "3") + " mol of an aqueous bromate salt containing the " + BRO + " anion was added to excess "
                  "potassium iodide. The resulting mixture was washed with hexane to dissolve the iodine, and the aqueous and "
                  "organic layers were separated. Silver nitrate solution was added to the aqueous layer, a yellow precipitate and "
                  "a pale cream precipitate were obtained.")),
    ("(b)(iii)", p("Identify the two precipitates formed. " + mk(1))),
    ("(b)(iv)", p("The iodine collected in the organic layer was titrated against 0.500 " + MDM3 + " sodium thiosulfate. 14.90 " +
                  CM3 + " of titrant was required to discharge the blue-black colour of the starch indicator.") +
                p("Calculate the number of moles of electrons transferred per mole of " + BRO + ".") +
                p("Hence, determine the value of " + i("m") + ". " + mk(2))),
    ("(c)", p("Fig. 2.1 shows two cells connected in series. " + b("Cell 1") + " and " + b("Cell 2") + " involve the electrolysis of "
              "saturated solution of CuBr" + sub(2) + " and concentrated HX respectively, where X is one of the Group 17 "
              "elements.") + F("Q2_c") + cap("Fig. 2.1")),
    ("(c)(i)", p("Write ion-electron equations for the reactions occurring at the cathode and anode in " + b("Cell 1") +
                 " during electrolysis. " + mk(2))),
    ("(c)(ii)", p("A current of 22.8 A was passed through the saturated solution of CuBr" + sub(2) + " in " + b("Cell 1") + ".") +
                p("After 10 minutes, a halogen is formed at one of the electrodes in " + b("Cell 2") + " and is collected by a "
                  "syringe. It is found that the mass of the syringe increased by 5.04 g.") +
                p("Identify X by calculating the " + i("M") + sub("r") + " of the halogen produced. " + mk(2))),
])

# ---------------------------------------------------------------- Q3
def dH(x): return "Δ" + i("H") + sub(x) + " / " + KJ
X = i("x")
Q[3] = dict(marks=16, intro=[
    p("Table 3.1 shows the enthalpy changes of combustion and hydrogenation of some substances."),
    cap("Table 3.1"),
    table(tr(th("Substances"), th(dH("combustion")), th(dH("hydrogenation"))),
          tr(td("but-1-ene (g)"), td(M + "2717"), td(M + "127")),
          tr(td("buta-1,3-diene (g)"), td(M + "3187"), td(M + "239")),
          tr(td("cyclopentadiene (g)"), td(M + "2800"), td(X)),
          tr(td("hydrogen (g)"), td(M + "286"), '<td style="background:#808080"></td>')),
], parts=[
    ("(a)", p(i("Use of the Data Booklet is relevant to this question.")) +
            p("0.422 g of but-1-ene, C" + sub(4) + "H" + sub(8) + ", was used to heat up 500 " + CM3 + " of water from its initial "
              "temperature of 30 °C.")),
    ("(a)(i)", p("Calculate the expected maximum temperature of the water. " + mk(2))),
    ("(a)(ii)", p("When the experiment was conducted in the laboratory, the maximum temperature of the water was found to be lower.") +
                p("Suggest an explanation for this. " + mk(1))),
    ("(b)", p("Cyclopentadiene undergoes catalytic hydrogenation to form cyclopentane.") + F("Q3_b")),
    ("(b)(i)", p("Using data from the " + DB + ", calculate " + X + ", the enthalpy change of hydrogenation of gaseous "
                 "cyclopentadiene. " + mk(2))),
    ("(b)(ii)", p("The hydrogenation reaction is thermodynamically favourable but it will not proceed without a catalyst.") +
                p("Construct a labelled reaction pathway diagram to show how the addition of the catalyst speeds up the "
                  "hydrogenation of cyclopentadiene.") +
                p("Assume the hydrogenation of cyclopentadiene takes place via a one-step reaction. " + mk(2))),
    ("(b)(iii)", p("Use data from Table 3.1 and the answer in " + b("(b)(i)") + " to construct an energy cycle to calculate the "
                   "enthalpy change of combustion of gaseous cyclopentane. " + mk(3))),
    ("(c)", p("Alkadienes, such as buta-1,3-diene, are thermodynamically more stable due to conjugation where the π system exists "
              "over a series of atoms.") +
            p("This extra stability can be shown by comparing the enthalpy change of hydrogenation of but-1-ene and "
              "buta-1,3-diene. Using data in Table 3.1, calculate the energy that is associated with the conjugation effect. " + mk(1))),
    ("(d)", p("Buta-1,3-diene undergoes an equimolar addition reaction with HBr to produce a mixture of 1,2-addition and "
              "1,4-addition products.") + F("Q3_d") +
            p("Fig. 3.1 shows the synthesis of compound " + b("Q") + " from buta-1,3-diene. The first step involves a similar "
              "reaction to the above addition reaction between buta-1,3-diene and HBr.") + F("Q3_d2") + cap("Fig. 3.1")),
    ("(d)(i)", p("State the reagents and conditions for steps 1 and 3. " + mk(2))),
    ("(d)(ii)", p("Draw the structure of compound " + b("P") + " in the box in Fig. 3.1. " + mk(1))),
    ("(d)(iii)", p("Suggest a chemical test to distinguish between buta-1,3-diene and compound " + b("Q") + ". " + mk(2))),
])

# ---------------------------------------------------------------- Q4
Q[4] = dict(marks=20, intro=[], parts=[
    ("(a)", p(i("The use of the Data Booklet is relevant to this question.")) +
            p("Iron is a transition element in Period 4 of the Periodic Table. The reaction scheme in Fig. 4.1 shows the chemistry "
              "of some iron-containing species.") + F("Q4_a") + cap("Fig. 4.1")),
    ("(a)(i)", p("Define the term " + i("transition element") + ". " + mk(1))),
    ("(a)(ii)", p("State the full electronic configuration of an iron(III) ion. " + mk(1))),
    ("(a)(iii)", p("State the role of " + NH3 + "(aq) in the reaction of " + b("A") + " to form " + b("B") + ".") +
                 p("Hence, explain the reactions taking place when " + NH3 + "(aq) is added to " + b("A") + ". Include equations and "
                   "the formula of all iron-containing species. " + mk(2))),
    ("(a)(iv)", p("Identify compound " + b("C") + " and gas " + b("D") + ". " + mk(1))),
    ("(a)(v)", p("When thiocyanate ions, " + SCN + ", are added to a solution of " + FE3 + "(aq), an octahedral complex is formed.") +
               p("Using the axes provided, sketch the shape of two d orbitals.") +
               ul("One d orbital from the lower energy level in the octahedral complex.",
                  "One d orbital from the higher energy level in the octahedral complex.") + p(mk(2)) + F("Q4_av")),
    ("(a)(vi)", p("When " + SCN + " is added to " + FE3 + "(aq), one water molecule of " + FE3 + "(aq) is replaced by one " + SCN +
                  " ion.") +
                p("Draw a diagram to show the three-dimensional structure of the complex ion in " + b("E") + ". Assume the " + SCN +
                  " ligand coordinates via the N atom. " + mk(1))),
    ("(b)", p("Transition metal complex ions are coloured. The formula of a complex ion can be determined using colorimetry.") +
            p("In colorimetry, the colorimeter is set to use the wavelength of light that is absorbed most strongly by the complex "
              "ion. The more concentrated the complex ion solution, the more intense its colour and so the higher the absorbance.") +
            p("A purple complex is formed when salicylate, " + SAL + sup(M) + ", is added to iron(III) ions, " + FE3 + "(aq). A "
              "student carried out an experiment to determine the formula of the complex ion formed between " + FE3 + "(aq) and "
              "salicylate. Salicylate acts as a bidentate ligand, and has the structure shown below.") + F("Q4_b")),
    ("(b)(i)", p("State a colour in the visible spectrum from which a suitable wavelength of light might be chosen to test for the "
                 "iron(III) complex formed with salicylate. " + mk(1))),
    ("(b)(ii)", p("Explain what is meant by the term " + i("bidentate ligand") + ". " + mk(1)),
                p("The student prepared solutions containing different volumes of 0.025 " + MDM3 + " " + FE3 + "(aq) and 0.050 " +
                  MDM3 + " salicylate, and tested the absorbance of the solutions in the colorimeter.") +
                p("Fig. 4.2 shows the relationship between absorbance and the volumes of " + FE3 + "(aq) and aqueous salicylate "
                  "used.") + F("Q4_b2") + cap("Fig. 4.2")),
    ("(b)(iii)", p("The sample of " + FE3 + "(aq) was prepared from solid hydrated iron(III) nitrate, " + FENO + ".") +
                 p("Determine the mass of " + FENO + " needed to prepare 250 " + CM3 + " of a standard solution of 0.025 " + MDM3 +
                   " " + FE3 + "(aq). " + mk(2))),
    ("(b)(iv)", p("Using Fig. 4.2, determine the number of moles of salicylate that forms a complex with 1 mole of " + FE3 +
                  " ion. " + mk(2))),
    ("(b)(v)", p("Given that the iron(III) complex formed has a coordination number of 6, determine the formula of the complex ion "
                 "formed between " + FE3 + "(aq) and salicylate, " + SAL + sup(M) + ". " + mk(1))),
    ("(c)", p("The structures of salicylic acid and its isomer, " + b("T") + ", are shown below.") + F("Q4_c")),
    ("(c)(i)", p("With the aid of a suitable diagram, explain why the p" + i("K") + sub("a") + " of salicylic acid is " + b("much") +
                 " lower than p" + i("K") + sub("a") + " of " + b("T") + ". " + mk(2)),
               p("Aqueous sodium hydroxide is added to salicylic acid to form a buffer containing salicylic acid " + SAL + "H and "
                 "sodium salicylate, " + SAL + "Na.")),
    ("(c)(ii)", p("Construct an equation to illustrate how this buffer can regulate the pH change when a small amount of alkali is "
                  "added. " + mk(1))),
    ("(c)(iii)", p("Calculate the volume of 0.200 " + MDM3 + " NaOH solution needed to mix with 15.0 " + CM3 + " of a 0.100 " + MDM3 +
                   " solution of salicylic acid to obtain a pH of 3.5. " + mk(2))),
])

# ---------------------------------------------------------------- Q5
ACYL = IMG("Q5_aii", "2-methylbut-3-enoyl chloride")
KOTBU = IMG("Q5_av", "potassium tert-butoxide")
Q[5] = dict(marks=10, intro=[
    p("Phenylamine undergoes the following reaction scheme to produce compound " + b("M") + "."),
    F("Q5_intro"),
], parts=[
    ("(a)", ""),
    ("(a)(i)", p("Suggest the reagent in step 1. " + mk(1))),
    ("(a)(ii)", p(ACYL + " functions as an " + i("electrophile") + " in step 2.") +
                p("Explain the term " + i("electrophile") + ". " + mk(1))),
    ("(a)(iii)", p("A student claimed that he was able to obtain compound " + b("N") + " by carrying out step 2 directly on "
                   "phenylamine.") + p("Explain whether the student’s claim is valid or not. " + mk(1))),
    ("(a)(iv)", p("Identify the oxidation states of the N atoms in the organic compounds before and after step 4. " + mk(1))),
    ("(a)(v)", p("With reference to the role of " + KOTBU + ", explain why step 6 would not occur in the absence of " + KOTBU +
                 ". " + mk(1))),
    ("(b)", ""),
    ("(b)(i)", p("Compound " + b("O") + " reacts with sodium borohydride to give " + b("P") + ".") +
               p("Deduce the structure of " + b("P") + ". " + mk(1))),
    ("(b)(ii)", p("Explain the difference in reactivity between the alkene and the ketone functional groups towards sodium "
                  "borohydride. " + mk(2))),
    ("(c)", p("After step 6 is completed, by-product " + b("Q") + " is produced alongside " + b("M") + ". Further analysis revealed "
              "that " + b("Q") + " is C" + sub(8) + "H" + sub(20) + "N" + sub(2) + "Br" + sub(2) + ".") +
            p("Draw the structure of " + b("Q") + " and explain how it is formed as a by-product. " + mk(2))),
])
for n in Q:
    Q[n]["parts"] = [x for x in Q[n]["parts"] if x[1]]


def lead_inline(h):
    """A part's FIRST paragraph is left bare so its text continues the line the label sits on."""
    if h.startswith("<p>"):
        j = h.index("</p>")
        return h[3:j] + h[j + 4:]
    return h


NB = "&nbsp;"
def nbsp(h):
    """Bind a value to its unit (and the factors of a x 10^n) so a line never breaks between them."""
    h = re.sub(r"(\d) (?=(?:°C|K\b|g\b|kg\b|cm<sup>|dm<sup>|mol\b|kJ\b|J\b|V\b|A\b))", r"\1" + NB, h)
    h = re.sub(r"\b(mol|kJ|g) (?=(?:dm|mol|cm)\b)", r"\1" + NB, h)
    h = re.sub(r"(\d) × (?=10)", r"\1" + NB + "×" + NB, h)
    return h


def strip(h):
    h = re.sub(r'<div class="fig"[^>]*>figure</div>', " ", h)
    h = re.sub(r'<img [^>]*alt="([^"]*)"[^>]*>', r"\1", h)
    h = h.replace("<br>", " ")
    h = re.sub(r"</(p|li|tr|div)>", " ", h)
    h = re.sub(r"</(td|th)>", " | ", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = h.replace("&nbsp;", " ")
    return re.sub(r"\s+", " ", h).strip()


# Names printed INSIDE a snipped figure that content_text should still carry (search only).
EXTRA_TEXT = {
    (2, "(c)"): "Pt electrodes saturated CuBr2(aq) concentrated HX Cell 1 Cell 2",
    (3, "(b)"): "cyclopentadiene + 2H2 -> cyclopentane",
    (3, "(d)"): "buta-1,3-diene 1,2-addition product 1,4-addition product Br step 1 step 2 C6H5NH2 ethanol heat step 3 "
                "OCOCH3 compound Q compound P C10H13NO",
    (4, "(a)"): "A pale green solution SO2 Fe3+ pale yellow SCN- E blood red complex NH3 Na2CO3 B green ppt O2 C red-brown ppt gas D",
    (4, "(a)(v)"): "lower energy level higher energy level",
    (4, "(b)"): "salicylate",
    (4, "(b)(ii)"): "Absorbance Volume of Fe3+ Volume of salicylate",
    (4, "(c)"): "salicylic acid pKa 2.98 T pKa 4.58",
    (5, None): "phenylamine NHCOCH3 N KNO2 HCl diazonium H2O O KOC(CH3)3 BrCH2CH2N(CH3)2 M",
}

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
    assert "√" not in html
    rows.append({"question_number": n, "type": "structured", "section": None, "marks": d["marks"],
                 "content_html": html, "content_text": re.sub(r"\s+", " ", " ".join(x for x in text_bits if x)).strip(),
                 "parts": [{"label": l} for l, _, _ in parts]})
    # assets in DOM order: block placeholders by data-slot, inline images by filename (first use only)
    seen = []
    for m in re.finditer(r'data-slot="([^"]+)"|data-asset="([^"]+)"', html):
        if m.group(1):
            full, kind = m.group(1), "block"
        else:
            full, kind = m.group(2)[len("TJC_H2_P2_"):-len("_2024.png")], "inline"
        if full in seen:
            assert kind == "inline", ("duplicate block slot", full)
            continue
        seen.append(full)
        qs, slot = full.split("_", 1)
        assert qs == "Q%d" % n, full
        plan.append({"question": n, "part": None, "slot": slot, "ordinal": len(seen), "kind": kind, "storage_path": name(full)})

assert sum(r["marks"] for r in rows) == 75
(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks,", len(plan), "assets")
for a in plan: print("  Q%d %-6s ord %d  %s" % (a["question"], a["slot"], a["ordinal"], a["storage_path"]))
