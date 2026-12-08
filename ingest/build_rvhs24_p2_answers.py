"""RVHS 2024 H2 P2 (9729/02, 5 structured questions, 75 marks): typed worked solutions + the 13 drawn answers.

SOURCE: "2024 JC2 H2 Chemistry 9729 Prelim Exam Paper 2 Suggested Solutions" (11-page PDF + docx twin; the question
paper layout with the answers overlaid; the school underlines its mark-bearing keywords, no colours, no marking notes).
Text is typed here from the rendered pages (the PDF text layer prints the Chemical-font minus / en dash / "=" as "#", so
every sign is typed by hand); the 13 drawn answers are cut by crop_rvhs24_p2_answers.py (Q1 d(ii) d(iii); Q2 a(i) b c;
Q3 b(i) b(iii) b(iv) c; Q4 b(i) e(i) e(iii); Q5 a(iii)).

Run from the repo root:
    python3 -I ingest/build_rvhs24_p2_answers.py <outdir> <questions_dir>
(<questions_dir> = the folder holding questions.json from build_rvhs24_p2.py; the worked-solution labels must be exactly the
question parts that carry a mark badge.)  Writes worked_solutions.json, answer_assets.json.

Conventions (as build_nyjc24_p2_answers.py; working lines left-aligned as ruled for RVHS P1): div.worked-solution >
div.part > (span.lab + div.body); school answers in span.ans with <u> on the underlined keywords; figures are
img.ws-fig[data-asset] (RVHS_H2_P2_Q<n>_ans-<slot>_2024.png); the school's "Or" is a plain paragraph.

SPELLING / GRAMMAR FIXES (standing ruling; veto-able):
  1(a)(i)  "Proton and deuterons" -> "Protons and deuterons"; "hydrogen atoms is" -> "are"; "angle of deflection for proton doubled to
           that of deuterons" -> "the angle of deflection for protons is double that of deuterons";
  1(a)(ii) "The electron ... experience" -> "The electrons ... experience"; "of similar/same distance" -> "at a similar/the same distance";
  1(b)(ii) "is due the removal" -> "is due to the removal"; "Similar amount" -> "A similar amount";
  1(c)(ii) "on rhodium surface" -> "on the rhodium surface" (twice);
  2(e)     "followed by add I2(aq)" -> "followed by adding I2(aq)"; "ppt" -> "precipitate";
  4(a)     "than that between" -> "than those between";
  4(c)(i)  "..., as the number of ways to arrange the polymer chain/ greater flexibility in the rotation of bonds in the open chain increases"
           -> "... / the flexibility of rotation about bonds in the open chain increases";
  4(d)     "so C1 - H bond" -> "so the C1-H bond";
  4(e)(ii) "attack ... which give rise" -> "attacks ... which gives rise"; 4(e)(iii) full stop added after "internal plane of symmetry";
  5(a)(ii) "from visible light spectrum" -> "from the visible light spectrum"; the "different oxidation states/ charges on ions/ number of
           electron/ electronic configuration" list -> plurals;
  5(d)(ii) "depleted tank B" -> "depleted in Tank B";
  "e" -> e- in the half-equations; the school's "=" glyph for the equilibrium sign in 5(b)(iii) -> the equilibrium arrow.
SCHOOL SLIPS CORRECTED (flagged to the user to rule):
  5(c)(ii)/(iii)  the school writes Q = 7.421 x 10^5 C in (ii) but 7.42 x 10^5 C in (iii) and then 24737 s (7.42e5/30 = 24733 s; 7.421e5/30 = 24737 s):
                  typed 7.421 x 10^5 C in (iii) so the working agrees with its own 24737 s = 6.87 h.
Left as printed (flagged, unruled):
  5(b)(ii) vs 5(c)(iv)  the answer computes E-cell(standard) = +1.26 V, but the stem gives an initial cell potential of +2.31 V and the key answer
                        to (c)(iv) is +2.31 V (a figure from the question, not derivable from the Data Booklet).
Checked and found correct: 3(b)(ii) pH 12.4; 4(c)(ii) -30.0 kJ mol-1; 5(c)(ii) 7.69 mol and 7.42 x 10^5 C; 5(c)(iii) 6.87 h.
"""
import json
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "RVHS_H2_P2", 2024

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
ES = "<i>E</i>" + STD
CXHY = "C~<i>x</i>~H~<i>y</i>~"

