"""SAJC 2024 H2 P1 (9729/01, 30 MCQ): typed worked solutions + answer key.

SOURCE: the school's answer copy of the paper (FINALANS docx + Word PDF), explanations in blue under each
question.  Two drawn answers are snipped (crop_sajc24_p1_answers.py: Q18, Q19); the rest is typed here.

Run:  python3 -m ingest.build_sajc24_p1_answers <answers.pdf> <outdir>
Writes worked_solutions.json, answer_assets.json, answer_key.json.

Departures from the school's text (told to the user 2026-12-25, "please proceed"):
  Q2, Q15  "Option 1/2/3" -> "Statement 1/2/3"
  Q5   2/3 = 0.66 -> 0.67
  Q13  "taking 25 cm3 of each" added
  Q19  "highlighted in yellow" -> underlined
  Q30  "Y- + e- -> Y" -> Y+
  typos and grammar (V2/, moldm-3, "by Le", "every ... bonds", "aldehyde are", etc.)
  Q29  "+1.23 V" KEPT as printed (user ruling: it is what explains Cl- over H2O; overpotential is not in 9476)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

PDF, OUT = sys.argv[1], Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

#        1-10          11-20         21-30
KEY = dict(enumerate("ACBCDCBDCB" "DBBCDBBABD" "DBADBDCABC", 1))
MINUS, DELTA = "−", "∆"


def fx(s):
    s = s.replace(" < ", " &lt; ")
    s = re.sub(r"~([^~]*)~", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([^^]*)\^", lambda m: "<sup>%s</sup>" % m.group(1).replace("-", MINUS), s)
    s = s.replace("<->", "⇌").replace("->", "→").replace("@", DELTA)
    s = re.sub(r"Cl(?![a-z])", 'C<i class="el">l</i>', s)
    s = re.sub(r"(?<![A-Za-z])Al(?![a-z])", 'A<i class="el">l</i>', s)
    s = s.replace("LiAlH", 'LiA<i class="el">l</i>H')
    return s


def fr(n, d):
    return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (fx(n), fx(d))


def RT(x):
    return '<span class="sqrt"><span class="rad">%s</span></span>' % fx(x)


def P(s):
    return '<p><span class="ans">%s</span></p>' % fx(s)


def PC(s):
    # left-aligned on the user's ruling (2026-12-07): working lines are NOT centred in this paper
    return '<p><span class="ans">%s</span></p>' % fx(s)


def UL(items):
    return '<ul>%s</ul>' % "".join("<li>%s</li>" % fx(i) for i in items)


def TBL(rows):
    return '<table class="cmp">%s</table>' % "".join(
        "<tr>%s</tr>" % "".join("<td>%s</td>" % fx(c) for c in r) for r in rows)


ASSETS = []


def IMG(q):
    k = 1 + sum(1 for a in ASSETS if a["question"] == q)
    path = "SAJC_H2_P1_Q%d_ans-%d_2024.png" % (q, k)
    ASSETS.append({"question": q, "slot": "ans-%d" % k, "path": path, "offset": k})
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % path


SUPSTD = '<sup><span class="pl-sym">⦵</span></sup>'
ES = "<i>E</i>" + SUPSTD
HS = "∆<i>H</i>" + SUPSTD


def O(letter):
    return "Option <b>%s</b>" % letter


def ST(n):
    return "Statement <b>%s</b>" % n


def B(x):
    return "<b>%s</b>" % x


SOL = {}

SOL[1] = [
    PC("Total number of electrons in Na^+^ = 11 - 1 = 10".replace(" - ", " − ")),
    PC("Total number of electrons in N~3~^-^ = (7 × 3) + 1 = 22"),
]
SOL[2] = [
    P(ST("1") + " is wrong as the valence shell is n = 3, which consists of s, p and d orbitals. The d orbitals are "
      "empty though."),
    P(ST("2") + " is correct as the valence electronic configuration of the element after " + B("Y") + " is "
      "3s^2^3p^4^, where there is interelectronic repulsion between the paired electrons and this outweighs the "
      "increase in nuclear charge across the period. Hence, the 1st ionisation energy will be lower than that of "
      + B("Y") + "."),
    P(ST("3") + " is correct as " + B("Y") + " is P which has a valency of 3. Mg has a valency of 2."),
]
SOL[3] = [
    P(O("A") + " is correct as the open structure (owing to the hydrogen bonds between water molecules) results in "
      "a larger volume occupied than liquid water and hence, the density of ice is smaller than that of water."),
    P(O("B") + " is incorrect as the open structure does not change the mass."),
    P(O("C") + " is correct as each O atom will use its 2 lone pairs of electrons to form 2 hydrogen bonds in ice."),
    P(O("D") + " is correct as around each O atom, there are 2 covalent bonds to H atoms and 2 hydrogen bonds to H "
      "atoms, resulting in a tetrahedral arrangement."),
]
SOL[4] = [
    P("Given that <i>n</i> and <i>R</i> are constant (<i>n</i> is constant because the gas did not react), " +
      fr("<i>p</i>~1~<i>V</i>~1~", "<i>T</i>~1~") + " = " + fr("<i>p</i>~2~<i>V</i>~2~", "<i>T</i>~2~") +
      ". Temperature must be in K when using this formula."),
    PC(fr("16<i>V</i>", "300") + " = " + fr("40(0.5<i>V</i>)", "<i>T</i>~2~")),
    PC("<i>T</i>~2~ = 375 K = <u>102 °C</u>"),
]
SOL[5] = [
    TBL([["", "Na", "Mg", "Al", "Si", "P"],
         ["Chlorides of Period 3", "NaCl", "MgCl~2~", "AlCl~3~", "SiCl~4~", "PCl~5~"],
         ["Fraction", "1/1 = 1", "1/2 = 0.5", "1/3 = 0.33", "1/4 = 0.25", "1/5 = 0.2"],
         ["Oxides of Period 3", "Na~2~O", "MgO", "Al~2~O~3~", "SiO~2~", "P~4~O~10~"],
         ["Fraction", "2/1 = 2", "1/1 = 1", "2/3 = 0.67", "1/2 = 0.5", "4/10 = 0.4"]]),
]
SOL[6] = [
    PC("Cu~2~O + H~2~SO~4~ -> H~2~O + SO~4~^2-^ + Cu + Cu^2+^"),
    P("To get 1 mol of Cu and 1 mol of Cu^2+^,"),
    PC("Cu^+^ + e^-^ -> Cu --- (1)"),
    PC("Cu^+^ -> Cu^2+^ + e^-^ --- (2)"),
    PC("(1) + (2): 2Cu^+^ -> Cu + Cu^2+^ (2Cu^+^ came from 1 mol of Cu~2~O)"),
]
SOL[7] = [
    PC("<i>q</i> = 200 × 4.18 × (66 − 18) = 40 128 J"),
    PC("<i>q</i> (100%) = " + fr("100 × 40 128", "55") + " = 72 960 J"),
    PC("Total energy released per gram of fuel burnt = " + fr("72 960", "2") + " = 36 480 J"),
]
SOL[8] = [
    P(ST("1") + " is wrong as step I should be 2 × enthalpy change of formation of BrF~3~(l)."),
    P(ST("2") + " is wrong as both intermolecular permanent dipole-permanent dipole interactions and "
      "instantaneous dipole-induced dipole interactions are broken."),
    P(ST("3") + " is correct."),
]
SOL[9] = [
    P("This question is an example of autocatalysis. The rate increases after time <i>t</i> because a sufficient "
      "concentration of Mn^2+^ is produced to catalyse the reaction."),
]
SOL[10] = [
    P("The half-life of a first order reaction is constant and therefore independent of the [reactant] or initial "
      "pressure of azomethane. In the first experiment, 20 min is actually the half-life of the reaction. For the "
      "second experiment, even though the initial pressure doubled, 20 min is still the half-life, which means that "
      "the pressure of azomethane will be halved (i.e. 1/2 × 600 = 300 Pa)."),
]
SOL[11] = [
    TBL([["", "N~2~O~4~(g)", "⇌", "2NO~2~(g)"],
         ["Initial amount / mol", "1", "", "0.2"],
         ["Change in amount / mol", "−0.24", "", "+0.48"],
         ["Equilibrium amount / mol", "0.76", "", "0.68"]]),
    PC("<i>K</i>~c~ = " + fr("(0.68/2)^2^", "(0.76/2)") + " = 0.304"),
    P(ST("1") + " is correct."),
    P(ST("2") + " is wrong."),
    P("Since <i>n</i>~total~ is greater at equilibrium, the pressure should be higher. " + ST("3") + " is wrong."),
]
SOL[12] = [
    PC("[H^+^] = 2 × " + fr("10", "1000") + " × 0.01 ÷ " + fr("100", "1000") + " = 0.00200 mol dm^-3^"),
    PC("pH = −lg [H^+^] = 2.698 ≈ 2.70"),
]
SOL[13] = [
    P("Taking 25 cm^3^ of each solution:"),
    P("Mixture " + B("1") + " consists of 0.0025 mol HOOC–COOH and 0.0025 mol HOOC–COO^-^: acidic buffer."),
    P("Mixture " + B("2") + " consists of 0.0025 mol CH~3~NH~2~ and 0.0025 mol CH~3~NH~3~^+^: basic buffer."),
    P("Mixture " + B("3") + " consists of 0.0025 mol Na~2~SO~4~: neutral salt."),
]
SOL[14] = [
    PC("H~2~S ⇌ H^+^ + HS^-^ --- (1)"),
    PC("HS^-^ ⇌ H^+^ + S^2-^ --- (2)"),
    P("When KOH is added, [H^+^] decreases. By Le Chatelier’s Principle, the position of equilibrium (2) shifts "
      "right to produce more S^2-^."),
    PC("ZnS ⇌ Zn^2+^ + S^2-^ --- (3)"),
    P("As [S^2-^] increases, by Le Chatelier’s Principle, the position of equilibrium (3) shifts left to form more "
      "ZnS. Hence, the solubility of ZnS decreases as pH is increased."),
]
SOL[15] = [
    P(ST("1") + " is wrong as the oxidation state of Pt should be +2. The complex is overall electrically neutral "
      "while the ligands exist as NH~3~ (0 charge) and Cl^-^."),
    P(ST("2") + " is correct as the 2 NH~3~ or 2 Cl^-^ can either be on the same side or on opposite sides in the "
      "complex."),
    P(ST("3") + " is wrong as the type of reaction is ligand exchange. With H~2~O as the new ligand, it will affect "
      "the extent of d-splitting, thus affecting the energy gap."),
]
SOL[16] = [
    P("CO produced from the incomplete combustion of fuel will reduce NO to form N~2~, while it itself is oxidised "
      "to form CO~2~. N~2~ and CO~2~ are less harmful than NO and CO."),
]
SOL[17] = [
    P(ST("1") + " is correct."),
    P("Ratio of CH~2~ClCH~2~CH(CH~3~)CH~3~ : CH~3~CHClCH(CH~3~)CH~3~ : CH~3~CH~2~CCl(CH~3~)CH~3~ : "
      "CH~3~CH~2~CH(CH~3~)CH~2~Cl is (3 × 1) : (2 × 7) : (1 × 21) : (6 × 1)."),
    P(ST("2") + " is correct as the excess alkane means that it is less likely for multiple substituted products "
      "to be formed."),
    P(ST("3") + " is wrong as there are 2 constitutional isomers that have a chiral carbon and can therefore "
      "exhibit enantiomerism: CH~3~C*HClCH(CH~3~)CH~3~ and CH~3~CH~2~C*H(CH~3~)CH~2~Cl."),
]
SOL[18] = [
    P(ST("1") + " is correct as shown."),
    IMG(18),
    P(ST("2") + " is wrong because C=C is within a ring and therefore, the trans isomer will experience ring "
      "strain. Hence, there is no cis-trans isomerism."),
    P(ST("3") + " is wrong because the lone pair of electrons on O will delocalise towards C=C, resulting in C–OH "
      "having partial double bond character, making it harder to break. As such, there is no nucleophilic "
      "substitution with PCl~5~."),
    P(ST("4") + " is wrong because 1 of the C=O belongs to an ester functional group, which can only be reduced by "
      "LiAlH~4~."),
]
SOL[19] = [
    P("Each side chain has 3 double bonds initially. After hydrogenation, 1 side chain has 2 double bonds and 2 "
      "side chains have 1 double bond."),
    PC("(3 × 3) − (2 + 2) = 5 C=C which participated in hydrogenation"),
    P(B("OR")),
    P("For CH~3~(CH~2~)~3~CH=CH–CH=CH–CH=CH(CH~2~)~7~CO~2~ -> "
      "CH~3~(CH~2~)~4~CH=CH–CH~2~–CH=CH(CH~2~)~7~CO~2~, the following must happen."),
    IMG(19),
    P("Hence, 1 mol of H~2~ is needed."),
    P("For CH~3~(CH~2~)~3~<u>CH=CHCH=CH</u>CH=CH(CH~2~)~7~CO~2~ -> CH~3~(CH~2~)~7~CH=CH(CH~2~)~7~CO~2~, this means "
      "that the underlined C=C must undergo addition with H~2~. Number of moles of H~2~ required = 2 × 2 (for 2 "
      "side chains) = 4"),
    P("Total amount of H~2~ = 1 + 4 = 5 mol"),
]
SOL[20] = [
    P("The delocalisation of π electrons results in every carbon–carbon bond having partial double bond character "
      "and therefore, they will all have the same strength."),
]
SOL[21] = [
    P("Options " + B("A") + " and " + B("C") + " are wrong because aldehydes are used instead of ketones."),
    P(O("B") + " is wrong because it should be the –H on the C adjacent to C=O which is acidic, not the –H on the C "
      "adjacent to the O of the ester."),
]
SOL[22] = [
    P("C–F is too strong to be broken, unlike C–Cl. Therefore, Cl will be substituted to form OH."),
]
SOL[23] = [
    P("C~6~H~5~OH is less acidic than CH~3~COOH because CH~3~COO^-^ is resonance stabilised where the negative "
      "charge is delocalised over the O–C–O bond, making it more stable than C~6~H~5~O^-^ where the negative charge "
      "is delocalised into the benzene ring."),
    P("CH~3~COCl undergoes hydrolysis in water, forming CH~3~COOH and HCl. Thus, an aqueous solution of CH~3~COCl "
      "is the most acidic."),
]
SOL[24] = [
    P("KMnO~4~ will result in the strong oxidation of C=C in " + B("Y") + " and oxidation of the secondary alcohol "
      "in " + B("Z") + ", thus giving the same observation of purple KMnO~4~ being decolourised."),
    P("K~2~Cr~2~O~7~ will only result in the oxidation of the secondary alcohol in " + B("Z") + "."),
    P(B("Z") + " has CH~3~C(=O)– which can undergo oxidation with alkaline I~2~(aq)."),
]
SOL[25] = [
    P(B("A") + " is wrong. While –COOH becomes –COO^-^, the 2 –NH~3~^+^ groups remain and therefore, there is no "
      "zwitterion. Instead, the overall charge is 1+."),
    P(B("B") + " is correct as the N directly bonded to benzene means that its lone pair of electrons will "
      "delocalise into the ring, making it more susceptible towards electrophilic substitution. Hence, melphalan "
      "will undergo multiple substitution, with –Br replacing –H at the 2- and 6-positions. This will require 2 "
      "moles of Br~2~."),
    P(B("C") + " is wrong as in the absence of heat, C–Cl did not break to give Cl^-^. Hence, no white precipitate "
      "can be observed."),
    P(B("D") + " is wrong as only 3 moles of OH^-^ are needed for the neutralisation with fully protonated "
      "melphalan."),
]
SOL[26] = [
    P("Step 1: must distil with K~2~Cr~2~O~7~ to isolate the aldehyde product."),
    P("Step 2: nucleophilic addition requires the use of cold HCN with trace KCN."),
    P("Step 3: acidic hydrolysis is needed to form the hydroxy acid (lactic acid), as alkaline hydrolysis will "
      "result in the –COOH being neutralised to –COO^-^."),
]
SOL[27] = [
    P("When mixed together, H~2~SO~4~ and KOH will undergo neutralisation. Since H^+^ is in excess, it will be used "
      "to protonate the amino group of the amino acid, thus forming –NH~3~^+^. –COOH remains intact as it is a "
      "weaker acid than H~2~SO~4~ and therefore does not react with KOH first."),
]
SOL[28] = [
    P("CO~3~^2-^ is able to form more extensive ion-dipole interactions with water molecules, thus releasing the "
      "most energy, and so is the most soluble."),
]
SOL[29] = [
    P("In concentrated NaCl solution, the high [Cl^-^] will shift the following equilibrium position left."),
    PC("Cl~2~(g) + 2e^-^ ⇌ 2Cl^-^(aq)"),
    P("Its electrode potential (<i>E</i>) will become less positive than +1.23 V and hence, Cl^-^ will be "
      "oxidised."),
    PC("At the cathode: 2H~2~O + 2e^-^ -> H~2~ + 2OH^-^"),
    PC("At the anode: 2Cl^-^ -> Cl~2~ + 2e^-^"),
    PC("Overall equation: 2H~2~O + 2Cl^-^ -> Cl~2~ + H~2~ + 2OH^-^"),
]
SOL[30] = [
    PC("X^2+^ + 2e^-^ -> X"),
    PC("Y^+^ + e^-^ -> Y"),
    PC("<i>Q</i> = <i>It</i>"),
    P("For <i>It</i> coulombs of electricity, " + fr("<i>It</i>", "96500") + " mol of e^-^ are transferred."),
    PC("Amount of X formed = " + fr("<i>It</i>", "2(96500)") + " mol"),
    PC("Mass of X = " + fr("<i>It</i>", "2(96500)") + " × 1 g"),
    PC("Amount of Y formed = " + fr("<i>It</i>", "96500") + " mol"),
    PC("Mass of Y = " + fr("<i>It</i>", "96500") + " × 2 g"),
    PC("Mass ratio of X : Y = (1/2) : 2 = 1 : 4"),
]

# ------------------------------------------------------------------- output
assert sorted(SOL) == list(range(1, 31))
out = {str(q): '<div class="worked-solution">\n%s\n</div>' % "\n".join(SOL[q]) for q in sorted(SOL)}

txt = subprocess.run(["pdftotext", "-layout", PDF, "-"], capture_output=True, text=True, check=True).stdout
heads = re.findall(r"Ans:\s*([A-D])\b", txt)
assert dict(enumerate(heads, 1)) == KEY, ("school 'Ans:' lines", "".join(heads))
assert len(ASSETS) == 2
for q, html in out.items():
    own = len(re.findall(r'data-asset="SAJC_H2_P1_Q%s_ans-' % q, html))
    assert own == sum(1 for a in ASSETS if a["question"] == int(q)), q
    plain = re.sub(r"<[^>]+>", "", html)
    assert not re.findall(r"[~^@]|->", plain), ("unconverted notation", q)
    assert "%s" not in html and "\t" not in html and "  " not in html, q
    assert not re.search(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻₀-₉]", html), ("unicode super/subscript", q)
    assert not re.search(r"<(?![/a-z])", html), ("bare <", q)

(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(ASSETS, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_key.json").write_text(json.dumps({str(k): v for k, v in KEY.items()}, indent=1), encoding="utf-8")
print("OK: 30 solutions, key %s, %d answer snips" % ("".join(KEY[i] for i in range(1, 31)), len(ASSETS)))
