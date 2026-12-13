# Repair of Annals Lemmas 10.2-10.3: consolidated statement (one page)

Details and proofs: `lines/L24/LAP.md` (section numbers below). Labels: [proved] = proof written out; [cert] = script,
range, log; [cited] = Annals statement checked against the LaTeX (arXiv 1309.3267 v4).

## Theorem
For every circle C of the band packing B, the Annals odometer g_C satisfies **Lap g_C = P_C on Z^2**, where P_C is the
predicted pattern (1 on the web; 3 - k - 1[cent] at points of int T_C on k >= 2 subtile boundaries; the subtile's
pattern at points interior to a subtile). Hence Lemma 10.3 as stated, Lap g_C <= 1 (R2, what (a1) needs), and
Lap g_C >= 3 - k - 1[cent] (R3, what (a2) needs).

## Proof structure
Induction on curvature, carrying IND(C) = (I1) Lap g_C = P_C + (I2) SG(C). The scheme is LAP 8.8 and L26 COMPARE.md
sec. 11; it is well founded, since stage C uses SG only for smaller circles, and Lap g_C at U never.

| step | statement | status | where |
|---|---|---|---|
| W | Lap g_C = 1 on the web | [proved] given (M) | LAP 2 |
| K2 | Lap g_C = 1 at k = 2 points (not the centre) | [proved] given chain existence K2 | LAP 2 |
| LB | Lap g_C >= 0 at the junctions (k = 3) and the c4 = 0 centre | [proved] given (JC), SG(C' < C), FD-SG (R13 secs. 8.5, 9) | LAP 8.8 |
| SG | SG(C) on generic tiles (I2), both clauses | [proved] given CH(C), SG(C' < C): L26 Prop. SG-CH (R13 sec. 8.6 PASS WITH FIXES) | L26 COMPARE.md 9, 11 |
| no k >= 4 | generic tiles have no k >= 4 point | [proved] L21 Lemma 4T (refereed R12) | K3.md 1.1 |
| CNT | Σ_period P_C = 1 | [proved] L21 Mass Lemma | R2_upper.md 4 |
| sum | Σ_period Lap g_C = 1 | [proved] from Lemma 10.1 | LAP 5 |
| close | Lap g >= P on the unknowns and both sums = 1, so Lap g = P | [proved] | LAP 6.1 |

## Inputs, by status

**Proved here or in refereed project lines:**
- Lemmas 0-2 (left-lattice adjacent pieces share one global extension; the identity; the chain lemma) [LAP 1].
- FD-SG: the split clause at Ford tiles (ε = 1 at same-sign seam ends, else 0) and Diamond tiles (ε = 0), for all
  q and k, from Lemmas 4.1/4.5 [LAP 8.5]. Transferred to the sec. 9-10 construction by orbit + equivariance [cited;
  cert] + FD-ID [proved, L23 11.26; referee R27 in progress, items 1-2 PASS WITH FIX] and the invariance of ε, dev under those maps [proved] (R13-1, LAP 8.5).
- SG's one-owner clause at FD tiles: one exit (L26 SG1), Ford corners (R13 sec. 2.2), Diamond corners for all k >= 2
  (polynomial identity per key, LAP 8.5, a228b86; key-list completeness machine-proved with z3 for all k,
  diamondz3.py, 15719bc; unit-parent assignment proved once, LAP 8.5, used also by FD-SG's tips).
  - **Referee:** R14 secs. 11 / 11a / 11b, final PASS (6d47d00). R13 sec. 9.6's "[cert] k <= 150" predates the proof.
  - Like all of FD-SG, it is conditional on the transfer: FD-ID (PROOFMAP N8, now proved, L23 11.26; referee R27 in progress, items 1-2 PASS WITH FIX) and
    equivariance under ρ and the shifts.
- N <= 1 (at most one same-sign Ford split on a tower at x) [LAP 8.7].
- (LE): at a Ford corner configuration (with x a 9.6D-failure vertex), P and F's edge-adjacent sub-block E' are one
  line step apart, so G_P = G_E'. [proved for all c, c = 4 included: lesym.py is the proof of record (R15 LE-1/2);
  R14 secs. 10/12 and L23 10.13 are cross-checks]. (SS) (every Ford corner configuration is at a same-sign seam end): proved for c > 4 (sympy table + z3,
  sssym.py), c = 4 by exhaustion of the two c = 4 Ford circles [LAP 9.1; R15 PASS WITH FIXES, applied]. So CJ-Lap is proved.
- (DS): a Diamond tile's seam meets its boundary only at its tips (±k, k), which are triple points of its world;
  all k >= 2, z3 [LAP 9.2]. With L21's (W2) [cert] this excludes Diamond splits on A's tower.
- (N1) ⟺ (FS): the first split on A's tower is a Ford piece whose world neighbour at x is along its line
  [proved, LAP 10.1; Ford orientation step machine-proved, fordiface.py].
  - **Route to (N1) (R25, referee_26 sec. 6):** Theorem 10.1 step 1 + PCHAIN (G')/(D')/(F') at junctions + CEN at the
    c4 = 0 centre.
  - LAP Thm 10.3 ((P) + (B) ⟹ (FS)) is a correct implication, but superseded, because PCHAIN does not prove L21's (P).
  - Lemma 10.4 (Diamond continuation): proved given the cited Diamond piece model and the 8.5 transfer (R25 PASS WITH
    FIX, fixes applied). It gives the split only.
  - The former missing lemma (NG), no generic split on the tower, is now PCHAIN's (G') (L27 PCHAIN.md 1): [proved given
    PCHAIN's cited inputs], **R24 pending**.
  - The (B-F, c4 > 0) base clause: [proved] in Cases I and II-D, and [proved given PCHAIN steps 1-2] in Case II-g
    (LAP 14.7, 14.7a).
  - LAP sec. 10 itself has no referee report (PROOFMAP open question 6).
- (EF-4) tile part at post-Diamond Ford splits (LAP 14.9, 14.10): **[proved all k ≥ 2; R25 PASS]** (referee_26 sec. 10),
  given SHAPE, AFF, L23 11.22, DT1/DT2(b) and Lemma 10.4's F4(ii)/FD-ID.
  - [proved for 2 ≤ k ≤ 26] by exhaustive enumeration;
  - [proved for all k ≥ 2] given LAP 14.10 (z3 over k);
  - [cert] on all 1,760 chain cases to 1,500.

  Both two-square member classes are covered (a Q copy, or Q's big Diamond parent; R25 E4), 24 patterns. Together with L23 11.21 (a)-(d), this covers every terminal kind on junction chains.
- The (LB) deduction from (JC) [LAP 8.8]. The counting closure [LAP 6.1; refereed R12].

**Chain-existence inputs: status per L23 PROOFMAP (2f79ec4, nodes N10-N23).** None of these is open as a statement
any more. What remains is referee coverage and the listed conditional inputs.
- (M), chain form (N10): [proved given cited Lemmas S, T, U, C0, C1] (L25 CHAINS). R15 PASS WITH FIXES (6869b01).
  - The unit-parent directions (U') are covered by the 9.7 induction at unit circles under the invariant diagonal
    (N11, L23 10.15): R17 (referee_18) PASS WITH FIX, applied. (U') given (PA_1) was refereed in R14 sec. 14.
  - The published Lemma 9.8 Moreover clause stays insufficient without the added hypothesis (L23).
- K2 (N12): [proved given cited + (DF-b)] (L25 CHAINS 3), R15 PASS WITH NITS.
  - (DF) = (DF-a) [proved] + (DF-b) [proved given (CC')] (N13). CJ-Lap [proved] (N13a).
  - Lemma 9.6 enters in edge form: L23 9.3 generic, 10.12 Diamond, 10.13 Ford. It is replaced by (DF) at Ford pieces.
- CH(C) (N16): [proved given (LS), (END), (PA), (U')] (L27 CH.md). R15 item 4 PASS; CH sec. 2 audited in R13 sec. 9.
- (JC) (N20): [proved given (P), (B), (EF-4), Lemma 0, L steps] (L21 JC 2.2, 2.27, 2.34, 2.51).
  - (P) is PCHAIN (N21): R24 pending, with two citation gaps flagged in PROOFMAP sec. 3.
  - (EF-4) (N23): tile part proved (L23 11.21; post-Diamond splits: LAP 14.9/14.10, all k, R25 PASS); LAT proved;
    SLOPE proved given SINST.
  - (JC) as a consolidated statement has no referee report of its own (PROOFMAP open question 5).
- FD-ID (N8): [proved, L23 11.26; referee R27 in progress, items 1-2 PASS WITH FIX], up to a grid rotation, a harmonic quadratic
  and affine terms. Off the main line: (R1) / (R1-base) [cert to 600].

**No analytic input remains.** SG on generic tiles (formerly (A1)) is proved from CH and SG of smaller circles
(L26 Prop. SG-CH). Its direct certificate is sginherit 1500 (362,552 configurations).

**Cited (Annals, not re-proved here):** Def. 7.1, Lemma 7.3 (T1-T6), Thm 7.4, Claims 7.6/7.7/7.9; Def. 9.3 with
the uniqueness sentence after Lemma 9.5; Lemmas 9.4, 9.5; Lemma 10.1; Lemmas 4.1, 4.2, 4.5, 4.6 (FD-ID itself, that the
sec. 9-10 odometer of a Ford/Diamond circle equals the sec. 4 one up to a grid rotation, a harmonic quadratic and
affine terms, is now [proved], L23 11.26; referee R27 in progress, items 1-2 PASS WITH FIX); the sec. 5.3 orbit statement and the equivariance of the construction under those symmetries.

## What is false (do not use)
- Annals Lemma 10.2's R/S half; the published proof of 10.3 at k = 3, at same-sign k = 2 and at k = 2 on ∂T_1^±
  (L23, R10).
- Lemma 9.8's Moreover clause without the hypothesis N̄(x) ⊆ T0 ∪ T0' (L23).
- The pair lemma F for cousin pairs (LAP 8.1, pairsall).
- Any route that uses F, SE or |D| <= 1 at the junctions: these are equivalent to (LB) there (LAP 6.2 warning).
- The finite-automaton route for SE (LAP 8.3).
- Annals Lemma 9.6 [l.induct-adjacency]: FALSE for Ford tiles (L25; smallest C = (4, 1+4i)), and its trichotomy fails
  for Diamond tiles. At generic tiles it is [cert] per circle to c = 1500 and used by K2's DIAG; status pending L23,
  which is reconciling it with its "9.6 symbolic" row.

## One-line status
**Lemma 10.3 for every circle follows by induction (LAP 8.8, COMPARE 11).**
- Every chain-existence input ((M), K2, CH, (JC)) is now proved given cited statements.
- The main-line items that are not yet unconditional:
  - PCHAIN (R24 pending, two citation gaps);
  - referee coverage of (JC) as a whole, of LAP sec. 10, and of CEN at the c4 = 0 centre;
  - SINST for the (EF-4) slopes along traces.
- No analytic statement remains. Status lines refreshed against L23 PROOFMAP 2f79ec4 (2026-12-13).**
