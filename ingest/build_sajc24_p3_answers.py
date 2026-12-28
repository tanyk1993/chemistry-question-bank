"""SAJC 2024 H2 P3 (9729/03, 6 structured, 100 marks): typed worked solutions + 17 answer diagrams
(16 from crop_sajc24_p3_answers.py; Q6_ans-cii is the user's own drawing).  Source: the school's answer copy
(PDF + docx; blue = answers, underlines = keywords).  Run: python3 -I ingest/build_sajc24_p3_answers.py <outdir> <questions_dir>

FIXES to the school's answers (agreed by the user 2026-12-28):
  3(b)(i) colour not absorbed is "reflected" -> "transmitted"; 1(a)(ii) y = 1.096 -> 1.097; 4(a)(ii) "Electrophlic"
  -> "Electrophilic"; 6(b)(i) "Step 1/2" -> "Reaction 1/2"; "conc" -> "concentrated"; mark notes and "Ecf from (c)(iv)"
  dropped, other marker notes kept; 6(c)(ii) school's handwritten drawing replaced by the user's.
"""
import json
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "SAJC_H2_P3", 2024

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

E_ = " e^-^"
EMS = "&emsp;&emsp;"


def HE(lhs, rhs, e):
    return A(lhs + " <-> " + rhs + EMS + ES + " = " + e)


W = {}
C13, C12 = "^13^C", "^12^C"
W[1] = [
 PART("(a)(i)",
      A("Relative atomic mass of an element is the " + u("average mass of 1 atom of the element relative to 1/12^th^ the mass of 1 atom of " + C12) + "."),
      P("OR"),
      '<p><span class="ans">' + fr("average mass of one atom of an element", "1/12 the mass of one atom of carbon-12") + "</span></p>",
      P("OR"),
      A("It refers to " + u("mass of one mole of atoms relative/compared to 1/12 (the mass) of 1 mole of " + C12) +
        " or in which 1 mole " + C12 + " (atom) has a mass of (exactly) 12 g.")),
 PART("(a)(ii)",
      A("Let the percentage abundance of " + C13 + " be <i>y</i>%."),
      '<p><span class="ans">' + fr("(13.003)(<i>y</i>) + (12.000)(100 " + MINUS + " <i>y</i>)", "100") + " = 12.011</span></p>",
      A("<i>y</i> = 1.097 ≈ <b>1.10</b>")),
 PART("(b)(i)",
      A("It refers to the " + u("enthalpy change/energy required") + " to " + u("form one mole of gaseous C atoms from C~(graphite)~") + ".")),
 PART("(b)(ii)", IMG(1, "bii"),
      A("@<i>H</i>~atom~ = " + u(MINUS + "393 + 395 + 717") + " = +719 kJ mol^-1^")),
 PART("(b)(iii)",
      A("Carbon atoms in graphite are " + u("sp^2^ hybridised") + " while the carbon atoms in diamond are " + u("sp^3^ hybridised") +
        ". As " + u("sp^3^ hybrid orbitals have less s character") + " than sp^2^ hybrid orbitals, C-C in diamond will experience " +
        u("less effective orbital overlap") + ", leading to " + u("weaker bond") + " which requires less energy to overcome. Hence, "
        "the enthalpy change of atomisation of C~(diamond)~ is less endothermic.")),
]

