"""TMJC 2024 H2 P2 (9729/02, 5 structured, 75 marks): typed worked solutions + 14 answer snips
(crop_tmjc24_p2_answers.py).  Source: the school's answer copy (docx + Word PDF; blue = answers, red = marks,
green = notes).  Run: python3 -I ingest/build_tmjc24_p2_answers.py <outdir> <questions_dir>
The 2(b)(iii) conclusion is cut off the bottom of the school's PDF page and was typed from the docx.

FIXES to the school's answers (user-ruled 2027-01-01):
  1(a)(iii) "6th electron" removed from the inner shell -> "7th electron" (both places);
  1(c)(ii) "Electron pairs in d orbitals" -> "Electrons in d orbitals";
  5(c)(i) "two electron-donating alkyl groups" -> "two electron-donating groups".
KEPT (user): 4(d)(iii) intermolecular-attraction reason (the point assessed is the ideal gas assumption).
Standing typo fixes: "due to the fact the" -> "fact that the"; "(1)" -> "equation 2.1"; "less reactants" -> "fewer";
  "which in turns ... decreasing" -> "in turn ... decreases"; "Ksp(Ca(OH)2" bracket closed; "alkyl groups increases"
  -> "increase"; "equal amount" -> "equal amounts"; "R groups makes" -> "make"; "nucleophile attack" ->
  "nucleophilic attack"; "conc" -> "concentrated"; "The amount of heat produced was more exothermic" ->
  "The reaction was more exothermic"; "e" -> electron charge shown.
[n] marks and point-by-point marking criteria dropped; green remarks kept as span.note.
"""
import json
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "TMJC_H2_P2", 2024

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


def LI(items):
    return "<ul>%s</ul>" % "".join('<li><span class="ans">%s</span></li>' % fx(s) for s in items)


def ROOT3(inner):
    return '<sup>3</sup><span class="sqrt"><span class="rad">%s</span></span>' % inner


