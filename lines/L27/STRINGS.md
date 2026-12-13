# L27: strings on the triangular lattice: uniqueness (U), left fringe (F), corrected concatenation (S81c)

Status summary.

| Statement | Status |
|---|---|
| Reduction to the graph G (L23 REPORT secs. 9.8, 10.3) | correct; two nits in the ADJ remark (sec. 8) |
| Lemma R (rotation normal form) | [proved] |
| Lemma O (admissible set is a strip), Lemma C (one point per column), Lemma P (G[Omega] is a bi-infinite path) | [proved] |
| (U) uniqueness and existence of simple strings, all A != B | [proved] |
| Corollary (closed form of the string) | [proved] |
| (F) left-fringe characterisation | [proved] |
| (S81c) corrected concatenation | [proved] |
| Exact criterion: for det = 1, concatenation holds iff M on the string iff 0 < cross(M-A, e*) < cross(B-A, e*) | [proved] |
| ADJ (adjacent A, B: concatenation through any det-1 point is not a string) | [proved] |
| Counterexample A=(0,0), B=(-1,1), M=(0,-1) to the Annals form | [proved] (and [cert]) |
| Independent check `strings_check.py 20 3` (all directions with max(abs p, abs q) <= 20) | [cert], log `strings_check_20.log` |

The proofs below use no Pick theorem and no planar topology. After one symmetry reduction everything is integer
arithmetic in two coordinates. That's also why they should formalise cheaply (sec. 11).

## 1. Setting and definitions

- G: the graph on Z^2 with edge set E = {+-e1, +-e2, +-e3}, e1 = (1,0), e2 = (0,1), e3 = (1,1).
- cross(u, v) = u_x v_y - u_y v_x. It's bilinear and antisymmetric.
- For lattice points A != B put d = B - A and D(P) = D_{A,B}(P) = cross(d, P - A).
  - P is strictly left of AB if D(P) > 0, on the line if D(P) = 0, strictly right if D(P) < 0.
  - "Closed left half-plane of the ray AB" is read as {D >= 0}, the half-plane bounded by the line AB. This is
    L23's H, and it's the only reading under which points behind A or beyond B make sense.
- P is **admissible** for (A, B) if D(P) >= 0 and some G-neighbour N of P has D(N) < 0. Omega = Omega_{A,B} is the
  set of admissible points.
- A **string** from A to B is a sequence A = Q^0, ..., Q^n = B (n >= 1) with Q^{i+1} - Q^i in E for all i and
  every interior Q^i (0 < i < n) admissible. It is **simple** if the Q^i are pairwise distinct. Only simple strings
  are considered.
- Open segment (X, Y) = {X + t(Y - X) : 0 < t < 1}. Open segments MN and AB **cross** if they have a common point.
  When D(N) < 0 <= D(M), the lines MN and AB aren't parallel, so a common point of the open segments is a proper
  crossing. It is then equivalent to the strict sign test used by L23 and by `strings_check.py`: M, N strictly on
  opposite sides of line AB, and A, B strictly on opposite sides of line MN. If D(M) = 0, no common point exists:
  X = M + s(N - M) has D(X) = (1-s) D(M) + s D(N) = s D(N) != 0 for 0 < s < 1.
- m = m(d) = max_{e in E} cross(d, e). Since E = -E, min_{e in E} cross(d, e) = -m.

## 2. Symmetry reduction

**Lemma R.** Let R(x, y) = (x - y, x).
1. R permutes E in the 6-cycle e1 -> e3 -> e2 -> -e1 -> -e3 -> -e2 -> e1.
2. det R = 1, R^3 = -I and R^6 = I.
3. The six sets C_j = R^j C_0, with C_0 = {(p, q) : p > q >= 0}, partition Z^2 \ {0}.

*Proof.*
1. R e1 = (1,1) = e3, R e3 = (0,1) = e2 and R e2 = (-1,0) = -e1. By linearity the rest follow.
2. The matrix is [[1,-1],[1,0]], with determinant 1. R^2(x,y) = (-y, x-y) and R^3(x,y) = (-x, -y).
3. Compute the images:
   - C_1 = R C_0: (a, b) = (p - q, p), and p > q >= 0 iff b >= a > 0.
   - C_2 = R C_1: (c, e) = (a - b, a), and b >= a > 0 iff c <= 0 < e.
   - C_3 = -C_0 = {p < q <= 0}, C_4 = -C_1 = {y <= x < 0} and C_5 = -C_2 = {x >= 0 > y}.

   For (x, y) != 0, exactly one case applies:
   - y > 0: x > y gives C_0, 0 < x <= y gives C_1, x <= 0 gives C_2.
   - y = 0: x > 0 gives C_0, x < 0 gives C_3.
   - y < 0: x >= 0 gives C_5, y <= x < 0 gives C_4, x < y gives C_3. ∎

