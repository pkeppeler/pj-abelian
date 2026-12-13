# L21 P3: Lemma A for chain clusters, by localization to the copies

Brief: `docs/lines.md` sec. L21, item (P3). L20 sec. 5 proposed a chain layout lemma (L1)-(L3) to get G2, G3, G5 and
the overlap half of G4 for chains. This note shows that, after P2, none of that is needed: a chain cluster splits into
its copies for everything Lemma A looks at, so Lemma A for chains follows from the single-tile case (P1 + referee 8).

Labels: [proved], [cert], [cited] as in `P1_single_tiles.md`.

## 0. Result

**Theorem P3 [proved, given P2 and the single-tile results].** Let V_0, ..., V_{k-1} be a chain cluster of Theorem
R's recursion (k >= 2; by P2 it satisfies (K2) and (IP)). Then every stable Y ⊂ Z lies in F. That is, the conclusion
of Lemma A holds for every cluster of the recursion.

**Corollary (the gap of L20 sec. 5 is closed, modulo cited Annals inputs).** Theorem R's hypotheses are met for every
C ∈ B with c > 1, so (R_T) holds for T_C, g_C is maximal, and (a2) holds, for every circle of the band packing.
The cited inputs are listed in sec. 4. Nothing in this chain depends on [cert] alone.

What is *not* proved: G2 and G3 for chain clusters as L20 states them (Z^c of the whole chain has no finite
component; every sub-piece reaches Z^c), and L20's (L1)-(L3). They are [cert] to c <= 1500 (L20 `stepA.py`,
referee 8 `ref8_tiles.py`) but are no longer needed: Lemma A uses G2 and G3 only to show that Σ is a forest, and for
chains that follows from the copies.

## 1. Lemma A, restated with "Σ is a forest" as the hypothesis

Notation of L20 sec. 2 (Z, F, W, separating edges, s, d, Σ).

**Lemma A' [proved].** Suppose G1 holds, Σ is a forest, d <= 1 on W (G4), and every component of Σ contains at most
one point with d = 1 (G5). Then every stable Y ⊂ Z lies in F.

*Proof.* Steps 2 and 4 of L20's proof of Lemma A, verbatim. Step 2 (a point y ∈ Y' = Y ∩ W has at least 2 - d(y)
neighbours in Y' across separating edges) uses only the definitions and Y ⊂ Z. Step 4 uses that Σ[Y'] is a forest
(a subgraph of the forest Σ), G4 and G5. Step 3, the only place G2 and G3 enter, is replaced by the hypothesis. ∎

For a single-tile cluster, Σ is a forest by L20's step 3 with G1-G3 (G2, G3 proved by referee 8 sec. 6), and G4, G5
hold (referee 8 sec. 6; P1). So Lemma A' applies to every single-tile cluster.

## 2. The localization lemma

Let V_0, ..., V_{k-1} be a chain (K2, IP of `P2_stepB.md`), with shared pieces D_j = V_j ∩ V_{j+1}. Sub(V) is the set
of non-degenerate subtiles of a copy V; the cluster's sub-pieces are Sub = ∪_l Sub(V_l). Write
- Z = ∪_l int V_l, F = ∪_{S ∈ Sub} int S, W = Z \ F (the chain cluster);
- F_l = ∪_{S ∈ Sub(V_l)} int S, W_l = int V_l \ F_l, and s_l, d_l, Σ_l for the single-tile cluster {V_l}.

**Lemma L [proved].**
- (i) For l < m: V_l ∩ V_m ⊂ D_l and V_l ∩ V_m ⊂ D_{m-1}. Note D_l ∈ Sub(V_l) and D_{m-1} ∈ Sub(V_m).
- (ii) W ∩ int V_l = W_l.
- (iii) W_l ∩ W_m = ∅ for l ≠ m. So W is the disjoint union of the W_l.
- (iv) For y ∈ W_l, an edge at y is separating in the chain iff it is separating in {V_l}. So s(y) = s_l(y) and
  d(y) = d_l(y).