BEOH = "Be(OH)~2~"
BE2 = "Be^2+^"
H5 = "C~6~H~5~"
W[2] = [
 PART("(a)(i)",
      A("Both Be and Mg are " + u("giant metallic lattices") + " with " +
        u("strong electrostatic forces of attraction between the respective cations and sea of delocalised electrons / metallic bonds") + "."),
      A(u(BE2 + " has a smaller cationic radius / higher charge density") + " than Mg^2+^ and therefore, the " +
        u("metallic bond in Be is stronger") + " and will require more energy to overcome. As such, Be has a higher melting point.")),
 PART("(a)(ii)",
      A("Down the group from Be to Mg, the number of protons increases and hence, " + u("nuclear charge increases") + ". As the " +
        u("number of") + " filled " + u("electron shells / inner shells increase") + ", the " +
        u("valence electrons are further away from nucleus") + " and experience " + u("stronger shielding effect") + ". Therefore, the " +
        u("valence electrons experience weaker nuclear attraction") + " and require less energy to be removed.")),
 PART("(a)(iii)",
      A("Both Be and " + BE2 + " have the same number of protons and therefore, " + u("same nuclear charge") + ". " +
        u(BE2 + " has 1 less shell of electrons") + " than Be. Therefore, the " +
        u("valence electrons of " + BE2 + " will experience lower shielding effect") + " and " + u("stronger nuclear attraction") + ".")),
 PART("(a)(iv)", IMG(2, "aiv")),
 PART("(b)(i)", A(u("<i>K</i>~sp~ = [" + BE2 + "][OH^-^]^2^" + EMS + "mol^3^ dm^-9^"))),
 PART("(b)(ii)",
      A("pOH = 14 " + MINUS + " 12.4 = 1.6"),
      A("[OH^-^] = 10^-1.6^"),
      A("2.55 × 10^-4^ = [" + BE2 + "][0.025118]^2^"),
      A("[" + BE2 + "] = " + u("0.40415 mol dm^-3^")),
      A("% precipitated = (1 " + MINUS + " 0.40415) / 1 × 100% = " + u("59.6%"))),
 PART("(b)(iii)",
      A(u(BEOH + " <-> " + BE2 + " + 2OH^-^")),
      A("When HCl(aq) is added, " + u("[OH^-^] decreases due to neutralisation") + " and by Le Chatelier’s Principle, " +
        u("position of equilibrium shifts right") + " to produce more OH^-^, resulting in " + BEOH + " to dissolve."),
      P("OR"),
      A(BEOH + " reacts with HCl via " + u("neutralisation") + " to form a " + u("soluble salt BeCl~2~") + "."),
      A("When NaOH(aq) is added, the white solids dissolve due to the " + u("formation of complex ion [Be(OH)~4~]^2-^") + ".")),
 PART("(b)(iv)", IMG(2, "biv")),
 PART("(c)(i)",
      A("[H^+^] = 10^-2.59^ = 2.5704 × 10^-3^ mol dm^-3^"),
      '<p><span class="ans"><i>K</i><sub>a</sub> = ' + fr("(2.5704 × 10^-3^)^2^", "0.1") + fx(" = 6.61 × 10^-5^ mol dm^-3^") + "</span></p>"),
 PART("(c)(ii)",
      A("When 12.5 cm^3^ of KOH was added, [" + H5 + "COOH] and [" + H5 + "COO^-^] were the same. In other words, there is maximum buffering capacity."),
      A("pH = p<i>K</i>~a~ = " + MINUS + "lg(6.61 × 10^-5^) = " + u("4.18") + " (to 3 s.f.)")),
 PART("(c)(iii)",
      A("Amount of sodium benzoate formed at equivalence point"),
      A("= 0.025 × 0.1 = 0.0025 mol"),
      A("[sodium benzoate] = 0.0025 / 0.05 = 0.05 mol dm^-3^"),
      A(H5 + "COO^-^ + H~2~O <-> " + H5 + "COOH + OH^-^"),
      A("<i>K</i>~b~ = <i>K</i>~w~/<i>K</i>~a~ = 10^-14^ / (6.61 × 10^-5^) = " + u("1.5129 × 10^-10^") + " mol dm^-3^"),
      '<p><span class="ans">' + fx("1.5129 × 10^-10^ = ") + fr("[OH^-^]^2^", "0.0500") + "</span></p>",
      A("[OH^-^] = " + u("2.7503 × 10^-6^") + " mol dm^-3^"),
      A("pOH = " + MINUS + "lg(2.75 × 10^-6^) = 5.5606"),
      A("pH = 14 " + MINUS + " 5.5606 = " + u("8.44"))),
 PART("(c)(iv)",
      A(u("Phenolphthalein")),
      A(u("pH of 8.44") + " at the equivalence point " + u("falls within the working range of phenolphthalein, which is from 8.2 – 10.0") + ".")),
 PART("(c)(v)",
      A("Any one of the following:"),
      "<ul>" + "".join('<li><span class="ans">%s</span></li>' % fx(x) for x in (
          "Benzoic acid is " + u("pure") + ".",
          "Benzoic acid " + u("reacts rapidly with KOH") + ".",
          "Benzoic acid is " + u("not hygroscopic / does not absorb moisture") + ".",
          "Benzoic acid " + u("reacts with KOH in a 1:1 mole ratio") + ".",
          "Benzoic acid has a " + u("relatively large molar mass") + ", which helps to minimise weighing error.",
          "Benzoic acid is " + u("stable") + ".")) + "</ul>"),
]

