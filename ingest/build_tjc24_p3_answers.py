"""TJC 2024 H2 P3 (9729/03, 5 structured, 100 marks): typed worked solutions + 22 answer snips
(crop_tjc24_p3_answers.py).  Source: the school's answer copy (docx + Word PDF; blue = answers, red = marks and notes,
purple = explanations).  Run: python3 -I ingest/build_tjc24_p3_answers.py <outdir> <questions_dir>

FIXES to the school's answers:
  3(e)(i) "benzoyl peroxide" -> "benzenediazonium chloride"; 4(c)(iv) "Y is more stable" -> "Z" (both told to the user, "proceed");
  1(b)(iii) q/m of C2 2- written as +1/12 -> -1/12 (answer +4.2 unchanged);
  2(d)(i) "measure a temperature" -> "measure a temperature change";
  3(e)(iv) "gentler than at 50 C" -> "than at the original concentration" (both curves are at 50 C);
  5(a)(i) "I2 + 2e <-> I-" -> "2I-"; "unable to oxidise by I2" -> "cannot be oxidised by I2";
  5(a)(iii) "[Fe2+] & [Fe2+]" -> "[Fe2+] and [Fe3+]".
Small grammar fixes; short forms spelt out. Notes kept as span.note; [n] marks, tick tallies and point marking dropped.
"""
import json
import re
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "TJC_H2_P3", 2024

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

