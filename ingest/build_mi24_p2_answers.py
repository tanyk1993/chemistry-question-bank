"""Hand transcription of the MI 2024 H2 Prelim Paper 2 (9729/02) worked solutions (19-page Word-exported PDF + docx twin; the solutions
are the question paper with the answers typed into it: blue = answer, underline = the school's mark keywords, red = [n] ticks and
marking notes, magenta = tick notes on the 2(c)(i) drawing, yellow-highlighted pictures = drawn answers) -> worked_solutions.json +
answer_assets.json (feeds gen_answers_migration.py --type structured). The 11 drawn answers are snipped from the Word PDF by
crop_mi24_p2_answers.py (Q4(g)(ii) is the school's own raster with the NH3 curve).

Run from the repo root:
    python3 -I ingest/build_mi24_p2_answers.py <outdir> <questions_dir>
(<questions_dir> = the folder holding questions.json from build_mi24_p2.py; the worked-solution labels must be exactly the question
parts that carry a mark badge.)

Conventions (claude/style-guide.md SS6): div.worked-solution > div.part > (span.lab + div.body); answers in span.ans with <u> on the
school's underlined mark keywords; figures are bare img.ws-fig[data-asset] (MI_H2_P2_Q<n>_ans-<slot>_2024.png); tables are table.cmp;
the school's red marking notes are kept as p.mark-note. Dropped: the [n] / tick marks and the "[Total: n]" lines. The examiner
magenta tick notes stay on the 2(c)(i) picture (user ruled: keep them on).

SPELLING / GRAMMAR FIXES made to the school's answers (standing ruling; listed to the user, veto-able):
  1(c)(ii)  "due their proximity" -> "due to their proximity";
  3(a)(iii) second option "14H+ 6e-" -> "14H+ + 6e-" (missing plus);
  4(c)      "lesser energy" -> "less energy";  4(d) "Lesser carbon dioxide" -> "Less carbon dioxide";
  5(c)(ii)  "solutions appears colourless" -> "solutions appear colourless";
  5(f)(i)   "6 x 2 = 12" -> "6 × 2 = 12";
  2(b)(ii)  red note "dissocation" -> "dissociation";
  2(a)(ii) / 2(c)(i) / 3(c)(ii) / 5(f)(ii): the red "[2] for all 6 values"-style lines are typed as "2 marks for ..." (a [n] may not
  appear in a worked solution).
Checked and left as printed (no error found): 1(a)(iv) ratio 100; 1(c)(iv) 57.6% / 44.1%; 2(b)(ii) Ka = 6.31 x 10^-10; 2(e)(ii) Mr 51.5 (calculated
  51.49); 3(a)(ii) -0.03 V; 3(a)(iv) +0.26 V; 3(c)(ii) 1.77 x 10^-10; 4(b)(iii) +173 kJ mol-1 (172.9); both candidate structures of E (C7H16O,
  tertiary, chiral) and F, G (Paal-Knorr).
"""
import json, re, sys
from pathlib import Path

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
QDIR = Path(sys.argv[2])
PFX, YEAR = "MI_H2_P2", 2024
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
RARR = "⇌"
STD = sup('<span class="pl-sym">⦵</span>')
MDM = "mol dm" + sup(M + "3")
KJ = "kJ mol" + sup(M + "1")
EO = lambda s="cell": i("E") + STD + sub(s)
def T(m, e):
    s = ("%s" % e).replace("-", M)
    return "%s × 10%s" % (m, sup(s))
OR = P(A("OR"))
H2O = "H" + sub(2) + "O"
O2 = "O" + sub(2)
CO2 = "CO" + sub(2)
IO3 = "IO" + sub(3) + sup(M)
IM = "I" + sup(M)

ASSETS = []
def _path(qn, slot): return "%s_Q%d_ans-%s_%d.png" % (PFX, qn, slot, YEAR)
def IMG(qn, slot):
    ASSETS.append((qn, slot))
    return '<p><img class="ws-fig" data-asset="%s" alt=""></p>' % _path(qn, slot)

