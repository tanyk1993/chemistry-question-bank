"""Hand transcription of the NJC 2024 H2 Prelim Paper 2 (9729/02) worked solutions ("Paper 2 Compiled Suggested Solution (Final)":
the question paper with the answers typed into text boxes; blue = answer, school's bold and underline kept as <b> / <u>, red = [n]
ticks and marking notes, yellow highlight = an alternative answer, black drawings / handwriting = drawn answers)
-> worked_solutions.json + answer_assets.json (feeds gen_answers_migration.py --type structured). The 12 drawn answers are cut by
crop_njc24_p2_answers.py; Q1(b)(iv) is redrawn by redraw_njc24_p2_ans_biv.py (the school's picture is a tiny raster).

Run from the repo root:
    python3 -I ingest/build_njc24_p2_answers.py <outdir> <questions_dir>
(<questions_dir> = the folder holding questions.json from build_njc24_p2.py; the worked-solution labels must be exactly the question
parts that carry a mark badge.)

Conventions (claude/style-guide.md SS6, as build_mi24_p2_answers.py): div.worked-solution > div.part > (span.lab + div.body); answers in
span.ans; figures are img.ws-fig[data-asset] (NJC_H2_P2_Q<n>_ans-<slot>_2024.png); tables are table.cmp; the school's red marking notes
are kept as p.mark-note with "[n]" rewritten as "n mark(s)"; the bare [n] / [1/2] ticks and "[Total: n]" lines are dropped. Word equations
(3(a), 5(e)(i), 6(a)(ii), 6(a)(v)) are typed with span.frac. A yellow-highlighted alternative is typed after "OR".

SPELLING / GRAMMAR FIXES (standing ruling; veto-able):
  1(a)(ii) "removal of paired 4p electrons which experiences" -> "removal of a paired 4p electron, which experiences";
  2(a)(ii) "One s and 2p orbitals mixed" -> "One s and two p orbitals mix"; "orbital of N undergo" -> "undergoes"; "the the" -> "the";
           "side way" -> "sideways";
  2(a)(iii) "electron pair arrange" -> "electron pairs arrange";
  2(b)(ii) "require" -> "requires";  4(a) "seal tube" -> "sealed tube";  5(d)(iii) "a electron-withdrawing" -> "an", ", ," -> ",";
  6(a)(v) "shift to the right" -> "shifts", "favoring" -> "favouring"; E-theta / E-o printed as the standard-state sign.
SCHOOL ERRORS CORRECTED (flagged to the user to rule):
  2(b)(ii) "MgNO3" / "ZnNO3" -> Mg(NO3)2 / Zn(NO3)2;
  6(a)(iv) [R] and 6(a)(v) eqn 1: "Cu2+ + e- -> Cu+ + e-" (an extra e- on the right) -> "Cu2+ + e- <=> Cu+";
  6(a)(i) the working table uses N 11.6 (question: 11.5) -> 11.5, mole 11.5/14.0 = 0.821 (formula unchanged, CuSCN).
Left as printed (user ruled 2026-12-04: "any value below 120 is ok"): 2(a)(iii) "NO2- has an angle of 118°".
Checked: 3(a)(ii) Kp = 2.492 x 10^13 Pa^2; 5(e)(i) 150.2; 6(a)(ii) 2.449 g, 90.0%, 10.0%; 6(a)(v) 1.29; 2(c)(iii)(II) x = 0.75.
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "NJC_H2_P2", 2024
M = "−"
def sub(s): return "<sub>%s</sub>" % s
def sup(s): return "<sup>%s</sup>" % s
def i(s): return "<i>%s</i>" % s
def b(s): return "<b>%s</b>" % s
def u(s): return "<u>%s</u>" % s
L = '<i class="el">l</i>'
CL = "C" + L
def frac(n, d): return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (n, d)
def A(t): return '<span class="ans">%s</span>' % t
def N(t): return '<p class="mark-note">%s</p>' % t
def P(*parts): return "<p>%s</p>" % "".join(parts)
def TBL(*rows): return '<table class="cmp">%s</table>' % "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)
def _tidy(h):
    h = re.sub(r"<p>\s*</p>", "", h)
    return "\n".join(l for l in h.split("\n") if l.strip())
def PART(label, *blocks): return ('<div class="part"><span class="lab">%s</span><div class="body">%s</div></div>'
                                  % (label, _tidy("\n".join(blocks))))
STD = sup('<span class="pl-sym">⦵</span>')
EO = lambda s: i("E") + STD + s
OR = P(A("OR"))
H2O = "H" + sub(2) + "O"
NO3 = "NO" + sub(3) + sup(M)
NO2 = "NO" + sub(2) + sup(M)
BECL2 = "Be" + CL + sub(2)
ALCL3 = "A" + L + CL + sub(3)
SO42 = "SO" + sub(4) + sup("2" + M)
CU2 = "Cu" + sup("2+"); CU1 = "Cu" + sup("+")
EM = "e" + sup(M)
MDM = "mol dm" + sup(M + "3")
def T(m, e): return "%s × 10%s" % (m, sup(str(e).replace("-", M)))
def pp(s): return i("p") + sub(s)          # partial pressure symbol

ASSETS = []
def _path(qn, slot): return "%s_Q%d_ans-%s_%d.png" % (PFX, qn, slot, YEAR)
def IMG(qn, slot):
    ASSETS.append((qn, slot))
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % _path(qn, slot)

W = {}
# ------------------------------------------------------------------ Q1
W[1] = [
 PART("(a)(i)",
      P(A("Element " + b("A") + " is arsenic. There is a large difference between the 5th and 6th ionisation energies of " + b("A") +
          ". The 6th electron is from an inner electronic shell. " + b("A") + " has 5 valence electrons, hence it is from Group 15."))),
 PART("(a)(ii)",
      P(A("The element to the right is selenium. The 1st ionisation energy of Se involves the removal of a paired 4p electron, which "
          "experiences inter-electronic repulsion. Less energy is needed to remove the electron from Se than the unpaired 4p electron in " +
          b("A") + ". Hence, the IE of Se is lower."))),
 PART("(b)(i)", P(A("2-chloro-3-hydroxypropanal"))),
 PART("(b)(ii)", P(A("Ethanolic KOH and heat"))),
 PART("(b)(iii)", P(A("Cis-trans isomerism"))),
 PART("(b)(iv)",
      IMG(1, "biv"),
      P(A("The " + i("cis") + " isomer is favoured due to the intramolecular hydrogen bonding that stabilises the " + i("cis") + " isomer."))),
]

# ------------------------------------------------------------------ Q2
W[2] = [
 PART("(a)(i)",
      P(A("If the model is correct, there should be 1 shorter bond (N=O) and 2 longer bonds (N−O) in " + NO3 +
          ". However, there is only one N−O bond length in " + NO3 + " in Table 2.2."))),
 PART("(a)(ii)",
      P(A("One s and two p orbitals mix to give 3 degenerate sp" + sup(2) + " orbitals in N. The " + b("sp" + sup(2) +
          " hybridised orbital of N") + " undergoes " + b("head-on overlap") + " with the " + b("p/sp" + sup(2) + " orbitals of each O") +
          " to form the " + b("sigma bond") + ". The " + b("p orbitals of N") + " undergo " + b("continuous p orbital sideways overlap") +
          " with the O atoms, resulting in delocalisation of pi electrons / a resonance structure with a " + b("partial N−O double bond") +
          ".")),
      N("1 mark: mixing of correct orbitals"),
      N("½ mark: correct orbitals identified for head-on overlap"),
      N("½ mark: correct orbitals identified for sideways overlap"),
      N("½ mark: correct overlap leading to sigma bond"),
      N("½ mark: correct explanation of equal bond length")),
 PART("(a)(iii)",
      P(A("VSEPR states that electron pairs " + b("arrange themselves as far apart as possible to minimise inter-electronic repulsion") +
          ". However, since " + b("lone pair–bond pair repulsion is stronger than bond pair–bond pair repulsion") + ", the bond angle in " +
          NO2 + " is smaller than that in " + NO3 + ".")),
      P(A("(" + NO3 + " has an angle of 120° while " + NO2 + " has an angle of 118°.)"))),
 PART("(b)(i)",
      P(A("2Mg(NO" + sub(3) + ")" + sub(2) + "(s) → 2MgO(s) + O" + sub(2) + "(g) + 4NO" + sub(2) + "(g)"))),
 PART("(b)(ii)",
      P(A("Zn" + sup("2+") + ": 0.074 nm")),
      P(A("Mg" + sup("2+") + ": 0.065 nm")),
      P(A("Mg" + sup("2+") + " has a higher " + frac("charge", "size") + " ratio and has a higher polarising power. It can polarise and "
          "weaken the N−O bond in " + NO3 + " to a greater extent. As such, Mg(NO" + sub(3) + ")" + sub(2) + " is less thermally stable "
          "and requires a lower decomposition temperature as compared to Zn(NO" + sub(3) + ")" + sub(2) + ".")),
      N("1 mark for quoting the data")),
 PART("(c)(i)",
      IMG(2, "ci"),
      N("Similar to " + ALCL3 + ", " + BECL2 + " is a covalent molecule.")),
 PART("(c)(ii)",
      P(A(BECL2 + "(s) + 2" + H2O + "(" + L + ") → Be(OH)" + sub(2) + "(s) + 2H" + CL + "(g)")),
      N("Similar to the reaction of " + ALCL3 + " with limited water.")),
 PART("(c)(iii)(I)", IMG(2, "ciiiI")),
 PART("(c)(iii)(II)",
      P(A("100 = 80" + i("x") + " + 160(1 − " + i("x") + ")")),
      P(A(i("x") + " = 0.75 and 1 − " + i("x") + " = 0.25")),
      P(A("Composition is 75% " + BECL2 + " and 25% " + b("Y") + "."))),
 PART("(d)",
      P(A(b("A") + ": Mg(OH)" + sub(2))),
      P(A(b("B") + ": [A" + L + "(OH)" + sub(4) + "]" + sup(M))),
      P(A(b("C") + ": A" + L + "(OH)" + sub(3))),
      N("3 correct: 2 marks; 2 correct: 1 mark; 1 correct: ½ mark")),
 PART("(e)(i)",
      P(A("Step " + b("I") + ": nucleophilic addition")),
      P(A("Step " + b("II") + ": hydrolysis or acid–base reaction"))),
 PART("(e)(ii)", IMG(2, "eii")),
 PART("(e)(iii)",
      P(A("The nucleophile " + sup(M) + "CH" + sub(2) + "CH" + sub(3) + " can attack the trigonal planar ethanal from the top and bottom "
          "of the plane in step " + b("I") + " with equal probability, resulting in a racemic mixture."))),
 PART("(e)(iv)", IMG(2, "eiv")),
]

# ------------------------------------------------------------------ Q3
W[3] = [
 PART("(a)(i)",
      P(A(i("K") + sub("p") + " = " + frac("(" + pp("H" + sub(2)) + ")" + sup(3) + "(" + pp("C" + sub(2) + "H" + sub(2)) + ")",
                                         "(" + pp("CH" + sub(4)) + ")" + sup(2))))),
 PART("(a)(ii)",
      TBL(["", "2CH" + sub(4), "⇌", "C" + sub(2) + "H" + sub(2), "+ 3H" + sub(2)],
          ["I / mol", "1.20", "", "0", "0"],
          ["C / mol", M + "0.84", "", "+(0.5)(0.84)", "+(1.5)(0.84)"],
          ["E / mol", "0.36", "", "0.42", "1.26"]),
      P(A("Total amount of gas = 0.36 + 0.42 + 1.26 = 2.04 mol")),
      P(A(pp("CH" + sub(4)) + " = " + frac("0.36", "2.04") + "(" + T("4.0", 6) + ") = " + T("0.706", 6) + " Pa")),
      P(A(pp("C" + sub(2) + "H" + sub(2)) + " = " + frac("0.42", "2.04") + "(" + T("4.0", 6) + ") = " + T("0.8235", 6) + " Pa")),
      P(A(pp("H" + sub(2)) + " = " + frac("1.26", "2.04") + "(" + T("4.0", 6) + ") = " + T("2.471", 6) + " Pa")),
      P(A(i("K") + sub("p") + " = " + frac("(" + T("2.471", 6) + ")" + sup(3) + "(" + T("0.8235", 6) + ")",
                                         "(" + T("0.706", 6) + ")" + sup(2)) + " = " + T("2.492", 13) + " Pa" + sup(2))),
      N("1 mark for the ICE table in mol"),
      N("1 mark for the partial pressure of each gas correctly calculated"),
      N("1 mark for the correct " + i("K") + sub("p")),
      N("(−½) for wrong / missing units of " + i("K") + sub("p"))),
 PART("(a)(iii)",
      P(A("Since Δ" + i("H") + " &gt; 0 and Δ" + i("S") + " &gt; 0 (increased number of moles of gas), for Δ" + i("G") + " &lt; 0, " +
          i("T") + " has to be high for |" + i("T") + "Δ" + i("S") + "| &gt; |Δ" + i("H") + "|.")),
      N("1 mark for the explanation"),
      N("1 mark for the correct " + i("T") + " (high)")),
]

# ------------------------------------------------------------------ Q4
W[4] = [
 PART("(a)",
      P(A("compound " + b("R") + ":")), IMG(4, "a"),
      P(A("compound " + b("S") + ":")), IMG(4, "a2"),
      TBL([b("step"), b("reagents and conditions")],
          [b("1"), A("H" + sub(2) + ", Ni, heat / H" + sub(2) + ", Pt, rt / LiA" + L + "H" + sub(4) + " in dry ether")],
          [b("2"), A("anhydrous PC" + L + sub(3) + " / PC" + L + sub(5) + " / SOC" + L + sub(2))],
          [b("3"), A("excess CH" + sub(3) + "NH" + sub(2) + ", heat in a sealed tube")]),
      N("1 mark for each of compounds " + b("R") + " and " + b("S") + "; 1 mark for each step")),
 PART("(b)",
      P(A("Reagent and condition: Na" + sub(2) + "CO" + sub(3) + "(aq)")),
      P(A("Observation: compound " + b("X") + ": effervescence; compound " + b("Y") + ": no effervescence")),
      OR,
      P(A("Reagent and condition: K" + sub(2) + "Cr" + sub(2) + "O" + sub(7) + ", dilute H" + sub(2) + "SO" + sub(4) + ", heat")),
      P(A("Observation: compound " + b("X") + ": orange solution remains; compound " + b("Y") + ": orange solution turns green")),
      N("1 mark for both correct observations"),
      N("Note: hot acidified KMnO" + sub(4) + " will lead to side-chain oxidation for both.")),
]

# ------------------------------------------------------------------ Q5
W[5] = [
 PART("(a)(i)",
      P(A("Electrophile / Lewis acid")),
      N("Catalyst not accepted, as the question looks only at Step 1.")),
 PART("(a)(ii)",
      P(A("Optical isomerism / enantiomerism")),
      IMG(5, "aii"),
      N("1 mark for both isomers")),
 PART("(b)(i)", IMG(5, "bi")),
 PART("(b)(ii)",
      P(A(b("K") + " is formed through a " + u("tertiary carbocation") + " which has " + u("more electron-donating alkyl groups") +
          " than the primary carbocation intermediate of " + b("L") + ". Hence, " +
          u("the positive charge is dispersed to a larger extent for the tertiary carbocation") + " and it is " +
          u("formed preferentially") + ".")),
      N("½ mark for each underlined point")),
 PART("(c)", IMG(5, "c")),
 PART("(d)(i)", P(A("Electrophilic substitution"))),
 PART("(d)(ii)",
      P(A(b("Water") + " contains lone pairs of electrons that will " + u("react with / destroy the " + ALCL3 + " catalyst") + "."))),
 PART("(d)(iii)",
      P(A("Order: " + b("C, A, B")) + " (increasing reactivity)"),
      P(A(b("B") + " has one more electron-donating alkyl group than " + b("A") + ". The " + u("electron density") +
          " in the benzene ring is " + u("increased to a larger extent") + " in " + b("B") + " than in " + b("A") +
          ", making it more reactive towards an electrophile.")),
      P(A(b("C") + " has an " + u("electron-withdrawing nitro group") + " which " + u("reduces electron density") +
          " on the benzene ring, making it less reactive towards an electrophile."))),
 PART("(e)(i)",
      P(A(T("4.0", 3) + " cm" + sup(3) + " = " + T("4.0", -3) + " m" + sup(3))),
      P(A(i("pV") + " = " + i("nRT") + " = " + frac(i("m"), i("M")) + i("RT"))),
      P(A(i("M") + " = " + frac(i("mRT"), i("pV")) + " = " +
          frac("5.00 × 8.31 × (450 + 273)", "(" + T("50", 3) + ")(" + T("4.0", -3) + ")"))),
      P(A("= 150.2 g mol" + sup(M + "1")))),
 PART("(e)(ii)",
      P(A("This is due to the significant instantaneous dipole–induced dipole interactions between the molecules that cause the " +
          i("p") + " value to be smaller than expected, leading to a larger calculated molar mass."))),
]

# ------------------------------------------------------------------ Q6
W[6] = [
 PART("(a)(i)",
      TBL(["Element", "Cu", "S", "C", "N"],
          ["Composition by mass", "52.2", "26.4", "9.9", "11.5"],
          [i("A") + sub("r"), "63.5", "32.1", "12.0", "14.0"],
          ["Mole", "0.8220", "0.8224", "0.825", "0.821"],
          ["Mole ratio", "1", "1", "1", "1"]),
      P(A("Empirical formula = CuSCN"))),
 PART("(a)(ii)",
      P(A("Molar mass of CuSCN = 63.5 + 32.1 + 12.0 + 14.0 = 121.6 g mol" + sup(M + "1"))),
      P(A("Amount of copper in brass = amount of " + CU1 + " in CuSCN = " + frac("4.69", "121.6") + " = " + T("3.857", -2) + " mol")),
      P(A("Mass of copper in brass = " + T("3.857", -2) + " × 63.5 = 2.449 g")),
      P(A("Percentage by mass of copper in brass = " + frac("2.449", "2.72") + " × 100% = 90.0%")),
      P(A("Percentage by mass of zinc in brass = 100 − 90.0 = 10.0%")),
      P(A("Since the percentage by mass of zinc in brass is between 5% and 11%, the brass is a gilding metal.")),
      N("The last mark is awarded with error carried forward.")),
 PART("(a)(iii)",
      P(A("In " + b("C") + ", copper has a +1 oxidation state. " + CU1 + ": [Ar]3d" + sup(10))),
      P(A(u("Since the 3d subshell is fully occupied") + ", " + u("no d-d transition") + " can take place.")),
      P(A(u("Wavelength of light from the visible light spectrum is not absorbed") + ", thus " + b("C") + " appears white.")),
      N("½ mark each: +1 oxidation state; fully occupied 3d subshell; no d-d transition; no visible light absorbed")),
 PART("(a)(iv)",
      P(A(b("(I)") + " 2" + CU2 + "(aq) + SO" + sub(2) + "(g) + 2" + H2O + "(" + L + ") → 2" + CU1 + "(aq) + " + SO42 + "(aq) + 4H" +
          sup("+") + "(aq)")),
      P(A(b("(II)") + " [O]&emsp;SO" + sub(2) + " + 2" + H2O + " → " + SO42 + " + 4H" + sup("+") + " + 2" + EM + "&emsp;" +
          EO("(" + SO42 + "/SO" + sub(2) + ")") + " = +0.17 V")),
      P(A("[R]&emsp;" + CU2 + " + " + EM + " ⇌ " + CU1 + "&emsp;" + EO("(" + CU2 + "/" + CU1 + ")") + " = +0.15 V")),
      P(A(EO(sub("cell")) + " = +0.15 − 0.17 = −0.02 V")),
      P(A(b("Since " + EO(sub("cell")) + " &lt; 0, the reaction is not spontaneous and hence does not take place."))),
      N("1 mark for the equation; 1 mark for both the calculation and the explanation of the sign of " + EO(sub("cell")))),
 PART("(a)(v)",
      P(A("Mass of Cu in brass " + b("A") + " = 2.72 × 0.90 = 2.448 g")),
      P(A("[" + CU2 + "] in solution " + b("B") + " = " + frac("2.448", "63.5") + " ÷ " + frac("30", "1000") + " = 1.29 " + MDM)),
      P(A("Eqn 1: " + CU2 + " + " + EM + " ⇌ " + CU1 + "&emsp;" + EO("(" + CU2 + "/" + CU1 + ")") + " = +0.15 V")),
      P(A("As [" + CU2 + "(aq)] is above 1 " + MDM + ", the " + u("position of equilibrium") + " in eqn 1 " +
          u("shifts to the right") + ", favouring reduction, and " + u(i("E") + "(" + CU2 + "/" + CU1 + ") becomes more positive than +0.15 V") +
          ".")),
      P(A("Since " + i("E") + sub("cell") + " = " + i("E") + "(" + CU2 + "/" + CU1 + ") − " + EO("(" + SO42 + "/SO" + sub(2) + ")") + ", " +
          u(i("E") + sub("cell") + " becomes positive") + " and the reaction is " + u("spontaneous") + ".")),
      N("½ mark each: [" + CU2 + "] = 1.29 " + MDM + "; equilibrium shifts right; " + i("E") + "(" + CU2 + "/" + CU1 +
        ") more positive; " + i("E") + sub("cell") + " positive")),
 PART("(b)(i)",
      IMG(6, "bi"),
      N("1 mark for ionic bonding"),
      N("1 mark for the correct dot-and-cross diagram of SCN" + sup(M))),
 PART("(b)(ii)",
      IMG(6, "bii"),
      N("1 mark for the correct orientation and the correct shape")),
 PART("(b)(iii)",
      P(A("Type of reaction: ligand exchange reaction")),
      P(A("Equation: [Fe(" + H2O + ")" + sub(6) + "]" + sup("3+") + "(aq) + SCN" + sup(M) + "(aq) ⇌ [Fe(SCN)(" + H2O + ")" + sub(5) + "]" +
          sup("2+") + "(aq) + " + H2O + "(" + L + ")"))),
 PART("(b)(iv)",
      P(A(u("Different ligands") + " attached to the Fe" + sup("3+") + " ion cause " +
          u("different degrees of repulsion between the lone pair electrons of the ligands and the electrons in the 3d orbitals") + ", " +
          u("splitting") + " the " + u("degenerate 3d orbitals") + " into " + u("two energy levels differently") + ", giving rise to " +
          u("different energy gaps") + ". This results in " + u("light of different wavelengths, with energy equal to the energy gap") +
          " being absorbed, and hence a " + u("different complementary colour") + " is observed.")),
      N("½ mark for each of four points")),
]

out = {}
for qn in sorted(W):
    h = '<div class="worked-solution">' + "\n".join(W[qn]) + "</div>"
    txt = re.sub(r"<[^>]+>", "", h)
    assert not re.search(r"\[\d+\]|\[½\]", txt), (qn, re.findall(r".{20}\[\d.{10}", txt))
    assert "√" not in h and "%%" not in h
    out[str(qn)] = h

qs = {r["question_number"]: r for r in json.loads((QDIR / "questions.json").read_text())}
for qn in sorted(W):
    want = []
    for blk in qs[qn]["content_html"].split('<div class="qpart">')[1:]:
        m = re.match(r'<span class="pl">([^<]*)</span>', blk)
        body = blk[:blk.index('</div>\n') if '</div>\n' in blk else len(blk)]
        if 'class="mk"' in body: want.append(m.group(1))
    have = re.findall(r'<span class="lab">([^<]*)</span>', out[str(qn)])
    assert want == have, (qn, want, have)

assets, seen = [], {}
for qn, slot in ASSETS:
    seen[qn] = seen.get(qn, 0) + 1
    assets.append({"question": qn, "slot": "ans-" + slot, "path": _path(qn, slot), "offset": seen[qn]})
(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(assets, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "worked solutions,", sum(h.count('class="lab"') for h in out.values()), "parts,", len(assets), "answer assets")
for a in assets: print("  Q%d %-10s offset %d  %s" % (a["question"], a["slot"], a["offset"], a["path"]))
