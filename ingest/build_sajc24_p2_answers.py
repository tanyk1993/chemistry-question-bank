"""SAJC 2024 H2 P2 (9729/02, 5 structured, 75 marks): typed worked solutions + 7 answer snips
(crop_sajc24_p2_answers.py).  Source: the school's answer copy of the paper (PDF + docx; blue = answers,
underlines = keywords).  Run: python3 -I ingest/build_sajc24_p2_answers.py <outdir> <questions_dir>

FIXES to the school's answers (listed to the user; veto-able):
  2(b)(iii) "(0.00323604 / 1000)" -> "(0.0323604 / 1000)" (slip; their mass line and 32.4 ppm agree with 0.0323604);
  "safe limits of 10ppm" -> "safe limit of 10 ppm"; 5(b)(i) "abundance ... are" -> "abundances ... are ... those of";
  3(a)(v) "than -Br" -> "than Br"; "ppt" -> "precipitate"; marking-scheme point notes dropped; "e" -> e- in half-equations.
Kept as printed (flagged): 3(a)(iv) transition state without partial charges on N/Br; 5(a)(iii) 11.46;
  5(b)(iii) same dot for the added electrons; 5(c)(iv) metallic bond; 5(d)(ii) Kp 577.14 (rounded pressures).
"""
import json
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "SAJC_H2_P2", 2024

MINUS, DELTA = "−", "∆"