W = {}
# ------------------------------------------------------------------ Q1
W[1] = [
 PART("(a)(i)",
      P(A(u("Using Expt 1 and 2") + ", where [H" + sup("+") + "] and [" + IM + "] are kept constant,")),
      P(A(u("When [" + IO3 + "] doubles, the initial rate doubles") + ".")),
      P(A("Hence the reaction is " + u("1" + sup("st") + " order with respect to " + IO3) + ".")),
      P(A(u("Using Expt 2 and 3") + ", where [H" + sup("+") + "] and [" + IO3 + "] are kept constant,")),
      P(A(u("When [" + IM + "] doubles, the initial rate quadruples") + ".")),
      P(A("Hence the reaction is " + u("2" + sup("nd") + " order with respect to " + IM) + "."))),
 PART("(a)(ii)",
      P(A("rate = " + i("k") + " [" + IO3 + "][H" + sup("+") + "]" + sup(2) + "[" + IM + "]" + sup(2)))),
 PART("(a)(iii)",
      P(A("Expt 4: [H" + sup("+") + "] = 0.100 " + MDM)),
      P(A("Expt 5: [H" + sup("+") + "] = 0.0100 " + MDM))),
 PART("(a)(iv)",
      P(A(frac("rate at pH 1.0", "rate at pH 2.0") + " = " + frac("(0.100)" + sup(2), "(0.0100)" + sup(2)) + " = 100")),
      N("with working, ecf from (iii)")),
 PART("(b)",
      P(A("step 1: Fe" + sup("3+") + " + " + IM + " " + RARR + " FeI" + sup("2+"))),
      P(A("step 2: FeI" + sup("2+") + " + " + IM + " → Fe" + sup("2+") + " + I" + sub(2) + sup(M) + "  OR  FeI" + sup("2+") + " + " + IM + " → FeI" + sub(2) + sup("+"))),
      P(A("step 3: Fe" + sup("3+") + " + I" + sub(2) + sup(M) + " → Fe" + sup("2+") + " + I" + sub(2) + "  OR  Fe" + sup("3+") + " + FeI" + sub(2) + sup("+") +
          " → 2Fe" + sup("2+") + " + I" + sub(2))),
      P(A("rate-determining step: 2"))),
 PART("(c)(i)",
      P(A("cis-trans isomerism"))),
 PART("(c)(ii)", IMG(1, "cii"),
      P(A(u("Intramolecular hydrogen bonds form") + " between the two COOH groups due to their proximity to each other.")),
      P(A("This results in " + u("less extensive intermolecular hydrogen bonds forming") + " and hence maleic acid has a lower melting point.")),
      N("diagram + explanation")),
 PART("(c)(iii)", IMG(1, "ciii")),
 PART("(c)(iv)",
      P(A("for reaction 1.1:")),
      P(A("atom economy")),
      P(A("= (4 × 12 + 2 × 1 + 3 × 16) / (4 × 12 + 2 × 1 + 3 × 16 + 4 × 18.0) × 100%")),
      P(A("= 98/170")),
      P(A("= 57.6%")),
      P(A("for reaction 1.2:")),
      P(A("atom economy")),
      P(A("= (4 × 12 + 2 × 1 + 3 × 16) / (4 × 12 + 2 × 1 + 3 × 16 + 2 × 18.0 + 2 × 44.0) × 100%")),
      P(A("= 98/222")),
      P(A("= 44.1%")),
      N("both values"),
      P(A(u("Reaction 1.1") + " should be used because it has the " + u("larger atom economy") + "."))),
 PART("(c)(v)",
      P(A(u("Benzene") + " in reaction 1.2 is " + u("toxic") + "  OR")),
      P(A("Reaction 1.1 " + u("does not generate CO" + sub(2)) + " which is a " + u("greenhouse gas") + ".")),
      N("ecf from (iv): butane is more flammable than benzene, etc.")),
]
# ------------------------------------------------------------------ Q2
W[2] = [
 PART("(a)(i)", IMG(2, "ai"),
      P(A("linear"))),
 PART("(a)(ii)",
      TBL(("", "carbon", "nitrogen", "oxygen"),
          ("oxidation number of element in reactant", M + "4", M + "3", "0"),
          ("oxidation number of element in product", "+2", M + "3", M + "2")),
      N("2 marks for all 6 values"),
      N("1 mark for 3–5 correct values")),
 PART("(b)(i)",
      P(A("Weak acids are acids that " + u("partially dissociate / ionise") + " in aqueous solution to give " + u("H" + sup("+")) + "."))),
 PART("(b)(ii)",
      P(A("[H" + sup("+") + "] = 10" + sup(M + "5.1"))),
      P(A("= 7.943 × 10" + sup(M + "6") + " " + MDM)),
      P(A(i("K") + sub("a") + " = " + frac("[H" + sup("+") + "][CN" + sup(M) + "]", "[HCN]"))),
      P(A("= " + frac("(7.943 × 10" + sup(M + "6") + ")" + sup(2), "0.10 " + M + " 7.943 × 10" + sup(M + "6")))),
      P(A("= 6.31 × 10" + sup(M + "10") + " " + MDM)),
      N("since the “change” is known, mark not awarded if assumption is made that degree of dissociation is small, such that "
        "[HCN]" + sub("eqm") + " = [HCN]" + sub("initial") + " (although final answer is same)")),
 PART("(c)(i)",
      P(A(u("Nucleophilic Addition"))),
      P(A("HCN " + RARR + " H" + sup("+") + " + CN" + sup(M))),
      P(A("NaCN → Na" + sup("+") + " + CN" + sup(M) + "  OR  NaOH + HCN → Na" + sup("+") + " + CN" + sup(M) + " + " + H2O)),
      IMG(2, "ci"),
      N("3 marks – all 9 (✓); 2 marks – any 5 (✓); 1 mark – any 3 (✓)")),
 PART("(c)(ii)",
      P(A("sp" + sup(2)))),
 PART("(c)(iii)",
      P(A(u("No") + ", as 2-hydroxy-2-methylpropanenitrile is " + u("not chiral") + ".")),
      N("“reaction produces a racemic mixture” not accepted (product is not even chiral to begin with)")),
 PART("(d)(i)",
      P(A("The electrostatic " + u("repulsion") + " between " + u("similarly charged ions / anions") + " S" + sub(2) + "O" + sub(3) + sup("2" + M) +
          " and CN" + sup(M) + " leads to a " + u("high activation energy") + " for the reaction."))),
 PART("(d)(ii)",
      P(A("At high concentrations of sodium thiosulfate, the " + u("active sites") + " on rhodanese are " + u("fully occupied / saturated") +
          ", hence increasing the concentration of sodium thiosulfate will not increase the rate of reaction."))),
 PART("(e)(i)",
      TBL(("", "C", "N"),
          ("% by mass", "46.2", "53.8"),
          ("% by mass / " + i("A") + sub("r"), "46.2/12 = 3.85", "53.8/14 = 3.84"),
          ("Simplest mole ratio", "1", "1")),
      P(A("empirical formula is CN"))),
 PART("(e)(ii)",
      P(A("Using " + i("pV") + " = " + i("nRT") + ",")),
      P(A("101 × 10" + sup(3) + " × 0.500 × 10" + sup(M + "3") + " = " + frac("1.05", i("M") + sub("r")) + " × 8.31 × 298")),
      P(A(i("M") + sub("r") + " of cyanogen = 51.5 (1dp)")),
      N("Check for conversion of units for pressure to Pa and volume to m" + sup(3) + "."),
      P(A("Let molecular formula of cyanogen be (CN)" + sub(i("n")))),
      P(A("(CN)" + sub(i("n")) + " = 51.5")),
      P(A(i("n") + " = 51.5 ÷ (12 + 14)")),
      P(A(i("n") + " = 2")),
      P(A("Molecular formula of cyanogen is C" + sub(2) + "N" + sub(2)))),
]
# ------------------------------------------------------------------ Q3
CR2 = "Cr" + sub(2) + "O" + sub(7) + sup("2" + M)
W[3] = [
 PART("(a)(i)",
      P(A(CR2 + " + 14H" + sup("+") + " + 6" + CL + sup(M) + " → 2Cr" + sup("3+") + " + 7" + H2O + " + 3" + CL + sub(2)))),
 PART("(a)(ii)",
      P(A(EO() + " = +1.33 " + M + " (+1.36)")),
      P(A("= " + M + "0.03 V"))),
 PART("(a)(iii)",
      P(A(CL + sub(2) + " + 2e" + sup(M) + " " + RARR + " 2" + CL + sup(M) + "&emsp;" + EO("red") + " = +1.36 V")),
      P(A("When dilute HC" + L + " is used, " + u("[" + CL + sup(M) + "] is lowered") + " and the " + u("resultant " + i("E") + sub("cell") + " will be more negative") +
          " and hence " + CL + sub(2) + " will not be produced.")),
      OR,
      P(A(CR2 + " + 14H" + sup("+") + " + 6e" + sup(M) + " " + RARR + " 2Cr" + sup("3+") + " + 7" + H2O + "&emsp;" + EO("red") + " = +1.33 V")),
      P(A("When dilute HC" + L + " is used, " + u("[H" + sup("+") + "] is lowered") + " and the " + u("resultant " + i("E") + sub("cell") + " will be more negative") +
          " and hence " + CL + sub(2) + " will not be produced.")),
      N("1 mark: either case to show the decrease in concentration leading to " + i("E") + sub("cell") + " is more negative")),
 PART("(a)(iv)",
      P(A(EO() + " = +1.33 " + M + " (+1.07)")),
      P(A("= +0.26 V")),
      P(A("> 0 (spontaneous)")),
      N("insufficient to just say " + i("E") + STD + sub("Br2/Br") + " &lt; " + i("E") + STD + sub("C" + L + "2/C" + L)),
      P(A(u("No") + ", as " + u("HBr will be oxidised to Br" + sub(2)) + ".")),
      N("with working")),
 PART("(a)(v)",
      P(A("Compound " + b("B") + ":")), IMG(3, "av"),
      P(A("Compound " + b("C") + ":")), IMG(3, "av2")),
 PART("(b)(i)",
      P(A("PC" + L + sub(5) + " + 4" + H2O + " → H" + sub(3) + "PO" + sub(4) + " + 5HC" + L)),
      P(A("The solution will turn " + b(u("red")) + " due to the formation of a strongly acidic solution."))),
 PART("(b)(ii)",
      P(A("Ethanol or CH" + sub(3) + "CH" + sub(2) + "OH"))),
 PART("(b)(iii)",
      P(A("CH" + sub(3) + "CH" + sub(2) + "OH + PC" + L + sub(5) + " → CH" + sub(3) + "CH" + sub(2) + "C" + L + " + POC" + L + sub(3) + " + HC" + L))),
 PART("(b)(iv)",
      P(A("The central N atom does not have low-lying vacant orbitals to expand octet.")),
      OR,
      P(A("N atom is smaller than P atom and the bulky –NR" + sub(2) + " groups around the N atom results in too much steric hindrance."))),
 PART("(b)(v)",
      P(A("An acid-base reaction would take place instead."))),
 PART("(c)(i)",
      P(A(i("K") + sub("sp") + " = [Ag" + sup("+") + "][C" + L + sup(M) + "]"))),
 PART("(c)(ii)",
      P(A("[AgC" + L + "] = [Ag" + sup("+") + "] = [C" + L + sup(M) + "] = " + T("1.33", -5) + " " + MDM)),
      P(A(i("K") + sub("sp") + " = (" + T("1.33", -5) + ")" + sup(2) + " = " + T("1.77", -10) + " mol" + sup(2) + " dm" + sup(M + "6"))),
      N("1 mark for value"),
      N("1 mark for units")),
]
# ------------------------------------------------------------------ Q4
W[4] = [
 PART("(a)",
      P(A("4 mol"))),
 PART("(b)(i)",
      P(A("Entropy is a measure of the " + u("disorderliness") + " of a system. It gives a measure of the " +
          u("extent to which particles and energy are distributed within the system.")))),
 PART("(b)(ii)",
      P(A("As the " + u("amount of gaseous product is more than the amount of gaseous reactants") + " (4 &gt; 2), this results in " +
          u("more ways to arrange the particles and distribute the energy") + " and hence the change in entropy is positive."))),
 PART("(b)(iii)",
      P(A(DEL + i("G") + " = " + DEL + i("H") + " " + M + " T" + DEL + i("S"))),
      P(A(DEL + i("G") + " = +206 " + M + " 298(" + frac("+111", "1000") + ") = +173 " + KJ)),
      P(A("Since " + DEL + i("G") + " &gt; 0, reaction is " + b(u("not spontaneous")) + " at 298 K.")),
      N("ecf significance based on sign of calculated value")),
 PART("(c)",
      P(A("Yes. MgO should be used instead because MgCO" + sub(3) + " has a " + u("lower thermal decomposition temperature") + " than CaCO" + sub(3) +
          ", hence " + u("less energy would be required to release the CO" + sub(2)) + " and regenerate MgO for subsequent use."))),
 PART("(d)",
      P(A("Less carbon dioxide will be emitted because burning ammonia does not produce carbon dioxide."))),
 PART("(e)",
      P(A("Ammonia is toxic.")),
      OR,
      P(A("High chance of forming oxides of nitrogen at high temperatures."))),
 PART("(f)",
      P(A("cathode: ½O" + sub(2) + " + 2e" + sup(M) + " → O" + sup("2" + M))),
      P(A("anode: H" + sub(2) + " + O" + sup("2" + M) + " → " + H2O + " + 2e" + sup(M)))),
 PART("(g)(i)",
      P(A("When compressed, the ammonia molecules are " + u("close enough for the strong hydrogen bonds to become significant") +
          ", causing ammonia to be liquefied.")),
      N("Intermolecular forces of attraction acceptable here")),
 PART("(g)(ii)", IMG(4, "gii")),
]
# ------------------------------------------------------------------ Q5
def so(n, e): return n + sup(e)
W[5] = [
 PART("(a)",
      P(A("f block"))),
 PART("(b)",
      P(A("2HoF" + sub(3) + " + 3Ca → 2Ho + 3CaF" + sub(2)))),
 PART("(c)(i)",
      P(A("La" + sup("3+") + ": " + " ".join([so("1s", 2), so("2s", 2), so("2p", 6), so("3s", 2), so("3p", 6), so("3d", 10), so("4s", 2), so("4p", 6),
                                              so("4d", 10), so("5s", 2), so("5p", 6)]))),
      P(A(i("(essentially [Xe])")))),
 PART("(c)(ii)",
      P(A("La" + sup("3+") + " has " + u("no electrons in the 4f orbitals") + " and " + u("no f–f transitions can take place") +
          ". Hence solutions appear colourless."))),
 PART("(c)(iii)",
      P(A("There is extra stability associated with a half filled 4f subshell.")),
      OR,
      P(A("To reduce interelectronic repulsion between paired electrons in the 4f orbital."))),
 PART("(c)(iv)",
      P(A("Across the period, " + u("nuclear charge increases") + " but " + u("shielding effect is the same as electrons are added to the 4f orbitals") +
          " which have negligible shielding effect, hence the " + u("effective nuclear charge increases") + ".")),
      P(A("There is " + u("greater nuclear attraction on the valence electrons") + " resulting in a smaller ionic radius."))),
 PART("(d)",
      P(A("The lanthanoid ions are larger than the transition metal ions hence there is space for more ligands.")),
      OR,
      P(A("There are more orbitals available to accept lone pairs of electrons from ligands."))),
 PART("(e)",
      P(A("Cerium has energetically accessible vacant orbitals that can be used to form weak bonds with the reactant particles.")),
      OR,
      P(A("Cerium is able to exist in multiple oxidation states."))),
 PART("(f)(i)",
      P(A("6 × 2 = 12"))),
 PART("(f)(ii)",
      P(A(b("E") + " is alcohol based on the red colour with cerium(IV) ammonium nitrate.")),
      P(A(b("E") + " is a tertiary alcohol since it was not oxidised by acidified dichromate.")),
      P(A(b("E") + " has a chiral centre / has a carbon bonded to four different groups")),
      N("2 marks – 3 points"),
      N("1 mark – 2 points"),
      IMG(5, "fii"), OR, IMG(5, "fii2")),
 PART("(g)",
      P(A(b("F") + ":")), IMG(5, "g"),
      P(A(b("G") + ":")), IMG(5, "g2")),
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
