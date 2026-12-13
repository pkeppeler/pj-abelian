# L27: CH, the chain statement behind SG (COMPARE.md sec. 9.1)

**CH(T, x, S, y).** T is a level-0 tile, x ∈ ∂T, S is a subtile of T owning at least one of T's squares at x, and
y ∈ N(x) \ T(T). Then there is a chain (pieces of T and its six neighbours, one circle, one global extension) with:
- a member P1 in S's hierarchy with x ∈ T(P1);
- a member P2 with y ∈ T(P2);
- N_{S→P1}(x, y) = 0.

By Lemma 10.1 equivariance, take T = T0. Generic C0 only, as in COMPARE.md.

Labels: [proved], [cited] (Annals, or a statement proved in L25's CHAINS.md modulo cited Annals inputs), [cert]
(script, range, log), [open]. Certificate: `ch_check.py K` (log `ch_check_300.log`). It follows the proof below case
by case and asserts each claimed property on the actual pieces. It reuses L24's builders through
`boundary_check.py`, not L26's `cmp_sgm.py`.

## 0. Result

**Theorem.** CH holds at every SG configuration of a generic tile, given:
- (LS) L25's Lemma S at two-tile points with c_i > 1 [cited/proved in CHAINS.md 4.2, from Annals 8.1, 8.2, 9.7, 9.8,
  Thm 7.4];
- (END) the endpoint analysis in the proof of CHAINS.md 4.4, at triple points [same inputs]. It is applied here to
  every pair of the touching triple with c_i > 1, not only the pair containing the two-square tile; the argument
  does not use which member owns two squares;