**Transport.** Let phi = R^j composed with a translation. Then:
- phi maps G-edges to G-edges, by part 1.
- It preserves cross of differences, by det = 1, so D_{phi A, phi B}(phi P) = D_{A,B}(P).
- It maps open segments to open segments, since it is affine.

So phi maps admissible points, strings, simple strings, the fringe set of (F), the hypothesis cross(B-A, M-A) = 1 and
the quantity cross(P - A, e*) of sec. 5 (e* is mapped to the maximiser for phi(d)) to the corresponding objects for
(phi A, phi B). Every statement below is invariant, so **WLOG A = 0 and d = B = (p, q) with p > q >= 0**. Then
p >= 1, and A, B are adjacent iff d = e1, iff p = 1 (since p = 1 forces q = 0, and e3 is not in C_0).

## 3. The strip of admissible points

**Lemma O.** Omega = {P : 0 <= D(P) <= m - 1}. In normal form m = p.

*Proof.* D(P + e) = D(P) + cross(d, e), so min over neighbours of D(P + e) is D(P) - m. A strictly-right neighbour
exists iff D(P) - m < 0, iff D(P) <= m - 1 (integers). In normal form the heights cross(d, e) are:
- e1: -q
- e2: p
- e3: p - q
- -e1: q
- -e2: -p
- -e3: q - p

The maximum is p, because 0 <= q < p. ∎

So Omega is the set of lattice points with 0 <= py - qx <= p - 1.

A and B are in Omega themselves: D(A) = D(B) = 0, and A - e2, B - e2 are strictly right (D = -p). So the whole
path, endpoints included, lies in G[Omega], not just its interior.

The adjacent case is p = 1: Omega = {y = 0}, the line AB, and P_k = (k, 0).

**Lemma C (columns).** For each k in Z, Omega ∩ {x = k} = {P_k}, where P_k = (k, ceil(qk/p)). Also P_0 = A and
P_p = B.

*Proof.* We need py - qk in [0, p-1], i.e. y in [qk/p, (qk + p - 1)/p]. This interval has length (p-1)/p < 1. It
contains ceil(qk/p), since p ceil(qk/p) <= qk + p - 1 (integer ceiling). So it contains exactly one integer. P_0 = (0,0)
and P_p = (p, q). ∎

**Lemma P (path structure).**
1. P_{k+1} - P_k is in {e1, e3} for every k.
2. If P, P' are in Omega and P' - P is in E, then {P, P'} = {P_k, P_{k+1}} for some k.

So the subgraph of G induced on Omega is the bi-infinite path ... P_{-1} P_0 P_1 ..., isomorphic to Z with
nearest-neighbour edges.

*Proof.*
1. ceil(q(k+1)/p) - ceil(qk/p) is in {0, 1} because 0 <= q/p < 1. Ceiling is monotone and ceil(a + r) <= ceil(a) + 1
   for 0 <= r < 1.
2. Let e = P' - P. |cross(d, e)| = |D(P') - D(P)| <= p - 1 by Lemma O, which excludes ±e2 (height ±p). The
   remaining ±e1, ±e3 change x by ±1. By Lemma C, P = P_{x(P)} and P' = P_{x(P) ± 1}. ∎

This is the whole reason paths "leaving the strip behind A or beyond B" cause no trouble. There is no strip to
leave: all admissible points lie on one path, and the only route from A to B along a path graph is the direct one.

## 4. (U): existence and uniqueness of simple strings [proved]

**Lemma Z.** Let k_0, ..., k_n be integers with |k_{i+1} - k_i| = 1, pairwise distinct, with k_0 = 0 and
k_n = p >= 1. Then n = p and k_i = i.

*Proof.* Suppose some step is -1, and let i be the first such step (k_{i+1} = k_i - 1).
- If i >= 1, step i-1 was +1, so k_{i-1} = k_i - 1 = k_{i+1}. That contradicts distinctness.
- If i = 0, k_1 = -1. Let j be the first index > 1 with k_j >= 0 (one exists since k_n = p > 0). Then
  k_{j-1} <= -1 and k_j <= k_{j-1} + 1 <= 0, so k_j = 0 = k_0. That contradicts distinctness.

