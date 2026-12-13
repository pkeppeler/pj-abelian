# L27: the SG corner clause (A1)(a) by chains, a second route

Task (orchestrator): an independent route to (A1)(a), the corner sign of SG at generic tiles.
- Setting (L26 COMPARE.md sec. 3.3): T is the canonical tile of a generic circle C, g = g_C, and x is a convex
  corner of T, meaning T owns exactly one square s0 of the four at x.
- S is the subtile of T owning s0, with u_S = G_S - g.
- y1, y2 are the two neighbours of x outside T. F0 gives u_S(y1) + u_S(y2) = 0. The claim is that both vanish.

Labels: [proved], [cert] (script, range, log), [open]. Script: `corner_check.py K`, log `corner_check_300.log`. It
reuses L24's builders through `boundary_check.py`.

## 0. Result

**Theorem (corner clause) [proved, from IH + (CC)].** Assume:
- SG (corner clause) for every circle smaller than C, FD circles included (the orchestrator's induction hypothesis);
- the combinatorial statement (CC) below for C.

Then u_S(y1) = u_S(y2) = 0.

The proof uses no odometer value of C and no Laplacian: neither Lap g at U + Λ, nor W, nor F0, nor MT0, nor
Lemma 10.3 for C. Its inputs are:
- Lemma 0 (LAP.md sec. 1), which rests on Lemma 10.1 for a parent circle of C;
- Def. 9.3 placements;
- SG for smaller circles.

**(CC) corner chain [cert, all 5,552 corner configurations of all generic tiles with c <= 300; L26 counts 5,552].**
At every convex corner x of T, with S and s0 as above, and for each i ∈ {1, 2}, there are:
- a piece R_i of T with s0 ∈ R_i, where R_i is S or an iterated subtile of S;
- a piece P_i of T's world (one of T's six Lemma 10.1 neighbour tiles, or an iterated subtile of one) with
  y_i ∈ T(P_i);

such that R_i and P_i are pieces of the same circle C' that are **left-lattice adjacent** (Lemma 0: centroids differ
by ±v_{j0}(C'), slopes by the matching ±a_{j0}(C')), or, for c' = 1, satisfy a = A_{C'} v. Also
T(R_i) ∩ T(P_i) ≠ ∅.

## 1. Proof of the theorem