M_ = MINUS
TICK = ""
W = {}
W[1] = [
 PART("(a)(i)",
      A("Carbon, silicon and germanium have " + u("giant molecular structures") + "."),
      A("Melting involves breaking " + u("numerous strong covalent bonds between atoms") + "."),
      TBL([["", "Atomic radius / nm"], ["C", "0.077"], ["Si", "0.117"], ["Ge", "0.122"]]),
      A(u("The atomic radius increases from C to Ge, leading to less effective overlap of the orbitals") + "."),
      A(b("Bond strength decreases") + " and hence less energy is required for melting.")),
 PART("(a)(ii)",
      A("The remaining " + u("2p electron on each carbon atom can delocalise along the plane") + " when a potential difference is applied.")),
 PART("(a)(iii)",
      A("The carbon-carbon bond in graphene is " + u("stronger") + " than that in diamond."),
      A("This is due to the " + u("presence of both σ and π bonds / partial double bond character in the C–C bond in graphene") +
        ", " + u("while there are only σ bonds present in diamond") + "."),
      P("Or"),
      A("There is greater s character / smaller p character of the sp^2^−sp^2^ overlap in graphene as compared to the sp^3^−sp^3^ overlap in diamond.")),
 PART("(b)(i)", IMG(1, "bi"),
      N("Anion: accept additional electrons of opposite symbol / third symbol. Do not accept dative bonds.")),
 PART("(b)(ii)", A("CaC~2~(s) + 2H~2~O(l) -> Ca(OH)~2~(aq) + C~2~H~2~(g)")),
 PART("(b)(iii)",
      A("For ^12^C~2~^2-^, " + fr("<i>q</i>", "<i>m</i>") + " = " + fr(M_ + "2", "24") + " = " + M_ + fr("1", "12") +
        ", which gives an angle of deflection, θ, of " + M_ + "2.45°."),
      A("θ = <i>k</i>(<i>q</i>/<i>m</i>) ⇒ " + M_ + "2.45° = <i>k</i>(" + M_ + fr("1", "12") + ") ⇒ <i>k</i> = 29.4"),
      A("For ^28^Si^4+^, " + fr("<i>q</i>", "<i>m</i>") + " = " + fr("+4", "28") + " = +" + fr("1", "7")),
      A("Angle of deflection, θ = 29.4 × (+" + fr("1", "7") + ") = " + u("+4.2°"))),
 PART("(c)",
      TBL([["Group 2 element", "Standard electrode potential / V"], ["Magnesium", M_ + "2.38"], ["Calcium", M_ + "2.87"]]),
      A("The standard electrode potential values become " + u("more negative") + " down the group."),
      A("This is due to " + u("increasing atomic radius") + " down the group, so " +
        u("the attraction of the nucleus for the valence electrons decreases") + "."),
      A("Hence the electrons can be removed more easily through ionisation. " + u("Reducing strength increases") + " down the group.")),
 PART("(d)(i)", A("Type of reaction: Electrophilic substitution"), IMG(1, "di")),
 PART("(d)(ii)",
      A("The <i>ortho</i>-positions are adjacent to the " + u("substituent") + " which " + u("causes steric effects") + " and " +
        u("blocks the path of the incoming electrophile") + ". The <i>para</i>-position is more accessible for the incoming electrophile to attack.")),
 PART("(e)(i)", IMG(1, "ei")),
 PART("(e)(ii)", A("Benzene-1,2-dicarboxylic acid")),
]
W[2] = [
 PART("(a)(i)",
      A("By Le Chatelier’s Principle, the position of equilibrium shifts left to favour the endothermic reaction to absorb heat and decrease the temperature of the system.")),
 PART("(a)(ii)",
      A("By Le Chatelier’s Principle, the position of equilibrium shifts to the " + u("right") + " to " +
        u("decrease the number of moles of gases") + " to decrease the pressure.")),
 PART("(a)(iii)",
      A("<i>K</i>~p~ = " + fr("(<i>P</i><sub>CH<sub>3</sub>OH</sub>)(<i>P</i><sub>H<sub>2</sub>O</sub>)",
                              "(<i>P</i><sub>CO<sub>2</sub></sub>)(<i>P</i><sub>H<sub>2</sub></sub>)^3^"))),
 PART("(a)(iv)",
      TBL([["", "CO~2~(g)", "+ 3H~2~(g)", "<-> CH~3~OH(g)", "+ H~2~O(g)"],
           ["Initial amount / mol", "1", "3", "0", "0"],
           ["Change in amount / mol", M_ + "0.86", M_ + "3(0.86)", "+0.86", "+0.86"],
           ["Equilibrium amount / mol", "0.14", "0.42", "0.86", "0.86"]]),
      A("Total number of moles of gases = 2.28 mol"),
      A("Mole fraction of CH~3~OH = 0.86/2.28 = 0.377")),
 PART("(a)(v)",
      A("<i>P</i><sub>CH<sub>3</sub>OH</sub> = <i>P</i><sub>H<sub>2</sub>O</sub> = " + fr("0.86", "2.28") + " × 500 = 188.6 kPa"),
      A("<i>P</i><sub>CO<sub>2</sub></sub> = " + fr("0.14", "2.28") + " × 500 = 30.70 kPa"),
      A("<i>P</i><sub>H<sub>2</sub></sub> = " + fr("0.42", "2.28") + " × 500 = 92.1 kPa"),
      A("<i>K</i>~p~ = " + fr("(188.6)(188.6)", "(30.7)(92.1)^3^") + " = 0.00148 kPa^-2^")),
 PART("(a)(vi)", A("The reaction removes CO~2~, which causes the greenhouse effect / global warming.")),
 PART("(b)(i)",
      A("The enthalpy change when 1 mole of a substance is formed from its constituent elements in their standard states under standard conditions of 298 K and 1 bar.")),
 PART("(b)(ii)", A("C(s) + 2H~2~(g) + ½O~2~(g) -> CH~3~OH(g)")),
 PART("(b)(iii)",
      A("@<i>H</i>~r~ = @<i>H</i>~f~(products) " + M_ + " @<i>H</i>~f~(reactants)"),
      A(M_ + "49 = (@<i>H</i>~f~ CH~3~OH " + M_ + " 242) " + M_ + " (" + M_ + "394)"),
      A("@<i>H</i>~f~ CH~3~OH(g) = " + M_ + "201 kJ mol^-1^")),
 PART("(c)(i)",
      A("Negligible intermolecular forces of attraction between the gas particles."),
      A("Gas particles have negligible volume compared to the volume of the container the gas occupies.")),
 PART("(c)(ii)", IMG(2, "cii")),
 PART("(d)(i)", A("It is not possible to measure a temperature change when heating.")),
 PART("(d)(ii)", IMG(2, "dii"),
      A("By Hess’ Law,"),
      A("@<i>H</i>~1~ = 2@<i>H</i>~3~ " + M_ + " @<i>H</i>~2~"),
      A("= 2(+32.8) " + M_ + " (" + M_ + "34.0)"),
      A("= +99.6 kJ mol^-1^")),
 PART("(d)(iii)",
      A(u("Positive") + " entropy change."),
      A("There is an " + u("increase in number of moles of gases") + ", hence " + u("degree of disorder increases") + ".")),
 PART("(d)(iv)",
      A("@<i>G</i> = @<i>H</i> " + M_ + " <i>T</i>@<i>S</i>"),
      A("Since @<i>H</i> is negative and @<i>S</i> is positive, " + u("@<i>G</i> is negative") + " and the " +
        u("reaction is spontaneous for all temperatures") + ".")),
]
W[3] = [
 PART("(a)",
      A("Chlorofluorocarbons produce " + u("free Cl radicals") + " in the presence of UV light in the atmosphere, which can " +
        u("destroy the ozone layer") + ".")),
 PART("(b)(i)", A("<b>W</b>: CH~3~CH~2~CH~2~CH~2~CH~2~Cl"), A("Alcoholic NaOH, heat")),
 PART("(b)(ii)", IMG(3, "bii"),
      A("The CH~3~ĊHCH~2~CH~2~CH~3~ radical has a " + u("trigonal planar arrangement") +
        " around the C with the lone electron. This radical can react with chlorine on " +
        u("either top or bottom of the plane with equal probability") + ". Since " + u("equal quantity of each enantiomer") +
        " is formed, a racemic mixture is obtained.")),
 PART("(b)(iii)", A("Enantiomers differ in the " + u("direction in which they rotate plane-polarised light") + ".")),
 PART("(c)(i)", IMG(3, "ci")),
 PART("(c)(ii)",
      A("The radical forming 3-chloropent-1-ene is " + u("more stable") + " due to " +
        u("resonance stabilisation / delocalisation of lone / unpaired electron with the adjacent C=C") + ".")),
 PART("(c)(iii)",
      A("NaOH(aq), heat followed by HNO~3~ and AgNO~3~ / ethanolic AgNO~3~, heat"),
      A("3-chloropent-1-ene: white precipitate"),
      A("1-chloropent-1-ene: no (white) precipitate")),
 PART("(d)",
      A("At low [superoxide], " + u("rate of reaction is directly proportional to [superoxide] since active sites are not fully occupied") +
        " -> " + u("1st order reaction")),
      A("As [superoxide] increases, " + u("rate increases to a lesser extent and is no longer proportional to [superoxide] since more active sites are occupied") +
        " -> mixed order reaction / between 1st and 0th order"),
      A("At high [superoxide], " + u("rate becomes constant as active sites of enzyme are fully occupied / saturated") +
        " -> " + u("0th order reaction"))),
 PART("(e)(i)", IMG(3, "ei"),
      A("Maximum volume of N~2~ = 56 cm^3^"),
      A("Since " + u("half-life is constant") + " at 8 min, the reaction is " + u("1st order") + " with respect to benzenediazonium chloride.")),
 PART("(e)(ii)",
      A("At 32 min, 4 half-lives have passed."),
      A("Remaining [benzenediazonium chloride] = 0.075 × (½)^4^ = 4.69 × 10^-3^ mol dm^-3^")),
 PART("(e)(iii)", A("<i>k</i> = " + fr("ln 2", "8") + " = 0.0866 min^-1^")),
 PART("(e)(iv)", IMG(3, "eiv"),
      N("Key points on graph:"),
      N("• curve starts at 0"),
      N("• gradient of graph gentler than at the original concentration, reaching a maximum volume of 28 cm^3^ (56 cm^3^ / 2)")),
 PART("(e)(v)", IMG(3, "ev"),
      A("Decrease in the average kinetic energy of molecules leads to a " + u("decrease in collision frequency") + "."),
      A("Number of reactant molecules having energy greater than or equal to activation energy, <i>E</i>~a~, is decreased."),
      A("Frequency of " + u("effective") + " collisions decreases."),
      A(u("Rate constant") + " decreases and rate decreases.")),
 PART("(e)(vi)",
      N("Note: the Arrhenius constant is NOT the rate constant."),
      N("Analysis: convert both temperatures to K and substitute into the Arrhenius equation."),
      A("<i>k</i><sub>293 K</sub> = 2.58 × 10^-3^ = <i>A</i>e<sup>" + M_ + "<i>E</i><sub>a</sub>/293<i>R</i></sup>&emsp;(1)"),
      A("<i>k</i><sub>323 K</sub> = 0.0866 = <i>A</i>e<sup>" + M_ + "<i>E</i><sub>a</sub>/323<i>R</i></sup>&emsp;(2)"),
      A("(1) divided by (2):"),
      A(fr("0.00258", "0.0866") + " = e<sup>" + M_ + "(<i>E</i><sub>a</sub>/<i>R</i>)(1/293 " + M_ + " 1/323)</sup>"),
      A(M_ + fr("<i>E</i>~a~", "8.31") + " (" + fr("1", "293") + " " + M_ + " " + fr("1", "323") + ") = ln(0.0298)"),
      A("<i>E</i>~a~ = +92.1 kJ mol^-1^ (+82.5 kJ mol^-1^ when 0.06 is used)")),
]
W[4] = [
 PART("(a)(i)",
      A("<i>M</i>~r~ of BaSO~4~ = 233.4"),
      A("Amount of BaSO~4~ dissolved in 1 dm^3^ = (0.285 × 10^-3^ / 233.4) × 10 = 1.22 × 10^-5^ mol"),
      A("<i>K</i>~sp~ = [Ba^2+^][SO~4~^2-^] = (1.22 × 10^-5^)^2^ = 1.49 × 10^-10^ mol^2^ dm^-6^")),
 PART("(a)(ii)",
      A("BaSO~4~ <-> Ba^2+^ + SO~4~^2-^"),
      A("When sodium sulfate is added, " + u("[SO<sub>4</sub><sup>" + "2" + MINUS + "</sup>] increases") +
        ". By Le Chatelier’s Principle, " + u("position of equilibrium shifts to left to decrease [SO<sub>4</sub><sup>2" + MINUS + "</sup>]") +
        ". More BaSO~4~ is formed, so " + u("solubility drops") + ".")),
 PART("(b)(i)", IMG(4, "bi")),
 PART("(b)(ii)",
      A("At very low pH, the amine will be fully protonated to form a salt, which can no longer function as a nucleophile for nucleophilic addition in step 1."),
      A("At very high pH, there will be insufficient H^+^ to protonate the OH group in step 2, preventing the formation of a good leaving group (water).")),
 PART("(c)(i)", N("Analysis: working backwards from Z, remove H from " + M_ + "NH and change the C=C to C=N."), IMG(4, "ci")),
 PART("(c)(ii)", N("Analysis: working backwards from Y, change C=N to C=O."), IMG(4, "cii")),
 PART("(c)(iii)",
      TBL([["", "Add Brady’s reagent to each sample", "Add alkaline aqueous iodine and warm"],
           ["<b>P</b>", "orange precipitate formed", "yellow precipitate formed"],
           ["<b>Q</b>", "no orange precipitate formed", "no yellow precipitate formed"]])),
 PART("(c)(iv)",
      A("<b>Z</b> is " + u("more stable") + " than its tautomer as it is resonance stabilised due to " +
        u("delocalisation of π electrons over the 5 atoms in the ring") + ".")),
 PART("(c)(v)", N("Analysis: since Z behaves like a benzene ring, the alkyl groups undergo side-chain oxidation."), IMG(4, "cv")),
 PART("(d)",
      TBL([["<b>Observation</b>", "<b>Type of reaction</b>", "<b>Deduction</b>"],
           ["<b>A</b> and <b>B</b> give <b>C</b>, C~5~H~6~O~5~, upon heating with acidified potassium manganate(VII).",
            "Oxidation<br>Acidic hydrolysis",
            "Complete cleavage of 1 C=C in <b>A</b> (gain 4 O atoms) / <b>A</b> contains " + M_ + "OH<br>Ester bond in <b>B</b> (gain 1 O atom)"],
           ["<b>A</b> and <b>B</b> each exists as a pair of enantiomers but not <b>C</b>.", "-",
            "<b>A</b> and <b>B</b> each has 1 chiral centre and <b>C</b> has no chiral centre."],
           ["1 mole of <b>A</b> and <b>B</b> each produces 0.5 mole of H~2~ gas while 1 mole of <b>C</b> produces 1 mole of H~2~ gas when excess sodium metal is added.",
            "Redox (note: not acid-metal reaction)",
            "<b>A</b>, <b>B</b> and <b>C</b> contain an " + M_ + "OH group<br><b>A</b> and <b>B</b> each has one " + M_ + "OH group while <b>C</b> has two " + M_ +
            "OH groups.<br>(Note: when the amount of the substance is given, use it to deduce the number of functional groups present.)"],
           ["Only <b>C</b> gives orange solid with Brady’s reagent.", "Condensation (note: not oxidation)",
            "<b>C</b> has a ketone group (note: <b>C</b> is an oxidised product, so an aldehyde cannot be present in <b>C</b>.)"],
           ["<b>B</b> reacts with sodium carbonate to form C~5~H~5~O~4~Na and reacts with hot aqueous NaOH to form C~5~H~6~O~5~Na~2~.",
            "Acid-base reaction (note: not acid-carbonate reaction)<br>Alkaline hydrolysis",
            "<b>B</b> has 1 COOH group (since formula only has 1 Na).<br>Ester bond in <b>B</b>"],
           ["<b>A</b> decolourises aqueous bromine.", "Electrophilic addition", "<b>A</b> has a C=C group"]]),
      A("<b>A</b> is"), IMG(4, "dA"), A("<b>B</b> is"), IMG(4, "dB"), A("<b>C</b> is"), IMG(4, "dC")),
]
W[5] = [
 PART("(a)(i)",
      A("I~2~ + 2e^-^ <-> 2I^-^&emsp;" + ES + " = +0.54 V&emsp;(1)"),
      A("Fe^2+^ + 2e^-^ <-> Fe&emsp;" + ES + " = " + M_ + "0.44 V&emsp;(2)"),
      A("Fe^3+^ + e^-^ <-> Fe^2+^&emsp;" + ES + " = +0.77 V&emsp;(3)"),
      A("(1) + (2): Fe + I~2~ -> FeI~2~"),
      A(ES + "~cell~ = +0.54 " + M_ + " (" + M_ + "0.44) = +0.98 V &gt; 0, reaction is spontaneous."),
      A("(1) + (3): FeI~2~ + ½I~2~ -> FeI~3~"),
      A(ES + "~cell~ = +0.54 " + M_ + " 0.77 = " + M_ + "0.23 V &lt; 0, reaction is not spontaneous."),
      A("Iodine can only oxidise iron to Fe^2+^, not Fe^3+^."),
      N("Oxidation of Fe to Fe^2+^ by I~2~ is a stepwise reaction. The Fe^2+^ formed cannot be oxidised by I~2~ to Fe^3+^, by comparing " +
        ES + "~Fe^3+^/Fe^2+^~ = +0.77 V and " + ES + "~I<sub>2</sub>/I<sup>" + M_ + "</sup>~ = +0.54 V.")),
 PART("(a)(ii)", IMG(5, "aii"),
      N(ES + "~Fe^3+^/Fe^2+^~ = +0.77 V and " + ES + "~H<sup>+</sup>/H<sub>2</sub>~ = 0 V"),
      N("Fe^3+^ is reduced and H~2~ is oxidised. Electrons flow from the S.H.E. to the iron compartment."),
      N("An inert Pt electrode should be used.")),
 PART("(a)(iii)",
      A("Fe^3+^ + e^-^ <-> Fe^2+^&emsp;" + ES + " = +0.77 V&emsp;(reaction 1)"),
      A(ES + "~cell~ = " + ES + "~Fe^3+^/Fe^2+^~ " + M_ + " " + ES + "~H<sup>+</sup>/H<sub>2</sub>~ = +0.77 V"),
      A("When H^+^/MnO~4~^-^ is added dropwise to the Fe^2+^/Fe^3+^ half-cell, [Fe^2+^] decreases as Fe^2+^ is oxidised to Fe^3+^."),
      A("By Le Chatelier’s Principle, the position of equilibrium for reaction (1) shifts right to increase [Fe^2+^]."),
      A("Hence <i>E</i>(Fe^3+^/Fe^2+^) becomes more positive and <i>E</i>~cell~ increases."),
      N("This is a redox reaction between KMnO~4~ and Fe^2+^. The change in [Fe^2+^] and [Fe^3+^] will affect <i>E</i>(Fe^3+^/Fe^2+^).")),
 PART("(a)(iv)",
      A("Fe^3+^ has a " + u("high charge density") + ", which " + u("polarises the electron cloud of H<sub>2</sub>O") + ". This " +
        u("weakens the O–H bond") + ", hence resulting in the breaking of the O–H bond to release a H^+^."),
      A("[Fe(H~2~O)~6~]^3+^ + H~2~O <-> [Fe(H~2~O)~5~(OH)]^2+^(aq) + H~3~O^+^")),
 PART("(b)(i)", IMG(5, "bi"),
      N("Common mistake: equation not balanced and putting + on P instead of oxygen.")),
 PART("(b)(ii)",
      A("The lone pair of electrons on the O atom can delocalise into the benzene ring, resulting in strengthening of the C–O bond. Hence the bond does not break easily for nucleophilic substitution to take place."),
      N("Common mistake: explaining the bond strength of C–Cl instead of C–O.")),
 PART("(c)",
      A("• The C:H ratio in <b>X</b> is almost 1:1 / <b>X</b> has a high C:H ratio ⇒ <b>X</b> contains a benzene ring."),
      A("• <b>X</b> rotates plane-polarised light ⇒ <b>X</b> contains a chiral carbon; it has no plane of symmetry and has a non-superimposable mirror image."),
      A("• <b>X</b> undergoes electrophilic substitution with aqueous Br~2~ to give compound <b>Y</b> ⇒ <b>X</b> is a phenylamine ⇒ one of the 2, 4, 6 positions relative to the first substituent on benzene is occupied by another substituent."),
      A("• <b>X</b> undergoes acid-base reaction with sodium carbonate to give a salt ⇒ <b>X</b> contains a " + M_ + "COOH group."),
      A("• <b>X</b> does not react with FeCl~3~ ⇒ <b>X</b> cannot be a phenol."),
      A("• " + M_ + "OH in " + M_ + "COOH undergoes nucleophilic substitution with PCl~5~ to give " + M_ +
        "COCl, which subsequently undergoes condensation with the " + M_ + "NH~2~ in phenylamine to form a 5-membered ring ⇒ the " +
        M_ + "NH~2~ group and the other substituent on the benzene ring are <i>ortho</i> to each other."),
      A("<b>X</b>:"), IMG(5, "cX"), A("<b>Y</b>:"), IMG(5, "cY"), A("<b>Z</b>:"), IMG(5, "cZ"),
      N("Common mistakes: relating the reaction with aqueous Br~2~ to an alkene instead of phenylamine, and forgetting to include a chiral carbon in structure <b>X</b>."),
      N("Also, the reaction between <b>X</b> and Na~2~CO~3~ is classified as an acid-base reaction and NOT an acid-carbonate reaction.")),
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
assert len(assets) == 22, len(assets)
(OUT / "worked_solutions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "answer_assets.json").write_text(json.dumps(assets, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "worked solutions,", sum(h.count('class="lab"') for h in out.values()), "parts,", len(assets), "answer assets")
for a in assets:
    print("  Q%d %-10s offset %d  %s" % (a["question"], a["slot"], a["offset"], a["path"]))
