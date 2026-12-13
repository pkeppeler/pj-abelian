# Referee 8: L20, maximality for general circles (Lemma A, Theorem R, G1-G5)

Object: `lines/L20/general_repair.md` and its scripts (`gtiles.py`, `stepA.py`, `chain.py`, `crosscheck.py`,
`certodo.py`, `failed_candidates.py`), branch `claude/sleepy-newton-ik980m` at a41c510; re-audited at e9561f1 (crosscheck.log extended to c <= 600, general_repair.md updated accordingly; the diff only changes 300 to 600 and drops the "pending" caveat, which I checked against the new log: 1228 circles, 1228 "matches", 435 L13 gasket circles covered, RESULT PASS).
Source: Annals = LPS, arXiv 1309.3267 v4, read from the arXiv LaTeX (`gamma.tex`). Not committed; short quotes only.
My scripts and logs: `analysis/referee_8/`. They import nothing from the project.

## Verdicts

| section | verdict |
|---|---|
| 1. Lemma A (sec. 2) | **PASS** (one cosmetic fix: state the hidden hypothesis G0) |
| 2. Step B and Theorem R (sec. 2) | **PASS WITH FIXES** (citations for web connectivity and the k <= 1 Laplacian rule; nothing fatal) |
| 3. Annals inputs (sec. 6.1) | **PASS WITH FIXES** (numbering correct; two inputs used but not in the table) |
| 4. Certificates | **PASS** (reproduced at c <= 300 exactly, independently to c <= 1500; c <= 600 odometer cross-check confirmed by a second implementation) |
| 5. Independent checks | done: Lemma A stress test, independent tiles / pattern / odometer / G1-G5 |
| 6. Open gap (sec. 5) | **PASS WITH FIXES** (gap statement incomplete: the Step B classification is also open). G2, G3, G4 and part of G5 for single tiles are proved below |

No fatal error found. Everything below marked "by hand" I checked line by line; "by machine" means my own code.

## 1. Lemma A (by hand)

Notation as in sec. 2. I checked each step.

**Step 2 (separating neighbours).** Correct. If y* ∈ int B for a sub-piece B, all four squares at y* are in B,
including both squares along yy*, so yy* is not separating. A stable Y gives n_Y(y) >= Lap(y) + 3; at most 4 - s(y)
of those neighbours are across non-separating edges; so at least s + Lap - 1 = 2 - d(y) are across separating edges.
Those neighbours are in Y ⊂ Z and not in F, so in W, and the edges are Σ-edges. Note this uses only that the
neighbours lie in Y and are not in F; nothing about Lap ≤ 1.

**Step 3 (Σ is a forest).** Correct, including for lattice curves:
- A simple cycle γ of the grid graph is a Jordan polygon made of unit edges. Every edge of γ has one square on each
  side, so some square q inside γ is incident to an edge of γ. That edge has an end in Z, i.e. interior to a copy,
  so q lies in that copy and, by G1, in some sub-piece A.
- "A lies inside γ": two edge-adjacent squares of A share an edge whose two squares are both in A, so that edge is not
  separating and not on γ. Leaving the inside of γ through edge-adjacent squares means crossing an edge of γ. So all
  of A is inside γ. **This uses that A is edge-connected, which is not among G1-G5** (see G0 below).
- A footprint vertex v of A is in the closed inside of γ. Since v ∉ Z ⊇ γ, v is strictly inside.
- G2 gives an infinite (hence unbounded) 4-connected component of Z^c through v. A lattice path from strictly inside
  γ to outside γ must meet γ, and two lattice paths can only meet at lattice points (or share an edge, which contains
  lattice points). So it meets γ at a vertex, which is in Z^c ∩ Z. Contradiction. Correct.