W = {}
W[1] = [
 PART("(a)(i)", A("A^2+^(g) -> A^3+^(g) + e^-^")),
 PART("(a)(ii)",
      A("There is a general increase in successive ionisation energy. This is due to " + u("increasing amount of energy") +
        " required to remove successive electrons from an " + u("increasingly positive ion") + " due to an " +
        u("increasing strength of electrostatic forces of attraction") + " between the " + u("nucleus and valence electrons") + ".")),
 PART("(a)(iii)",
      A("The biggest increase between the 6th and 7th ionisation energy is due to the fact that the " + u("7th electron") + " is " +
        u("removed from the inner quantum shell") + " which is " + u("closer to the nucleus") + ". Hence, there is " +
        u("stronger electrostatic force of attraction") + " between " + u("the 7th electron and nucleus") + " and " +
        u("a lot more energy") + " is required to remove it."),
      A(u("Element <b>A</b> belongs to Group 16 and is selenium") + ".")),
 PART("(b)", A("A transition element is a " + u("<i>d</i>-block element that forms at least one stable ion with partially-filled <i>d</i> subshell") + ".")),
 PART("(c)(i)",
      A("Cr: 1s^2^ " + u("2s^2^ 2p^6^ 3s^2^ 3p^6^ 3d^5^ 4s^1^")),
      A("Cr^3+^: 1s^2^ " + u("2s^2^ 2p^6^ 3s^2^ 3p^6^ 3d^3^"))),
 PART("(c)(ii)",
      A(u("Electrons in <i>d</i> orbitals that are near / pointing towards lone pairs of the ligands are repelled to higher energy level") + ".")),
 PART("(c)(iii)",
      IMG(1, "ciii"),
      A("Name of lower energy <i>d</i> orbital: d~xy~ (d~xz~ or d~yz~ are also acceptable)"),
      N("Lobes in between the axes."),
      A("Name of upper energy <i>d</i> orbital: d~z^2^~ or d~x^2^−y^2^~"),
      N("Lobes along the axes.")),
 PART("(c)(iv)",
      A("When an " + u("electron in lower energy <i>d</i>-orbital moves to upper energy level, it absorbs light energy / energy from visible spectrum / a photon") + "."),
      A("Since " + u("energy absorbed corresponds mainly to the") + " green " +
        u("region of the visible spectrum, the complex appears red (the complementary colour of the colour absorbed)") + ".")),
 PART("(d)", IMG(1, "d")),
]
W[2] = [
 PART("(a)(i)",
      A("<i>Dynamic equilibrium</i> is a state in a reversible reaction where the " + u("rate of forward reaction") + " is " + u("equal") +
        " to the " + u("rate of reverse reaction") + ", with the " + u("substances still reacting together") + " although the " +
        u("concentrations of reactants and products remain constant / unchanged") + ".")),
 PART("(a)(ii)",
      A("<i>K</i>~p~ = " + fr("<i>P</i><sub>O<sub>2</sub></sub>", "(<i>P</i><sub>Cl<sub>2</sub></sub>)^2^")),
      A("Let the initial amount of Cl~2~(g) be <i>x</i> mol."),
      TBL([["", "2MgO(s)", "+ 2Cl~2~(g)", "⇌ 2MgCl~2~(s)", "+ O~2~(g)"],
           ["Initial amount / mol", "", "<i>x</i>", "", "0"],
           ["Change in amount / mol", "", MINUS + " 0.70<i>x</i>", "", "+ 0.35<i>x</i>"],
           ["Equilibrium amount / mol", "", "0.30<i>x</i>", "", "0.35<i>x</i>"],
           ["Mole fraction", "", "0.30 / 0.65", "", "0.35 / 0.65"],
           ["Partial pressure / Pa", "", "4.615 × 10^4^", "", "5.385 × 10^4^"]]),
      A("<i>K</i>~p~ = " + fr("(0.35 / 0.65) × 1.00 × 10^5^", "[(0.30 / 0.65) × 1.00 × 10^5^]^2^") + " = " + u("2.53 × 10^-5^ Pa^-1^"))),
 PART("(a)(iii)",
      A("<b>Composition of reactants and products:</b>"),
      A(u("As pressure of system increases") + " (due to decreasing volume), " +
        u("equilibrium position of equation 2.1 shifts right to decrease number of moles of gas to decrease pressure") + ". " +
        u("The new equilibrium mixture contains more products and fewer reactants") + "."),
      A("<b>Equilibrium constant, <i>K</i>~p~:</b>"),
      A("Volume changes (i.e. pressure change) has " + u("no effect on <i>K</i>~p~") + ". <i>K</i>~p~ is " + u("only temperature dependent") + ".")),
 PART("(b)(i)",
      A(u("On heating HCO~3~^-^, CO~3~^2-^(aq) is formed as shown in equation 2.2. With an increase in [CO~3~^2-^], the equilibrium position of equation 2.3 will shift right, which in turn decreases [M^2+^] and hence decreases the hardness of water") + ".")),
 PART("(b)(ii)",
      A(u("Ca^2+^") + " ions are likely to be precipitated out first as CaCO~3~ due to its " + u("lower <i>K</i>~sp~ value / solubility") +
        " (<i>K</i>~sp~(CaCO~3~) < <i>K</i>~sp~(MgCO~3~)).")),
 PART("(b)(iii)",
      A("pOH = 14.0 " + MINUS + " 10.0 = 4.0"),
      A("[OH^-^] = 10^-4.0^ = 1.0 × 10^-4^ mol dm^-3^"),
      A("Ionic product of M(OH)~2~ = [M^2+^][OH^-^]^2^ = (8.00 × 10^-3^)(1.0 × 10^-4^)^2^ = " + u("8.00 × 10^-11^") + ", where M = Ca or Mg"),
      A("Ionic product of Ca(OH)~2~ < <i>K</i>~sp~(Ca(OH)~2~) while ionic product of Mg(OH)~2~ > <i>K</i>~sp~(Mg(OH)~2~), hence only Mg^2+^ is precipitated out as Mg(OH)~2~.")),
 PART("(c)(i)",
      A("Let <i>s</i> be the solubility of Ca~3~(PO~4~)~2~."),
      A("Ca~3~(PO~4~)~2~(s) ⇌ 3Ca^2+^(aq) + 2PO~4~^3-^(aq)"),
      A("[Ca^2+^] = 3<i>s</i> and [PO~4~^3-^] = 2<i>s</i>"),
      A("<i>K</i>~sp~ = " + u("[Ca^2+^]^3^[PO~4~^3-^]^2^")),
      A("1.0 × 10^-26^ = (3<i>s</i>)^3^(2<i>s</i>)^2^ = 108<i>s</i>^5^"),
      A("<i>s</i> = " + u("2.47 × 10^-6^") + " mol dm^-3^")),
 PART("(c)(ii)",
      A("Due to presence of common ion PO~4~^3-^, [PO~4~^3-^] increases in solution."),
      A("Ca~3~(PO~4~)~2~(s) ⇌ 3Ca^2+^(aq) + 2PO~4~^3-^(aq)"),
      A(u("Equilibrium position shifts left to decrease [PO~4~^3-^]") + ", hence " + u("solubility of Ca~3~(PO~4~)~2~ decreases") + ".")),
]
W[3] = [
 PART("(a)", IMG(3, "a")),
 PART("(b)(i)", IMG(3, "bi")),
 PART("(b)(ii)",
      A("The " + u("nucleophile") + " can " + u("attack") + " the " + u("trigonal planar") + " sp^2^ hybridised electron-deficient " +
        u("carbonyl carbon atom") + " of propanal and butanone " + u("from top and bottom of the plane with equal probability") +
        ". This forms " + u("equal amounts of each (+) and (−) enantiomers") + " i.e. " + u("a racemic mixture") + "."),
      A("In " + u("butanone") + ", the " + u("two bulky R groups") + " provide " + u("more steric hindrance") +
        " which makes it harder for the nucleophile to attack the carbonyl carbon atom."),
      A("In " + u("butanone") + ", the " + u("two electron-donating R groups") + " make the " + u("carbonyl carbon atom less electron deficient") +
        " and hence less susceptible to nucleophilic attack.")),
 PART("(c)(i)", IMG(3, "ci")),
 PART("(c)(ii)",
      A("Step <b>II</b>: " + u("Sn") + ", excess " + u("concentrated HCl") + ", " + u("heat") + "; " + u("followed by") +
        " controlled addition of " + u("NaOH(aq)")),
      A("Step <b>III</b>: anhydrous " + u("CH~3~COCl") + ", r.t.p.")),
 PART("(c)(iii)",
      IMG(3, "ciii"),
      A(u("Use excess phenol") + " <b>OR</b> " + u("dilute HNO~3~(aq)") + " at " + u("low temperature") +
        " / r.t.p. to minimise (multiple) di-substitution.")),
 PART("(d)(i)", A("<i>Zwitterion</i> is an " + u("electrically neutral dipolar ion") + ".")),
 PART("(d)(ii)",
      A("1."), IMG(3, "dii"),
      A("2. " + u("pH = 3") + " (any pH value between pH 2.1 and 4.1)"), IMG(3, "dii2")),
 PART("(e)",
      IMG(3, "e"),
      A(u("Compound <b>K</b>") + " (tertiary amine) is the stronger base."),
      A("In compound <b>K</b> (tertiary amine), the " + u("electron donating alkyl groups increase the electron density of the lone pair of electrons on N atom") +
        ". Hence, the " + u("lone pair of electrons on N atom") + " is " + u("more available to accept a proton") + "."),
      A("In compound <b>L</b> (amide), the " + u("lone pair of electrons on N atom") + " is " + u("delocalised with adjacent C=O") + ", " +
        u("decreasing the electron density of the lone pair on N atom") + ", making the " + u("lone pair less available to accept a proton") +
        ". Hence, amide is neutral.")),
]
W[4] = [
 PART("(a)(i)", A("sp")),
 PART("(a)(ii)",
      A("CaC~2~ has a " + u("giant ionic lattice structure") + " where " + u("strong ionic bonds between oppositely charged ions are broken") +
        ", while C~2~H~2~ has a " + u("simple molecular structure") + " where " +
        u("weak intermolecular instantaneous dipole - induced dipole attractions are easily broken") + ".")),
 PART("(a)(iii)", IMG(4, "aiii")),
 PART("(b)(i)",
      A("@<i>H</i>~r~" + STD + " = Σ@<i>H</i>~f~" + STD + "(products) " + MINUS + " Σ@<i>H</i>~f~" + STD + "(reactants)"),
      A("= +226.6 " + MINUS + " 985.2 " + MINUS + " (" + MINUS + "59.0 " + MINUS + " 2 × 285.8)"),
      A("= " + u(MINUS + "128 kJ mol^-1^"))),
 PART("(b)(ii)",
      A(u("@<i>S</i> is positive") + " as the " + u("number of moles of gases increases from 0 to 1") + "."),
      A(u(MINUS + "<i>T</i>@<i>S</i>") + " is therefore " + u("negative") + "."),
      A("Since " + u("@<i>H</i>") + " and " + u(MINUS + "<i>T</i>@<i>S</i> are negative → @<i>G</i> < 0 (−ve)") + " for " + u("all temperatures") +
        ", the reaction is spontaneous at all temperatures.")),
 PART("(c)(i)",
      A("H–C≡C–H + " + fr("5", "2") + " O=O → 2 O=C=O + H–O–H"),
      N("Bonds broken: 2 BE(C–H), BE(C≡C), 5/2 BE(O=O). Bonds formed: 4 BE(C=O), 2 BE(O–H)."),
      A("@<i>H</i>~c~" + STD + " = [2 BE(C–H) + BE(C≡C) + " + fr("5", "2") + " BE(O=O)] " + MINUS + " [4 BE(C=O) + 2 BE(O–H)]"),
      A("= [2 × (410) + (840) + " + fr("5", "2") + " × (496)] " + MINUS + " [4 × (805) + 2 × (460)]"),
      A("= " + MINUS + "1240 kJ mol^-1^ (shown)")),
 PART("(c)(ii)",
      A("<i>M</i>~r~ of ethyne (C~2~H~2~) = 26.0"),
      A("Energy absorbed = <i>m</i> × <i>c</i> × @<i>T</i> = 1000 × 4.18 × (100 " + MINUS + " 30) = 292.6 × 10^3^ J"),
      A("@<i>H</i>~c~" + STD + " × <i>n</i>(ethyne) × 80% = 292.6 × 10^3^"),
      A("1240 × 10^3^ × " + fr("<i>m</i>", "26.0") + " × " + fr("80", "100") + " = 292.6 × 10^3^"),
      A("<i>m</i> = " + u("7.67 g"))),
 PART("(d)(i)",
      LI(["It produced " + u("NO~2~ which is a harmful gas") + ".",
          "The " + u("expansion of gas was greater") + " as it " + u("gave out more moles of gases") + ".",
          "The reaction was " + u("more exothermic") + "."])),
 PART("(d)(ii)",
      A("Amount of NH~4~NO~3~ = " + fr("800 × 10^3^ × 10^3^", "80") + " = 1.00 × 10^7^ mol"),
      A("4NH~4~NO~3~(s) → 3N~2~(g) + 2NO~2~(g) + 8H~2~O(g)"),
      A("4NH~4~NO~3~ ≡ 13 volumes of gases"),
      A("Total amount of gas produced = " + fr("13", "4") + " × 1.00 × 10^7^ = " + u("3.25 × 10^7^ mol")),
      A("Using <i>pV</i> = <i>nRT</i>,"),
      A("<i>V</i> = " + fr("<i>nRT</i>", "<i>p</i>") + " = " + fr("(3.25 × 10^7^) × (8.31) × (1000 + 273)", "101325") + " = " + u("3.39 × 10^6^ m^3^")),
      '<p><span class="ans">Diameter of fireball = %s × 2 = <u>186 m</u></span></p>' % ROOT3(fr("3.39 × 10^6^", "(4/3)π"))),
 PART("(d)(iii)",
      A("The calculation was made based on the " + u("assumption that gases behaved ideally") + ". However, there is " +
        u("significant intermolecular instantaneous dipole-induced dipole attraction") +
        ", bringing the molecules closer together, making the volume smaller.")),
]
W[5] = [
 PART("(a)(i)",
      A("Oxidation: Cu → Cu^2+^ + 2e^-^"),
      A("Reduction: O~2~ + 4H^+^ + 4e^-^ → 2H~2~O"),
      A("Overall: " + u("2Cu + O~2~ + 4H^+^ → 2Cu^2+^ + 2H~2~O"))),
 PART("(a)(ii)",
      A(ES + "~cell~ = " + ES + "~red~ " + MINUS + " " + ES + "~oxid~ = +1.23 " + MINUS + " 0.34 = " + u("+0.89 V"))),
 PART("(a)(iii)",
      A(ES + "~cell~ = " + fr("<i>RT</i>", "<i>nF</i>") + " ln <i>K</i>~c~"),
      A("ln <i>K</i>~c~ = " + fr("0.89 × 4 × 96500", "8.31 × 298") + " = 138.7"),
      A("<i>K</i>~c~ = " + u("1.77 × 10^60^"))),
 PART("(a)(iv)",
      A(u("Sn~8~Hg") + " phase as " + u(ES + " Sn^2+^/Sn~8~Hg is the most negative") + " among the given phases, indicating " +
        u("a higher tendency to be oxidised") + ".")),
 PART("(a)(v)", A("2Al + 3Sn^2+^ → 2Al^3+^ + 3Sn")),
 PART("(a)(vi)",
      A(u("Gold is an inert / noble metal") + " <b>OR</b> " + u("has a very positive " + ES + " value") + "; " + u("resistant to oxidation") +
        " <b>OR</b> " + u("Overall " + ES + "~cell~ is negative") + " and hence it is not a spontaneous reaction, so there is no current flow.")),
 PART("(b)(i)", IMG(5, "bi")),
 PART("(b)(ii)", IMG(5, "bii"), A("Simplest ratio = " + u("3 : 6 : 5"))),
 PART("(c)(i)",
      A("<b>First propagation step:</b>"),
      A("Ph–CH=CH~2~ + •CHCl~2~ → Ph–CH•CH~2~CHCl~2~ (free radical intermediate)"),
      A("<b>Second propagation step:</b>"),
      A("Ph–CH•CH~2~CHCl~2~ + CHCl~3~ → Ph–CH(Cl)CH~2~CHCl~2~ + •CHCl~2~"),
      A("The likely free radical intermediate formed is a " +
        u("secondary radical which is more stable than a primary radical due to two electron-donating groups") +
        " adjacent to the carbon atom carrying the radical."),
      A("<b>OR</b> " + u("the lone electron can delocalise into the benzene ring, stabilising") + " the free radical intermediate.")),
 PART("(c)(ii)", IMG(5, "cii")),
 PART("(d)",
      IMG(5, "d"),
      N("Steps 2 and 3 are interchangeable."),
      N("Acidified KMnO~4~ will not be a suitable oxidising agent as it will also result in side-chain oxidation.")),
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
