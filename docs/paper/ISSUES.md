# Paper draft: issues log

Line P1. Every place where the sources disagree, are stale, or where the paper had to choose the weaker claim.
File references are to the repository at commit 0c8b416 (branch `claude/sleepy-newton-ik980m`), unless noted.
Severity: **S** = substantive (affects what the paper may claim), **M** = moderate (numbers or scope differ),
**C** = cosmetic or stale wording. Each entry says which version the paper uses.

## A. Status of the main theorem

**A1 (S). "Both bounds are complete on the trust base" vs "the proof is not complete".**
- `lines/L9/PROOF.md:10-13` says, after referee 11: "both bounds are complete on the trust base ... Both halves are
  [cert] to c <= 1500".
- `README.md:16-21` says: "The proof is not complete. It is conditional on an explicit trust base, and for circles
  beyond curvature 1500 both bounds still rest on three open combinatorial statements in our repair of a cited lemma
  ... and on a published tiling lemma (Annals 7.3) whose proof is being re-proved."
- These are compatible only if "trust base" includes the cited Annals Lemma 10.3, whose published proof the project
  itself reports as invalid in three of four cases (`lines/L9/PROOF.md:16-19`). A cited result whose proof is believed
  broken cannot sit in a trust base unqualified.
- Paper uses: the README version. Both halves of the identification step are stated as conditional on hypotheses
  (A1)/(A2) about the band packing, and the status of those hypotheses is given separately.

**A2 (S). PROOF.md sec. 0 is stale against its own header.**
- `lines/L9/PROOF.md:135-137`: "Repaired since: Ford circles all q and diamond circles all k (both refereed, R7); the
  remaining circles are open (L20)."
- `lines/L9/PROOF.md:39-52` (header, later): (a2) holds "for **every** circle of the band packing" via L21 P1-P3,
  refereed by R9 and R11, given cited Annals inputs.
- `lines/L9/PROOF.md:496` (sec. 6, C1(a)): "Referee 5 ...: **pending**", while the header (`:111-113`) and
  FINDINGS (14:56Z entry, `FINDINGS.md:2489`) record referee 5 as done.
- `lines/L9/PROOF.md` ledger row P3 (sec. 4.2) still says "certified for Ford q <= 64, gasket curvature <= 150 only".
- Paper uses: the header's later status, but stated as "proved given cited Annals inputs", with the list of those
  inputs, and with the note that one of them (the lower bound of Lemma 10.3) is itself under repair.
- Suggested fix for the owner of PROOF.md: one status block, dated, replacing secs. 0 and 6 C1(a).

**A3 (M). What "link 1 is Lean" means.**
- `README.md:109`: link 1 "Local laws on the seam give the closed form ... **Lean**; the seam laws are hypotheses there".
- `lines/L8/STATUS.md:123` (Phase C) confirms: seam laws are hypotheses.
- `lines/L8/STATUS.md:315-323`: `switch_ratio_of_construction` has "no hypotheses", but takes the unit-interval moments
  as the construction's definitions; "the Riemann-sum limit that identifies the closed-form moments with integrals of
  the limit profile is not" in Lean (`lines/L8/STATUS.md:325-328`).
- `lines/L9/PROOF.md:526`: the proof does "**Not need** the seam laws as hypotheses (u* is defined by the construction)".
- These are consistent, but easy to misread: the Lean "link 1" proves the algebra of a derivation whose hypotheses
  (S0-S5 of `lines/L7/derivation.md:41-46, 158-200`) are not proved, while the proof of the theorem goes through a
  different route (construction + verification, Step D) in which the seam laws are properties of the construction.
- Paper uses: sec. 3 is labelled as a derivation under hypotheses S0-S5; sec. 4 states that the proof does not use
  them; the Lean label is attached only to the algebra.

**A4 (M). The derivation's hypothesis S5 (branch selection) is [N] (numerical) in L7 and carries through to the
construction.**
- `lines/L7/derivation.md:196-200`: S5 selects "among solutions that are numerically identical"; status [N].
- `lines/L10/NOTES.md:11-20`: the construction uses the separated branch (sX, sY) as a definition.
- `lines/L8/STATUS.md:142`: `mu_of_cross` lists "separation (S5)" as a hypothesis.
- For the proof this is harmless (the construction is a definition, and Step D verifies it), but it means the claim
  "the seam system has a unique solution" is false without S5 (L3c: 145 of 8191 nodes have second roots).
- Paper uses: says uniqueness holds on the separated branch; the theorem does not depend on it.

## B. Definitions and conventions

**B1 (C). Switch height: 2c + 2 or 2c + 3.**
- `lines/L9/NOTES.md:12` (heading) "the switch height is exactly 2 c(W) + 2" and `:26` "H_switch(W) = 2c(W) + 2 (rows
  with U = B) = 2 cap_rows(W) + 1 (rows of 2s)". The second equality is false as arithmetic, since cap_rows = c + 1
  gives 2 cap_rows + 1 = 2c + 3.
- `README.md:34` and `lines/L9/PROOF.md:200,226` and Lean `band_of_twos_iff` (`lines/L8/STATUS.md:102`): 2c + 3 for
  the band of 2s; 2c + 2 is the first H with a row where U = B.
- `FINDINGS.md:4106` heading also says "2c + 2 exactly".
- Paper uses: two named thresholds, H = 2c + 2 (a row with U = B) and H = 2c + 3 (a row of 2s); the switch height is
  the latter. The L9 NOTES sentence should be corrected to "... = 2 cap_rows(W) (rows with U = B); the band of 2s first
  appears at 2c + 3 = 2 cap_rows + 1".

## C. Numbers

**C1 (M). Several generations of fitted values coexist.**
- `lines/L7/derivation.md:294-295`: switch ratio 1.36285 ± 0.00011, β = 0.18903 ± 0.00026 (W >= 840, older data).
- `README.md:173-176`: 1.362828 ± 0.000036 (linear) and 1.362785 ± 0.000052 (1/W correction), 24 widths 840-14400;
  β = 0.188957 ± 0.000048 (`README.md:315`).
- Not a contradiction (different data sets), but the paper must quote one set with its source.
- Paper uses: the README set, with the data range; the L7 set is mentioned as an earlier fit.

**Re-diff of README at f8f613d (README commit 0ff29fa) against this list.** Fixed in README: D1, E1-E10, F1-F4, F7,
F9, H2 (each marked below). Not README items or still open: A1-A5 (line notes), B1 (L9 NOTES), C1, D2-D5, E11
(FINDINGS/L5), E12 (README still says 808; current axiom-check file has 814), E13, E14, F5, F6, F8, F10, G1 (left
as is on purpose, see G1), G2, H1, H3, H4.

## D. Literature and prior work

