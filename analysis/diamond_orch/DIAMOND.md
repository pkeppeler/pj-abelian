# Maximality (a2) for the Annals diamond circles, all k: a direct proof

Orchestrator note, 2026-12-13. Source: Levine-Pegden-Smart, Ann. of Math. 186 (2017), arXiv 1309.3267v4 ("Annals"),
sec. 4.3 (Lemma 4.5, Lemma 4.6, Prop. 4.7). Read from the PDF the user uploaded; short quotes only.

## Why this matters

- (a2) (maximality of the Annals odometers) is what the lower half of the Main Theorem needs, for every circle of the
  band packing.
- Its published proof goes through the inductive Claim of Annals Prop. 4.3, which is false as stated
  (`analysis/l13_orch/q3check.py`). Lemma 10.5 uses the Ford and diamond Claims as base cases.
- The Ford case is now repaired (`lines/L13/C1a_ford_repair.md`, under audit by referee 7).
- For the diamond circles, the Annals says Prop. 4.7 "follows from the above lemma and the first part of the argument of
  Proposition 4.3. We can avoid the recursive argument in this case because of the explicit computation of Δg_k on
  T_k^0 in Lemma 4.6." The argument is not written out. It is below.
- Diamond circles occur in our band packing (curvatures 2k(k+1) = 4, 12, 24, ...; L20 uses c = 12 as a test case).

## Setting (Annals Lemma 4.5, 4.6)

- T_k = {x : max(|x_1|, |x_2 - k|, |x_1| + |x_2 - k| - 1) <= k}.
- T_k^0 = {x : |x_1| + |x_2 - k| <= k - 1}, the interior.
- On T_k: g_k(x) = |x_1|(|x_1| - 1)/2 - floor((x_1 - x_2)^2 / 4).
- Three translation rules extend g_k to Z^2, with lattice L_k = <(0, -2k), (k+1, k)>.

**Lemma D0 (interior Laplacian; Annals Lemma 4.6, third clause).** On T_k^0, Lap g_k = (-1)^(x_1+x_2) - [x_1 = 0].

*Proof.* All four neighbours of a point of T_k^0 lie in T_k, so the closed form applies.
- The term f(x_1) = |x_1|(|x_1| - 1)/2 has second difference 1 at x_1 != 0 and 0 at x_1 = 0.
- The term -floor(t^2/4), with t = x_1 - x_2, contributes -2 * [floor((t+1)^2/4) + floor((t-1)^2/4) - 2 floor(t^2/4)].
  - For t = 2m the bracket is (m^2 + m) + (m^2 - m) - 2m^2 = 0.
  - For t = 2m + 1 it is (m+1)^2 + m^2 - 2(m^2 + m) = 1.
- So Lap = 1 - [x_1 = 0] - 2 [x_1 + x_2 odd] = (-1)^(x_1+x_2) - [x_1 = 0]. []

## Lemma D (finite rigidity, all k) [proved]

No nonempty Y ⊂ T_k^0 has Lap(g_k - 1_Y) <= 1 on Y. Equivalently, there is no nonempty Y in which every y has at
least Lap(y) + 3 neighbours in Y. Equivalently again, Dhar burning of T_k^0, with the rest of the plane burnt, burns
everything.

*Proof.*
1. **Setup.**
   - Write L = Lap g_k on T_k^0, and n(y) = #(4-neighbours of y in Y).
   - Suppose Y is nonempty and n(y) >= L(y) + 3 on Y.
   - L is symmetric under x_1 -> -x_1.
   - Choose y ∈ Y maximising phi(x) = x_2 + |x_1|, and among the maximisers one with the largest |x_1|.
2. **Case |y_1| >= 1.** By symmetry, take y_1 >= 1.
   - The up neighbour (y_1, y_2 + 1) and the right neighbour (y_1 + 1, y_2) have phi = phi(y) + 1, so they are not in Y.
     Hence n(y) <= 2.
   - So L(y) <= -1. By Lemma D0, L(y) = -1 (y_1 + y_2 odd) and n(y) = 2. So the down neighbour d = (y_1, y_2 - 1) is
     in Y.
   - d has y_1 != 0 and even parity, so L(d) = +1, and d needs all 4 neighbours in Y.
   - One of them is (y_1 + 1, y_2 - 1), with phi = phi(y) and |x_1| = y_1 + 1 > |y_1|. This contradicts the choice of y.
     (If that point is outside T_k^0, it is not in Y, which is the same contradiction.)