So every step is +1 and k_i = i. Since k_n = p, n = p. ∎

**Theorem (U).** For all lattice points A != B there is exactly one simple string from A to B. In normal form it is
(P_0, P_1, ..., P_p). If A and B are adjacent, it is (A, B).

*Proof.*
- Existence. (P_0, ..., P_p) has steps in E (Lemma P(1)), interior points in Omega (Lemma C), and distinct
  x-coordinates, so it is a simple string.
- Uniqueness. Let (Q^0, ..., Q^n) be a simple string. Every Q^i is in Omega: endpoints by Lemma O, interior points by
  definition. By Lemma P(2), consecutive Q^i are consecutive P_k. So k_i := x(Q^i) satisfies |k_{i+1} - k_i| = 1,
  with Q^i = P_{k_i} (Lemma C).
  - The k_i are distinct, because the Q^i are and k -> P_k is injective.
  - k_0 = 0 and k_n = p.
  - By Lemma Z, k_i = i, so the string is (P_0, ..., P_p).
- Adjacent case. p = 1 gives (P_0, P_1) = (A, B). ∎

**Corollary (closed form).** Let e* be any element of E maximising cross(d, ·). Then:
- string(A, B) = {P : 0 <= D(P) <= m - 1 and 0 <= cross(P - A, e*) <= cross(B - A, e*)};
- its points are ordered by cross(P - A, e*), which increases by exactly 1 at each step.

*Proof.* In normal form the maximisers are e2, and also e3 when q = 0. cross(P, e2) = x(P). On Omega with q = 0
(Omega = {y = 0}), cross(P, e3) = x - y = x. Then use Lemmas O, C and (U). The statement is transported by Lemma R. ∎

## 5. (F): left-fringe characterisation [proved]

**Theorem (F).** Let A, B be non-adjacent. Let F be the set of lattice points M != A, B with D(M) >= 0 such that
(a) M lies on the open segment AB, or (b) some G-neighbour N of M has D(N) < 0 and the open segments MN and AB cross.
Then F is the set of interior points of the string from A to B.