**[RESOLVED 2026-12-13: journal version read, `docs/library/LBR_DM2002.md` (84ea6db); paper section 1.2 now cites [LBR02] with page numbers] D1 (S). The prior-work claims about Marguin (1997) and Le Borgne-Rossin (2002) are not supported by anything the
repository has read.**
- `README.md:7-9` ("Marguin (1997) and Le Borgne and Rossin (2002) saw this threshold near 1.36 to 1.37 and said it had
  no known explanation") and `README.md:325-328` (Le Borgne-Rossin "proved the cap, band, cap structure for
  p >= sqrt2 q with caps between q/2 and q/sqrt2, estimated the caps at about 0.68q, described the flip ...
  They cite Marguin's 1997 thesis (band for p/q > 1.369)").
- Source of these sentences: the user's original brief, `docs/brief.md:114-115`, not a document the project read.
- What was read: the HAL deposit hal-00016377 (2006, French, LaCIM-style text), `docs/library/WALLS.md:140-156`:
  three parts only for q >= p(2 + 3 sqrt2)/2 (ratio about 3.12), resting on a stated conjecture R' >= R; "No
  discussion of a square-to-band flip, of a sharp threshold, or of any constant near 0.68 / 1.36".
- The Discrete Math. version was not obtained (`docs/library/WALLS.md:127`); a search snippet of its abstract says
  "p > 2q" (`docs/literature.md:144-148`). Marguin's thesis was not obtained (`docs/library/WALLS.md:128`,
  `docs/literature.md:158`). `FINDINGS.md:250-252` already flags this.
- So the repository has three different thresholds attributed to Le Borgne-Rossin: 3.12 (HAL, read), 2 (DM snippet),
  sqrt2 (brief/README, unsourced).
- Paper uses: cites the HAL text for what it says; reports the brief's attributions to the DM version and to Marguin
  explicitly as second-hand and unverified. The README sentence should be softened until the DM text is read.
- Note: in the HAL text p and q are the short and long sides, the opposite of the brief's usage.

**D2 (C). Publication years.** Pegden-Smart "Stability of patterns" is arXiv 2017, Ann. Henri Poincare 2020;
Melchionna is arXiv 2020, DCDS 2022. README (`README.md:330-336`) uses the arXiv years. Paper gives both.

**D3 (M). Published versus arXiv texts.** Every LPS citation was checked against arXiv versions (GAFA: 1208.4839v2;
Annals: 1309.3267 v1-v4), not the journal texts (`lines/L9/PROOF.md:482-484`). Numbering may differ. Paper says so.

**D4 (M). Federer 2.10.25 (C3) was not read**; only secondary sources (`lines/L13/C1bd_C2_C3.md:86-89`,
`FINDINGS.md:2802`). Paper lists C3 as [cited, not checked against the source].

**D5 (C). Dhar 1990 and Berend-Frougny are cited from memory.** Dhar is not needed (burning test is in Lean,
`lines/L9/PROOF.md:212-213`). Berend-Frougny is used only by line L31 (`FINDINGS.md:39`). Paper does not cite
Berend-Frougny, and cites Dhar only for the model's definition, marked as not checked.

**A5 (C). LPS-free lower bound: "[open, not attempted]" vs "[proved, modulo CIL]".**
- `lines/L9/NOTES.md:694-697`: making the K_L bound a limit statement "needs a T1-type convergence for the K_L class
  ... [open, not attempted]".
- `lines/L9/NOTES.md:784` (sec. 5.2, later): Theorem T1_L "[proved, modulo CIL as in 2.6]"; `lines/L9/PROOF.md` sec. 5
  agrees.
- `lines/L9/NOTES.md:893`: the certified value (~1.33) was STOPPED; h_L ~ 0.6708 is numerical only.
- Paper uses: the inequality liminf c/W >= h_L is proved given CIL; the value of h_L is [measured].

## E. Evidence and numbers (checked against L1, L2, L3c, L5, L14, L16)

**[fixed in README, orchestrator 19:51Z] E1 (S). The W = 13200 prediction was a miss by one row, not a hit.**
- `README.md:176-178`: "Predictions committed before the runs finished: caps 7360 (W = 10800), 9813 (14400) and 8995
  (13200) ... All came out exactly."
- `lines/L1/NOTES.md:126-127`: L1's pre-registered value was **13200 -> 8996**. Measured cap: 8995
  (`lines/L1/pulls.md:36`).
- `FINDINGS.md:4557` (orchestrator, same time): "8995 would exclude the alternative; 8996 is neutral". That is a
  conditional statement, not a prediction of 8995.
- `FINDINGS.md:2975`: "The 16800 prediction (11448) was off by 1". But 16800 was predicted 11449 and hit
  (`lines/L1/NOTES.md:128`, `FINDINGS.md:4032`); the width is swapped with 13200.
- Paper uses: 13200 reported as off by one (within the lattice noise that L16 later measured), and the README claim
  "every prediction committed before its run finished came out right" (`README.md:13-14`) is not repeated.

**[fixed in README, orchestrator 19:51Z] E2 (S). Not all large-grid predictions were clean pre-registrations.**
- 14400: committed (15:36:49Z) while L1's run was already going (`FINDINGS.md:4184-4188`, README caveat).
- 19200: committed at e924a7a 16:46:18Z; the solver had started 16:13:12Z (`FINDINGS.md:839-841`).
- 24000: launched 13 s before the commit; result about 85 min later.
- 28800 (predicted 19625): no result yet (`README.md:91`).
- The L14 rule is "the only integer in h(W+1) + [-0.12, 0.93]", an empirical offset band from L1's 34 widths
  (`FINDINGS.md:1530-1533`). L16 later measured c - h(W+1) in [-1.28, 0.09] on all W >= 200 (`lines/L16/NOTES.md:21`),
  i.e. cap offsets in [-0.28, 1.09], wider than the band used. So the band rule can fail by one at some widths.
- Paper uses: lists each prediction with its timing caveat; calls them tests of "closed form plus an empirical
  offset", as FINDINGS does.

**[fixed in README, orchestrator 19:51Z] E3 (S). The "h pinned to about 4e-5" claim has no script; the interval is reproducible and has total width 3.8e-5.**
- `README.md:21-23`, `FINDINGS.md:60`: the large-grid predictions "pin h only to about ±4·10⁻⁵ (the earlier fitted
  value 0.681425 predicts the same caps at 19200 and 24000)". No script or log computes this.
- Reproduced (P1 helper, and rechecked here): with the band rule [-0.12, 0.93], 19200 admits h in
  [0.681374, 0.681429], 24000 admits [0.681391, 0.681435]; intersection [0.681391, 0.681429], total width 3.8e-5,
  i.e. about ±1.9e-5 around its centre, not ±4e-5. 0.681425 is inside; the closed form 0.681397 is inside.
- At 28800 the rule gives 19625 for the closed form and 19626 for 0.681425, so the pending run discriminates
  (under the band rule).
- Paper uses: "an interval of total width about 4e-5", with the computation in sec. 5.3, and flags it as a
  P1 computation not in the repository's scripts. Script now committed: `docs/paper/h_interval.py` (log `h_interval.log`).

**[fixed in README, orchestrator 19:51Z] E4 (S). The excluded "alternative β" came from an input that was later withdrawn.**
- Alternative: β = 0.188671 (h = 0.681472, ratio 1.362943), `lines/L1/pulls.py:2,7`.
- Its origin: L2's plug-in of a measured τ_X = 1.722 (`lines/L2/NOTES.md:104-108`: "a plug-in of a measured
  number, not a derivation"). L2 later withdrew τ_X = 1.722 as a pairing artefact (`lines/L2/NOTES.md:17`).
- So the 3.4-6.8σ exclusion rules out a value that no current argument supports. It is still a useful check that the
  data resolve β at the 3e-4 level, but it is not exclusion of a live competitor.
- The range "3.4 to 6.8σ" is over L1's β fits (`lines/L1/NOTES.md:21-22`); `lines/L1/pulls.md:53,57,59` show three
  further fits (with a c/L^2 term) at 3.3, 1.2 and 1.0σ.
