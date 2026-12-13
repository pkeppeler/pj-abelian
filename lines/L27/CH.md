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
