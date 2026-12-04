"""Hand transcription of NJC 2024 H2 Prelim Paper 2 (9729/02, 6 structured Q, 75 marks, Nanyang JC, 23 Aug 2024)
-> questions.json + asset_plan.json. Typed from the school's "Paper 2 Compiled Suggested Solution (Final)" Word file and its
Word-exported PDF: the question paper with the school's answers typed into text boxes (blue 0000FF = answers, red FF0000 = marks
and marking notes, yellow highlight = alternative answers, black handwriting / drawings inside answer boxes = drawn answers).
Only the black question text is typed here. Same output contract as build_mi24_p2.py (what gen_parts_migration.py reads).
Run from the repo root:  python3 -I ingest/build_njc24_p2.py <outdir>
Then:  python3 -m ingest.gen_parts_migration <outdir> dest.sql --school NJC --year 2024 --paper 2 --level H2 --skip-assets=false

Conventions as build_mi24_p2.py (claude/style-guide.md): intro blocks, then one div.qpart per part; [n] is a span.mk at the end of
the instruction sentence; every figure is a block <div class="fig"> placeholder (captions typed as centred bold p.c); answer lines
and drawing space are not reproduced, but printed answer-slot labels are typed ("IUPAC name:", "A:", "Step I:", "Reagent and
condition:", "Type of reaction:"); Tables 2.1, 2.2 and the 4(a) step table are typed; slot = part label without brackets.
Fourth-level labels: 2(c)(iii)(I) and (II) each carry their own [1], so they are parts "(c)(iii)(I)" / "(c)(iii)(II)" after a
lead-in "(c)(iii)". 6(a)(iv)(I) and (II) share ONE printed [2], so 6(a)(iv) is one part with (I) and (II) typed inside it.

School slips corrected (standing "fix grammar/spelling" ruling; veto-able):
  part numbering: Q3 printed (i), (i), (ii) -> (i), (ii), (iii); Q5 printed (a)(i), (a)(iii) -> (a)(i), (a)(ii);
    Q6(b) printed (i), (ii), (iii), (iii) -> (i), (ii), (iii), (iv);
  marks: Q2 printed "[Total: 21]" but its parts sum to 22 (the cover page says 22, paper total 75): 22 used;
    6(b)(ii) has no printed mark; Q6 totals 17 only with [1] there (the school's answer says "1m"): [1] added;
  2(a) "Some information ... are provided" -> "is provided" (+ full stop); 2(a)(iii) "The bond angle ... are different" ->
    "The bond angles ... are different"; 2(c)(iii) and 5(e) "750 C" / "550 C" / "450 C" -> "°C" (symbol lost in the export);
  2(e)(ii) "C−Mg bond ... break" -> "breaks", "−CH2CH3 attack" -> "attacks"; 2(e)(iv) "undergo" -> "undergoes";
  4(a) "the compounds R to S" -> "R and S"; 5(d)(ii) "anhydrous condition" -> "conditions";
  5(d)(iii) "Arrange the compounds according in increasing order" -> "in increasing order";
  6(a) ". ." -> "."; 6(a)(v) "a(ii)" -> "(a)(ii)"; 6(b) "KSCN, were added" -> "KSCN, was added".
Left as printed (user ruled 2026-12-04, "leave it"): 1(b)(ii) product "CH(OH)CHCHO" (no C=C shown).
Snips (crop_njc24_p2_questions.py): 4(a) scheme with the blue R and S answer structures whited out (empty boxes kept).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SCHOOL, LEVEL, PAPER, YEAR = "NJC", "H2", "P2", 2024
FIG = '<div class="fig">figure</div>'
M = "−"                              # minus sign U+2212
def sub(s): return "<sub>%s</sub>" % s
def sup(s): return "<sup>%s</sup>" % s
def i(s): return "<i>%s</i>" % s
def b(s): return "<b>%s</b>" % s
def mk(n): return '<span class="mk">[%d]</span>' % n
def p(s): return "<p>%s</p>" % s
def c(s): return '<p class="c">%s</p>' % s
def cap(s): return c(b(s))
def th(s): return "<th>%s</th>" % s
def td(s, style=""): return "<td%s>%s</td>" % ((' style="%s"' % style) if style else "", s)
def tr(*cells): return "<tr>%s</tr>" % "".join(cells)
def table(*rows): return '<table class="qt">%s</table>' % "".join(rows)

L = '<i class="el">l</i>'                  # element l
STD = sup('<span class="pl-sym">⦵</span>')
EM = "&emsp;"
CEL = "°C"
CL = "C" + L
BECL2 = "Be" + CL + sub(2)
ALCL3 = "A" + L + CL + sub(3)
HCL = "H" + CL
NO3 = "NO" + sub(3) + sup(M)
NO2 = "NO" + sub(2) + sup(M)
H2O = "H" + sub(2) + "O"
CH3 = "CH" + sub(3)
ET = "CH" + sub(2) + "CH" + sub(3)
FESCN = "[Fe(SCN)(" + H2O + ")" + sub(5) + "]" + sup("2+")
MOL1 = "mol" + sup(M + "1")

Q = {}   # qn -> dict(marks, intro=[blocks], parts=[(label, html[, tail])])
# ---------------------------------------------------------------- Q1  (9)
Q[1] = dict(marks=9, intro=[], parts=[
    ("(a)", p("Element " + b("A") + " is from Period 4 of the Periodic Table. The first eight ionisation energies of element " + b("A") +
              ", in kJ " + MOL1 + ", are") +
            c(EM.join(["947", "1798", "2735", "4837", "6043", "12310", "14300", "16800"]))),
    ("(a)(i)", p("Identify element " + b("A") + " and explain your answer. " + mk(2))),
    ("(a)(ii)", p("Explain the difference between the first ionisation energy of element " + b("A") + " compared to the element to its "
                  "right on the Periodic Table. " + mk(2))),
    ("(b)", p("In organic chemistry, an aldol is a structure consisting of a hydroxy group (−OH) two carbons away from either an aldehyde "
              "or a ketone.") +
            p("Aldols are the product of a carbon-carbon bond-formation reaction, giving them wide applicability as a precursor for a "
              "variety of other compounds.")),
    ("(b)(i)", p("Give the IUPAC name of the structure below. " + mk(1)) + FIG + p("IUPAC name:")),
    ("(b)(ii)", p("The compound above undergoes elimination to form the following product: CH(OH)CHCHO.") +
                p("Give the reagents and conditions for the reaction. " + mk(1))),
    ("(b)(iii)", p("State the isomerism which the product displays. " + mk(1))),
    ("(b)(iv)", p("With the use of a diagram, explain why the " + i("cis") + " isomer is formed preferentially. " + mk(2))),
])

# ---------------------------------------------------------------- Q2  (22)
Q[2] = dict(marks=22, intro=[], parts=[
    ("(a)", p("Some information about " + NO3 + " and " + NO2 + " is provided in Table 2.1 and Table 2.2.") +
            cap("Table 2.1") +
            table(tr(td("Electron arrangement around N in " + NO3), td("3 bond pairs &amp; 0 lone pair")),
                  tr(td("Electron arrangement around N in " + NO2), td("2 bond pairs &amp; 1 lone pair"))) +
            cap("Table 2.2") +
            table(tr(td("Nitrogen−oxygen bond in " + NO3), td("0.124 nm")),
                  tr(td("Theoretical N−O bond length"), td("0.136 nm")),
                  tr(td("Theoretical N=O bond length"), td("0.115 nm"))) +
            p("Fig. 2.1 shows a possible structure of " + NO3 + ".") + FIG + cap("Fig. 2.1")),
    ("(a)(i)", p("Use relevant information from the above tables to explain why Fig. 2.1 does not represent an accurate model for the "
                 "bonding in " + NO3 + ". " + mk(1))),
    ("(a)(ii)", p("Nitrogen atoms undergo the same type of hybridisation as carbon atoms do.") +
                p("Suggest the mixing and overlap of atomic orbitals which accounts for the N−O bond length in " + NO3 + ". " + mk(3))),
    ("(a)(iii)", p("The bond angles around nitrogen in " + NO3 + " and " + NO2 + " are different.") +
                 p("Use VSEPR theory to explain how the bond angle in " + NO3 + " is different from that in " + NO2 + ". " + mk(2))),
    ("(b)", p("When solid magnesium nitrate is heated, it decomposes to give magnesium oxide, oxygen and nitrogen dioxide gas.")),
    ("(b)(i)", p("Write an equation for the decomposition of solid magnesium nitrate. " + mk(1))),
    ("(b)(ii)", p("Zinc nitrate decomposes in the same way as magnesium nitrate when it is heated.") +
                p("Use data from the Data Booklet to explain the difference in decomposition temperature between zinc nitrate and "
                  "magnesium nitrate. " + mk(3))),
    ("(c)", p("Magnesium and beryllium are Group 2 elements, but beryllium behaves differently from that of magnesium. There is said to "
              "be a ‘diagonal relationship’ between beryllium and aluminium as they show similar chemical behaviour due to their "
              "similarities in electronegativity and charge density.")),
    ("(c)(i)", p("Draw the dot-and-cross diagram to show the bonding in " + BECL2 + ". " + mk(1))),
    ("(c)(ii)", p("When a few drops of water are added to solid beryllium chloride, steamy white fumes are evolved and a white solid "
                  "remains, which is insoluble in water.") +
                p("Write a balanced equation for this reaction. " + mk(1))),
    ("(c)(iii)", p("At 750 " + CEL + ", the relative molecular mass of gaseous beryllium chloride corresponds to the formula " + BECL2 +
                   ". At 550 " + CEL + ", gaseous beryllium chloride exists as a mixture of " + BECL2 + " and " + b("Y") +
                   " (relative molecular mass of " + b("Y") + " is 160).")),
    ("(c)(iii)(I)", p("Suggest the structure of " + b("Y") + ", showing any dative bonding. " + mk(1))),
    ("(c)(iii)(II)", p("Determine the relative ratio of " + BECL2 + " and " + b("Y") + " in a gaseous sample at 550 " + CEL +
                       " which has a relative molecular mass of 100. " + mk(1))),
    ("(d)", p("Magnalium is an alloy of aluminium and magnesium which is used in boat-building. The diagram below shows some reactions "
              "of magnalium.") + FIG +
            p("Identify " + b("A") + ", " + b("B") + " and " + b("C") + ". " + mk(2)) +
            p(b("A") + ":") + p(b("B") + ":") + p(b("C") + ":")),
    ("(e)", p("Grignard reagents, RMgX, can be prepared by the reaction of magnesium with halogenoalkane, RX, using dry ether as the "
              "solvent.") +
            p("A Grignard reaction occurs when a Grignard reagent is reacted with a carbonyl compound to prepare alcohols in a two-step "
              "reaction. An example of a Grignard reaction is shown below.") + FIG),
    ("(e)(i)", p("What type of reaction takes place in steps " + b("I") + " and " + b("II") + "? " + mk(2)) +
               p("Step " + b("I") + ":") + p("Step " + b("II") + ":")),
    ("(e)(ii)", p("Step " + b("I") + " of the above Grignard reaction is known to proceed via the following two stages:") +
                p("Stage 1: The covalent bond C−Mg in " + CH3 + "CH" + sub(2) + "MgBr breaks to give " + sup(M) + ET + " and MgBr" +
                  sup("+") + ".") +
                p("Stage 2: " + sup(M) + ET + " attacks the carbonyl carbon in " + CH3 + "CHO to give the intermediate") + FIG +
                p("Using the information given above, draw the mechanism to describe step " + b("I") + " of the Grignard reaction, "
                  "showing dipoles, lone pairs, and curly arrows. " + mk(2))),
    ("(e)(iii)", p("Suggest and explain whether a single enantiomer or a racemic mixture of the organic product is formed in the above "
                   "Grignard reaction. " + mk(1))),
    ("(e)(iv)", p(CH3 + "CO(CH" + sub(2) + ")" + sub(5) + "MgBr undergoes the Grignard reaction to give a product with molecular formula "
                  "of C" + sub(7) + "H" + sub(14) + "O.") +
                p("Draw the structural formula of the product. " + mk(1))),
])

# ---------------------------------------------------------------- Q3  (6)
Q[3] = dict(marks=6, intro=[], parts=[
    ("(a)", p("Ethyne, C" + sub(2) + "H" + sub(2) + ", can be produced from methane, as shown in the equation below.") +
            c("2CH" + sub(4) + "(g) ⇌ C" + sub(2) + "H" + sub(2) + "(g) + 3H" + sub(2) + "(g)" + EM + EM + "Δ" + i("H") + " &gt; 0") +
            p("At a constant pressure of 4.0 × 10" + sup(6) + " Pa, 1.20 mol of CH" + sub(4) + " in a sealed vessel is allowed to reach "
              "equilibrium. At equilibrium, 70% of the original sample of CH" + sub(4) + " has reacted.")),
    ("(a)(i)", p("Write the " + i("K") + sub("p") + " expression for the reaction. " + mk(1))),
    ("(a)(ii)", p("Calculate " + i("K") + sub("p") + " for the reaction, stating the units. " + mk(3))),
    ("(a)(iii)", p("Suggest why the reaction becomes spontaneous at high temperature. " + mk(2))),
])

# ---------------------------------------------------------------- Q4  (7)
Q[4] = dict(marks=7, intro=[], parts=[
    ("(a)", p("Cyclohexanone can be converted to compound " + b("T") + " in 3 steps.") +
            p("Suggest the reagents and conditions for steps " + b("1") + " to " + b("3") + " and draw the structure of the compounds " +
              b("R") + " and " + b("S") + " in the synthetic scheme below. " + mk(5)) + FIG +
            table(tr(th("step"), th("reagents and conditions")),
                  tr(td(b("1")), td("")), tr(td(b("2")), td("")), tr(td(b("3")), td("")))),
    ("(b)", p("Suggest a simple chemical test that could be used to distinguish between compounds " + b("X") + " and " + b("Y") +
              ". You should state what you would observe for each compound. " + mk(2)) + FIG +
            p("Reagent and condition:") + p("Observation:")),
])

# ---------------------------------------------------------------- Q5  (14)
Q[5] = dict(marks=14, intro=[
    p("The Koch reaction is an organic reaction for the synthesis of carboxylic acids from alkenes. The reaction is a strongly "
      "acid-catalysed carbonylation using carbon monoxide, and typically occurs at harsh conditions."),
    p("The mechanism for the formation of " + b("K") + " from 2-ethylpent-1-ene is shown below."), FIG], parts=[
    ("(a)(i)", p("State the role of H" + sup("+") + " in Step 1. " + mk(1))),
    ("(a)(ii)", p("State the type of isomerism " + b("K") + " displays and draw the isomers. " + mk(2))),
    ("(b)(i)", p(b("L") + ", a structural isomer of " + b("K") + ", is a minor product formed from 2-ethylpent-1-ene in the Koch reaction.") +
               p("Suggest the structure of " + b("L") + ". " + mk(1))),
    ("(b)(ii)", p("Explain why " + b("K") + " is formed preferentially over " + b("L") + ". " + mk(2))),
    ("(c)", p("1 mole of compound " + b("M") + ", C" + sub(8) + "H" + sub(14) + ", was heated with H" + sub(2) + "SO" + sub(4) +
              "(aq) and KMnO" + sub(4) + ". 2 moles of propanone and 2 moles of CO" + sub(2) + " were produced in the reaction.") +
            p("Suggest the structure of compound " + b("M") + ". " + mk(1))),
    ("(d)", p("A variation of the Koch reaction is the Gattermann Koch Reaction, which converts a benzene into benzaldehyde as shown in "
              "the equation below.") + FIG),
    ("(d)(i)", p("Suggest the type of reaction of the Gattermann Koch Reaction. " + mk(1))),
    ("(d)(ii)", p("By considering the role of " + ALCL3 + ", explain why the above reaction can only occur under anhydrous conditions. " +
                  mk(1))),
    ("(d)(iii)", p("The Gattermann Koch Reaction was repeated with the following compounds:") + FIG +
                 p("Arrange the compounds in increasing order of reactivity. Explain your answer. " + mk(3))),
    ("(e)", p("At 450 " + CEL + ", 5.00 g of the hydrocarbon " + b("X") + " was found to exert a pressure of 50 kPa in a 4.0 × 10" +
              sup(3) + " cm" + sup(3) + " vessel.")),
    ("(e)(i)", p("Prove that the molar mass of " + b("X") + " is 150.2 g " + MOL1 + ". " + mk(1))),
    ("(e)(ii)", p("The actual molar mass of " + b("X") + " is 144.0 g " + MOL1 + ". Explain why the experimental value calculated in " +
                  b("(e)(i)") + " is higher than the actual value. " + mk(1))),
])

# ---------------------------------------------------------------- Q6  (17)
Q[6] = dict(marks=17, intro=[], parts=[
    ("(a)", p("Gilding metal is a type of brass alloy that consists of copper and a small amount of zinc, ranging from 5% to 11% by mass. "
              "Copper is very malleable and is hardened by the addition of zinc.") +
            p("The proportions of copper and zinc determine the exact properties of the gilding metal and can be determined by chemical "
              "analysis.") +
            p("2.72 g of brass " + b("A") + " was dissolved in 30 cm" + sup(3) + " of excess concentrated nitric acid, forming a blue "
              "solution " + b("B") + ", containing both copper and zinc ions.") +
            p("When solution " + b("B") + " was heated with ammonium thiocyanate, NH" + sub(4) + "SCN, precipitate " + b("C") +
              " and a gas were produced. The precipitate " + b("C") + " was found to have a mass of 4.69 g.")),
    ("(a)(i)", p("Precipitate " + b("C") + " has the following composition by mass.") +
               c(EM.join(["Cu, 52.2%;", "S, 26.4%;", "C, 9.9%;", "N, 11.5%"])) +
               p("Calculate the empirical formula of precipitate " + b("C") + ". " + mk(1))),
    ("(a)(ii)", p("Use the information provided and your answer from " + b("(a)(i)") + ", calculate the percentage by mass of zinc in "
                  "brass " + b("A") + ". Hence, suggest if brass " + b("A") + " is a gilding metal. " + mk(3))),
    ("(a)(iii)", p("Explain why precipitate " + b("C") + " is white. " + mk(2))),
    ("(a)(iv)", p("When sulfur dioxide, SO" + sub(2) + ", was bubbled into blue solution " + b("B") + ", the solution turned colourless "
                  "and no solid was formed.") +
                p(b("(I)") + " Construct a balanced equation for the reaction between solution " + b("B") + " and SO" + sub(2) + ".") +
                p(b("(II)") + " By selecting appropriate " + i("E") + STD + " values from the Data Booklet, explain why it would be "
                  "expected that this redox reaction would " + b("not") + " occur. " + mk(2))),
    ("(a)(v)", p("With reference to your answer from " + b("(a)(ii)") + ", prove that the concentration of copper ion in solution " +
                 b("B") + " is 1.29 mol dm" + sup(M + "3") + ". Hence, explain why the reaction between solution " + b("B") + " and SO" +
                 sub(2) + " does in fact occur. " + mk(2))),
    ("(b)", p("When excess potassium thiocyanate, KSCN, was added to a yellow solution containing iron(III) ions, a blood red solution "
              "containing " + FESCN + "(aq) was formed.")),
    ("(b)(i)", p("Draw the dot-and-cross diagram to show the bonding in KSCN. " + mk(2))),
    ("(b)(ii)", p("Draw a diagram of the structure of " + FESCN + ", showing the 3-dimensional arrangement around the Fe(III) ion. " + mk(1))),
    ("(b)(iii)", p("State the type of reaction taking place and write a balanced equation, with state symbols, for the reaction. " + mk(2)) +
                 p("Type of reaction:") + p("Equation:")),
    ("(b)(iv)", p("Explain why the colours of the aqueous ions, Fe" + sup("3+") + " and " + FESCN + ", are different. " + mk(2))),
])


def lead_inline(h):
    """A part's FIRST paragraph is left bare so its text continues the line the label sits on."""
    if h.startswith("<p>"):
        j = h.index("</p>")
        return h[3:j] + h[j + 4:]
    return h

