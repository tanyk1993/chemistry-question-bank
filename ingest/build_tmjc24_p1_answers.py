"""TMJC 2024 H2 P1 (9729/01): typed worked solutions + answer key.

usage: python3 -I build_tmjc24_p1_answers.py <outdir>
Writes worked_solutions.json, answer_assets.json, answer_key.json. Figures: crop_tmjc24_p1_answers.py.

User rulings (2026-12-31): Q11 KEEP "(NIS)" (question to be unloaded later); Q14 pKw has no units; Q15 "saturated
with CaC2O4"; Q19 "CH3CH(OH) group"; Q21 "acyl C atom"; Q29 transition-metal definition rewritten. Also: Q24 plane;
Q27 3- charges, 2e-, "even if it is"; Q28 aluminium. "Answer: X" lines dropped, short forms spelt out.
Q22 picture keeps the school's "acidifed".
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
KEY = dict(enumerate("ADBCABABDC" "DDBCBBCCCB" "ADBDDADBDA", 1))
STD = '<sup><span class="pl-sym">⦵</span></sup>'
OK, NO = "✓", "✗"


def fx(s):
    """H~2~O  x^2+^  **bold**  __underline__  *italic*  -o-"""
    s = re.sub(r"~([^~]*)~", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([^^]*)\^", lambda m: "<sup>%s</sup>" % m.group(1).replace("-", "−"), s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"__(.+?)__", r"<u>\1</u>", s)
    s = re.sub(r"\*([^*<>]+?)\*", r"<i>\1</i>", s)
    s = s.replace("-o-", STD).replace("<->", "⇌").replace("->", "→")
    s = re.sub(r"(?<=[CA])l(?![a-z])", '<i class="el">l</i>', s)
    return s


def fr(n, d):
    return '<span class="frac"><span class="fnum">%s</span><span class="fden">%s</span></span>' % (n, d)


def P(s, c=""):
    return '<p%s><span class="ans">%s</span></p>' % (' class="c"' if c else "", fx(s))


def UL(*xs):
    return '<ul class="stmts">%s</ul>' % "".join('<li><span class="ans">%s</span></li>' % fx(x) for x in xs)


def TBL(rows):
    return '<table class="cmp">%s</table>' % "".join(
        "<tr>%s</tr>" % "".join("<td>%s</td>" % fx(c) for c in r) for r in rows)


ASSETS = []


def IMG(q, k):
    path = "TMJC_H2_P1_Q%d_ans-%d_2024.png" % (q, k)
    ASSETS.append({"question": q, "slot": "ans-%d" % k, "path": path, "offset": k})
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % path


E = "*E*"
S = {}
S[1] = [P("angle of deflection ∝ " + fr("q", "m") + " ratio"),
        P(fr("q", "m") + " of ^40^~20~Ca^2+^ = " + fr("2", "40") + " → +15.0°"),
        P(fr("q", "m") + " of **X**^3-^ = " + fr("3", "*A*~r~ of **X**") + " → −29.0°"),
        P(fr("29", "15") + " = " + fr("3 / *A*~r~ of **X**", "2 / 40")),
        P("*A*~r~ (mass) of **X** = 31.0"),
        P("**X** could be phosphorus with 15 protons and 16 neutrons.")]
S[2] = [P("Only 3 is correct."), P("An orbital in this shell may **either** be spherical or dumb-bell in shape."),
        P("A total of 8 electrons can be accommodated in this shell.")]
S[3] = [TBL([["molecule", "electron pairs", "shape", "polarity"],
             ["BrF~3~", "3 bond pairs, 2 lone pairs", "T-shaped", "polar"],
             ["**PCl~3~**", "**3 bond pairs, 1 lone pair**", "**trigonal pyramidal**", "**polar**"],
             ["SCl~2~", "2 bond pairs, 2 lone pairs", "bent", "polar"],
             ["CHF~3~", "4 bond pairs, 0 lone pairs", "tetrahedral", "polar"]])]
S[4] = [TBL([["", "species", "structure"], ["**A**", "Cu", "giant metallic"], ["**B**", "SiO~2~", "giant molecular"],
             ["**C**", "**AlBr~3~**", "**simple molecular, not giant ionic**, does not conduct electricity in any state"],
             ["**D**", "PCl~5~", "simple molecular"]])]
S[5] = [P("Across the period, from Mg to P,"), P("⇒ atomic radius decreases."),
        P("⇒ __**Atomic radii: Mg > Al > Si > P**__ (Option C is wrong.)"), P("Across the period,"),
        P("⇒ __**Si**__ has the __**highest melting point**__. (Option B is wrong.)"),
        P("⇒ __**Al has a higher melting point than Mg**__ due to stronger metallic bonds. (Option D is wrong.)")]
S[6] = [P("The __**oxidising power of the halogens decreases down the group**__ from chlorine to iodine.")]
S[7] = [P("Rearranging the ideal gas equation *pV* = *nRT*,"),
        P(fr("1", "<i>pV</i>") + " = " + fr("1", "<i>nRT</i>") + " = k"),
        P("The graph is a straight line with gradient = 0 (horizontal line).")]
S[8] = [P("Since gaseous volume ∝ amount, put in the coefficients, deducing:"),
        P("1C~x~H~y~(g) + 3O~2~(g) → 2CO~2~(g) + ?H~2~O(l)", "c"),
        P("Balancing C atoms, we get x = 2."),
        P("Balancing O atoms, we find that the coefficient of H~2~O is 2, hence y = 4."),
        P("Hence, the hydrocarbon is C~2~H~4~ and the empirical formula is CH~2~.")]
S[9] = [P("Compare experiments 1 and 2 to determine the order with respect to **X**:"),
        P("[**X**] changes from 0.10 to 0.20 (doubles), [**Y**] is constant. Initial rate changes from 0.020 to 0.080 (quadruples) ⇒ 2^nd^ order with respect to **X**."),
        P("Compare experiments 1 and 3 to determine the order with respect to **Y**:"),
        P("[**X**] changes from 0.10 to 0.15 (× 1.5), and since the reaction is 2^nd^ order with respect to **X**, this will cause the rate to multiply by (1.5)^2^ = 2.25 times."),
        P("Initial rate changes from 0.020 to 0.045 (2.25 times) ⇒ the change in [**Y**] had no additional effect on initial rate ⇒ zero order with respect to **Y**.")]
S[10] = [P("Target equation is C~2~H~5~OH(l) + 3O~2~(g) → 2CO~2~(g) + 3H~2~O(l)"),
         P("Note that Δ*H*~c~[C(graphite)] is essentially Δ*H*~f~[CO~2~(g)], both based on the equation C(graphite) + O~2~(g) → CO~2~(g)."),
         P("The standard enthalpy change of combustion can be calculated using the formula:"),
         P("Sum of Δ*H*~f~ of products − (sum of Δ*H*~f~ of reactants)"),
         P("= [(2 × −394) + (3 × −286)] − [(−277) + 0] = −1369 kJ mol^-1^")]
S[11] = ['<ol class="stmts">%s</ol>' % "".join('<li><span class="ans">%s</span></li>' % fx(x) for x in (
    "Crystallisation is a change from aqueous to solid state ⇒ entropy decreases.",
    "Condensation is a change from gaseous to liquid state ⇒ entropy decreases.",
    "Combustion of hydrogen gas has the equation H~2~(g) + ½O~2~(g) → H~2~O(l). Hence it is a change from gaseous to liquid state ⇒ entropy decreases. (Note that even if we assume H~2~O is water vapour, the entropy still decreases due to a decrease in the amount of gases.)",
    "Mixing of two miscible liquids allows more kinds of particles to be arranged in a larger, combined volume ⇒ entropy increases. (NIS)"))]
S[12] = [P("**A**: The system will adjust to reduce the concentration of H~2~ by shifting the equilibrium position to the right, producing more HCl(g)."),
         P("**B**: Catalysts speed up the reaction but do not increase the equilibrium yield."),
         P("**C**: Decreasing the volume results in an increase in pressure. The equilibrium position would shift to the side with fewer moles of gas. Since this equilibrium has the same number of moles of gas on both sides, increasing pressure has no effect on the equilibrium position."),
         P("**D**: For an exothermic reaction, increasing the temperature adds heat to the system, causing the equilibrium position to shift to the left to absorb the added heat, decreasing the yield of HCl.")]
S[13] = [P("An acid-conjugate base pair differs by 1 H^+^, but HPO~4~^2-^ and H~3~PO~4~ differ by 2 H^+^.")]
S[14] = [TBL([["temperature / °C", "0", "25", "100"],
              ["*K*~w~ / mol^2^ dm^-6^", "1.1 × 10^-15^", "1.0 × 10^-14^", "5.1 × 10^-13^"],
              ["p*K*~w~", "14.96", "14", "12.29"], ["pH of water", "7.5", "7", "6.1"]]),
         P("The dissociation of water into H^+^ and OH^-^ is an endothermic process, and water contains the same concentration of H^+^ and OH^-^ at all temperatures.")]
S[15] = [P("For a precipitate to form, ionic product > *K*~sp~."), P("*K*~sp~ = [Ca^2+^][C~2~O~4~^2-^]"),
         P("Ionic product = *K*~sp~ (solution is saturated with CaC~2~O~4~)"),
         P("(" + fr("mass", "134.0") + " ÷ " + fr("25", "1000") + ")(1.1 × 10^-3^) = 2.50 × 10^-9^", "c"),
         P("Minimum mass of Na~2~C~2~O~4~ added for a precipitate to form = 7.61 × 10^-6^ g"),
         P("Largest mass that can be added before a precipitate forms = 7.6 × 10^-6^ g")]
S[16] = [P("Option B: there are 5 types of hydrogen atoms, leading to 5 isomers."), IMG(16, 1)]
S[17] = [IMG(17, 1)]
S[18] = [IMG(18, 1)]
S[19] = [P("**A** and **B** do not contain the CH~3~CH(OH) group, hence they will not be able to undergo oxidation with alkaline aqueous iodine to give a yellow precipitate."),
         P("When **C**, (CH~3~)~2~CH**CH(OH)CH~3~**, undergoes dehydration, it produces two alkenes only, as shown below."), IMG(19, 1),
         P("When **D** (CH~3~CH~2~CH~2~**CH(OH)CH~3~**) undergoes elimination, it produces three alkenes, as shown below."), IMG(19, 2)]
S[20] = [P("Statements 1 and 2 are true."),
         P("Delocalisation of the six unbonded p electrons gives benzene its extra stability."),
         P("The extra stability conferred by aromaticity/resonance will be lost if benzene undergoes addition to form an epoxide. Hence, the reaction is much less likely to occur."),
         P("Bond energy (C=C) = 610 kJ mol^-1^"), P("Bond energy (carbon-carbon bond in benzene) = 520 kJ mol^-1^")]
S[21] = [TBL([["", "CH~3~CH~2~COCl<br>**W**", "C~6~H~5~Cl<br>**X**", "(CH~3~)~3~CI<br>**Y**", "(CH~3~)~3~CCl<br>**Z**"],
              ["Functional group", "Acyl chloride", "Halogenoarene", "Halogenoalkane", "Halogenoalkane"],
              ["Relative ease of reaction",
               "**Fastest**<br>The acyl C atom is bonded to two electronegative atoms, O and Cl.<br>This makes the acyl C atom highly electron-deficient.<br>Hence, the highly electron-deficient carbonyl C atom is very susceptible to nucleophilic acyl substitution (hydrolysis), which occurs readily.",
               "**Slowest**<br>(C–Cl bond is strong; most difficult to break)<br>The lone pair of electrons on the chlorine atom is delocalised into the benzene ring.<br>This strengthens the carbon–chlorine (C–Cl) bond in chlorobenzene due to the presence of partial double bond character.<br>Nucleophilic substitution does not occur under normal conditions.",
               "**Faster**<br>(C–I bond is weaker than C–Cl bond; relatively easier to break)",
               "**Fast**<br>(C–Cl bond is stronger than C–I bond; relatively harder to break)"]]),
         P("Thus, the relative rate of hydrolysis should be: fastest → slowest"), P("__W, Y, Z, X__ **(Option A)**", "c")]
S[22] = [IMG(22, 1)]
S[23] = [IMG(23, 1), UL("Aliphatic aldehyde and ketone (positive observation with 2,4-DNPH)",
                        "Aliphatic aldehyde (positive observation with Fehling’s reagent)",
                        "Primary and secondary alcohol (positive observation with PCl~5~)")]
S[24] = [P("**Statement 1 " + NO + ": Two steps are involved in the S~N~1 mechanism.**"),
         UL("(Rate-determining) Step 1: Generation of the carbocation intermediate via breaking of the C–X bond",
            "Step 2: The incoming nucleophile attacks the carbocation intermediate"),
         P("**Statement 2 " + OK + ": The S~N~1 mechanism results in the generation of a racemic mixture.**"),
         UL("The incoming nucleophile in step 2 can attack the __**trigonal planar sp^2^ hybridised carbocation intermediate**__ from __**top and bottom of the plane with equal probability**__, giving rise to __**equal amounts of each enantiomer**__, forming a racemic mixture."),
         P("**Statement 3 " + OK + ": The S~N~1 mechanism proceeds predominantly due to the stability of the carbocation intermediate.**"),
         UL("The __**tertiary carbocation intermediate is stabilised by the electron-donating alkyl groups**__. Thus, a tertiary halogenoalkane undergoes predominantly the S~N~1 mechanism. The bulky alkyl groups also prevent the backside attack of the incoming nucleophile, hence inhibiting S~N~2 from occurring.")]
S[25] = [P("**A**: NH~3~ donates a pair of electrons to the electron-deficient acyl carbon, hence **NH~3~ behaves as a nucleophile.** " + NO),
         P("**B**: The acyl carbon is electron-deficient as it is bonded to two electronegative atoms, O and Cl, hence attracting the NH~3~ nucleophile. **Propanoyl chloride behaves as an electrophile.** " + NO),
         P("**C**: The **arrow pushing in step 1 is correct**, leading to the generation of the intermediate and subsequently, the regeneration of C=O and expulsion of the Cl^-^ leaving group. " + NO),
         P("**D**: The __**arrow pushing in step 3 is wrong**__ as the pair of N–H electrons ends up on the H, which will lead to the formation of H^-^ and a doubly positive N instead. " + OK),
         IMG(25, 1)]
S[26] = [IMG(26, 1), P("LiAlH~4~ in dry ether can reduce:"), UL("ketone / aldehyde", "carboxylic acid"),
         P("H~2~(g), Pt can reduce:"), UL("ketone / aldehyde", "alkene"), IMG(26, 2)]
S[27] = [P(E + "-o-(Pb^2+^/Pb) = −0.13 V (oxidation, " + E + "-o-~oxid~)"),
         P(E + "-o-(Fe^3+^/Fe^2+^) = +0.77 V (reduction, " + E + "-o-~red~)"),
         P("Option 1 is wrong as the addition of CN^-^ ions results in the formation of [Fe(CN)~6~]^3-^ and [Fe(CN)~6~]^4-^, and " + E + "-o-([Fe(CN)~6~]^3-^/[Fe(CN)~6~]^4-^) = +0.36 V. As such,"),
         P(E + "-o-(Pb^2+^/Pb) = −0.13 V (oxidation, " + E + "-o-~oxid~)"),
         P(E + "-o-([Fe(CN)~6~]^3-^/[Fe(CN)~6~]^4-^) = +0.36 V (reduction, " + E + "-o-~red~)"),
         P("Only the cell potential will be affected but the direction of electron flow is still the same."),
         P("Option 2 is correct as it will decrease the concentration of Pb^2+^, causing Pb^2+^ + 2e^-^ <-> Pb to shift left to counter the effect, making " + E + "-o-~oxid~ more negative. Thus, " + E + "-o-~cell~ will be more positive."),
         P("Option 3 is wrong as increasing the size of the electrode will not have any impact on the cell potential even if it is part of the involved partners.")]
S[28] = [P("Option A is wrong as anodisation requires an electrical supply, hence it is not a spontaneous reaction."),
         P("Option C is wrong as aluminium will react with oxygen to form aluminium oxide, and this will increase the mass of the aluminium object."),
         P("Option D is wrong as replacing the graphite electrode (cathode) will not cause the reaction to cease, as gold is a good conductor of electricity and is inert.")]
S[29] = [P("Option A is wrong as titanium has a smaller mass and a bigger atomic radius than copper."),
         P("Option B is wrong as Cr is in the +3 oxidation state and has 3 (instead of one) unpaired electrons."),
         P("Option C is wrong as a transition metal is a d-block element that forms at least one ion with a partially filled d subshell; Sc^3+^ has none.")]
S[30] = [P(E + "-o-(S~2~O~8~^2-^/SO~4~^2-^) = +2.01 V (" + E + "-o-~red~)"),
         P(E + "-o-(CO~2~/C~4~H~4~O~6~^2-^) = +0.56 V (" + E + "-o-~oxid~)"),
         P("For the metal ion to function as a suitable catalyst, its " + E + "-o- must be between +0.56 V and +2.01 V so that " + E + "-o-~cell~ > 0 V. V^2+^ is not a suitable catalyst as its " + E + "-o-(V^3+^/V^2+^) is −0.26 V.")]

assert sorted(S) == list(range(1, 31)) and len(ASSETS) == 10
WS = {str(q): '<div class="worked-solution">%s</div>' % "".join(S[q]) for q in S}
for q, h in WS.items():
    assert not re.search(r"~|\^|\*\*|__|-o-|<->", h), (q, h)
    for t in ("p", "span", "table", "tr", "td", "ul", "ol", "li", "b", "i", "u", "sub", "sup", "div"):
        assert len(re.findall(r"<%s[ >]" % t, h)) == h.count("</%s>" % t), (q, t)
(OUT / "worked_solutions.json").write_text(json.dumps(WS, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(ASSETS, indent=1), encoding="utf-8")
(OUT / "answer_key.json").write_text(json.dumps({str(k): v for k, v in KEY.items()}), encoding="utf-8")
print(len(WS), "solutions", len(ASSETS), "assets")
