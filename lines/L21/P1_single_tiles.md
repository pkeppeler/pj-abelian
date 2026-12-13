# L21 P1: |X| <= 2 for single tiles, hence G5 (and G1-G5) for every single-tile cluster

Brief: `docs/lines.md` sec. L21, item (P1). Context: `lines/L20/general_repair.md` (Lemma A, Theorem R, G1-G5),
`docs/referee_8.md` sec. 6 (G2, G3, G4 and no-overlap G5 for single tiles are proved there; overlap G5 is reduced
to |X| = 2).

Annals = LPS, arXiv 1309.3267 v4, read from the LaTeX (`gamma.tex`). Numbering as in L20 / referee 8. Labels used
below: Def. 7.1 `d.T0`; Lemma 7.3 `l.tiling` (T1-T6); in the proof of Lemma 7.3: Claim `c.doubledecomp`,
Claim `c.applytop`, Claim `c.isolatetwin`; sec. 4 (`s.degenerate`): Ford circles (`s.ford`, Fig. `f.fordEi`),
diamond circles (`s.diamond`); sec. 5: Prop. `p.fordlattice`, Prop. `p.diamondlattice`, Lemma 5.1 `l.lattice`.

Labels: [proved] proof written here; [cert] exact computation, script and log named; [cited] Annals, number checked
against the LaTeX, not line-checked here (L23 line-checks them).

## 0. Result

**Theorem P1.** Let C ∈ B with c > 1, T_0 = T_C (or any translate), and suppose its youngest-parent subtiles overlap,
Q := T_1^+ ∩ T_1^- ≠ ∅ (by [cert], iff c_4 > 0 and c_1 > 1). Let W = int T_0 minus the union of the subtile
interiors and X := W ∩ foot(Q). Then X ⊂ {x, ρx} for one vertex x ≠ ρx, where ρ is the rotation by 180° about
cent(T_0). In particular |X| <= 2, and X = ∅ or X = {x, ρx}. (In fact |X| = 2 always: [proved] for Ford and
diamond circles, [cert] for all circles with c <= 1500.)

