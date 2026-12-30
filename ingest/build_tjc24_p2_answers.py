"""TJC 2024 H2 P2 (9729/02, 5 structured, 75 marks): typed worked solutions + 14 answer snips
(crop_tjc24_p2_answers.py).  Source: the school's answer copy (docx + Word PDF; blue = answers, red = marks and notes,
purple = explanations).  Run: python3 -I ingest/build_tjc24_p2_answers.py <outdir> <questions_dir>

FIXES to the school's answers (the four user-ruled on 2026-12-30, "proceed"):
  2(c)(i) anode "copper ions are preferentially oxidised" -> "bromide ions";
  4(a)(vi) drawing relabelled "SCN" -> "NCS" (done in the crop script);
  3(d)(iii) the acidified KMnO4 alternative dropped (Q would also give CO2);
  3(d)(iii) (second ruling, same day) the dilute HCl then Na / Na2CO3 / PCl5 route dropped too (aqueous acid present);
    only the Br2(aq) test remains;
  4(c)(iii) "v = 5.76 cm3" -> "v = 0.00576 dm3 = 5.76 cm3".
Standing typo fixes: "number of electrons decrease" -> "decreases"; "electron shell increases" -> "shells increases";
  the (R) glyph -> "(r)", "alpha" -> proportional sign; "2 lone pair" -> "pairs"; "but-1,3-diene" -> "buta-1,3-diene";
  "2 moles ... forms" -> "form"; "undergo" -> "undergoes"; "two half cells" -> "two cells"; "ppt" -> "precipitate";
  "conc." and "Amt" spelt out.
Small structures printed inside sentences (5(a)(iii), (a)(v), (c)) are typed as a name or formula.
Notes kept as span.note; [n] marks, tick tallies, point-by-point marking criteria and "ECF" remarks dropped.
"""
import json
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "TJC_H2_P2", 2024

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




def N(s):
    """the school's marking or explanatory note"""
    return '<p><span class="note">%s</span></p>' % fx(s)


STD = '<sup><span class="pl-sym">⦵</span></sup>'
ES = "<i>E</i>" + STD