- Paper uses: the full range of pulls including those three, and states the withdrawn origin.

**[fixed in README, orchestrator 19:51Z] E5 (M). β "within 0.8σ" is one fit among several; L1's preferred fit differs.**
- README 0.188957 ± 0.000048 (`README.md:319`) = 30-width-stage a + b/L, W >= 3000 (`FINDINGS.md:4256`).
- L1 final preferred: 0.188932 ± 0.000038, W >= 2000, touch-only, n = 22, pull -0.2 (`lines/L1/NOTES.md:19`).
- Across fits, model pulls range -1.8 to +1.5 (`lines/L1/pulls.md:44-47`, `lines/L1/NOTES.md:21`).
- Errors are OLS standard errors from residual scatter; lattice quantisation is treated as noise.
- Paper uses: L1's preferred value and the full pull range.

**[fixed in README, orchestrator 19:51Z] E6 (M). Fitted switch ratio: README values are from an earlier stage.**
- README 1.362828 ± 0.000036 / 1.362785 ± 0.000052 (24 widths, 840-14400) = `lines/L1/NOTES.md:148-149`.
- Current `lines/L1/fits.txt:3-4` (n = 30): 1.362823 ± 0.000035 and 1.362795 ± 0.000057.
- L1 final preferred: 1.36280 ± 0.00006 (h = 0.681401 ± 0.000032), cap = hL + c + d/L, W >= 2000, n = 25
  (`lines/L1/NOTES.md:17-18`).
- README cap h 0.681394 ± 0.000023 (`README.md:320`) vs current 0.681399 ± 0.000019 (`lines/L1/pulls.md:69`).
- Paper uses: the current fits.txt values and L1's preferred value.

**[fixed in README, orchestrator 19:51Z] E7 (M). README's c(W) examples are switch heights.**
- `README.md:72`: "c(W) is computer-proved ... for example 26169 at W = 19200 and 32711 at W = 24000".
- These are H_switch = 2c + 3; c = 13083 and 16354 (`lines/L16/NOTES.md:312`, `FINDINGS.md:419`).

**[fixed in README, orchestrator 19:51Z] E8 (M). λ width count.** `README.md:317` "(19 widths)"; the pooled λ fit uses 12 widths, W >= 600
(`lines/L3c/NOTES.md:119-120`); 19 is the number of identities W = 150..7200. Paper: 12 widths.

**[fixed in README, orchestrator 19:51Z] E9 (M). τ from squares uses 43 of the 57 squares** (W >= 1000; `lines/L5/NOTES.md:12-13, 277-281`), and is
τ = 1/(2 x0) through the derived relation x0 = 1/(2τ), conditional on the linear law (`lines/L5/NOTES.md:288`).
So it is an independent measurement of τ only given the pillar-regime derivation. Paper says so.

**[fixed in README, orchestrator 19:51Z] E10 (C). The 41/60 "plateau".** `README.md:174, 356-357` call it a plateau and an open problem; `FINDINGS.md:2942`
says it is the ordinary O(1) offset at multiples of 60, and W = 500 gives 0.684 (`lines/L1/table.md:6`).
Paper follows FINDINGS.

**E11 (C). Pinch at W = 4800.** `FINDINGS.md:4102` "band from 6546"; `lines/L5/NOTES.md:25-26` "only known to be
>= 6546"; L16 certifies c = 3271, so H_switch = 6545 (`FINDINGS.md:2863`). Only even H were run at 4800. Paper
uses 6545 (Lean theorem plus certified c).

**[README now says 'over 800'; L8 regenerating STATUS.md] E12 (M). Lean theorem count.** `README.md:36`, `lines/L8/STATUS.md:5`: 808. The current
`lines/L8/AxiomCheck.lean` has 814 `#print axioms` lines (P1 helper count; STATUS predates the regeneration at
f20c5e2). `lines/L8/STATUS.md:273` ("relation-level statements" not done) is stale against `README.md:95`.
Not checked by running Lean here. Paper says "about 810 theorems (808 per STATUS.md)".

**E13 (M). "No hypotheses" in the Lean switch theorem: the definition of "band row".**
- `band_of_twos_iff` (`lines/L8/SandpileL8/Burning.lean:205-210`) characterises rows with U* = B **and** e = 2.
  An all-2 row inside a cap can occur at tiny W (W = 2, 4; `lines/L9/NOTES.md:164-165`). That no such stray rows
  occur at larger W is measured (W <= 60 exhaustively, 8 larger widths), not proved.
- Lean formalises the identity via the burning test and FSC-freeness; the textbook equivalence with group
  recurrence is not in Lean (`lines/L8/STATUS.md:120`).
- Paper uses: states the theorem with the U* = B clause, and notes both points.

**E14 (C). Stale statements in L9 NOTES.** `lines/L9/NOTES.md:28` says Lean takes U >= B as a hypothesis; it is now
proved (`lines/L8/STATUS.md:57,60`).

## F. The Annals repairs (checked against L13, L20-L27, referee reports)

**[fixed in README, orchestrator 19:51Z] F1 (S). Certified range of the open statements: "300 to 1500" overstates it; the floor is 150.**
- `README.md:18-19` and `:131`: "three open combinatorial statements ... each checked by computer up to curvature
  300 to 1500".
- `lines/L26/DF.md:23`: (CJ) "[cert] c <= 150 (300 running); [open]"; only `lines/L26/cmp_cj_150.log` and
  `cmp_cc_150.log` exist. (SS) and (LE) are also [cert] c <= 150 (`lines/L26/DF.md:29`, `:139`).