Fix i and write R = R_i, P = P_i, y = y_i.
1. **Lemma 0 gives G_R = G_P on Z^2.** R and P are left-lattice adjacent with intersecting footprints, so their global
   extensions differ by a constant that vanishes on T(R) ∩ T(P) (LAP.md Lemma 0, from Lemma 10.1 for C'). C' is a
   parent of C (sec. 2), so this is the induction hypothesis's Lemma 10.1, not C's.
2. **u_R(y) = 0.** y ∈ T(P), and P carries the restriction of g (Lemma 9.4 [cited] for pieces of T, and Lemma 10.1
   for the neighbour tiles of T's world). So g(y) = G_P(y) = G_R(y).
3. **G_S(y) = G_R(y).** Let S = Q_0 ⊋ Q_1 ⊋ ... ⊋ Q_m = R be the tower of pieces owning s0.
   - Each Q_{l+1} is a subtile of Q_l, and Q_l owns only s0 among the squares at x, since Q_l ⊆ T and T owns only
     s0.
   - So x is a convex corner of Q_l, y ∉ T(Q_l), and (Q_l, Q_{l+1}, x, y) is an SG corner configuration for Q_l's
     circle, which is smaller than C.
   - SG's corner clause for that circle, transported by Q_l's placement (an affine change that preserves the
     configuration), gives G_{Q_{l+1}}(y) = G_{Q_l}(y).
   - Chaining these: G_R(y) = G_S(y). If m = 0 (R = S), there is nothing to do.
4. So u_S(y) = G_S(y) - g(y) = G_R(y) - G_P(y) = 0. ∎

**Remark.** Step 3 needs SG at FD circles too. L26's `cmp_sg_300` certifies the FD corner clause, and FD-SG (L24
sec. 8.5) proves only the split clause there. The theorem applies to FD tiles as well, given (CC) for FD circles,
so the corner clause can be carried through the induction for all circles at once. I checked (CC) only for generic
C here. [open: (CC) at FD tiles, a quick extension of the script.]

## 2. Data: what the chains are [cert, `corner_check.py 300`]

| statement | count |
|---|---|
| corner configurations (all have u_S = (0, 0)) | 5,552 |
| x on an arc, the three outside squares in ONE neighbour tile | 4,400 |
| x a triple point, the outside squares in TWO neighbour tiles | 1,152 (4 per generic tile) |
| (CC) holds for both exits | 5,552 of 5,552 |
| chain circle C' is a parent of C | 11,104 of 11,104 exits |
| relation type: left-lattice neighbour (Lemma 0 proper) | 7,832 |
| relation type: unit circle (a = A v) | 3,272 |
| relation by a lattice vector that is not a neighbour vector | 0 |

The script also re-checks G_R = G_P on a 7 × 7 box around x for every chain it uses.

Levels below S needed for R (max over the two exits): 0: 2,624; 1: 1,544; 2: 760; 3: 360; 4: 168; 5: 72; 6: 24.

Reading. R is always a C_i piece of T with C_i one of C's three parents (possibly a unit). R owns the corner square s0,
so it lies on T's C_i boundary arc: it is a tile of T's Lemma 9.7 C_i boundary string, or an iterated subtile of S
of circle C_i. P is a C_i tile of a neighbour tile, touching R at x, so it is the tile strictly to the right of R
across the arc in the C_i touching graph. The theorem therefore says:

> the corner sign holds because, at every convex corner, T's C_i boundary string and the neighbour's C_i tiles across
> the arc form one Lemma 0 chain.

The depth of R varies (up to 6 levels below S at c <= 300), because the string tile containing s0 can be a deep
proper ancestor. That's the Lemma 9.7/L23 "interior string tiles are proper ancestors" phenomenon.

## 3. What strings give, and what is open

**What the strings supply.**
- By STRINGS.md (U)/(F), the C_i boundary string of T is the left fringe of the segment R_i^- R_i^+ in the C_i
  lattice.
- Every interior string tile has a touching tile strictly right, and that tile lies in a neighbour tile.
- At the arc ends, the string leaves R_i^- along the edge vector just counterclockwise of d and enters R_i^+ along
  the one just clockwise of d (BOUNDARY.md sec. 1).

So for each convex corner on the C_i arc, the candidate pair (R, P) is forced: R is the string tile owning s0 and P
the touching tile across x. **Strings fix the lattice relation** v = cent(P) - cent(R) ∈ ±{v_{j0}(C_i)}: P and R
touch, and touching tiles of one C_i tiling differ by a touching-graph edge vector.

**What strings do not supply: the slope relation.** Lemma 0 also needs slope(P) - slope(R) = a(v), the Lemma 10.1
slope of v. This says that T's C_i string tiles and the neighbour's C_i tiles are pieces of ONE coherent copy of the
C_i tiling. That is a cross-boundary coherence statement. It is Annals Lemma 9.6 (l.induct-adjacency: pieces
covering ∂T_0 and their neighbours are left- or subtile-lattice adjacent), restricted to the pairs at convex
corners, plus the fact that they are LEFT-lattice adjacent there (never subtile-lattice).
- L23: Lemma 9.6's hand check is not written out in Annals; its pairs are [cert] by `annals_96.py 1500`.

**(CC) is therefore reduced to** "the corner pairs are left-lattice adjacent", a finite, symbolic computation on the
Def. 7.1/9.3 offsets in the style of L23's `annals_strings_sym.py`. It is not done here. [open]

At the 1,152 triple-point corners the string changes from one parent to another. There, the arc-end steps say which
string tile owns s0 (R_i^+ or R_k^-, entered or left along the edge vector adjacent to d). The data say a chain
still exists for both exits. [cert only]

## 4. Non-circularity audit

| input | status | used at C itself? |
|---|---|---|
| Lemma 0 | [proved] from Lemma 10.1 for C' | only for C' a parent of C |
| Def. 9.3 placements, Lemma 9.4 | [cited] | combinatorial, plus restriction of g to pieces (existence) |
| SG corner clause for smaller circles | induction hypothesis | no |
| (CC) | [cert] c <= 300 | combinatorial only: placements, no odometer values |

No use of Lap g at U + Λ, W, F0, MT0 or Lemma 10.3 for C. The argument does not even need the F0 sum identity: it
gives each exit separately.

## 5. Relation to the other routes
- L24 LAP.md sec. 8.8 reduces (A2) to (A1) + FD-SG + (JC), a junction chain statement. (CC) is the corner analogue
  of (JC). With this section, (A1)(a) also becomes "IH + a chain-existence statement", so the analytic core shrinks
  to (A1)(b), the split equality G_S(z_in) = G_S'(z_in) at generic tiles.
- L26 (primary on (A1)) works via comparison. This route is independent of it: no maximum principle, no MT0.

## 6. The corner-tower rule (CT): which circles sit on the tower at a convex corner, and where

Requested by the orchestrator for L21's (EF), and possibly (CJ) and (U'). The setting is a convex corner x of a
generic tile, in the tile's OWN world. Script `corner_tower.py K`, log `corner_tower_300.log`.

