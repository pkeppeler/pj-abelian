# Referee 10: audit of L23 milestone 1 (Annals Lemma 10.2, proof of Lemma 10.3, errata)

Object: commits 63d911e and bf3f212 (`lines/L23/annals_odo.py`, `annals_web.py` and their logs).
Source: Levine-Pegden-Smart, "The Apollonian structure of integer superharmonic matrices", Ann. of Math. 186 (2017),
arXiv 1309.3267v4 ("Annals"). I read the v4 LaTeX (`gamma.tex`), fetched into a scratch directory outside the repo.
Only short quotes appear below.

Numbering (v4; definitions share the theorem counter). (5.1a)-(5.1e) is my shorthand for the five lines of Lemma 5.1
`e.lattice`: superbasis, induct, flip, matrix, determinant. Def. 9.1 `d.comp`, Def. 9.3 `d.O0` (tile odometer), Lemma 9.6
`l.induct-adjacency`, Lemma 9.8 `l.otile`, Lemma 9.10 `l.hasodom`, Lemma 10.1 `l.periodic`, **Lemma 10.2 `l.web`**,
**Lemma 10.3 `l.interior`**, Remark 10.4, Lemma 10.5 `l.maximal`. L23's "Def. 9.2 unit-odometer value" is Def. 9.3.

Scripts: `analysis/referee_10/`. They import nothing from `lines/L23`.
- `ref10_web.py`: tiles and subtile placements from `analysis/referee_8/ref8_tiles.py`. g_C is computed independently,
  as ceil(q_A + b.x) plus a torus toppling odometer. Slopes, a-vectors, the L/R/S tests and all Lemma 10.2 / 10.3 tests
  are written fresh.
- `ref10_examples.py`: local data at the smallest examples, for the hand checks.
- `ref10_errata.py`: the sec. 5.3 recursion, well-definedness, and the unit odometer.

## Verdicts