CU2 = "Cu^2+^"
ZN2 = "Zn^2+^"
CUNH3 = "[Cu(NH~3~)~4~(H~2~O)~2~]^2+^"
W[3] = [
 PART("(a)",
      HE(u("Ag^+^ + e^-^"), u("Ag"), u("+0.80 V")),
      HE(u(CU2 + " + 2e^-^"), u("Cu"), u("+0.34 V")),
      HE(u(ZN2 + " + 2e^-^"), u("Zn"), u(MINUS + "0.76 V")),
      P("Only the " + ES + " values are needed (no need for half-equations)."),
      A(ES + "(" + ZN2 + "/Zn) is more negative than " + ES + "(" + CU2 + "/Cu). Hence, " + u("at the impure copper") +
        " (which is the anode), " + u("copper and zinc metals will be oxidised to form " + CU2 + " and " + ZN2) + "."),
      A(u("Ag will not be oxidised due to its more positive " + ES) + " than " + ES + "(" + CU2 + "/Cu) and will drop to the bottom as " +
        u("anodic sludge") + "."),
      A(CU2 + " and " + ZN2 + " will migrate to the " + u("pure copper") + " (cathode) but " +
        u("only " + CU2 + " will be reduced to Cu as it has a more positive " + ES) + " than " + ES + "(" + ZN2 + "/Zn).")),
 PART("(b)(i)",
      A("In the " + u("presence of ligands") + " like H~2~O and NH~3~, the " + u("partially filled 3d orbitals split into 2 energy levels") +
        " with a small energy gap between them."),
      A(u("An electron from the lower energy d orbital absorbs energy from the visible region") +
        " of the electromagnetic spectrum with wavelength corresponding to the energy gap and " +
        u("gets promoted to a higher energy d orbital") + "."),
      A("The light energy/blue colour " + u("not absorbed is transmitted and observed as the colour of the complex."))),
 PART("(b)(ii)",
      A(u(CUNH3 + " -> Cu(OH)~2~ + 2NH~4~^+^ + 2NH~3~")),
      P("OR"),
      A(u(CUNH3 + " -> Cu(OH)~2~ + 2H^+^ + 4NH~3~"))),
 PART("(b)(iii)",
      A("<b>X</b>: " + u("[CuCl~4~]^2-^")),
      A("<b>Y</b>: " + u("[Cu(H~2~O)~6~]^2+^"))),
 PART("(b)(iv)",
      A("Reaction 1 occurs to a larger extent because it is " + u("entropically driven") + " / " + u("the system becomes more disordered") +
        " as the number of moles of products are more than the number of moles of reactants. @<i>G</i> will thus be more negative.")),
 PART("(b)(v)", IMG(3, "bv")),
 PART("(c)",
      A("Step 1"),
      HE("O~2~ + 2H^+^ + 2e^-^", "H~2~O~2~", "+0.68 V"),
      HE("Fe^3+^ + e^-^", "Fe^2+^", "+0.77 V"),
      A(u("H~2~O~2~ + 2Fe^3+^ -> O~2~ + 2H^+^ + 2Fe^2+^")),
      A(ES + "~cell~ = +0.77 " + MINUS + " (+0.68) = " + u("+0.09 V")),
      A("Step 2"),
      HE("H~2~O~2~ + 2H^+^ + 2e^-^", "2H~2~O", "+1.77 V"),
      A(u("H~2~O~2~ + 2H^+^ + 2Fe^2+^ -> 2H~2~O + 2Fe^3+^")),
      A(ES + "~cell~ = +1.77 " + MINUS + " (+0.77) = " + u("+1.00 V"))),
 PART("(d)(i)",
      A(u("Zn(s) + 2MnO~2~(s) -> ZnO(s) + Mn~2~O~3~(s)")),
      P("State symbols are not required.")),
 PART("(d)(ii)",
      A(ES + "~cell~ = +0.15 " + MINUS + " (" + MINUS + "1.28) = " + u("+1.43 V")),
      A(G1 + " = " + MINUS + "(2 × 96500 × 1.43)"),
      A("= " + u(MINUS + "276000 J mol^-1^") + " (3 s.f.)")),
 PART("(d)(iii)",
      A("When Mg^2+^ ions are added, Mg(OH)~2~ will be precipitated causing " + u("[OH^-^] to decrease") + "."),
      A("ZnO(s) + H~2~O(l) + 2e^-^ <-> Zn(s) + 2OH^-^(aq)"),
      A("As such " + u("position of equilibrium shifts to the right") + ". <i>E</i>(ZnO/Zn) becomes " + u("more positive/less negative") +
        ". <i>E</i>~cell~ becomes " + u("less positive") + ".")),
]