W = {}
# ------------------------------------------------------------------ Q1
W[1] = [
    PART("(a)(i)",
         A(u("Protons and deuterons are deflected to the negative plate") + ", but hydrogen atoms are " + u("not deflected") +
           ". This is because protons and deuterons are " + u("positively charged") + ", whereas hydrogen atoms are " +
           u("electrically neutral") + "."),
         A("The mass of a proton is " + u("half of") + " the mass of a deuteron (1 neutron and 1 proton), thus " +
           u("the angle of deflection for protons is double") + " that of deuterons.")),
    PART("(a)(ii)",
         A("+1310 kJ mol^-1^ (same value as the first ionisation energy of hydrogen)"),
         A("The electrons to be removed from a deuterium atom and from a hydrogen atom experience the " + u("same nuclear charge") +
           " and " + u("no shielding effect") + ". They are at a " + u("similar/the same distance from the nucleus") +
           ". Thus, the " + u("attraction of the positive nucleus for the (1s) electrons to be removed is the same") + "."),
         P("Or"),
         A("Hydrogen and deuterium have the " + u("same electronic configuration") + ". Although deuterium has an " +
           u("additional neutron") + ", it has " + u("no charge") + ", therefore it " +
           u("does not affect the attraction of the nucleus for the electrons to be removed") + ".")),
    PART("(b)(i)",
         A("1s^2^ 2s^2^ 2p^6^ 3s^2^ 3p^6^ 3d^8^ 4s^2^")),
    PART("(b)(ii)",
         A("For all atoms, there is an " + u("increase in successive ionisation energies") + " as the " +
           u("electron is removed from an ion of increasing positive charge") + "."),
         A("The significant jump from the 2nd to the 3rd ionisation energy for element " + b("A") + " is due to the " +
           u("removal of the 3rd (3p) electron from an inner principal quantum shell") +
           ", which is more strongly attracted to the positive nucleus compared to a 3s electron."),
         A("3d and 4s electrons are very close in energy. A similar amount of energy is required to remove the 4s (2nd) and "
           "3d (3rd) electron from Ni.")),
    PART("(b)(iii)",
         A("Element " + b("B") + " is Mg.")),
    PART("(c)(i)",
         A("2NO + 2CO -> N~2~ + 2CO~2~"),
         P("Or"),
         A("NO~2~ + 2CO -> " + fr("1", "2") + "N~2~ + 2CO~2~")),
    PART("(c)(ii)",
         A("During " + u("adsorption") + ", the formation of " +
           u("weak bonds between the NO~<i>x</i>~ molecules and the active sites on the rhodium surface weakens/breaks the bonds "
             "within the NO~<i>x</i>~ molecules") + "."),
         A(u("Reaction") + " occurs more readily as the NO~<i>x</i>~ particles are held on the rhodium surface in " +
           u("close proximity") + " and in the " + u("correct orientation") + "."),
         A("During " + u("desorption") + ", the " + u("weak bonds between the product particles and the rhodium surface are broken") +
           ". The products formed " + u("diffuse away") + " from the surface of the catalyst and the " +
           u("active sites become available") + " again.")),
    PART("(d)(i)",
         A("First order with respect to " + CXHY + " at low concentration, but zeroth order at high concentration."),
         A("At high [" + CXHY + "], adding more substrates cannot accelerate the reaction as all the active sites on the catalyst "
           "surface are saturated/occupied.")),
    PART("(d)(ii)",
         IMG(1, "dii"),
         A("A catalyst provides an " + u("alternative reaction pathway with a lower activation energy") + ". As a result, " +
           u("more reactant particles possess energy ≥ activation energy required for an effective collision") + " and the " +
           u("frequency of effective collisions increases") + ". Thus, the " + u("rate constant is increased") + ".")),
    PART("(d)(iii)",
         IMG(1, "diii")),
    PART("(e)",
         A("NO~2~ forms " + u("photochemical smog") + ", which causes respiratory problems.")),
]