def fx(s):
    s = s.replace(" < ", " &lt; ")
    s = re.sub(r"~([^~]*)~", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([^^]*)\^", lambda m: "<sup>%s</sup>" % m.group(1).replace("-", MINUS), s)
    s = s.replace("<->", "⇌").replace("->", "→").replace("@", DELTA)
    s = re.sub(r"Cl(?![a-z])", 'C<i class="el">l</i>', s)
    return s


def fr(n, d):
    return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (fx(n), fx(d))


def u(x):
    return "<u>%s</u>" % x


def b(x):
    return "<b>%s</b>" % x


def A(s):
    """a school answer line (span.ans)"""
    return '<p><span class="ans">%s</span></p>' % fx(s)


def P(s):
    """plain line (the school's 'Or')"""
    return "<p>%s</p>" % fx(s)


def TBL(rows):
    return '<table class="cmp">%s</table>' % "".join(
        "<tr>%s</tr>" % "".join("<td>%s</td>" % fx(c) for c in r) for r in rows)


ASSETS = []     # (question, slot) in per-question DOM order


def _path(qn, slot):
    return "%s_Q%d_ans-%s_%d.png" % (PFX, qn, slot, YEAR)


def IMG(qn, slot):
    ASSETS.append((qn, slot))
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % _path(qn, slot)


def _tidy(h):
    h = re.sub(r"<p>\s*</p>", "", h)
    return "\n".join(l for l in h.split("\n") if l.strip())


def PART(label, *blocks):
    return ('<div class="part"><span class="lab">%s</span><div class="body">%s</div></div>'
            % (label, _tidy("\n".join(blocks))))


STD = '<sup><span class="pl-sym">⦵</span></sup>'
H1 = "@<i>H</i>" + STD
S1 = "@<i>S</i>" + STD
G1 = "@<i>G</i>" + STD
ES = "<i>E</i>" + STD
SO3 = "SO~3~^2-^"

W = {}
W[1] = [
 PART("(a)(i)",
      A(H1 + "~1~ = [2(-296.8) + 2(-285.8)] - 2(-20.2)".replace("-", MINUS)),
      A("= " + u(MINUS + "1120") + " kJ mol^-1^ (to 3 s.f.)")),
 PART("(a)(ii)",
      A(G1 + "~2~ = " + H1 + "~2~ " + MINUS + " <i>T</i>" + S1 + "~2~"),
      A(S1 + "~2~ = (" + MINUS + "89.6 + 108) / (" + MINUS + "298)"),
      A("= " + MINUS + "0.0617 kJ mol^-1^ K^-1^"),
      A("= " + u(MINUS + " 61.7 J mol^-1^ K^-1^")),
      A(u(S1 + " &lt; 0") + ". The system becomes less disordered as the " + u("number of gaseous particles decreases") + " from 3 to 0.")),
 PART("(b)",
      A(u("Energy released") + " from the " + u("permanent dipole-permanent dipole interactions between H~2~S and methanol molecules") +
        " is " + u("sufficient to overcome") + " the " + u("hydrogen bonds between methanol molecules") + " and the " +
        u("permanent dipole-permanent dipole interactions between H~2~S molecules") + ". Hence, H~2~S is soluble in methanol.")),
 PART("(c)",
      A(u("Bent")), A(u("105°")),
      A("Around each S, there are " + u("2 bond pairs") + " and " + u("2 lone pairs of electrons") + "."),
      A("The " + u("electron pairs are arranged as far apart as possible to minimise") + " electrostatic " + u("repulsion") +
        " and " + u("maximise stability") + ".")),
]
W[2] = [
 PART("(a)",
      A("MgO is a " + u("basic oxide") + " and it " + u("reacts vigorously with acids") + " to form salt and water but has no reaction with bases."),
      A("MgO + 2HCl -> MgCl~2~ + H~2~O"),
      A("Al~2~O~3~ is an " + u("amphoteric oxide") + " and reacts with both acids and alkalis to form salt and water."),
      A("Al~2~O~3~ + 6HCl -> 2AlCl~3~ + 3H~2~O"),
      A("Al~2~O~3~ + 2NaOH + 3H~2~O -> 2NaAl(OH)~4~"),
      A("SO~2~ is an " + u("acidic oxide") + " and " + u("reacts readily with alkalis") + " to form salt and water, but has no reaction with acids."),
      A("SO~2~ + 2NaOH -> Na~2~SO~3~ + H~2~O")),
 PART("(b)(i)", A(u(SO3 + " + H~2~O + I~2~ -> SO~4~^2-^ + 2H^+^ + 2I^-^"))),
 PART("(b)(ii)",
      A("Amount of KIO~3~ = " + fr("0.01", "39.1 + 126.9 + (16 × 3)") + " = 4.6728 × 10^-5^ mol"),
      A("Amount of I~2~ in 250 cm^3^ = 4.6728 × 10^-5^ × 3 = " + u("1.4018 × 10^-4^ mol")),
      A("[I~2~] = 1.4018 × 10^-4^ / 0.25 = 5.6074 × 10^-4^ mol dm^-3^"),
      A("Amount of I~2~ formed = amount of " + SO3 + " reacted"),
      A("= 5.6074 × 10^-4^ × 0.018 = " + u("1.0093 × 10^-5^ mol")),
      A("[" + SO3 + "] = " + fr("1.0093 × 10^-5^", "25.0 / 1000") + " = " + u("4.04 × 10^-4^ mol dm^-3^") + " (3 s.f.)")),
 PART("(b)(iii)",
      A("Number of moles of " + SO3 + " in 1 dm^3^ of food sample = 0.000404 mol"),
      A("Mass of " + SO3 + " in food sample = 0.000404 × (32.1 + 3 × 16) = 0.0323604 g"),
      A("Concentration of " + SO3 + " in ppm by mass = (0.0323604 / 1000) × 10^6^"),
      A("= " + u("32.4 ppm") + " (to 3 s.f.)"),
      A("The concentration of " + SO3 + " has exceeded the safe limit of 10 ppm. Hence, the food sample is " + u("unsafe for consumption") + ".")),
 PART("(c)(i)",
      A("A buffer solution is a solution whose " + u("pH remains almost unchanged / resists changes in pH") + " when a " +
        u("small amount of H^+^ or OH^-^ is added") + " to it.")),
 PART("(c)(ii)", A("HSO~3~^-^(aq) + OH^-^(aq) -> " + SO3 + "(aq) + H~2~O(l)")),
 PART("(c)(iii)",
      A("Amount of OH^-^ added = 2 × 0.100 × 0.005 = 0.001 mol"),
      A("Total volume = 80.0 cm^3^"),
      TBL([["species", "HSO~3~^-^(aq)", "OH^-^", SO3 + "(aq)"],
           ["Initial amount / mol", "0.1 × 0.5 × 75/200 = 0.01875", "0.001", "0.1 × 0.106 × 75/200 = 0.003975"],
           ["Change in amount / mol", MINUS + "0.001", MINUS + "0.001", "+0.001"],
           ["Final amount / mol", "0.01775", "0", "0.004975"],
           ["Final concentration / mol dm^-3^", "0.22187", "0", "0.062187"]]),
      A("pH = " + MINUS + "lg(6.73 × 10^-8^) + lg " + fr("0.062187", "0.22187") + " = " + u("6.62") + " (to 3 s.f.)")),
]
W[3] = [
 PART("(a)(i)", A(u("Nucleophilic substitution"))),
 PART("(a)(ii)",
      A("Compare experiments 1 and 2,"),
      A("When [C(CH~3~)~3~NH~2~] × 2 and [RCH~2~Br] stays constant, rate × 2"),
      A("Order with respect to [C(CH~3~)~3~NH~2~] = " + u("1")),
      A("Compare experiments 2 and 3,"),
      A("When [RCH~2~Br] × 1.5 and [C(CH~3~)~3~NH~2~] stays constant, rate × 1.5"),
      A("Order with respect to [RCH~2~Br] = " + u("1"))),
 PART("(a)(iii)",
      A(u("Rate = <i>k</i>[RCH~2~Br][C(CH~3~)~3~NH~2~]")),
      A("Units for <i>k</i>: " + u("mol^-1^ dm^3^ s^-1^"))),
 PART("(a)(iv)", A("Nucleophilic substitution, S~N~2"), IMG(3, "aiv")),
 PART("(a)(v)",
      A("Bond energy (C-Cl) = +340 kJ mol^-1^"),
      A("Bond energy (C-Br) = +280 kJ mol^-1^"),
      A("Cl is " + u("smaller / has smaller atomic radius") + " than Br / " + u("valence orbital of Cl is less diffused") +
        " and will have " + u("better extent of effective orbital overlap / overlap more effectively with valence orbital of C") +
        ", resulting in " + u("C-Cl to be stronger") + " and needing more energy to break. Thus, step 3 will be " + u("slower") + ".")),
 PART("(b)",
      A("Warm / heat both compounds with NaOH(aq) and then add I~2~(aq)."),
      A("For aspirin, no yellow precipitate is formed."),
      A("For compound <b>A</b>, yellow precipitate is formed."),
      P("Or"),
      A("Heat both compounds with H~2~SO~4~(aq), (followed by cooling and neutralisation before adding) neutral FeCl~3~(aq)."),
      A("Aspirin will give a violet colouration / solution."),
      A("Compound <b>A</b> will not give a violet colouration."),
      P("Or"),
      A("Heat both compounds with H~2~SO~4~(aq), followed by cooling before adding Br~2~(aq)."),
      A("Aspirin will decolourise orange Br~2~ and form white precipitate."),
      A("Orange Br~2~ will remain for compound <b>A</b>.")),
]
W[4] = [
 PART("(a)", A("<b>V</b> is " + u("neutral") + ". It does not contain carboxylic acid or phenol group / may contain either ester or alcohol.")),
 PART("(b)",
      A("Type of reaction: acidic " + u("hydrolysis")),
      A("Functional group in <b>V</b>: " + u("ester"))),
 PART("(c)",
      A("Given the empirical formula of <b>V</b> is C~8~H~15~O~2~, the total number of C must be a multiple of 8."),
      A("Hence, <b>W</b> : <b>X</b> must be 2 : 1, resulting in total number of C to be (2 × 6) + 4 = 16 (multiple of 8)."),
      A("Molecular formula of <b>V</b> = C~16~H~30~O~4~")),
 PART("(d)",
      A("<b>W</b> contains a " + u("chiral carbon") + " and does not have an internal plane of symmetry."),
      A("It undergoes " + u("oxidation") + " to form <b>Y</b>, which has a chiral carbon too."),
      A("<b>W</b> contains " + u("2° alcohol") + " and <b>Y</b> contains " + u("ketone") + ".")),
 PART("(e)", A("<b>Y</b>:"), IMG(4, "e"), A("Yellow precipitate: CHI~3~")),
 PART("(f)",
      A("Type of reaction: " + u("Elimination")),
      A("<b>W</b>:"), IMG(4, "f1"), A("<b>Z</b>:"), IMG(4, "f2")),
 PART("(g)",
      A("<b>X</b>: " + u("HOOCCH~2~CH~2~COOH")),
      A("NCCH~2~CH~2~CN + 4H~2~O + 2H^+^ -> HOOCCH~2~CH~2~COOH + 2NH~4~^+^")),
 PART("(h)", IMG(4, "h")),
]
W[5] = [
 PART("(a)(i)", A(u("C~16~H~34~ + 49/2O~2~ -> 16CO~2~ + 17H~2~O"))),
 PART("(a)(ii)",
      A("<b>Diesel bus</b>"),
      A("19 dm^3^ of diesel per 100 km = 0.19 dm^3^ of diesel per km"),
      A("Mass of diesel = 850 × 0.19 = 162 g"),
      A("<b>Electric bus</b>"),
      A("130 kWh per 100 km = 1.30 kWh per km"),
      A("1.30 kWh = 1.3 × 3600 = 4680 kJ/km"),
      A("4680 / 56 = 83.6 g")),
 PART("(a)(iii)",
      A("<b>Diesel bus</b>"),
      A("Amount of CO~2~ = 162 / 226 × 16 = 11.46"),
      A("<b>Electric bus</b>"),
      A("Amount of CO~2~ = 83.6 / 16 × 1 = 5.225"),
      A("5.23 / 11.5 × 100% = 45.5%, claim is " + u("true") + ".")),
 PART("(a)(iv)",
      A("Electric bus requires " + u("less energy / mass of fuel per km") + " as compared to diesel bus."),
      P("Or"),
      A("CH~4~ " + u("releases more energy per g") + " as compared to diesel."),
      P("Or"),
      A("Diesel bus may " + u("produce other harmful gases especially in incomplete combustion e.g. CO") +
        ", unburnt hydrocarbons, SO~2~ as compared to electric bus.")),
 PART("(b)(i)",
      A("The " + u("abundances of Fe and P in the earth’s crust are much higher than those of Ni and Co") +
        ", making the elements easier / cheaper to obtain.")),
 PART("(b)(ii)", A("1s^2^ " + u("2s^2^ 2p^6^ 3s^2^ 3p^6^ 3d^6^"))),
 PART("(b)(iii)", IMG(5, "biii")),
 PART("(c)(i)",
      A("Anode: negatively charged"), A("Fe^2+^ -> Fe^3+^ + e^-^"),
      A("Cathode: positively charged"), A("Li^+^ + e^-^ + 6C -> LiC~6~")),
 PART("(c)(ii)",
      A(ES + "~cell~ = " + ES + "(cathode) " + MINUS + " " + ES + "(anode)"),
      A("+3.20 = " + ES + "(cathode) " + MINUS + " (+0.77)"),
      A(ES + "(cathode) = " + u("+3.97") + " V")),
 PART("(c)(iii)",
      A("When battery is completely discharged, all Fe^2+^ is converted to Fe^3+^."),
      A("Fe^2+^ -> Fe^3+^ + e^-^"),
      A("Amount of Fe^3+^ to convert back to Fe^2+^ = 364 / 55.8 × 0.80 = 5.218 mol"),
      A("Amount of electrons = " + u("5.218 mol")),
      A("Charge required = 5.218<i>F</i>"),
      A("<i>Q</i> = <i>It</i>"),
      A("(5.218)(96500) = (125)(<i>t</i>)"),
      A("<i>t</i> = 4028 s = " + u("1.12 h"))),
 PART("(c)(iv)",
      A("There is " + u("metallic bond between Li^+^ and the delocalised electrons") + " from the carbon atoms.")),
 PART("(c)(v)",
      A(u("Na^+^ 0.095 nm, Li^+^ 0.060 nm")),
      A("Na^+^ has a " + u("larger ionic radius") + " than Li^+^ and is " + u("not able to fit in between the layers of carbon atoms") + ".")),
 PART("(d)(i)",
      A("<i>K</i>~p~ = " + fr("(<i>P</i><sub>CO</sub>)(<i>P</i><sub>H<sub>2</sub></sub>)^3^", "(<i>P</i><sub>CH<sub>4</sub></sub>)(<i>P</i><sub>H<sub>2</sub>O</sub>)") + " bar^2^")),
 PART("(d)(ii)",
      TBL([["", "CH~4~(g) +", "H~2~O(g) ⇌", "CO(g) +", "3H~2~(g)"],
           ["Initial amount / mol", "1.00", "1.00", "0", "0"],
           ["Change / mol", MINUS + "<i>x</i>", MINUS + "<i>x</i>", "+<i>x</i>", "+3<i>x</i>"],
           ["Equilibrium amount / mol", "0.20", "0.20", "0.80", "2.40"]]),
      A("From the graph, amount of H~2~ at equilibrium = 2.40 mol"),
      A("<i>x</i> = 0.80 mol"),
      A("Total amount of gas = 0.2 + 0.2 + 0.8 + 2.4 = 3.6 mol"),
      A("Partial pressure of CH~4~ and H~2~O = 0.2/3.6 × 5.20 = " + u("0.2888 bar")),
      A("Partial pressure of CO = 0.8/3.6 × 5.20 = " + u("1.1555 bar")),
      A("Partial pressure of H~2~ = 2.4/3.6 × 5.20 = " + u("3.4666 bar")),
      A("<i>K</i>~p~ = (1.1555)(3.4666)^3^ / (0.2888)^2^ = " + u("577.14") + " bar^2^")),
 PART("(d)(iii)",
      A("Position of equilibrium is reached faster and hence, a steeper gradient to represent faster rate."),
      A("More H~2~ is obtained at equilibrium."),
      IMG(5, "diii")),
]

# ---------------------------------------------------------------- assemble, check
out = {}
for qn in sorted(W):
    h = '<div class="worked-solution">' + "\n".join(W[qn]) + "</div>"
    text = re.sub(r"<[^>]+>", "", h)
    assert not re.search(r"\[\d+\]", text), (qn, re.findall(r".{20}\[\d.{10}", text))
    bad = re.findall(r".{0,15}[~^@∏√Օ].{0,15}", text)
    assert not bad, ("unconverted notation", qn, bad[:3])
    assert "\t" not in h and "  " not in h and "\x00" not in h, ("tab/double space", qn)
    assert not re.search(r"\b(rxn|eqm|conc|ppt|temp|amt|mins|POE|LE)\b|L\.E\.", text), ("short form", qn)
    assert not re.search(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻₀-₉]", h), ("unicode super/subscript", qn)
    assert not re.search(r"<(?![/a-z])", h), ("bare <", qn)
    assert not re.search(r"<u></u>|\bl2\b|#", h), ("slip", qn)
    out[str(qn)] = h

qs = {r["question_number"]: r for r in json.loads((QDIR / "questions.json").read_text())}
for qn in sorted(W):
    want = []
    for blk in qs[qn]["content_html"].split('<div class="qpart">')[1:]:
        m = re.match(r'<span class="pl">([^<]*)</span>', blk)
        body = blk[:blk.index('</div>\n') if '</div>\n' in blk else len(blk)]
        if 'class="mk"' in body:
            want.append(m.group(1))
    have = re.findall(r'<span class="lab">([^<]*)</span>', out[str(qn)])
    assert want == have, (qn, want, have)

assets, seen = [], {}
for qn, slot in ASSETS:
    seen[qn] = seen.get(qn, 0) + 1
    assets.append({"question": qn, "slot": "ans-" + slot, "path": _path(qn, slot), "offset": seen[qn]})
for a in assets:
    assert out[str(a["question"])].count(a["path"]) == 1, a
assert len(assets) == 7, len(assets)
(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(assets, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "worked solutions,", sum(h.count('class="lab"') for h in out.values()), "parts,", len(assets), "answer assets")
for a in assets:
    print("  Q%d %-10s offset %d  %s" % (a["question"], a["slot"], a["offset"], a["path"]))