- (U'): [cert] c <= 1500 (`lines/L25/CHAINS.md:22`). (EF): [cert c <= 300] at junctions, [cert c <= 150, depth <= 2]
  for deeper pieces (`lines/L21/JC.md:402, 491-495, 604`).
- Paper uses: "certified to curvature 150 to 1500, depending on the statement", with a per-statement table.

**[fixed in README, orchestrator 19:51Z] F2 (S). Maximality (A2) is not independent of the Lemma 10.3 repair.**
- `README.md:130`: maximality "proved for Ford circles, diamond circles and all others (given cited lemmas)".
- The cited lemmas for "all others" include the **lower bound of Lemma 10.3** (`lines/L9/PROOF.md:59`,
  `docs/referee_11.md:147-163`), whose published proof is the one reported broken; `lines/L9/PROOF.md:94-95`:
  "The weak point: the published proof of item 5 is reported invalid".
- Paper uses: (A2) for general circles is [proved here, given cited X], where X includes the lower half of Lemma
  10.3, which is itself [open beyond the certified range] pending the repair. So the lower bound for the switch ratio
  rests on the same open statements as the upper bound.

**[fixed in README, orchestrator 19:51Z] F3 (S). "Each was confirmed by a separate AI referee session" (`README.md:123`) is not true of every entry.**
- Confirmed by a referee: Prop. 4.3 Claim (R4, R5), Lemma 10.2 and the proof of 10.3 (R10 "CONFIRMED",
  `docs/referee_10.md:24-29`), Lemma 8.1 at unit circles (R14, found independently, `docs/referee_14.md:36-46`),
  Lemma 9.6 handling (R14 sec. 10).
- Not referee-confirmed, as far as P1 found: the Lemma 6.1 counterexample (orchestrator rerun only, `FINDINGS.md:18`);
  the T6 scope hole; the (M) "Moreover" clause of Lemma 9.8; the c_i = 1 sentence in 10.2's proof.
- Paper uses: per-item confirmation status in Appendix A.

**[fixed in README, orchestrator 19:51Z] F4 (M). Lemma 9.6: README says "published proof covers general circles only"; the statement is false at Ford tiles.**
- `README.md:133` vs `lines/L23/REPORT.md:1047-1051`, `lines/L25/CHAINS.md:111-117` (3,592 R and 3,800 S failures to
  1500; counterexample C0 = (4, 1+4i)).
- The repair proves 9.6 only "as otileR uses it" (`lines/L23/REPORT.md:1270`); R14's PASS is modulo two cited inputs,
  one of them L23 9.7 "not refereed by me" (`docs/referee_14.md:379-389`).
- `lines/L25/CHAINS.md:156` claims "no conflict with L23's '9.6 proved'" while `lines/L23/REPORT.md:1063` says it was
  "overstated".
- Paper uses: false as stated at Ford tiles; the form used is proved, given T6 pair-list completeness [cited, cert]
  and L23 9.7 [proved, unrefereed].

**F5 (M). Number of open statements differs across files.**
- Three: (U'), (CJ), (EF) (`README.md:93`, `FINDINGS.md:205-208`).
- Four, incl. (N0) (`FINDINGS.md:618, 651-661`); (N0) later proved (`lines/L27/CH.md:206-208`).
- "Exactly three: K2, (LB), (M)" (R12, `lines/L9/PROOF.md:85`), an earlier decomposition.
- `lines/L24/LAP.md:16-37` (summary at top) "one analytic statement, F ... [cert] only", against R13's later "no
  analytic statement is open" (`docs/referee_13.md:486`), whose own lines 34-36 still mention an open unit-level base.
- `lines/L24/REPAIR_SUMMARY.md:21, 70-73`: stale (SG-CH "not yet refereed", but R13 PASS WITH FIXES at
  `docs/referee_13.md:370`).
- Paper uses: the newest list (U'), (CJ), (EF), plus the cert-only hypotheses of F6.

**F6 (S). Further load-bearing hypotheses are certificate-only and are not counted among "the three".**
- (SS) every Ford corner configuration is same-sign: [cert 58,464/58,464], c <= 150; load-bearing for CJ-Lap and
  DF-N; R14 asks for it to be stated or proved (`docs/referee_14.md:496`, `FINDINGS.md:69`).
- (LE): `lines/L26/DF.md:139` "[cert c <= 150; open]"; `FINDINGS.md:70` "upgraded to [proved for c > 4]"; R14 makes
  that conditional on the same-sign end (`docs/referee_14.md:497`).
- (W2) [cert 2304/2304, 104/104], (DS) [cert 40/40] (`lines/L21/JC.md:740-746`).
- (N1) <=> (CC') [cert c <= 300] (`lines/L26/DF.md:26,179`).
- T6 pair-list completeness [cited; cert] (`lines/L23/REPORT.md:1268-1271`); Lemma 6.1 EDGE on real tiles [cert]
  (`lines/L23/REPORT.md:427-431`); Diamond DIAG steps [cert per circle to 1500] (`lines/L25/CHAINS.md:149-150`),
  possibly superseded by `lines/L23/REPORT.md` 10.12 (no file reconciles them).
- Paper uses: lists all of these in the status table as [computer-certified] with range.

**[fixed in README, checked at f8f613d] F7 (M). "(DF) is now equivalent to an exact junction count" (`README.md:93`).** `lines/L26/DF.md:177`: (DF) <= (CC')
<=> (N1), an implication. Paper uses the implication.

**F8 (C). Stale verdicts inside `lines/L23/REPORT.md`.** Row 7 (`:67`, `:417`, `:1359`) says Lemma 6.1 "correct with a
fixable gap", against `:1472` "FALSE as literally stated"; row 13 (`:73`, `:439`) "no error found" for 8.1/9.6,
against `:711-735, :926, :1035-1063`; row 3 / `:1529` on the web remark, against `:164`. `FINDINGS.md:1856` vs `:1565`
likewise. Paper cites the later sections.

**[fixed in README, orchestrator 19:51Z] F9 (C). Count of Annals errors.** `README.md:374` "errors in three more of its proofs"; the table has five more rows
(`README.md:131-135`) and `FINDINGS.md:936-942` lists six. (M) and Claim 7.6 (ill-posed triple part, 816 triples,
smallest c = 96) are absent from the README table. Paper lists all, separating statement errors from proof gaps.

**F10 (M). Maximality certification range.** `README.md:130` "certified to curvature 600 by two independent
programs" (matches `lines/L9/PROOF.md:93-94`); `lines/L23/REPORT.md:1514-1518` claims c <= 1500, and
`lines/L20/general_repair.md:362-363` says 1500 "given the Lemma 10.3 pattern". Paper: 600 unconditionally (two
programs), 1500 given the 10.3 pattern.

## G. Novelty statements

**G1 (M). De Rham and LPS Problem 2.** `FINDINGS.md:3139`: "de Rham 1947 already contains the Apollonian closed form.
LPS Problem 2 is essentially answered in the literature; the project's contribution there is only the
identification." `README.md:296-301` is softer ("Whether that counts as the closed form ... is their call"). Paper
uses both: credits de Rham explicitly and leaves the judgement to LPS.

**G2 (C). "No earlier statement of the switch ratio".** Based on a search of the 54 arXiv papers citing LPS
(`README.md:338-339`) and `docs/literature_apollonian.md` Q3. Marguin's thesis and the DM version of Le Borgne-Rossin
were not read (D1), so the claim is "not found in what we read". Paper says so.

## H. Status changes after milestone (a) (orchestrator message, 2026-12-13 ~19:53Z; FINDINGS 19:51Z)

**[RESOLVED: reruns all match, newest FINDINGS entry] H1 (M). New proofs not yet refereed.** (SS), (LE), (DS) are [proved] symbolically by L24 (sympy + z3, c = 4 by
finite certificate), with the orchestrator's clean reruns identical; R14 is refereeing. (U') is [proved given (PA_1)]
by L27 (b3b4bc8); (PA_1) is [cert 360/360 to c = 300]. (N1) is [cert to 1500]. (EF)'s generic-exclusion half
reduces to (F1-base) [cert 496/496]. The (SO) equivalence is false (L26), so (EF) is needed only in the direction with
X generic. FINDINGS 19:51Z also says "Clean-copy reruns of the new proof scripts are running", so the "identical
reruns" claim and that line may refer to different scripts. P1 did not read the new L24/L27 proofs.
- Paper uses: [proved here], marked "not yet refereed", and keeps the earlier certificate ranges alongside.

**[fixed in README, checked at f8f613d: now 'a few combinatorial statements'] H2 (C). README count of open statements.** After H1 the README's "three open combinatorial statements" should become
two open ((CJ), (EF)) plus (U') given (PA_1). Check on the next README pass.

**[RESOLVED by L21 via orchestrator 20:03Z, see H8; earlier note: PARTLY RESOLVED: orchestrator 19:58Z lists (EF) generic direction as open on the 10.3 path, so it is load-bearing; (DF) needs both (DF-a) and (N1)] H3 (S). What (DF) needs: L25 and L26 disagree.**
- `lines/L26/DF.md:15-34` (status block, 8112b35): "(DF) [proved given (CC')] (R0); hence [proved given (N1)]" and
  "the one open input on this route is **(N1)**".
- L25 ledger (6ecf45f), as summarised in `FINDINGS.md` 19:54Z: "(DF) = (DF-a) + (DF-b)"; (DF-a), the Ford
  corner-only patterns DIAG uses satisfy their L/S identity, is "a finite sympy check, **not done yet**. DF-N does
  not cover it."
- The orchestrator's message (19:55Z) follows L25: (DF-a) is being done by L26.
- Also: DF-N is "[proved given CJ-Lap and the inputs of K2 / (M) other than (DF), and JC (for dev(A) = N_{A->P},
  LAP 8.8)]" (`lines/L26/DF.md`, DF-N row). So JC is an input of DF-N; whether (EF), which belongs to the JC
  analysis (`lines/L21/JC.md`), is still load-bearing on this route is not stated anywhere P1 found.
- Paper uses: (DF) open, needing both (DF-a) and (DF-b) (the weaker reading); (EF) listed as "possibly needed".

**[fixed in README, orchestrator 20:01Z] H4 (M). README's list of open statements is shorter than the status table's.** `README.md:143` lists "(EF) via
(F1-base), (N1), (PA_1)". It omits (DF-a) (H3), (W2) and the Diamond DIAG steps (certificate-only, F6), and the
referee audits pending on (U'), (SS), (LE), (DS). And with L25's Lemma U, (PA_1) may stop being load-bearing (if R14
passes Lemma U). Paper: status table rows 27-31.

**H5 (C). D1 resolution: what changed.** The journal version [LBR02] confirms the brief's attributions (Thm 7 p. 783
for p >= q sqrt2, caps q/2 < k < q/sqrt2; 0.68q p. 788; parabola and "no known explanation" p. 789; Marguin [8, p. 48]
for p/q >= 1.369 at p. 776, paraphrased as p >= 1.36q in sec. 4). The HAL deposit is a different, weaker text. Small
internal inconsistency in [LBR02] itself: it says it proves Marguin's 1.369 conjecture, but Theorem 7 is for
p/q >= sqrt2 (`docs/library/LBR_DM2002.md`). Paper states Theorem 7 as proved and 1.369 as Marguin's conjecture.

**H6 (M). R14 sec. 14 (orchestrator 19:58Z):** (U') given (PA_1) PASS WITH FIX (unit diagonal stated invariantly,
delta = +-v(U, C_i)); L23 10.8's base case false as stated, M10 starts one level down; the 1 - i slope step in L23
10.11 is [cert] only; Diamond DIAG steps proved via L23 10.12 (L25 eed45f9); R15 refereeing (SS), (LE), (DS),
Fact 1' and L25's ledger. P1 did not read R14 sec. 14 itself; taken from the orchestrator's message.

**H7 (M). (DF-a) proved; H3 reading kept.** L26 `lines/L26/DFA.md` (ea84765/94f93e9): (DF-a) [proved, modulo the
cited completeness of the corner-pattern list (Ford case of T6 / L23 10.13 COMP)]; vacuous at c > 4, finite at c = 4.
So (DF) reduces to (DF-b) <=> (N1) plus a finite check. Not yet refereed. Whether (EF) and (W2) are load-bearing for
DF-N through JC is still asked of L21/L26; until answered the paper keeps (N1), (EF), (W2) as open inputs (weaker
reading).

**H8 (S). JC is the load-bearing statement; (EF) and (W2) are a route to it (L21, via orchestrator 20:03Z).**
- JC is load-bearing for Lemma 10.3 directly (LAP 8.8, (LB) at junctions and centres) and for (DF) through DF-N
  step 4. (EF), (F1-base) and (W2) are L21's proof route for JC and inputs nowhere else.
- Honest open list: JC (on L21's route: (EF) including its step-4 partners, plus (W2)); (N1); (PA_1) only if Lemma U
  fails; cited T6.
- Pending, not in the paper: whether L21's induction (P) gives both (N1) (via L24's (NG)) and the Diamond exclusion
  without (W2). If confirmed, the open content becomes (P) plus the partner step.
- Note for the README: earlier summaries listed JC's route items as if they were independent open statements; the
  paper now names JC itself. P1 has not read L21's message directly.

## I. Status sync to README 8ba3aea (orchestrator 21:25Z)

**I1 (M). Open list replaced.** The 10.3 re-proof's open items are now four certified statements: (R1) first level
(1832/1832, c <= 600; L24), (R2) with (EF-4) (3264 + 1776, c <= 600; L23), Diamond entry step (288/288, c <= 600; DDU,
DFU proved, DUg given a certified witness table 384/384 to 1500, DDg and Dgg open; L27), base cases (Ford reduced to
one direction statement; L21). (N1), generic (EF), (W2), (PA_1) are proved or follow (README 8ba3aea). P1 has not read
the underlying (R1)/(R2) files; status taken from README and the orchestrator. H8's pending (P) question is
superseded.

**I2 (M). Lemma 7.3 re-proof.** Written; stands modulo base cases at Ford and Diamond tiles; Claim 7.9 circularity
fixed via a local statement, refereed PASS; base tables refereed PASS WITH FIX; Annals 9.7, rotated/shifted layout and
mirror-image Ford frames still with a referee (README 8ba3aea). The Annals-issue wording in Appendix A (what fails,
counterexamples) is left unchanged pending the user's decision; only repair-status lines were updated. The T6 vertex
sense (fails at four corner points at Ford circles with q2 >= 2) is deliberately left out pending the orchestrator's
final audit.

**[RESOLVED: README f050b24] I3 (C). Ford base case range.** README "What is still open" says the 7.3 base cases are "certified to curvature
1500", while "How solid" says the 10.3 base cases are certified "the Ford case to curvature 600". These are different
base cases (7.3 tile tables vs 10.3 induction base); the paper keeps them in separate rows (31, 32). Worth one
clarifying phrase in the README.

**I4 (C). (R2) partial-proof count changed within minutes.** 2576 of 6560 (L23 REPORT 11.18, orchestrator 21:27Z) was
superseded by 2228 of 6560 (L23 M48, 48080e5): 348 overlap rows are not covered by Proposition A. Paper uses 2228,
"not yet refereed"; orchestrator's rerun of the logs is in progress.

**I5 (C). T6 and mirror frames (orchestrator 21:32Z).** Mirror-image Ford frames: refereed PASS (referee 17 sec. 12,
5441699; L23 M45). T6: R16's audit found no use of the point (vertex) reading at Ford circles with q2 >= 2; in the edge
sense T6 is proved within the Ford base table. Paper: row 25 and row 32 updated. [Superseded 2026-12-14: Appendix A rewritten to the README wording at the user's decision; the old A.6 line is gone, and T6 now appears as the README's smaller item.]

**I6 (M). (R2) count corrected again (orchestrator 21:45Z; L23 M51, 2361ec0).** The 348 "overlap-adjacent" rows of I4
were a classifier bug and are retracted, so 2228 is wrong. At c <= 600: 2576 rows (T5 and odd-s T4) proved given IH,
6.1-EDGE and (F2), using one [cert] hypothesis (0 of 656 rows) whose general argument is owed; 3400 even-s T4 rows
canonical [cert], weak form proved for 3092 via K'; (EF-4) open. Paper row 29 updated. This row has changed three
times in 20 minutes (2576, 2228, 2576 with a new caveat); it should be treated as volatile until refereed.

**I7 (M). (R2) again (orchestrator 21:47Z; L23 M53, 49cbf39).** The owed hypothesis of I6 is proved as Lemma B
(REPORT 11.18), not yet refereed (R15). 2576 rows: proved given IH + 6.1-EDGE + (F2) + RING + input (a). 3400 even-s T4
rows: canonical [cert], weak form proved for 3092; weak-to-canonical bridge failed (L21 JC 2.45). (EF-4) open. Row 29
marked volatile in the paper itself.

**I8 (M). (R2) refereed (orchestrator 21:50Z; R15 round 2, 8870f90).** PASS for (F2), Proposition A, Lemma B; fix L23-A
pending (Prop. A in local form, 348 rows use it locally). Scope: [proved] at no-unit-parent, Annals orientation;
[proved mod P4, cert 600] at one-unit-parent and mirror orientation (REPORT 11.11). (F2) now independently checked.
Row 29 kept volatile until L23-A is applied.

**I9 (M). Sync to README d1cf4d6 (orchestrator 22:44Z).** Diamond entry step proved for all five families and refereed
(R15, R20, R21; two independent proofs of DT2(b), 36/36). (EF-4) written as a proof except its first clause [cert];
tile part refereed (R21 PASS WITH FIX), LAT/SLOPE and (S-inst)/(S-trace) await R20/R22. Lemma 7.3 re-proof including
its Ford and Diamond base cases written and refereed (9.7 proof refereed; rotated/shifted orientations proved as
symbolic identities, signed form by a second referee), small write-up fixes being applied. Three certified statements
remain: (R1) first level; (R2) third-type successor statement plus (EF-4) first clause; Ford base case with c4 > 0.
P1 did not read the W2.md, SINST.md or the R20/R21 reports; status follows the README and the orchestrator.

## I10. Paper vs L23's proof map (`lines/L23/PROOFMAP.md`, merged at fc3d413)

Read-only comparison requested by the orchestrator (2026-12-13 ~23:00Z). No status claim in the paper has been
changed for this item; the paper will follow the README when it changes. "Paper > map" means the paper claims more
than the map supports (to fix first); "paper < map" means the paper is weaker than the map (harmless, update later).
Paper row numbers refer to the status table in sec. 2.4 at commit 3f2e077.

**Paper > map (the paper overstates or omits a dependency)**

1. **FD-ID [N8] is missing from the paper.** Map: the FD base of 10.3 (Lap g = P at Ford/Diamond circles) needs that
   the sec. 9-10 odometer equals the sec. 4 odometer up to affine terms; status "cited (implicit) + ⚠CERT" (per
   circle, L23 / R12); consumers N0 and N17; open question 8, "no owner named". Paper: row 26 says the 10.3 re-proof is
   proved "given rows 28, 29, 31, the Lemma 7.3 re-proof and cited Annals statements", which hides a certified-only,
   implicitly-cited input on the main line. Neither Theorem 3's hypotheses nor Appendix A mention it. Suggest a status
   row "FD-ID: [cited, implicit in LPS-Ann] + [computer-certified per circle]" and a line in Theorem 3's dependency
   list. Also: the map's N8 cites Annals Lemmas 4.1, 4.2, 4.5, 4.6 as inputs of 10.3; the paper lists 4.1 and 4.2 only
   as inputs of (A2) (row 21).
2. **LAP sec. 10 / Lemma 10.4 and (N1) [N14] have no referee report.** Map: (N1) is "P|N21, N22" via LAP 10.1 and
   LAP 10.4 Thm 10.3; "no referee report covers LAP sec. 10" (open question 6); PCHAIN [N21] also consumes "L24 10.4".
   Paper: row 27 lists (N1) among statements that are "[proved here] or follow from rows 28-31", and does not list
   it among those still under referee audit.
3. **(JC) [N20] as a whole has no referee report.** Map: "— as a whole" (open question 5); it rests on PCHAIN [N21]
   (R24 pending) and JC 2.50-2.51 (R21 pending). Paper: JC is no longer named; row 27 says the generic half of (EF) and
   (W2) are proved or follow, without saying that the route through which they are no longer needed is unrefereed.
4. **CEN at the $c_4=0$ centre [N22] is not refereed as such.** Map: open question 7 (R19 checked only L21's copies of
   FE). Paper: row 31 says "centre [proved here]" with no referee caveat.
5. **The L32 proof of DT2(b) is not refereed.** Map: L32 NOTES (DT2(b) for all generic circles, and the mirror-Q case
   it covers) is "awaiting referee" (open question 4; scope edge N21 <- DT2(b) at mirror Q). Paper: row 30 says the
   face-transition table "has two independently written proofs that agree case by case (L27, L32)" right after
   "refereed (R15, R20, R21)", which reads as if both proofs were refereed.
6. **[RESOLVED: `docs/referee_20.md` sec. 6 (e12f16a): "yes, in the EDGE sense, for Ford circles with q2 >= 2 (T6's scope), no clause rests on [cert]", rerun IDENTICAL; remaining cited inputs are the adjacency set E of Fig. f.righttile, Def. 7.1 / Lemma 5.1 and the successor rule. The map's open question 10 is stale. Paper rows 25, 32 are correct as written.] T6 edge-sense lift at Ford awaits a one-line confirmation.** Map N34: "EDGE: P (lifted per orchestrator M60, R19
   to confirm)"; open question 10. Paper: rows 25 and 32 state it as proved without the pending confirmation.
7. **SG's one-owner clause at Diamond corners [N17] is unreconciled.** Map: R13 sec. 9.6 lists it as ⚠CERT k <= 150,
   LAP 8.5 / REPAIR_SUMMARY claim it proved (z3 key-list completeness); open question 9 (L24). Paper: row 26 says "no
   analytic step open (R13)" and does not mention this clause. (Consumer: N15 at Diamond levels, not N4.)
8. **ROOT4 base [N33] is checked only by the referee who wrote it.** Map: the $c_0=4$ roots (two units and a line) are a
   finite base of the 7.3 induction; "P (finite, two quadruples)", referee column "R20 (it is R20's own check)". Paper:
   row 32 does not mention ROOT4; the scope edge N30 IH <- N31 (Ford base proved for c > 4 only; c2 = 4 in 72/420
   cases at 600) is covered only by it.
9. **PCHAIN fixes pending (relevant once the paper cites PCHAIN).** Map sec. 3.2 and open question 2: ROOT4 terminals
   (480 of 8,832 at 1500) need L23 11.21 (d); Diamond-centred terminals where U is the $c=4$ Ford parent of the $c=12$
   Diamond (1,712 of 3,472 at 1500) need L23 11.21 (b); PCHAIN's parity Remark is wrong at $c=4$ (opposite-sign, not
   one-owner). Paper: PCHAIN is not cited (per orchestrator), so no change yet; when it is, these must be stated.
10. **Lemma 10.5 for general circles is mapped from summaries only.** Map N40 and open question 12: the map relies on
    README / docs/lines.md, not on L20/L21's P1-P3 files. Paper rows 23-24 rest on the same refereed P1-P3 files
    (R8, R9, R11) and say the same thing; flagged only because neither document has re-read those files since the
    10.3 re-proof changed shape.

**Paper < map (the paper is weaker; update when the README changes)**

11. **(M) [N10], (SS), (LE), (DF-a) are now refereed.** Map: (M) R15 PASS WITH FIXES (sec. 5); (SS), (LE) R15 PASS WITH
    FIXES; (DF-a) R15 sec. 9. Paper row 27 still lists them as "still under referee audit".
12. **Canonical (R2) on T5 / odd-s T4 [N26] at every generic Q.** Map: "P at every generic Q (Annals, mirror, one unit
    parent)", R15 PASS, R20 PASS WITH FIX applied. Paper row 29 matches in substance; the earlier I8 scope caveat
    ("given P4, cert 600" at one-unit-parent and mirror) is superseded per the map.
13. **(EF-4) clause 1 [N23].** Map: "P|N21" (from PCHAIN (F') plus L23 11.25). Paper row 29: clause 1 "[computer-certified]
    only". The paper is weaker, correctly so while PCHAIN is unrefereed.
14. **(R1) / (R1-base) and the even-s T4 rows (third junction type).** Map sec. 3.3, route A: if PCHAIN holds, junction
    chains never use even-s T4 rows (0/12,304 even-s steps, cert <= 1500), so neither (R1-base) nor canonical (R2) on
    even-s rows is on the critical path (open question 13). Paper rows 28, 29 keep both as open and load-bearing. Correct
    until R24/R21 report. Route B (even-s) needs third-member actuality, which the map says is open (L32 NL).
15. **1500-range certificates are corroboration, not inputs.** Map 3.1: pchain_check, annals_ef4_trace, annals_ef4_slope2,
    sinst_check corroborate proved nodes. The paper cites none of them, so no change; noted so that later edits do not
    present them as inputs.

**Agreements worth recording.** K2 [N12] P given cited + (DF-b), R15 PASS WITH NITS (paper row 27 consistent); Lemma 9.6
false at Ford tiles, replaced there by (DF) (paper A.6 and row 25 consistent); the Lemma 7.3 package N27-N32 matches
paper row 32 apart from items 6 and 8; Diamond base N32 "P given 9.7", 9.7 refereed by R18 (paper row 32 consistent).

**Scope edges in the map that the paper does not mention and should, when it next describes the 7.3/10.3 re-proof:**
mirror offsets ("G_m = phi(G)" false for 8 of 12 faces; covered by (phi, M), R20); N24 at Ford A' (engine identities
for a proper quadruple, used with C3 the line; covered by L23 9.6, R18); N23 <- SINST at the c4 = 0 centre (not needed
there). None of these changes a status label; each is a place a referee had to supply a covering argument.

## J. Appendix A aligned with the README (user decision, orchestrator 2026-12-14 01:36Z)

**J1 (M). Wording change only.** Appendix A retitled "Proof steps in the cited Annals paper that we could not follow as
written", with the README's lead paragraph, two substantive items (Prop. 4.3 Claim with Lemma 10.5; Lemma 10.2 second
clause with Lemma 10.3) and the README's list of smaller items. Elsewhere "false / do not work as written / repair"
for the Annals paper replaced by "as written, fails for ..." / "could not follow" / "replacement proof". Earlier
ISSUES entries (D-F sections) keep their original wording as a historical log.

**J2 (C). Dropped from Appendix A** (not in the README's list): the "Lap = 1 on the web" clause (M) of Lemma 9.8, the
unit-parent sentence in the proof of 10.2, Claim 7.6's ill-posed triple part, the old A.9 misprints in [LPS-GAFA], and
the per-item referee confirmation notes. They remain recorded in `lines/L23/REPORT.md`, `lines/L25/CHAINS.md` and
ISSUES F3, F8, F9.

**[RESOLVED by the user's decision: README bb333a5 now says the further 10.3 issues were rechecked by hand on curvature 28, 33, 52 by a separate AI referee session (referee 10), not by a human; paper A.2 matches] J3 (M). README says further case-level issues in the proof of 10.3 "have not been independently rechecked";
referee 10 marked them CONFIRMED.** `docs/referee_10.md:24-29` lists (B)(a), (B)(b), (B)(c) and the c_4 sub-case as
"CONFIRMED". R10 reran L23's scripts (object: L23's `annals_odo.py`, `annals_web.py`), so "not independently
rechecked" presumably means "not by independent code". Paper follows the README (weaker).

**[RESOLVED: README fd7de31 Lemma 6.1 bullet now says the edge-version proof is written and refereed] J4 (M). README is internally inconsistent on Lemma 6.1's edge version.** Smaller-items list: "a proof is in
progress"; "How solid this is": the 7.3 re-proof, with Lemma 6.1 in the edge form, is written and refereed. The paper's
Appendix A.3 omits the proof-status clause and points to status table rows 32-33, which follow "How solid". Suggest
updating the README's Lemma 6.1 bullet.

**[RESOLVED: README fd7de31 Lemma 9.6 bullet now says 9.7's proof was passed by a referee] J5 (C). README's Lemma 9.6 bullet says Lemma 9.7 is "not yet refereed"**, while "How solid this is" says a referee
has passed our proof of 9.7 (referee_19, R18). The paper's A.3 bullet says "given Lemma 7.3 (re-proved here) and
Lemma 9.7" without a referee claim either way.

## K. Authors' reply and Trellis (orchestrator 2026-12-14 02:21Z, README a733849)

**K1 (C). Mirrored.** Sec. 1.4 and the Appendix A lead now report, in the README's wording, that the authors were
written to on 13 Dec 2026 and that Wesley Pegden replied (real issues with the base cases and one aspect of the
adjacency rule; a complete Lean formalization, Trellis, with a natural-language corrected proof). Plan sentence added
to Appendix A; hedged "should make ... unnecessary" sentences added to sec. 2.3 (status of (A1), (A2)), the "what
would make Theorem 3.2 unconditional" line, and sec. 6 item 1. No URL, no further quotation. "No human expert has
checked these items" kept for our own checks.

**[RESOLVED by restructure 2026-12-14: FD-ID is in status table row 26 and in the second-route list] K2 (M). README now counts four certified statements, the paper three.** README a733849 "How solid" and "What is still
open": "four statements ... certified by computer but not yet fully proved", and the list now begins with "the Ford
and Diamond identification steps" (FD-ID, cf. I10 item 1). The paper still says three (rows 28, 29, 31) and has no
FD-ID row. Not changed here, per the orchestrator's instruction to wait for the status update; this is the FD-ID row
and Theorem 3 line already planned under I10.

**K3 (C). Cleanup.** A stray fragment ("of rows 32-33, and then (A1), (A2) follow from rows 21-26.") left by an earlier
replacement after the "what would make Theorem 3.2 unconditional" line in sec. 2.4 was removed.

**K4 (M). Band packing definition omitted the line x = 0 (referee R29, `docs/referee_30.md` sec. 8 note 1).** Paper
sec. 2.2 defined the packing as generated by the unit circles at (+-1, 2n) "together with those lines" (x = +-2), which
leaves out x = 0 and so does not generate circles tangent to it, e.g. (4, 1+4i). Fixed: x = 0 is named as a generator,
with the equivalent half-strip-plus-mirror description used by the code. Other mentions (sec. 3.2, the circle labels in
Appendix A) already treat x = 0 as a line of the packing.

## L. Restructure around Trellis (orchestrator 2026-12-14 13:09Z, README fd7de31)

**L1 (S). What changed in the paper.** Theorem 3 is now stated "given the trust base", with the trust base (a)-(d) of the
README spelled out above it; (A1), (A2) are supplied by Trellis plus 42 bridge theorems (new status row 20a: Lean,
cited, weekly CI, statement matching by reading, audited by R29). Rows 21-34 are labelled as the second route, not
needed for Theorem 3; FD-ID added to row 26. LPS-GAFA rows (14, 15, 18) now say re-proved or replaced (L13), Federer
row 19 notes the elementary replacement. Abstract, sec. 1.3-1.4, sec. 4.4 table, sec. 5 (28800 result), sec. 6,
Appendix A lead and replacement-proof lines, and Appendix B (Lean scope and counts) updated.

**L2 (S). Possible README overstatement: "Machine-checked in Lean: ... the cited results of Levine, Pegden and
Smart's Annals paper" (`README.md` "How solid this is").** What is machine-checked is that Trellis's Lean theorems
compile with the standard axioms. That those Lean statements are the ones our proof uses is checked by reading
(README says so in the next bullet, and in TRELLIS_CHECK). Also, per `lines/L8/TRELLIS_CHECK.md:23-24`, "Only the five
root statements were human-approved before proof work; intermediate nodes (and definitions such as `TileOdometer`,
`BandPrototile`, `FordOdometer`) were checked here by reading." Suggest: "machine-checked in Lean (statements matched
to ours by reading)". The paper uses that form.

**L3 (M). Scope of the Trellis citation for our own odometers.** `lines/L8/TRELLIS_CHECK.md:1060-1061`: "For general c,
the identification of our recursive construction with a `TileOdometer` is the remaining statement-level match. It is
checked to 1500, not proved." For Theorem 3 this does not matter (P3 needs only that m(C) is on the boundary of
Gamma_3, which is Trellis Thm 1.1/1.2 for the circle itself, not our g_C). It does matter for any claim that the bridge
results (10.2 remark, 10.3 lower bound, 10.5) hold for our own g_C. The paper makes no such claim. Worth one clause in
the README if it ever says the bridge covers our tile odometers.

**L4 (M). LPS-GAFA "re-proved or replaced, refereed".** Checked only at the level of `docs/citations_hardening.md` and
`docs/referee_4.md` (Theorem F: "No A findings", one B fixed; it still uses LPS Lemma 4.3, re-verified by R4, and de
Rham's curve facts). `docs/citations_hardening.md` itself still describes Annals Lemma 10.2 as "false as stated" and
10.3's proof as "invalid" and "broken" (top of file), out of line with the user's wording decision (J). Not a paper
file; flagged for the owner.

**L5 (C). Counts.** README: about 1,230 hand-written Lean theorems and 3,785 instances; the README also says Trellis has
1,232 files. The near-equal numbers are a coincidence but invite confusion. The paper gives both with their meanings.
P1 did not recount.

**L6 (C). 28800 timing.** The paper marks 28800 as "clean: committed before the run", from README fd7de31 ("committed
before its run") and the earlier helper's check (prediction e924a7a at 16:46Z; `results/seed_w28800_c.log` started
18:12Z). The result itself (19625) is taken from the README; P1 did not open the result log.

## M. Prior art: rooikappie and errata-sandpile (orchestrator 2026-12-14 13:28Z; README 0895015)

**M1 (S). Novelty corrected.** The numerical cap ($x^* = 0.68142 \pm 0.0001$, equal to our caps on all 548 shared widths),
the corner ratio ($\lambda = 0.5200 \pm 0.0001$) and the square-side slope (0.416842) were measured first by the
rooikappie project (23-29 Nov 2026), which also has exact relations among them (consistent with ours; it states no
cubic and no switch ratio). Paper sec. 1.2 now cites [Rooi26] and [Errata26] and says that what we have not found
elsewhere is the cubic, the closed-form switch ratio, the proof and the continuum seed. Sec. 5.1: record wording
(more cells, shorter side than their 32768 squares; seeding from a half-size identity not new). Sec. 5.4: their
lambda and their square sides added as "their data", the latter out of sample for us
(`analysis/prior_art/rooikappie_check.txt`). P1 did not read the rooikappie repository itself; facts are from the
README and the orchestrator's check script.

**M2 (C). Reference-list rule.** The paper's reference list says it cites only works the project read. [Rooi26] and
[Errata26] were read by the librarian/orchestrator (`docs/library/IDENTITY_RECORDS.md`, the check script), not by P1.

**M3 (M). Evidence section caught up with README 0895015.** README now has verified identities to 33600 x 50400, eight
predictions (33600: 22896, committed 12 s before its run), and a seven-width interval [0.681392, 0.681404], width
1.2e-5 (`analysis/predictions/h_interval.py`). Paper abstract, sec. 1.3 item 5, 1.4, 5.1 and 5.3 updated. The paper
keeps the two-width interval (width 3.8e-5) as well, to show where the old "4e-5" came from.

## N. The cubic is Sportiello's (orchestrator 2026-12-14 14:24Z; README f74b101)

**N1 (S). Novelty corrected again.** Sportiello's 2015 ICERM abstract gives the square's central distance
$d = 0.58315637\ldots$ as the real root of $d(d+1/2)(d+1) = 1$; with $d = 1/\tau$ this is our $2\tau^3-\tau^2-3\tau-2=0$.
Kalinin posted a proof for the square on 10 Dec 2026 (not on arXiv, not refereed, square only). The paper's abstract,
sec. 1.2, sec. 1.3, sec. 2.3 (square regime), sec. 3.10, row 36, sec. 6 item 6 and the references now say so. What
remains ours, as far as we found: the cubic's role in rectangles (cap, switch ratio, seam), the proof route, the Lean
switch-height theorem, the solver and the data. The combination "Sportiello's value + rooikappie's x*(s)" already gives
the cap in closed form; noted once in sec. 1.2.

**N2 (M). Discriminant.** The abstract's field discriminant is quoted (via the librarian) as -413; the cubic's is -431
(also `FINDINGS` L28 entry: "Q(tau) has discriminant -431", PARI bnfcertify). Paper calls it "probably a typo".

**N3 (M). Second-hand sources.** P1 did not read the ICERM abstract or Kalinin's PDF; both were read by the librarian
(README: "we could not reach the ICERM site ourselves, and Kalinin quotes the same value"). The paper's reference list
marks them as read by the project's librarian.

**[RESOLVED, orchestrator 14:26Z: L19 Theorem K2 depends on Theorem R1, which needs the whole trust base incl. C1(a) (a1) and (a2), not maximality alone; with (A1)/(A2) cited through Trellis the right statement is "given the same trust base as the main result" (README Kaiser bullet). Paper sec. 2.3 and row 36 updated] N4 (M). "Conditional on maximality" for the square limit.** The paper now follows the README ("the limit exists, and
it equals 1 - 1/tau conditional on maximality"). With maximality now cited through Trellis (row 20a), this conditional
may be dischargeable; neither the README nor the paper says so yet. Flag for the next README refresh.

**N5 (C). Earlier novelty language.** The paper no longer says the closed form or cubic is new. The 0.681425 / switch
ratio closed form (13x^3 + 23x^2 - 21x - 47) is not claimed in [Spo15] or [Kal26] as far as the README reports.