- (PA) interior boundary-string tiles are iterated subtiles of their tile [cited: remark after Annals 8.1; L23
  proves it given 8.1's concatenation, which L23 + L27 STRINGS.md now prove];
- (U') L25's unit-direction staircase statement [conjecture in CHAINS.md 4.3; cert to c = 1500];
- (N0) the Ford count along S's tower down to the chain member is 0 [cert only; sec. 3].

The case analysis (sec. 2) is [proved] and complete. **The genuinely open inputs are (U') and (N0).** Everything else
is a cited Annals statement already in L25's input list. Lemma 9.6 is not used anywhere, so the Ford failure of 9.6
does not matter here.

**[cert]** `ch_check.py 300`: all 15,072 SG configurations of generic C0 <= 300 and all 20,624 (configuration, exit)
pairs, following the proof below. 0 failures.

## 1. Two facts used in every case

**(H) P1 is in S's hierarchy [proved, given (PA)].**
- Let s be a square of S at x, and P a piece of T owning s. The path T → S' → ... → P in T's hierarchy starts with a
  subtile S' owning s.
- The only subtiles of T that share squares are T_1^±, and their common squares lie in Q = T_1^+ ∩ T_1^-, with
  foot(Q) ⊂ int T (L21 Mass Lemma step 4, refereed R12).
- x ∈ ∂T, so s ∉ Q, and S is the only subtile owning s. Hence S' = S.

**(SIDE) [proved].** A tile of a parent tiling owning a square of T at x is a piece of T, not of a neighbour. Pieces
are subsets of their level-0 tile, and level-0 tiles do not overlap. Likewise for squares of a neighbour.

**Exits.** y ∈ N(x) \ T(T) means neither square along the edge xy is in T. So both are in other level-0 tiles, and y
is a vertex of each of them. T owns 1, 2 or 3 squares at x; with 3 there is no exit, and with 4, x ∉ ∂T.

## 2. The case analysis [proved, given the inputs]

The level-0 tiles at x are T and either one neighbour T' = T + v_i0 (two-tile point, direction i) or two neighbours
(triple point; no vertex lies in four tiles, T3 [cited]). A generic circle has at most one unit parent and no line
parent.

### 2.1 Two-tile point, c_i > 1
By (LS), every C_i-tile of the string tiling owning a square at x is an interior string tile, and all of them form one
L\*-class, i.e. one chain (CHAINS.md Lemma C0).
- Take s ∈ S at x, and P1 the C_i-tile owning s. By (SIDE) and (PA), P1 is an iterated subtile of T, and by (H) it is
  in S's hierarchy.
- y is a vertex of an outside square s', owned by a C_i-tile P2 in the same class.
- x ∈ T(P1), since P1 owns a square at x.

### 2.2 Two-tile point, c_i = 1
The two T|T' edges at x lie on the seam path π. T owns 1 or 2 squares (with 3 there is no exit).
- **T owns 2 (2-2):** the π-edges at x are opposite, so all four squares border π.
- **T owns 1 (1-3):** the π-edges are the two sides of T's square s0, so the bordering squares are s0 and its two
  edge-neighbours. The exits are the vertices across the two non-π edges, and each is a vertex of one of those
  edge-neighbours.

By (U'), the unit squares bordering π are unit pieces of C_i, pairwise L\*. So the chain contains P1 = the unit piece
of a square of S at x (by (SIDE) and (H) it is in S's hierarchy), and a P2 containing y.

### 2.3 Triple point
The tiles are T, N1, N2, and each pair is touching with its own direction (T3). By (END), for a pair (T, N) of
direction i with c_i > 1:
- exactly three C_i-tiles own squares at x: R^∓, which owns the third tile's squares, U, which owns T's squares, and
  V, which owns N's squares;
- (U, V) is a touching cross pair of interior string tiles, left-lattice adjacent (Annals 9.8's proof), hence a chain.

U is in S's hierarchy by (SIDE), (PA) and (H).

**T owns 2 squares (one exit y, between N1's and N2's squares).** At least one of (T, N1), (T, N2) has c_i > 1. y is a
vertex of both outside squares, so the chain {U, V} of that direction contains y.

**T owns 1 square s0; N_a owns 2, N_b owns 1.** The exits are:
- y1, on the edge between N_a's two squares;
- y2, on the edge between N_a's and N_b's squares.

Cover them as follows:
- **(T, N_a) with c > 1:** the chain {U, V} has V owning both of N_a's squares, so it contains y1 and y2.
- **(T, N_a) with c = 1:** then (T, N_b) has c > 1.
  - y1 comes from (U') on π(T, N_a): s0 and N_a's square adjacent to s0 border π, they are L\* unit pieces, and y1 is
    a vertex of that square.
  - y2 comes from the (T, N_b) chain {U, V}: y2 is a vertex of N_b's square.

  These are two different chains, so in this case CH holds per exit only. These are the 360 corners of COMPARE.md 9.3
  without a common chain. The certificate finds exactly 360 such exits.

In every case P1 is the C_i piece owning a square of S at x. CH holds once N_{S→P1}(x, y) = 0 is known (sec. 3). ∎

**Case counts (certificate, c <= 300, (configuration, exit) pairs):**

| case | c_i of the direction used | count |
|---|---|---|
| two-tile, T owns 2 | > 1 | 6,600 |
| two-tile, T owns 2 | = 1 (U') | 2,344 |
| two-tile, T owns 1 | > 1 | 5,888 |
| two-tile, T owns 1 | = 1 (U') | 2,912 |
| triple, T owns 2 | > 1 | 576 |
| triple, T owns 1, exit inside N_a's pair, via (T, N_a) | > 1 | 792 |
| triple, T owns 1, exit inside N_a's pair, via (T, N_a) | = 1 (U') | 360 |
| triple, T owns 1, exit between N_a and N_b | > 1, via (T, N_b) or (T, N_a) | 792 + 360 |

The certificate tries the directions in order of decreasing c_i. The table groups its records by the case of the
proof; the log gives the raw keys.

## 3. The open item (N0): the Ford count

N_{S→P1}(x, y) counts levels Q, strictly above P1 on S's tower, that are Ford tiles whose squares at x lie in two
subtiles of the same sign. CH needs it to be 0, because at such a level FD-SG gives 1, not 0.

**It is not vacuous** (`ch_check.py 300`, N0 audit; counts are (configuration, exit) pairs):
- some Ford level lies above P1 in 3,044 of the 20,624 pairs;
- in 1,184 of them a Ford level is split at x (two subtiles own its squares at x);
- the split is always of opposite sign (N = 0 in all 20,624).

**What a proof needs.** Let Q be a Ford tile above P1, split at x into subtiles E ∋ P1 and E'.
- In the c_i > 1 cases, the C_i-tile owning the E'-square at x is in the same chain as P1, and lies inside E'.
- So C_i appears in the hierarchies of both E and E'. Their circles are the Farey parents p1/q1 and p2/q2 of Q's
  circle p/q (Lemma 4.1 layout).
- Hence C_i is a common Stern-Brocot ancestor of two Farey neighbours (or a unit).
- FD-SG's table puts the same-sign seam ends at the bottom and top sides of Q ((q1, 0) and (q2, q)) and the
  opposite-sign ones at the left and right sides.

So (N0) should follow from showing that the sides of a Ford piece where a parent-string chain crosses its seam are
the left and right sides, an orientation statement. This matches L21's finding that orientation classes decide the
unit-level differences. I have not proved it. [open; cert c <= 300]

## 4. Relation to (M), K2 and JC

- CH uses the same three Annals mechanisms as L25's proof of (M): Lemma S, the triple-point endpoint, and the unit
  staircase (U'). Two differences:
  - CH needs only x and the exit covered, which is why the c_i = 1, 1-3 case works via (U') where (U) fails;
  - CH needs a member in S's tower, which (H) and (PA) supply.
- **JC (junctions).** JC is about interior points of T (junctions), not ∂T, so Lemma S does not apply in C0's world.
  But by BOUNDARY.md sec. 3 [cert], in A's own world (the tiling of A's circle) a junction is an ordinary two-tile
  arc point between A's tile and one neighbour N. Lemma S applied in A's world gives a chain covering all four squares
  at x **of A's world**, not of C0's. JC needs pieces of C0's world (B or C's hierarchy). So this argument does not
  give JC directly. A JC proof could compare A's world with C0's world along that arc (BOUNDARY.md (A2')). Not done.
  [open]

## 5. Files

| file | content |
|---|---|
| `ch_check.py` | certificate following secs. 1-3 |
| `ch_check_300.log` | c <= 300: 20,624 (configuration, exit) pairs, 0 failures; N0 audit |

## 6. The slope half: what the L\* relations rest on (orchestrator item 2)

In every case of sec. 2 the chain members are C_i boundary-string tiles (C_i a parent of C0) of T and of the
neighbour. They are related in two ways:
- **(a) consecutive tiles of one string:** left-lattice adjacent by Lemma 9.7 (string offsets and slopes; L23 proved
  the decomposition symbolically for i = 1, 2, 3, REPORT 9.4);
- **(b) touching cross pairs (R^l, S^m)**, one tile in each string: left-lattice adjacent by the slope telescoping in
  the body of Lemma 9.8. This is L23's (S3), "checked line by line, correct given Lemma 9.7" (REPORT 3.3).

So the "slope half of 9.6 for boundary pairs" is (S3), not Lemma 9.6. Neither (a) nor (b) uses 9.6: they use 9.7, the
concatenation of 8.1 (now proved), and Lemma 5.1. The Ford failure of 9.6 (L25, L23 10.10) does not enter.

**The one identity (S3) needs [proved, from Lemma 5.1].** Telescope the slopes along each string from its end tile,
using (a). Each step changes the slope by A_{C_i} times the step in centroid. Then for a cross pair:

    slope(S^m) - slope(R^l) - A_{C_i}(cent S^m - cent R^l) = [slope(R^+) - slope(R^-)] - A_{C_i}(cent R^+ - cent R^-).

So all cross pairs are L\* iff the two end tiles are. By Lemma 9.7, with L23's typo fix,
cent(R^±) = cent(T0) + (v_i0 ± v_0i)/2 and slope(R^±) = slope(T0) + (a_i0 ± a_0i)/2. So the right side vanishes iff

    (E)  a_0i = A_{C_i} v_0i,   with v_0i = i v_i0 and a_0i = -i a_i0.

*Proof of (E).* Write A_C v = (v/c + (w/c) v̄)/2 in complex form. This is Annals' A_C: compare real and imaginary
parts with the matrix ((1/c + x1)/2, x2/2; x2/2, (1/c - x1)/2), x = w/c. Since a_i0 = A_{C0} v_i0 (Lemma 10.1 /
e.ai0vi0), write v = v_i0. Then (E) reads

    i (v/c_i - (w_i/c_i) v̄)/2 = -i (v/c0 + (w0/c0) v̄)/2
    ⟺ v (c0 + c_i) = v̄ (w_i c0 - w0 c_i)        (multiply by c0 c_i).

Lemma 5.1 gives |v|^2 = c0 + c_i and v^2 = w_i c0 - w0 c_i. So v̄ (w_i c0 - w0 c_i) = v̄ v^2 = |v|^2 v = (c0 + c_i) v. ∎

[cert] `endpoint_check.py 1500` (log `endpoint_check_1500.log`) checks all three identities on all 11,174
(quadruple, circle parent) pairs to c = 1500. The sign convention a_0i = -i a_i0 is the one these data fix. It is
consistent with Lemma 5.1(d) fixing (v, a) only up to a common sign.

**What is left for a fully written (S3).** The telescoping argument above, written against the exact 9.7 offsets of
both strings: ℛ in T0, and 𝒮 in T0' = T0 + v_i0, whose offsets come from T0's by Lemma 10.1. That is the content of
Annals' 9.8 body, which L23 checked line by line. With (E) proved, I see no remaining gap in it.

**Status update for sec. 0.**
- The L\* relations CH uses rest on 9.7 [proved symbolically, L23], 8.1 [proved], Lemma 5.1 [cited, L23-checked] and
  (E) [proved here], through the 9.8 telescoping [cited, L23 line-checked].
- 9.6 is not used.
- The open inputs of CH are still only (U') and (N0).

## 7. (N0) proved

**Theorem (N0) [proved, given (LS)/(END)/(U') as in sec. 0, FD-ID (L23 11.26; referee R27 in progress, items 1-2 PASS WITH FIX) and Lemma 4.1 [cited], and L24's sec.-9 reading of
the FD-SG table].** In every case of sec. 2, N_{S→P1}(x, y) = 0.

### 7.1 Reduction to Ford tiles
Suppose a level Q (S ⊇ Q ⊋ P1) is a Ford tile whose squares at x lie in two subtiles E ∋ P1 and E'. Then:
- **T owns exactly two squares at x.** Q ⊆ T owns >= 2 squares at x, and T owns at most 2 when an exit exists.
  So we are in case 2.1 or 2.2 with T owning 2 (2-2), or in 2.3 with T owning 2.
- **Triple point, T owns 2: impossible.** By (END) one string tile U = P1 owns both of T's squares at x. Q ⊋ U then
  has both squares inside the subtile containing U, so Q is not split at x.
- **2-2 two-tile point.** Both of T's squares s ∈ E and s' ∈ E' at x are owned by members R = P1 and R' of the same
  L\*-class (Lemma S for c_i > 1; (U') for c_i = 1, since in the 2-2 case all four squares border π).
  - R' lies in E''s hierarchy. The tower of pieces owning s' is a nested chain through S (by (H)), Q and E'. Pieces
    of T at a vertex of ∂T never share squares there (overlaps are interior), so the chain is unique.
  - R' cannot contain Q: then R' ⊋ R with the same circle, impossible, since a proper sub-piece has strictly smaller
    curvature.
  - So R ⊆ E and R' ⊆ E' are L\*-related pieces of the same circle, owning Q's two squares at x.

So (N0) follows from:

**Lemma N0-Ford.** Let Q be a Ford tile and x a same-sign seam end of Q. Let R be a piece in the hierarchy of one of
the two subtiles owning Q's squares at x, owning that subtile's square at x, and R' the same for the other subtile.
Then R and R' are not L\*-related.

### 7.2 Proof of N0-Ford
Work in the sec. 4 normalisation (FD-ID, L23 REPORT 11.26 [proved; referee R27 in progress, items 1-2 PASS WITH FIX]). The
sec. 9 placement differs from it, up to a grid rotation R, by a harmonic quadratic with Hessian H and affine terms.
This is not a lattice symmetry, and not merely affine (corrected after R27, docs/referee_28.md sec. 1). The step
"preserves L\* and maps the tile to [0, q]^2" needs (R, H) to be common to C and its whole Def. 9.3 hierarchy, units
included. 11.26 states this (R27 FIX 1). Under it, the frame change maps L\*-related pairs to L\*-related pairs, and
the tile to [0, q]^2.
- Q = [0, q]^2 for the Ford circle p/q, q >= 2, p1 q - q1 p = 1, p2 q - q2 p = -1, q = q1 + q2.
- Subtiles (Lemma 4.1): E1 = [0, q1]^2 and E2 = [q2, q]^2 of circle p1/q1; E3 = [q1, q] × [0, q2] and
  E4 = [0, q2] × [q1, q] of circle p2/q2.
- L24 (LAP 8.5, sec.-9 reading of FD-SG, [cert] `fdtable.py 400`): the same-sign seam ends are (q1, 0) [E1|E3] and
  (q2, q) [E4|E2], on the bottom and top sides.

**Fact 1 (corner towers are anchored squares) [proved from Lemma 4.1].** Every Ford piece is a square [a, a+b]^2 of
its circle's denominator b. Units have b = 1. In the layout above, the square of [0, b]^2 at its bottom-right corner
lies in E3 = [b1, b] × [0, b2], which is anchored at (b, 0). The square at its bottom-left corner lies in
E1 = [0, b1]^2, anchored at (0, 0). Top corners are the same, with E2 and E4. By induction, the pieces owning a
corner square of a Ford piece are squares sharing that corner.

**Fact 1' (side points split once, then follow Fact 1) [proved from Lemma 4.1, induction on q; cert
`fact1_check.py`].** Let F = [0, q]^2 be a Ford piece and x a point of ∂F that is not a corner, so F owns exactly
two squares at x. Follow the pieces of F's hierarchy owning those squares. At each level, either:
- one child owns both, and x is again a non-corner boundary point of it; or
- the two squares lie in two children, and x is a corner of both (a seam end of that level).

After the split, each square's tower is a corner tower, so Fact 1 applies.

*Proof.* Induction on q. For q = 1 there are no side points, since a unit square has only corners. Let q >= 2 and
take x on the bottom side, x = (a, 0) with 0 < a < q; the other sides are the same after the half-turn and quarter
turns of the layout.
- Along the bottom side, Lemma 4.1's children are E1 = [0, q1]^2 for 0 <= a1 <= q1 and E3 = [q1, q] × [0, q2] for
  q1 <= a1 <= q.
- Their overlaps lie inside [1, q-1]^2, so each bottom square has exactly one owner. The squares at x are
  [a-1, a] × [0, 1] and [a, a+1] × [0, 1].
- If a < q1, both lie in E1, and x = (a, 0) with 0 < a < q1 is a non-corner bottom point of E1. Apply induction in
  E1, a Ford square of side q1 < q.
- If a > q1, both lie in E3, and x is the non-corner bottom point (a - q1, 0) of E3 in its own frame. Apply induction
  (side q2 < q).
- If a = q1, the left square is in E1, of which x is the bottom-right corner, and the right square is in E3, of which
  x is the bottom-left corner. That is the split, and Fact 1 continues each tower.
- The other sides are the same: left side, E1 below (0, q1) and E4 above; top, E4 left of (q2, q) and E2 right;
  right side, E3 below (q, q2) and E2 above. ∎

The sec. 9 placement differs from this frame by FD-ID's change (L23 11.26: up to a grid rotation R, a harmonic
quadratic with Hessian H and affine terms; not a lattice symmetry). With (R, H) common to C and its whole Def. 9.3
hierarchy, units included (11.26, R27 FIX 1), the rotation R preserves squares, corners and sides, and the odometer
terms do not affect them. So the statement is frame-free. That is the form `fact1_check.py` checks.

**Consequence for the c4 = 0 centre of (EF) [proved given CT and Fact 1'; cert].** At the centre, CT runs down to a
Ford piece owning two squares at x. By Fact 1' that piece's tower splits exactly once, at the level where x is a seam
end, and then continues as two anchored corner towers (Fact 1). `fact1_check.py 300` checks all 52 c4 = 0 centres
of generic C0 <= 300 (log `fact1_check_300.log`). Along every tower at x (208 towers, 104 distinct Ford pieces), the
first Ford piece owns two squares at x and splits immediately, and every level below follows Fact 1.

These 104 first Ford pieces correspond to L21's 104 centre witnesses (52 centres × 2 choices of A). I enumerated them
with my own builders, not with L21's script.

The full certificate (a) checks Facts 1 and 1' at every boundary vertex of every Ford tile with c <= 300:
- 9,072 vertices, PASS;
- level steps: 27,648 side → side, 8,312 side → split, 13,616 corner → anchored.

**Fact 2 (Ford lattices) [proved from Lemma 4.1's translation rules].** Λ_{a/b} is generated by (0, b) and (b, b1),
with 1 <= b1 <= b - 1 when b >= 2. The rules (0, ±b), (b, b1), (-b, b2) give it, and the determinant is b^2 = c. So
(b, 0) ∉ Λ_{a/b} for b >= 2: b | b1 is impossible.

**Fact 3 (rows of g) [proved from Lemma 4.1].** On the outer layers g_Q = ⌈p x1 x2 / q⌉. So:
- g_Q = 0 on the bottom row x2 = 0;
- g_Q = p x1 on the top row x2 = q.

Both are affine in x1, so their second difference in x1 is 0.

**Fact 4 (unit pieces of Ford tiles) [proved from sec. 4].** The unit (q = 1) odometer is
g_{p,1} = x1(x1 - 1)/2 + p x1 x2, so every unit piece of a Ford tile has Hessian [[1, p'], [p', 0]], with H_11 = 1. This unit orientation, (A_U)_11 = 1 in the sec. 4 frame, is load-bearing here. Referee R13 flags it independently as
R13-4. The r = 1 step below uses it and nothing else about units.

*Proof of the lemma at (q1, 0)* (the top end (q2, q) is the same, with rows x2 = q, q - 1).
- Let R ⊆ E1 own [q1 - 1, q1] × [0, 1], and R' ⊆ E3 own [q1, q1 + 1] × [0, 1], both of one circle C' with
  denominator r.
- By Fact 1, R = [q1 - r, q1] × [0, r] and R' = [q1, q1 + r] × [0, r]. So cent R' - cent R = (r, 0).
- **r >= 2:** (r, 0) ∉ Λ_{C'} (Fact 2), so they are not L\*.
- **r = 1:** suppose they are L\*. Then G_R = G_{R'} =: G' (CHAINS.md Lemma C0). G' agrees with g_Q on both squares,
  in particular at (q1 - 1, 0), (q1, 0), (q1 + 1, 0). Its second difference in x1 there is H_11 = 1 (Fact 4), while
  g_Q's is 0 (Fact 3). Contradiction. ∎

At the opposite-sign ends (0, q1) and (q, q2), the shift is (0, r) ∈ Λ, and the unit obstruction concerns H_22 = 0,
which the zero column of g_Q does not contradict. So L\* pairs can exist there, and they do (`n0_ford.py`: 176 of 180
opposite-sign ends to c = 150).

### 7.3 Certificates
- `n0_ford.py K` checks N0-Ford directly on the sec. 9 hierarchy of every Ford tile: all pairs (R, R') at every
  two-subtile seam end. Results:
  - c <= 150: same-sign ends 180, no L\* pair at any of them.
  - c <= 400 (log `n0_ford_400.log`): 508 same-sign ends, no L* pair; 508 opposite-sign ends, an L* pair at 504.
- `ch_check.py 600` (log `ch_check_600.log`): all 84,112 (configuration, exit) pairs to c = 600 PASS, N = 0 throughout.
- `ch_check.py`: N = 0 at all 20,624 (configuration, exit) pairs to c = 300, of which 1,184 have a split Ford level
  above P1, always opposite-sign.

**Updated status of CH.** CH ⟸ (LS), (END), (PA), (U'), with the slope relations from 9.7 and (S3) (sec. 6) and the
Ford input of 7.2. (N0) is no longer open. **The only open input of CH is (U')** (L25's).

**Does N0-Ford help (U')?** Partly. The same mechanism (unit Hessian diag(1, 0) against an affine row or column of
g) decides which pairs of adjacent unit pieces can be L\* inside Ford pieces. (U') is about unit squares along a seam
of the C0 tiling in a unit direction, which is a different setting (generic tiles, unit parent). I don't see a
direct transfer. [no claim]

## 8. Independent cross-check by L21 (JC.md secs. 2.8, 2.10, commit 632cdc2 on claude/line-L21-chains)

L21 reports [cert, c <= 300, generic], using `boundary_check.py`'s builders read-only:
- **Triple point, T owns 1, exit y1.** A split child of N_a is always a chain partner (1,152 of 1,152). "Only the
  split child works" holds exactly when (T, N_a) is the unit direction, on the same set of exits: 360 of 360,
  792 of 792, 0 off-diagonal. So my (U') case of sec. 2.3 is the split-child pair, and in the 792 c > 1 cases my
  (END) cross pair is a second chain.
- **Two-tile, unit direction.** In the 1-3 case a split child works at all 2,912 exits. In the 2-2 case some split
  child works for every subtile, at all 2,344 exits. The non-unit split child never works.

So all of the load that (U') carries in CH is split-child pairs. This is the same shape as L21's junction statement
(UA). At these points the split child is a unit, so this restates (U') rather than weakening it.

## 9. Update: (U') (UPRIME.md)
(U') is now proved in UPRIME.md from the face walk of the unit triangulation. This needs the circle-correct unit
diagonal: 1 + i for (1, 1), 1 - i for (1, 1+2i). It rests on (PA_1) (interior string tiles are unit pieces of C_i;
L23's induction, to be re-read with that diagonal; [cert] 360/360), 9.7's unit slopes (R14-5) and (E). So CH has no
open input left except cited or certified ones: (PA), (PA_1), Lemma S, (END), 9.7, 9.8 (S3), Lemma 5.1, FD-ID (now
L23 REPORT 11.26 [proved; referee R27 in progress, items 1-2 PASS WITH FIX]), Lemma 4.1.