- (v) No separating edge joins W_l and W_m for l ≠ m. So Σ is the disjoint union of the Σ_l.

*Proof.*
- (i) If m = l + 1 this is (K2). If m >= l + 2, (IP) gives V_l ∩ V_m ⊂ V_{l+1} and ⊂ V_{m-1}, so
  V_l ∩ V_m ⊂ V_l ∩ V_{l+1} = D_l and ⊂ V_{m-1} ∩ V_m = D_{m-1}.
- The key consequence. Let a set Σ' of squares lie in V_l and in some S ∈ Sub(V_m), m ≠ l. Then Σ' ⊂ V_l ∩ V_m,
  which by (i) lies in a shared piece D ∈ Sub(V_l) (D = D_l if m > l, D = D_{l-1} if m < l).
  (*) So whatever a sub-piece of another copy contains inside V_l, a sub-piece of V_l contains too.
- (ii) Let y ∈ int V_l. If y ∈ int S with S ∈ Sub(V_m), m ≠ l, the four squares at y lie in V_l and in S, so by (*)
  in some D ∈ Sub(V_l), and y ∈ int D ⊂ F_l. So y ∈ F iff y ∈ F_l, i.e. W ∩ int V_l = int V_l \ F_l = W_l.
- (iii) If y ∈ int V_l ∩ int V_m (l ≠ m), the four squares at y lie in V_l ∩ V_m ⊂ D ∈ Sub(V_l) by (i), so
  y ∈ F_l and y ∉ W_l.
- (iv) For y ∈ int V_l, the two squares along an edge at y are squares at y, hence in V_l. If a sub-piece of another
  copy contains both, then by (*) so does a sub-piece of V_l. Conversely Sub(V_l) ⊂ Sub. So the edge is separating
  in the chain iff in {V_l}. Lap is the ambient Lap g_C in both, so d(y) = 3 - s(y) - Lap(y) = d_l(y).
- (v) Let y ∈ W_l and y' ∈ W_m be adjacent, l ≠ m. The two squares along yy' are squares at y (so in V_l) and at
  y' (so in V_m), hence in V_l ∩ V_m ⊂ D ∈ Sub(V_l) by (i). So yy' is not separating. Together with (iv) (edges
  inside W_l are separating in the chain iff in Σ_l), Σ = ⊔_l Σ_l. ∎

*Proof of Theorem P3.* G1 for the chain: L20 (every copy is the union of its subtiles; int S ⊂ int V for S ∈ Sub(V)).
By Lemma L, Σ = ⊔ Σ_l with d = d_l on W_l. Each Σ_l is the Σ of the single-tile cluster {V_l}: a forest, with
d_l <= 1 and at most one d_l = 1 point per component (sec. 1). So Σ is a forest and G4, G5 hold for the chain.
Lemma A' gives the conclusion. ∎

Remarks.
- G4 for chains (L20: "the overlap half of G4" open) is just G4 for the single copy containing y. Referee 8's
  single-tile G4 proof covers it.
- The d = 1 points of a chain cluster are exactly the union of the single-tile ones: per copy, its two points X_l
  (if its T_1^± overlap) or at most its centre. L20's four "kinds" of d = 1 points (centre k = 4, centre k = 2,
  corner, seam tip) are the single-tile kinds; the corner kind is the Ford case of P1 (sec. 3.2 there), where the
  diagonal square at a point of X lies in T_2^±.
- The ambient Lap on int V_l equals the copy's own Lemma 10.3 pattern: the same input every single-tile cluster
  of the recursion already needs (Annals sec. 9 subodometer restriction [cited] and Lemma 10.3 [cited; statement cert c <= 1500; published proof under audit, see lines/L23 and L24]; asserted by
  `stepA.py` on every cluster to c <= 1500 [cert]).

## 3. Certificates

