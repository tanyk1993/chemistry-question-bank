"""Hand transcription of the YIJC 2026 H2 Prelim Paper 3 (9476/03) worked solutions (31-page Word-exported PDF + docx twin; the
solutions are the question paper with the answers typed/drawn into bordered boxes: blue = answer, bold blue = the school's mark
keywords, red = [n] ticks and marking notes) -> worked_solutions.json + answer_assets.json (feeds gen_answers_migration.py
--type structured). The 23 drawn answers are snipped from the Word PDF by crop_yijc26_p3_answers.py.

Run from the repo root:
    python3 -I ingest/build_yijc26_p3_answers.py <outdir> <questions_dir>
(<questions_dir> = the folder holding questions.json from build_yijc26_p3.py; the worked-solution labels must be exactly the
question parts that carry a mark badge.)

Conventions (claude/style-guide.md SS6): div.worked-solution > div.part > (span.lab + div.body); answers in span.ans with <u> on the
school's BOLD keywords; figures are bare img.ws-fig[data-asset] (YIJC_H2_P3_Q<n>_ans-<slot>_2026.png); tables are table.cmp; the
school's red marking notes are kept as p.mark-note (ticks and [n] dropped). Blue marker remarks ("Mark for ...", "Note: ...",
"Reject: ...", "2 curly arrows & 1 lone pair") are typed as mark-notes.

FIXES made to the school's answers (listed to the user; veto-able):
  5(a)(ii)  "IO3 2-" (twice) -> IO3-;   5(c)(iv) "is repelled" (two sets of orbitals) -> "are repelled";
  3(e)(i)   "intensified" -> "intensifies";   3(e)(ii) "CH3S-" -> C6H5S- (the conjugate base of thiophenol);
  5(a)(i)   "minimize" -> "minimise";   units "moldm-3" / "kJmol-1" / "kJ mol-1 " spaced as "mol dm-3" / "kJ mol-1";
  3(d)(i)   the OMML square-root working typed as sqrt(Ka x c) = sqrt((6.31 x 10^-3) x 0.100).
Added by Claude (flagged): 5(e)(i) has no answer box of its own (V is drawn in the 5(e)(ii) box), so one sentence points to it.
Left as printed, flagged: 2(a)(ii) first IE of Na +494 kJ mol-1 (the booklet value may be 496).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "YIJC_H2_P3", 2026
M = "−"
def sub(s): return "<sub>%s</sub>" % s
def sup(s): return "<sup>%s</sup>" % s
def i(s): return "<i>%s</i>" % s
def b(s): return "<b>%s</b>" % s
def u(s): return "<u>%s</u>" % s
L = '<i class="el">l</i>'
CL = "C" + L
DEL = "Δ"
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
ARROW = " → "
RARR = "⇌"
STD = sup('<span class="pl-sym">⦵</span>')
MDM = "mol dm" + sup(M + "3")
KJ = "kJ mol" + sup(M + "1")
def T(m, e):
    """m x 10^e with a real minus for negative e"""
    s = ("%s" % e).replace("-", M)
    return "%s × 10%s" % (m, sup(s))
def iso(a, sym, ch=""): return sup(a) + sym + (sup(ch) if ch else "")

ASSETS = []
def _path(qn, slot): return "%s_Q%d_ans-%s_%d.png" % (PFX, qn, slot, YEAR)
def IMG(qn, slot):
    ASSETS.append((qn, slot))
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % _path(qn, slot)

CLF = CL + "F"
def dp(s): return "δ" + sup(s)      # δ+ / δ-
def d3(m): return "10" + sup(M + m)
SQ = "√"
W = {}
# ------------------------------------------------------------------ Q1
W[1] = [
 PART("(a)(i)",
      P(A("Both " + u("instantaneous dipole-induced dipole") + " (id-id) and " + u("permanent dipole-permanent dipole") + " (pd-pd) " + u("interactions between the " + CLF + " molecules") + ".")),
      P(A(u("id-id:"))),
      P(A(u("Electrons are always in random motion") + ". This results in " + u("uneven distribution of electrons in the molecule") + ". This " + u("separation of charges creates an instantaneous dipole") +
          " in the molecule. The instantaneous dipole in one molecule can " + u("induce the formation of dipoles in the neighbouring unpolarised molecules") + ". As a result, weak " +
          u("electrostatic attractions, instantaneous dipole – induced dipole interactions, form between these two dipoles") + ".")),
      P(A(u("pd-pd:"))),
      P(A(u("Due to electronegativity difference between " + CL + " and F,") + " " + CLF + " has a " + u("permanent separation of the partial charges") + ". " + u("Electrostatic attractions") +
          " between " + u("the " + dp("+") + " end of one molecule") + " and the " + u("" + dp(M) + " end of another molecule") + " constitutes the permanent dipole – permanent dipole interactions.")),
      N("instantaneous dipole-induced dipole"),
      N("permanent dipole-permanent dipole"),
      N("id-id is an electrostatic attraction formed as a result of uneven distribution of electrons/separation of charges due to random electron motion AND inducing polarisation and attraction on neighbouring molecules"),
      N("pd-pd is an electrostatic attraction formed as a result of permanent separation of charges within molecules due to difference in electronegativity AND attraction between partial opposite charges")),
 PART("(a)(ii)", IMG(1, "aii"),
      N("Graph shows:"),
      N("general increasing trend in entropy from 0 to 300 K"),
      N("sharp increases in entropy at 118 K and 173 K, with the increase at 173 K being larger in magnitude; the gradient from 173 K to 300 K should be the steepest."),
      N("Note: y-axis should be entropy; x-axis should be temperature."),
      P(A("As temperature increases from 0 to 300 K, disorder increases as there is an " + u("increase in average kinetic energy of the particles") + " in the system, so there are " +
          u("increasing ways of distributing the energies and arranging the particles") + ".")),
      P(A("There is a significant increase in entropy at 118 K during melting (or phase change from solid to liquid) and even greater increase during boiling (or phase change in state from liquid to gas) at 173 K as there is a " +
          u("change in phase") + ", with the " + u("gaseous state having the greatest degree of disorder followed by liquids and then solids") + "."))),
 PART("(a)(iii)", IMG(1, "aiii"),
      P(A("dative bond")),
      P(A("F" + sup(M) + " is a Lewis " + u("base") + " as it is an " + u("electron pair donor/ donates a lone pair of electrons") + "."))),
 PART("(b)", IMG(1, "b1"),
      N("correct major product (i.e. product formed in greater proportion)"),
      P(A("The major product forms via the " + u("more stable secondary carbocation") + " as the " + u("positive charge on the carbon in the carbocation is more effectively dispersed due to the additional electron-donating alkyl") +
          " group than the primary carbocation and hence, the secondary carbocation is formed more favourably/faster.")),
      N("mentioning that secondary carbocation (carbocation with more alkyl groups) is more stable due to additional electron-donating alkyl groups dispersing the positive charge"),
      N("correct carbocation (drawn separately or in the mechanism)"),
      IMG(1, "b2"),
      N("Mechanism: dipoles on " + CL + " and F; curly arrow from C=C to " + CL + " and curly arrow from " + CL + "–F to F; slow step labelled; lone pair on F; curly arrow from lone pair to C" + sup("+") + " (3 points = 1 mark)"),
      N("As mechanism name is already specified in the question, no marks awarded for stating the mechanism name.")),
 PART("(c)(i)", IMG(1, "ci")),
 PART("(c)(ii)", P(A(u("Free radical addition") + " polymerisation"))),
 PART("(c)(iii)",
      P(A("•CH" + sub(2) + "–CH" + sub(2) + "–[CH" + sub(2) + "–CH" + sub(2) + "]" + sub(7) + "–CH" + sub(2) + "–CH" + sub(2) + "–OR")),
      P(A("Other correct structures: e.g.")),
      P(A("•CH" + sub(2) + "–CH" + sub(2) + "–[CH" + sub(2) + "–CH" + sub(2) + "]" + sub(8) + "–OR, •CH" + sub(2) + "–(CH" + sub(2) + ")" + sub(17) + "–OR, etc")),
      N("NOT accepted: •(CH" + sub(2) + ")" + sub(18) + "–OR as radical is not shown clearly on C atom.")),
]
# ------------------------------------------------------------------ Q2
NAN3 = "NaN" + sub(3)
W[2] = [
 PART("(a)(i)",
      P(A(u("Heat change") + " when " + u("one mole of NaN" + sub(3) + "(s)") + " " + u("is formed") + " from " + u("sodium/Na(s) and nitrogen/N" + sub(2) + "(g)") + " in their " + u("standard physical states") + " " + u("at 298 K and 1 bar") + "."))),
 PART("(a)(ii)", IMG(2, "aii"),
      P(A("Extracted from data booklet: 1" + sup("st") + " IE of Na = +494 " + KJ)),
      P(A(DEL + i("H") + sub("f") + STD + " = +107 + 494 + 142 + (" + M + "732)")),
      P(A(DEL + i("H") + sub("f") + STD + " = " + b("+11.0") + " " + KJ))),
 PART("(a)(iii)",
      P(A(DEL + i("S") + STD + " = 2(+51.3) + 3(+191.6) " + M + " 2(+95.8) = +485.8 = " + b("+486") + " J K" + sup(M + "1") + " mol" + sup(M + "1")))),
 PART("(a)(iv)",
      P(A(DEL + i("G") + STD + " = (" + M + "11.0 × 2) " + M + " (298)(+0.4858)")),
      P(A("= " + M + "166.7684 = " + b(M + "167") + " " + KJ)),
      N("for correct enthalpy change value"),
      N("for correct temperature and entropy value")),
 PART("(a)(v)",
      P(A("Upon collision, there " + u("is sufficient energy to overcome the high activation energy") + ", resulting in rapid decomposition of sodium azide which produces N" + sub(2) + " which inflates the airbag."))),
 PART("(b)(i)",
      TBL(["<b>test on F</b>", "<b>observations / results</b>", "<b>type of reaction</b>", "<b>functional groups identified in F</b>"],
          ["addition of excess Br" + sub(2) + "(aq)", "<b>G</b>, C" + sub(9) + "H" + sub(7) + "Br" + sub(4) + "NO, is formed.",
           A("electrophilic substitution") + "<p>" + A("electrophilic addition") + "</p>", A("<b>F</b> contains phenylamine") + "<p>" + A("<b>F</b> contains alkene") + "</p>"],
          ["addition of warm Fehling’s reagent", "red-brown precipitate is formed.", A("oxidation"), A("<b>F</b> contains aliphatic aldehyde")],
          ["addition of H" + sub(2) + ", Ni", "<b>H</b>, C" + sub(9) + "H" + sub(13) + "NO, is formed.", A("reduction"), A("<b>F</b> contains alkene")]),
      N("6 – 8 correct points = 3 marks; 4 – 5 = 2 marks; 2 – 3 = 1 mark")),
 PART("(b)(ii)", IMG(2, "bii"),
      N("Note: alkyl chain can be placed at 2-, 4- position (relative to amino group).")),
 PART("(b)(iii)", IMG(2, "biii")),
 PART("(c)(i)", IMG(2, "ci"),
      P(A("There is only 1 answer regardless of which C–N bond was broken."))),
 PART("(c)(ii)", P(A("Due to " + u("ring strain") + " from the 3-membered ring."))),
 PART("(d)",
      P(A("nucleophilic substitution, S" + sub("N") + "1")),
      IMG(2, "d"),
      N("name of mechanism; dipoles on " + CL + " and C; curly arrow from C–" + CL + " to " + CL + "; slow step labelled; correct intermediate; lone pair on O; curly arrow from lone pair to C" + sup("+")),
      N("7 points = 3 marks; 5 – 6 points = 2 marks; 3 – 4 points = 1 mark")),
]
# ------------------------------------------------------------------ Q3
H3A = "H" + sub(3) + "A" + sup("+")
W[3] = [
 PART("(a)", IMG(3, "a"),
      N("all dipoles, lone pair and hydrogen-bond dashes shown"),
      N("label hydrogen bonding"),
      P(A("Also acceptable:")),
      P(A("hydrogen bonding between H on water with either oxygen atoms in –COOH;")),
      P(A("hydrogen bonding between H on O–H of COOH with O on water."))),
 PART("(b)(i)",
      P(A("Polymers are " + u("macromolecules built up from monomers, with average molar mass of at least 1000 or at least 100 repeat units") + "."))),
 PART("(b)(ii)", IMG(3, "bii")),
 PART("(b)(iii)",
      P(A("PLA hydrolyses slowly, so the wound dressing " + u("remains intact long enough to protect the wound during healing") + ".")),
      P(A("Also acceptable: it reduces the risk of infection/irritation; it matches the rate of wound healing."))),
 PART("(c)(i)",
      P(A("step 1: condensation (also acceptable: addition-elimination)")),
      P(A("step 2: reduction"))),
 PART("(c)(ii)", IMG(3, "cii"),
      N("both 3D structures"),
      N("both chiral C")),
 PART("(c)(iii)",
      P(A(u("Only one enantiomer") + " has the " + u("correct three-dimensional arrangement to bind effectively to the active site of biological molecule/enzyme/receptors") + " OR")),
      P(A(u("Only one enantiomer can fit into the specific or unique 3D shapes of the active sites of biological molecule/enzyme/receptors") + " and produce the desired biological activity. " +
          "The other enantiomer does not fit or interact in the same way, so it may have reduced or no desired biological activity."))),
 PART("(d)(i)",
      P(A("Let a fully protonated tyrosine be " + H3A + ",")),
      P(A(H3A + " " + RARR + " H" + sub(2) + "A(aq) + H" + sup("+") + "(aq)")),
      P(A(i("K") + sub("a") + " = 10" + sup(M + "2.20") + " = 6.31 × 10" + sup(M + "3") + " " + MDM)),
      P(A("[H" + sup("+") + "] = " + SQ + "(" + i("K") + sub("a") + " × " + i("c") + ") = " + SQ + "((6.31 × 10" + sup(M + "3") + ") × 0.100) = " + b("2.51 × 10" + sup(M + "2") + " " + MDM))),
      P(A("pH = " + M + " log [H" + sup("+") + "] = " + M + " log (2.51 × 10" + sup(M + "2") + ") = " + b("1.60")))),
 PART("(d)(ii)", IMG(3, "dii"),
      P(A("Volume of NaOH = 10 cm" + sup(3)))),
 PART("(d)(iii)",
      P(A("When 35 cm" + sup(3) + " of NaOH was added, 30 cm" + sup(3) + " reacted and 5 cm" + sup(3) + " remains in excess.")),
      P(A("Amount of excess NaOH = (0.100) × 0.005 = 0.000500 mol")),
      P(A("[NaOH excess] = 0.000500 / 0.045 = 0.01111 " + MDM)),
      P(A(b("[OH" + sup(M) + "] = 0.01111 " + MDM))),
      P(A("pOH = " + M + " log (0.01111) = 1.9543")),
      P(A("pH = 14 " + M + " 1.9543 = 12.0457 = " + b("12.0") + " (3 s.f.)"))),
 PART("(e)(i)",
      P(A("CH" + sub(3) + "CH" + sub(2) + "OH is " + u("less acidic than phenol") + " OR CH" + sub(3) + "CH" + sub(2) + "OH " + u("dissociates to a smaller extent") + " and producing less H" + sup("+"))),
      P(A("because the " + u("electron-donating ethyl or –CH" + sub(2) + "CH" + sub(3) + " or alkyl group") + ", " + u("intensifies the negative charge on the O"))),
      P(A("the " + u("negative charge on the O in phenoxide is delocalised into the benzene ring") + " OR lone pair on O in phenoxide is delocalised into the benzene ring, dispersing negative charge.")),
      P(A(u("CH" + sub(3) + "CH" + sub(2) + "O" + sup(M) + " is less stable than C" + sub(6) + "H" + sub(5) + "O" + sup(M)) + " OR CH" + sub(3) + "CH" + sub(2) + "O" + sup(M) + " is less stabilised AND phenoxide is more stabilised.")),
      N("2 points = 1 mark")),
 PART("(e)(ii)",
      P(A("Thiophenol is " + u("more acidic") + " than phenol.")),
      P(A("BE (S" + M + "H) 347 " + KJ)),
      P(A("BE (O" + M + "H) 460 " + KJ)),
      P(A("Bond energy of S–H is lower than that of O–H so less energy/ " + u("easier is required to break the S–H bond to form H" + sup("+") + " ions") + ".")),
      P(A("OR")),
      P(A("atomic radius of S = 0.104 nm")),
      P(A("O = 0.073 nm")),
      P(A("Due to the larger atomic size / radius of S, " + u("the negative charge can be more effectively dispersed in C" + sub(6) + "H" + sub(5) + "S" + sup(M)) + ".")),
      N("Reject: " + i("M") + sub("r")),
      N("2 points = 1 mark")),
]
# ------------------------------------------------------------------ Q4
KT = "Ideal gas molecules"
W[4] = [
 PART("(a)(i)",
      P(A("1. Ideal gas molecules take up zero (or negligible) volume as compared to the volume of the container.")),
      P(A("2. Ideal gas molecules have no (or negligible) intermolecular forces of attraction.")),
      P(A("3. Collisions between ideal gas molecules are perfectly elastic.")),
      N("1 mark – 2 correct assumptions"),
      N("2 marks – all 3 correct assumptions")),
 PART("(a)(ii)", IMG(4, "aii"),
      P(A(CL + sub(2) + " has a " + u("larger molecular size than F" + sub(2)) + " so the " + u("volume occupied by the " + CL + sub(2) + " molecules is greater / more significant than the volume occupied by F" + sub(2)) + " giving a " + u("higher " + i("pV") + "/" + i("RT")) + " value than F" + sub(2) + ".")),
      P(A(u("cross") + " (x) " + u("marked above F" + sub(2))))),
 PART("(b)",
      P(A("Reactivity: " + CL + sub(2) + " > Br" + sub(2) + " > I" + sub(2))),
      P(A(i("E") + sup('<span class="pl-sym">⦵</span>') + " (" + CL + sub(2) + "/" + CL + sup(M) + ") = +1.36 V > " + i("E") + sup('<span class="pl-sym">⦵</span>') + " (Br" + sub(2) + "/Br" + sup(M) + ") = +1.07 V > " +
          i("E") + sup('<span class="pl-sym">⦵</span>') + " (I" + sub(2) + "/I" + sup(M) + ") = +0.54 V"))),
 PART("(c)",
      P(A(i(b("First IE generally increases across a Period.")))),
      P(A(u("nuclear charge increases"))),
      P(A(u("shielding effect") + " remains " + u("approximately constant"))),
      P(A(u("attraction between the nucleus and the valence electron increases"))),
      P(A("energy required to remove the electron increases")),
      P(A(i(b("First IE of S is lower than P.")))),
      P(A("The " + u("paired 3p electron") + " to be removed from " + u("S") + " " + u("experiences inter-electronic repulsion") + ", hence " + u("less energy") + " is required to remove it.")),
      P(A(i(b("First IE of A" + L + " is lower than Mg.")))),
      P(A("The " + u("3p electron") + " to be removed " + u("from A" + L) + " is " + u("slightly further away / of a slightly higher energy") + " and experiences less electrostatic attraction from the nucleus than the " + u("3s orbital") +
          " to be removed " + u("from Mg") + ". Hence, less energy is required to remove it.")),
      N("correct general trend and link to factor across Period 3"),
      N("correct anomaly and link to factor between S and P"),
      N("correct anomaly and link to factor between A" + L + " and Mg"),
      N("state attraction between the nucleus and the valence electron increases and hence more energy, and higher IE"),
      N("4 points = 3 marks; 3 points = 2 marks; 2 points = 1 mark")),
 PART("(d)(i)",
      P(A("M: MgO")), P(A("N: SiO" + sub(2))), P(A("O: Mg" + CL + sub(2))), P(A("P: P" + CL + sub(5))),
      N("2 correct identities = 1 mark")),
 PART("(d)(ii)",
      P(A("Mg" + CL + sub(2) + " + 6H" + sub(2) + "O " + ARROW.strip() + " [Mg(H" + sub(2) + "O)" + sub(6) + "]" + sup("2+") + " + 2" + CL + sup(M))),
      P(A("[Mg(H" + sub(2) + "O)" + sub(6) + "]" + sup("2+") + " + H" + sub(2) + "O " + RARR + " [Mg(H" + sub(2) + "O)" + sub(5) + "(OH)]" + sup("+") + " + H" + sub(3) + "O" + sup("+"))),
      P(A("Mg" + CL + sub(2) + " undergoes " + u("slight hydrolysis") + ".")),
      P(A("Since Mg" + sup("2+") + " has " + u(i("high charge density")) + " and thus " + u("high polarising power") + ", Mg" + sup("2+") + " " + u("polarises the O–H bond") + " of the complexing water molecules to " +
          u("produce H" + sub(3) + "O" + sup("+") + " ions") + ". As a result, the solution would be slightly " + i("acidic") + ", resulting solution is pH 6.5.")),
      P(A("P" + CL + sub(5) + "(s) + 4H" + sub(2) + "O(" + L + ") " + ARROW.strip() + " H" + sub(3) + "PO" + sub(4) + "(aq) + 5H" + CL + "(aq)")),
      P(A("P" + CL + sub(5) + " is able to undergo " + u("complete hydrolysis in water") + " due to " + u("presence of energetically accessible vacant 3d-orbitals to accept the lone pair of electrons") +
          " from H" + sub(2) + "O. Steamy " + u("white fumes of H" + CL + " gas") + " will be formed. As a result, the solution would be strongly " + i("acidic") + ", resulting solution is pH 1–2.")),
      N("1 mark for 2 correct equations (ignore state symbols)")),
 PART("(e)(i)", IMG(4, "ei"),
      N("2 curly arrows & 1 lone pair")),
 PART("(e)(ii)",
      P(A("step 2: (CH" + sub(3) + ")" + sub(3) + "CNH" + sub(2) + ", heat (under pressure)")),
      P(A("step 3: LiA" + L + "H" + sub(4) + " (in dry ether, rt)")),
      IMG(4, "eii1"),
      P(A("Alternative answer:")),
      P(A("step 2: LiA" + L + "H" + sub(4) + " (in dry ether, rt)")),
      P(A("step 3: (CH" + sub(3) + ")" + sub(3) + "CNH" + sub(2) + ", heat (under pressure)")),
      IMG(4, "eii2")),
 PART("(e)(iii)",
      P(A("Reagent and condition: heat separate samples of both compounds with " + u("acidified K" + sub(2) + "Cr" + sub(2) + "O" + sub(7)) + ".")),
      P(A("Observations: Salbutamol changes " + u("acidified K" + sub(2) + "Cr" + sub(2) + "O" + sub(7) + " from orange to green") + ". " + u("T does not change acidified K" + sub(2) + "Cr" + sub(2) + "O" + sub(7) + " from orange to green") + ".")),
      P(A("Alternative")),
      P(A("Reagent and condition: add " + u("Br" + sub(2) + "(aq)"))),
      P(A("Observations: Salbutamol will " + u("decolourise orange Br" + sub(2) + "(aq)") + ". " + u("T does not decolourise orange Br" + sub(2) + "(aq)") + "."))),
]
# ------------------------------------------------------------------ Q5
IO3 = "IO" + sub(3) + sup(M)
DZ2 = "d" + sub("z" + sup(2))
DXY2 = "d" + sub("x" + sup(2) + M + "y" + sup(2))
CUW = "[Cu(H" + sub(2) + "O)" + sub(6) + "]" + sup("2+")
W[5] = [
 PART("(a)(i)",
      P(A(u("4 electron pairs, consisting of 1 lone pair and 3 bond pairs") + " around central atom I, " + u("arranged as far apart as possible to minimise repulsion") + " in a tetrahedral (basic shape).")),
      P(A("Since " + u("repulsion between lone pair–bond pair > bond pair–bond pair of electrons") + ",")),
      N("Reason: 2 points = 1 mark; 3 points = 2 marks"),
      P(A("actual shape is " + u("trigonal pyramidal, bond angle is 107°") + ".")),
      IMG(5, "ai")),
 PART("(a)(ii)",
      P(A("During " + u("thermal decomposition") + ", the energy is used to overcome the I–O bonds within the " + IO3 + " ion and " + u("not the ionic bonds between the metal cation and " + IO3 + " anion") +
          ". Hence, strength of ionic bond does not determine the decomposition temperature.")),
      P(A("Going down the group,")),
      P(A("• There is a " + u("decrease in the charge density") + " of the Group 2 cations, " + i("M") + sup("2+") + ", and hence their " + u("polarising power decreases") +
          " because while their charges are the same, the ionic radii of the cations increases.")),
      P(A("• Thus the electron cloud of the large " + IO3 + " anion is distorted (or polarised) to a lesser extent and a " + u("smaller weakening effect on the I–O bonds") + " within the " + IO3 + " by the " + i("M") + sup("2+") + ".")),
      P(A("• " + u("Thermal decomposition becomes increasingly difficult") + " and higher temperature is required for the decomposition to occur.")),
      N("2 points = 1 mark")),
 PART("(b)",
      P(A("Going across the 1" + sup("st") + " row of transition elements, there is an " + u("increase in nuclear charge") + " due to the increase in the number of protons.")),
      P(A("There is an " + u("increase in shielding effect") + " as each additional electron is added to an inner 3d-subshell. The increase in shielding effect cancels out/offsets the effect of the increase in nuclear charge.")),
      P(A("The " + u("effective nuclear charge remains fairly constant") + " /and hence the " + u("attraction by the nucleus for the 4s electrons is fairly constant") + "."))),
 PART("(c)(i)", IMG(5, "ci")),
 PART("(c)(ii)",
      P(A("Upper energy orbital (Any of the following)")),
      IMG(5, "cii"),
      N("Mark for clear axes, diagram and label")),
 PART("(c)(iii)", IMG(5, "ciii"),
      N("Correct allocation of each d-orbital")),
 PART("(c)(iv)",
      P(A("In Cu" + sup("2+") + "(g), the five 3d orbitals are " + u("of the same energy level while those in the octahedral complex are of higher energy") + ", split into 2 energy levels.")),
      P(A("In Cu" + sup("2+") + "(g), as the " + u("water ligands approach the Cu" + sup("2+") + " along the x, y and z axes") + ", " +
          u("interelectronic repulsion is experienced between the 3d orbital electrons and the lone pair of electrons on each water ligand") + ".")),
      P(A(u("(" + DXY2 + " and " + DZ2 + ") are repelled to a greater extent, while orbitals (d" + sub("xy") + ", d" + sub("yz") + " and d" + sub("xz") + ") are repelled to a smaller extent") + ".")),
      P(A("This causes the five 3d-orbitals to split into two energy levels with a small energy gap, ΔE, between them.")),
      N("2 points = 1 mark")),
 PART("(c)(v)",
      P(A("Cu" + sup("2+") + " has partially filled 3d orbitals.")),
      P(A("In the presence of water ligands, the 3d orbitals are split into two groups with a small energy gap, ΔE (d-d splitting).")),
      P(A(u("Light energy is absorbed to promote an electron from the 3d orbital of lower energy to the partially filled 3d orbital of higher energy") + ". (d-d electron transition)")),
      P(A(u("Colour seen is the complement of the colour of light absorbed in the visible region of the electromagnetic (EM) spectrum") + ". In this case, orange light is absorbed and blue light is observed/seen."))),
 PART("(d)",
      P(A(u(CL + sup(M) + " is a weaker ligand") + " than NH" + sub(3) + " or NH" + sub(3) + " is the stronger ligand.")),
      P(A("Since [Cr" + CL + sub(6) + "]" + sup("3" + M) + " absorbs at longer wavelength of ~690 nm as compared to [Cr(NH" + sub(3) + ")" + sub(6) + "]" + sup("3+") + " which absorbs at shorter wavelength of ~420 nm,")),
      P(A("Hence, [Cr(NH" + sub(3) + ")" + sub(6) + "]" + sup("3+") + " has a " + u("larger ΔE") + " or " + u("NH" + sub(3) + " caused greater extent of splitting of 3d orbitals") + "."))),
 PART("(e)(i)",
      P(A("V is the structure drawn after the arrow in the scheme under (e)(ii): CH" + sub(3) + "COCO" + sub(2) + "H."))),
 PART("(e)(ii)", IMG(5, "e"),
      N("1 mark for each correct structure")),
]


out = {}
for qn in sorted(W):
    h = '<div class="worked-solution">' + "\n".join(W[qn]) + "</div>"
    assert not re.search(r"\[\d+\]", re.sub(r"<[^>]+>", "", h)), (qn, re.findall(r".{20}\[\d.{10}", h))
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
for a in assets: print("  Q%d %-8s offset %d  %s" % (a["question"], a["slot"], a["offset"], a["path"]))
