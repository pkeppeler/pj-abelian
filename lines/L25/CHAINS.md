# L25: chain existence for K2 and (M) (the combinatorial inputs of the Lemma 10.3 repair)

Brief: `docs/lines.md` sec. L25; referee 12 sec. 2.4, open inputs 1 (K2) and 3 ((M) in chain form).
Source: Levine-Pegden-Smart, arXiv 1309.3267 (latest version, `gamma.tex`), read in a scratch directory outside the
repo ("Annals"). Numbering as in LAP.md / referee 12: Def. 7.1 `d.T0`, Lemma 7.3 `l.tiling` (T1-T6), Thm 7.4
`t.Lambdatiling`, Claims 7.5 `c.outtouch`, 7.6 `c.doubledecomp`, 7.7 `c.applytop`, 7.9 `c.isolatetwin`; Lemmas 8.1
`l.boundarystring`, 8.2 `l.stringpair`; Def. 9.3 `d.O0`, Lemmas 9.6 `l.induct-adjacency`, 9.7
`l.odomboundarystring`, 9.8 `l.otile`, 9.10 `l.hasodom`; Lemma 10.2 `l.web`; Lemma 6.1 `l.topological`.

Labels: **[proved]** proof written here; **[cert]** finite computation (script, range, log); **[cited]** Annals
statement (number + label), checked against the LaTeX; **[conjecture]** open. "Generic" = neither Ford nor Diamond.

## 0. Summary

