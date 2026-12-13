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
| LB | Lap g_C >= 0 at the junctions (k = 3) and the c4 = 0 centre | [proved] given (JC), SG(C' < C), FD-SG | LAP 8.8 |
| SG | SG(C) on generic tiles (I2), both clauses | [proved] given CH(C), SG(C' < C): L26 Prop. SG-CH (not yet refereed; R13) | L26 COMPARE.md 9, 11 |
| no k >= 4 | generic tiles have no k >= 4 point | [proved] L21 Lemma 4T (refereed R12) | K3.md 1.1 |
| CNT | Σ_period P_C = 1 | [proved] L21 Mass Lemma | R2_upper.md 4 |
| sum | Σ_period Lap g_C = 1 | [proved] from Lemma 10.1 | LAP 5 |
| close | Lap g >= P on the unknowns and both sums = 1, so Lap g = P | [proved] | LAP 6.1 |

## Inputs, by status

**Proved here or in refereed project lines:**
- Lemmas 0-2 (left-lattice adjacent pieces share one global extension; the identity; the chain lemma) [LAP 1].
- FD-SG: the split clause at Ford tiles (ε = 1 at same-sign seam ends, else 0) and Diamond tiles (ε = 0), for all
  q and k, from Lemmas 4.1/4.5 [LAP 8.5]. Transferred to the sec. 9-10 construction by orbit + equivariance + FD-ID
  [cited; cert] and the invariance of ε, dev under those maps [proved] (R13-1, LAP 8.5).
- SG's one-owner clause at FD tiles: one exit (L26 SG1), Ford corners (R13 sec. 2.2), Diamond corners for all k >= 2
  (polynomial identity per key, LAP 8.5; completeness of the key list machine-proved with z3 for all k, diamondz3.py;
  unit-parent assignment proved once, LAP 8.5, used also by FD-SG's tips).
- N <= 1 (at most one same-sign Ford split on a tower at x) [LAP 8.7].
- (LE): at a Ford corner configuration (with x a 9.6D-failure vertex), P and F's edge-adjacent sub-block E' are one
  line step apart, so G_P = G_E'. [proved for all c, c = 4 included: lesym.py is the proof of record (R15 LE-1/2);
  R14 secs. 10/12 and L23 10.13 are cross-checks]. (SS) (every Ford corner configuration is at a same-sign seam end): proved for c > 4 (sympy table + z3,
  sssym.py), c = 4 by exhaustion of the two c = 4 Ford circles [LAP 9.1; R15 PASS WITH FIXES, applied]. So CJ-Lap is proved.
- (DS): a Diamond tile's seam meets its boundary only at its tips (±k, k), which are triple points of its world;
  all k >= 2, z3 [LAP 9.2]. With L21's (W2) [cert] this excludes Diamond splits on A's tower.
- (N1) ⟺ (FS): the first split on A's tower is a Ford piece whose world neighbour at x is along its line
  [proved, LAP 10.1; Ford orientation step machine-proved, fordiface.py]. Diamond excluded given (W2). Missing lemma
  (NG): no generic split on the tower, and line orientation at the Ford split [cert to c = 600, nfs.py; open, and not
  finite-state: x's distance to the interface end grows with c].
- The (LB) deduction from (JC) [LAP 8.8]. The counting closure [LAP 6.1; refereed R12].

**Open, combinatorial (no odometer values):**
- (M), chain form, at web points with N̄(x) ⊆ T0 ∪ T0'. L25 CHAINS.md (13db1b7): proved for c_i > 1 and at triple
  points. Open: (U'), the unit-parent directions. [cert: thickweb, generic c <= 400]. Its published proof (Lemma 9.8
  Moreover) is insufficient and false at seam ends without the added hypothesis (L23). Owner: L25.
- K2, chain existence at k = 2 points. L25: proved modulo cited statements plus the residual (DF), the S-steps at 4
  Ford corner configurations. [cert: k2proof 1500; thick c <= 600]. It uses Lemma 9.6 at generic tiles (DIAG),
  pending L23 (below). Owner: L25.
- (JC), at the junctions and the c4 = 0 centre, a piece on A's tower is chained with a piece containing y. [cert:
  junit_tc c <= 600, 3,360 junctions + 108 centres]. Owner: L21.
- CH(C), the chain statement of L26's Prop. SG-CH. [cert: cmp_sgm 300, all 15,072 configurations]. Owner: L27.

**No analytic input remains.** SG on generic tiles (formerly (A1)) is proved from CH and SG of smaller circles
(L26 Prop. SG-CH). Its direct certificate is sginherit 1500 (362,552 configurations).

**Cited (Annals, not re-proved here):** Def. 7.1, Lemma 7.3 (T1-T6), Thm 7.4, Claims 7.6/7.7/7.9; Def. 9.3 with
the uniqueness sentence after Lemma 9.5; Lemmas 9.4, 9.5; Lemma 10.1; Lemmas 4.1, 4.2, 4.5, 4.6 with FD-ID (the
sec. 9-10 odometer of a Ford/Diamond circle equals the sec. 4 one up to affine terms; implicit in Annals, [cert] L23,
R12); the sec. 5.3 orbit statement and the equivariance of the construction under those symmetries.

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
**Lemma 10.3 for every circle follows by induction from four chain-existence statements ((M), K2, (JC), CH). All
four are certified and partly proved; their open residuals are (M)'s unit-parent directions (U'), K2's Ford-corner
residual (DF), and all of (JC) and CH. No analytic statement remains. Pending referee R13.**
