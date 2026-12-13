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

(Entries from the Annals, evidence and literature extraction are added below as they are checked.)

## D. Literature and prior work

**D1 (S). The prior-work claims about Marguin (1997) and Le Borgne-Rossin (2002) are not supported by anything the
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
