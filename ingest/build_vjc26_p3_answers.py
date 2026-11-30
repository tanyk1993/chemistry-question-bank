"""Hand transcription of the VJC 2026 H2 Prelim Paper 3 (9476/03) suggested answers -> worked_solutions.json +
answer_assets.json (feeds gen_answers_migration.py --type structured).

Source: the school's Word file / Word-exported PDF "Ans" (question paper with the mark scheme overlaid: answers in blue, marking
notes in red; underlining marks the keywords). Text is typed from the page images; the 11 drawn answers are snipped from the PDF by
crop_vjc26_p3_answers.py. The question text is NOT touched here (build_vjc26_p3.py).

Run from the repo root:
    python3 ingest/build_vjc26_p3_answers.py <outdir> <questions_dir>
(<questions_dir> = the folder holding questions.json from build_vjc26_p3.py; the worked-solution labels must be exactly the question
parts that carry a mark badge.)

Conventions (claude/style-guide.md SS6): div.worked-solution > div.part > (span.lab + div.body); answers in span.ans with <u> on the
school's underlined keywords; marking notes in span.note; figures are bare img.ws-fig[data-asset]
(VJC_H2_P3_Q<n>_ans-<slot>_2026.png); tables are table.cmp; the school's bullets are plain paragraphs. Dropped: the [n] marks.
Red MARKING notes ("1 mark each...", "Accept HCl(aq), heat", "1m for both") are kept as span.note. No DBQ tags on P3 (P2 only).

Drawn answers (snipped, ans-* assets, 11): Q2(c)(ii), (d)(i), (d)(ii), (d)(iv); Q3(b)(iii), (c)(i), (c)(iii), (c)(v);
Q4(b)(i) (energy cycle), (c)(ii); Q5(a)(ii).

Typographic normalisation (declared; veto-able): hyphen for the school's en-dash-as-hyphen in words ("inter-electronic", "electron-donating",
"cis-trans", "bromo-2,2-dimethylpropan-1-ol" keeps its hyphens); exponents use U+2212; element l is the house italic l; the school's
"Eo" / "DGo" are typed with the standard-state sign. The "o" in "°C" is the degree sign.
Left exactly as the school wrote (NOT changed; flagged to the user): Q5(b)(v) "overall third order" (the rate equation is overall fourth
order; it reads as the order in the conditions of experiment 3, with [IO3-] in large excess); Q2(d)(iii) "at least 100 repeat units";
Q5(b)(i) "each ion gains 5 electrons to form I2" (per I atom, 5 electrons for IO3- -> 1/2 I2).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "VJC_H2_P3", 2026
M = "−"
def sub(s): return "<sub>%s</sub>" % s
def sup(s): return "<sup>%s</sup>" % s
def i(s): return "<i>%s</i>" % s
def b(s): return "<b>%s</b>" % s
def u(s): return "<u>%s</u>" % s
def sr(s): return '<span class="sr">%s</span>' % s
L = '<i class="el">l</i>'
CL = "C" + L
def frac(n, d): return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (n, d)
def A(t): return '<span class="ans">%s</span>' % t
def N(t): return '<span class="note">%s</span>' % t
def P(*parts): return "<p>%s</p>" % "".join(parts)
def C(*parts): return '<p class="c">%s</p>' % "".join(parts)
NB = "&nbsp;"
def nbsp(h):
    """Bind a value to its unit so a line never breaks between them (same rule as build_vjc26_p3.py)."""
    h = re.sub(r"(\d) (?=(?:°C|K\b|g\b|kg\b|kPa\b|bar\b|atm\b|cm<sup>|dm<sup>|mol\b|kJ\b|J\b|nm\b|V\b|h\b|s\b|C\b|min\b))", r"\1" + NB, h)
    h = re.sub(r"\b(mol|kJ|kg|J) (?=(?:dm|mol|kg|K)\b)", r"\1" + NB, h)
    h = re.sub(r"</sup> (?=(?:atm|dm|mol|K|s)\b)", "</sup>" + NB, h)
    h = re.sub(r"</sup> (?=(?:K|s)<sup>)", "</sup>" + NB, h)
    h = re.sub(r"(\d) × (?=10)", r"\1" + NB + "×" + NB, h)
    return h
def _tidy(h):
    h = re.sub(r"<p>\s*</p>", "", h)
    return "\n".join(l for l in h.split("\n") if l.strip())
def PART(label, *blocks): return ('<div class="part"><span class="lab">%s</span><div class="body">%s</div></div>'
                                  % (label, _tidy(nbsp("\n".join(blocks)))))
def th(s): return "<th>%s</th>" % s
def td(s): return "<td>%s</td>" % s
def tr(*c): return "<tr>%s</tr>" % "".join(c)
def table(*rows): return '<table class="cmp">%s</table>' % "".join(rows)
ARROW = " → "
EQ = " ⇌ "
MDM = "mol dm" + sup(M + "3")
STD = sup('<span class="pl-sym">⦵</span>')
ESTD = i("E") + STD
DEL = "Δ"
EMINUS = "e" + sup(M)
H2O = "H" + sub(2) + "O"
CO2 = "CO" + sub(2)
HP = "H" + sup("+")
IO3 = sr("I") + "O" + sub(3) + sup(M)
I2 = sr("I") + sub(2)
CRO4 = "CrO" + sub(4) + sup("2" + M)
CR2O7 = "Cr" + sub(2) + "O" + sub(7) + sup("2" + M)

ASSETS = []     # (question, slot) in per-question DOM order
def _path(qn, slot): return "%s_Q%d_ans-%s_%d.png" % (PFX, qn, slot, YEAR)
def IMG(qn, slot):
    ASSETS.append((qn, slot))
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % _path(qn, slot)

W = {}
# ------------------------------------------------------------------ Q1
W[1] = [
 PART("(a)(i)",
      P(A(u("nuclear charge increases") + " (due to increasing number of protons) while " + u("shielding effect is relatively constant") +
          " (same number of inner shell electrons), so " + u("effective nuclear charge increases.") + " Hence, valence electrons are " +
          u("more strongly attracted") + " to the nucleus and " + u("more energy") + " is required to remove them, so first ionisation energy (I.E.) " +
          u("increases."))),
      P(A("Sulfur has a " + u("lower") + " first I.E. than phosphorus because the electron removed from S is a " + u("paired 3p electron") +
          " which experiences " + u("inter-electronic repulsion,") + " hence less energy is needed to remove it than an unpaired 3p electron removed in P."))),
 PART("(a)(ii)",
      P(A("Si has a " + u("giant molecular structure.") + " Phosphorus and sulfur have " + u("simple molecular structures."))),
      P(A("Si has the " + u("highest") + " melting point as a " + u("large amount of energy") + " is required to overcome the " +
          u("network of strong covalent bonds."))),
      P(A("Phosphorus and sulfur have " + u("lower") + " melting points due to " + u("weak instantaneous dipole-induced dipole (id-id) interactions") +
          " between molecules, requiring " + u("much less energy") + " to overcome. Melting point of S" + sub(8) + " &gt; P" + sub(4) +
          " because S" + sub(8) + " molecules have " + u("more electrons") + " leading to a more polarisable electron cloud and " + u("stronger") +
          " id-id interactions."))),
 PART("(b)(i)",
      P(A("Volume of gas particles should be " + u("zero (or negligible) relative to the volume of the container."))),
      P(A("There should be " + u("no (or negligible) intermolecular forces of attraction") + " between gas particles."))),
 PART("(b)(ii)",
      P(A(i("pV") + " = " + i("nRT") + " = " + frac(i("m"), i("M")) + i("RT"))),
      P(A(i("M") + " = " + frac(i("mRT"), i("pV")))),
      P(A("= " + frac("1.92 × 8.31 × (25 + 273)", "1.0 × 10" + sup("5") + " × 594 × 10" + sup(M + "6")))),
      P(A("= 80.0 g mol" + sup(M + "1"))),
      P(A("The gaseous oxide should have a simple molecular structure.")),
      P(A("Possible oxides are P" + sub(4) + "O" + sub(10) + ", SO" + sub(2) + " or SO" + sub(3) + ".")),
      P(A("Relative molecular mass of SO" + sub(3) + " = 32.1 + 16.0 × 3 = 80.1")),
      P(A("Hence, X is sulfur (OR S)."))),
 PART("(c)(i)",
      P(A("In the " + u("presence of ligands,") + " the degenerate 3d orbitals are " + u("split into two different energy levels") + " (d orbital splitting).")),
      P(A("A 3d electron from the orbital at the " + u("lower") + " energy level is " + u("promoted") + " to the orbital at the " + u("higher") +
          " energy level by " + u("absorbing visible light") + " (d-d transition). The " + u("colour observed") + " is " +
          u("complementary to the colour absorbed.")))),
 PART("(c)(ii)",
      P(A("Cu in [Cu" + CL + sub(2) + "]" + sup(M) + " has oxidation state +1 with " + u("3d" + sup("10") + " electronic configuration") +
          " (or fully filled 3d subshell). All the 3d orbitals are fully filled and " + u("d–d transition cannot occur.") +
          " Hence, [Cu" + CL + sub(2) + "]" + sup(M) + " is a colourless solution."))),
 PART("(d)(i)",
      P(A(i("K") + sub("sp") + " = [Ba" + sup("2+") + "][" + CRO4 + "]"))),
 PART("(d)(ii)",
      P(A("Let the solubility of BaCrO" + sub(4) + " in the resulting solution be " + i("s") + " " + MDM + ".")),
      P(A("[Ba" + sup("2+") + "] = (" + i("s") + " + 0.500) = 0.500 " + MDM + " since " + i("s") + " &lt;&lt; 0.500")),
      P(A("[" + CRO4 + "] = " + i("s") + " " + MDM)),
      P(A(i("K") + sub("sp") + " = [Ba" + sup("2+") + "][" + CRO4 + "]")),
      P(A("1.17 × 10" + sup(M + "10") + " = (0.500)" + i("s"))),
      P(A("[" + CRO4 + "] = " + i("s") + " = 2.34 × 10" + sup(M + "10") + " " + MDM))),
 PART("(d)(iii)",
      P(A("Addition of NaOH(aq) to acidified " + CR2O7 + " neutralises " + HP + " ions and " + u("lowers the concentration of " + HP + ".") +
          " By Le Chatelier’s Principle, equilibrium position 1.1 shifts to the " + u("left") + " to form more " + CRO4 + ".")),
      P(A("Hence, solution changes colour from " + u("orange to yellow.")))),
 PART("(e)(i)",
      P(A(CR2O7 + " + 3H" + sub(2) + "O" + sub(2) + " + 8" + HP + ARROW + "2Cr" + sup("3+") + " + 7" + H2O + " + 3O" + sub(2)))),
 PART("(e)(ii)",
      P(A("Cr" + sup("3+") + " + 3OH" + sup(M) + ARROW + "Cr(OH)" + sub(3)))),
 PART("(e)(iii)",
      P(A("Acid-base reaction OR ligand-exchange reaction"))),
]
# ------------------------------------------------------------------ Q2
W[2] = [
 PART("(a)(i)", P(A("Nitrile, alkene, amide and secondary alcohol"))),
 PART("(a)(ii)", P(A("2" + sup("3") + " = 8"))),
 PART("(a)(iii)",
      P(A("Different stereoisomers interact differently with " + u("chiral biological receptors or enzymes,") +
          " resulting in different biological properties."))),
 PART("(b)",
      P(A("Ethylamine is " + u("more basic") + " than ethanamide.")),
      P(A("The " + u("alkyl") + " group in ethylamine exerts an " + u("electron-donating inductive effect") + " and causes the " + u("lone pair") +
          " of electrons on the nitrogen atom to be " + u("more available") + " for donation to " + u("an acid."))),
      P(A("Ethanamide is " + u("not basic") + " as the " + u("lone pair") + " of electrons on the nitrogen atom is " +
          u("delocalised into the π electron cloud of the adjacent –C=O group,") + " making the lone pair of electrons on the nitrogen atom " +
          u("unavailable") + " for donation to an acid."))),
 PART("(c)(i)",
      P(A("The " + u("lone pair") + " of electrons on the nitrogen atom in phenylamine is " + u("delocalised into the benzene ring,") + " " +
          u("increasing the electron density") + " of the ring. Hence, the " + u("benzene ring is more susceptible to electrophilic attack") +
          " by Br" + sub(2) + ", allowing the reaction to occur readily."))),
 PART("(c)(ii)", IMG(2, "cii")),
 PART("(d)(i)", IMG(2, "di")),
 PART("(d)(ii)", IMG(2, "dii")),
 PART("(d)(iii)",
      P(A("Polymer is a " + u("macromolecule") + " built up from " + u("monomers,") + " with " + u("average relative molecular mass of at least 1000") +
          " or " + u("at least 100 repeat units.")))),
 PART("(d)(iv)", IMG(2, "div")),
 PART("(d)(v)",
      P(A("The polymer undergoes " + u("hydrolysis") + " of its " + u("ester linkages") + " and is " + u("biodegradable,") +
          " so surgical stitches do not need to be removed after the wound has healed."))),
]
# ------------------------------------------------------------------ Q3
CCL = "C–" + CL
W[3] = [
 PART("(a)",
      P(A("Chlorobenzene is " + u("less reactive") + " than chloroethane when reacted with NaOH(aq).")),
      P(A("In chlorobenzene, the p orbital of " + CL + " atom overlaps with the p orbitals of the C atoms in the benzene ring, causing the " +
          u("delocalisation of the lone pair of electrons on " + CL + " into the benzene ring.") + " This confers " +
          u("partial double bond character in the " + CCL + " bond,") + " which makes the " + u(CCL + " bond stronger") + " and " +
          u("cleavage of the " + CCL + " bond more difficult."))),
      P(A("The benzene ring also poses " + u("steric hindrance,") + " making it " +
          u("difficult for the nucleophile to approach the electron deficient carbon") + " from the opposite side of the " + CCL + " bond."))),
 PART("(b)(i)",
      P(A("In alkenes, cis–trans isomerism arises from the " + u("restricted rotation about the C=C bond") + " due to the presence of π bond. " +
          u("Each carbon atom of the C=C bond is bonded to two different atoms / groups / substituents.")))),
 PART("(b)(ii)", P(A("Elimination"))),
 PART("(b)(iii)",
      P(A("Ester B undergoes hydrolysis with hot HC" + L + "(aq) to give C with the same number of carbon atoms. Hence, B is a cyclic ester.")),
      IMG(3, "biii"),
      P(N("1 mark each for structures A – F."))),
 PART("(c)(i)", IMG(3, "ci"), P(N("1m each"))),
 PART("(c)(ii)",
      P(A("step 1: K" + sub(2) + "Cr" + sub(2) + "O" + sub(7) + "(aq), H" + sub(2) + "SO" + sub(4) + "(aq), heat with distillation")),
      P(A("step 2: KCN in ethanol, heat")),
      P(A("step 3: HCN(aq), KCN(aq) catalyst")),
      P(A("step 4: H" + sub(2) + "SO" + sub(4) + "(aq), heat"), " ", N("[Accept HC" + L + "(aq), heat]"))),
 PART("(c)(iii)", IMG(3, "ciii")),
 PART("(c)(iv)",
      P(A("Add " + u("NaOH(aq)") + " to each compound and " + u("heat.") + " Then add " + u("excess HNO" + sub(3) + "(aq)") + ", followed by " +
          u("AgNO" + sub(3) + "(aq).") + " Finally, add " + u("excess NH" + sub(3) + "(aq)."))),
      P(A("Expected observations:")),
      P(A("HOCH" + sub(2) + "CH" + sub(2) + CL + " forms a " + u("white precipitate") + " of Ag" + CL + ", which is " +
          u("soluble in excess NH" + sub(3) + "(aq)") + " to give a colourless solution. 3-bromo-2,2-dimethylpropan-1-ol forms a " +
          u("pale cream precipitate") + " of AgBr, which is " + u("partially soluble in excess NH" + sub(3) + "(aq).")))),
 PART("(c)(v)", IMG(3, "cv")),
 PART("(c)(vi)",
      P(A("H" + sub(2) + " and J molecules become " + u("adsorbed") + " onto the active sites of the Ni catalyst surface by " +
          u("forming weak bonds/interactions.") + " This " + u("increases the surface concentration") + " of reactants and also " +
          u("weakens the covalent bonds") + " in the molecules, making them easier to break.")),
      P(A("Adjacent reactant molecules react to " + u("form new bonds") + " in the products. This reaction has a " + u("lower activation energy") +
          " than the uncatalysed reaction. The product molecules are " + u("desorbed") + " from the catalyst surface, and the process is repeated."))),
]
# ------------------------------------------------------------------ Q4
DH = DEL + i("H")
DG = DEL + i("G")
DS = DEL + i("S")
KJ = "kJ mol" + sup(M + "1")
W[4] = [
 PART("(a)(i)", P(A("Entropy is the measure of the degree of disorder in a system."))),
 PART("(a)(ii)", P(A("T" + sub(1) + ": melting")), P(A("T" + sub(2) + ": boiling")), P(N("1m for both"))),
 PART("(a)(iii)",
      P(A("Change in disorder from a liquid to a gas is much bigger than a solid to a liquid due to a " +
          u("significant increase in the volume occupied by the gas, more ways to arrange gas particles.")))),
 PART("(a)(iv)",
      P(A(DS + sub("r") + " = [2(27.3) + 3(213.8)] " + M + " [(87.4) + 3(197.8)] = +15.2 J K" + sup(M + "1") + " mol" + sup(M + "1"))),
      P(A(DH + sub("r") + " = " + DG + sub("r") + " + " + i("T") + DS + sub("r") + " = (" + M + "36.2) + (450 + 273)(15.2/1000) = " + M + "25.2 " + KJ)),
      P(A(DH + sub("r") + " = 3" + DH + sub("f") + "(" + CO2 + ") " + M + " [" + M + "824.2 + 3(" + M + "110.5)] = " + M + "25.2")),
      P(A(DH + sub("f") + "(" + CO2 + ") = " + M + "393.6 " + KJ))),
 PART("(a)(v)",
      P(A(DG + " = " + DH + " " + M + " " + i("T") + DS)),
      P(A("As temperature increases, " + M + i("T") + DS + " becomes more positive and thus " + DG + " will become less negative.")),
      P(A("The reaction becomes less spontaneous."))),
 PART("(b)(i)",
      IMG(4, "bi"),
      P(A(DH + sub("sol") + " = " + M + "(" + M + "2957) + [(" + M + "1926) + 2(" + M + "505)] = +21 " + KJ))),
 PART("(b)(ii)", P(A("anode: O" + sub(2) + "&emsp;&emsp;&emsp;cathode: Co"))),
 PART("(b)(iii)",
      P(A("Co" + sup("2+") + " + 2" + EMINUS + ARROW + "Co")),
      P(A("Amount of Co formed = 0.547 ÷ 58.9 = 0.00929 mol")),
      P(A("Amount of electrons = 2 × 0.00929 = 0.0186 mol")),
      P(A("Charge transferred = 0.0186 × 96500 = 1792 C")),
      P(A(i("t") + " = 1792 ÷ 0.50 = 3584 s = 59.7 min"))),
 PART("(c)(i)",
      P(A("CH" + sub(3) + "CO" + CL + " + " + H2O + ARROW + "CH" + sub(3) + "CO" + sub(2) + "H + H" + CL))),
 PART("(c)(ii)", IMG(4, "cii"), P(N("1 mark for each step"))),
 PART("(d)(i)",
      P(A("step 1: 2NO" + ARROW + "N" + sub(2) + "O" + sub(2))),
      P(A("step 2: N" + sub(2) + "O" + sub(2) + " + H" + sub(2) + ARROW + "N" + sub(2) + "O + " + H2O)),
      P(A("step 3: N" + sub(2) + "O + H" + sub(2) + ARROW + "N" + sub(2) + " + " + H2O)),
      P(N("1 mark for step 2 and step 3"))),
 PART("(d)(ii)",
      P(A("N" + sub(2) + "O is an intermediate. It is formed in step 2 and consumed in step 3."))),
]
# ------------------------------------------------------------------ Q5
KK = i("k")
W[5] = [
 PART("(a)(i)", P(A("(Bimolecular) nucleophilic substitution"))),
 PART("(a)(ii)",
      IMG(5, "aii"),
      P(N("1 mark for correct transition state structure and charge")),
      P(N("1 mark for correct dipole in the reactant and arrows")),
      P(N("1 mark for correct stereochemistry in reactants, transition states and products"))),
 PART("(b)(i)",
      P(A("The role of " + IO3 + " is an " + u("oxidising agent") + " as each ion " + u("gains 5 electrons") + " to form " + I2 + ".")),
      P(A("The role of " + sr("I") + sup(M) + " is a " + u("reducing agent") + " as each ion " + u("loses 1 electron") + " to form " + I2 + "."))),
 PART("(b)(ii)",
      P(A(KK + " = 0.0210 ÷ (0.500 × (1.00 × 10" + sup(M + "3") + ") × (0.100)" + sup("2") + ") = 4200")),
      P(A("mol" + sup(M + "3") + " dm" + sup("9") + " s" + sup(M + "1")))),
 PART("(b)(iii)",
      P(A("In experiment 1, [" + IO3 + "] and [" + HP + "] remains almost constant as they are used in large excess.")),
      P(A(i("t") + sub("½") + " = ln2 / " + KK + "′")),
      P(A("= ln2 / [(4200)(0.500)(0.100)" + sup("2") + "]")),
      P(A("= 0.0330 s"))),
 PART("(b)(iv)",
      P(A("In experiment 2, [" + HP + "] is doubled, since " + i("t") + sub("½") + " = ln2 / (" + KK + "[" + IO3 + "][" + HP + "]" + sup("2") + ")")),
      P(A(i("t") + sub("½") + " becomes one quarter of that in experiment 1."))),
 PART("(b)(v)",
      P(A("Concentration of " + HP + " is not used in large excess and its concentration changes over time. The reaction in experiment 3 has an overall third order and thus the half-life is not constant."))),
 PART("(c)(i)", P(A("Pt electrode"))),
 PART("(c)(ii)", P(A(ESTD + sub("cell") + " = (+1.19) " + M + " (+0.34) = +0.85 V"))),
 PART("(c)(iii)",
      P(A("2" + IO3 + "(aq) + 12" + HP + "(aq) + 5Cu(s)" + ARROW + I2 + "(aq) + 6" + H2O + "(l) + 5Cu" + sup("2+") + "(aq)"))),
 PART("(c)(iv)",
      P(A(DG + STD + " = " + M + i("nF") + ESTD + sub("cell"))),
      P(A("= " + M + "(10) × (96500) × (0.85)")),
      P(A("= " + M + "8.20 × 10" + sup("5") + " J mol" + sup(M + "1") + " = " + M + "820 " + KJ))),
 PART("(c)(v)",
      P(A(i("E") + sub("cell") + " is " + u("less positive") + " as " + u("[" + IO3 + "] is lower than 1.0 " + MDM + ".") + " Reduction of " + IO3 +
          " is less favoured and thus leading to a " + u("less positive " + i("E") + " for the reduction of " + IO3) + " and thus a less positive " +
          i("E") + sub("cell") + "."))),
 PART("(c)(vi)",
      P(A("When current flows, " + IO3 + " is reduced leading to a lower [" + IO3 + "].")),
      P(A("By Le Chatelier’s Principle, equilibrium position for Ni(" + IO3 + ")" + sub(2) + "(s)" + EQ + "Ni" + sup("2+") + "(aq) + 2" + IO3 +
          "(aq) shifts right, leading to a smaller mass of Ni(" + IO3 + ")" + sub(2) + " in the " + IO3 + "|" + I2 + " half-cell."))),
]

out = {}
for qn in sorted(W):
    h = '<div class="worked-solution">' + "\n".join(W[qn]) + "</div>"
    plain = re.sub(r"<[^>]+>", "", h)
    assert not re.search(r"\[\d+\]", plain), (qn, re.findall(r".{20}\[\d.{10}", plain))
    for bad in ('<sup>o</sup>', 'class="stk', '<sup>⦵</sup>'):
        assert bad not in h, (qn, bad)
    out[str(qn)] = h

# labels = the question parts that carry a mark badge (answerable parts)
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