3. **Case y_1 = 0.** By case 2, no maximiser of phi has x_1 != 0.
   - The up, left and right neighbours of y have phi = phi(y) + 1, so they are not in Y. Hence n(y) <= 1.
   - L(y) = (-1)^(y_2) - 1 is 0 or -2. It must be -2, so y_2 is odd and d = (0, y_2 - 1) is in Y.
   - L(d) = 0, so d needs 3 neighbours in Y. Its left and right neighbours (±1, y_2 - 1) have phi = phi(y) and x_1 != 0,
     so they are not maximisers in Y, hence not in Y. So n(d) <= 2 (up and down only). Contradiction. []

## From Lemma D to (a2) for diamond circles

These are the "first part of the argument of Proposition 4.3" (the two reductions, as fixed in
`lines/L13/C1a_hessians.md` sec. 3), then Annals Lemma 4.4.
- **Reduction to X and X^C connected.** As fixed there: Lap(g - 1_K) = Lap(g - 1_{X^C}) on a component K of X^C.
- **Reduction to one tile interior.** This needs:
  - Lap g_k = 1 on the web R_k = T_k minus T_k^0, and on its L_k-translates (Annals Lemma 4.6, second clause, proof
    "analogous to Lemma 4.2");
  - the covering T_k + L_k = Z^2, which, with Lemma D0 and the web clause, gives Lap g_k <= 1 everywhere;
  - the union of the translated webs is connected;
  - the interiors T_k^0 + v are finite. (They are also pairwise disjoint, but the reduction does not use that.)
  Then a point of X^C on the web next to X has Lap(g + 1_X) >= 2, and a connected infinite X cannot sit inside one
  finite interior.
- **Lemma D** rules out the remaining case.
- **Annals Lemma 4.4** (complete; referee 5 sec. 4.1) turns rigidity into maximality. `C1a_hessians.md` sec. 2 turns
  maximality into (a2).

**Status (updated after referee 7, part D, `docs/referee_7.md`, 29b20dd).**
- (a2) for every diamond circle, all k: **proved and refereed**, given only Annals Lemma 4.4 and the two fixed
  reductions of Prop. 4.3.
- Referee 7 checked Lemmas D0 and D by hand and found them correct. It also proved, for all k, the inputs this note had
  only certified for k <= 200:
  - by hand (sec. D3): the covering T_k + L_k = Z^2 and the connectivity of the web network;
  - by exact polynomial identities on cones in (k, j) (`analysis/referee_7/diamond_allk.py`; orchestrator rerun PASS):
    the consistency of Annals Lemma 4.5 and the web clause of Lemma 4.6.
  So Lemmas 4.5 and 4.6 are no longer citations.
- Lemma D itself does not use the Annals induction anywhere.
- Minor fixes applied: covering, not disjointness, is what the reduction uses (D-F2), and Lap <= 1 everywhere needs
  covering (D-F3). Referee 7 also notes an Annals typo that is harmless here: in the proof of Lemma 4.5, the family
  (-j, j) runs to j = k.

## Machine checks (exact integers)

- `diamond_ir.py 120` (log `diamond_ir.log`, 81 s):
  - Lemma D0 from the closed form;
  - full burning of T_k^0 for k = 1..120 (curvature up to 29,040);
  - an extremal-point test of the written proof on random subsets;
  - mutation control: lowering one centre-column value from 0 to -2 leaves a stable pair, detected in 38/38 tiles.
  - PASS.
- `diamond_web.py 200` (log `diamond_web.log`, 15 s), for k = 1..200:
  - T_k + L_k covers Z^2 with disjoint interiors;
  - the three translation rules are consistent at every point within distance 1 of T_k;
  - Lap g_k = 1 on the web;
  - the web is 4-connected and touches all six neighbouring translates.
  - PASS.
- These are independent of the L13 and L20 scripts (no imports). They overlap L20's c <= 1500 certificate only for
  k <= 26.

## Note (2026-12-13): the last step can use Lemma BR'

Lemma D is a statement about arbitrary subsets of T_k^0, so it plugs into Lemma BR' (`analysis/recurrence/LEMMA_BR.md`,
refereed by referee 8b, `docs/referee_8b.md` sec. 1(c)). (a2) for diamond circles then needs only Lemmas D0 and D, the
web clause of Lemma 4.6, covering and web connectivity (referee 7), the fact from D0's proof that all four neighbours of
a point of T_k^0 lie in T_k, and growth from the Lemma 4.5 rules. Annals Lemma 4.4, reduction 1 and D-F3 are no
longer needed for (a2).