Status: [proved] for Ford circles and diamond circles from explicit shape lemmas (Ford: [proved] from Def. 7.1 and
Lemma 5.1 [cited], in every orientation; diamond: [proved] from Def. 7.1 and Prop. `p.diamondlattice` [cited] in
Annals' orientation, other orientations [cited] sec. 5 symmetry reduction + [cert] to c <= 1500); [proved] for all other circles from five inputs of the
proof of Annals Lemma 7.3 [cited]. Every input and every step is [cert] for all 4024 circles with c <= 1500 by two
implementations that share no code.

**Corollary (G5 for single tiles).** With referee 8 sec. 6 this completes G1-G5 for every single-tile cluster:
- referee 8 shows (overlap case) that the d = 1 points of W are exactly the points of X, that c_0 = cent(T_0) is
  not in W and not the midpoint of a Σ-edge, and that no component of Σ is ρ-invariant;
- so the two points of X lie in different Σ-components, and every component has at most one d = 1 point.

Without overlap, referee 8 already proves G5 (the only possible d = 1 point is c_0).

So, for single tiles, G1-G5 rest only on the cited Annals inputs below (and, for G4/G5, the lower bound of Lemma 10.3 [cited; statement cert c <= 1500; published proof under audit, see lines/L23 and L24]; see the section on the Laplacian at the end).

## 1. Conventions and two elementary facts

Squares are closed unit squares of the lattice; a tile T is a finite set of squares with I(T) (their union) a closed
topological disc; foot(T) = vertices of its squares; int T = vertices all four of whose squares are in T. At a vertex
v the four squares are in cyclic order; "a and b are diagonal at v" means they share only v.

**Fact 1 (no pinch) [proved].** If I(T) is a closed disc, no vertex v has exactly two squares of T, diagonal at v.
*Proof.* In a closed 2-disc every point p has arbitrarily small neighbourhoods N with N \ {p} connected (interior
point: a punctured open disc; boundary point: a punctured half-disc); this property is invariant under
homeomorphism. Suppose a, c ∈ T are diagonal at v and the other two squares at v are not in T. Let N be any
neighbourhood of v in I(T) inside the open ball B of radius 1/2 about v. Then N \ {v} ⊂ (a \ {v}) ∪ (c \ {v}),
and (a ∩ B) \ {v}, (c ∩ B) \ {v} are disjoint and relatively closed, and both meet N (N contains I(T) ∩ B_ε(v)
for some ε > 0). So N \ {v} is disconnected, for every such N. Contradiction. ∎

**Fact 2 [proved].** If T is a pinch-free disc tile, its boundary edges (one square in T, one not) form one simple
cycle ∂T (Annals sec. 6 states the cycle. One cycle: the union of the boundary edges is the topological boundary of
I(T), a single circle; pinch-freeness makes every boundary vertex lie on exactly two boundary
edges: at a vertex with 1, 2 adjacent, or 3 squares of T there are exactly two boundary edges, and 2 diagonal
squares are excluded by Fact 1). At a boundary vertex v the squares of T form one cyclic arc of 1, 2 or 3 squares,
and the two boundary edges at v are the two ends of that arc.

## 2. The abstract lemma

**Lemma P1-core [proved].** Let T_0 be a tile, Σ_sub a finite family of tiles (the "sub-pieces") covering T_0, and
ρ a rotation by 180° about a point p with ρT_0 = T_0 and ρΣ_sub = Σ_sub. Suppose Σ_sub contains T^+ and T^- = ρT^+
with
- (a) T^± pinch-free discs;
- (b) Q := T^+ ∩ T^- nonempty and a pinch-free disc;
- (c) A := T^+ \ Q a pinch-free disc (so B := T^- \ Q = ρA is one too);
- (d) **(E)**: every square sharing an edge with a square of Q lies in T^+ ∪ T^-.

Let W = int T_0 minus the union of int S, S ∈ Σ_sub, and X = W ∩ foot(Q). Then there is a vertex x with x ≠ ρx
and X ⊂ {x, ρx}.

*Proof.*

*Step 0 (ρ fixes Q; p ∈ int I(Q)).* ρ swaps T^±, so ρQ = Q. By Brouwer, ρ has a fixed point in the disc I(Q), so
p ∈ I(Q). Since ρ maps lattice squares to lattice squares, 2p ∈ Z^2, so p is a vertex, an edge midpoint or a
square centre. If p is a vertex: the squares at p are permuted by ρ in two diagonal pairs; Q has a square at p, hence its
diagonal partner too; by Fact 1 Q has a third, hence all four, so p ∈ int Q. If p is an edge midpoint: ρ swaps the
two squares along that edge, so both are in Q. If p is a square centre, that square is in Q. In all cases p lies in
the topological interior of I(Q); in particular p is not a vertex of ∂Q.

*Step 1 (labels).* Let J = ∂Q (a simple cycle, Fact 2). For a boundary edge e of Q let o_e be the square across e
outside Q. By (d), o_e ∈ T^+ ∪ T^-; since T^+ ∩ T^- = Q and o_e ∉ Q, o_e lies in exactly one of A, B. Label e
"+" or "-" accordingly; L^± := the set of ±-edges. ρ maps J to J and L^+ to L^-. J has edges, so L^+ ∪ L^- ≠ ∅,
and then both are nonempty.

*Step 2 (L^+ is one arc of J).* Suppose not. Then there are edges e_1, e_2, e_3, e_4 in this cyclic order on J
with labels +, -, +, -. Write s_i = o_{e_i} (s_1, s_3 ∈ A, s_2, s_4 ∈ B), q_i for the square of Q at e_i, and m_i
for the midpoint of e_i.
- A is edge-connected (c): it is connected and pinch-free, and two edge-components of a union of squares meeting
  at a vertex would form a pinch there. So there is a simple path of edge-adjacent squares of A from s_1 to s_3. Joining
  consecutive centres, and adding the half-segments from m_1 to the centre of s_1 and from the centre of s_3 to m_3,
  gives a simple arc π from m_1 to m_3. Every point of π other than m_1, m_3 lies in the open interior of a square of
  A or at the midpoint of an edge between two squares of A; none of these points is on J (an edge on J has a square
  of Q on one side). So π \ {m_1, m_3} lies in the exterior of J.
- Likewise Q is edge-connected (same reason), giving an arc σ from m_3 to m_1 inside I(Q), meeting J only at m_1, m_3.
- π is a cross-cut of the exterior domain of J (a disc on the Riemann sphere, by Schoenflies). It splits the
  exterior into two components; the bounded one, U, has boundary π ∪ J_a, where J_a is one of the two arcs of J
  between m_1 and m_3. J_a contains m_2 or m_4; by symmetry of the argument say m_2.
- The centre z of s_2 lies in U: the half-open segment from z to m_2 lies in the open square s_2 plus m_2, so it
  misses π (s_2 ∉ A) and J_b; points of the exterior near m_2 lie in U because m_2 ∈ J_a \ {m_1, m_3} is on ∂U but
  not on ∂(other component) = π ∪ J_b.
- So the Jordan curve π ∪ J_a has winding number ±1 about z. The closed curve σ ∪ J_a lies in I(Q), a closed disc
  not containing z, so it has winding number 0 about z. Hence γ := π ∪ σ has winding number ±1 about z.
- γ ⊂ I(T^+) (it runs through squares of A ⊂ T^+ and Q ⊂ T^+). z ∉ I(T^+), because s_2 ∉ T^+ (s_2 ∈ B and
  B ∩ T^+ = ∅) and a square's centre lies in no other square. Since I(T^+) is a closed disc (a), R^2 \ I(T^+) is
  connected and unbounded, so the winding number of γ is constant on it and equal to 0. Contradiction.

So L^+ is a single arc of J, and L^- = ρL^+ is the complementary arc. Exactly two vertices of J lie between a +-edge
and a −-edge; ρ swaps them (it maps the pair to itself and fixes no vertex of J, Step 0). Call them x, ρx.

*Step 3 (X ⊂ {x, ρx}).* Let y ∈ X. Since int Q ⊂ int T^+ is excluded from W, y is a vertex of J. Suppose both
J-edges e, e' at y carry the same label, say + (the − case is the ρ-image). By Fact 2 the squares of Q at y form an
arc, and the remaining squares form the complementary arc from o_e to o_{e'}, both in A.
- If that arc has 1 or 2 squares, all four squares at y are in T^+, so y ∈ int T^+, not in W.
- If it has 3 squares o_e, m, o_{e'}, then Q has a single square q at y, diagonal to m, and o_e, o_{e'} are
  diagonal to each other. If m ∉ A, the squares of A at y are exactly o_e, o_{e'}, a pinch of A, contradicting (c).
  So m ∈ A and again y ∈ int T^+.

So y is one of x, ρx. Finally W is ρ-invariant (ρ fixes T_0 and permutes Σ_sub), so X is ρ-invariant, hence
X = ∅ or {x, ρx}. ∎

Remarks.
- Non-overlap of Q with the other sub-pieces is not needed here. It is needed in referee 8's G4 analysis (to show
  that the d = 1 points are exactly X), where it comes from the same cited inputs (3.1 (e)).
- Step 2 is Annals' own argument at the end of the proof of Claim `c.applytop` ("L^+ is the edge-set of a path"),
  written out. Annals concludes that T_1^+ \ Q_4^- is not simply connected; the curve γ above runs through Q, so the
  contradiction is with T_1^+ itself being a disc. Annals' inference does not follow (referee 9 sec. 1: a U-shaped
  disc A whose arms end on two edges of Q, with s_2 in the pocket, is simply connected while A ∪ Q encloses s_2);
  only the version here is valid. It needs only (a) and (c). This is a fixable slip in Annals' proof of
  `c.applytop`, not a false claim (reported to L23 by referee 9).
- Step 3 is new: it replaces Annals' isolated-twin claim at the corner squares of Q (which is false for Ford tiles,
  see sec. 4) by pinch-freeness of A.