| script | backend | range | what | log |
|---|---|---|---|---|
| `p3_check.py 1500 gtiles --log` | `lines/L20/gtiles.py` | all 4024 circles, every chain cluster (k >= 2) of the recursion | (ii)-(v) of Lemma L: PASS, 50,828 chain clusters, 1,095,988 W points | `p3_check_gtiles_1500.log` |
| `p3_check.py 1500 ref8 --log` | `analysis/referee_8/ref8_tiles.py` | same | same: PASS, identical counts | `p3_check_ref8_1500.log` |

The chain recursion is the one of `p2_check.py` (which checks K1, K2, K3, IP and the groups on the same clusters).
G1-G5 for every cluster, in L20's original form (with G2, G3 for chains), remain [cert] by L20 `stepA.py 1500` and
referee 8 `ref8_tiles.py 1500`.

## 4. The full chain of the argument for (a2), and what it cites

For C ∈ B with c > 1:
1. Theorem R (L20 sec. 2; referee 8 PASS) reduces (a2) to: every stable Y in every cluster lies in F (Lemma A's
   conclusion), for every cluster of the recursion. [proved]
2. Every cluster is a chain with K2, K3, IP (P2), from (K1). [proved given (K1)]
3. Single-tile clusters: G1 (L20), G2, G3, G4 (referee 8 sec. 6), G5 (P1 + referee 8 sec. 6). [proved given cited]
4. Chain clusters: Lemma L + Lemma A' (this note). [proved given 2, 3]

Annals inputs cited (to be line-checked by L23; none is used beyond its statement here):
- Def. 7.1, Lemma 7.2 (tiles exist); Lemma 7.3 T1 (tiles are discs; T_0 \ T_i^± is a tile), for all circles;
- proof of Lemma 7.3: Claim `c.doubledecomp` (Q_4^- = S_4^+), Claim `c.applytop` (T_1^+ \ Q_4^-, T_1^-, T_2^±, T_3^±
  form a tiling), Claim `c.isolatetwin` (edge part only), for general circles;
- Props. `p.fordlattice`, `p.diamondlattice` and the sec. 5 symmetry reduction, for the Ford and diamond shape
  lemmas;
- Thm 7.4 (T_C + Λ_C a tiling; web connectivity), Lemma 10.1, the remark after Lemma 10.2 (Lap = 1 on the web; L23 reports Lemma 10.2 false as stated, see lines/L23),
  Lemma 10.3 [cited; statement cert c <= 1500; published proof under audit, see lines/L23 and L24] (only its lower bound is used, see below) and the sec. 9 subodometer restriction, Lemma 4.4 (rigidity implies maximality): as in
  L20 / referee 8.

Everything above is also [cert] to c <= 1500 (and the Lap pattern against an integer odometer to c <= 600).

## Which part of the Laplacian pattern is used (added after L23's report on Annals Lemmas 10.2-10.3)

Annals Lemma 10.3 is [cited; statement cert c <= 1500; published proof under audit, see lines/L23 and L24]. P1, P2 and Lemma L (P3) do not use the Laplacian at all: they are statements about
tiles, overlaps, W, separating edges and Σ. Lemma L (iv) compares d in the chain with d in the single copy; both
use the same ambient Lap g_C, so no property of Lap is used there.

The Laplacian enters only through G4 and G5 for single tiles (referee 8 sec. 6, used here as input). There only the
LOWER bound Lap >= 3 - k - 1[cent] at points of W (k >= 2) is needed, applied to each copy with the ambient Lap:
- G4: d = 3 - s - Lap <= k - s + 1[cent] <= 1 by referee 8's count of s.
- G5: if Lap is larger than the formula, d only decreases, so the d = 1 set shrinks to a subset of the set
  referee 8 computes with equality (X, or the centre). P1's "at most one per component" therefore still holds.
Also needed: on int V of every copy V in the recursion, the ambient Lap g_C is the copy's own pattern (the sec. 9
subodometer restriction, i.e. the k <= 1 rule), so that the lower bound for V's subtile decomposition applies at
W-points of V. Neither the upper bound nor the exact value of Lemma 10.3 is used, and Lemma 10.2's statement is not
used; the web value Lap = 1 enters only Theorem R step 2 (L20), unchanged by this line.