NB = "&nbsp;"
def nbsp(h):
    """Bind a value to its unit (and the factors of a x 10^n) so a line never breaks between them."""
    h = re.sub(r"(\d) (?=(?:°C|K\b|g\b|kg\b|kPa\b|Pa\b|bar\b|atm\b|cm<sup>|dm<sup>|mol\b|kJ\b|J\b|nm\b|ppm\b|mg\b|V\b|A\b|h\b))", r"\1" + NB, h)
    h = re.sub(r"\b(mol|kJ|kg|g) (?=(?:dm|mol|kg)\b)", r"\1" + NB, h)
    h = re.sub(r"</sup> (?=(?:atm|dm|mol|Pa|cm)\b)", "</sup>" + NB, h)
    h = re.sub(r"(\d) × (?=10)", r"\1" + NB + "×" + NB, h)
    return h

# ---------------------------------------------------------------- assemble
def strip(h):
    h = h.replace(FIG, " ").replace("<br>", " ")
    h = re.sub(r"</(p|li|tr|div)>", " ", h)
    h = re.sub(r"</(td|th)>", " | ", h)
    h = re.sub(r"<span[^>]*>\s*</span>", " ", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = h.replace("&emsp;", " ").replace("&nbsp;", " ").replace("&amp;", "&").replace("&gt;", ">").replace("&lt;", "<")
    return re.sub(r"\s+", " ", h).strip()

# Names printed in a snipped figure that content_text should still carry (search only).
EXTRA_TEXT = {(1, "(b)(i)"): "HO Cl O",
              (2, "(a)"): "N+ O O- O-",
              (2, "(d)"): "sample of magnalium HCl(aq) colourless solution excess NaOH(aq) white ppt filter colourless filtrate B "
                          "white residue A a few drops of HCl(aq) white solid C",
              (2, "(e)"): "CH3CH2MgBr Grignard reagent + CH3CHO Step I O- MgBr+ H-C-CH3 CH2CH3 Step II OH Mg(OH)Br",
              (2, "(e)(ii)"): "O- MgBr+ H-C-CH3 CH2CH3",
              (4, "(a)"): "cyclohexanone step 1 compound R step 2 compound S step 3 NHCH3 compound T",
              (4, "(b)"): "HO CH(COOH)CH3 compound X HO CH(OH)CH2CH3 compound Y",
              (5, None): "CH2CH3 CH2 CH2CH2CH3 H+ Step 1 CH3 CO + H2O Step 2 OH O + H+ K",
              (5, "(d)"): "benzene + CO + HCl AlCl3 benzaldehyde H O",
              (5, "(d)(iii)"): "A H3C B H3C CH3 C O2N"}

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
    assert "%%" not in html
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
assert not any("√" in r["content_html"] for r in rows)          # sqrt check (paper-log-2024 stage 2)
(OUT / "questions.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "asset_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(rows), "questions,", sum(r["marks"] for r in rows), "marks,", len(plan), "assets")
for a in plan: print("  Q%d %-6s ord %d  %s" % (a["question"], a["slot"], a["ordinal"], a["storage_path"]))