W[4] = [
 PART("(a)(i)", A(u("FeBr~3~ + SOBr~2~ -> SOBr^+^ + [FeBr~4~]^-^"))),
 PART("(a)(ii)", A("Electrophilic substitution"), IMG(4, "aii")),
 PART("(a)(iii)", IMG(4, "aiii")),
 PART("(a)(iv)",
      A("Benzene " + u("does not have the electron-donating/ring activating alkyl group") + ". Hence, it is " + u("less electron rich") +
        " and attracts electrophile less readily than methylbenzene.")),
 PART("(b)(i)", A("1-bromo-2-methylpropane")),
 PART("(b)(ii)", IMG(4, "bii")),
 PART("(b)(iii)", IMG(4, "biii")),
]

K2 = "K^+^"
IM = "I^-^"
W[5] = [
 PART("(a)(i)",
      '<p><span class="ans">Density = ' + fr("4 × (39.1 + 126.9)", "(705 × 10^-10^)^3^ × (6.02 × 10^23^)") + " = " +
      fx(u("3.15 g cm^-3^")) + "</span></p>"),
 PART("(a)(ii)",
      A(u("3I~2~ + 6KOH -> 5KI + KIO~3~ + 3H~2~O")),
      A(u("Disproportionation"))),
 PART("(a)(iii)",
      A("<i>pV</i> = <i>nRT</i>"),
      A("(1 × 10^5^) × (67 × 10^-6^) = <i>n</i> × 8.31 × (79 + 273)"),
      A("<i>n</i> = 2.2905 × 10^-3^ mol"),
      A("Mass of I~2~ = 2.2905 × 10^-3^ × (126.9 × 2) = 0.58133 g"),
      A("% sublimation = 0.58133/1.0 × 100% = 58.13 ≈ " + u("58.1%"))),
 PART("(a)(iv)",
      HE("Cl~2~ + 2e^-^", "2Cl^-^", u("+1.36 V")),
      HE("I~2~ + 2e^-^", "2" + IM, u("+0.54 V")),
      A(u("2KI + Cl~2~ -> 2KCl + I~2~")),
      A(u(ES + "~cell~ = (+1.36) " + MINUS + " (+0.54) = +0.82 V")),
      A("Since " + ES + "~cell~ &gt; 0, Cl~2~ oxidises " + IM + " to form I~2~."),
      P("OR"),
      A("Since " + u(ES + "(Cl~2~/Cl^-^) is more positive than " + ES + "(I~2~/" + IM + ")") + ", Cl~2~ will be reduced and " + IM + " will be oxidised."),
      A("The solution turns from pale yellow to " + u("brown") + "."),
      A("No reaction when KCl(aq) is added to I~2~(aq) because " + u(ES + "(Cl~2~/Cl^-^) is more positive than " + ES + "(I~2~/" + IM + ")") +
        ", I~2~ cannot oxidise Cl^-^. Solution " + u("remains brown") + ".")),
 PART("(b)(i)",
      A("The aged sample salt appears " + u("brown or black") + " due to formation of I~2~."),
      P("Reject purple.")),
 PART("(b)(ii)",
      A(u("Charge density") + " and hence, polarising power " + u("of " + K2 + " is low") + " due to its small charge and large cationic radius. Hence, the " +
        u("electron cloud of CO~3~^2-^ is distorted/polarised to a small extent") + ", resulting in " + u("C-O to be weakened to a small extent") +
        ", requiring " + u("a lot of energy") + " to overcome it.")),
 PART("(b)(iii)", IMG(5, "biii"),
      A("The lone pair of electrons on O^-^ and the pi electrons are delocalised, leading to the " +
        u("delocalisation of negative charge over the 3 O atoms / over O-I-O") + ".")),
 PART("(c)(i)",
      A(u("Reduction")),
      A(u("Sn in concentrated HCl, heat") + " followed by " + u("NaOH(aq)"))),
 PART("(c)(ii)",
      A("NaNO~2~ + HCl -> HNO~2~ + NaCl"),
      A("HNO~2~ + C~6~H~5~NH~2~ + H^+^ -> C~6~H~5~N~2~^+^ + 2H~2~O")),
 PART("(c)(iii)", IMG(5, "ciii")),
 PART("(c)(iv)", A(u("sp^2^"))),
 PART("(c)(v)", IMG(5, "cv")),
 PART("(c)(vi)", A("sp^2^ " + u("hybrid orbital"))),
]