| Claim | Verdict |
|---|---|
| (A) Lemma 10.2 is false as stated in its right/subtile half | **CONFIRMED**, by hand (c = 12, and an interior point at c = 28) and by machine (counts identical to L23's) |
| (B)(a) k = 2, same-sign pair called subtile-lattice adjacent | **CONFIRMED** (c = 52, by hand) |
| (B)(b) k = 3, no subtile-lattice-adjacent covering pair at 272 of 1152 points | **CONFIRMED** (c = 28, by hand; count by machine) |
| (B)(c) k = 2 on ∂T_1^+ ∩ ∂T_1^-: covering pairs miss a square | **CONFIRMED** (c = 33, by hand from the owners table; 472 of 824 points by machine) |
| (B) c_4 = 0 sub-case misattributed | **CONFIRMED**, and it is more than cosmetic: c = 28 is a non-Ford circle with c_4 = 0 |
| (C) the statement of Lemma 10.3 holds for c <= 1500 | **CONFIRMED** independently for all 4024 circles with c <= 1500 (see the addendum). I did not audit L23's `annals_odo.py`. |
| (D1) sec. 5.3 base a-vectors misprinted | **CONFIRMED**. The correct base is a(C3,C2) = -1, a(C2,C1) = 1+z+i, a(C1,C3) = -z-i |
| (D2) Def. 9.3 unit odometer value should be Im(z), not Im(z)/2 | **CONFIRMED** |
| (D3) v(C,C') defined only up to sign | **NOT REPRODUCED**: 0 conflicts under the paper's own relations. The sign conflicts appear only if the flip rule (5.1c) is also applied to parent pairs. Harmless either way |

Net effect on the project:
- For general circles, the published proof of the interior Laplacian pattern (Lemma 10.3) is invalid. That proof is
  what gives Lap g_C <= 1 at interior points, i.e. (a1), and it is the pattern used for (a2).
- The statements themselves survive every test I ran.
- I found no other route to Lap g_C <= 1 for general c inside the Annals.

## 1. Definitions, read against the LaTeX (by hand)

- **Vertex sets.** Sec. 9 opens: "we identify a tile T with the vertex set of its footprint graph". From then on,
  T(h), T ∩ T' and N̄(x) ⊆ T(h1) ∪ T(h2) are statements about vertex sets. s_y = {y, y+1, y+i, y+1+i} is a set of
  four vertices.
- **Tile odometer (Def. 9.3).**
  - Base cases: lines, where T_0 is a singleton; and C_0 = (1, 1+2z), where h(0) = h(1) = h(i) = 0 and
    "h(1+i) = Im(z)/2".
  - General case: h_0 = ∪ h_i^±. Here cent(T(h_i^±)) - cent(T(h_0)) = ±(1/2)(v_kj - i v_kj), and either c_i = 0 or
    slope(h_i^±) - slope(h_0) = ±(1/2)(a_kj + i a_kj), over the rotations (i,j,k) of (1,2,3).
  - The h_i^± are the **subodometers**.
- **Left/right-lattice adjacency.** Both are for one circle C_0 with a proper quadruple and c_0 > 0.
  - Left: cent' - cent = ±v_i0 and slope' - slope = ±a_i0, with matching signs.
  - Right: the same with v_0i and a_0i.
- **Subtile-lattice adjacency.** Here h_i is on a parent C_i of C_0, and h_i is "subtile-lattice adjacent to h_0" if
  cent(T(h_i)) - cent(T(h_0)) = i^s (1/2)(v_i0 + v_0i) and slope(h_i) - slope(h_0) = (-i)^s (1/2)(a_i0 + a_0i), for
  one s ∈ {0,1,2,3}.
  - The relation is directional: the parent's odometer is adjacent to the child's.
  - Since |v_ij|^2 = c_i + c_j (proof of Lemma 5.1), an S-pair must satisfy |2Δcent|^2 = 2(c_i + c_0). I use this
    norm test in the hand checks below.
- **Lemma 10.2** (quoted in part). Take compatible tile odometers h^1, h^2 for tangent or identical circles,
  h = h^1 ∪ h^2, and x with "x∈T(h^1)∩T(h^2) and N̄(x)⊆T(h^1)∪T(h^2)".
  - If they are left-lattice adjacent, Δh(x) = 1.
  - If they are right- or subtile-lattice adjacent, "Δh(x)=0 if x∈s_y⊄T(h^1)∪T(h^2) for some y, and Δh(x)=1
    otherwise".
  - Δh(x) depends only on h on N̄(x), so under the hypotheses Δh(x) = Δg_C(x) for the glued global g_C.
- **Readings of "s_y ⊄ T(h1) ∪ T(h2)" tested:**
  - V (literal): a vertex of s_y lies outside the union of the two vertex sets.
  - Q: s_y is a square of neither tile.
  - W: s_y is contained in neither vertex set separately.

  On every pair tested the three readings give identical predictions, so the choice of reading does not matter.
- **How Lemma 10.3's proof uses 10.2.**
  - k = 3: "the two subtiles containing x are subtile-lattice adjacent". Since k = 3, "there exists the square s_y",
    so Δ = 0.
  - k = 2 (not {T_1^+, T_1^-}): the two subtiles are S-adjacent, so Δ = 1. This silently needs the pair to cover all
    four squares at x.
  - k = 2 on ∂T_1^+ ∩ ∂T_1^-: two tiles among S_3^-, Q_3^+, S_2^-, Q_2^+, S_4^+ cover N̄(x). All their pairs except
    {Q_2^+, S_2^-} and {S_3^-, Q_3^+} are S- or R-adjacent, so 10.2 gives Δ = 1. This again needs all four squares
    covered.

## 2. Claim (A): Lemma 10.2 is false

### 2.1 The smallest example, by hand, in the paper's own coordinates (diamond k = 2, C_0 = (12, 7+12i))

L23's circle (12, 17+12i) is the mirror image of this one under x_1 -> 2 - x_1, i.e. w -> 2c - w̄. The machine dump
shows the same four failing corners on both.

- **Data** (Prop. 5.5 `p.diamondlattice` and DIAMOND.md).
  - T_2 = {|x_1| <= 2, 0 <= x_2 <= 4, |x_1| + |x_2 - 2| <= 3}, with centre (0,2).
  - g(x) = |x_1|(|x_1|-1)/2 - floor((x_1-x_2)^2/4) on T_2.
  - C_1 = (1,1+2i), C_2 = (1,1), C_3 = (4,1+4i).
  - v_10 = 3+2i, v_20 = -3+2i, v_30 = -4i. A_C = [[1/3,1/2],[1/2,-1/4]] gives a_i0 = A v_i0 = 2+i, -2i, -2+i,
    as printed.
- **Parent vectors and subtiles.**
  - Solving (5.1a,b): v_13 = 2+i, v_21 = -1+i, v_32 = -1-2i. Their norms are 5, 2, 5 = c_i + c_j, as they should be.
  - Def. 7.1 offsets ±(1/2)(v_kj - i v_kj): T_1^± at ±(-3/2, -1/2), T_2^± at ±(3/2, -1/2), T_3^± at ±(0, 1).
  - So T_3^- = [-1,1]×[0,2] (a 2×2 block), T_2^+ is the unit square with lower-left corner (1,1), and the 12 squares
    tile T_2 exactly.
- **The point x = (1,1).**
  - Squares at x: NE = T_2^+, NW = SW = T_3^-, and SE (lower-left (1,0)) lies outside T_0, since (2,0) ∉ T_2.
  - x ∈ T_3^- ∩ T_2^+.
  - N̄(x) = {(1,1),(2,1),(0,1),(1,2),(1,0)} ⊆ T_3^- ∪ T_2^+.
  - The SE square's vertex (2,0) is in neither tile, so readings V, Q and W all predict **0**.
- **Subtile-lattice adjacency of h(T_2^+) (circle (1,1)) to h(T_3^-) (circle (4,1+4i)).**
  - Δcent = (3/2, 1/2).
  - For the k = 1 diamond: v_20 = -2+i, v_02 = i v_20 = -1-2i, a_20 = -i, a_02 = -1. So (1/2)(v_20+v_02) = (-3-i)/2
    and (1/2)(a_20+a_02) = (-1-i)/2.
  - s = 2 matches the centroids.
  - Slopes from g:
    - g on T_3^- is 0,0,0 / -1,0,0 / -2,-1,0 (rows x_2 = 0, 1, 2), giving slope = 1/2 - i/2.
    - g on T_2^+ is g(1,1)=0, g(2,1)=1, g(1,2)=0, g(2,2)=1, giving slope = 1.
    - Δslope = (1+i)/2 = (-i)^2 (-1-i)/2. **S-adjacent, s = 2.**
  - Both restrictions are tile odometers:
    - g_2|T_3^- = g_1|T_1, the same formula.
    - g_2 on T_3^+ = g_1(x - 2i) + (x_1 - x_2) + 1.
- **Δg(1,1)** = g(2,1)+g(0,1)+g(1,2)+g(1,0) - 4g(1,1) = 1+0+0+0-0 = **1 ≠ 0**.
- **The lemma contradicts itself here, independent of g.** x ∈ ∂T_0, and the SE square belongs to the neighbouring
  translate T_0 + λ. The pair (T_0, T_0+λ) is left-lattice adjacent (proof of Lemma 10.1) and covers N̄(x), so the
  lemma's own L-clause predicts 1 at the same x where its S-clause predicts 0.

### 2.2 Interior example, general circle C_0 = (28, 7+20i)

L23's (28, 49+20i) is the mirror image. I use ref8 coordinates.

- **Setting.** x = (-1,-1) ∈ int T_0, with parents (9,1+6i), (4,1+4i), (1,1).
- **The pair.**
  - p = the level-2 unit piece (1+,2+) (circle (1,1), square with lower-left corner (-1,-1)).
  - q = the level-1 subtile 2- (circle (4,1+4i), squares [-3,-2]×[-2,-1]).
  - 2Δcent = (-1,-1) - (-4,-2) = (3,1) = v_i0 + v_0i, with v_i0 = 2-i for (1,1) as a parent of (4,1+4i).
  - 2Δslope = 2((0,1) - (-1/2,1/2)) = (1,1) = a_i0 + a_0i, with a_i0 = i. **S-adjacent, s = 0.**
- **The hypotheses hold.**
  - N̄(x) = {(-1,-1),(0,-1),(-2,-1),(-1,0),(-1,-2)} ⊆ V(p) ∪ V(q).
  - The SE square (lower-left (-1,-2)) has vertex (0,-2) outside both tiles, so V, Q and W all predict **0**.
- **The true value.** g on the 3×3 block around x (rows top to bottom) is [-1,-1,-1], [-1,-2,-2], [-2,-3,-3], so
  Δg = (-1)+(-3)+(-1)+(-2) - 4(-2) = **1**.
- **This does not contradict Lemma 10.3.** x is a k = 2 point, where 10.3 says 1. The level-1 pair (1+, 2-) is
  S-adjacent, covers all four squares, and correctly predicts 1. It is Lemma 10.2 that is wrong for the finer pair.

### 2.3 Machine

`ref10_web.py`, levels 0-2, all 498 circles with c <= 300. Pairs are tested at every vertex of foot(T_0).

| | L | R | S |
|---|---|---|---|
| tested | 54000 | 2888 | 29440 |
| prediction != Δg | 0 | 0 | **10376** |

- Of the S failures, 3344 are at interior points of non-Ford, non-diamond tiles (496 at levels 1-2, 2848 at levels
  2-2). Another 6256 are on ∂T_0 (304 at diamond tiles, 5952 at general tiles), and the remaining 776 are interior
  points of Ford or diamond tiles.
- Every one of these counts equals L23's. My tile builder and my g are different code from L23's.
- At depth 3 (c <= 150): 6896 S failures out of 16400, no L or R failure, no Lemma 10.2* failure.
- All three readings give identical counts.
- Pairs of two unit circles count as R or L only if the definitions are extended to c = 1 through the semi-proper
  quadruple. Those pairs are reported separately ('R1'): the R1 clause fails 40 times out of 40, e.g. c = 12,
  Lap = -1.

**Where the published proof breaks.** In the R/S induction, h^1 is replaced by its subodometer h' covering
s_{x-1-i}. Lemma 9.6 allows (h', h^2) to be left-lattice adjacent, and the L clause ignores uncovered squares. At
c = 12, x = (1,-1) (ref8 coordinates), the step lands on two diagonal unit squares, which the dump classifies as L
(extended definitions), giving 1. So the proof's parenthetical claim, quoted below, is false.

> "the condition on s_y which determines whether Δh(x) is 0 or 1 is unchanged with the inductive step"

The R/S base case ("both tile odometers for a circle of curvature 1") is also vacuous as defined:
- S-adjacency needs one circle to be a parent of the other.
- R-adjacency needs a proper quadruple, which unit circles do not have.
- Under the natural extension to c = 1, the base case is false (the R1 failures above).

## 3. Claim (B): the proof of Lemma 10.3

Counts are over non-Ford, non-diamond circles with c <= 300 (`ref10_web_300.log`).

- **(a) k = 2, same-sign subtiles: CONFIRMED.** 1072 of 1072 such points have a pair that is not S-adjacent (nor L
  or R).
  - Smallest case: c = 52, w = 7+28i (mirror of L23's 97+28i), x = (-2,0). The subtiles are 1- (circle (16,1+8i))
    and 2- (circle (9,1+6i)), and (9,1+6i) is a parent of (16,1+8i).
  - By hand: 2Δcent = (-5,-3) - (-2,4) = (-3,-7), whose norm is 58. An S-pair needs 2(16+9) = 50, so no s works.
  - Severity: the step is wrong as written. At this point a level-2 R-pair, (1-,1-) with (2-) (both on circle
    (9,1+6i)), covers all four squares and gives 1 through Lemma 10.2*, so this gap looks repairable one level down.
- **(b) k = 3: CONFIRMED.** At 272 of 1152 points, no pair among the three subtiles both covers N̄(x) and is
  S-adjacent.
  - Smallest case: c = 28, x = (-1,0). The owners are NE = NW = 1-, SW = 2-, SE = 1+. The only covering pairs are
    (1+,1-) and (1-,2-).
  - (1+,1-) is a same-index pair, which the paper itself treats separately.
  - (1-,2-) has 2Δcent = (-4,-2) - (-1,3) = (-3,-5), norm 34. An S-pair needs 2(9+4) = 26. Not S.
  - The true value is Δg = 0, consistent with the statement.
  - The proof's "the two subtiles containing x" also miscounts: at k = 3 there are three subtiles.
- **(c) k = 2 on ∂T_1^+ ∩ ∂T_1^-: CONFIRMED.** At 472 of 824 points, no R- or S-pair of double-decomposition pieces
  covers N̄(x) and all four squares.
  - Smallest case: c = 33, w = 17+30i (L23's 49+36i rotated by 180°), x = (1,0).
  - Owners: NE = SE = (1+,1+) (circle (4,1+4i)); NW = the overlap piece (1+,2-) = (1-,2+) (circle (1,1+2i)); SW =
    (1-,3-) (circle (1,1)). Only one piece covers NE and SE, and no single piece covers both NW and SW, so no pair
    covers all four squares. This needs no arithmetic.
  - The covering pairs that exist are S-adjacent and leave SW or NW uncovered, so Lemma 10.2 as stated gives 0.
  - The true value is Δg = 1: the 3×3 block is [3,5,7], [1,2,4], [-2,-1,0], giving 5-1+1+4-8 = 1.
  - So the cited lemma gives the wrong value, and Lemma 10.2* does not apply at this depth.
- **c_4 = 0 sub-case: CONFIRMED.**
  - The k = 2 paragraph says the bad pairs need "c_i=0 for some i∈{3,4}, in which case C_0 is a Ford circle".
  - If c_4 = 0, the Soddy precursor C_4 is a line tangent to C_1, C_2 and C_3, so C_1 is Ford, while C_0 in general is
    not. Examples: c = 12 (diamond) and c = 28 = 2(1+4+9) (Ford parents q = 1, 2, 3). c = 28 is a general circle,
    so sec. 4 does not cover it.
  - The centre paragraph does say "C_1 = C_pq is a Ford circle", but no argument is given for non-centre k = 2
    points with c_4 = 0.
  - Severity: low-moderate (a missing argument, not a false statement).
- **Also checked, minor.** The claim that (h_i^±, h_j^∓), i ≠ j, are always S-adjacent holds at all 2184
  intersecting pairs where one circle is a parent of the other. It fails at 44 pairs where neither circle is (two
  unit-circle parents: c = 4 and the diamonds), which are degenerate cases treated in sec. 4.

## 4. Claim (C): the statement of Lemma 10.3, and Def. 9.3 in the actual odometer

`ref10_web.py K -1` checks each circle as follows:
- my toppled g has Lap g = the Lemma 10.3 recursion pattern up to translation;
- Lap g <= 1;
- every non-degenerate subodometer g|T_i^± is a translation (affine difference, integer gradient) of the parent's own
  toppled odometer;
- every unit subodometer has twist Im(z);
- the Def. 9.3 slope rule holds, with a_kj = (w_k+w_j)/(2v_kj).

Results:
- **c <= 600:** 1228 of 1228 circles match. 5508 subodometer translations, 6652 slope rules and 1144 unit twists, with
  0 failures. So for these circles the toppled g is a tile odometer in the sense of Def. 9.3 and the statement of
  Lemma 10.3 holds.
- **c <= 300:** the 7812 points with k >= 2 are also checked directly against 3 - k - 1[cent]: 0 failures.
- c <= 1500: see the end of this file.

## 5. Claim (D): errata

1. **Sec. 5.3 base a-vectors.** The printed values are a(C3,C2) = 1, a(C2,C1) = z, a(C1,C3) = -1-z.
   - Run through the paper's own successor rule, they violate (5.1d) 2v_kj a_kj = w_k + w_j 1472 times and
     a_i0 = A_{C0} v_i0 1494 times (c <= 300). They also break the paper's "immediate" well-definedness remark: the
     successor of base(z) gives a(C2,C0) = z+i, but base(z-i) says z-i.
   - The correct base, forced by (5.1d) and (5.1a), is **a(C3,C2) = -1, a(C2,C1) = 1+z+i, a(C1,C3) = -z-i**. With it,
     all relations and well-definedness hold.
   - Severity: moderate misprint. Prop. 5.5's diamond vectors are correct (checked by hand against A_C at k = 2). I did
     not check the Ford list in Prop. 5.4 by hand.
2. **Def. 9.3, unit odometer.** The mixed difference of the base odometer must equal the off-diagonal entry of
   A_C = Im(z), because the circle (1, 1+2z) has centre 1+2z.
   - Im(z)/2 is not even an integer when Im z is odd.
   - Checked by hand: on T_1^- at c = 12, the twist is 1 = Im(i).
   - Checked by machine: 1144 unit subodometers have twist = Im z, and the printed value matches only when Im z = 0.
   - Severity: low (typo).
3. **v(C,C') up to sign.** Using only the paper's relations, I collected every value assigned to every ordered
   tangent pair: parent pairs from every quadruple, v_i0 by (5.1b), and v_0i = i v_i0 by (5.1c). There were **0
   conflicts** for c <= 300, line pairs included.
   - Applying the flip v(Y,X) = i v(X,Y) also to parent pairs, in both orders, creates 497 sign-only conflicts (94
     with a line).
   - L23's collector (`annals_web.py` `collect_vectors`) does apply the flip to parent pairs, which is the likely
     source of its WELLDEF list. I did not trace it in detail.
   - The adjacency definitions are invariant under (v,a) -> (-v,-a), so this is immaterial in any case.

## 6. What survives

- **Lemma 10.2, left-lattice half:**
  - Machine: 0 failures (54000 tests at c <= 300, depth 2; 17920 at c <= 150, depth 3).
  - Proof (via Lemma 9.8 and a hand-checked base): not audited here.
- **Lemma 10.2, right-lattice clause:** 0 failures (2888 + 1760 tests). Only the subtile clause and the unit
  extension fail.
- **"Lemma 10.2\*"** (an L/R/S pair covering N̄(x) and all four squares at x gives Δ = 1; L always gives 1): 0
  failures (13064 tests at c <= 300, 3896 at depth 3). Unproved.
- **Lemma 10.3, the statement:** holds for c <= 600 (independent), and for c <= 1500 (L23, plus my run below).
- **Lap g_C <= 1 for general c, i.e. (a1).** I found no valid published proof inside the Annals.
  - The only route the paper gives for interior points is Lemma 10.3. Points with k <= 1 reduce to subtiles by
    Def. 9.3.
  - The proof of 10.3 fails at k = 3, at same-sign k = 2, and at k = 2 on ∂T_1^±. Those are exactly the cases where
    the values 0 and 1 have to be justified.
  - The web value 1 rests on the L-half of 10.2, which is not refuted.
  - Sec. 4 covers only the Ford and diamond families. The appendix and the supplementary Matlab code are computation
    (c <= 100).
  - So (a1) for general circles is a true statement, certified by computation for c <= 1500, but its published
    proof has a hole.
  - I did not survey later literature (e.g. Pegden-Smart, or Bou-Rabee's F-lattice paper) for an independent
    existence proof on Z^2. That remains open.
- **Existence of tile odometers (Lemma 9.10):** does not depend on 10.2/10.3, and I did not audit it. My Def. 9.3
  checks confirm its conclusion computationally to c <= 600.

## 7. Hand versus machine, and what I could not verify

- **By hand:**
  - all sec. 1 definitions against the LaTeX;
  - the c = 12 example end to end from the closed form, including the S-adjacency and the L-clause contradiction;
  - the c = 28 interior example (adjacency arithmetic and Δg from the printed 3×3 block);
  - (B)(a) and (b) by the norm test, and (B)(c) from the owners table;
  - the c_4 = 0 logic;
  - errata 1 and 2 (base algebra and A_12).
- **By machine:** all counts; the centroid and slope data used in the hand checks (from the tile placements and the
  toppled g); (C); and erratum 3.
- **Not verified:**
  - the proofs of the L-half of Lemma 10.2, Lemma 9.8 and Lemma 9.10;
  - L23's `annals_odo.py` itself (I used my own odometer, not their construction);
  - whether a deeper-level pair always rescues the (B)(a) and (c) cases;
  - literature outside the Annals.
- **Tile builder.** The tiles come from `ref8_tiles.py` (Def. 7.1, refereed as referee 8), not from an independent
  builder of mine. Agreement with L23's counts, whose tiles come from a different builder, is the cross-check.

## Addendum: c <= 1500 run

`ref10_web.py 1500 -1` (`ref10_web_1500_stmt.log`, 11.5 min) passed, with 0 failures.
- 4024 of 4024 circles: the toppled odometer matches the Lemma 10.3 pattern, and Lap g <= 1.
- 19484 subodometers are translations of the parent's own odometer.
- 22348 Def. 9.3 slope rules hold.
- 2864 unit subodometers have twist Im(z).

So (C) is **CONFIRMED independently for all c <= 1500**. This replaces the "c <= 600" caveats in secs. 4 and 6.