**Step 4 (leaves).** Correct. Σ[Y'] is a subforest; by step 2 every vertex has degree >= 2 - d >= 1 (G4), so a
component is a finite tree with >= 2 vertices, hence >= 2 leaves; a leaf has 1 >= 2 - d, so d = 1; G5 forbids two.

**Stability and Dhar.** "Stable" (n_Y(y) >= Lap(y) + 3 for all y ∈ Y) is exactly Lap(g - 1_Y) <= 1 on Y, since
Lap 1_Y(y) = n_Y(y) - 4 for y ∈ Y. Unions of stable sets are stable, so a largest one exists, and Dhar burning
(burn x when its unburnt neighbours are <= Lap(x) + 2) removes exactly the points in no stable set. Both scripts use
this rule. Y ∩ W vs Y ∩ F is handled correctly: the argument only bounds neighbours of points of Y' = Y ∩ W.

**G0 (cosmetic fix).** Add "every sub-piece is edge-connected" to the hypotheses, or say once that it holds because
sub-pieces are Annals tiles (I(T) a disc; Lemma 7.3 T1, [cert] by `gtiles.build_all` to c <= 1500). Lemma A is
false without it only in the trivial sense that step 3 has no other source for it.

**Attempts to break it (by machine, `lemmaA_synthetic.py`, log `lemmaA_synthetic.log`).** 30,000 random clusters
(random polyomino copies, random edge-connected sub-pieces, overlapping and shared pieces), with an adversarial Lap:
Lap = -10 on F (so F is always stable and supports W), and on W the largest deficits G4/G5 allow (d = 1 at one point
per Σ-component). Result: 20,627 samples satisfy G1-G5, and in all of them the largest stable set lies in F and Σ is a
forest. The test is not vacuous: with exactly one hypothesis broken the conclusion fails in 18 (G3), 8,284 (G4) and
1,703 (G5) samples. Random samples never broke it through G2 alone, so I added a deterministic example (11x11 block
minus a 3x3 hole, sub-pieces = inner and outer annulus): G1, G3, G4, G5 hold, G2 fails, Σ has a cycle, and all of Z
is stable. So each of G2-G5 is necessary for the lemma as stated.

## 2. Step B and Theorem R

**Groups are separated (by hand): correct.** If x ∈ int A and a neighbour y* ∈ int B, the two squares along xy* are
in both A and B, so A, B share a square. Likewise int A ∩ int B ≠ ∅ forces a shared square. So the F_𝒢 are
pairwise disjoint and non-adjacent, and Y ∩ F_𝒢 is stable whenever Y ⊂ F is (its Y-neighbours lie in F, hence in
F_𝒢). Z of the child cluster is exactly F_𝒢. Correct.

**Same ambient g: correct.** Stability of a set is intrinsic (it depends only on the set and Lap g_C), and Lemma A's
d is defined with the ambient Lap g_C. Nothing in the induction re-centres g. The "induction on curvature" is just
well-foundedness of the recursion (children's circles are subtiles' circles, strictly smaller curvature); the
statement proved for each cluster is "every stable Y ⊂ Z(𝒦) is empty". Fine. Groups with c = 1 have F_𝒢 = ∅.
Cosmetic: Theorem R speaks of "groups whose circle has c > 1", which presupposes a group is one circle. That is only
[cert] (sec. 4). Lemma A does not need it, so say "groups with nonempty F_𝒢".

**Reduction step 2 (by hand): correct, citation to fix.**
- "X meets the web": an edge between interior vertices of two different tiles would put its two squares in both
  tiles, so a connected set avoiding the web lies in one tile interior. Correct.
- "Y meets the web ⇒ adjacent web points in Y and X": needs the web to be connected along lattice edges. This is not
  Lemma 10.2. It follows from Thm 7.4: the tiles are closed discs tiling the plane, each ∂I(T) is a closed lattice
  curve, and adjacent tiles' boundaries meet. Cite Thm 7.4 for it, say it is a one-line consequence, and say it is
  [cert] to c <= 1500 via the tiling check (not just c <= 300).
- The point p ∈ Y on the web gets Lap(g + 1_X)(p) = 1 + n_X(p) >= 2. This uses Lap g = 1 on the web (the remark
  after Lemma 10.2, not its statement; [cert] to c <= 600 by `crosscheck.py` and by my odometer check).
  It also uses Lap(g + 1_X) <= 1 at points of Y, i.e. globally, which is Lemma 4.4's hypothesis. Fine.
- Stability of Y ∩ int T: n_Y(y) >= Lap(y) + 3 comes from Lap(g + 1_X)(y) = Lap(y) + 4 - n_Y(y) <= 1. Neighbours of
  y in Y are off the web, hence in int T. Correct. (R_T) for every tile of T_C + Λ follows by Λ-periodicity of Lap g
  (Lemma 10.1).

**Lemma 4.4 (Annals `l.suffmax`).** Quoted correctly. Hypotheses: g integer, superharmonic (Lap g <= 1), Lap g doubly
periodic, and "the only infinite connected X ⊆ Z^2 with Δ(g + 1_X) <= 1 is X = Z^2". Step 2 delivers exactly the
last one. I re-read the proof: the key point, Δ(g + 1_X) <= 1 for a component X of {f - g = 1}, holds (off X the
function f >= g + 1_X with equality at points where f = g, and points with f = g + 1 off X have no X-neighbours). The
compactness step is fine. I agree with referee 5 that it is complete.

**k <= 1 Laplacian rule (fixable citation).** Lemma 10.3 only covers k >= 2. `gtiles.lap_pattern` uses, for k <= 1,
"Lap = the value of the subtile whose interior contains x". That is true because the tile odometer restricts to
subodometers (Annals sec. 9, Def. 9.x `d.O0`), not because of Lemma 10.3. The table in sec. 6.1 should say so.
For c <= 600 it is moot (the whole pattern is certified against an integer odometer).

**Degenerate subtiles in k (cosmetic).** Lemma 10.3 counts "boundaries ∂T_i^± of subtiles that contain x"; for a
degenerate (line) subtile the boundary is undefined in Annals. `gtiles` does not count degenerate subtiles. The
odometer cross-check confirms this convention for every Ford circle with c <= 600. Say so.

## 3. Annals inputs (by hand, against the LaTeX)

Numbering, counted from the `\section` commands (theorem counter shared per section): all correct.
- Sec. 4: Lemma 4.1 `l.fordodo`, Lemma 4.2 `l.fordlap`, Prop. 4.3 `p.ford`, Lemma 4.4 `l.suffmax`.
- Sec. 5: Lemma 5.1 `l.lattice` (5.1a-e), Lemma 5.2 `l.lattice1` (Λ ⊆ L).
- Sec. 7: Def. 7.1 `d.T0`, Lemma 7.2 `l.prototile`, Lemma 7.3 `l.tiling` (T1-T6), Thm 7.4 `t.Lambdatiling`.
- Sec. 10: Lemma 10.1 `l.periodic`, Lemma 10.2 `l.web`, Lemma 10.3 `l.interior`, Remark 10.4, Lemma 10.5
  `l.maximal`, Thm 10.6 `t.lattice2`.

Content:
- Def. 7.1: cent(T_i^±) - cent(T_0) = ±(1/2)(v_kj - i v_kj), (i,j,k) a rotation of (1,2,3). `gtiles` uses v32, v13,
  v21 for T_1, T_2, T_3: correct.
- Sec. 5 base quadruple and successor rule: transcribed correctly in `gtiles` and in sec. 1 of the write-up.
- Lemma 10.3: "Δg = 3 - k - 1[cent]" for k >= 2 is the paper's own summary sentence after the lemma. Correct.
- Lemma 7.3 T1 ("T_0 \ T_i^± is a tile, which touches T_i^±") and T6 (the footprint of T_1^+ ∩ T_1^- lies in
  (Q_2^+ ∩ S_3^-) ∪ Q_4^- ∪ (Q_3^+ ∩ S_2^-)) are quoted correctly where used.

Used but not in the table (fixable):
1. The subodometer restriction (sec. 9) for the k <= 1 rule (above).
2. The proof of Lemma 7.3 (claims `c.doubledecomp`, `c.isolatetwin`: Q_4^- = S_4^+, the Soddy twin enclosed by
   T_1^+ ∪ T_1^-). Sec. 3.2 and sec. 5 lean on it. My G4/G5 argument below uses "T_1^+ ∩ T_1^- = Q_4^- is a tile",
   which comes from T6 together with that claim. List it as [cited].
3. Web connectivity, from Thm 7.4 (above).

## 4. The certificates

**Reruns (by machine).** `stepA.py 300`: PASS, 498 circles, 16,746 clusters, 44,446 deficit-1 points, 4.4 s.
`chain.py 300`: PASS, 23,462 clusters, chains up to 15. `failed_candidates.py 100`: identical to the committed log.
`crosscheck.py 120` (run on a scratch copy, since it rewrites its log): PASS, and its 134 lines are identical to the
c <= 120 lines of the committed log.

**Committed 1500 logs are internally consistent.** stepA: the six "B:" classes sum to 678,144 = clusters. chain: the
size histogram sums to 941,828, plus the 4,024 top tiles = 945,852 = clusters; the multi-copy groups (122,864) equal
the sum of the six "chain:" labels. At a41c510 the committed `crosscheck.log` was the c <= 300 run; at e9561f1 it is the
c <= 600 run (1228 circles: 358 Ford, 870 non-Ford, all matched; PASS), consistent with my own run.

**Code read.**
- `stepA.py` tests G1-G5 exactly as written: Z, F, W, separating edges (the two squares along an edge are computed
  correctly for both orientations), s, d, Σ, G2 by flooding Z^c inside a bounding box with a one-vertex margin (every
  component of Z^c in the box must reach the box border; correct), G3 as foot(T) ⊄ Z, G5 per Σ-component. Not
  vacuous: my synthetic tests show each of G3-G5 fails on bad inputs with the same definitions.
- Dead code: `is_pinchfree_disc` is defined and never called (cosmetic).
- The "direct burning control" `dhar(Z, lap, F) == F` is **not** a check of (R_T). It checks Lemma A's conclusion
  in a stronger form (W burns with F frozen). The independent check of (R_T) is "plain burning" of int T_C. Both use
  the same Lemma 10.3 pattern, so neither is independent of the pattern; both are independent of Lemma A.
- `chain.py` groups sub-pieces by "interiors overlap or are 4-adjacent", not by "share a square". So its 945,852
  clusters are a different recursion from Theorem R's (678,144). Sec. 0 item 2 should say so (cosmetic). Its Step A
  is the same frozen-F burning as stepA's control.
- `gtiles.py` is an honest implementation of Def. 7.1 and the Lemma 10.3 recursion. It asserts uniqueness where
  T_1^± overlap. The structural checks (area, disc, 90°, Λ ⊆ L, det, tiling mod Λ) are real.
- `crosscheck.py` + `certodo.py` is a genuine independent comparison. The odometer is ⌈q_A + b·x⌉ + ψ, ψ found by
  toppling on Z^2/L_C, with L_C computed from A_C alone; no tile data enters. The comparison covers the whole
  footprint, the web included, and the class count gives Λ_C = L_C.

## 5. Independent checks (by machine, `ref8_tiles.py`)

Written from the Annals text only (different coordinates: squares by lower-left corner, tiles with a doubled
centroid; placing a subtile asserts an integer shift, i.e. Lemma 7.2). Per circle it checks Lemma 5.1(d) for every
vector, |T| = c, disc, 90° symmetry, Λ ⊆ L_C, [L_C : Λ] = 1 (brute force), tiling mod Λ; the Lemma 10.3 pattern
well defined mod Λ with period sum 1; my own integer odometer (toppling, all b in Λ*/Z^2 tried); (R_T) by Dhar
burning; and the full Theorem R recursion with my own G1-G5.

| run | circles | clusters | odometer match | result |
|---|---|---|---|---|
| `ref8_tiles.py 300 300` | 498 | 16,746 | 498 / 498 | PASS |
| `ref8_tiles.py 600 600` | 1,228 | 84,300 | 1,228 / 1,228 | PASS |
| `ref8_tiles.py 1500 0` | 4,024 | 678,144 | - | PASS |

At c <= 300 my counts equal stepA's exactly: clusters 16,746, deficit-1 points 44,446, groups of size 2: 4,666, of
size >= 3: 2,760, single clusters 6,254 without overlap and 3,066 with. At c <= 1500 they equal the committed
`stepA.log` exactly: 678,144 clusters, 1,765,000 deficit-1 points, 196,488 groups of size 2, 102,676 of size >= 3,
single clusters 249,068 without overlap and 129,912 with (7 min 47 s). 1,228 circles at c <= 600 matches sec. 6.2.

**Consequence.** The pattern equals Lap of an integer superharmonic representative for every circle with c <= 600,
by a second implementation. Together with the tiling check, (R_T) by burning, web connectivity and Lemma 4.4, this
gives (a2) for all c <= 600 without Lemma A and without citing Annals secs. 8-10. At e9561f1 the project's own
`crosscheck.py 600` log is committed and agrees; the two implementations share no code.

## 6. The open gap, and single tiles

**The gap statement is incomplete (fixable).** Theorem R needs G1-G5 for every cluster that the recursion actually
produces. Sec. 5 lists G2, G3, G5 (and half of G4) "for a k-chain". But that the recursion only produces chains
(one circle, arithmetic offsets, consecutive copies overlapping in exactly one shared sub-piece; the sec. 4 table) is
itself only [cert]. A general proof must also prove the sec. 4 classification, or prove G1-G5 for whatever the groups
are. The remaining inputs for general c are also: Lemma 7.3 / Thm 7.4, secs. 8-9, Lemma 10.1, the web remark, and
Lemma 10.3, all [cited], not line-checked.

**Single tiles (k = 1): proofs.** Cluster {T_0}, sub-pieces the non-degenerate T_i^±, ρ = rotation by 180° about
c_0 = cent(T_0). Inputs: Lemma 7.3 T1 (tiles are discs; T_0 \ T_i^± is a tile), "the subtiles do not overlap except
T_1^+ ∩ T_1^- =: Q, which is a tile (Q_4^- = S_4^+) or empty" (Lemma 7.3 T6 and its proof), Lemma 10.3, and
Def. 7.1 (ρ swaps T_i^+ and T_i^-). Fact used throughout: a disc tile has no pinch vertex (two diagonal squares
only), since such a vertex would cut off a bounded component of the complement.

- **G2 [proved].** y ∈ Z^c iff some square at y is outside T_0. So the vertices of Z^c are the vertices of
  R = closure(R^2 \ I(T_0)), and edges of squares in R join them. R is the complement of an open disc, hence
  connected; squares of R meeting at a point share a vertex. So Z^c is connected, hence infinite.
- **G3 [proved].** If every footprint vertex of T_i^± were interior to T_0, then I(T_i^±) ⊂ int I(T_0), and
  I(T_0 \ T_i^±) = closure(I(T_0) \ I(T_i^±)) would be an annulus, contradicting T1.
- **G4 [proved].** Let y ∈ W. Then y ∈ int T_0, k(y) >= 2, and d = k - s + 1[y = c_0].
  - If no square at y is in Q: each sub-piece's squares at y form one arc (no pinch), so s = k and d = 1[y = c_0].
  - If m >= 1 squares at y are in Q (m <= 3, else y ∈ int Q ⊂ F): let A^± be the arcs of T_1^± at y; they meet in
    the arc Q_y (Q has no pinch either). If A^+ ∪ A^- is all four squares, the order is Q_y, then A^+-only, then
    A^--only, both nonempty (else y ∈ int T_1^∓); only the edge between the last two separates: k = 2, s = 1, d = 1
    (the "seam tip"). Otherwise A^+ ∪ A^- is a proper arc and the rest is covered by j >= 1 other sub-pieces, each
    one arc: k = 2 + j, s = 2 + (j - 1), d = 1 (the "corner").
  - c_0 ∉ W in the overlap case: Q is a ρ-invariant disc, so by Brouwer c_0 ∈ I(Q). If c_0 is a vertex, some square
    at c_0 is in Q, so (ρ, no pinch) all four are, and c_0 ∈ int Q ⊂ F. If c_0 is an edge midpoint, both squares
    along that edge are in Q, so that edge is not separating.

  So d <= 1 on W. **Without overlap, the only possible d = 1 point is c_0; with overlap, the d = 1 points are exactly
  X = W ∩ foot(Q).**
- **G5: proved without overlap; reduced to one counting statement with overlap.**
  - Without overlap: at most one d = 1 point in all of W, so G5 holds.
  - With overlap: ρ maps sub-pieces to sub-pieces, so it maps W, separating edges and Σ to themselves. If a component
    K of Σ satisfies ρK = K, then the finite tree K has a ρ-fixed centre: a vertex (= c_0, which is not in W) or an
    edge reversed by ρ (with midpoint c_0, which is not a Σ-edge). Both are excluded above. So for every y ∈ X,
    y and ρy lie in different components. **Hence G5 for single tiles follows from: X is one ρ-orbit, i.e. |X| = 2.**
    Geometrically, X = ∂T_1^+ ∩ ∂T_1^- ∩ foot(Q) ∩ int T_0: the two points where the seams
    ∂Q_2^+ ∩ ∂S_3^- and ∂Q_3^+ ∩ ∂S_2^- of T6 run into Q. I could not derive "exactly two" from the quoted
    statements alone. It needs the double-decomposition picture (Annals Fig. `f.doubledecomp`).
  - [cert] by `ref8_tiles.py`, for every single-copy cluster to c <= 1500 (378,980 single-copy clusters): without overlap
    the d = 1 set is within {c_0}; with overlap it equals W ∩ foot(Q), has exactly 2 points forming one ρ-orbit, and
    c_0 is neither in W nor the midpoint of a Σ-edge. These verify each step of the argument above separately.

So for k = 1, G1-G4 are proved from Annals T1, T6 (with its proof) and Lemma 10.3, and G5 is proved up to
"|X| = 2". The sec. 5 sketch ("four internal faces") is not needed for this route.

**Chains.** The ρ-argument does not transfer directly: a k-chain has one 180° symmetry (about its midpoint) but up to
k centres and 2(k-1) seam tips or corners. The proposed (L1)-(L3) are the right statements, and the finite-type
reduction is plausible, but as the write-up says, nothing shows the layout is finite-type. I agree with "not proved".
The route is plausible; I would rate the risk as the author does (moderate). The main risk is that the general chain
layout needs an Annals-sec.-7-sized topological argument.

## 7. Errors and gaps, by location

| # | location | issue | severity |
|---|---|---|---|
| 1 | sec. 2, Lemma A step 3 | edge-connectedness of sub-pieces is used but not a hypothesis (G0) | cosmetic |
| 2 | sec. 2, Thm R step 2 | web connectivity attributed to Lemma 10.2; it follows from Thm 7.4 (tiling by discs) and is [cert] to 1500, not 300 | fixable |
| 3 | sec. 1, sec. 6.1 | the k <= 1 rule of the pattern is from sec. 9 (subodometers), not Lemma 10.3; degenerate subtiles' "boundaries" convention unstated | fixable |
| 4 | sec. 6.1 | proof of Lemma 7.3 (double decomposition, Q_4^- = S_4^+) used (sec. 3.2, sec. 5) but not listed | fixable |
| 5 | sec. 2, Thm R | "groups whose circle has c > 1" presupposes one-circle groups ([cert]); say "nonempty F_𝒢" | cosmetic |
| 6 | sec. 5 | the open gap omits the Step B classification (sec. 4), which is only [cert] and is needed to restrict to chains | fixable |
| 7 | sec. 0 item 2, `chain.py` | chain.py's clusters use a different grouping than Theorem R; counts not comparable | cosmetic |
| 8 | `stepA.py` | "direct burning control" checks Lemma A's conclusion, not (R_T); (R_T) is the "plain burning" line | cosmetic (wording) |
| 9 | `stepA.py` | `is_pinchfree_disc` unused | cosmetic |
| 10 | sec. 0 item 6, sec. 6.2 | c <= 600 was "pending" at a41c510; fixed at e9561f1 and confirmed by my independent run | resolved |

## 8. Overall assessment

- **Proved:** Lemma A (given G0, which holds for Annals tiles). Step B separation. Theorem R: G1-G5 for every
  cluster of the recursion, plus the cited Annals inputs (Thm 7.4, Lemma 10.1, the web remark, Lemma 10.3,
  sec. 9), imply (a2) for C. Lemma 10.5's Claim is not used. G1. For single tiles also G2, G3, G4 and the
  no-overlap case of G5, with the overlap case reduced to |X| = 2.
- **Certified:** for c <= 600, (a2) directly: tiling, pattern = Lap of an integer odometer (two independent
  implementations), (R_T) by burning, then Lemma 4.4. No Annals sec. 8-10 input and no Lemma A needed. For
  c <= 1500: G1-G5 on every cluster and (R_T), given the Lemma 10.3 pattern (two independent implementations agree),
  but the pattern is not checked against an odometer beyond 600.
- **Open for (a2) for all circles:** G2, G3, G5 and the overlap half of G4 for the clusters the recursion produces;
  the classification of those clusters as chains; for single tiles only |X| = 2. Beyond that, general c still rests
  on Annals Lemma 7.3 / Thm 7.4, secs. 8-9, Lemma 10.1 and Lemma 10.3, all cited and not line-checked.

## Files

| file | what |
|---|---|
| `analysis/referee_8/lemmaA_synthetic.py`, `.log` | Lemma A stress test, necessity of G2-G5 |
| `analysis/referee_8/ref8_tiles.py` | independent tiles, pattern, odometer, burning, G1-G5, single-tile G5 anatomy |
| `analysis/referee_8/ref8_tiles_300.log`, `_600.log`, `_1500.log` | runs (K, KODO) = (300, 300), (600, 600), (1500, 0); all PASS |