CPA = "3-chloropropanoic acid"
W[6] = [
 PART("(a)(i)",
      A("A zwitterion is a " + u("neutral") + " compound that has " + u("both positive and negative charges") + "."),
      P("OR"),
      A("A zwitterion is a compound/species that has " + u("equal number of positive and negative charges") + ".")),
 PART("(a)(ii)", IMG(6, "aii")),
 PART("(a)(iii)", IMG(6, "aiii")),
 PART("(a)(iv)",
      A("Both amino acids exist as " + u("giant ionic lattices") + " with " + u("ionic bonds of similar strength between the zwitterions") +
        ". Hence, similar amount of energy is required to break the ionic bonds and the melting points are thus similar.")),
 PART("(b)(i)",
      A("Reaction 1: " + u("condensation") + ", " + u(H5 + "COCl") + " (penalise when (aq) is given)"),
      A("Reaction 2: " + u("reduction") + ", " + u("LiAlH~4~ in dry ether"))),
 PART("(b)(ii)", IMG(6, "bii")),
 PART("(b)(iii)",
      A("In benzamide, the " + u("lone pair of electrons on N is delocalised over N-C-O") +
        " and into the benzene ring. Hence, the lone pair of electrons on N is " + u("not available") + " / " +
        u("benzamide cannot be a nucleophile") + " to attack the C of C-Cl.")),
 PART("(b)(iv)",
      A("In 3-chloropropanoate, the " + u("electron-withdrawing or electronegative Cl is further away from the negative charge on O") +
        ". Hence, the " + u("negative charge on O is less dispersed") + ". As " + u("3-chloropropanoate is less stable") + ", " +
        u("less H^+^ is produced from " + CPA) + " and " + u(CPA + " is less acidic") + ".")),
 PART("(c)(i)",
      A("Phenol is a poor nucleophile as the " + u("lone pair of electrons on O will delocalise into benzene ring") + ".")),
 PART("(c)(ii)", IMG(6, "cii")),
 PART("(c)(iii)", IMG(6, "ciii")),
 PART("(c)(iv)", IMG(6, "civ")),
 PART("(c)(v)",
      A(u("2HX -> X~2~ + H~2~")),
      A("HCl " + u("does not decompose") + "."),
      A("HBr " + u("decomposes slightly") + " to give " + u("reddish brown gas") + "."),
      A("HI " + u("decomposes readily") + " to give " + u("purple fumes") + "."),
      A(u("Thermal stability decreases from HCl to HBr and to HI") + "."),
      A(u("Atomic radius / size of halogen atom increases from Cl to Br and to I") + ". Hence, the " +
        u("extent of effective orbital overlap between valence orbital of halogen and 1s of H becomes poorer") + " down the group."),
      A("The " + u("strength of H-X thus decreases from HCl to HBr and to HI") + ".")),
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
assert len(assets) == 17, len(assets)
(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(assets, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "worked solutions,", sum(h.count('class="lab"') for h in out.values()), "parts,", len(assets), "answer assets")
for a in assets:
    print("  Q%d %-10s offset %d  %s" % (a["question"], a["slot"], a["offset"], a["path"]))