(The statement also holds, trivially, for adjacent A, B: both sets are empty. Without (U), "the" string makes no
sense. With (U) it's unambiguous.)

*Proof.* Normal form, so p >= 2 and the interior points are P_1, ..., P_{p-1} by (U).

Interior points are in F. Take M = P_k with 0 < k < p and y = ceil(qk/p). The point X = (k/p) d = (k, qk/p) lies on
the open segment AB, as 0 < k/p < 1.
- If D(M) = 0, then y = qk/p, so M = X and (a) holds.
- If D(M) > 0, put N = M - e2.
  - D(N) = D(M) - p <= -1, by Lemma O.
  - py > qk gives y > qk/p, and the ceiling gives y - 1 < qk/p.
  - So X = M - s e2 with s = y - qk/p in (0, 1), and X lies on the open segment MN. So (b) holds.

F is contained in the interior points.
- Case (a). M = t d with 0 < t < 1, D(M) = 0, so M is in Omega and M = P_k with k = x(M) = tp in (0, p).
- Case (b). Let e = N - M. Then D(M) = D(N) - cross(d, e) <= -1 + m = p - 1, so M is in Omega and M = P_k with
  k = x(M).
  - The crossing point is X = t d = M + s e with 0 < t, s < 1.
  - Taking x-coordinates, k = tp - s e_x, with e_x in {-1, 0, 1} for every e in E.
  - So -1 < k < p + 1, i.e. 0 <= k <= p.
  - k = 0 would give M = P_0 = A, and k = p would give M = P_p = B. Both are excluded, so 0 < k < p. ∎

Remark. (b) is only satisfiable with D(M) > 0 (sec. 1), so (a) and (b) are disjoint. The witness N = M - e2 in
normal form is the edge of maximal height e* reversed. Coordinate-free, the witness is M - e*.

## 6. (S81c): corrected concatenation [proved]

**Theorem (S81c).** Let A, B be non-adjacent, cross(B - A, M - A) = 1, and M on string(A, B). Then
string(A, B) = string(A, M) followed by string(M, B), with M counted once.

*Proof.* Normal form, A = 0, d = (p, q).
- Non-adjacent gives p >= 2.
- cross(d, M) = 1 gives gcd(p, q) = 1.
- M is not A or B (D(M) = 1), so by (U), M = P_k for some 0 < k < p.

*Coordinates (where det = 1 is used).* Since cross(d, M) = 1, (d, M) is a lattice basis: every P equals alpha d + beta M with integers
alpha = cross(P, M) and beta = cross(d, P) = D(P). Check: cross(alpha d + beta M, M) = alpha and
cross(d, alpha d + beta M) = beta.

For a general M with cross(d, M) = delta, the coefficients would be cross(P, M)/delta and cross(d, P)/delta, which
are rational. Unimodularity makes alpha and beta integers. Integrality is what drives every step below: each
contradiction is "an integer in an open interval of length <= 1 around an integer". The same coordinates also give
D'(P) = -alpha and D''(P) = alpha + beta - 1 with no denominator. Taking x-coordinates (x(d) = p, x(M) = k):

    x(P) = alpha p + beta k.                                                     (*)

For each j write P_j = alpha_j d + beta_j M. Then beta_j = D(P_j) is in [0, p-1] (Lemma O), and x(P_j) = j. Put
N_j = P_j - e2. Then x(N_j) = j and beta(N_j) = beta_j - p <= -1.

*Step 1: string(A, M) = (P_0, ..., P_k).* For the line AM, D'(P) = cross(M, P) = -alpha(P). Take 0 < j < k.
- D'(P_j) >= 0. If alpha_j >= 1, then by (*) j >= p + beta_j k >= p > j, a contradiction. So alpha_j <= 0.
- D'(N_j) < 0. By (*), alpha(N_j) p = j - beta(N_j) k >= j + k > 0, so alpha(N_j) >= 1.

So every interior P_j is admissible for (A, M). (P_0, ..., P_k) has steps in E (Lemma P) and distinct
x-coordinates, so it is a simple string from A to M. By (U), which also covers adjacent A, M, it is string(A, M).

*Step 2: string(M, B) = (P_k, ..., P_p).* For the line MB, D''(P) = cross(d - M, P - M). With
P - M = alpha d + (beta - 1) M,

    D''(P) = (beta - 1) cross(d, M) - alpha cross(M, d) = alpha + beta - 1.

By (*), with s = alpha + beta: x(P) = s p - beta (p - k). Take k < j < p.
- D''(P_j) >= 0. If s_j <= 0, then j = s_j p - beta_j (p - k) <= 0, since beta_j >= 0 and p - k > 0. That
  contradicts j > 0. So s_j >= 1.
- D''(N_j) < 0. Let s' = alpha(N_j) + beta(N_j). Then j = s' p - beta(N_j)(p - k) >= s' p + (p - k). If s' >= 1,
  then j >= 2p - k > p, a contradiction. So s' <= 0 and D''(N_j) = s' - 1 < 0.

So (P_k, ..., P_p) is a simple string from M to B, and by (U) it is string(M, B).

Concatenating gives (P_0, ..., P_p) = string(A, B). ∎

**Theorem (exact criterion).** Let A, B be non-adjacent and cross(B - A, M - A) = 1. The following are equivalent:
1. string(A, M) + string(M, B) = string(A, B).
2. M lies on string(A, B).
3. 0 < cross(M - A, e*) < cross(B - A, e*), where e* is the unique edge vector maximising cross(B - A, ·).

*Proof.*
- 2 => 1 is (S81c).
- 1 => 2: M is a vertex of the concatenation.
- 2 <=> 3: in normal form, primitive and non-adjacent force q >= 1 (q = 0 with gcd 1 means d = e1). Then
  p - q < p and q < p, so e2 is the unique maximiser: e* = e2. D(M) = 1 <= p - 1, so M is in Omega and
  M = P_{x(M)}. Since cross(M, e2) = x(M), M is on the string iff 0 < x(M) < p. Transport by Lemma R. ∎

So the Annals form (det = 1, no further hypothesis) holds exactly when M is in the "window" of the strip between A
and B, and fails for every other det-1 point. `strings_check.py` confirms this on every tested instance (6,108 failures
out of 6,108 off-string instances with |t| <= 3).

**Use for (CROSS).** L23 derives "T_i^- on the string" from an edge crossing via (F). Criterion 3 gives an
alternative: two linear sign conditions, cross(T - R^-, e*) > 0 and cross(R^+ - T, e*) > 0, with e* fixed by the
sector of R^+ - R^- (the sign pattern of cross(R^+ - R^-, e) over e1, e2, e3). This may be simpler than
case-splitting over crossing edges, since it uses one edge vector per sector instead of one per instance pattern.

## 7. The counterexample A = (0,0), B = (-1,1), M = (0,-1)

d = (-1, 1) is in C_2, and cross(d, M) = 1 (unimodular). The heights of d are:
- e1: -1
- e2: -1
- e3: -2
- -e1: 1
- -e2: 1
- -e3: 2

So m = 2 and e* = -e3 = (-1, -1). Omega = {D in {0, 1}}.

The window coordinate cross(P, e*) is:
- 0 at A;
- 1 at (-1, 0);
- 2 at B;
- -1 at M.

So string(A, B) = (A, (-1, 0), B). M is a strip point, as every det-1 point is when A, B are non-adjacent, but it
sits one column behind A. The concatenation therefore starts by stepping backwards out of the window to M. The second
half, string(M, B) = (M, (-1,-1), (-1,0), B), is the left fringe of a different line, MB, and swings around behind A.

That fringe passes through (-1, -1). D_{A,B}(-1,-1) = 2 > m - 1, so this point has no neighbour strictly right of AB
and is not admissible: the concatenation (A, M, (-1,-1), (-1,0), B) is not even a string from A to B. The triangle AMB
is unimodular and contains no other lattice point, so Pick's theorem is satisfied. The Annals step fails anyway,
because the strings of AM and MB need not stay inside the triangle AMB. Here string(M, B) leaves it through
(-1, -1) and (-1, 0).

The empty-triangle condition says nothing about where M sits *along* the strip, which is exactly what the
criterion in sec. 6 controls. The only failures with all coordinates of B and M in {-1, 0, 1} are this one and its
180-degree rotation (B, M) = ((1,-1), (0,1)) (`strings_check.py`, CE lines).

## 8. ADJ and the reduction in L23 REPORT [proved; nits]

**ADJ.** Let A, B be adjacent and cross(B - A, M - A) = 1. Then the only simple string is (A, B), and the
concatenation string(A, M) + string(M, B) is not a string from A to B.

*Proof.* In normal form d = e1 and m = 1, so Omega = {D = 0}, the line AB. M has D(M) = 1, is not admissible, and is
an interior vertex of the concatenation. ∎

My proof of (S81c) does not use ADJ.

**Scope (R14-1, referee 14).** The transfer from G to an Annals tiling needs c > 1. For c > 1 the touching graph
of the tiling is G (Thm 7.4). For c = 1 the touching graph is the square grid, not G. Strings in an Annals tiling are
therefore to be read with **lattice adjacency**: neighbours differ by ±v(P, C) for the parents P of C. For c > 1 this
is literally Annals' touching. For c = 1 it adds the diagonal ±(1 + i), and then the lattice-adjacency graph is G
again, after the same normalisation. Under this reading every statement of this file applies to every tiling,
c = 1 included.

**Check of L23's reduction.** REPORT sec. 9.8 and 10.3, and the docstrings of `s81_check.py` and
`annals_s81_inst.py`, state that after an orientation-preserving linear map the touching graph is G.
- This is correct, conditional on Thm 7.4 giving neighbour vectors ±w1, ±w2, ±(w1 + w2) with Lambda = Z w1 + Z w2.
- `annals_s81_inst.py` takes coordinates with respect to (w1, w2) and swaps them when det(w1, w2) < 0. The swap
  (x, y) -> (y, x) fixes E, so the composite is an orientation-preserving linear isomorphism Lambda -> Z^2 that maps
  the edge set onto E.
- Such a map preserves adjacency, the sign of cross (hence left/right), open segments and crossings, and ratios of
  areas. So "area det/2" becomes cross = 1, as used here.

Two nits in the ADJ remark of REPORT sec. 9.8 ("M is then the third vertex of the face AMB, and its neighbours lie on
its own row or on the line AB"):
- M need not be the third vertex of a face: any point at height 1 qualifies, e.g. d = (1, 0), M = (5, 1).
- M's neighbours lie at heights 0, 1 and 2, i.e. also on the row above.

The conclusion (none is strictly right, so the concatenation is not a string) is correct. The proof above covers every
height-1 M.

L23's `s81_check.py` restricts its search to the bounding box of A, B enlarged by 2. That search alone cannot
exclude a second simple string that leaves the box. (U) closes this gap: in normal form each P_k (0 <= k <= p) equals
X + s e2 with X = (k/p) d on the closed segment and 0 <= s < 1. Transported, every string point is X + s e* with
e* in E, so it lies in the bounding box enlarged by 1. L23's uniqueness [cert] is now backed by the proof.

## 9. Facts used (complete list)

1. Bilinearity and antisymmetry of cross; cross is invariant under det-1 linear maps.
2. Integer ceiling: for p >= 1, ceil(a/p) is the unique integer in [a/p, (a + p - 1)/p];
   ceil(a + r) - ceil(a) is in {0, 1} for 0 <= r < 1.
3. A pair (d, M) with cross(d, M) = 1 is a basis of Z^2, with coordinates alpha = cross(P, M) and
   beta = cross(d, P).
4. Discrete intermediate value property for ±1 walks in Z (inside Lemma Z).
5. Elementary facts on segments: an affine image of an open segment is the open segment of the images; the
   x-coordinate of a point of an open segment is the corresponding convex combination.

No Pick theorem, Euler formula, planarity or triangulation facts are used. The triangulation picture ("left vertices
of faces met by the open segment") is a reading of (F), not an input to its proof.

## 10. Independent check [cert]

`strings_check.py N T` was written from scratch and imports nothing from L23. It uses exact integers only. For every
d = (p, q) with max(|p|, |q|) <= N and A = 0, it checks:
- (U) by exhaustive DFS over simple paths whose interior is admissible, in a window extending 2 max(|p|,|q|) + 5
  columns behind A and beyond B. This is wider than L23's box and is where any path leaving the strip would show.
- The path-graph lemma: admissible points in the window induce a connected graph of maximum degree 2.
- (F) by the strict sign test, with candidates M over the bounding box of A, B enlarged by 3. Every fringe point is
  within distance 1 of the segment, so this box contains them all.
- (S81c) for **every** height-1 point on the string, for every primitive direction. This is exhaustive for the
  hypothesis in each direction, not sampled.
- The exact criterion of sec. 6 on all det-1 points M = u0 + t d with |t| <= T.
- The counterexample, and all small failures.

`python3 strings_check.py 20 3` (log `strings_check_20.log`):
- 1,680 directions; exactly one simple string each, and the path-graph lemma holds in all.
- (F) holds in all 1,674 non-adjacent directions.
- (S81c) holds in all 1,018 instances.
- The Annals form fails in 6,108 of 6,108 off-string instances, and the criterion holds on all 7,126.
- RESULT PASS.

At N = 12 the S81c count is 362, matching L23's `s81_check.py 12 3`.

## 11. Lean 4 / Mathlib estimate (not attempted)

Easy-to-moderate. Everything is integer arithmetic on ℤ × ℤ plus list reasoning. No analysis or topology is needed,
except a light treatment of open segments in (F), which can be phrased over ℚ.

| Piece | Lines (rough) | Notes |
|---|---|---|
| Definitions: E, cross, admissible, string as `List (ℤ × ℤ)` with `List.Chain'` and `Nodup` | 60-100 | |
| Lemma R and transport of every notion under R^j and translations | 150-250 | The most boilerplate-heavy part. The partition into 6 cones is `omega`-checkable case analysis. An alternative is to avoid WLOG and state Lemmas C/P coordinate-free with e* and a "forward" edge, at the cost of 6-way case splits inside proofs. |
| Lemmas O, C, P | 80-120 | `Int.ceil` or `Int.ediv`. Mostly `omega`, but products like p·y need `nlinarith` or explicit `Int.ediv` lemmas. |
| Lemma Z (simple ±1 walk is monotone) | 80-150 | List induction. The fiddliest combinatorial step. |
| (U), (F) | 150-250 | (F) needs the segment parametrisation over ℚ and the bound -1 < k < p+1 from t, s in (0, 1). |
| (S81c), criterion, ADJ | 100-180 | Nonlinear integer inequalities (alpha p + beta k) need `nlinarith` with hints or manual `mul_le_mul` steps. |

Total about 600-1,000 lines, in about 15 lemmas:
- R permutes E;
- det R = 1;
- cone partition;
- transport of admissibility, strings, crossings and cross;
- Lemma O;
- Lemma C;
- Lemma P(1) and P(2);
- Lemma Z;
- (U) existence and uniqueness;
- the closed form;
- (F) in each direction;
- the basis lemma for det 1;
- S81c Step 1 and Step 2;
- the criterion;
- ADJ.

Verdict: easy in content, moderate in boilerplate. Main risks are the WLOG transport and nonlinear arithmetic automation, not mathematical
content. A suitable first target is (U) + (S81c) in normal form only (skipping transport), which isolates the real
content in roughly 300 lines.
