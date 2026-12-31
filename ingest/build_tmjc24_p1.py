"""TMJC 2024 H2 P1 (9729/01, 19 Sep 2024): the 30 questions, hand-typed.

The docx is paragraph-flow with auto-numbering (the flow extractor finds only 7
of 30), so the text is typed here and checked against the Word PDF.
usage: python3 -I build_tmjc24_p1.py <outdir>   -> questions.json, asset_plan.json

Wording changes to the school's text: Q10 "The following enthalpy changes of the
following substances" -> "The enthalpy changes of the following substances";
Q12 stray full stop in option C; Q18 "compound is" -> "compounds is"; Q20 "more
unlikely" -> "less likely"; Q27 "made up of Pb2+/Pb half-cell and the" -> "made
up of a Pb2+/Pb half-cell and an"; Q28 "set up" -> "set-up".
Typography: x -> times, U+2212, data booklet line, Q30 MathType arrow -> ⇌.
"""
import html, json, re, sys
from pathlib import Path

FIG = '<div class="fig">figure</div>'
DB = "Use of the data booklet is relevant to this question."
NAME = "TMJC_H2_P1_Q%d_%s_2024.png"
PLIM = '<sup><span class="pl-sym">⦵</span></sup>'


def h(s):
    """_{sub} ^{sup} **bold** *italic* -> html; element l in C/A + l."""
    s = html.escape(s, quote=False)
    s = re.sub(r"_\{(.*?)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"\^\{(.*?)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.*?)\*", r"<i>\1</i>", s)
    s = re.sub(r"(?<=[CA])l(?![a-z])", '<i class="el">l</i>', s)
    return s.replace("⦵", PLIM)


def P(s, c="qstem"):
    return '<p class="%s">%s</p>' % (c, h(s))


def STMTS(*xs):
    return '<ol class="stmts">%s</ol>' % "".join("<li>%s</li>" % h(x) for x in xs)


def BUL(*xs):
    return '<ul class="stmts">%s</ul>' % "".join("<li>%s</li>" % h(x) for x in xs)


def OPTS(*xs):
    return '<table class="opts-table">%s</table>' % "".join(
        '<tr><td class="ol">%s</td><td>%s</td></tr>' % (L, h(x)) for L, x in zip("ABCD", xs))


def COLS(head, rows, raw=False):
    f = (lambda x: x) if raw else h
    out = '<tr><td class="ol"></td>%s</tr>' % "".join("<td>%s</td>" % h(x) for x in head)
    for L, r in zip("ABCD", rows):
        out += '<tr><td class="ol">%s</td>%s</tr>' % (L, "".join("<td>%s</td>" % f(x) for x in r))
    return '<table class="opts-table">%s</table>' % out


def QT(head, rows):
    out = "<tr>%s</tr>" % "".join("<th>%s</th>" % h(x) for x in head)
    out += "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % h(x) for x in r) for r in rows)
    return '<table class="qt center">%s</table>' % out


def IMG(qn, slot):
    return '<img data-asset="%s" alt="">' % (NAME % (qn, slot))


Q, PLAN = [], []


def plain(s):
    s = s.replace('<span class="fnum">1</span>', '<span class="fnum">1/</span>')  # text only
    s = re.sub(r"<img[^>]*>|" + re.escape(FIG), " ", s)
    s = re.sub(r"</(p|li|td|th|div|tr|b)>(?=<(p|li|td|th|div|tr|b)[ >])|</(p|li|td|th|div|tr|table|ol|ul)>", " ", s)
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def add(qn, parts, options, figs=()):
    """figs: (slot, kind) in DOM order."""
    body = "\n".join(parts)
    if isinstance(options, (list, tuple)):
        options = dict(zip("ABCD", options))
    opts = {L: plain(h(v)) for L, v in options.items()}
    Q.append({"question_number": qn, "type": "mcq", "marks": 1, "content_html": body,
              "content_text": plain(body), "options": opts})
    if any(k == "option" for _, k in figs):
        Q[-1]["content_text"] += " " + " ".join("ABCD")
    for i, (slot, kind) in enumerate(figs, 1):
        PLAN.append({"question": qn, "slot": slot, "kind": kind, "ordinal": i,
                     "storage_path": NAME % (qn, slot)})


def simple(qn, parts, opts, figs=()):
    add(qn, list(parts) + [OPTS(*opts)], opts, figs)


def figopts(qn, parts, stem=0):
    figs = [("stem%d" % (i + 1), "block") for i in range(stem)] + [(L, "option") for L in "ABCD"]
    add(qn, list(parts) + [FIG], {L: "[structure %s]" % L for L in "ABCD"}, figs)


STEM = [("stem1", "block")]
S123 = ("1, 2 and 3", "1 and 2 only", "2 and 3 only", "3 only")

add(1, [P(DB),
        '<p class="qstem">A stream of gaseous <span class="stk"><span>40</span><span>20</span></span>Ca<sup>2+</sup> charged ions was passed through an electric field between two oppositely charged plates and the Ca<sup>2+</sup> ions were deflected at an angle of +15.0°.</p>',
        P("Under the same electric field, a stream of unknown gaseous **X**^{3−} ion was deflected at an angle of −29.0°. What is a possible atomic number of **X**?"),
        OPTS("15", "24", "31", "34")], ("15", "24", "31", "34"))

simple(2, [P("Which statements correctly describe an electron shell with the principal quantum shell number *n* = 2?"),
           STMTS("A total of 10 electrons can be accommodated in this shell.",
                 "An orbital from this shell must be dumb-bell in shape.",
                 "The energy level of the orbitals in this shell is higher than that in *n* = 1.")], S123)

rows = [("bromine trifluoride", "bent", "polar"), ("phosphorus trichloride", "trigonal pyramidal", "polar"),
        ("sulfur dichloride", "linear", "non-polar"), ("trifluoromethane", "tetrahedral", "non-polar")]
add(3, [P("The table identifies the shape and polarity of four molecules."), P("Which row is correct?"),
        COLS(("molecule", "molecular shape", "polarity"), rows)],
    [" ".join(r) for r in rows])

rows = [("copper", "high melting point, conducts electricity when solid and when molten"),
        ("silicon dioxide", "high melting point, does not conduct electricity in any state"),
        ("aluminium bromide", "high melting point, conducts electricity when molten but not when solid"),
        ("phosphorus pentachloride", "low melting point, does not conduct electricity in any state")]
add(4, [P("The table shows four species with their corresponding physical properties."),
        P("Which species does **not** correspond to its description of physical properties?"),
        COLS(("species", "physical properties"), rows)], [" ".join(r) for r in rows])

figopts(5, [P(DB), P("Which of the following shows the correct trends when the melting points of the elements, Mg, Al, Si and P are plotted against their atomic radii?")])

simple(6, [P("Which statement is correct about the halogens (X_{2}) chlorine, bromine and iodine as well as their corresponding hydrogen halides (HX)?")],
       ("The colour intensity of the halogens decreases from Cl_{2} to I_{2}.",
        "The oxidising power of the halogens decreases from Cl_{2} to I_{2}.",
        "The thermal stability of HX increases from HCl to HI.",
        "The volatility of HX increases from HCl to HI."))

figopts(7, ['<p class="qstem">Which graph correctly represents the relationship between (<span class="frac"><span class="fnum">1</span><span class="fden">pV</span></span>) and pressure for an ideal gas at constant temperature?</p>'])

simple(8, [P("1 dm^{3} of a gaseous hydrocarbon was mixed with excess oxygen. When the mixture undergoes complete combustion, the volume contracted by 2 dm^{3}. When the resultant mixture was passed through concentrated sodium hydroxide, the gas volume further decreased by 2 dm^{3}. All volumes were measured at room temperature and pressure."),
           P("What is the empirical formula of the hydrocarbon?")], ("CH", "CH_{2}", "C_{2}H_{3}", "C_{3}H_{4}"))

simple(9, [P("Substances **X** and **Y** react to form product **Z**."), P("2**X** + **Y** → 2**Z**", "c"),
           P("The reaction was studied and the following data were obtained."),
           QT(("experiment", "[**X**] / mol dm^{−3}", "[**Y**] / mol dm^{−3}", "initial rate / mol dm^{−3} min^{−1}"),
              [("1", "0.10", "0.10", "0.020"), ("2", "0.20", "0.10", "0.080"), ("3", "0.15", "0.23", "0.045")]),
           P("What is the order of reaction with respect to **X** and **Y**?")],
       ("First order with respect to **X** and zero order with respect to **Y**.",
        "Second order with respect to **X** and first order with respect to **Y**.",
        "First order with respect to **X** and first order with respect to **Y**.",
        "Second order with respect to **X** and zero order with respect to **Y**."))

simple(10, [P("The enthalpy changes of the following substances are provided."),
            QT(("", "/ kJ mol^{−1}"), [("standard enthalpy change of combustion of graphite", "−394"),
                                      ("standard enthalpy change of formation of water", "−286"),
                                      ("standard enthalpy change of formation of liquid ethanol", "−277")]),
            P("What is the standard enthalpy change of combustion of liquid ethanol?")],
       ("−403 kJ mol^{−1}", "−957 kJ mol^{−1}", "−1369 kJ mol^{−1}", "−1865 kJ mol^{−1}"))

simple(11, [P("Which processes result in an increase in entropy?"),
            STMTS("crystallisation of salt from its saturated solution", "condensation of steam to water",
                  "combustion of hydrogen gas", "mixing of two miscible liquids")],
       ("1 and 2 only", "2 and 3 only", "3 and 4 only", "4 only"))

simple(12, [P("Consider the following equilibrium reaction:"),
            P("H_{2}(g) + Cl_{2}(g) ⇌ 2HCl(g)    Δ*H* < 0", "c"),
            P("Which of the following changes will decrease the equilibrium yield of HCl?")],
       ("adding more H_{2}(g)", "adding a suitable catalyst", "decreasing the volume of the system", "increasing the temperature"))

r13 = [("HCl and NaCl",), ("Na_{2}HPO_{4} and H_{3}PO_{4}",), ("H_{2}O_{2} and HO_{2}^{−}",)]
t13 = "".join('<tr><td class="ol">%s</td><td>%s</td></tr>' % (L, h(r[0])) for L, r in zip("ABC", r13))
t13 += '<tr><td class="ol">D</td><td>%s</td></tr>' % IMG(13, "optD")
add(13, [P("Which of the following is **not** an acid-conjugate base pair?"), '<table class="opts-table">%s</table>' % t13],
    [r[0] for r in r13] + ["[structure D]"], [("optD", "inline")])

simple(14, [P("Values of ionic product, *K*_{w}, for water at different temperatures are given below."),
            QT(("temperature / °C", "0", "25", "100"),
               [("*K*_{w} / mol^{2} dm^{−6}", "1.1 × 10^{−15}", "1.0 × 10^{−14}", "5.1 × 10^{−13}")]),
            P("Which statement is true?")],
       ("pOH + p*K*_{w} = 14 at 0 °C.", "At temperatures higher than 25 °C, [H^{+}] > [OH^{−}].",
        "The pH of water is expected to be 6.1 at 100 °C.", "The dissociation of water is an exothermic process."))

simple(15, [P("What is the largest mass of sodium ethanedioate, Na_{2}C_{2}O_{4} (*M*_{r} = 134.0) that can be added to 25 cm^{3} of 1.1 × 10^{−3} mol dm^{−3} solution of calcium nitrate, Ca(NO_{3})_{2} before a precipitate forms? [*K*_{sp} of CaC_{2}O_{4} = 2.50 × 10^{−9} mol^{2} dm^{−6}]")],
       ("2.5 × 10^{−5} g", "7.6 × 10^{−6} g", "7.5 × 10^{−9} g", "2.5 × 10^{−9} g"))

figopts(16, [P("When reacted with chlorine, hydrocarbon **X** undergoes free radical substitution. In a propagation step, the free radical **Y**• is formed."),
             P("**X** + Cl• → **Y**• + HCl", "c"),
             P("What is a likely structure of hydrocarbon **X** if there are 5 possible constitutional isomers of **Y**•?")])

r17 = [("4", "4"), ("4", "8"), ("8", "4"), ("8", "8")]
add(17, [P("Compound **J** reacts with excess concentrated sulfuric acid to form compound **K**."), FIG,
         P("How many stereoisomers exist for **J** and for **K**?"), COLS(("**J**", "**K**"), r17)],
    ["J %s, K %s" % r for r in r17], STEM)

figopts(18, [P("The compound *zingiberene* gives ginger its distinct flavour."), FIG,
             P("Which of the following compounds is **not** produced from the reaction between *zingiberene* and hot acidified KMnO_{4}?")], stem=1)

simple(19, [P("The molecular formula of alcohol **V** is C_{5}H_{12}O."), P("Alcohol **V**:"),
            BUL("can be dehydrated to form two alkenes only.", "reacts with alkaline aqueous iodine to form yellow ppt."),
            P("What could be the identity of **V**?")],
       ("CH_{3}C(CH_{3})_{2}CH_{2}OH", "(CH_{3})_{2}C(OH)CH_{2}CH_{3}", "(CH_{3})_{2}CHCH(OH)CH_{3}", "CH_{3}CH_{2}CH_{2}CH(OH)CH_{3}"))

simple(20, [P(DB), P("Epoxidation of ethene occurs much more readily than epoxidation of benzene."), FIG,
            P("Which statements explain the above observation?"),
            STMTS("The extent of delocalisation of six unbonded p electrons of benzene will decrease if benzene undergoes epoxidation.",
                  "The aromaticity of benzene gives it extra stability which makes epoxidation less likely to occur.",
                  "The carbon-carbon double bond of alkene is weaker than carbon-carbon bond of benzene.")],
       ("1, 2 and 3", "1 and 2 only", "2 and 3 only", "1 only"), STEM)

r21 = [("W", "Y", "Z", "X"), ("W", "Z", "Y", "X"), ("X", "Z", "Y", "W"), ("Y", "Z", "X", "W")]
t21 = '<tr><td class="ol"></td><td colspan="4">fastest → slowest</td></tr>' + "".join(
    '<tr><td class="ol">%s</td>%s</tr>' % (L, "".join("<td><b>%s</b></td>" % x for x in r)) for L, r in zip("ABCD", r21))
add(21, [P("A comparison is made on the rate of hydrolysis of four halogen-containing organic compounds by hot NaOH(aq)."),
         '<table class="qt center"><tr>%s</tr><tr>%s</tr></table>' % (
             "".join("<td>%s</td>" % h(x) for x in ("CH_{3}CH_{2}COCl", "C_{6}H_{5}Cl", "(CH_{3})_{3}CI", "(CH_{3})_{3}CCl")),
             "".join("<td><b>%s</b></td>" % x for x in "WXYZ")),
         P("How would these rates compare?"), '<table class="opts-table">%s</table>' % t21],
    [" → ".join(r) for r in r21])

simple(22, [P("Which reaction results in the **smallest** change in *M*_{r} of the organic compound?")],
       ("chloroethane with hot ethanolic NaOH", "chloroethane with excess NH_{3} heated in a sealed tube",
        "chloroethane with hot ethanolic NaCN, followed by LiAlH_{4}",
        "chloroethane with hot aqueous NaOH, followed by hot acidified KMnO_{4}"))

simple(23, [P("*Aldosterone* is a hormone produced in the adrenal gland and is crucial for blood pressure regulation."), FIG,
            P("Which reagent will **not** give an observable change when added to *aldosterone*?")],
       ("Fehling’s reagent", "sodium carbonate", "phosphorus pentachloride", "2,4-dinitrophenylhydrazine"), STEM)

simple(24, [P("Chiral halogenoalkanes undergo nucleophilic substitution with hot NaOH(aq) to form alcohols."),
            P("The reaction mechanism is either S_{N}1 or S_{N}2."), P("Which statements are correct?"),
            STMTS("S_{N}1 mechanism involves only one step.", "Racemisation can occur in the S_{N}1 mechanism.",
                  "Hydrolysis of a 3° halogenoalkane takes place by the S_{N}1 mechanism because the alkyl groups stabilise the carbocation intermediate.")],
       ("1, 2 and 3", "1 and 2 only", "1 and 3 only", "2 and 3 only"))

simple(25, [P("Ammonia and propanoyl chloride react to form propanamide via the nucleophilic acyl substitution mechanism."), FIG,
            P("Which statement is correct about the above mechanism?")],
       ("Ammonia behaves as an electrophile.", "Propanoyl chloride behaves as a nucleophile.",
        "The curly arrows in step 1 have been shown incorrectly.", "The deprotonation in step 3 has been shown incorrectly."), STEM)

add(26, [P("*Abscisic acid* is a plant hormone involved in many plant developmental processes."), FIG,
         P("Which are the products formed when *abscisic acid* reacts with the following reducing agents?"),
         COLS(("LiAlH_{4} in dry ether", "H_{2}, Pt catalyst"),
              [(IMG(26, "opt%s1" % L), IMG(26, "opt%s2" % L)) for L in "ABCD"], raw=True)],
    ["[structures %s]" % L for L in "ABCD"],
    STEM + [("opt%s%d" % (L, i), "inline") for L in "ABCD" for i in (1, 2)])

simple(27, [P(DB), P("A voltaic cell is made up of a Pb^{2+}/Pb half-cell and an Fe^{3+}/Fe^{2+} half-cell. Which of the following statements are correct?"),
            STMTS("Adding excess solid potassium cyanide to the Fe^{3+}/Fe^{2+} half-cell affects the direction of electron flow.",
                  "Adding water to the Pb^{2+}/Pb half-cell increases the cell potential.",
                  "Increasing the size of the electrode decreases the cell potential.")],
       ("1, 2 and 3", "1 and 2 only", "1 and 3 only", "2 only"))

simple(28, [P("Aluminium alloys undergo a process known as anodisation to increase corrosion resistance and surface hardness."),
            P("A possible set-up for the process is shown below."), FIG,
            P("Which of the following statements about anodisation of aluminium is true?")],
       ("Anodisation is a spontaneous reaction.", "Hydrogen gas and oxygen gas are liberated.",
        "The aluminium object will decrease in mass.", "The reaction stops when the graphite electrode is replaced with gold."), STEM)

simple(29, [P(DB), P("Which statement is true about the properties of transition metals?")],
       ("Titanium has a higher density than copper.",
        "Chromium in [Cr(H_{2}O)_{6}]^{3+} has only one unpaired electron.",
        "Scandium is not a transition metal as its atom does not contain partially filled d subshells.",
        "Transition metal ion complexes are coloured due to the presence of ligands and splitting of d orbitals into different energy levels."))

simple(30, [P(DB),
            P("Peroxodisulfate, S_{2}O_{8}^{2−}, can oxidise tartrate ion, C_{4}H_{4}O_{6}^{2−}, to carbon dioxide and methanoate as shown in the following equation."),
            P("C_{4}H_{4}O_{6}^{2−} + 3S_{2}O_{8}^{2−} + 2H_{2}O → 2CO_{2} + 2HCO_{2}^{−} + 6H^{+} + 6SO_{4}^{2−}", "c"),
            P("The electrode potential for the tartrate ion is"),
            P("2CO_{2} + 2HCO_{2}^{−} + 6H^{+} + 6e^{−} ⇌ C_{4}H_{4}O_{6}^{2−} + 2H_{2}O    *E*⦵ = +0.56 V", "c"),
            P("The rate of reaction can be increased with the addition of a metal ion as a catalyst. Which metal ion is **not** a suitable catalyst for this reaction?")],
       ("V^{2+}", "Mn^{3+}", "Fe^{2+}", "Co^{3+}"))

# ---- gate
assert [q["question_number"] for q in Q] == list(range(1, 31))
assert len(PLAN) == 32, len(PLAN)
for q in Q:
    ps = [p for p in PLAN if p["question"] == q["question_number"]]
    want = sum(p["kind"] == "block" for p in ps) + any(p["kind"] == "option" for p in ps)
    assert q["content_html"].count(FIG) == want, q["question_number"]
    for p in ps:
        if p["kind"] == "inline":
            assert p["storage_path"] in q["content_html"]
    assert sorted(q["options"]) == list("ABCD")
    blob = q["content_html"] + q["content_text"] + "".join(q["options"].values())
    assert not re.search("[\t\u221a\u2012\u2013]|_\\{|\\^\\{|\\*\\*", blob), (q["question_number"], blob)
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
(out / "questions.json").write_text(json.dumps(Q, ensure_ascii=False, indent=1), encoding="utf-8")
(out / "asset_plan.json").write_text(json.dumps(PLAN, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(Q), "questions,", len(PLAN), "assets")