# ------------------------------------------------------------------ Q2
W[2] = [
    PART("(a)(i)",
         IMG(2, "ai")),
    PART("(a)(ii)",
         A("Condensation / addition-elimination")),
    PART("(b)",
         IMG(2, "b")),
    PART("(c)",
         IMG(2, "c")),
    PART("(d)",
         A("The tertiary " + u("carbocation") + " intermediate in the formation of " + b("G") + " is " + u("more stable") +
           " as there are " + u("3 electron-donating alkyl groups") + " to spread out the positive charge.")),
    PART("(e)",
         A("Test: add acidified KMnO~4~ (or K~2~Cr~2~O~7~), heat."),
         A("Observations: KMnO~4~ remains purple (or K~2~Cr~2~O~7~ remains orange) for " + b("C") +
           ", while purple KMnO~4~ decolourises (or orange K~2~Cr~2~O~7~ turns green) for " + b("J") + "."),
         P("Or"),
         A("Test: add NaOH, heat; followed by adding I~2~(aq), warm."),
         A("Observations: no pale yellow precipitate forms for " + b("C") + ", while a pale yellow precipitate forms for " +
           b("J") + ".")),
]

# ------------------------------------------------------------------ Q3
W[3] = [
    PART("(a)",
         A("An Arrhenius acid is a compound that dissolves in water to yield hydrogen ions.")),
    PART("(b)(i)",
         IMG(3, "bi")),
    PART("(b)(ii)",
         A("When 30.0 cm^3^ of NaOH has been added, the solution contains excess NaOH and the conjugate base of the amino acid."),
         A("Amount of excess NaOH = " + fr("10.0", "1000") + " × 0.100 = 1.000 × 10^-3^ mol"),
         A("Concentration of OH^-^ = 1.000 × 10^-3^ ÷ " + fr("40.0", "1000") + " = 2.500 × 10^-2^ mol dm^-3^"),
         A("pOH = 1.602"),
         A("pH = 14 − 1.602 = 12.4")),
    PART("(b)(iii)",
         IMG(3, "biii")),
    PART("(b)(iv)",
         IMG(3, "biv"),
         A("–CO~2~H is a " + u("stronger acid") + " than H~2~CO~3~, so –CO~2~^-^ will not be protonated by H~2~CO~3~."),
         A("–NH~3~^+^ is a " + u("weaker acid") + " than H~2~CO~3~, so –NH~2~ will be protonated by H~2~CO~3~."),
         A("–NH~2~ is a " + u("stronger base") + " than –CO~2~^-^, so –NH~2~ is protonated.")),
    PART("(c)",
         IMG(3, "c")),
]

# ------------------------------------------------------------------ Q4
W[4] = [
    PART("(a)",
         A("Lactide has " + u("more electrons") + " than lactic acid. " + u("More") + " energy is needed to overcome the " +
           u("stronger") + " " + u("instantaneous dipole-induced dipole interactions between lactide molecules") + " than the " +
           u("hydrogen bonds between lactic acid molecules") + "."),
         A("Since O is more electronegative than N, the " + u("O–H bond is more polar than the N–H bond") + ". " + u("More") +
           " energy is needed to overcome the " + u("stronger") + " " + u("hydrogen bonds") +
           " between lactic acid molecules than those between 1,4-butanediamine molecules.")),
    PART("(b)(i)",
         IMG(4, "bi")),
    PART("(b)(ii)",
         A("@<i>G</i> = @<i>H</i> − <i>T</i>@<i>S</i>"),
         A("Since " + u("@<i>H</i> < 0, @<i>S</i> < 0, −<i>T</i>@<i>S</i> > 0, so as temperature increases, |−<i>T</i>@<i>S</i>| > |@<i>H</i>|, "
                        "@<i>G</i> becomes positive") + "."),
         A("Therefore, the polymerisation becomes " + u("less spontaneous") + ".")),
    PART("(c)(i)",
         A("Increasingly positive / decreasingly negative due to the increase in disorder in the system, as the number of ways to "
           "arrange the polymer chain / the flexibility of rotation about bonds in the open chain increases.")),
    PART("(c)(ii)",
         A("@<i>H</i> = 2(360) + 2(390) − 2(305) − 2(460)"),
         A("= −30.0 kJ mol^-1^")),
    PART("(d)",
         A("The " + u("sp^2^ C~1~ in norbornene becomes sp^3^ hybridised") + " in " + b("B") + ". The sp^2^ orbital is " +
           u("closer to the nucleus / smaller in size") + ", so the C~1~–H bond is " + u("shorter") + " in norbornene.")),
    PART("(e)(i)",
         IMG(4, "ei")),
    PART("(e)(ii)",
         A("The sp^2^ " + u("carbocation is trigonal planar") + ". The bromide ion / nucleophile " + u("attacks from both sides") +
           " of the plane, which gives rise to a pair of stereoisomers.")),
    PART("(e)(iii)",
         IMG(4, "eiii"),
         A("There is an " + u("internal plane of symmetry") + ". The " + u("mirror images of the stereoisomer are superimposable") +
           ", thus this structure is optically inactive.")),
]

