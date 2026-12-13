# Referee 11: L21 P2 (Step B classification) and P3 (chains by localization)

Objects: `lines/L21/P2_stepB.md`, `lines/L21/P3_chains.md`, `lines/L21/p2_check.py`, `lines/L21/p3_check.py` and their
logs, on `claude/sleepy-newton-ik980m` at 68dbd1b.
Source: Annals = LPS, arXiv 1309.3267 v4, read from the arXiv LaTeX (`gamma.tex`), fetched into a scratch directory
outside the repo, not committed. Short quotes only.
My scripts and logs: `analysis/referee_11/`. `ref11_chains.py` imports nothing from `lines/L21` or `lines/L20`; it
uses only `build()` of `analysis/referee_8/ref8_tiles.py` (the tiles). `mutation_test.py` imports the L21 scripts on
purpose (it corrupts their input).

"By hand" means I checked it line by line. "By machine" means my own code.

## Verdicts

| part | verdict |
|---|---|
| 1. P2 (definitions, (K2)/(K3)/(IP) from (K1), propagation, groups = L20 table, (K1) vs the Annals claims) | **PASS WITH FIXES** (two missing one-line cases, wording; nothing fatal) |
| 2. P3 (Lemma L (i)-(v), Lemma A', proof of Theorem P3) | **PASS** (Lemma L and Lemma A' correct as written) |
| 3. P3 sec. 0 corollary and sec. 4 (the overall chain and its cited inputs) | **PASS WITH FIXES** (the corollary misstates what is proved; the input list routes through Annals Lemma 4.4, which needs Lap g_C <= 1, instead of Lemma BR', which needs only the lower bound) |
| 4. Certificates | **PASS** (reproduced; not vacuous; mutation-tested. p3_check is blind to corruptions that do not change any vertex, which is consistent with what it claims to check) |
| 5. Independent check | **PASS** (own recursion, all groups including singletons, c <= 1500: K2, K3, IP, Lemma L (ii)-(v), G4, Σ forest, G5 and Lemma A's conclusion on every cluster) |

No fatal error. Given (K1) and the single-tile results (referee 8 G2-G4; P1's |X| = 2, which referee 9 audits),
Lemma A's conclusion holds for every cluster of Theorem R's recursion. With Lemma BR' in place of Lemma 4.4, (a2)
then follows for every circle of B from the cited Annals inputs listed in sec. 3 below, using only the lower bound
Lap g_C >= 3 - k - 1[cent] of Lemma 10.3 (and Lap g_C >= 1 on the web).

## 1. P2 (by hand)

**Definitions.** Piece = (circle, position); sub-pieces = non-degenerate subtiles; chain = (K2) + (IP) + (K3). These
match how Theorem R's recursion deduplicates (L20 sec. 2: "sub-pieces ... deduplicated"), and both tile backends do
the same. (K3) is needed, not decorative: Step 1(c) uses D_m ≠ D_{m+1}, and Step 2 counts k + 1 distinct V_l.

**(K1) against the LaTeX.**
- The general case of the proof of Lemma 7.3 (`l.tiling`) explicitly excludes Ford and diamond circles ("Since we have
  already addressed the case of Ford circles and diamond circles, we may assume ... no C_i is a line, and at most one
  C_i has curvature c_i = 1"), and normalises by the sec. 5 symmetries to c_1 > c_2 >= 4. So "cited for general
  circles, proved separately for Ford and diamond" is the right split, and the three cases cover B (up to the
  symmetries, under which (K1) is invariant: it speaks only of pieces and overlaps).
- Claim `c.doubledecomp`: "S_4^+ = Q_4^-". Same circle C_4 and same square set, so the same piece. Q_4^- ⊂ T_1^+ and
  S_4^+ ⊂ T_1^-, hence Q_4^- ⊂ T_1^+ ∩ T_1^-.
- Claim `c.applytop`: "The tiles in T̃ form a tiling", where T̃_L replaces each translate of T_1^+ by T_1^+ \ Q_4^-.
  So T_1^+ \ Q_4^-, T_1^-, T_2^±, T_3^± of one T_0 are pairwise disjoint. Hence T_1^+ ∩ T_1^- ⊂ Q_4^-, so
  T_1^+ ∩ T_1^- = Q_4^- exactly, and T_1^+ ∩ T_i^± ⊂ Q_4^- ∩ T_i^± ⊂ T_1^- ∩ T_i^± = ∅ (i = 2, 3). P2's derivation is
  correct.
- Opposite signs. Q_4^- carries "−" in T_1^+ and S_4^+ carries "+" in T_1^-. The labels depend on the ordering of the
  quadruple (C_1, C_4, C_2, C_3) in Def. 7.1, but the statement "opposite signs" does not: a different ordering flips
  both. It also cannot fail: equal signs would force cent(T_1^+) = cent(T_1^-).
- c_4 = 0 (C_4 a line, e.g. three Ford parents): Q_4^- is degenerate, T_1^+ \ Q_4^- = T_1^+, and the tiling claim gives
  T_1^+ ∩ T_1^- = ∅. c_1 = 1: T_1^± are two distinct squares (proof of Lemma 7.2). So "T_1^± overlap iff c_4 > 0 and
  c_1 > 1" is right. The sentence stating this in P2 sec. 0 is garbled (fix 1.4).
- What (K1) rests on: these are claims inside the induction proof of Lemma 7.3, which uses Lemma 6.1 and Claim
  `c.isolatetwin`. They are not line-checked (L23 has not reached Lemma 7.3). I did not re-prove them. (K1) is [cert]
  to c <= 1500 (p2_check, both backends; my script checks K2/K3 of every child, which includes (K1)'s content).
- Ford and diamond: P2 relies on the shape lemmas of `P1_single_tiles.md` sec. 3.2-3.3 (referee 9's object). I checked
  only the arithmetic: the two q_1-blocks [0, q_1]^2 and [q_2, q]^2 meet in [q_2, q_1]^2, C_4 = C_{p_1-p_2, q_1-q_2},
  and p_4 q_1 - q_4 p_1 = (p_1 - p_2) q_2 - (q_1 - q_2) p_2 = p_1 q_2 - q_1 p_2, so C_4 sits in C_1 in the same corner
  pair as C_1 in C_0. Consistent.

**Step 1.** (a) is (K1). (b): S ∩ S' ⊂ U_m ∩ U_{m'} ⊂ U_m ∩ U_{m+1} = D_m (IP if m' > m + 1, then K2), so S meets D_m,
and both are sub-pieces of U_m; (K1) gives S = D_m or {S, D_m} = T_1^±(U_m). Same at m'. (c): IP twice gives
S ∩ S' ⊂ U_{m+1} ∩ U_{m+2} = D_{m+1}, so D_m ∩ D_{m+1} ≠ ∅, and these are distinct sub-pieces of U_{m+1} by (K3), so
by (K1) they are T_1^± of U_{m+1}: τ = 1. All correct.

**Step 2.** All four cases correct. τ ∈ {2, 3}: D_m is a piece of circle P_τ ≠ P_1, so the T_1 alternatives are
impossible, (c) is impossible, and m' = m + 1 forces S = S'. τ = 1, big: every overlapping pair consists of T_1
pieces; V_l, V_{l+1} = T_1^{-σ}(U_l), T_1^σ(U_l) overlap; the V_l are distinct (different positions, step w ≠ 0).

**Step 3.** Checked:
- (K2) for V: the overlap of T_1^{-σ}(U_l), T_1^σ(U_l) is the C_4 piece of both, by (K1) for P.
- (K3) for V: with σ = +, D'_l = S_4^+ in V_l = T_1^-(U_l) and Q_4^- in V_{l+1} = T_1^+(U_l), for every l; with
  σ = −, the reverse. So the child's sign is constant along the chain and alternates between neighbours, as required.
  The child's type is the position of C_4 among P_1's parents.
- (IP) for V: for a < c < b, V_a ⊂ U_a (a <= k - 1) and V_b ⊂ U_{b-1} (b >= 1); a <= c - 1 < c <= b - 1, so IP for U
  (or equality of indices) puts x in U_{c-1} and U_c, i.e. in D_{c-1} = V_c. Correct.

**Induction.** Well founded: every child consists of pieces of a parent circle of P, so the curvature strictly
decreases, and groups with empty F are dropped. Every cluster type is covered: k = 1 for any circle (the top cluster
and every singleton group, which is a translate of its circle's top cluster), and k >= 2 of types 1, 2, 3, big or
not. The groups match the L20 sec. 4 table exactly.

**Fixes (P2).**
- 1.1 (minor, fixable). Step 1 treats pairs S ≠ S'. Step 2 (τ ∈ {2, 3}, "k pairs") and the count "k + 1 distinct
  pieces" also need: a piece that is a sub-piece of two copies U_m, U_{m'} (m < m') is D_m = D_{m'-1} or a T_1 piece of
  both. Same argument as (b) with S = S' (S ⊂ U_m ∩ U_{m'} ⊂ D_m, then (K1)). For τ ∈ {2, 3} this rules out a T_1 pair
  of one copy merging with a T_1 pair of another. Add one line.
- 1.2 (cosmetic). Step 1(b) "S of U_m only, S' of U_{m'} only": say "no copy has both S and S' as sub-pieces".
- 1.3 (cosmetic). Sec. 2 Remarks: "1960 non-consecutive overlapping copy pairs to c <= 200" is not in any committed log
  (the 1500 logs report 210,668). Cite the log or drop the number.
- 1.4 (cosmetic). Sec. 0: "(K1) holds iff c_4 > 0 and c_1 > 1 for the 'T_1^± overlap' condition" should read "T_1^±
  overlap iff c_4 > 0 and c_1 > 1".

## 2. P3 (by hand)

**Theorem R's Z.** L20 sec. 2 defines "Z := the union of the copies' interiors", and Step B sets Z(𝒢) = F_𝒢, the union
of the pieces' interiors. So the cluster's Z is ∪_l int V_l, not int(∪_l V_l), at every level of the recursion.
P3's Z matches. This matters: by machine, int(∪ V_l) \ ∪ int V_l is nonempty in many chain clusters (the seam
points; counts in sec. 5). Those points lie in no sub-piece interior, so under the other definition they would be W
points outside every W_l and Lemma L (ii)-(iii) would be false. This is L20's F2 failure (sec. 3.2 there).

**Lemma L.**
- (i) m = l + 1 is (K2). m >= l + 2: IP gives V_l ∩ V_m ⊂ V_{l+1} and ⊂ V_{m-1}, so ⊂ D_l and ⊂ D_{m-1}. D_l, D_{m-1}
  are sub-pieces of V_l, V_m respectively by (K2). Correct.
- (*) A set of squares in V_l and in S ∈ Sub(V_m), m ≠ l, lies in V_l ∩ V_m, hence in D_l (m > l) or D_{l-1} (m < l,
  by (i) applied to the pair (m, l)), both in Sub(V_l). Correct.
- (ii) y ∈ int V_l ∩ int S with S ∈ Sub(V_m): the four squares at y are in V_l and S, so by (*) in a sub-piece D of V_l,
  and y ∈ int D ⊂ F_l. With F_l ⊂ F this gives W ∩ int V_l = int V_l \ F_l = W_l. Correct.
- (iii) y ∈ int V_l ∩ int V_m: the four squares at y lie in V_l ∩ V_m ⊂ D ∈ Sub(V_l), so y ∈ F_l. Correct.
- (iv) For y ∈ int V_l, both squares along an edge at y are squares at y, so in V_l; (*) transfers a common sub-piece of
  another copy to one of V_l. So separation agrees. Lap is the ambient Lap g_C in both, so d = d_l. Correct.
- (v) If y ∈ W_l and y' ∈ W_m are adjacent, the two squares along yy' are at y (in V_l) and at y' (in V_m), so in
  V_l ∩ V_m ⊂ D ∈ Sub(V_l): not separating. With (iv), Σ = ⊔ Σ_l. Correct.

**Lap on int V_l.** d uses the ambient Lap g_C (L20's definition; referee 8 sec. 2 "same ambient g"). The single-tile
results for {V_l} are proved with d computed from V_l's own Lemma 10.3 rule. They apply because Lap g_C at
x ∈ int V (V an iterated subtile of T_C) equals the Laplacian of V's own tile odometer at the corresponding point: the
four neighbours of x lie in foot(V), and g_C restricted there is V's subodometer plus an affine function (Annals sec. 9,
Def. `d.O0`). This is the same input every single-tile cluster below the top already needs (referee 8, item 3), not a
new one. By machine it is consistent (ambient pattern = copy pattern on every int V_l, every cluster to c <= 1500,
check LAP), but that check only tests the recursion's internal consistency, not sec. 9.

**Lemma A'.** Step 2 of L20's Lemma A uses only Y ⊂ Z, the definition of separating edges and s, and that a separating
neighbour is not in F. Step 4 uses that Σ[Y'] is a subforest of Σ, G4 and G5. Neither uses G0, G2 or G3. (G1 is not
used either; including it as a hypothesis is harmless.) Correct.

**Theorem P3.** By (ii)-(v), Σ = ⊔ Σ_l with d = d_l on W_l. Each Σ_l is the Σ of the single-tile cluster {V_l}, a
translate of an Annals tile: a forest (L20 step 3 with G0 = T1 and referee 8's single-tile G2, G3), with d_l <= 1
(referee 8 G4) and at most one d_l = 1 point per component (referee 8 G5 without overlap; with overlap, conditional on
P1's |X| = 2). So Lemma A' applies. Correct.

## 3. The overall chain (P3 sec. 0 corollary and sec. 4)

**What the corollary should say (fix 3.1, fixable).** "Theorem R's hypotheses are met for every C" is not what is
proved: Theorem R assumes G0-G5 for every cluster, and P3 does not prove G2, G3 for chains (it says so itself). What
is proved is the conclusion of Lemma A for every cluster. Theorem R's proof uses Lemma A only through that conclusion
(step 1: "Lemma A gives Y ⊂ F"), so (R_T) follows. Restate Theorem R with "every cluster satisfies Lemma A's
conclusion" as the hypothesis, or say that step 1 is run with Theorem P3 in place of Lemma A.

**Lemma 4.4 vs Lemma BR' (fix 3.2, fixable, matters for the trust base).** P3 sec. 4 cites Annals Lemma 4.4
(rigidity implies maximality) and concludes "g_C is maximal". Lemma 4.4's hypotheses include Lap g ≤ 1 everywhere,
and L20's step 2 (the infinite-X reduction) uses Lap(g + 1_X) ≤ 1 at points of Y. For general circles Lap g_C ≤ 1
rests on the upper half of Lemma 10.3, whose published proof L23 reports invalid (under audit by referee 10). Lemma BR'
(`analysis/recurrence/LEMMA_BR.md`, referee 8b) avoids this: finite stable sets only, no bound on Lap g from above.
(a2) needs m(C) ∉ int Γ_3, which BR' gives directly; Annals-style maximality is not needed. P3 sec. 4 should replace
"Lemma 4.4" by Lemma BR' plus its reduction, and say "(a2)" rather than "g_C is maximal".

**Cited inputs of the chain, with Lemma BR'.** For C ∈ B with c > 1, (a2) follows from:
1. Def. 7.1, Lemma 7.2 (prototiles), Lemma 7.3 (T1): tiles are discs and T_0 \ T_i^± is a tile (G0; referee 8's
   single-tile G2, G3).
2. Proof of Lemma 7.3: Claims `c.doubledecomp` (Q_4^- = S_4^+) and `c.applytop` (the tiling T̃): (K1) for general
   circles; Claim `c.isolatetwin` (edge part) as used by P1. Props. `p.fordlattice`, `p.diamondlattice` and the sec. 5
   symmetry reduction for the Ford and diamond shape lemmas.
3. Thm 7.4 (T_C + Λ_C is a tiling by discs): web connectivity (W2) and covering (Cov).
4. The sec. 9 subodometer restriction (Def. `d.O0`): Lap g_C at interior points of an iterated subtile equals that
   subtile's own odometer Laplacian.
5. Lemma 10.3, **lower bound only**: Lap g_P(x) >= 3 - k(x) - 1[x = cent T_P] at every x ∈ int T_P with k(x) >= 2,
   for every circle P. This is L24's (R3).
6. The remark after Lemma 10.2, **lower bound only**: Lap g_C >= 1 on the web (W1).
7. Lemma 10.1 (Λ-periodicity of Lap g_C): (R_T) for T_C gives it for every tile of T_C + Λ.
8. Existence of an integer g_C with the pattern and growth g_C <= q_{A_C} + o(|x|^2) (Annals Thm 1.2 / (1.5), secs.
   8-10): the hypothesis of Lemma BR'. This one is missing from P3's list.

Not needed for (a2): Lemma 4.4, the infinite-X reduction, Lemma 10.5's Claim, Lap g_C <= 1 (that stays an (a1)
input), and the equality case of Lemma 10.3.

**Which direction of Lemma 10.3 the argument uses (question 3).** Only Lap >= 3 - k - 1[cent]. Lemma A uses Lap
only through d = 3 - s - Lap. Step 2 needs d <= 1 (G4), and step 4 needs that d = 1 holds at most once per Σ
component (G5). The lower bound gives d <= d_rule := k - s + 1[cent]. Referee 8's local analysis shows d_rule <= 1
on W, and that {d_rule = 1} is X (overlap) or within {c_0} (no overlap). That analysis is purely combinatorial, so it
holds for d_rule. Then d <= 1, and {d = 1} ⊂ {d_rule = 1}, so G4 and G5 hold for d. W points have k >= 2 (a point of
int V on at most one subtile boundary is interior to a subtile), so the k <= 1 rule matters only through input 4.
Lemma BR' and its reduction use Lap g_C >= 1 on the web (a web point of a stable set has all four neighbours in the
set) and nothing from above. **So (a2) needs L24's (R3), not (R2) or (R4).** If referee 10 confirms L23's report,
the lower half of the main theorem is affected only through (R3) and the sec. 9 restriction.

**Fix 3.3 (cosmetic).** P3 sec. 0: "Nothing in this chain depends on [cert] alone" is true only with P1 counted as
proved. P1's |X| = 2 is under audit by referee 9. Say the corollary is conditional on that audit.

## 4. Certificates

**Reruns (by machine).** `p2_check.py 1500` and `p3_check.py 1500` with both backends, run from a scratch directory
without `--log`. All four outputs are identical to the committed logs:

| script | backend | result | key counts | time |
|---|---|---|---|---|
| p2_check 1500 | gtiles | PASS | 54,852 clusters; child chains 27,548 / 9,330 / 13,950; 210,668 IP pairs | 1 min 12 s |
| p2_check 1500 | ref8 | PASS | identical | 32 s |
| p3_check 1500 | gtiles | PASS | 50,828 chain clusters; 1,095,988 W points | 2 min 24 s |
| p3_check 1500 | ref8 | PASS | identical | 1 min 50 s |

**Code read.**
- `p2_check.py` tests what P2 uses: (K1) (first half through the k = 1 group prediction, second half directly when
  T_1^± overlap), (K2) as exact set equality with a common piece, (IP) for all a < c < b, the groups against the
  table, arithmeticity, and (K3) (type and sign) of every child. When the deduplicated order of a (k+1)-chain is not
  arithmetic it re-sorts by position. Lexicographic order is monotone along a line, so this is correct.
- It follows only multi-piece groups. Singletons are translates of their circle's top cluster, whose k = 1 analysis is
  checked when that circle is the top. Fine for P2, but it means the cluster counts differ from `stepA.py` (noted in
  P2 sec. 4). My script follows every group.
- `p3_check.py` tests Lemma L (ii)-(v) exactly as stated, on every k >= 2 cluster. It infers the grid step from the
  tile (2 for gtiles' doubled centres, 1 for ref8's corners), and the two `edge_sq` conventions are right. It returns
  at the first failure per cluster, so (iii)-(v) are tested only where (ii) holds.
- Not vacuous: 210,668 overlapping non-consecutive copy pairs (IP), 50,828 chain clusters, 1,095,988 W points.

**Mutation test (by machine, `mutation_test.py`, log `mutation_test_300.log`, K = 300, both backends).** Each mutation
corrupts the tile data of one piece through a wrapper around the scripts' own backend; the scripts are unmodified.

| mutation | p2_check | p3_check |
|---|---|---|
| M0 none (control) | PASS | PASS |
| M1 add one square of U_2 \ U_1 to U_0 (IP only) | FAIL (IP, then K2/K3 elsewhere) | PASS: no vertex changes, so Lemma L cannot see it |
| M1b add all of U_2 \ U_1 to U_0 | FAIL (IP) | PASS: no new interior vertex inside another copy's F |
| M1c as M1b, in the first chain where this creates an int V_0 point inside F_2 | FAIL (IP) | FAIL (L-ii) |
| M2 add one square of U_1 \ D_0 to U_0 (K2) | FAIL (K2) | PASS: no vertex change |
| M2b add all of U_1 to U_0 | FAIL (K2) | FAIL (L-ii) |
| M3 drop D_0 from Sub(U_1) | FAIL (K2, GR) | FAIL (L-ii) |

p2_check detects every corruption of (IP) and (K2). p3_check detects every corruption that changes a vertex-level
quantity, which is all Lemma L speaks about. The rows where p3_check passes are not a weakness of the certificate, since
P3 takes K2 and IP from P2, which p2_check certifies. L-iii to L-v were never the first failure, so they were not
exercised separately by mutation. My own script checks them independently, together with direct G4/G5/forest checks.

## 5. Independent check (by machine, `ref11_chains.py`)

Own code, except `ref8_tiles.build()` for the tiles: the Lemma 10.3 pattern (my own recursion), Theorem R's recursion
with groups by shared squares and children = groups with nonempty F (singletons included), chain order by position
and an arithmeticity test, (K2), (K3), (IP), Lemma L (ii)-(v), ambient-vs-copy Lap consistency, d <= 1, Σ a forest,
G5, Lemma A's conclusion (the largest stable subset of Z lies in F), and seam counts.

| run | circles | clusters (all, incl. singletons) | chain clusters k >= 2 | overlapping non-consecutive pairs (IP) | W points in chain clusters | seam points (int(∪) minus ∪ int) | result |
|---|---|---|---|---|---|---|---|
| `ref11_chains.py 300` | 498 | 16,746 | 7,426 | 6,384 | 49,924 | 3,916 in 1,050 clusters | PASS |
| `ref11_chains.py 1500` (3 min 28 s) | 4,024 | 678,144 | 299,164 (types 1/2/3: 187,308 / 55,928 / 55,928) | 329,204 | 2,265,204 | 189,384 in 43,492 clusters | PASS |

All checks pass on every cluster: ONE (one circle, arithmetic), K2, K3, IP, L-ii to L-v, LAP, G4, Σ a forest, G5, and
Lemma A's conclusion. The deficit-1 count at c <= 1500 is 1,765,000, the 678,144 clusters split into 378,980 single
tiles, 196,488 2-chains and 102,676 longer chains, all equal to referee 8's and `stepA.log`'s counts. My chain-cluster
count is larger than p3_check's 50,828 because I follow singleton groups too, so a chain below a singleton is checked
once per embedding. The two recursions agree where they overlap: p3_check's clusters are a subset of mine, up to
translation.

At c <= 300 my cluster count (16,746), deficit-1 count (44,446), size-2 groups (4,666) and single-tile clusters
(9,320 = 6,254 + 3,066) equal referee 8's and `stepA.py`'s exactly.

## 6. Errors and gaps, by location

| # | location | issue | severity |
|---|---|---|---|
| 1.1 | P2 sec. 2, Steps 1-2 | the case "one piece is a sub-piece of two copies" (needed for "k pairs" and "k + 1 distinct") is not stated; same argument as (b) | minor, fixable |
| 1.2 | P2 sec. 2, Step 1(b) | "S of U_m only" wording | cosmetic |
| 1.3 | P2 sec. 2, Remarks | "1960 pairs to c <= 200" not in any committed log | cosmetic |
| 1.4 | P2 sec. 0 | garbled "(K1) holds iff ..." sentence | cosmetic |
| 3.1 | P3 sec. 0, Corollary | "Theorem R's hypotheses are met" is false as stated (G2, G3 for chains are not proved); what holds is Lemma A's conclusion, which is all Theorem R's proof uses | fixable |
| 3.2 | P3 sec. 4 | routes (a2) through Annals Lemma 4.4, which needs Lap g_C <= 1 (Lemma 10.3 upper bound, proof reported invalid by L23); should use Lemma BR', which needs only the lower bound; "g_C is maximal" should be "(a2)"; the growth input of BR' is missing from the list | fixable, affects the trust base |
| 3.3 | P3 sec. 0 | "nothing depends on [cert] alone" holds only once P1 (referee 9) passes | cosmetic |
| 3.4 | P3 sec. 4 | lists Lemma 10.3 and the web remark without saying only the lower bounds are used | fixable (clarity) |

## 7. What I could not verify

- The Annals claims behind (K1) for general circles (`c.doubledecomp`, `c.applytop`) and the rest of the proof of
  Lemma 7.3 (Lemma 6.1, `c.isolatetwin`, `c.outtouch`). I checked that P2 quotes and uses them correctly, not that
  they are proved. The proof of `c.doubledecomp` is two sentences ("we verify ... using the lattice rules"). Given
  Prop. 4.3 and L23's findings, these deserve L23's line-check. They are [cert] to c <= 1500.
- P1 (|X| = 2, and the Ford/diamond shape lemmas that P2's (K1) uses for those families): referee 9's object.
- The sec. 9 subodometer restriction and Lemma 10.3's lower bound (L23, L24, referee 10). My LAP check only shows the
  recursion is self-consistent.
- Nothing beyond c = 1500 by machine.

## Addendum: the orchestrator's follow-up questions

**(a) What P2 and P3 use from Claim `c.applytop`.** Only its first sentence, "The tiles in T̃ form a tiling",
restricted to one T_0: T_1^+ \ Q_4^-, T_1^-, T_2^±, T_3^± are pairwise disjoint as square sets. Together with
`c.doubledecomp` (Q_4^- = S_4^+), that is all of (K1). P2 and P3 do not use "the only intersecting pairs are those in
Ẽ", the path property of the intersections, or the "L^+ is a path" argument. P1 uses that argument (referee 9's
object). The (K1) content is [cert] to c <= 1500 for every circle, including c = 8k^2 + 1 (33, 73, ..., 1153), by
p2_check (both backends) and by my K2/K3 checks. L23's c = 8k^2 + 1 finding has since been withdrawn, so this is moot.

**Does L21's Lemma L prove L22's NI and NI2?** No, and it does not need to. In L22's notation:
- NI: no foreign sub-piece's footprint meets W_j.
- NI2: no vertex of W_j is 4-adjacent to a vertex of W \ int V_j.

Lemma L proves weaker statements, which are exactly what Lemma A' needs:
- (ii)/(iii): a foreign sub-piece contributes no interior point inside int V_j that V_j's own sub-pieces miss. This
  is (*): squares common to V_j and a foreign piece lie in a shared piece D ∈ Sub(V_j).
- (iv): a foreign sub-piece never contains both squares along an edge at y ∈ W_j unless some sub-piece of V_j does.
- (v): every edge between W_l and W_m (l ≠ m) is NON-SEPARATING. Its two squares lie in V_l ∩ V_m ⊂ D_l by (i).

Neither NI nor NI2 follows from these.
- NI fails to follow because a foreign piece may still touch W_j through a corner square inside D. For example, with
  τ = 1, A = T_1^σ(V_{j+1}) shares squares with D_j = T_1^{-σ}(V_{j+1}).
- NI2 fails to follow because (v) allows a non-separating edge between W_l and W_m. That edge is not in Σ, so it does
  not matter.

L22's reduction lemma uses NI and NI2 to reach the same conclusion: W = ⊔ W_j, d = d_j, and Σ = ⊔ Σ_j. Lemma L reaches
it from (K2) + (IP) alone. So NI and NI2 are sufficient but stronger than needed. They are not consequences of P2.
L22's caution 2 does not apply: Lemma L never derives separation from NI-type facts. It gets (v) directly from (i).

**Caution 1 (many pairwise-touching copies, e.g. C = (1444, (1, 76))).** Lemma L (i) is proved for every pair l < m
through (IP), not just for neighbours, so any number of pairwise-overlapping copies is covered. Copies that share
vertices but no squares cannot carry an edge between W_l and W_m: the two squares along such an edge are squares at
both ends, so they lie in both copies. By machine, `ref11_chains.py 1500` covers every circle with c <= 1500,
C = (1444, (1, 76)) included. That run has 329,204 overlapping non-consecutive copy pairs, all satisfying (IP), and
Lemma L (ii)-(v) holds on all 299,164 chain clusters.
