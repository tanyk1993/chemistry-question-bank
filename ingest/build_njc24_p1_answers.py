"""NJC 2024 H2 P1 (9729/01, 30 MCQ): typed worked solutions + answer key.

SOURCE: "NJC_2024_H2_Chemistry_Prelim_P1_Ans" Word PDF (23 pp; the docx twin holds the same). The school's file is the question
paper with its working typed in BLUE under each question (Q14-Q19 in a separate answer table) and the keyed option highlighted
yellow; the key table "Suggestion solution for P1 (MCQ)" is printed on page 2, and 29 solutions open "Ans: X" (Q26 has none).
Solutions are typed in house markup; only drawn answers are snipped (6 answer snips, crop_njc24_p1_answers.py: Q12, Q25, Q27,
Q28, Q29, Q30).

Run:  python3 -m ingest.build_njc24_p1_answers <word.pdf> <outdir>
Writes worked_solutions.json, answer_assets.json, answer_key.json.

KEY = the printed key table: CABDDBACBD CBCAACDBAC BCBBDABBAB.
  Q27: the table says B, the "Ans:" line and the highlight say C, the school's own working says "4 chiral centres, 2^4" (= B).
       User ruled B (2026-12-04): the fifth carbon (C-OH carrying two identical CH(CH3)COOH groups) is not a chiral centre.
  Q26: no "Ans:" line; table and highlight both A.

Standing rulings applied (user): fix typos and grammar, spell short forms in full (L.E., L.H.S, mins, eqm, ppt), keep state
symbols; the school's "Ans: X" lines dropped (the key is stored separately). Departures from the school's text (CHANGES, ruled
2026-12-04 "pls proceed"):
  Q6   "(50+250) x 4.18 x dT" -> (50 + 50)
  Q16  C: the school said S does not change oxidation state with Br-; it does (+6 -> 0 in S). Reworded: I- reduces S further,
       to -2 in H2S, so I- is the stronger reducing agent
  Q17  "3NaOH + H3PO4 -> 4Na3PO4" -> "3NaOH + H3PO4 -> Na3PO4 + 3H2O"
  Q18  statement 2 "OH- has a charge of -1" -> Cl-
  Q19  "Cu2 to Cu+" -> Cu2+ to Cu+
  Q21  C "Mn3+ + 5H2O" -> Mn2+ + 4H2O; "4. TRUE" -> D. TRUE
  Q5 "half-lifes" -> half-lives; Q20 "with give" -> will give; Q24 "A an B" -> A and B
Further number fixes found while typing (flagged to the user at delivery):
  Q21  A: E(I2/I-) = +0.54 V (Data Booklet), the school wrote +0.56 V, so Ecell = -0.18 V not -0.20 V (still not feasible)
  Q21  C: Ecell = +1.52 - (+0.77) = +0.75 V, the school wrote +0.65 V
"""
import json
import re
import subprocess
import sys
from pathlib import Path

PDF, OUT = sys.argv[1], Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

#        1-10          11-20         21-30
KEY = dict(enumerate("CABDDBACBD" "CBCAACDBAC" "BCBBDABBAB", 1))
# the letter each school "Ans:" line states (Q26 has none; Q27's line says C, ruled B)
STATED = {k: v for k, v in KEY.items() if k != 26}
STATED[27] = "C"
MINUS, DELTA = "−", "∆"


