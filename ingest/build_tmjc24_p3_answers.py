"""TMJC 2024 H2 P3 (9729/03, 5 structured, 100 marks): typed worked solutions + 15 answer snips
(crop_tmjc24_p3_answers.py).  Source: the school's answer copy (Word PDF; blue = answers, red = marks, green = notes).
Run: python3 -I ingest/build_tmjc24_p3_answers.py <outdir> <questions_dir>

FIXES to the school's answers (user-ruled 2027-01-02):
  1(a)(i) "[H+] = -log10..." -> "pH = -log10..."; 1(c)(iv) curve label 23.50 -> 23.55 (edited in the snip).
KEPT (user): 2(d)(ii) same ionic radius for Co2+ and Mg2+ (both 0.065 nm in the Data Booklet);
  3(d) C4H8O isomers drawn as enols; 4(a)(iv) current x 50% yield method.
Standing typo fixes: 1(a)(ii) Ka typed as a fraction (school's own note); "ions, which then undergoes" -> "undergo";
  2(d)(i) "... power ... decreases" -> "decrease"; 2(d)(ii) "due SAME" -> "due to same"; 3(a)(ii) "w.r.t." spelt out;
  4(a)(i) electron charge shown on "e"; 4(b)(iii) "remains constant" -> "remain"; 4(d)(i) "r.t.p" -> "r.t.p.";
  5(c)(i) "sideway" -> "sideways"; 5(d)(i) "AlCl3 dissolve" -> "dissolves", "to form white fumes (of HCl) to form
  a strongly acidic solution" -> "... and a strongly acidic solution".
[n] marks and marking ticks dropped; green remarks kept as span.note.
"""
import json
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "TMJC_H2_P3", 2024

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
LOG = "log~10~"


def SQ(x):
    return '<span class="sqrt"><span class="rad">%s</span></span>' % x


def H(sub):
    return "@<i>H</i>" + STD + "~" + sub + "~"