| item | statement | status |
|---|---|---|
| C1 | single-piece principle: a proper piece owning exactly 3 squares at x is by itself a covering chain | [proved] |
| DIAG | diagonal descent (the Annals' own descent in the proof of Lemma 10.2): an L*/R/S pair owning opposite squares at x descends to an L* pair owning opposite squares, i.e. a chain covering Nbar(x) | [proved] when every decomposed piece is generic, from Lemma 9.6 [cited; cert per circle c <= 1500]; Diamond pieces [cert per circle c <= 1500]; **Ford pieces: gap (DF)**, see 2.3 |
| BS | at a boundary vertex of a generic tile, two subtiles sharing it are S-adjacent | [proved] from the Mass Lemma's run structure, T6, central symmetry; [cert] c <= 1500 |
| **K2** | every k = 2, x != cent point of a generic tile has a covering chain of one smaller circle with x on a member's boundary | **[proved]** modulo the cited Annals statements of sec. 5 and the Ford gap (DF) of DIAG; [cert] c <= 1500 (135,032 points, following the proof step by step) |
| S | at a non-end seam point of T0, T0 + v_i0 with c_i > 1, every C_i-tile owning a square at x is an interior boundary-string tile | [proved] from Lemmas 8.1, 8.2, 9.7, 9.8 and Thm 7.4 [cited]; [cert] c <= 1500 (`mproof.py`) |
| (U') | unit-parent direction: the unit squares bordering the seam form one chain | [conjecture]; [cert] c <= 1500 (`u_check.py`) |
| **(M)** | chain form at every web point | **[proved]** at every seam point of a direction with c_i > 1 (Lemma S, no DIAG needed) and at every triple point, modulo cited statements. Unit-parent direction (at most one per generic circle): 2-2 points rest on (U') [cert], 3-1 points on BS + DIAG, hence on (DF); [cert] c <= 1500 |

**Bottom line.** Both inputs are reduced to cited Annals statements plus two precise residual statements:
- **(DF)** [conjecture; cert]: the diagonal descent never needs a step of Lemma 9.6 at a Ford piece in one of the
  four "Ford corner" configurations of that Ford circle (sec. 2.3). Lemma 9.6 itself is FALSE for Ford tiles (smallest
  counterexample c = 4), so this needs its own argument.
- **(U')** [conjecture; cert c <= 1500]: for a unit parent C_i, the unit squares bordering the seam T0 | T0 + v_i0 are
  unit pieces of C_i of one L\*-class. It implies (U): at 2-2 points of unit directions the four squares at x are one
  chain. The Annals assert (U) in the proof of Lemma 10.2 (base case c_i = 1); their sentence is false as literally
  stated at 3-1 points, where it is not needed.

Neither residual involves odometer values. Where they are used:
- K2 uses DIAG in its S, P and O cases, so it depends on (DF) whenever the descent meets a Ford piece.
- (M) uses neither residual in directions with c_i > 1 or at triple points. In the (at most one) unit-parent direction
  of a generic circle it uses (U') at 2-2 points and DIAG, hence (DF), at 3-1 points.

Smallest residual statement, in one line: Lemma 9.6 restricted to the steps DIAG takes (sec. 2.3), plus (U').

## 1. Setup

Generic C0 with proper quadruple (C0; C1, C2, C3), Annals' normalisation c1 >= c2 >= c3, c2 > 1 (at most one unit
parent). T0 = T_{C0}; pieces = iterated subtiles (Def. 7.1/9.3) of the tiles of T0 + Lambda_{C0}, each carrying the
restriction of g = g_{C0}, a tile odometer (Lemma 9.4 [cited]). A piece is recorded as a placed tile odometer
(circle, centroid, slope); all relations below are relations between these records, no values of g enter.

At a vertex x the four squares are indexed 0..3 cyclically (NE, NW, SW, SE); i and i+2 are opposite.
own(P, x) = the squares at x lying in P.

**Fact A (arcs) [proved from Annals sec. 6].** A tile is enclosed by a simple cycle (Annals sec. 6, "any tile T is a set
of squares enclosed by a simple cycle"; L21 P1 Facts 1-2), so own(P, x) is a cyclic arc of 0-4 squares; a tile never
owns exactly two opposite squares.

**Relations.** L (left-lattice), R (right-lattice), S (subtile-lattice, either direction) as in Annals sec. 9 (before
9.6). **L\***: same circle C', cent(P') - cent(P) = lam in Lambda_{C'} \ {0} (Lambda = Z^2 for units),
slope(P') - slope(P) = A_{C'} lam. L implies L\*. "Admissible" = L\*, R or S.

**Lemma C0 (L\* chains) [proved].** Pieces P_1..P_n of one circle, pairwise L\*, with a common vertex x, have one global
extension. *Proof.* LAP Lemma 0 (referee 12 F1 for units) uses only g'(y + lam) = g'(y) + (A lam).y + const for the
connecting lattice vector, which Lemma 10.1 gives for every lam in Lambda_{C'}; the constant vanishes on the common
vertex x. ∎ Such a set is a **chain**. If its members own two opposite squares at x, it covers Nbar(x) (the two squares'
vertices include x and its four neighbours), and x lies on the boundary of a member (a member owning all four squares
would overlap the other; L\*-related tiles are tiles of one tiling T + Lambda_{C'}, non-overlapping). So LAP Lemma 2
applies: Lap g(x) = 1 given W(C').

**Lemma C1 (single piece) [proved].** If a piece P owns exactly 3 squares at x, then {P} is a chain covering Nbar(x)
with x on its boundary. *Proof.* Three squares at x carry all four edges at x. ∎

**Lemma C2 (interior vertices of a touching path) [proved].** If tiles A, B of one tiling touch (Annals sec. 7:
∂A ∩ ∂B is a simple path with >= 2 vertices; A, B non-overlapping) and x is an interior vertex of that path, then
own(A, x) ∪ own(B, x) = all four squares, so no third tile owns a square at x. Consequently a common vertex of a
touching triple is an endpoint of each of its three paths. *Proof.* Both path edges at x lie on ∂A and ∂B, so each
separates a square of A from a square of B. If they are opposite edges, the two squares on one side are in A (else A owns two
opposite squares, Fact A) and the two on the other side in B. If they are perpendicular, one square lies between
them and the opposite square must belong to the same tile as the two outer squares by Fact A applied to that tile.
In both cases all four squares are in A ∪ B. ∎

## 2. DIAG, the diagonal descent

**DIAG.** Input: pieces A, B owning opposite squares sA, sB at x, (A, B) admissible. Step:
- L\*: stop; {A, B} is a chain covering Nbar(x).
- R (same circle): decompose the member owning fewer squares at x (either on a tie), keep its square: the subtile k
  owning it is S-adjacent to the other member (Lemma 9.6, first sentence [cited]).
- S: decompose the member of larger curvature (the other is of a parent circle), keep its square: the subtile k owning
  it is L-, S- or reverse-S-adjacent to the other member (Lemma 9.6, second sentence [cited]).

This is exactly the descent in the Annals' proof of Lemma 10.2 (R/S case: "we let h' be the subodometer of h^1 whose
domain covers s_{x-1-i} ... Lemma 9.6 now implies"), which is correct as a covering argument; what is false in Lemma
10.2 (L23) is only its claimed Laplacian value, not this descent.

**Theorem DIAG [proved, given Lemma 9.6 for every decomposed piece].** DIAG terminates at an L\* pair owning opposite
squares at x. *Proof.* Each step keeps sA, sB and replaces one member by a subtile, so c(A) + c(B) drops; a piece
owning a square is non-degenerate, and an S pair has a member of curvature > 1 (a parent of a unit circle is a line,
whose tile owns no square), so the decomposition exists. Lemma 9.6 keeps the pair admissible. Two unit pieces of one
circle that are admissible are L\* (S needs a parent relation, R needs c > 1). ∎

### 2.1 Lemma 9.6 for generic pieces [cited; cert]
Annals' proof of 9.6 is "can be checked by hand using the lattice rules" (L23 USES sec. 3: not written out). It uses
T4 and T6, i.e. generic circles. **[cert]** `lemma96.py 1500` (log `lemma96_1500.log`): for every generic circle
C0 <= 1500 (3076), all 6 right-lattice neighbours and all 12 subtile-lattice adjacent placements (translation
invariance makes this a finite statement per circle), the full trichotomy holds for every intersecting subtile:
36,912 R-pairs, 55,368 S-pairs, 0 failures.

### 2.2 Diamond pieces [cert]
The full trichotomy fails for Diamond tiles (units of the two different unit parents meet at a vertex), but the form
DIAG uses (only subtiles owning a square opposite a square of the partner; R-step on the member with fewer squares;
S-step: some subtile owning the square is admissible) holds for every Diamond circle <= 1500 (`lemma96.py`). Diamond
tiles are explicit (D_k, L21 P1 sec. 3.3), so a proof by hand is possible; not written.

### 2.3 Ford pieces: Lemma 9.6 is false; the gap (DF)
- **Counterexample to Lemma 9.6 for Ford tiles [cert].** C = (4, 1+4i), tile the 2 x 2 block [-1,1] x [0,2], parents
  (1, 1), the line, (1, 1+2i). Its right-lattice neighbour along i v_10 = (1, 2) has a unit subtile at (1, 2) that meets
  T at the single vertex (1, 2) and is not S-adjacent to T (it is of the unit circle (1,1), and the offsets match none
  of the four rotations). So "any subodometer of h intersecting h0 is subtile-lattice adjacent to h0" fails. Same for
  the S-part. To c = 1500: 3592 R and 3800 S failing pairs, all at Ford or Diamond circles.
- **R-steps [cert, all circles].** Decomposing the member with FEWER squares at x repairs the R-step for every circle
  <= 1500 (`lemma96.py`).
- **S-steps at Ford pieces.** Some subtile owning sA is admissible at every configuration EXCEPT exactly four per Ford
  circle ("Ford corner configurations": the Ford block F owns 2 squares at x, split between two of its corner
  sub-blocks because x is where F's own decomposition seam meets ∂F; the S-adjacent partner P owns the third square;
  the fourth square is outside F ∪ P). Exactly 4 per Ford circle: 760 = 4 x 190 to c = 300, 3592 = 4 x 898 to
  c = 1500 (`lemma96_1500.log`); for each non-line parent, two opposite rotations s, one corner vertex each.
- In every DIAG run of this line (K2 and web, c <= 1500) no Ford corner configuration is ever reached, although DIAG
  decomposes Ford pieces 81,164 times (K2: 7,240 R-steps and 56,132 S-steps; web: 17,792 S-steps), including 26,212
  S-steps where the Ford piece owns 2 squares at x and the partner 1, and at c <= 300 it steps 920 times through
  pairs in a failing placement (at other vertices; `dfprobe.py`, `fordprobe.py`). It also passes 1,102 times (c <= 400)
  through Ford 2-1 configurations in which the Ford piece's two squares ARE split by its decomposition, so "never
  split" is not the invariant either.
- One route: a corner pair (F, P) can only be reached from an earlier pair with the same ownership pattern, or from a
  pair owning all four squares at x whose 2-square member was split badly. With the extra rule "stop as soon as a
  member owns 3 squares" (Lemma C1) and a choice between the two diagonals of a 2-2 pair, it may be possible to show
  the corner pattern never arises. Not done.

**(DF) [conjecture; cert].** DIAG, started from the pairs of secs. 3-4, never reaches a Ford corner configuration.
A proof needs an invariant of DIAG excluding "Ford piece owning two squares at x split by its own decomposition, with
an S-partner owning the third". I did not find one. Possible routes: (i) the explicit Ford block structure (L21 P1 sec.
3.2) to show that the S-partner in a corner configuration is never a piece of the hierarchy at that position; (ii) a
local fallback at a corner configuration (the partner is L\*-related to the sub-block next to it in all cases seen,
so the chain {P, adjacent sub-block} plus one piece outside F ∪ P would close it).

### 2.4 Where Lemma 9.6 and Lemma 8.1 are used (note for the orchestrator and referees)
- **Form of 9.6 used.** At a step of DIAG on a pair (A, B) owning opposite squares sA, sB at x: R-step, the subtile of
  the member owning FEWER squares at x that owns its square of the diagonal is S-adjacent to the other member;
  S-step, some subtile of the larger-curvature member owning its square is L\*, S or reverse-S adjacent to the other.
  This is implied by Annals Lemma 9.6 wherever 9.6 holds. For GENERIC decomposed pieces: L23 has a symbolic proof of
  9.6 (REPORT sec. 9, `annals_96sym.py`), in the Annals' scope (no line parent, at most one unit parent), and
  `lemma96.py` certifies the full trichotomy per circle to 1500. So generic DIAG steps are [proved | L23 9.6].
  Diamond pieces: the DIAG form only, [cert] per circle to 1500, no proof. Ford pieces: 9.6 is false (sec. 2.3); the
  DIAG form fails at exactly 4 corner configurations per Ford circle; (DF) is now L26's (reduced there to (CJ)).
  There is no conflict with L23's "9.6 proved": its proof is for the Annals' scope, which excludes Ford and Diamond.
- **Who depends on it.** DIAG at every step. K2: all three 2-2 cases (S, P, O) run DIAG. (M): only the 3-1 points of
  the unit-parent direction (BS + DIAG); Lemma S and the triple-point argument do not use 9.6.
- **L\* at the unit level.** L\* for unit circles is "same unit circle, centroid difference lam in Z^2 \ {0}, slope
  difference A lam". This includes two diagonal unit squares of one unit circle (lam = ±1 ± i), which L21 found as the
  last DIAG step in 1,044 runs (not L-adjacent under the semi-proper base {-1-i, 1, i} of L23 R14-5, but one global
  extension). Lemma C0 covers them: g' is the unit quadratic plus affine, and g'(y + lam) - g'(y) = (A lam).y + const
  for every lam in Z^2, so equal slope-shifted placements have one global extension.
- **Lemma 8.1 / S81.** Lemma S uses from Lemma 8.1 only the offsets e.rioffset and the determinant computation
  (R^+ - R^- = v_ki - v_ji with (-v_ji, v_ki) a basis of Lambda_{C_i}, so L contains no other centroid), not the
  concatenation, whose published proof is invalid (L23 REPORT 10.3). Lemma 8.2's proof does not use 8.1. But input
  (L9.7) ("interior string tiles are pieces of T0, consecutively left-lattice adjacent") is Lemma 9.7, whose i = 2, 3
  cases use 8.1's concatenation; with L23's symbolic 9.7 the remaining dependency is S81c's hypothesis "T_i^- lies on
  the string", [cert] in all 9,742 instances to 1500 (L23). So Lemma S, the triple-point argument and hence (M) at
  c_i > 1 directions inherit that one [cert] dependency.

## 3. K2

**Theorem K2 [proved, modulo sec. 5 cited inputs and (DF)].** Let x ∈ int T0, k(x) = 2, x != cent(T0), A, B the two
subtiles whose boundary contains x. Then a chain of one circle c' < c0, made of pieces of A and B, covers Nbar(x) with x
on a member's boundary.

*Proof.* The four squares at x lie in A ∪ B (x is interior to T0, every square of T0 is in a subtile, and a third
subtile owning a square would put x on its boundary; a subtile owning all four would not have x on its boundary, and
only T_1^± overlap). Each of A, B owns at least one square and not all four.
- (ONE) If A or B owns exactly 3 squares, Lemma C1.
- Otherwise the split is 2-2 with no square in both (a shared square, necessarily in Q = T_1^+ ∩ T_1^-, would give one of
  them >= 3). By T6 the pair is of one of three types:
  - (S) (T_i^s, T_j^-s), i != j: subtile-lattice adjacent (proof of Lemma 9.10 [cited]; A96 [cert] L23). Two
    adjacent squares in each member give an opposite pair. DIAG.
  - (P) (T_1^s, T_m^s), same sign: T6 [cited] gives T_1^s ∩ T_m^s ⊂ X ∩ T_m^s with X = Q_m^s the C_m-subtile of T_1^s, and
    (X, T_m^s) is right-lattice adjacent (proof of Lemma 9.10 [cited]; B96 [cert] L23). So X owns a square of T_1^s at
    x; T_m^s owns two adjacent squares, whose opposites are the other two squares; so X's square is opposite a square
    of T_m^s. DIAG on (X, T_m^s).
  - (O) (T_1^+, T_1^-): no square of Q at x, so x ∉ foot(Q). By T6, x ∈ (Q_2^+ ∩ S_3^-) ∪ (Q_3^+ ∩ S_2^-); say the
    first. Q_2^+ and S_3^- touch (Claim 7.6, touching triple (Q_2^+, T_2^+, S_3^-), well-posed by L23 USES item 1
    [cited]), so τ = Q_2^+ ∩ S_3^- is a simple path; one endpoint is the common vertex of that triple (Lemma C2), where
    T_2^+ owns a square (k = 3, not our x). The other endpoint lies in foot(S_3^-) ∩ foot(S_4^+) ∩ foot(Q_2^+) ⊂ foot(Q):
    this is how the proof of Claim 7.7 (`c.applytop`, the paragraph on L^+) uses τ, as the piece of the path
    (T_1^+ \ Q) ∩ T_1^- from the triple point with T_2^+ to ∂Q [cited, implicit there; not stated as a claim]. foot(Q) is
    {cent} when c4 = 0 (degenerate tile). So x is an interior vertex of τ, and by Lemma C2 only Q_2^+ and S_3^- own
    squares at x: they own all four, two each, hence an opposite pair. [cert] O4 below checks the conclusion directly. (Q_2^+, S_3^-) is subtile-lattice adjacent (proof of Lemma 9.10 [cited];
    C96 [cert] L23). DIAG.

In all cases the chain's circle is that of a proper piece of T0, so c' < c0. ∎

Remarks.
- The proof shows more: at a non-central 2-2 point of the O-seam exactly two pieces of the double decomposition own
  squares (O4 in `k2proof.py`: 8312 points to 1500, always 2).
- The same-circle pairs (Q_2^+, S_2^-) and (Q_3^+, S_3^-), which are not admissible, meet only at the centre when
  c4 = 0 (144 meetings to c = 400, all of them there). That is exactly the point K2 excludes and where Lap g = 0: no
  chain exists there, consistent with LAP's thick.py.
- **[cert]** `k2proof.py 1500` (log `k2proof_1500.log`) follows this proof literally (asserts each cited fact on the
  actual tiles, runs DIAG with the 9.6 trichotomy asserted at each step, checks the chain covers Nbar(x)): 3076 generic
  circles, 135,032 k = 2 points: ONE 59,464; S 47,400; P 19,856; O 8,312. PASS.

## 4. (M) in chain form

Every web point is Lambda_{C0}-equivalent to a point x ∈ ∂T0; the tiles of T0 + Lambda at x are T0 and some of its
six neighbours T0 ± v_i0 (two or three of them, Thm 7.4 and T3 [cited]: no vertex in four tiles for c0 > 1).
Ownership patterns: 3-1 (two tiles), 2-2 (two tiles), 2-1-1 (three tiles, a triple point).

### 4.1 3-1 points [proved, modulo DIAG]
In a direction with c_i > 1 a 3-1 seam point has all four squares in T0 ∪ T0', so Lemma S (4.2) already gives a chain
and DIAG is not needed. The following argument is needed only for unit-parent directions (and is valid for all).
Let M own 3 squares. If a subtile of M owns all three, Lemma C1. Otherwise the two END squares of the arc lie in
different subtiles (a subtile owning both ends owns the middle, Fact A), and:

**Lemma BS [proved].** Let T be a generic tile, x ∈ ∂T, and two distinct subtiles own squares at x. Then (a) they are
S-adjacent, or (b) three subtiles own squares at x, the end pair is (T_1^s, T_2^s), and T_1^s owns one square.
*Proof.* Mass Lemma step 4 (L21 R2_upper sec. 4.2 [proved there from T1 cited]): the n = 6 regions other than Q each
occupy exactly one run of the cyclic sequence of T-squares along ∂T, and foot(Q) ⊂ int T. Consecutive runs meet at a
vertex of ∂T, so they intersect, and T6 [cited] lists the intersecting pairs: (T_i^±, T_j^∓) i != j, (T_1^±, T_2^±),
(T_1^+, T_1^-). The central rotation ρ maps the run sequence to itself, swaps T_i^+ and T_i^-, fixes no run, so it is
the shift by 3. Writing the order T_1^+, b, c, T_1^-, ρb, ρc: b ∉ {T_1^-} (one run each), b intersects T_1^+, c
intersects T_1^-, and {b, c} has one tile of each index 2, 3, which intersect only with opposite signs (T6). This
forces b = T_j^-, c = T_k^+ ({j, k} = {2, 3}): the order is T_1^+, T_j^-, T_k^+, T_1^-, T_j^+, T_k^-, alternating in
sign, so consecutive runs are S-pairs. Two subtiles at x are consecutive runs (the T-squares at x are consecutive in
the run sequence): (a). Three subtiles at x are three consecutive runs with the middle one owning only the middle
square; the end pair is at distance 2, i.e. (T_1^+, T_k^+), (T_j^-, T_1^-) or (T_k^+, T_j^+); the last never
intersects (T6), the others intersect only if the index is 2: (b), and T_1^s, as an end run, owns one square. ∎

[cert] `bs_check.py 1500`: on all 3076 generic tiles, case (b) never occurs and all 18,456 two-subtile boundary
vertices are S-pairs. (BS1/BS2 FAIL for Ford and Diamond tiles; the form DIAG needs, "the two END owners at a
3-square boundary vertex are S-adjacent", holds for every circle <= 1500 including FD.)

In case (a) DIAG on the end pair. In case (b) the P argument of sec. 3: X = C_2-subtile of T_1^s owns T_1^s's single
square (T6), which is opposite T_2^s's end square, and (X, T_2^s) is right-lattice adjacent; DIAG.

### 4.2 Lemma S (strings at non-end seam points) [proved, c_i > 1]
Fix i with c_i > 1, T0' = T0 + v_i0, R^± the C_i-tiles with cent(R^±) = cent(T0) + (v_i0 ± v_0i)/2, the tiling
𝒯 = R^- + Lambda_{C_i}, its strings ℛ (R^- → R^+) and 𝒮 (R^+ → R^-). Cited inputs:
- (T) Thm 7.4 and T3 for C_i: 𝒯 is a tiling by discs, each touching six others, touching graph G = triangular lattice
  drawn affinely by centroids (proof of Lemma 8.2), no vertex in four tiles.
- (L8.1) R^+ - R^- = v_ki - v_ji with (-v_ji, v_ki) a basis of Lambda_{C_i} (Lemma 8.1 and its proof): the segment
  L = [cent R^-, cent R^+] contains no other centroid.
- (L8.2) proof of Lemma 8.2: consecutive faces F^0, ..., F^k of G crossed by L share an edge {T ∈ ℛ, T' ∈ 𝒮} (by
  (L8.1) never only a vertex), and the vertices of crossed faces are string tiles.
- (L9.7) Lemma 9.7 and the remark after Lemma 8.1: interior string tiles of ℛ (𝒮) are pieces of T0 (T0'), and the
  restrictions of g to consecutive ones are left-lattice adjacent.
- (L9.8) proof of Lemma 9.8: touching cross pairs (R^l, S^m) of interior tiles are left-lattice adjacent; T0 ∩ T0'
  equals int ℛ ∩ int 𝒮; (R^-, T0, T0') and (R^+, T0, T0') are touching triples (T4).

**Lemma S.** If x ∈ T0 ∩ T0' and all four squares at x lie in T0 ∪ T0', every tile of 𝒯 owning a square at x is an
interior string tile, and all of them are in one L\*-class. Hence they form a chain covering all four squares.

*Proof.* T0 ∩ T0' is a simple path π whose endpoints are the common vertices of the two touching triples. The walk ω of
Lemma 8.2 concatenates the paths R ∩ S over the crossed edges {R, S} (each a touching path from ρ(F^j) to ρ(F^{j+1})),
runs from ρ(F^0) to ρ(F^k), and lies in int ℛ ∩ int 𝒮 = π. ρ(F^0) ∈ R^- ∩ T0 ∩ T0' is the endpoint of π (R^- owns a
square there, so by Lemma C2 it is not interior to π); likewise ρ(F^k). A walk inside a simple path joining its two
endpoints passes every vertex, so x lies on R ∩ S for some crossed edge; R, S are interior tiles (crossed edges are not
incident to R^±, which lie on L). If x is interior to R ∩ S, only R, S own squares at x (Lemma C2). Otherwise
x = ρ(F^j) for a face containing the crossed edge, which is crossed itself, and by (T) exactly its three tiles own
squares at x; they are string tiles (L8.2), and not R^± (these own squares outside T0 ∪ T0', and F^0, F^k are the only
crossed faces containing them), so interior. One class: (L9.7) along each string and (L9.8) across; Lemma C0. ∎

[cert] `strings.py 600` (log `strings_600.log`): with c_i > 1, all 15,456 2-2 points and all 13,272 3-1 points are
"ALL, one class"; with c_i = 1, all 3,384 2-2 points too (claim (U) below); 3-1 points with c_i = 1 are not ALL (they
are covered by 4.1).

### 4.3 2-2 points
c_i > 1: Lemma S. c_i = 1:

**(U) [conjecture; cert].** At a 2-2 point x of T0 | T0 + v_i0 with c_i = 1, the four unit squares at x are unit
pieces of C_i (of T0 or T0'), pairwise L\*.
- The Annals assert the c_i = 1 base case in the proof of Lemma 10.2 [cited]: "x lies, together with all of its
  neighbors, in the union of four tile odometers for C_i = (1, 1+2z) which are cyclically left-lattice adjacent" (for
  every seam point with Nbar(x) in T0 ∪ T0'). Read literally that is FALSE at 3-1 points with c_i = 1 (4,904 to c = 600:
  the four unit squares at x are not one class there). At 2-2 points it holds [cert].
- Lemma 8.2 excludes c = 1 ("easy to verify directly"), and for unit squares the string definition behaves
  differently (consecutive tiles must share an edge, so the string is not the set of left squares adjacent to the
  line); I did not complete the unit-string analysis.
- A cleaner form, which implies (U): **(U')** every unit square having a side on the seam path π = T0 ∩ T0' is a unit
  piece of C_i (of T0 or T0'), and all of them are pairwise L\* (the chain is the "double staircase" of squares
  bordering π). (U') ⇒ (U): at a 2-2 point the two π-edges at x are opposite (they separate T0's two squares from
  T0''s), so all four squares at x border π. At 3-1 points the fourth square does not border π, which is why the
  literal c_i = 1 sentence fails there.
- [cert] `u_check.py 1500` (log `u_check_1500.log`): on all 1184 unit-direction seams of generic circles <= 1500, π is
  a simple path and (U') holds (55,472 squares bordering π, one L\*-class per seam); (U) at all 15,428 2-2 points.

### 4.4 Triple points [proved, c_i > 1 direction]
x = a common vertex of three tiles A (two squares), B, C (one each). The pairs (A, B), (A, C) lie in two different
directions i != j (the three pairs of a touching triple T0, T0 + v_i0, T0 - v_j0 have the three directions, T3), and a
generic circle has at most one unit parent, so one of them, say (A, B) in direction i, has c_i > 1. Translate so that
(A, B) = (T0, T0'). x is an endpoint of π = T0 ∩ T0', i.e. x = ρ(F^0) with F^0 = (R^-, U, V), U, V the interior string
tiles of the first crossed edge (proof of Lemma S). Since c_i > 1, exactly R^-, U, V own squares at x. R^- owns only
squares outside T0 ∪ T0', i.e. C's single square; so U owns exactly T0's squares at x and V exactly T0''s. One of them
owns two adjacent squares, the other one square adjacent to C's square, hence opposite a square of the first. (U, V) is
a touching cross pair, left-lattice adjacent (L9.8): a chain covering Nbar(x), circle c_i < c0. ∎

### 4.5 Certificate
`mproof.py 1500` (log `mproof_1500.log`) follows 4.1-4.4 literally on all 3076 generic circles <= 1500, 459,792 web
points (∂T0 vertices), PASS:
- 3-1 points by 4.1: ONE 182,176; BS + DIAG 24,608 (BS case (b) never occurs);
- 2-2 points: every C_i-tile at x is a string piece, all in one class: c_i > 1 203,696 (Lemma S); c_i = 1 30,856 ((U));
- triple points: 18,456 (six per tile), each with a non-unit direction whose two string pieces own opposite squares
  and are L\*.
That Lemma S also covers the 3-1 points of directions with c_i > 1 is certified by `strings.py 600` (13,272 points).

## 5. Inputs

Cited (Annals, checked against the LaTeX):
- Sec. 6: tiles enclosed by a simple cycle (Fact A); Lemma 6.1 only through T-statements below.
- Lemma 7.3: T1 (via the Mass Lemma runs), T3, T4, T6; Thm 7.4; Claim 7.6, the two touching triples
  (Q_2^+, T_2^+, S_3^-) and (Q_2^+, S_3^-, S_4^+) (well-posed, L23).
- Lemma 8.1 and its proof; the proof of Lemma 8.2; Lemma 9.7 with "interior string tiles are proper ancestors" (remark
  after Lemma 8.1, asserted, not proved by the Annals; L23 REPORT sec. 7); the body of Lemma 9.8.
- Lemma 9.6 (generic pieces); the adjacency types in the proof of Lemma 9.10.
- Lemma 10.1 (for Lemma C0).

Project inputs: L21 Mass Lemma step 4 (runs; refereed by R12), L21 P1 Facts 1-2, LAP Lemmas 0 and 2 (R12, F1).

Not used: odometer values, H(c), SE, F, (LB).

Residual: (DF) and (U).

## 6. False statements found

- **Lemma 9.6 is false for Ford tiles** (and its full trichotomy fails for Diamond tiles): smallest C = (4, 1+4i), sec.
  2.3. Annals' proof uses T4/T6, which assume c1 >= c2 > 1, so the statement should be restricted to generic tiles.
  It matters for any argument (the Annals' own proof of Lemma 10.2, LAP's pair lemma F) that recurses through Ford pieces.
- **BS fails for Ford and Diamond tiles** at boundary points where the tile owns two squares (1900 pairs to 1500); it
  holds for generic tiles.
- **The Annals' c_i = 1 sentence** (proof of Lemma 10.2) is false as literally stated at 3-1 seam points (sec. 4.3).
- The full Lemma 9.6 trichotomy for an R-step can fail when the member owning MORE squares at x is decomposed (Ford);
  decomposing the member owning fewer squares works for every circle <= 1500.
- Observation (unit strings). For c_i = 1 the chain at the seam is the double staircase of (U'), but its squares on one
  side of the seam need not be edge-connected: C0 = (28, 49+20i), unit parent (1, 1), v_i0 = (-2, 5), seam
  (-3,3)-(-2,3)-(-1,3)-(-1,4)-(0,4)-(1,4); on one side the bordering squares with lower-left corners (-2,3) and (-1,4)
  meet only at a corner, and no other unit piece of that class fills the gap. So a "string" in the sense of Annals
  sec. 8 (consecutive tiles touching along an edge path) cannot be formed from them; the Annals treat c = 1 apart
  ("easy to verify directly", Lemma 8.2; "checked by hand", proof of Lemma 10.2). This is why (U') is stated directly.

## 7. Files

| script | what | range | log |
|---|---|---|---|
| `l25common.py` | placed pieces, relations L/R/S/L\*, DIAG with Lemma 9.6 asserted at each step | | |
| `k2proof.py` | K2, following sec. 3 | c <= 1500 | `k2proof_1500.log` |
| `mproof.py` | (M), following sec. 4 | c <= 1500 | `mproof_1500.log` |
| `bs_check.py` | Lemma BS (generic) and the END form (all circles) | c <= 1500 | `bs_check_1500.log` |
| `lemma96.py` | Lemma 9.6 per circle (generic: full; all circles: DIAG form; Ford corner failures) | c <= 1500 | `lemma96_1500.log` |
| `strings.py` | string geometry at seam points (ALL / DIAG / NONE, by c_i) | c <= 600 | `strings_600.log` |
| `u_check.py` | (U') on unit-parent seams, and (U) | c <= 1500 | `u_check_1500.log` |
| `dfprobe.py`, `fordprobe.py` | Ford steps met by DIAG (sec. 2.3) | c <= 300-400 | (numbers quoted in 2.3) |
| `chain.py`, `k2diag.py`, `webdiag.py` | exploratory searches (branch statistics) | | |

Run from a scratch copy: `git archive HEAD lines | tar -x -C <dir>; cd <dir>/lines/L25; python3 k2proof.py 1500`.