def fx(s):
    """mini-notation -> html:  H~2~O  x^2+^  <->  ->  @ (Delta)  (l)  Cl Al LiAlH"""
    s = re.sub(r"~([^~]*)~", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([^^]*)\^", lambda m: "<sup>%s</sup>" % m.group(1).replace("-", MINUS), s)
    s = s.replace("<->", "⇌").replace("->", "→").replace("@", DELTA)
    s = s.replace("(l)", '(<i class="el">l</i>)')
    s = re.sub(r"Cl(?![a-z])", 'C<i class="el">l</i>', s)
    s = re.sub(r"(?<![A-Za-z])Al(?![a-z])", 'A<i class="el">l</i>', s)
    s = s.replace("LiAlH", 'LiA<i class="el">l</i>H')
    return s


def fr(n, d):
    return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (fx(n), fx(d))


def P(s):
    return '<p><span class="ans">%s</span></p>' % fx(s)


def PC(s):
    return '<p class="c"><span class="ans">%s</span></p>' % fx(s)


def TBL(rows):
    return '<table class="cmp">%s</table>' % "".join(
        "<tr>%s</tr>" % "".join("<td>%s</td>" % fx(c) for c in r) for r in rows)


ASSETS = []


def IMG(q):
    k = 1 + sum(1 for a in ASSETS if a["question"] == q)
    path = "NJC_H2_P1_Q%d_ans-%d_2024.png" % (q, k)
    ASSETS.append({"question": q, "slot": "ans-%d" % k, "path": path, "offset": k})
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % path


SUPSTD = '<sup><span class="pl-sym">⦵</span></sup>'
ES = "<i>E</i>" + SUPSTD
DG = "@<i>G</i>"


def O(letter):
    return "Option <b>%s</b>" % letter


def ST(n):
    return "Statement <b>%s</b>" % n


SOL = {}

# ============================================================== 1 - 10
SOL[1] = [
    P("Na~2~CO~3~.<i>x</i>H~2~O -> Na~2~CO~3~ + <i>x</i>H~2~O"),
    P(fr("46", "106 + 18<i>x</i>") + " × 100% = 25.84, so <i>x</i> = 4"),
    P("<i>M</i>~r~ of Na~2~CO~3~.4H~2~O = 178"),
    P("Mass of water given off = " + fr("35.6", "178") + " × 18 × 4 = 14.4 g"),
]
SOL[2] = [
    TBL([["", "F", "F^-^", "Na", "Na^+^"],
         ["protons", "9", "9", "11", "11"],
         ["neutrons", "10", "10", "12", "12"],
         ["electrons", "9", "10", "11", "10"]]),
    P("All three statements are correct."),
]
SOL[3] = [
    P("0.001 mol of the iodine oxide reacts with 0.01 mol of I^-^ to give 0.006 mol of I~2~."),
    P("Balancing the number of I atoms on both sides: 0.006 mol of I~2~ contains 0.012 mol of I atoms. "
      "Hence, 0.001 mol of the iodine oxide contains 0.012 − 0.010 = 0.002 mol of I atoms."),
    P("0.002 mol of I^<i>x</i>+^ reacts with 0.010 mol of I^-^ to produce 0.006 mol of I~2~."),
    P("[O] 2I^-^ -> I~2~ + 2e^-^ : 0.010 mol of I^-^ gives 0.010 mol of e^-^."),
    P("[R] I^<i>x</i>+^ gains electrons to form I~2~: 0.002 mol of I^<i>x</i>+^ gains 0.010 mol of e^-^, "
      "so 1 mol of I^<i>x</i>+^ gains 5 mol of e^-^."),
    P("During <u>reduction</u>, the oxidation state of iodine <u>decreases</u> by <u>5</u> units, from <u>+5</u> to <u>0</u>."),
]
SOL[4] = [
    TBL([["<b>Molecule</b>", "<b>Bond pairs</b>", "<b>Lone pairs</b>", "<b>Shape</b>", "<b>Bond angle</b>", "<b>Polar?</b>"],
         ["CO~2~", "2", "0", "linear", "180°", "non-polar"],
         ["BCl~3~", "3", "0", "trigonal planar", "120°", "non-polar"],
         ["IF~3~", "3", "2", "T-shaped", "~90°".replace("~", "≈", 1).replace("~", ""), "polar"],
         ["H~2~O", "2", "2", "bent", "105°", "polar"],
         ["HCN", "2", "0", "linear", "180°", "polar"],
         ["SO~3~", "3", "0", "trigonal planar", "120°", "non-polar"],
         ["NCl~3~", "3", "1", "trigonal pyramidal", "107.5°", "polar"]]),
    P("Only " + O("D") + " fits: CO~2~ (180°) has a larger bond angle than NCl~3~ (107.5°), and NCl~3~ is polar while "
      "CO~2~ is non-polar."),
]
SOL[5] = [
    P("For a first-order reaction, the half-life is constant."),
    TBL([["<b>Time</b>", "<b>[Reactant]</b>", "<b>[Product]</b>"],
         ["0", "100%", "0%"],
         ["1^st^ <i>t</i>~1/2~", "50%", "50%"],
         ["2^nd^ <i>t</i>~1/2~", "25%", "75%"],
         ["3^rd^ <i>t</i>~1/2~", "12.5%", "87.5%"]]),
    P("After 3 half-lives (50 min × 3), 10.00 dm^3^ of O~2~ = 87.5% of the O~2~ produced."),
    P("Maximum volume of O~2~ = 10.00 × " + fr("100", "87.5") + " = 11.43 dm^3^"),
    P("Maximum amount of O~2~ at r.t.p. = " + fr("11.43", "24") + " = 0.4762 mol"),
    P("Initial amount of H~2~O~2~ = 0.4762 × 2 = 0.9524 mol"),
    P("Initial concentration of H~2~O~2~ = " + fr("0.9524", "0.3") + " = 3.17 mol dm^-3^"),
]
SOL[6] = [
    P("Experiment 1: H^+^ + OH^-^ -> H~2~O, with 0.05 mol of H^+^ and 0.05 mol of OH^-^ giving 0.05 mol of H~2~O."),
    P("<i>q</i> = <i>mc</i>@<i>T</i> = (25 + 25) × 4.18 × 12 = 2508 J"),
    P("Experiment 2: 0.1 mol of H^+^ and 0.1 mol of OH^-^ give 0.1 mol of H~2~O, so twice the heat is released."),
    P("2508 × 2 = (50 + 50) × 4.18 × @<i>T</i>"),
    P("@<i>T</i> = 12 °C"),
]
SOL[7] = [
    P("At a higher temperature the equilibrium shifts left, which favours the endothermic reaction. Therefore, the forward "
      "reaction is an <u>exothermic</u> reaction."),
    P("At a lower pressure the equilibrium shifts left, since the left-hand side has the <u>greater number of moles of gas</u>."),
]
SOL[8] = [
    TBL([["", "PCl~5~(g)", "<->", "PCl~3~(g)", "+", "Cl~2~(g)"],
         ["Initial / mol", "1", "", "1", "", "1"],
         ["Change / mol", "−0.8", "", "+0.8", "", "+0.8"],
         ["Equilibrium / mol", "0.2", "", "1.8", "", "1.8"]]),
    P("In 2 dm^3^: [PCl~5~] = 0.1 mol dm^-3^, [PCl~3~] = [Cl~2~] = 0.9 mol dm^-3^"),
    P("<i>K</i>~c~ = " + fr("(0.9)(0.9)", "0.1") + " = 8.1"),
]
SOL[9] = [
    P("(NH~4~)~2~CO~3~ -> 2NH~3~ + H~2~O + CO~2~"),
    P("CO~3~^2-^ gains H^+^ to form H~2~CO~3~, which decomposes to H~2~O + CO~2~ on warming. Therefore, the carbonate ion "
      "acts as a Brønsted–Lowry base."),
]
SOL[10] = [
    P(O("A") + " is incorrect, as [H^+^] and [OH^-^] of water are equal at all temperatures."),
    P(O("B") + " is incorrect, as the value of <i>K</i>~w~ is the smallest (of the three temperatures) at 0 °C. Hence, the "
      "equilibrium lies furthest to the left."),
    P(O("C") + " is incorrect, as <i>K</i>~w~ increases with temperature: the forward reaction is favoured by an increase in "
      "temperature, so it is endothermic."),
    P(O("D") + " is correct: <i>K</i>~w~ = [H^+^][OH^-^] = [H^+^]^2^, so pH = −lg " + '<span class="sqrt"><span class="rad"><i>K</i>~w~</span></span>. '
      "As <i>K</i>~w~ increases with temperature, the pH decreases."),
]

# ============================================================== 11 - 20
SOL[11] = [
    P(ST("1") + " is correct. Water has a pH of 7, so the indicator shows its blue colour, which means [HIn] &lt; [In^-^]."),
    P(ST("2") + " is incorrect. The end point of a titration between a strong base and a weak acid is above pH 7, which is "
      "beyond the working range of bromophenol blue."),
    P(ST("3") + " is incorrect. Bromophenol blue changes from yellow to blue over pH 3.0 to 4.6, so the solution is yellow "
      "below pH 3.0 and blue above pH 4.6: the HIn molecule is yellow and the In^-^ ion is blue."),
]
SOL[12] = [
    P("To determine <i>K</i>~a2~, identify the acid (H~2~PO~4~^-^) and the salt (HPO~4~^2-^) present and use the buffer "
      "equation:"),
    PC("pH = p<i>K</i>~a2~ + lg " + fr("[HPO~4~^2-^]", "[H~2~PO~4~^-^]")),
    P("At maximum buffer capacity, [HPO~4~^2-^] = [H~2~PO~4~^-^], so pH = p<i>K</i>~a2~. Hence, find the point on the "
      "graph where [HPO~4~^2-^] = [H~2~PO~4~^-^]."),
    IMG(12),
    P("From the graph, when [HPO~4~^2-^] = [H~2~PO~4~^-^], pH ≈ 7.1, so p<i>K</i>~a2~ = 7.1."),
    P("Hence, <i>K</i>~a2~ = 10^-7.1^ = 7.94 × 10^-8^"),
]
SOL[13] = [
    P("Ionic product of ZnS = [Zn^2+^][S^2-^] = (0.10)(10^-35^) = 10^-36^ mol^2^ dm^-6^ (&lt; 10^-24^, so no precipitate)"),
    P("Ionic product of CuS = [Cu^2+^][S^2-^] = (0.10)(10^-35^) = 10^-36^ mol^2^ dm^-6^ (&gt; 10^-40^, so a precipitate forms)"),
    P("Hence, only CuS is precipitated."),
]
SOL[14] = [
    P("AgCl is more soluble than AgBr, so " + DG + "~1~ is more negative than " + DG + "~3~: relationship <b>4</b> is true."),
    P(DG + "~2~ = " + DG + "~4~, as the formation of the complex ion is the same reaction in both and is unaffected by the "
      "identity of the halide ion:"),
    PC("Ag^+^(aq) + 2NH~3~(aq) <-> [Ag(NH~3~)~2~]^+^(aq)"),
    P("Relationship <b>2</b> is true and relationship <b>3</b> is false."),
    P("Relationship <b>1</b> is true (it follows from <b>2</b> and <b>4</b>)."),
]
SOL[15] = [
    P("<b>X</b> is in the same group as <b>Y</b>, and the first ionisation energy of <b>X</b> is greater than that of "
      "<b>Y</b>, so <b>X</b> must be in an earlier period than <b>Y</b>. " + O("B") + " and " + O("C") + " are wrong."),
    P("<b>Y</b> and <b>Z</b> are in Period 3, and the melting point of <b>Z</b> is less than that of <b>Y</b>. "
      "Melting point: Si &gt; Al &gt; P, so <b>Y</b> cannot be P. " + O("D") + " is wrong."),
]
SOL[16] = [
    P(O("A") + ": wrong. Iodine is a weaker oxidising agent than bromine."),
    P(O("B") + ": wrong. The reactions say nothing about the boiling points of the salts."),
    P(O("C") + ": true. Both halides reduce H~2~SO~4~: with Br^-^, S is reduced from +6 in H~2~SO~4~ to 0 in S; with I^-^, "
      "S is reduced further, from +6 to −2 in H~2~S. So I^-^ is a stronger reducing agent than Br^-^."),
    P(O("D") + ": wrong. There is a change in oxidation state as I^-^ becomes I~2~, so H~2~SO~4~ acts as an oxidising agent."),
]
SOL[17] = [
    P(O("A") + ": Al~2~O~3~ (insoluble in water, pH = 7) and MgO (ionic oxide, basic, pH &gt; 7): overall pH &gt; 7."),
    P(O("B") + ": Na~2~O (ionic oxide, basic, pH &gt; 7) and MgO (ionic oxide, basic, pH &gt; 7): overall pH &gt; 7."),
    P(O("C") + ": SiO~2~ (insoluble in water, pH = 7) and Al~2~O~3~ (insoluble in water, pH = 7): overall pH = 7."),
    P(O("D") + ": Na~2~O (ionic oxide, basic, pH &gt; 7) and P~4~O~10~ (covalent oxide, acidic, pH &lt; 7):"),
    PC("Na~2~O(s) + H~2~O(l) -> 2NaOH(aq)"),
    PC("P~4~O~10~(s) + 6H~2~O(l) -> 4H~3~PO~4~(aq)"),
    PC("3NaOH(aq) + H~3~PO~4~(aq) -> Na~3~PO~4~(aq) + 3H~2~O(l)"),
    P("Equal amounts of the two oxides give 2 mol of NaOH for every 4 mol of H~3~PO~4~. NaOH is the limiting reagent, "
      "hence excess H~3~PO~4~ is present, so the pH is below 7."),
]
SOL[18] = [
    P(ST("1") + ": correct. The " + fr("charge", "size") + " ratio of Mg^2+^ is larger, leading to a larger polarising "
      "power. The <u>C–O bond</u> in the carbonate anion is <u>polarised and weakened to a larger extent</u>, so <u>less "
      "thermal energy is required to break the C–O bonds</u>. Therefore, the <u>thermal stability of MgCO~3~ is lower</u> "
      "and its <u>decomposition temperature is lower</u>."),
    P(ST("2") + ": wrong. Both CaCl~2~ and MgCl~2~ have giant ionic lattice structures with strong ionic bonds between the "
      "ions. Ca^2+^ and Mg^2+^ both have a charge of +2 and Cl^-^ has a charge of −1, but Ca^2+^ is larger than Mg^2+^."),
    PC("|lattice energy| ∝ " + fr("<i>q</i>~+~ × <i>q</i>~−~", "<i>r</i>~+~ + <i>r</i>~−~")),
    P("The magnitude of the lattice energy of CaCl~2~ is <b>smaller</b> than that of MgCl~2~, so the ionic bonds in "
      "CaCl~2~ are <b>weaker</b> and its boiling point is lower."),
    P(ST("3") + ": correct."),
    PC("Ca^2+^ + 2e^-^ <-> Ca &emsp; " + ES + " = −2.87 V"),
    PC("Mg^2+^ + 2e^-^ <-> Mg &emsp; " + ES + " = −2.38 V"),
    P(ES + "(Ca^2+^/Ca) is more negative than " + ES + "(Mg^2+^/Mg), so Ca is more readily oxidised to Ca^2+^ than Mg is "
      "to Mg^2+^: Ca is the stronger reducing agent."),
]
SOL[19] = [
    P(ST("2") + " is true. The colour change from blue to yellow shows that ligand exchange has occurred: blue "
      "[Cu(H~2~O)~6~]^2+^ forms yellow [CuCl~4~]^2-^."),
    P(ST("1") + " is true. On adding potassium iodide, a brown solution (<b>I~2~</b>) and a white precipitate "
      "(<b>CuI, copper(I) iodide</b>) form: Cu^2+^ is reduced to Cu^+^, a redox reaction."),
    P(ST("3") + " is false. The precipitate is a copper(I) compound, not a copper(II) compound."),
]
SOL[20] = [
    P("NH~3~ must always be a ligand in the complex, so only chlorine can be either a ligand or a Cl^-^ anion."),
    P(O("C") + ": true. Pt(NH~3~)~4~Cl~4~ -> [Pt(NH~3~)~4~Cl~2~]^2+^ + 2Cl^-^: 3 ions in total."),
    P(O("A") + ": wrong. [Pt(NH~3~)~6~]^4+^ + 4Cl^-^: when dissociated it will give 5 ions."),
    P(O("B") + ": wrong. For Pt(NH~3~)~6~Cl~2~ to have coordination number 6, it would be [Pt(NH~3~)~6~]^2+^ 2Cl^-^, with Pt "
      "in the +2 state. But Pt will not be reduced from Pt^4+^ to Pt^2+^, as no reducing agent is present."),
    P(O("D") + ": wrong. For Pt(NH~3~)~4~Cl~2~ to have coordination number 6, it would be [Pt(NH~3~)~4~Cl~2~], with Pt in "
      "the +2 state. But Pt will not be reduced from Pt^4+^ to Pt^2+^."),
]

# ============================================================== 21 - 30
SOL[21] = [
    P(O("A") + ": true."),
    PC("[Fe(CN)~6~]^3-^ + e^-^ <-> [Fe(CN)~6~]^4-^ &emsp; " + ES + " = +0.36 V"),
    PC("I~2~ + 2e^-^ <-> 2I^-^ &emsp; " + ES + " = +0.54 V"),
    P("<i>E</i>~cell~ = +0.36 − (+0.54) = −0.18 V, so the reaction is not feasible."),
    P(O("B") + ": false. Fe^3+^ polarises the water molecules, giving H^+^ in the solution. The H^+^ reacts with the "
      "CO~3~^2-^ to give CO~2~, and Fe(OH)~3~ is formed instead."),
    P(O("C") + ": true."),
    PC("MnO~4~^-^ + 8H^+^ + 5e^-^ <-> Mn^2+^ + 4H~2~O &emsp; " + ES + " = +1.52 V"),
    PC("Fe^3+^ + e^-^ <-> Fe^2+^ &emsp; " + ES + " = +0.77 V"),
    P("<i>E</i>~cell~ = +1.52 − (+0.77) = +0.75 V. The reaction is feasible: colourless Mn^2+^ and yellow Fe^3+^ are formed."),
    P(O("D") + ": true."),
    PC("NH~3~ + H~2~O <-> NH~4~^+^ + OH^-^"),
    PC("Fe^2+^ + 2OH^-^ -> Fe(OH)~2~ (green precipitate)"),
    P("On standing in air:"),
    PC("O~2~ + 4H^+^ + 4e^-^ <-> 2H~2~O &emsp; " + ES + " = +1.23 V"),
    PC("Fe^3+^ + e^-^ <-> Fe^2+^ &emsp; " + ES + " = +0.77 V"),
    P("<i>E</i>~cell~ = +1.23 − (+0.77) = +0.46 V. The reaction is feasible: Fe(II) is oxidised to Fe(III), and the green "
      "precipitate turns brown."),
]
SOL[22] = [
    P("For a spontaneous electrochemical cell, <i>E</i>~cell~ = <i>E</i>(Fe^3+^/Fe^2+^) − <i>E</i>(Ni^2+^/Ni)."),
    P(O("A") + " is incorrect. Ni^2+^ + 2e^-^ <-> Ni: when nickel(II) chloride is added to the nickel half-cell, [Ni^2+^] "
      "increases and the equilibrium position shifts right. <i>E</i>(Ni^2+^/Ni) becomes more positive, so <i>E</i>~cell~ "
      "decreases."),
    P(O("B") + " is incorrect."),
    PC("Fe^3+^ + e^-^ <-> Fe^2+^ &emsp; " + ES + " = +0.77 V"),
    PC("[Fe(CN)~6~]^3-^ + e^-^ <-> [Fe(CN)~6~]^4-^ &emsp; " + ES + " = +0.36 V"),
    P("When aqueous cyanide ions are added to the iron half-cell, <i>E</i>(Fe^3+^/Fe^2+^) becomes less positive, so "
      "<i>E</i>~cell~ decreases."),
    P(O("C") + " is correct. When water is added to the nickel half-cell, [Ni^2+^] decreases and the equilibrium position "
      "shifts left. <i>E</i>(Ni^2+^/Ni) becomes less positive, so <i>E</i>~cell~ increases."),
    P(O("D") + " is incorrect, as the surface area of an electrode affects the rate, not the <i>E</i> values."),
]
SOL[23] = [
    P("At the anode (oxidation occurs): species present are Cu and Sn."),
    PC("Sn^2+^ + 2e^-^ <-> Sn &emsp; " + ES + " = −0.14 V"),
    PC("Cu^2+^ + 2e^-^ <-> Cu &emsp; " + ES + " = +0.34 V"),
    P("The less positive " + ES + " value shows that <u>tin</u> is selectively oxidised."),
    P("At the cathode (reduction occurs): species present are H~2~O and H^+^."),
    PC("2H~2~O + 2e^-^ <-> H~2~ + 2OH^-^ &emsp; " + ES + " = −0.83 V"),
    PC("2H^+^ + 2e^-^ <-> H~2~ &emsp; " + ES + " = 0.00 V"),
    PC("Sn^2+^ + 2e^-^ <-> Sn &emsp; " + ES + " = −0.14 V"),
    P("The more positive " + ES + " value shows that <u>H^+^</u> is selectively reduced to produce <u>H~2~ gas</u>."),
]
SOL[24] = [
    P("At room temperature, only the acyl chloride and the acyl bromide react readily with H~2~O and OH^-^, releasing "
      "Cl^-^ and Br^-^ respectively. Halogenoalkanes need heating for nucleophilic substitution to occur, and the aryl "
      "iodide does not react."),
    P("Hence, only " + O("A") + " and " + O("B") + " give a precipitate with silver nitrate: 1 mol of AgCl or AgBr. Since "
      "AgBr has a higher <i>M</i>~r~ than AgCl, a larger mass of AgBr is produced."),
]
SOL[25] = [
    P(O("A") + ": NaOH(aq) should be added to obtain the amine from its protonated salt."),
    P(O("B") + ": LiAlH~4~ reduction of an amide gives an amine:"),
    IMG(25),
    P(O("C") + ": a stronger oxidising agent, KMnO~4~, should be used for side-chain oxidation instead."),
    P(O("D") + " is correct: I is less electronegative than Cl, hence I^+^ is the electrophile in the electrophilic "
      "substitution reaction."),
]
SOL[26] = [
    P(ST("1") + " is true. When the strong acid is added to the cyanide ions, HCN is formed:"),
    PC("H^+^ + CN^-^ <-> HCN"),
    P("With the remaining NaCN (CN^-^ is the nucleophile), nucleophilic addition can occur."),
    P(ST("2") + " is false. Step 1 is nucleophilic addition, but step 2 is an acid–base reaction, not reduction."),
    P(ST("3") + " is false. The planar aldehyde is attacked from above and below with equal probability, so the product is "
      "a racemic mixture, which is optically inactive."),
]
SOL[27] = [
    P("After reaction with hot acidified KMnO~4~ (both C=C bonds are cleaved):"),
    IMG(27),
    P("With 4 chiral centres (starred), 2^4^ stereoisomers are possible. The other C–OH carbon carries two identical "
      "CH(CH~3~)COOH groups, so it is not a chiral centre."),
]
SOL[28] = [
    IMG(28),
    P("<b>P</b> must be optically active, a methyl ketone (yellow CHI~3~ with alkaline aqueous iodine) and an aldehyde "
      "(brick-red Cu~2~O with Fehling's solution): only " + O("B") + " matches all the properties."),
]
SOL[29] = [
    IMG(29),
    P("The CH~3~ group directs the incoming CH~3~ group to its two ortho positions and its para position; one ortho "
      "position carries D. As the C–D bond breaks as easily as a C–H bond, the three products form in equal amounts, so "
      "<b>U</b> is only 1/3 (33%) of the products."),
]
SOL[30] = [
    P("On heating ethylbenzene with liquid bromine, free-radical substitution occurs in the side chain, and 2 alkyl "
      "radicals are formed:"),
    IMG(30),
    P("Molecule <b>2</b> forms from the more stable secondary radical. Molecule <b>1</b> needs electrophilic substitution of "
      "the ring (a halogen carrier such as FeBr~3~), and molecule <b>3</b> is not a product of combining these radicals."),
]

# ------------------------------------------------------------------- output
assert sorted(SOL) == list(range(1, 31))
out = {}
for q in sorted(SOL):
    out[str(q)] = '<div class="worked-solution">\n%s\n</div>' % "\n".join(SOL[q])

# ------------------------------------------------------------------- checks
assert len(KEY) == 30 and all(v in "ABCD" for v in KEY.values())
lay = subprocess.run(["pdftotext", "-layout", PDF, "-"], capture_output=True, text=True, check=True).stdout
tab = lay.split("Suggestion solution for P1 (MCQ)")[1].split("Use of the Data Booklet")[0]
pairs = dict((int(n), c) for n, c in re.findall(r"\b(\d{1,2})\s+([A-D])\b", tab))
assert pairs == KEY, ("printed key table", pairs)
stated = re.findall(r"Ans\s*:\s*([A-D])", lay)
assert "".join(stated) == "".join(STATED[i] for i in sorted(STATED)), ("Ans lines", "".join(stated))
for tok in ("25.84", "14.4", "11.43", "0.4762", "0.9524", "3.17", "2508", "8.1", "7.94", "+0.36", "+1.52", "+0.77",
            "+1.23", "+0.46", "-0.83", "0.34"):
    assert tok.replace("-", "–") in lay or tok in lay or tok.replace("-", "−") in lay, tok
counts = {c: sum(1 for v in KEY.values() if v == c) for c in "ABCD"}
print("key counts", counts)
assert len(ASSETS) == 6, len(ASSETS)
for q, html in out.items():
    own = len(re.findall(r'data-asset="NJC_H2_P1_Q%s_ans-' % q, html))
    assert own == sum(1 for a in ASSETS if a["question"] == int(q)), q
    bad = re.findall(r".{15}[~^@].{15}", re.sub(r"<[^>]+>", "", html))
    assert not bad, ("unconverted notation", q, bad[:3])
    assert "%s" not in html and "%%" not in html and "\x00" not in html, q
    assert "\t" not in html and "  " not in html, ("tab/double space", q)
    assert "<sup>o</sup>" not in html and "stk" not in html, q
    assert not re.search(r"\b(rxn|eqm|conc|soln|ppt|temp|amt|mins)\b|L\.E\.|L\.H\.S", html), ("short form", q)
    assert not re.search(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻₀-₉]", html), ("unicode super/subscript", q)
    assert not re.search(r"<(?![/a-z])", html), ("bare <", q)

(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(ASSETS, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_key.json").write_text(json.dumps({str(k): v for k, v in KEY.items()}, indent=1), encoding="utf-8")
print("OK: 30 solutions, key %s, %d answer snips" % ("".join(KEY[i] for i in range(1, 31)), len(ASSETS)))