W[1] = [
 PART("(a)(i)", A("pH = −" + LOG + " " + SQ("(0.200 × 1.74 × 10^-5^)") + " = " + u("2.7"))),
 PART("(a)(ii)", A("<i>K</i>~a~ = " + fr("[H^+^][CH~3~COO^-^]", "[CH~3~COOH]"))),
 PART("(b)(i)",
      A("CH~3~COO^-^ + H~2~O <-> CH~3~COOH + OH^-^"),
      A("At 25.0 cm^3^ of NaOH, the ethanoic acid is completely neutralised into " + u("ethanoate") + " ions, which then undergo " +
        u("salt hydrolysis") + " to form an alkaline solution.")),
 PART("(b)(ii)", A("CH~3~COOH + OH^-^ -> CH~3~COO^-^ + H~2~O"), N("Single arrow.")),
 PART("(b)(iii)",
      A("Initial amount of ethanoic acid = 25.0/1000 × 0.200 = 0.00500 mol"),
      A("Amount of NaOH in 15.0 cm^3^ = 15.0/1000 × 0.200 = 0.00300 mol"),
      A("After neutralisation, amount of ethanoate formed = amount of NaOH added = 0.00300 mol"),
      A("After neutralisation, amount of ethanoic acid remaining = 0.00500 − 0.00300 = 0.00200 mol"),
      A("New total volume = 25.0 + 15.0 = 40.0 cm^3^ = 0.0400 dm^3^"),
      A("pH = p<i>K</i>~a~ + " + LOG + " " + fr("[CH~3~COO^-^]", "[CH~3~COOH]")),
      A("= 4.76 + " + LOG + " " + fr("0.00300 / 0.0400", "0.00200 / 0.0400")),
      A("= 4.76 + 0.18 = 4.94")),
 PART("(c)(i)", A("A Brønsted-Lowry acid is a H^+^ donor.")),
 PART("(c)(ii)",
      A("Amount of NaOH reacted with HCl = 12.40/1000 × 0.200 = 0.00248 mol"),
      A("Amount of HCl in 25.0 cm^3^ = 0.00248 mol"),
      A("Amount of HCl in 250 cm^3^ = 0.00248 × 250/25.0 = 0.0248 mol"),
      A("Amount of HCl in 50 cm^3^ of industrial waste = 0.0248 mol"),
      A("[HCl] in 50 cm^3^ of industrial waste = 0.0248 ÷ (50.0/1000) = 0.496 mol dm^-3^")),
 PART("(c)(iii)", A("pH = −" + LOG + " 0.496 = 0.3")),
 PART("(c)(iv)", IMG(1, "civ")),
]
W[2] = [
 PART("(a)(i)", A("Step 3: Ligand exchange"), A("Role of H~2~O~2~ in step 8: oxidising agent")),
 PART("(a)(ii)", A("<b>A</b>: [CoCl~4~]^2-^"), A("<b>B</b>: Co(OH)~2~")),
 PART("(a)(iii)",
      A("Fe^3+^ has a higher charge density than Co^2+^, which allows it to polarise water molecules and weaken the O–H bond. "
        "This results in the breaking of the O–H bond, making the solution acidic. The acidity neutralises the carbonate, "
        "producing effervescence of CO~2~.")),
 PART("(b)(i)",
      A("Co^2+^ and Co^3+^ ratio is 1 : 2"),
      A("(4 O^2-^ = −8, so in order to balance the charge, it must be 2 Co^3+^ and 1 Co^2+^)")),
 PART("(b)(ii)",
      A("F = A + I + L"),
      A(H("f") + " CoO = " + H("at") + " Co(s) + 1st and 2nd IE of Co + " + H("f") + " O^2-^(g) + lattice energy of CoO"),
      A("= 426 + 757 + 1640 + 850 − 3910 = −237 kJ mol^-1^")),
 PART("(b)(iii)",
      A(H("rxn") + " 1 = Σ@<i>H</i>~f~ products − Σ@<i>H</i>~f~ reactants"),
      A("= 3 × (−237) − (−910) = +199 kJ mol^-1^")),
 PART("(c)(i)",
      A("For MgO, it will dissolve in acid to form salt and water."),
      A("MgO + 2HCl -> MgCl~2~ + H~2~O"),
      A("For SiO~2~, it will dissolve in concentrated base to form salt and water."),
      A("SiO~2~ + 2NaOH -> Na~2~SiO~3~ + H~2~O"),
      A("For Al~2~O~3~, it will dissolve in both acids and bases to form salt and water."),
      A("Al~2~O~3~ + 2NaOH + 3H~2~O -> 2NaAl(OH)~4~"),
      A("Al~2~O~3~ + 6HCl -> 2AlCl~3~ + 3H~2~O")),
 PART("(c)(ii)",
      IMG(2, "cii"),
      A("lattice energy ∝ " + fr("<i>q</i>~+~ × <i>q</i>~−~", "<i>r</i>~+~ + <i>r</i>~−~")),
      A("Mg^2+^ has a " + u("higher ionic charge") + " and " + u("smaller ionic radius") + " than Na^+^. " + u("Ionic") +
        " bonds in MgO are stronger than that in Na~2~O and require " + u("more energy") + " to break.")),
 PART("(d)(i)",
      A(u("Charge density and polarising power") + " of the cation " + u("decrease") +
        " as ionic charge remains the same while size of cation (NOT atom) increases."),
      A(u("Less distortion of the anion electron cloud") + "."),
      A("This " + u("weakens the C–O bond within the anion to a smaller extent") + "."),
      A(u("More energy is required to decompose") + " CO~3~^2-^."),
      A("Hence, Group 2 carbonates become more thermally stable and have " + u("higher decomposition temperature") + " down the group.")),
 PART("(d)(ii)",
      A("<b>MgCO~3~</b> (similar charge density due to " + u("same") + " ionic radius (<i>Data Booklet</i>) and charge)")),
]
W[3] = [
 PART("(a)(i)",
      A("To ensure that the " + u("[OH^-^] remains constant throughout the course of the experiment") + " so that the " +
        u("order of reaction with respect to BP can be determined more easily") + ".")),
 PART("(a)(ii)",
      IMG(3, "aii"),
      A("From the " + u("graph of Experiment 1") + ", a " + u("constant half-life of 5500 s") + " is observed."),
      A("Order of reaction with respect to [BP] = 1"),
      A("<b>Experiment 1</b>, pH = 13.00, pOH = 1.00, [OH^-^] = 10^-1.00^ = 1.00 × 10^-1^ mol dm^-3^"),
      A("Initial rate of experiment 1 = |" + fr("(1.00 − 0.00) × 10^-4^", "0 − 8000") + "| = " + u("1.25 × 10^-8^ mol dm^-3^ s^-1^")),
      A("<b>Experiment 2</b>, pH = 12.52, pOH = 1.48, [OH^-^] = 10^-1.48^ = 3.31 × 10^-2^ mol dm^-3^"),
      A("Initial rate of experiment 2 = |" + fr("(1.00 − 0.00) × 10^-4^", "0 − 24000") + "| = " + u("4.17 × 10^-9^ mol dm^-3^ s^-1^")),
      A("From the graphs, " + u("when [OH^-^] increases") + " " + fr("1.00 × 10^-1^", "3.31 × 10^-2^") + " = " + u("about 3 times") + ","),
      A(u("rate of reaction increases") + " " + fr("1.25 × 10^-8^", "4.17 × 10^-9^") + " = " + u("about 3 times") + "."),
      A("Order of reaction with respect to OH^-^ = 1"),
      A(u("Rate = <i>k</i>[BP][OH^-^]"))),
 PART("(a)(iii)",
      A("Rate = <i>k</i>[BP][OH^-^]. As [OH^-^] was used in large excess and kept constant,"),
      A("Rate = <i>k</i>′[BP] where <i>k</i>′ = <i>k</i>[OH^-^]"),
      A("<i>t</i>~½~ = " + fr("ln 2", "<i>k</i>′") + " = " + fr("ln 2", "<i>k</i>[OH^-^]")),
      A("Hence, it could be seen that " + u("<i>t</i>~½~ is not affected by [BP]") + "."),
      A("The half-life of experiment 1 will " + u("remain constant at 5500 s") + "."),
      P("<b>OR</b>"),
      A("The reaction is " + u("first order with respect to BP") + " and hence the " + u("half-life") + " of the reaction is " +
        u("independent of [BP]") + ". The half-life of experiment 1 will " + u("remain constant at 5500 s") + ".")),
 PART("(a)(iv)", IMG(3, "aiv")),
 PART("(b)(i)",
      A("Nitrogen is less electronegative than oxygen and hence it is more likely to donate its lone pair of electrons to form a dative bond."),
      P("<b>OR</b>"),
      A("The amino group is a stronger Lewis base / a stronger nucleophile than the hydroxy group. The lone pair on nitrogen in the "
        "amino group is more available for dative bonding than that on oxygen in the hydroxy group."),
      A("Hence, the amino group can react faster.")),
 PART("(b)(ii)",
      IMG(3, "bii"),
      A("In using ethanoic anhydride, the negative charge on the leaving group, CH~3~CO~2~^-^ (carboxylate) is delocalised over two "
        "highly electronegative oxygen atoms and carbon atom, which disperses the intensity of negative charge to a great extent. "
        "CH~3~CO~2~^-^ is resonance stabilised."),
      A("In using ethyl ethanoate, the negative charge on the leaving group, CH~3~CH~2~O^-^ (alkoxide) is intensified by the "
        "electron-donating CH~3~CH~2~– group."),
      A("Hence, CH~3~CO~2~^-^ (carboxylate) is more stable, making it a better leaving group, thus increasing the rate of "
        "nucleophilic acyl substitution.")),
 PART("(c)(i)", IMG(3, "ci")),
 PART("(c)(ii)", IMG(3, "cii")),
 PART("(d)",
      A("❶ <b>E is a neutral molecule.</b>"),
      A("E is " + u("not a carboxylic acid nor an acyl chloride") + "."),
      A("❷ E undergoes " + u("nucleophilic substitution") + " and " + u("basic hydrolysis") + " with " + u("hot NaOH(aq)") +
        " (followed by acidification) to form F and G in a 1:1 ratio."),
      A("E is an " + u("ester") + ". <b>OR</b> " + u("F/G") + " contains " + u("alcohol group") + " and " + u("G/F") +
        " contains " + u("carboxylic acid") + "."),
      A("❸ F undergoes " + u("oxidation") + " with Tollens’ reagent."),
      A("F contains " + u("aldehyde") + "."),
      A("❹ F undergoes " + u("oxidation") + " with acidified KMnO~4~ to give CO~2~."),
      A("F contains aldehyde and " + u("carboxylic acid") + "."),
      A("F forms " + u("ethanedioic acid") + " and it undergoes further oxidation to form CO~2~ only."),
      A("❺ G does not undergo " + u("condensation") + " with 2,4–DNPH."),
      A("G " + u("does not contain aldehyde or ketone") + "."),
      A("❻ G undergoes " + u("elimination") + " with hot Al~2~O~3~."),
      A("G contains " + u("alcohol") + ". <b>OR</b> H contains " + u("alkene") + "."),
      A("❼ H contains " + u("chiral carbon") + " and " + u("does not have an internal plane of symmetry") + "."),
      IMG(3, "d")),
]
W[4] = [
 PART("(a)(i)",
      A("CH~3~CH~2~OH -> CH~3~CHO + 2e^-^ + 2H^+^"),
      A("CH~3~CH~2~OH + H~2~O -> CH~3~CO~2~H + 4e^-^ + 4H^+^")),
 PART("(a)(ii)", IMG(4, "aii")),
 PART("(a)(iii)", A("Yield decreases.")),
 PART("(a)(iv)",
      A("From Fig. 4.2: 0.50 V will give 50% yield of CO~2~."),
      A("Quantity of charge per minute = 1.00 × 60 = 60 C"),
      A("Amount of electrons transferred per minute = " + fr("60", "96500") + " = 6.218 × 10^-4^ mol"),
      A("1CO~2~ ≡ 6e^-^"),
      A("Amount of CO~2~ reacted per minute = " + fr("6.218 × 10^-4^", "6") + " = 1.036 × 10^-4^ mol"),
      A("Rate of reaction of CO~2~ (number of CO~2~ molecules reacted per minute, 50% yield)"),
      A("= (1.036 × 10^-4^)(6.02 × 10^23^)(0.5)"),
      A("= 3.12 × 10^19^ molecules per minute")),
 PART("(b)(i)",
      A("@<i>G</i>" + STD + " = @<i>H</i>" + STD + " − <i>T</i>@<i>S</i>" + STD),
      A("= −1367 − (298)(−" + fr("140", "1000") + ")"),
      A("= " + u("−1330 kJ mol^-1^"))),
 PART("(b)(ii)",
      A("@<i>S</i> is negative. There is " + u("a decrease in the number of gaseous molecules from 3 mol to 2 mol") +
        ". The system becomes less disordered. Entropy decreases.")),
 PART("(b)(iii)",
      A(u("At lower <i>T</i>") + ", |<i>T</i>@<i>S</i>| < |@<i>H</i>|"),
      A("Hence, @<i>G</i> < 0 at lower temperatures."),
      A("As the temperature of the reaction decreases, " + u("@<i>G</i>" + STD + " becomes more negative") + "."),
      A("The reaction is " + u("spontaneous at lower temperature") + "."),
      A("Assumption is that " + u("@<i>H</i>" + STD + " and @<i>S</i>" + STD + " remain constant / are unaffected by temperature change") + ".")),
 PART("(c)(i)", IMG(4, "ci")),
 PART("(c)(ii)", IMG(4, "cii")),
 PART("(d)(i)",
      A("Step 1: KMnO~4~ / H~2~SO~4~(aq), heat"),
      A("Step 2: LiAlH~4~, dry ether, r.t.p."),
      IMG(4, "di")),
 PART("(d)(ii)",
      A("O~2~ + 4H^+^ + 4e^-^ <-> 2H~2~O &nbsp;&nbsp;" + ES + " = +1.23 V"),
      A("SO~4~^2-^ + 3H^+^ + 2e^-^ <-> HSO~3~^-^ + H~2~O &nbsp;&nbsp;" + ES + " = +0.54 V"),
      A("Overall: 2HSO~3~^-^ + O~2~ -> 2SO~4~^2-^ + 2H^+^"),
      A(ES + "~cell~ = " + ES + "~red~ − " + ES + "~oxid~ = +1.23 − (0.54)"),
      A("= +0.69 V > 0. Reaction is spontaneous.")),
]
W[5] = [
 PART("(a)(i)",
      A("<b>Electrophilic substitution</b>"),
      A("Step 1: SO~3~ + H~2~SO~4~ <-> HSO~3~^+^ + HSO~4~^-^"),
      IMG(5, "ai")),
 PART("(a)(ii)",
      A("Step 1: acid–base reaction <b>OR</b> acid–carbonate reaction"),
      A("Step 3: electrophilic substitution")),
 PART("(b)",
      A("<b>M</b> will be formed in a greater proportion as " + u("−NHCH~3~ group is more activating") + " than the −OCH~3~ group since " +
        u("nitrogen is less electronegative than oxygen") + " and " + u("directs") +
        " the electrophilic substitution to occur more at the " + u("2−position relative to −NHCH~3~") +
        ". For −NHCH~3~, the lone pair of electrons on N is more readily delocalised into the benzene ring, " +
        u("increasing the electron density of the benzene ring") + ".")),
 PART("(c)(i)",
      A("H~3~C^α^C^β^H=C^β^HC^α^H~3~"),
      A("Hybridisation: sp^2^ for C^β^"),
      A("C^β^–C^β^ σ bond is formed by 2sp^2^–2sp^2^ head-on orbital overlap"),
      A("C^β^–C^β^ π bond is formed by 2p–2p sideways orbital overlap")),
 PART("(c)(ii)", A("(Excess) benzene, AlCl~3~ (or FeCl~3~)")),
 PART("(c)(iii)", A("R has a plane of symmetry and the mirror images are superimposable on each other.")),
 PART("(c)(iv)", IMG(5, "civ")),
 PART("(d)(i)",
      A("NaCl dissolves readily in water to form a neutral solution of pH 7."),
      A("Hydration: NaCl(s) -> Na^+^(aq) + Cl^-^(aq)"),
      A("AlCl~3~ dissolves readily in water to form an acidic solution of pH 3 due to appreciable hydrolysis."),
      A("AlCl~3~(s) + 6H~2~O(l) -> [Al(H~2~O)~6~]^3+^(aq) + 3Cl^-^(aq)"),
      A("[Al(H~2~O)~6~]^3+^(aq) <-> [Al(H~2~O)~5~(OH)]^2+^(aq) + H^+^(aq)"),
      A("PCl~5~ reacts with water (readily hydrolyses in water) to form white fumes (of HCl) and a strongly acidic solution of pH 2."),
      A("PCl~5~(s) + 4H~2~O(l) -> H~3~PO~4~(aq) + 5HCl(aq)"),
      A("NaCl is giant ionic with ionic bonds (or electrostatic forces of attraction between oppositely charged ions); "
        "it undergoes hydration (only)."),
      A("AlCl~3~ and PCl~5~ are simple molecular and covalent bonds exist between atoms within the molecules; they undergo hydrolysis.")),
 PART("(d)(ii)",
      A("<b>NaCl and MgCl~2~</b>"),
      A("Both NaCl and MgCl~2~ have giant ionic lattice structures."),
      A("Mg^2+^ has higher charge density (as compared to Na^+^) and polarises Cl^-^ anion electron cloud to some extent, resulting "
        "in some covalent character in the ionic bonding, weakening the ionic bond / electrostatic forces of attraction between "
        "Mg^2+^ and Cl^-^ ions, less energy required to overcome the bonds in MgCl~2~ and hence lower melting point."),
      A("<b>MgF~2~ and SiF~4~</b>"),
      A("MgF~2~ has giant ionic lattice structure and SiF~4~ has a simple molecular structure. Larger amount of energy is required "
        "to overcome the stronger electrostatic force of attraction between oppositely charged ions, Mg^2+^ and F^-^ ions than the "
        "weaker intermolecular instantaneous dipole-induced dipole attraction in SiF~4~. MgF~2~ has a higher melting point than SiF~4~.")),
 PART("(d)(iii)", IMG(5, "diii")),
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
    assert not re.search(r"\b(eqm|conc|ppt|temp|amt|mins|POE|LE)\b|L\.E\.", text), ("short form", qn)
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
assert len(assets) == 15, len(assets)
(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(assets, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "worked solutions,", sum(h.count('class="lab"') for h in out.values()), "parts,", len(assets), "answer assets")
for a in assets:
    print("  Q%d %-10s offset %d  %s" % (a["question"], a["slot"], a["offset"], a["path"]))