**Setting.** T is the canonical tile of a generic circle C, x is a convex corner of T, and s0 is T's square at x. Let
u be one of T's six neighbour vectors ±v_i0 whose neighbour tile T + u owns a square at x sharing an edge with s0
(one such u at a two-tile point, two at a triple point). C_i = parent i of C.

**Lemma CT.**
- **(CT1) Position, with no odometer values.** Put D_± := D_T + u ± i u (doubled centroids, Lemma 9.7 / e.rioffset).
  Let P_0 = D_-, …, P_n = D_+ be the string in the lattice-adjacency graph of Λ_{C_i}:
  - edges ±vi0(C_i), or ±1, ±i, ±(1+i) for c_i = 1 (R14-1);
  - in closed form, the points with 0 <= cross(d, P - D_-) <= m - 1 ordered by the window coordinate
    cross(P - D_-, e*), STRINGS.md Corollary.

  Then exactly one interior tile P_j, the canonical C_i tile translated to centroid P_j, contains s0.
- **(CT2) It is on the tower.** That tile is a piece of T (of circle C_i, translation (P_j - D_{C_i})/2) owning s0.
- **(CT3) Arc ends.** If x is a triple point of C's tiling, then j ∈ {1, n - 1}. That is, P_1 = D_- + 2f with f the
  edge vector just counterclockwise of d, or P_{n-1} = D_+ - 2f' with f' just clockwise of d (BOUNDARY.md sec. 1).
- **(CT4) Recursion.** In that tile's own world (subtract its translation), x is again a convex corner of the
  canonical C_i tile, with the same square.

So the tower at x is obtained by iterating CT, each time in the current parent's own world. The pieces strictly
between two consecutive CT tiles are given by Lemma 9.7's decomposition (L23 REPORT 9.4, DEC): T_i^- directly for
i = 1, 2 at R^-, and otherwise a recursion into T_1^+'s or T_2^+'s C_i string. The iteration stops when a CT tile is
a unit or a Ford/Diamond tile. There the explicit sec. 4 structure applies (CH.md 7.2 Fact 1 for Ford: corner towers
are anchored squares).