# ------------------------------------------------------------------ Q5
W[5] = [
    PART("(a)(i)",
         A("A transition element is a d-block element which forms at least one stable ion with a partially filled d subshell.")),
    PART("(a)(ii)",
         A("In the presence of H~2~O ligands, the degenerate partially filled 3d orbitals are split into 2 sets of orbitals with a "
           "(small) energy difference (@<i>E</i>)."),
         A("This @<i>E</i> is different for V^2+^ and V^3+^ because these ions have different oxidation states / charges on the ions / "
           "numbers of electrons / electronic configurations."),
         A("Radiation from the visible light spectrum is absorbed to promote an electron from a lower energy d orbital to another "
           "d orbital of higher energy."),
         A("The green colour observed for V^3+^ corresponds to the complement of the red colours absorbed."),
         A("The violet colour observed for V^2+^ corresponds to the complement of the yellow colours absorbed.")),
    PART("(a)(iii)",
         IMG(5, "aiii")),
    PART("(b)(i)",
         A("Electrode " + b("A") + " (through the external circuit) to electrode " + b("B") + ".")),
    PART("(b)(ii)",
         A(ES + "~cell~ = " + ES + "(VO~2~^+^/VO^2+^) − " + ES + "(V^3+^/V^2+^)"),
         A("= (+1.00) − (−0.26) = +1.26 V")),
    PART("(b)(iii)",
         A("As the pH increased, " + u("[H^+^] decreased") + "."),
         A("VO~2~^+^(aq) + 2H^+^ + e^-^ <-> VO^2+^(aq) + H~2~O(l) ----- (1)"),
         A("The " + u("position of equilibrium of (1) shifts to the left") + " and <i>E</i>(VO~2~^+^(aq)/VO^2+^(aq)) becomes " +
           u("less positive") + ". Thus, " + "<i>E</i>~cell~ becomes " + u("less positive") + ".")),
    PART("(c)(i)",
         A("Yellow to green / greenish-blue / blue-green"),
         A("When the cell becomes flat, 76.9% of yellow VO~2~^+^ is converted to blue VO^2+^. The colour is green as the solution "
           "contains a mixture of yellow VO~2~^+^ and blue VO^2+^.")),
    PART("(c)(ii)",
         A("VO~2~^+^ ≡ V^2+^ ≡ e^-^"),
         A("Amount of electrons, <i>n</i> = 5.00 × 2.00 × " + fr("76.9", "100") + " = 7.69 mol"),
         A("Capacity = <i>Q</i> = <i>nF</i> = 7.69 × 96 500 = 7.421 × 10^5^ C")),
    PART("(c)(iii)",
         A("Capacity = <i>Q</i> = 7.421 × 10^5^ C = current × time taken"),
         A("Current = 600 × 10^-3^ × 50 = 30 A"),
         A("Time taken = " + fr("7.421 × 10^5^", "30") + " = 24 737 s = 6.87 h")),
    PART("(c)(iv)",
         A("+2.31 V")),
    PART("(d)(i)",
         A("Electrode in Tank " + b("A") + ": VO^2+^(aq) + 2H^+^(aq) + 2e^-^ -> V^2+^(aq) + H~2~O(l)"),
         A("Electrode in Tank " + b("B") + ": VO^2+^(aq) + H~2~O(l) -> VO~2~^+^(aq) + 2H^+^(aq) + e^-^"),
         A("Ratio of charge required for Tank " + b("A") + " to Tank " + b("B") + ": 2 : 1")),
    PART("(d)(ii)",
         A(u("Electrode in Tank " + b("B")) + "."),
         A("When VO^2+^ is depleted in Tank " + b("B") + ", " + u("water is oxidised to oxygen gas") + " at the electrode in Tank " +
           b("B") + ".")),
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
assert len(assets) == 13, len(assets)
(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(assets, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "worked solutions,", sum(h.count('class="lab"') for h in out.values()), "parts,", len(assets), "answer assets")
for a in assets:
    print("  Q%d %-10s offset %d  %s" % (a["question"], a["slot"], a["offset"], a["path"]))