M_ = MINUS
W = {}
W[1] = [
 PART("(a)(i)",
      A("As electrons are removed, " + b("number of electrons decreases") + " while " + b("nuclear charge remains the same") +
        ". Hence, there are " + b("stronger electrostatic forces of attraction between the nucleus and the remaining electrons") +
        " and more energy is required for subsequent removal of electrons.")),
 PART("(a)(ii)",
      A("There is a " + b("significant increase") + " in the values of the " + b("5th and 6th ionisation energies") +
        ". This means that the " + b("6th electron is removed") + " from an " + b("inner principal quantum / electron shell") +
        " which is " + b("closer to the nucleus") + ", and hence experiences stronger electrostatic forces of attraction."),
      A("This means that there are " + b("5 valence electrons") + " in element " + b("A") + ", which puts it in " + b("Group 15") +
        ", " + b("A") + " is " + b("arsenic") + ".")),
 PART("(a)(iii)",
      A("Element " + b("A") + " will have a " + b("higher") + " first ionisation energy as the electron to be removed from element " +
        b("A") + " is " + b("unpaired") + " (4s^2^ 4p^3^)."),
      A("While the electron removed from the element to its right in the periodic table is " + b("paired") +
        " (4s^2^ 4p^4^). Less energy is required to remove this electron due to " +
        b("inter-electronic repulsion between the paired electrons in the same orbital") + ".")),
 PART("(b)(i)", IMG(1, "bi"),
      A("Ba^2+^ cations are arranged in a " + u("giant metallic structure") + " held by " +
        u("strong electrostatic forces of attraction between the sea of delocalised electrons and the Ba^2+^ metal cations") + ".")),
 PART("(b)(ii)",
      A("Down the group,"),
      A("number of protons increases, nuclear charge increases."),
      A("Number of electron shells increases."),
      A("Valence electrons are further away from the nucleus."),
      A("Atomic radii increase.")),
 PART("(b)(iii)",
      A(u("Both atomic mass and atomic radius (r) of Ba atom are larger than Mg atom") +
        " due to higher number of protons, neutrons and electrons in Ba."),
      A("Atomic volume (V) ∝ r^3^"),
      A("Since density = mass/volume,"),
      A(u("The increase in mass is more significant / greater than the increase in volume") +
        ", hence the mass of Ba per unit volume is larger, therefore higher density.")),
 PART("(b)(iv)",
      A("Mg~3~N~2~ + 3H~2~O -> 3MgO + 2NH~3~"),
      P("Or"),
      A("Mg~3~N~2~ + 6H~2~O -> 3Mg(OH)~2~ + 2NH~3~"),
      A("<i>M</i>~r~ of Mg~3~N~2~ = 100.9, <i>M</i>~r~ of Mg(OH)~2~ = 58.3"),
      A("Amount of Mg(OH)~2~ = 3 × (2/100.9) = 0.0595 mol"),
      A("Mass of Mg(OH)~2~ = 0.0595 × 58.3 = 3.47 g"),
      N("(If the white solid is MgO, the answer is 2.40 g.)")),
 PART("(c)(i)", A("292 " + MINUS + " 122 = 170")),
 PART("(c)(ii)", A("9")),
]
W[2] = [
 PART("(a)(i)",
      A("The halogens have " + u("simple molecular structures") + ". Down the group, " + u("size of electron cloud") +
        " of X~2~ " + u("increases") + " and is more easily distorted."),
      A("The " + u("strength of the instantaneous dipole-induced dipole attractions increases") + "."),
      A("Hence requiring " + u("more energy") + " to overcome the intermolecular forces."),
      A("The boiling point increases and " + u("volatility decreases") + " down the group."),
      N("Note: Volatility depends on the boiling point and covalent bonds are not broken.")),
 PART("(a)(ii)",
      A("PCl~5~ undergoes " + u("hydrolysis") + " due to " + u("energetically accessible vacant 3d orbitals for dative bonding with water") + "."),
      A("It forms strongly acidic solution, " + u("pH = 1") + "."),
      A("PCl~5~(s) + 4H~2~O(l) -> H~3~PO~4~(aq) + 5HCl(aq)"),
      N("Note: Be familiar with the state symbols."),
      N("In limited water: PCl~5~(s) + H~2~O(l) -> POCl~3~(l) + 2HCl(g)"),
      N("POCl~3~(l) + 3H~2~O(l) -> H~3~PO~4~(aq) + 3HCl(aq)")),
 PART("(a)(iii)",
      N("Deduce the equation by inferring from SiCl~4~(l) + 2H~2~O(l) -> SiO~2~(s) + 4HCl(aq)."),
      A("2BCl~3~ + 3H~2~O -> B~2~O~3~ + 6HCl"),
      P("Or"),
      A("BCl~3~ + 3H~2~O -> B(OH)~3~ + 3HCl")),
 PART("(a)(iv)",
      A("The B atom in BCl~3~ is " + u("electron deficient") + " / has (energetically accessible) " + u("vacant 2p orbital") +
        " to accept the lone pair of electrons from oxygen of water to form a " + u("dative bond") + "."),
      N("Note: BCl~3~ is a covalent chloride, not ionic chloride. Explanation using charge density and polarising power is for ionic chloride and not applicable to BCl~3~.")),
 PART("(b)(i)",
      A("Fluorine is in " + u("Period 2") + " of the Periodic Table, hence " + u("unable to expand its octet structure") +
        " to form more than 1 covalent bond."),
      N("For example, in FO~2~^-^ there would be 10 electrons around the central atom, F, if the structure is"),
      IMG(2, "bi"),
      N("As F is very electronegative, it is less likely to form dative bonds in the structure of"),
      IMG(2, "bi2")),
 PART("(b)(ii)", IMG(2, "bii")),
 PART("(b)(iii)", A(u("AgBr") + " (redox product) and " + u("AgI") + " (excess KI)")),
 PART("(b)(iv)",
      A("Reaction: BrO~m~^-^ + I^-^ -> I~2~ + Br^-^ (not balanced)"),
      A("I~2~ + 2S~2~O~3~^2-^ -> 2I^-^ + S~4~O~6~^2-^"),
      A("<i>n</i>~thiosulfate~ = " + fr("14.90", "1000") + " × 0.500 = 7.45 × 10^-3^ mol"),
      A("<i>n</i>~iodine~ = ½ <i>n</i>~thiosulfate~ = 3.725 × 10^-3^ mol"),
      A(fr("<i>n</i>~iodine~", "<i>n</i>~bromate~") + " = " + fr("3.725 × 10^-3^", "1.25 × 10^-3^") + " = 3 (nearest whole number)"),
      A("i.e. 3 mol of I~2~ produced from 1 mol of BrO~m~^-^ reacting with 6 mol of I^-^"),
      A("I~2~ + 2e^-^ -> 2I^-^"),
      A("Therefore, BrO~m~^-^ gained " + u("6 mol of electrons") + " to form Br^-^."),
      A("Original oxidation state of Br in BrO~m~^-^ = " + MINUS + "1 + 6 = +5"),
      A("5 + <i>m</i>(" + MINUS + "2) = " + MINUS + "1"),
      A(u("<i>m</i> = 3"))),
 PART("(c)(i)",
      N("Cathode: consider reduction of the cation and water."),
      N("Since " + ES + "~Cu^2+^/Cu~ = +0.34 V is more positive than " + ES + "~H<sub>2</sub>O/H<sub>2</sub>~ = " + MINUS +
        "0.83 V, copper ions are preferentially reduced."),
      A("Cathode: Cu^2+^ + 2e^-^ -> Cu"),
      N("Anode: consider oxidation of the anion and water."),
      N("Since " + ES + "~Br<sub>2</sub>/Br<sup>" + MINUS + "</sup>~ = +1.07 V is less positive than " + ES +
        "~O<sub>2</sub>/H<sub>2</sub>O~ = +1.23 V, bromide ions are preferentially oxidised."),
      A("Anode: 2Br^-^ -> Br~2~ + 2e^-^")),
 PART("(c)(ii)",
      A("Since the two cells are connected in series, the current passed through Cell 2 is also 22.8 A."),
      A("Number of moles of electrons transferred = (<i>I</i> × <i>t</i>) / <i>F</i>"),
      A("= (22.8 × 10 × 60) / 96500"),
      A("= 0.142 mol"),
      A("From 2X^-^ -> X~2~ + 2e^-^,"),
      A("number of moles of the X~2~ gas produced in Cell 2 = ½ × 0.142 = 0.0710 mol"),
      A("<i>M</i>~r~ of the gas, X~2~ = 5.04 / 0.0710 = 71.0"),
      A("Hence, X is Cl.")),
]
W[3] = [
 PART("(a)(i)",
      A("Number of moles of but-1-ene = " + fr("0.422", "4 × 12 + 8") + " = 7.54 × 10^-3^ mol"),
      A("7.54 × 10^-3^ × 2717 × 10^3^ = 500 × 4.18 × (<i>T</i>~max~ " + MINUS + " 30)"),
      A("<i>T</i>~max~ = 39.8 °C")),
 PART("(a)(ii)", A("Heat loss to surroundings / incomplete combustion of but-1-ene")),
 PART("(b)(i)",
      A("Bonds broken: 3 C−C, 2 C=C, 6 C−H, 2 H−H"),
      A("Bonds formed: 5 C−C, 10 C−H"),
      A("@<i>H</i>~hydrogenation~ (gaseous cyclopentadiene)"),
      A("= [3(+350) + 2(+610) + 6(+410) + 2(+436)] + [5(−350) + 10(−410)]"),
      A("= −248 kJ mol^-1^")),
 PART("(b)(ii)", IMG(3, "bii")),
 PART("(b)(iii)", IMG(3, "biii"),
      A("By Hess’ law,"),
      A("−248 + @<i>H</i>~c~ = −2800 + 2(−286)"),
      A("@<i>H</i>~c~ = −3120 kJ mol^-1^")),
 PART("(c)", A("Energy = 2 × 127 " + MINUS + " (239)"), A("= 15 kJ mol^-1^")),
 PART("(d)(i)",
      A("Step 1: Br~2~(aq)"),
      A("Step 3: CH~3~CO~2~H, concentrated sulfuric acid, heat")),
 PART("(d)(ii)", A("Compound <b>P</b>:"), IMG(3, "dii")),
 PART("(d)(iii)",
      A("Add Br~2~(aq) to both compounds. Both compounds decolourise orange bromine water. Compound <b>Q</b> forms a white precipitate while buta-1,3-diene does not form white precipitate."),
      N("Note: Br~2~(l) should not be used as it is corrosive.")),
]
W[4] = [
 PART("(a)(i)", A("Transition element is a d-block element forming " + u("one or more stable ions with partially filled d subshell") + ".")),
 PART("(a)(ii)", A("1s^2^2s^2^2p^6^3s^2^3p^6^3d^5^")),
 PART("(a)(iii)",
      A("NH~3~ acts as a base."),
      A("NH~3~(aq) + H~2~O(l) <-> NH~4~^+^(aq) + OH^-^(aq)"),
      A("[Fe(H~2~O)~6~]^2+^(aq) + 2OH^-^(aq) <-> Fe(OH)~2~(H~2~O)~4~(s) + 2H~2~O(l)"),
      P("Or"),
      A("Fe^2+^(aq) + 2OH^-^(aq) <-> Fe(OH)~2~(s)")),
 PART("(a)(iv)", A("<b>C</b>: Fe(OH)~3~(H~2~O)~3~ or Fe(OH)~3~"), A("<b>D</b>: CO~2~")),
 PART("(a)(v)", IMG(4, "av")),
 PART("(a)(vi)", IMG(4, "avi")),
 PART("(b)(i)", A("Yellow")),
 PART("(b)(ii)",
      A("One ligand " + u("donates 2 lone pairs of electrons") + " to central metal ion (or atom)"),
      P("Or"),
      A("one ligand " + u("forms 2 dative bonds") + " with central metal ion (or atom).")),
 PART("(b)(iii)",
      A("Number of moles of Fe^3+^ in 250 cm^3^ solution = 250/1000 × 0.025 = 0.00625 mol"),
      A("<i>M</i>~r~ of Fe(NO~3~)~3~.9H~2~O = 55.8 + 3(14.0) + 9(16.0) + 9(18.0) = 403.8"),
      A("Mass of Fe(NO~3~)~3~.9H~2~O = 0.00625 × 403.8 = 2.52 g")),
 PART("(b)(iv)",
      A("Number of moles of salicylate = (5/1000) × 0.050 = 2.50 × 10^-4^ mol"),
      A("Number of moles of Fe^3+^ = (5/1000) × 0.025 = 1.25 × 10^-4^ mol"),
      A("Hence, 2 moles of salicylate form a complex with 1 mole of Fe^3+^.")),
 PART("(b)(v)", A("[Fe(H~2~O)~2~(C~6~H~4~(OH)CO~2~)~2~]^+^")),
 PART("(c)(i)",
      N("Analysis: “much lower” implies that there is another stabilisation effect other than electron withdrawing effect."),
      A("Salicylic acid is a stronger acid / dissociates to a greater extent."),
      A("Anion of salicylic acid is stabilised by internal / intramolecular hydrogen bonding."),
      IMG(4, "ci")),
 PART("(c)(ii)", A("C~6~H~4~(OH)CO~2~H + OH^-^ -> C~6~H~4~(OH)CO~2~^-^ + H~2~O")),
 PART("(c)(iii)",
      A("Let <i>v</i> dm^3^ be the volume of NaOH added."),
      TBL([["", "NaOH", "RCO~2~H", "->", "RCO~2~Na"],
           ["Initial / mol", "0.2<i>v</i>", "0.0015", "", "0"],
           ["Change / mol", MINUS + " 0.2<i>v</i>", MINUS + " 0.2<i>v</i>", "", "+ 0.2<i>v</i>"],
           ["Final / mol", "0", "0.0015 " + MINUS + " 0.2<i>v</i>", "", "0.2<i>v</i>"]]),
      A("pH = p<i>K</i>~a~ + lg " + fr("[salt]", "[acid]")),
      A("3.5 = 2.98 + lg " + fr("0.2<i>v</i>", "0.0015 − 0.2<i>v</i>")),
      A("<i>v</i> = 0.00576 dm^3^ = 5.76 cm^3^")),
]
W[5] = [
 PART("(a)(i)", A("Anhydrous " + u("CH~3~COCl"))),
 PART("(a)(ii)",
      A(u("Electron pair acceptor") + " / " + u("electron deficient species") + " which can " + u("accept a pair of electrons") +
        " from electron rich species.")),
 PART("(a)(iii)",
      N("Analysis: step 2 is electrophilic substitution using the acyl chloride and anhydrous AlCl~3~."),
      A(u("Invalid") + " as " + u("the acyl chloride reacts readily / undergoes condensation very readily with phenylamine") + " to form"),
      IMG(5, "aiii"),
      A("reducing the amount of electrophile generated for electrophilic substitution.")),
 PART("(a)(iv)",
      A("Before step 4, oxidation state of N is " + MINUS + "3."),
      A("After step 4, oxidation state of N is 0.")),
 PART("(a)(v)",
      A("KOC(CH~3~)~3~ acts as a " + u("base") + " / " + u("removes H^+^ from phenol") + " / " + u("deprotonates phenol") + " to " +
        u("generate") + " phenoxide which is a " + u("stronger nucleophile") + " / " + u("more reactive") + ".")),
 PART("(b)(i)", IMG(5, "bi")),
 PART("(b)(ii)",
      A("The " + u("carbonyl carbon") + " is " + u("electron deficient") + " as it is bonded to an electronegative oxygen atom. Hence the " +
        u("carbonyl carbon reacts readily with nucleophilic reagents") + " (such as sodium borohydride)."),
      A("The " + u("π bond of C=C") + " of the alkene is " + u("electron-rich") + ", hence it " + u("cannot react") + " with nucleophilic reagents.")),
 PART("(c)",
      A("<b>Q</b> is"), IMG(5, "c"),
      A("The N atom in 1 molecule of BrCH~2~CH~2~N(CH~3~)~2~ acts as a nucleophile which undergoes nucleophilic substitution / reacts with the Br of another molecule."),
      N("For info:"),
      IMG(5, "c2")),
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
assert len(assets) == 14, len(assets)
(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(assets, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "worked solutions,", sum(h.count('class="lab"') for h in out.values()), "parts,", len(assets), "answer assets")
for a in assets:
    print("  Q%d %-10s offset %d  %s" % (a["question"], a["slot"], a["offset"], a["path"]))