**Proof status.**
- (CT1) + (CT2) [proved, given the inputs of CH: L25 Lemma S, (END), (PA); and (U') for unit directions].
  - By CH.md 2.1-2.3, the C_i tile owning s0 is an interior tile of T's C_i boundary string in direction u, and a
    piece of T.
  - STRINGS.md (U) and Corollary say which lattice points the string's tiles sit at. Tiles of one tiling with
    distinct centroids don't overlap, so exactly one contains s0.
- (CT3) [proved, given (END) and STRINGS (F)]. At a triple point, x = ρ(F^0) (or ρ(F^k)), and the C_i tile owning T's
  square is U, the interior vertex of the first crossed face (R^-, U, V) on T's side. By (F), that face's left vertex
  other than R^- is the first interior string point P_1. The arc-end step gives P_1 - P_0 = f.
- (CT4) [proved]. The tile lies in T, which owns only s0 at x. The translation to its own world preserves this.

**[cert]** `corner_tower.py 300`: all 5,552 convex corners of generic tiles with c <= 300, at every level of the
iteration.

| level | CT1 prediction exists | CT2 on the tower | CT3 (triple points) | CT4 | stops at unit | stops at Ford/Diamond |
|---|---|---|---|---|---|---|
| 0 | 5,552 / 5,552 | 5,552 | 1,152 / 1,152 | 1,520 continue | 1,544 | 2,488 |
| 1 | 1,520 | 1,520 | 696 / 696 | 416 continue | 348 | 756 |
| 2 | 416 | 416 | 296 / 296 | 168 continue | 40 | 208 |
| 3 | 168 | 168 | 120 / 120 | 64 continue | 12 | 92 |
| 4 | 64 | 64 | 48 / 48 | 32 continue | 0 | 32 |
| 5 | 32 | 32 | 24 / 24 | - | 0 | 32 |

At level 0 the two directions of a triple point both predict a tile, and both are on the tower. The string
computation asserts at every call that the closed-form points form a lattice-adjacency path from D_- to D_+. Levels
per corner: 1: 4,032; 2: 1,104; 3: 248; 4: 104; 5: 32; 6: 32.

**For (EF).** L21's x = (q1, 0) in A's FD-ID frame is a seam end of A, and a convex corner of B and of C. Run CT in
B's own frame. Level 0 gives the parent-circle string tile of B owning B's square at x: its circle, and its
translation from the closed form. Iterating gives the whole parent-circle skeleton of B's tower. CT is stated and
certified for GENERIC tiles. When the iteration reaches a Ford tile, CH.md 7.2 Fact 1 takes over: the anchored
corner squares [q1 - r, q1] × [0, r] are exactly L21's mirrored blocks.

## 7. Toward the (EF) terminal-circle statement: first tabulation [cert; no proof yet]

Question (orchestrator, for L21's (EF)): at a junction x of a generic T0, does the corner-tower recursion from B (and
from C) reach the piece Q of circle p1/q1 (resp. p2/q2) that mirrors A's split child E across A's side, and can
that be proved from STRINGS + DEC?

Script `ef_explore.py K` (log `ef_explore_300.log`), all 1,152 top-level junctions of generic C0 <= 300, both sides
X ∈ {B, C}. Each junction contributes one record per split child, so the E-circle counts below total 2,304.

| finding | count |
|---|---|
| A's tower at x first splits at a Ford piece A' | 1,152 / 1,152 junctions; A' is 0-5 levels below A |
| the mirror Q of the edge-adjacent split child E (same circle, reflected squares) is on X's tower | 1,152 / 1,152 per side |
| Q = X itself | 252 per side |
| circle(Q) a parent of circle(X) | 648 per side |
| circle(Q) a deeper Apollonian ancestor of circle(X) | 252 per side |
| depth of Q on X's tower | 0: 252, 1: 560, 2: 324, 3: 16 (per side) |
| circle(E) is the youngest common ancestor-or-self of circle(A) and circle(X) | only 252 of 1,152 per side |
| circle(E) is a parent of A's circle | 1,800 (of which 1,008 are also parents of C0); otherwise a deeper ancestor: 504 |

Readings.
- **Necessary condition, [cert] here.** circle(Q) = circle(E) is always an ancestor-or-self of circle(X). This is
  necessary for the CT recursion (which only steps to parent circles) to reach Q. It holds in every case. Q sits at
  most 3 levels down X's tower.
- **A purely circle-level rule fails.** circle(E) is usually older than the youngest common ancestor of A's and X's
  circles. So the terminal circle is not "the youngest common ancestor". Which ancestor it is depends on where x sits,
  that is, on the strings' positions, not only on the Apollonian tree. A proof must combine CT's positions (string
  index j, arc ends) with A's Ford layout at the split (CH 7.2 Fact 1, L23 10.14). I don't have that argument yet.
  [open]