## 3. The inputs, case by case

The three cases are exhaustive for C ∈ B with c > 1 and Q ≠ ∅ (Annals sec. 7 opening of the proof of Lemma 7.3:
"no C_i is a line, and at most one C_i has curvature 1" is the general case; otherwise C is Ford (a parent is a
line) or diamond (two unit parents)).

### 3.1 General circles (no parent a line, at most one unit parent) [proved from cited inputs]

Apply Lemma P1-core with T^± = T_1^± (Def. 7.1; T_1 is the subtile of the youngest parent C_1, the one of largest
curvature, as in Annals' normalisation c_1 >= c_2 >= c_3). The inputs:
- (a) T_1^± are tiles: Lemma 7.3 T1 for C_1 (induction) [cited]; pinch-free by Fact 1. If C_1 is a unit, Ford or
  diamond circle, Annals sec. 4 proves no tile statement; T1 then comes from the shape lemmas of secs. 3.2-3.3
  (a block, D_m) [proved].
- (b) Q = T_1^+ ∩ T_1^- = Q_4^- = S_4^+: Claim `c.doubledecomp` gives S_4^+ = Q_4^- (so Q_4^- ⊂ T_1^+ ∩ T_1^-), and
  Claim `c.applytop` gives that T_1^+ \ Q_4^- and T_1^- belong to one tiling (so they do not overlap, and
  T_1^+ ∩ T_1^- ⊂ Q_4^-) [cited]. Q_4^- is a tile of C_4 (T1 for C_4) [cited; if C_4 is a unit, Ford or diamond
  circle, by the shape lemmas].
- (c) A = T_1^+ \ Q_4^- is a tile: Lemma 7.3 T1 for the quadruple (C_1, C_4, C_2, C_3), as used in the proof of
  Claim `c.isolatetwin` [cited]. If C_1 is Ford or diamond, by the shape lemmas instead: a block minus a corner
  block, or D_m minus D_{m-1} ± i or minus one tip square, is a pinch-free disc ([proved] by inspection; [cert] H3).
- (d) (E): Claim `c.isolatetwin` ("if s_x ∉ T_1^- ∪ T_1^+ then s_x ∩ foot(Q_4^-) = ∅, unless |T_3^-| = |T_2^+| = 1")
  [cited]. Its exception needs c_2 = c_3 = 1, which the general-case normalisation (c_1 > c_2 >= 4) excludes, so it
  is vacuous here. Only the edge-neighbour part is used.
- (e) and the rest of the non-overlap: `c.applytop` (the T̃ family is a tiling) [cited].

ρ is the rotation about cent(T_0); ρ swaps T_i^+ and T_i^- by Def. 7.1 (opposite centroid offsets) together with
uniqueness of tiles up to translation and their 180° symmetry (Annals after Def. 7.1: "any circle in B has at most
one prototile up to translation"; Lemma 7.3 T2) [cited], and ρT_0 = T_0. [cert]: asserted directly in both
`p1_check` scripts.

### 3.2 Ford circles [proved, given Lemma 5.1, cited]

**Ford shape lemma [proved from Def. 7.1 and Lemma 5.1; no symmetry reduction needed].** Let C be a Ford circle
with parents C_a, C_b (curvatures q_a^2, q_b^2, q_a >= q_b, WLOG by naming) and a line L. Then T_C is a q x q block of
squares, q = q_a + q_b; the two C_a subtiles are q_a x q_a blocks at two opposite corners, the two C_b subtiles are
q_b x q_b blocks at the other two corners, and the L subtiles are degenerate.
*Proof.* Induction on q; a unit circle has a single square (q = 1).
- The Def. 7.1 offset of the C_a pair is ±(1/2)(v - iv) = ±(1/2)(1 - i)v, where v is the lattice vector between
  C_b and L (in one order or the other), and that of the C_b pair is ±(1/2)(1 - i)v' with v' between C_a and L.
- Lemma 5.1(d) gives v(C_b, L)^2 = c_L w_b - c_b w_L = ∓c_b, since c_L = 0 and w_L = ±1 for a vertical line. So v
  is real or purely imaginary, with |v| = q_b. Likewise v' is axis-parallel with |v'| = q_a.
- v and v' are orthogonal: by Lemma 5.1(a) the three vectors of the triple (C_a, C_b, L) sum to zero, so
  v(C_a, C_b) = ±v ± v', and Lemma 5.1(d) gives |v(C_a, C_b)|^2 = |c_b w_a - c_a w_b| = c_a c_b |z_a - z_b| =
  c_a + c_b = |v|^2 + |v'|^2 for the tangent circles C_a, C_b (z = w/c their centres). Hence Re(v conj v') = 0.
- So (1/2)(1 - i)v and (1/2)(1 - i)v' point along the two different diagonals, with coordinates (±q_b/2, ±q_b/2)
  and (±q_a/2, ±q_a/2) respectively. By induction the C_a and C_b tiles are blocks of sides q_a and q_b. A q_a-block
  centred at (ε_1 q_b/2, ε_2 q_b/2) spans [ε_1 q_b/2 - q_a/2, ε_1 q_b/2 + q_a/2] in x: it is a corner block of the
  square [-q/2, q/2]^2 at the corner (ε_1, ε_2). The q_b-blocks sit at the corners of the other diagonal.
- Covering, in the frame where the C_a blocks are at the bottom-left and top-right: with a := q/2 - q_b =
  -q/2 + q_a >= b := -q/2 + q_b (this uses q_a >= q_b), a point with x <= a, y <= a is in the bottom-left C_a block;
  with x >= b, y >= b in the top-right one; with x > a, y < b in the bottom-right C_b block; with x < b, y > a in the
  top-left one. These cover [-q/2, q/2]^2, and the four blocks lie in it. ∎

This argument is orientation-free, so it covers every Ford circle of B. (An earlier version used v_13 = -q_1 from
Annals' proof of `p.fordlattice`; that is a sign typo there, the correct value is v_13 = +q_1, referee 9 F1. The
lemma's statement was unaffected.) `p1_check.py` checks the shape in every orientation to c <= 1500 [cert].

**|X| = 2 for Ford circles [proved].** Take squares [i, i+1] x [j, j+1] with T_0 = [0, q]^2 and, with the larger
parent q_1 > q_2 >= 1 (q_1 = q_2 = 1 is q = 2, where c_1 = 1 and Q = ∅), T_1^+ = [0, q_1]^2,
T_1^- = [q_2, q]^2, so Q = [q_2, q_1]^2 and T_2^± are the other corners. A vertex (a, b) of foot(Q) has
q_2 <= a, b <= q_1. It is in int T_1^+ iff 1 <= a, b <= q_1 - 1, in int T_1^- iff q_2 + 1 <= a, b <= q - 1. Since
a, b >= q_2 >= 1 and a, b <= q_1 <= q - 1, it is in neither iff (a = q_1 or b = q_1) and (a = q_2 or b = q_2), i.e.
(a, b) ∈ {(q_1, q_2), (q_2, q_1)}. So X ⊂ {(q_1, q_2), (q_2, q_1)}, a ρ-orbit. Both points are in int T_0 and in
no subtile interior (the four squares at (q_2, q_1) lie in Q, T_1^+ \ Q, T_1^- \ Q and T_2^+), so |X| = 2. ∎

Note: here Annals' isolated-twin statement fails: the diagonal square at each point of X is in T_2^±, not in
T_1^+ ∪ T_1^- ([cert]: all 896 overlapping Ford tiles to c <= 1500, see the log). (E) holds. This is why the general
proof (Lemma P1-core) avoids the corner part of `c.isolatetwin`. Annals does not claim it for Ford circles, so this is
not an error in Annals.

### 3.3 Diamond circles [proved, given cited lattice vectors]

Let D_k = {squares with centre (x, y) ∈ (Z + 1/2)^2, |x| + |y| <= k}; |D_k| = 2k(k+1).

**Diamond shape lemma [proved from Def. 7.1 and Prop. `p.diamondlattice`, in Annals' orientation].** In Annals' coordinates, the tile of the
diamond circle C_k (c = 2k(k+1)) is D_k, with the subtiles of the parent C_{k-1} equal to D_{k-1} ± i and the four
unit subtiles the squares centred ±(k - 1/2 + i/2), ±(k - 1/2 - i/2).
*Proof.* Annals' quadruple is (C_k; C_1 = (1, 1+2i), C_2 = (1, 1), C_3 = C_{k-1}) with v_10 = k+1+ki,
v_20 = -k-1+ki, v_30 = -2ki (Prop. `p.diamondlattice`), and its proof gives v_13 = k + (k-1)i, v_21 = i - 1.
Lemma 5.1(b) (v_30 = v_32 - i v_13) gives v_32 = -(k-1) - ki; check: v_20 = v_21 - i v_32 = -(k+1) + ki. ✓.
Def. 7.1: the C_{k-1} subtiles sit at ±(1/2)(v_21 - i v_21) = ±i; the (1, 1+2i) subtiles at
±(1/2)(v_32 - i v_32) = ∓(k - 1/2 + i/2); the (1, 1) subtiles at ±(1/2)(v_13 - i v_13) = ±(k - 1/2 - i/2).
By induction (base k = 1: the 2 x 2 block, which is D_1 and the Ford tile q = 2) the C_{k-1} tile is D_{k-1}, and
(D_{k-1} + i) ∪ (D_{k-1} - i) = {|x| + ||y| - 1| <= k - 1}. For |y| >= 3/2 this is |x| + |y| <= k; for |y| = 1/2
it is |x| <= k - 3/2, which misses exactly the four squares (±(k - 1/2), ±1/2) of D_k, the unit subtiles. ∎

Other orientations (the diamond circles' images under the sec. 5 symmetries): [cited] (Annals sec. 5 symmetry
reduction, which does not spell out how tiles transform) + [cert] to c <= 1500 (`p1_check.py`, shape lemma in every
orientation). I have no self-contained proof for these orientations (referee 9 F2).

**|X| = 2 for diamond circles [proved].** Here T_1^± = D_{k-1} ± i, Q = D_{k-2} (nonempty iff k >= 3; k = 2 is
c = 12 with c_4 = 0). For a vertex v = (a, b) ∈ Z^2: max over the four squares at v of |x| is |a| + 1/2, and of
|y - 1| is |b| - 1/2 if b >= 1. So for b >= 1: v ∈ int T_1^+ iff |a| + b <= k - 1, and v ∈ foot(Q) implies
|a| + b <= k - 1 (the minimum of |x| + |y| over the squares at v is <= k - 2, and it is >= |a| + b - 1). So every
vertex of foot(Q) with b >= 1 is in int T_1^+; by symmetry every one with b <= -1 is in int T_1^-. For b = 0: v ∈ int
Q iff |a| <= k - 3, v ∈ foot(Q) iff |a| <= k - 2, and v ∈ int T_1^± iff |a| + 2 <= k - 1. So X ⊂ {(±(k - 2), 0)}.
Both points are in int D_k and, lying on ∂T_1^+, ∂T_1^- and ∂Q only, in no subtile interior. So |X| = 2. ∎

(E) and even the full isolated-twin property hold for diamonds (all squares meeting foot(D_{k-2}) have
|x| + |y| <= k and, if |y| = 1/2, |x| <= k - 3/2, so they lie in D_{k-1} ± i). Annals excludes this case from
`c.isolatetwin`; the shape lemma makes it unnecessary.

## 4. Certificates

| script | what | range | log | result |
|---|---|---|---|---|
| `p1_check.py 1500 --log` | on `lines/L20/gtiles.py` tiles: H0 (subtiles pinch-free discs), H1 (Q nonempty iff c_4 > 0, c_1 > 1; Q = tile of C_4 at centroid 0; Q pinch-free disc), H2 (only T_1^± overlap), H3 (A, B pinch-free discs), H4 (E), H4' full isolated twin (required in the general case; recorded elsewhere), S1 (L^+ one arc), S2 (change vertices a ρ-orbit; ρT_1^+ = T_1^- asserted), S3 (X within them), |X| = 2; Ford and diamond shape lemmas in all orientations | all 4024 circles, 1 < c <= 1500 | `p1_check_1500.log` | PASS: overlap 2808 general, 896 Ford, 48 diamond, all |X| = 2; full isolated twin holds in all general and diamond cases, fails in all 896 Ford cases (not required) |
| `p1_check_ref8.py 1500 --log` | on `analysis/referee_8/ref8_tiles.py` tiles (no shared code; checks rewritten): Q, A, B pinch-free discs, ρQ = Q, ρT_1^+ = T_1^-, only overlap Q, (E), exactly two change vertices forming a ρ-orbit, X within them, |X| | all 4024 circles | `p1_check_ref8_1500.log` | PASS: 272 without overlap, 3752 with overlap, all |X| = 2 |

## 5. What this does not do

- It does not line-check the cited Annals claims (`c.doubledecomp`, `c.applytop`, `c.isolatetwin`, Lemma 7.3 T1,
  Lemma 5.1, Prop. `p.diamondlattice`, sec. 5 symmetry reduction for diamond orientations). L23 does that. If `c.isolatetwin` failed,
  only (E) is needed from it, and (E) is [cert] to c <= 1500.
- It is about single-tile clusters only. Chains (k >= 2 copies) are P2/P3.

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
