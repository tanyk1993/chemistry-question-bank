"""TJC 2024 H2 P1 (9729/01): typed worked solutions + answer key.

usage: python3 -m ingest.build_tjc24_p1_answers <outdir>
Writes worked_solutions.json, answer_assets.json, answer_key.json.  Figures are cut by crop_tjc24_p1_answers.py.

User rulings (2026-12-29): Q17 drop "Although both are carbon-carbon single bonds"; Q24 replace the "ester" line with the
user's own explanation; Q16 add that 2 and 3 are identical; Q19 leave the school's mechanism as it is.
Standing: typos and grammar fixed, short forms spelt out (eqm, LCP, rxn, id-id, aq, mpt), "Answer: X" lines dropped.
"""
import json
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
KEY = dict(enumerate("CABCDCDCAC" "BBACDDBACD" "BBABDBDDAA", 1))
MINUS, TIMES, DELTA = "−", "×", "∆"
CHANGES = []


def fx(s):
    """mini-notation -> html:  H~2~O  x^2+^  ->  <->  @H  (l) Cl Al LiAlH"""
    s = re.sub(r"~([^~]*)~", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([^^]*)\^", lambda m: "<sup>%s</sup>" % m.group(1).replace("-", MINUS), s)
    s = s.replace("<->", "⇌").replace("->", "→").replace("@", DELTA)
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


def _reg(q, k):
    path = "TJC_H2_P1_Q%d_ans-%d_2024.png" % (q, k)
    ASSETS.append({"question": q, "slot": "ans-%d" % k, "path": path,
                   "offset": 1 + sum(1 for a in ASSETS if a["question"] == q)})
    return path


def IMG(q, k):
    """figure on its own line"""
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % _reg(q, k)


INLINE_STYLE = "display:inline;vertical-align:middle;margin:0 .15em;border:0"


def IMGL(q, k):
    """figure inline in a sentence (the stylesheet makes img.ws-fig a block, so override it)"""
    return '<img class="ws-fig" data-asset="%s" alt="" style="%s">' % (_reg(q, k), INLINE_STYLE)


def IMGI(q, k):
    """figure inside a table cell or a sentence"""
    return '<img class="ws-fig" data-asset="%s" alt="">' % _reg(q, k)


OK = "✓"
NO = "✗"
STD = '<span class="pl-sym">⦵</span>'
E_STD = "<i>E</i>" + STD
DH = "@<i>H</i>"
DS = "@<i>S</i>"
DG = "@<i>G</i>"
KSP = "<i>K</i>~sp~"
LL = "<i>L</i>"


def O(letter):
    return "Option <b>%s</b>" % letter


def ST(n):
    return "Statement <b>%s</b>" % n



SOL = {}
E0 = "<i>E</i>" + '<sup><span class="pl-sym">⦵</span></sup>'
ZW = "^+^H~3~NCH~2~CO~2~^-^"

SOL[1] = [P("Chlorine radical is a chlorine atom. The proton number = electron number = 17."),
          P("The neutron number = nucleon number − proton number = 35 − 17 = 18")]
SOL[2] = [TBL([["", "Cation", "Number of e^-^", "Anion", "Number of e^-^"],
               ["1", "K^+^", "19 − 1 = 18", "O~2~^2-^", "(2 × 8) + 2 = 18"],
               ["2", "Na^+^", "11 − 1 = 10", "N~3~^-^", "3(7) + 1 = 22"],
               ["3", "NH~4~^+^", "7 + 4 − 1 = 10", "F^-^", "9 + 1 = 10"],
               ["4", "K^+^", "19 − 1 = 18", "CO~3~^2-^", "6 + 3(8) + 2 = 32"]])]
SOL[3] = [P("Arsenic (As) and antimony (Sb) are in Group 15 and have 5 valence electrons in their valence shell. The sixth "
            "ionisation energies of As and Sb involve the removal of an electron from an inner electron shell, hence the values "
            "are large → options <b>A</b> and <b>B</b>."),
          P("Sb is in a Period below As, so the electron to be removed from Sb is further from the nucleus and hence less "
            "strongly attracted. Hence, the sixth ionisation energy indicated in <b>B</b> is for Sb.")]
SOL[4] = [P("<i>w</i>: 4 bond pairs, 0 lone pairs (tetrahedral)"), P("<i>x</i>: 2 bond pairs, 2 lone pairs (bent)"),
          P("<i>y</i>: 3 bond pairs, 0 lone pairs (trigonal planar)"), P("<i>z</i>: 3 bond pairs, 1 lone pair (trigonal pyramidal)")]
SOL[5] = [P("<b>A</b> and <b>C</b>: There are only 4 electrons around Be in BeCl~2~, hence it is electron deficient. It can "
            "accommodate another 2 pairs of electrons from N to achieve an octet."),
          P("<b>B</b>: A dative bond is the same as a single covalent bond (strength and length)."),
          P("<b>D</b>: The compound formed has no more lone pairs of electrons on N available for hydrogen bonding.")]
SOL[6] = [
    P("<b>A</b>: Incorrect. |lattice energy| ∝ " + fr("<i>q</i>~+~<i>q</i>~−~", "<i>r</i>~+~ + <i>r</i>~−~") +
      ". Since <i>r</i>(K^+^) > <i>r</i>(Na^+^), Na~2~O has a higher melting point."),
    P("<b>B</b>: Incorrect. AlF~3~ is ionic while AlCl~3~ has a simple molecular structure, so AlF~3~ has a higher melting "
      "point, as a large amount of energy is needed to break the strong ionic bonds compared to breaking the weak "
      "instantaneous dipole–induced dipole attractions between AlCl~3~ molecules."),
    P("<b>C</b>: Correct. NH~2~CH~2~CO~2~H exists as zwitterions " + ZW + " held together by strong electrostatic forces of "
      "attraction, whereas HOCH~2~CO~2~H molecules are held together by weaker hydrogen bonding. More energy is needed to "
      "break ionic bonds than hydrogen bonds. Hence, NH~2~CH~2~CO~2~H has a higher melting point."),
    P("<b>D</b>: Incorrect. " + IMGL(6, 1) + " forms more extensive intermolecular hydrogen bonds, which require more energy "
      "to overcome, hence it has a higher melting point."),
    P("On the other hand, due to intramolecular hydrogen bonding, " + IMGL(6, 2) + " forms less extensive intermolecular "
      "hydrogen bonds, which require less energy to overcome, hence it has a lower melting point."),
    IMG(6, 3)]
SOL[7] = [P("Number of moles of VO~2~^+^ = " + fr("25", "1000") + " × 0.1 = 2.5 × 10^-3^ mol"),
          P("Number of moles of Zn = " + fr("0.245", "65.4") + " = 3.75 × 10^-3^ mol"),
          P("2VO~2~^+^ ≡ 3Zn ≡ 6e^-^"), P("VO~2~^+^ ≡ 3e^-^"),
          P("Oxidation state of V in the product = +2, hence V^2+^ is formed.")]
SOL[8] = [P("Charles’ Law states that <i>V</i> ∝ <i>T</i>, hence the graph should be a straight line with a positive gradient. "
            "<i>V</i> will be 0 at 0 K, not at 0 °C, so the graph of <i>V</i> against <i>T</i>/°C does not pass through the origin."),
          P("Option <b>A</b> shows the correct relationship between <i>P</i> and " + fr("1", "<i>V</i>") + ", as indicated by Boyle’s Law.")]
SOL[9] = [P("Each mineral behaves as a mixture of two carbonate compounds."),
          TBL([["mineral", "formula", "behaves as a mixture of"],
               ["barytocite", "BaCa(CO~3~)~2~", "1 mol BaCO~3~ and 1 mol CaCO~3~"],
               ["dolomite", "CaMg(CO~3~)~2~", "1 mol CaCO~3~ and 1 mol MgCO~3~"],
               ["huntite", "Mg~3~Ca(CO~3~)~4~", "3 mol MgCO~3~ and 1 mol CaCO~3~"]]),
          P("The effectiveness of each of the three minerals as a fire retardant is dependent on its ease of thermal "
            "decomposition to produce CO~2~, which smothers the fire."),
          P("The ease of thermal decomposition of the minerals is dependent on the charge density and hence the polarising power "
            "of the respective Group II metal ions (Ba^2+^, Ca^2+^ and Mg^2+^). The order of effectiveness as fire retardant, "
            "from best to worst, corresponds to the order of <u>decreasing</u> polarising power of the Group II metal ions: "
            "Mg^2+^, Ca^2+^, Ba^2+^."),
          P("Huntite is a more effective fire retardant than dolomite as huntite contains more MgCO~3~ and hence it produces more "
            "CO~2~ upon complete thermal decomposition.")]
SOL[10] = [P("2nd ionisation energy means that the 2nd electron is removed. The big drop in 2nd ionisation energy from <b>T</b> "
             "to <b>U</b> means that the 2nd electron in <b>T</b> is removed from an inner electron shell. <b>T</b> has 1 valence "
             "electron and is in Group 1. Hence <b>U</b> is in Group 2 and is Mg."),
           P("Option <b>1</b>: Incorrect. Atomic radius decreases across the period."),
           P("Option <b>2</b>: Correct. The chloride of <b>W</b> is SiCl~4~, which undergoes hydrolysis in water to form an acidic "
             "solution. The acid reacts with the Mg strip to form H~2~ gas, which is observed as effervescence."),
           P("Option <b>3</b>: Correct. The oxide of <b>U</b> is MgO, which forms a solution of pH 9.")]
SOL[11] = [P("Amount of H~2~ = 0.5 mol"),
           P("<b>A</b>: amount of Na = 23.0/23.0 = 1 mol"),
           P("<b>B</b>: amount of He = 1/4 = 0.25 mol; amount of electrons = 0.25 × 2 = 0.5 mol"),
           P("<b>C</b>: amount of Na~2~CO~3~ = 26.5/106 = 0.25 mol; amount of ions = 0.25 × 3 = 0.75 mol"),
           P("<b>D</b>: amount of CO~2~ = 1 mol; amount of molecules = 1 mol")]
SOL[12] = [P("The number of moles of H~2~O formed from the neutralisation reaction in both experiments is the same (0.025 mol). "
             "Thus the heat evolved in both experiments is the same. However, since the total volume is doubled for the 2nd "
             "experiment, @<i>T</i> is halved, i.e. 3.5 °C.")]
SOL[13] = [P("<b>A</b>: 1.125 × 10^-5^ = 1.5 × 10^-3^ (0.3<i>x</i>)<br><i>x</i> = 0.025"),
           P("<b>B</b>: 2-bromo-2-methylpropane is a tertiary halogenoalkane and is likely to undergo the S~N~1 mechanism instead of S~N~2."),
           P("<b>C</b>: rate = <i>k</i>[R][HS^-^]<br>1.5 × 10^-5^ = <i>k</i>(0.1)(0.1)<br><i>k</i> = 1.5 × 10^-3^"),
           P("<b>D</b>: When either [R] or [HS^-^] is doubled, the initial rate is doubled. Hence, it is first order with respect "
             "to both [R] and [HS^-^]. Hence, both R and HS^-^ are involved in the rate determining step.")]
SOL[14] = [P("The graph shows that the rate is independent of [P], i.e. a zero order reaction."),
           P("<b>A</b>: The units of the rate constant are mol dm^-3^ s^-1^."),
           P("<b>B</b>: The graph should be"), IMG(14, 1),
           P("<b>C</b>: The rate constant is not affected by concentration changes."),
           P("<b>D</b>: A higher temperature results in a faster rate of reaction and a larger rate constant.")]
SOL[15] = [P("<b>A</b>: Incorrect."),
           TBL([["", "A(g)", "+ 3B(g)", "⇌ 2C(g)"],
                ["Initial / mol", "2.00", "6.00", "2.40"],
                ["Change / mol", "+0.32", "+3(0.32)", "−2(0.32)"],
                ["Equilibrium / mol", "2.32", "6.96", "1.76"]]),
           P("[C] at equilibrium = " + fr("1.76", "2") + " = 0.880 mol dm^-3^"),
           P("<b>B</b>: Incorrect. When volume increases, the pressure decreases, which will affect the position of equilibrium "
             "but not the equilibrium constant."),
           P("<b>C</b>: Incorrect. The units of the equilibrium constant are mol^-2^ dm^6^."),
           P("<b>D</b>: Correct. When pressure decreases due to an increase in volume, by Le Chatelier's principle, the position "
             "of equilibrium shifts to the left to favour the reaction that produces a greater number of moles of gas. "
             "Therefore, the equilibrium amount of A will increase.")]
SOL[16] = [P("<b>A</b>: The molecules are stereoisomers. Molecules <b>2</b> and <b>3</b> are identical, and each is a stereoisomer of molecule <b>1</b>."),
           P("<b>B</b>: Molecule <b>1</b> does not have a plane of symmetry."), IMG(16, 1),
           P("<b>C</b> and <b>D</b>: Only molecule <b>1</b> is optically active. Molecules <b>2</b> and <b>3</b> have an internal "
             "plane of symmetry and are optically inactive."), IMG(16, 2)]
SOL[17] = [IMG(17, 1),
           P("C=C in rings do not exhibit cis-trans isomerism. The number of stereoisomers is 2^3^."),
           P("The sigma bond formed between C1-C2 is due to sp^2^-sp^2^ overlap whereas that between C4-C5 is due to sp^3^-sp^3^ "
             "overlap. The former has a shorter bond length as the sp^2^ orbital has a higher s character, resulting in more "
             "effective overlap."),
           P("As lithium aluminium hydride only reduces the ketone, the product still contains C=C (sp^2^ hybridised).")]
SOL[18] = [P("<b>A</b>: Correct. The three monobrominated products are:"), IMG(18, 1),
           P("<b>B</b>: Incorrect. The monobrominated product, C~7~H~13~Br, can be formed in both the propagation and termination steps."),
           P("<b>C</b>: Incorrect. Hydrogen cannot be formed."),
           P("<b>D</b>: Incorrect. Only a brief exposure to uv light is required, as a chain reaction occurs in the propagation "
             "step to generate more radicals.")]
SOL[19] = [IMG(19, 1)]
SOL[20] = [P("<b>A</b>: Incorrect, as the alcohol is the nucleophile. P has a δ+ charge due to the electronegative Cl atoms and "
             "is attacked by the electron-rich O atom in the alcohol."),
           P("<b>B</b>: Incorrect, as PCl~3~ will be hydrolysed in water."),
           P("<b>C</b>: Incorrect, as step 2 follows an S~N~2 mechanism (deduced from the inversion of stereochemistry)."),
           P("<b>D</b>: From the end product, there is an inversion of configuration. Step 2 follows an S~N~2 mechanism in which "
             "the transition state is trigonal bipyramidal about a C atom.")]
SOL[21] = [P("Option <b>1</b>: Correct."),
           P("CH~3~COOCH~2~CH~3~ undergoes alkaline hydrolysis to form CH~3~COO^-^ + CH~3~CH~2~OH (which further reacts with "
             "alkaline aqueous iodine to form CHI~3~)."),
           P("Option <b>2</b>: Correct."),
           P("CH~3~CH(OH)CHI~2~ reacts with alkaline aqueous iodine to form CHI~3~ and CH~3~COO^-^."),
           P("Option <b>3</b>: Incorrect."),
           P("CH~3~CH~2~CH(OH)CH~3~ reacts with alkaline aqueous iodine to form CHI~3~ and CH~3~CH~2~COO^-^.")]
SOL[22] = [P("Nucleophilic addition is a 2-step reaction where the 1st step is the slow step (formation of the anion intermediate), "
             "so the 1st <i>E</i>~a~ will be larger than the 2nd <i>E</i>~a~."),
           P("CH~3~CHO + HCN → CH~3~CH(CN)(OH)"),
           P("Bonds broken: C=O (740) and C−H (410)<br>Bonds formed: C−O (360), O−H (460) and C−C (350)"),
           P("Enthalpy change of reaction = −20 kJ mol^-1^ (exothermic reaction)")]
T = "✓"
SOL[23] = ['<table class="cmp"><tr><td><b>Reagent</b></td>%s</tr>%s</table>' % (
    "".join("<td>%s</td>" % IMGI(23, k) for k in (1, 2, 3, 4)),
    "".join("<tr><td>%s</td>%s</tr>" % (fx(n), "".join("<td>%s</td>" % (T if i in on else "") for i in range(1, 5)))
            for n, on in (("2,4-DNPH", (1, 4)), ("Fehling’s", (1,)), ("Sodium", (2, 3)), ("KMnO~4~ / OH^-^", (1, 3)))))]
SOL[24] = [P("CH~3~CHFCO~2~H is the most acidic. The electron-withdrawing F disperses the negative charge on oxygen and "
             "stabilises the anion formed."),
           P("CH~3~CH~2~OH is the least acidic. In the conjugate base of CH~3~CH~2~OH, the presence of the electron-donating alkyl "
             "group intensifies the negative charge on O and thus makes the conjugate base less stable.")]
SOL[25] = [P("The lower the p<i>K</i>~b~, the stronger the base."),
           P("Hence, the molecules should be arranged from the weakest base to the strongest base."),
           P(IMGL(25, 1) + " is the least basic due to the close proximity of the electron-withdrawing Cl atom, which decreases "
             "the electron density on the N atom."),
           P(IMGL(25, 2) + " is the most basic due to the presence of two electron-releasing groups, and the absence of any "
             "electron-withdrawing groups.")]
SOL[26] = [P("<b>A</b>, <b>D</b>: An amine and a carboxylate salt cannot be obtained after <u>acidic</u> hydrolysis."),
           P("<b>C</b>: Not possible, as the amide bond will be hydrolysed. Also, amides are neutral and will not be protonated.")]
SOL[27] = [P("[O]: 2Cl^-^ → Cl~2~ + 2e^-^ &emsp; " + E0 + " = +1.36 V<br>[R]: NO~3~^-^ + 4H^+^ + 3e^-^ → NO + 2H~2~O &emsp; " +
             E0 + " < +1.36 V (since " + E0 + "~cell~ is negative)"),
           P("<b>A</b>, <b>B</b>: When [Cl^-^] is increased, the position of equilibrium Cl~2~ + 2e^-^ <-> 2Cl^-^ shifts to the "
             "left to decrease [Cl^-^], favouring the oxidation reaction. <i>E</i>(Cl~2~/Cl^-^) becomes less positive than +1.36 V."),
           P("<b>B</b>, <b>C</b>: When [H^+^] and/or [NO~3~^-^] is increased, by Le Chatelier's principle, the position of the "
             "equilibrium NO~3~^-^ + 4H^+^ + 3e^-^ <-> NO + 2H~2~O shifts to the right to decrease [H^+^]/[NO~3~^-^], favouring "
             "the reduction reaction. <i>E</i>(NO~3~^-^/NO) becomes more positive."),
           P("<b>D</b>: AgCl is a sparingly soluble salt and does not increase [Cl^-^] to a large extent.")]
SOL[28] = [P("Option <b>1</b>: Correct. Cu^2+^ is reduced at the cathode and Cu is deposited on the cathode."),
           P("Option <b>2</b>: Incorrect. The Cu electrode is oxidised at the anode. Hence O~2~ gas is not produced."),
           P("Option <b>3</b>: Incorrect. For each Cu^2+^ discharged at the cathode, a Cu^2+^ is generated at the anode. Thus, the "
             "number of Cu^2+^ ions in the CuSO~4~ solution remains the same. Due to this, there will be no change in the "
             "intensity of the blue colour of the CuSO~4~ solution.")]
SOL[29] = [P("Options <b>1</b>, <b>2</b>: With reference to data from the <i>Data Booklet</i>, the values are relatively constant."),
           P("Option <b>3</b>: Transition elements can exhibit a variety of oxidation states due to the close proximity in energy of "
             "the 3d and 4s electrons. Thus, both 3d and 4s electrons are available for bond formation (both ionic and covalent).")]
SOL[30] = [P("<b>A</b>: Incorrect. The ligand contains one negative charge (–COO^-^) and there are 2 Cl^-^, a total of 3 negative "
             "charges. Since the metal complex is neutral, the oxidation number of M is +3."),
           P("<b>B</b>: Correct. –CHNH~2~CO~2~H is an amino acid group."),
           P("<b>C</b> and <b>D</b>: Correct. M is in an octahedral complex, which consists of 2 types of ligands: 1 amino acid "
             "(tetradentate ligand) and 2 Cl^-^.")]

assert sorted(SOL) == list(range(1, 31)) and len(KEY) == 30
out = {}
for q in sorted(SOL):
    html = '<div class="worked-solution">\n%s\n</div>' % "\n".join(SOL[q])
    own = len(re.findall(r'data-asset="TJC_H2_P1_Q%d_ans-' % q, html))
    assert own == sum(a["question"] == q for a in ASSETS), q
    text = re.sub(r"<[^>]+>", " ", html)
    assert not re.search(r"[~^@\t\u221a\ue000-\uf8ff]", text), (q, text)
    assert not re.search(r"\b(rxn|eqm|conc|soln|ppt|temp|amt|LCP|mpt|id-id|aq iodine)\b", text), (q, text)
    out[str(q)] = html
assert len(ASSETS) == 15, len(ASSETS)
for name, val in (("worked_solutions", out), ("answer_assets", ASSETS),
                  ("answer_key", {str(k): v for k, v in KEY.items()})):
    (OUT / (name + ".json")).write_text(json.dumps(val, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK: 30 solutions, %d answer figures" % len(ASSETS))
