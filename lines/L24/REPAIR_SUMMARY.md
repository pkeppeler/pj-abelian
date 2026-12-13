# Repair of Annals Lemmas 10.2-10.3: consolidated statement (one page)

Details and proofs: `lines/L24/LAP.md` (section numbers below). Labels: [proved] = proof written out; [cert] = script,
range, log; [cited] = Annals statement checked against the LaTeX (arXiv 1309.3267 v4).

## Theorem
For every circle C of the band packing B, the Annals odometer g_C satisfies **Lap g_C = P_C on Z^2**, where P_C is the
predicted pattern (1 on the web; 3 - k - 1[cent] at points of int T_C on k >= 2 subtile boundaries; the subtile's
pattern at points interior to a subtile). Hence Lemma 10.3 as stated, Lap g_C <= 1 (R2, what (a1) needs), and
Lap g_C >= 3 - k - 1[cent] (R3, what (a2) needs).

## Proof structure
Induction on curvature. The scheme is LAP 8.8; it is well founded, since stage C uses SG only for smaller circles.

| step | statement | status | where |
|---|---|---|---|
| W | Lap g_C = 1 on the web | [proved] given (M) | LAP 2 |
| K2 | Lap g_C = 1 at k = 2 points (not the centre) | [proved] given chain existence K2 | LAP 2 |
| LB | Lap g_C >= 0 at the junctions (k = 3) and the c4 = 0 centre | [proved] given (JC), SG(C' < C), FD-SG | LAP 8.8 |
| no k >= 4 | generic tiles have no k >= 4 point | [proved] L21 Lemma 4T (L26 lists it as [cert]; to be reconciled) | K3.md 1.1 |
| CNT | Σ_period P_C = 1 | [proved] L21 Mass Lemma | R2_upper.md 4 |
| sum | Σ_period Lap g_C = 1 | [proved] from Lemma 10.1 | LAP 5 |
| close | Lap g >= P on the unknowns and both sums = 1, so Lap g = P | [proved] | LAP 6.1 |

## Inputs, by status

**Proved here or in refereed project lines:**
- Lemmas 0-2 (left-lattice adjacent pieces share one global extension; the identity; the chain lemma) [LAP 1].
- FD-SG: the split clause at Ford tiles (ε = 1 at same-sign seam ends, else 0) and Diamond tiles (ε = 0), for all
  q and k, from Lemmas 4.1/4.5 [LAP 8.5].
- N <= 1 (at most one same-sign Ford split on a tower at x) [LAP 8.7].
- The (LB) deduction from (JC) [LAP 8.8]. The counting closure [LAP 6.1; refereed R12].

**Open, combinatorial (no odometer values):**
- (M), chain form: at web points with N̄(x) ⊆ T0 ∪ T0', a chain of a smaller circle covers N̄(x). [cert, generic
  c <= 400; 1500 run: thickweb_1500.log]. Its published proof (Lemma 9.8 Moreover) is insufficient: false at seam ends
  without the added hypothesis (L23). Owner: L25.
- K2: chain existence at k = 2 points. [cert, generic c <= 600; 1500 rerun queued]. Owner: L25.
- (JC): at junctions and the c4 = 0 centre, a piece on A's tower is chained with a piece containing y. [cert
  c <= 300; 600 run in progress]. Owner: L21.

**Open, analytic:**
- (A1) SG on generic tiles, both clauses (one-owner, split). [cert c <= 1500: 362,552 configurations]. Equivalent to
  UL1 (L26 telescoping) and to L26's (a) corner sign + (b) split equality. The one-exit one-owner case is proved by
  L26 from W. Owners: L26, L21.
  L26 (COMPARE.md sec. 9.2, 11; f17d251) reduces SG(C) to a combinatorial input CH(C) via its Prop. SG-CH. If that is
  confirmed, every open input is combinatorial.

**Cited (Annals, not re-proved here):** Def. 7.1, Lemma 7.3 (T1-T6), Thm 7.4, Claims 7.6/7.7/7.9; Def. 9.3 with
the uniqueness sentence after Lemma 9.5; Lemmas 9.4, 9.5; Lemma 10.1; Lemmas 4.1, 4.2, 4.5, 4.6 with FD-ID (the
sec. 9-10 odometer of a Ford/Diamond circle equals the sec. 4 one up to affine terms; implicit in Annals, [cert] L23,
R12).

## What is false (do not use)
- Annals Lemma 10.2's R/S half; the published proof of 10.3 at k = 3, at same-sign k = 2 and at k = 2 on ∂T_1^±
  (L23, R10).
- Lemma 9.8's Moreover clause without the hypothesis N̄(x) ⊆ T0 ∪ T0' (L23).
- The pair lemma F for cousin pairs (LAP 8.1, pairsall).
- Any route that uses F, SE or |D| <= 1 at the junctions: these are equivalent to (LB) there (LAP 6.2 warning).
- The finite-automaton route for SE (LAP 8.3).

## One-line status
**Lemma 10.3 for every circle follows from one analytic statement, SG on generic tiles, and three chain-existence
statements ((M), K2, (JC)). All four are certified (to c = 300-1500) but not proved.**
