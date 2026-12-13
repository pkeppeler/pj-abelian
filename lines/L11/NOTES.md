# L11: computer-assisted proof of the tiling inputs (G2), (G2')

Branch `claude/line-L11-containment`. Tags as in L10: **[proved]** (script exits nonzero on failure, log committed),
**[num]**, **[open]**. Inputs: L10 NOTES secs. 1-5, formulas as stated there.

## 1. Wall (G2')  [proved]  (script `wall_proof.py`, log `wall_proof.log`)

### 1.1 Statement (triangles T; the hexagon version is sec. 1.5)

**Theorem W.** For each wall family (top wall from Y_n, left wall from P_n, L10 sec. 3.1) and every depth, the Farey
contact triangles are pairwise interior-disjoint and lie strictly off the wall. More precisely, for Farey neighbours
a < b in [n, n+1] with r = k_b/k_a, w_a < w_b, Dw = w_b - w_a, every contact triangle of the subtree of [a, b] lies in
(w_a, 0) + Dw Pi(r), where

    Pi(r) = conv{ (0,0), (1,0), (1, r/(2(1+r))), (1/(1+r), 1), (0, 1/(2(1+r))) }.

In s = r/(1+r) in (0,1): Pi(s) = conv{ O=(0,0), E=(1,0), B=(1, s/2), Z=(1-s, 1), A=(0, (1-s)/2) }. Z is the root contact
z_ab; the roof edges AZ and ZB contain z_am and z_mb, i.e. T(s) is inscribed in the roof. Pi has vertical sides at the
two wall endpoints (the cusps of L10 sec. 3.1 (e)). Numerically this pentagon is exactly the tightest one of this shape:
the subtree hull's supporting lines through z_ab hit x = 0 and x = 1 at heights (1-s)/2 and s/2 (scratch check,
depth 16).

### 1.2 Normalised recursion (derived symbolically from L10 sec. 3.1 in general position, `wall_proof.py` Part 1)

z_ab = (1-s, 1); sW = (2-s)/3; left child: A_L(p) = sW p, s_L = 1/(2-s) in (1/2, 1); right child:
A_R(p) = (sW, 0) + (1-sW) p, s_R = s/(1+s) in (0, 1/2); z_am = A_L(z(s_L)) = ((1-s)/3, (2-s)/3),
z_mb = A_R(z(s_R)) = (1 - s/3, (1+s)/3). Everything is in Q(s): **tau-free, so no interval arithmetic is needed; the
inequalities below are certified exactly** (each a rational function of s whose numerator and denominator have
Bernstein-type coefficients of one sign: all coefficients of (1+t)^n p(t/(1+t)) >= 0; strict ones also by a Sturm
count of roots in (0,1)).

### 1.3 Lemma W (all s in (0,1); every item is a line of `wall_proof.log`)

(i) Pi(s) is convex (consecutive orientations s/2, s^2/2, s^2 - s + 1, (1-s)^2/2, (1-s)/2).
(ii) T(s), A_L Pi(s_L), A_R Pi(s_R) are contained in Pi(s) (45 orientation tests, each >= 0; the zeros are exact
    incidences: z_am on AZ, z_mb on ZB, child corners on the walls x = 0, x = 1, y = 0).
(iii) The line through z_am, z_mb has z_ab strictly on one side (orientation 4(s^2 - s + 1)/9 > 0) and every vertex of
    both child pentagons on the closed other side. Non-zero margins: >= 2/9 for the vertices away from z_am, z_mb
    (the values are 1/3, 2/9, (2s^2 - 5s + 5)/9, 2(s^2 - 2s + 2)/9, (2s^2 + s + 2)/9, 2(s^2 + 1)/9, all >= 2/9 on [0,1]); the child top corners
    (sW, 1/6) are at height 1/6 while T's bottom edge is at height 1/2 there.
(iv) A_L Pi(s_L) lies in {x <= sW}, A_R Pi(s_R) in {x >= sW}.
(v) T(s) lies in {y >= min(1, (2-s)/3, (1+s)/3)} subset {y >= 1/3}, strictly above the wall.

### 1.4 Proof of Theorem W from Lemma W

Induction on d: for every s in (0,1), the contact triangles of the depth-< d subtree (normalised) lie in Pi(s) and are
pairwise interior-disjoint. d = 1: T(s) subset Pi(s) by (ii). Step: the triangles of the depth-< d+1 subtree are T(s),
A_L of those of the depth-< d subtree at s_L, A_R of those at s_R (normalised recursion, affine in (w_a, Dw)). By
induction and (ii) all lie in Pi(s); two of them in the same child are interior-disjoint by induction (A_L, A_R are
similarities); one in each child are separated by x = sW (iv); T against a child triangle: separated by the line of
(iii). Off the wall: (v) and the same induction. Different unit intervals [n, n+1]: their subtrees lie in the strips
[w_n, w_{n+1}] x (0, Dw], interior-disjoint because the touches are strictly increasing in n (Part 2, arb at 200 bits
with tau, lam enclosed by exact-rational bisection: lam - mu in [0.34313...], tau X0 (1-lam) - Y0 (1-mu)/tau in
[0.41779...] > 0; left wall v_n = (tau X(n) + Y(n)/tau)/2 increasing trivially). Left wall: same family after the
swap xi <-> eta (L10 sec. 3.1). []

Cross-check [num] (Part 3): the real top-wall tree on [-1,0] and [-2,-1] to depth 12 (8190 triangles), seeds from
float tau, lam and the tree in exact rationals: every triangle lies in every ancestor's pentagon, 0 violations.

Remarks.
* Cover size / margin in the sense of the brief: no cover needed; the certificate is exact over all of (0,1). The
  only zero margins are the exact incidences listed in (ii)-(iv) (shared vertices z_am, z_mb, and the wall corners),
  which are polynomial identities, not numerical coincidences. Every non-incidence margin is a polynomial with a
  positive lower bound on [0,1]; the smallest one in the separation step (iii) is 2/9 (normalised units).
* r -> 0, r -> inf: Pi(s) extends continuously to s = 0, 1 (degenerating to a triangle), but the proof only needs
  s in (0,1), which the child maps preserve.
* The pentagon also bounds the whole subtree (contacts and wall endpoints), hence (given LPS (G1)) the wall gap
  G_W(a, b) itself, which sharpens L10's box [w_a, w_b] x [0, Dw].

### 1.5 Hexagon version (the actual target: LPS fill hexagons Z)  [proved]  (`wall_hex_proof.py`, `wall_hex_proof.log`)

Secs. 1.1-1.4 above are about the contact TRIANGLES T. The fill of an acute gap lives in the LPS hexagon
Z = z_ab + Dw/(3(1+r)) H(r), H(r) - z_ab = [(0,0), (-1,-r), (-2,-(2r+1)), (r-1,-2(r+1)), (2r,-(r+2)), (r,-1)] for
[z_ab, c_a, z_am, c_m, z_mb, c_b] (L10 Thm 5), which bulges past every edge of T. Redone for Z:
* Container Pi_Z(s) = conv{(0,0), (1,0), B, c_b, z_ab, c_a, A}, roof along Z's upper chain, A = line(z_am, c_a) at
  x = 0, B = line(c_b, z_mb) at x = 1. Exactly invariant again (all zero margins are exact incidences).
* Exact facts: z_am = A_L z_ab(child), z_mb = A_R z_ab(child), right angles of Z at the three contacts, and
  c_m = (sW, 1/3): the apex between the children sits directly above the touch w_m.
* Lemma WZ (all s in (0,1), exact Bernstein-type certificates in Q(s)): Pi_Z convex; Z, A_L Pi_Z(s_L), A_R Pi_Z(s_R)
  inside Pi_Z(s); Z and the left child container lie on opposite closed sides of the line z_am c_m (Z's side, the
  common tangent line at z_am), and the left container meets that line exactly in its edge [z_am, c_b(left)] (its
  vertices 3, 4 exactly on the line, all others strictly beyond, margins >= 2/27); same at z_mb with the line
  z_mb c_m; children on either side of x = sW; every vertex of Z has y >= 1/3 and 0 < x < 1 strictly.
* Consequences, all depths and all r: (1b) a parent and child hexagon (sharing z_am) have disjoint interiors and
  meet inside Z_child's side [z_ab, c_b] on the common tangent line z_am c_m; (1a) any other two hexagons are
  disjoint as closed sets: hexagons below the left child meet Z only inside Z_child's side [z_ab, c_b], while their
  own intersection with Z_child lies in Z_child's sides [z_am, c_m], [z_mb, c_m] (by the same lemma one level down),
  which are not adjacent to [z_ab, c_b] in the convex hexagon; hexagons in different children (or different unit
  intervals) lie in disjoint open strips (w_a, w_m), (w_m, w_b); (2) every Z lies in {y >= Dw/3} > 0, off the wall.

## 2. P side of (G2)  [proved, for triangles T (2.1-2.4) and for the LPS hexagons Z (2.5)]  (scripts `pside_proof.py`, `certify.py`; log `pside_proof.log`)

### 2.1 Statement

**Theorem P.** At every depth, the P-side Farey contact triangles of the seam construction are pairwise
interior-disjoint, and no seam point lies in the interior of any of them. More precisely, for Farey neighbours a < b
(r = k_b/k_a, increments dX, dY >= 0), every P-side contact and seam point of the subtree of [a, b] lies in

    S(a) + dX L_X Pi_X(r) + dY L_Y Pi_Y(r)        (Minkowski sum),

with L_X(x, y) = (x/2, (x + y)/2), L_Y(x, y) = (x/2, (y - x)/2) (inverse shear maps) and Pi_M(r) the pentagons below.

### 2.2 Pure modes look like the wall

In the shear frame (x, y) = (2 xi, 2(eta - xi)) (X mode, dY = 0) resp. (2 xi, 2(eta + xi)) (Y mode, dX = 0), with
S(a) = 0 and unit increment, the seam of [a, b] is the segment (0,0)-(1,0) and (`pside_proof.py` Part 1, derived from
L10 sec. 2.1 in general position):

    X mode: z_ab = (tau/(tau + r), (r tau + 1)/(tau + r)),  split sigma = sX(r);
    Y mode: z_ab = (1/(1 + r tau), (r + tau)/(1 + r tau)),  split sigma = sY(r);

children A_L(p) = sigma p (ratio 1 + r), A_R(p) = (sigma, 0) + (1 - sigma) p (ratio r/(1+r)). Same structure as the
wall (sec. 1), different contact and split. The pentagon is built the same way:
Pi_M(r) = conv{(0,0), (1,0), B, z_ab, A}, A = line(z_am, z_ab) at x = 0, B = line(z_ab, z_mb) at x = 1.
(Y mode is X mode at 1/r mirrored, since sY(r) = 1 - sX(1/r); both are checked independently anyway.)

### 2.3 Lemma P_M (M = X, Y; all s = r/(1+r) in (0,1))

Same items as Lemma W: (i) Pi_M(s) convex; (ii) T, A_L Pi_M(s_L), A_R Pi_M(s_R) inside Pi_M(s); (iii) the line
z_am z_mb has z_ab strictly on one side and both child pentagons on the closed other side; (iv) children on either side
of x = sigma. Each item is a rational function of (s, tau), certified by `certify.py`:
* numerator and denominator reduced exactly modulo 2t^3 - t^2 - 3t - 2 (irreducible, so a reduced polynomial is 0 iff
  the quantity is exactly 0: this is how the incidences, e.g. child apex = z_am, are recognised);
* Bernstein coefficients on [0, 1] (exact rational transform), each a polynomial of degree <= 2 in tau, enclosed in arb
  (200 bits, tau enclosed by exact-rational bisection, radius ~1e-58); all of one sign => sign on (0,1);
  otherwise bisect s (exact rationals). Denominators are also certified nonzero on the open interval.
Cover: 294 Bernstein cells over all 2 x 95 tests (most tests need no bisection). Smallest certified Bernstein
coefficient (unnormalised) 0.857. Geometric margins vanish only at s -> 0, 1, which are not in the family.
Mutation test (shrinking hL by 1%): the containment of z_am fails, as it should.

### 2.4 Common normals (Part 3) and the proof of Theorem P

* T_X and T_Y are positive homothets in real coordinates (L10 Thm 2; re-checked: z_mb - z_am and z_ab - z_am are
  parallel in the two modes, exactly mod the cubic, with positive dot product). So the separating line of (iii) has the
  SAME real direction in both modes. The shear maps have positive determinant, so the sign conditions transfer.
* The child-vs-child separator x = sigma is the vertical line xi = S_xi(m) in both frames.
* For general (dX, dY) >= 0: the real triangle is dX T_X + dY T_Y vertexwise, every child-subtree point is
  dX u + dY v with u, v in the mode child pentagons; the orientation with respect to the common line is a positive
  combination of the two mode orientations, so the separation survives. Induction on depth (lowest common ancestor,
  exactly as in sec. 1.4) gives pairwise interior-disjointness inside one unit interval. Seam points of the subtree
  (closure included: the polygons are closed) lie in the child polygons, hence outside int T at every node.
* Different unit intervals: every polygon lies in the slab S_xi(a) <= xi <= S_xi(b) and S_xi is strictly increasing
  (L10 Thm 1 (c)), so subtrees of different unit intervals are interior-disjoint. []

Cross-check [num] (Part 5): real tree on [-1,0] to depth 9 from L10's `l10core.Seam`, contacts as critical points of
P_a - P_b (independent code path): 511 nodes, 24582 point-in-polygon tests (all descendant contacts and seam points in
every ancestor's Minkowski polygon), 0 violations at tolerance 1e-9 (dX + dY).

Not claimed: disjointness of P-side triangles from Y-side ones (not part of (G2) as stated by L10; delta_check.py
tests each side separately).

### 2.5 Hexagon version  [proved]  (`pside_hex_proof.py`, `pside_hex_proof.log`)

Z = z_ab + c Lam_P H(r) (L10 Thm 5). In each pure-mode shear frame the container is the wall's:
Pi_Z = conv{(0,0), (1,0), B, c_b, z_ab, c_a, A}, roof along Z's upper chain, vertical sides at the seam endpoints.
Certified (exact mod the cubic, Bernstein + arb, 704 cells, smallest certified coefficient 0.817), both modes, all
s in (0,1): the hexagon contacts reproduce the children's z_ab exactly; Pi_Z convex; Z and both child containers
inside Pi_Z; Z and the left child container on opposite closed sides of Z's side line z_am c_m, the child container
meeting it exactly in its edge [z_am, c_b(left)] (others strictly beyond), same at z_mb; children on either side of
x = sigma; every vertex of Z strictly inside 0 < x < 1 and y > 0; z_am.x <= sigma <= z_mb.x. Common normals: the
side lines z_am c_m and z_mb c_m have the same real direction and orientation in both modes (Z_X, Z_Y homothetic).

General (dX, dY): the real Z is the Minkowski sum dX Z_X + dY Z_Y (homothets), the real child container
dX L_X Pi^L_X + dY L_Y Pi^L_Y; the orientation w.r.t. the common line is a positive combination of the two mode
orientations, so it vanishes only on the Minkowski sum of the two on-line edges, which is the real edge
[z_am, c_b(left)] = a side of Z_left. Hence, exactly as for the wall (sec. 1.5): (1b) parent/child hexagons meet only
on their common tangent line, inside Z_child's side [z_ab, c_b] (resp. [z_ab, c_a]); (1a) all other pairs are
disjoint as closed sets (non-adjacent sides of Z_child; open xi-slabs S_xi(a) < xi < S_xi(b) for different children
and different unit intervals). (2) Z avoids the seam: seam arcs lie in grandchild containers, which meet Z_node in
the empty intersection of two non-adjacent sides of Z_child; Z is connected, lies in the open slab, and contains a
point directly above S(m) (the vertical through S(m) crosses Z_X and Z_Y at y > 0, add them), so
Z subset {S_xi(a) < xi < S_xi(b), eta > f(xi)}, and these slabs lie in (0, 1/2).

## 3. Y side of (G2)  [proved for triangles T (3.1-3.6); hexagons Z: interior-disjointness proved (3.7)]  (scripts `yside_proof.py`, `bern2.py`, `certify.py`; log `yside_proof.log`)

### 3.1 Statement

**Theorem Y.** At every depth, the Y-side Farey contact triangles of the seam construction (c <= 0) are pairwise
interior-disjoint, and no seam point lies in the interior of any of them. This holds at every node, including nodes
with Lam_Y = 0 (degenerate triangle), so the L10 open item "Lam_Y != 0" is **not needed** for (G2).

### 3.2 Why convex containers cannot work (finding, `[num]`, L10's own code path)

At reachable nodes the subtree of a left child wraps more than a half-plane around its right endpoint S(m): node
[-1,-1/2], m = -2/3: the left-child subtree occupies directions [135, 323.1] deg around S(m), the right child [4.3, 45].
The convex hulls of the two child subtrees overlap (rel. area 2.5e-6) and the right-child hull covers 2.2% of int T;
at [-1/2, 0] the left-child hull covers 7.9% of int T. In the normalised model, child hulls overlap at 269 of 381
nodes of depth <= 6. Mechanism: Y contacts approach S(m) horizontally (L10 sec. 2.3), so a left child's floor runs
past S(m) underneath the right child. Any convex containment family fails; the containers must be non-convex.

### 3.3 The container family

Normalise dX + dY = 1, q = dY in [0, 1], S(a) = 0, r = s/(1-s). Every subtree point is affine in q for fixed s (L10
sec. 5), and the children are the same construction with (r', dX', dY', origin) = (1+r, sX dX, sY dY, 0) and
(r/(1+r), (1-sX) dX, (1-sY) dY, S(m)): in real coordinates the child maps are homotheties, so this is a
two-parameter self-similar family on the compact square (s, q) in [0,1]^2. Container = hexagon (CCW)

    S(a), A, Z = z_ab, B, S(b), Ap,
    A = Z + lambda (2r+1, 2) on eta = S_eta(a),   B = Z + mu (r+2, -2r) on eta = S_eta(b),
    Ap = apex of the 1-Lipschitz box over the seam chord (slope +1 through S(a), slope -1 through S(b)).

(2r+1, 2) and (r+2, -2r) are the edge directions of T at z_ab (L10 Thm 2, re-checked exactly), so A, B are defined
and continuous also across Lam_Y = 0. Horizontal edges at the endpoints play the role of the P side's vertical sides
(Y patches are tangent to the horizontal at seam points, L10 sec. 2.3). The hexagon has exactly one reflex vertex v,
moving S(b) -> B -> Z -> A -> S(a) as q increases; U = union of the 4 fan triangles from v.

### 3.4 Bands (Part 2)

The reflex vertex of the node and of both children changes only on curves q = g(s) where two hexagon vertices
coincide (A = S(a), A = Z, B = Z, B = S(b)); each such condition is linear in q, so g is an explicit rational function
of (s, tau). Together with Lam_Y = 0 these are 13 curves, of which two pairs coincide exactly (z_ab at height
S_eta(b) iff z_mb at height S_eta(m); z_ab at height S_eta(a) iff z_am at height S_eta(m): checked mod the cubic).
The 11 distinct curves are ordered on all of [0, 1] (certified), cutting the square into 12 bands with fixed reflex
pattern (node, left, right): SSS | SSb | bSb | bSz | bbz | zba | zba | aza | azs | aas | sas | sss (Lam_Y = 0
separates the two zba bands). In band k, q = g_k(s) + w (g_{k+1}(s) - g_k(s)), w in [0,1].

### 3.5 Lemma Y (Part 3; for every band and all (s, w) in [0,1]^2)

(i) Each of U_P, U_L, U_R is a valid fan: 4 fan triangles nonnegatively oriented, exterior wedge at v convex, and one
    consecutive pair of fan angles summing to <= 180 deg; this forces the total fan angle into [180, 360], so U is a
    simple star-shaped polygon and its complement is the union of 5 convex regions (the exterior wedge, and for each
    fan triangle the part of its cone beyond its outer edge). [This pair argument is valid for these HEXAGON
    containers (4 fan angles: one pair <= 180 deg and two angles < 180 deg give a total < 540 deg). It does NOT
    suffice for the octagons of sec. 3.7 (6 fan angles); there the three-arc test is used, see sec. 3.7. Referee 3b.
    These tests are closed (>= 0); this triangle-level lemma is superseded by the hexagon results, whose "valid fan"
    is defined in sec. 3.7 (three-arc test plus strictly positive orientations on the real pieces).]
(ii) Containment U_L, U_R, T subset U_P: every fan triangle of U_L, U_R and T avoids the interior of each of the 5
    complement regions of U_P (separating-line certificate: a bounding line of the region, or an edge line of the
    triangle with the region's vertices and recession directions on the other side). 45 relations per band.
(iii) T, U_L, U_R pairwise interior-disjoint: a separating line between every pair of pieces (an edge line of one
    of them; for two relations, in bands 4 and 7, a line through two other named points: Ap-B_L, S(m)-Z_R).
    24 relations per band.
Every condition is closed (>= 0), a polynomial in (s, w) over Q(tau) after clearing the (certified-sign) homogeneous
weights and the band denominator Qd^2 > 0, and is certified by `bern2.py`: exact reduction mod the cubic, exact
tensor-Bernstein coefficients on the box (fmpq_mat), signs by arb with tau enclosed to 1e-58, exact zeros recognised
exactly; boxes are quad-split when needed. Totals: 864 relations, 4 needed a split (into 7, 4, 4, 7 boxes),
3719 polynomials, 3500 Bernstein cells; smallest certified (unnormalised) Bernstein coefficient 4.5e-16 (decided at
200-bit precision; it is not a normalised geometric margin, and I have not computed one rigorously). Zero margins occur only
at exact incidences (shared vertices, collinear shared edges such as A_L on the edge S(a)A, Ap_L on S(a)Ap, z_mb on
ZB), recognised as exact zeros.

### 3.6 Proof of Theorem Y

Induction on depth exactly as in sec. 1.4, now with the non-convex containers: triangles of the subtree of a node lie
in U(node); two triangles are separated at their lowest common ancestor by (iii) (pieces of U_L, U_R, T), using
(ii) for the descendants. Seam points of a subtree are vertices of descendant containers, hence (closedness) the
seam arc of [a, m] lies in U_L, and int T misses it; seam points of other subtrees lie in containers with interiors
disjoint from U(node) (a polygon is the closure of its interior).

Different unit intervals (Part 4, 1D certificates in q on [0, q_0], q_0 = 0.436380 the q of [-1, 0]; q_n decreases
to 0): with C the open cone of directions (0, 135) deg at S(-n-1): (a) every vertex of U(I_n) lies in closure(C)
(convex), (b) no hexagon edge of U(I_{n+1}) meets C (so the simple polygon U(I_{n+1}) misses C), (c) S(-n-1) - S(-n-2)
lies in C (dX > dY). By (c), S(-m) + C^c is contained in S(-m+1) + C^c, so every U(I_m), m > n, lies in
S(-n-1) + C^c while U(I_n) lies in S(-n-1) + closure(C). All 17 conditions certified. []

Cross-check [num] (Part 5): real Y-side tree on [-2,-1] and [-1,0] to depth 8 from `l10core.Seam` (contacts as
critical points of Y_a - Y_b): 510 nodes, 25102 point-in-container tests (all descendant contact vertices, triangle
centroids and seam points in every ancestor's hexagon), 0 violations at tolerance 1e-9 (dX + dY).
Mutation tests (scratch copies, not committed): shrinking A toward Z by 3% makes 41 checks fail (containment).

Side results: lam = tau^2/(tau^2 + tau + 1), i.e. lam/mu = tau^2 exactly (Part 0). Each positive rational r has a
unique Calkin-Wilf path, so the reachable rho = dY/dX at r is rho_0 Phi(r) tau^(-2n); not needed for the proof, since
Lemma Y holds on the whole (s, q) square.

Not claimed: disjointness of Y-side triangles from P-side ones; the c > 0 / band side of the domain.

### 3.7 Hexagon version  [certified: interior-disjointness; `yside_hex_proof.py`, commit 665017c. Fill-level (1a)/(1b) via (II) in sec. 3.8 (18ddd60); (2) in sec. 4.2 (e1e4449)]

Z = z_ab + c Lam_Y swap(H(r)) (L10 Thm 5). Container: octagon S(a), A, c_a, z_ab, c_b, B, S(b), Ap, with A on the
line through c_a in direction (r+1, 1) (Z's side line at z_am) at eta = S_eta(a), and B on the line through c_b in
direction (r+1, -r) (Z's side line at z_mb) at eta = S_eta(b). These directions do not depend on the sign of Lam_Y, so
the family is continuous across Lam_Y = 0 (Z collapses to z_ab there).
* Bands: 15 curves q = g(s) (vertex coincidences A = S(a), c_a at height S_eta(a), c_b at height S_eta(b), B = S(b)
  for node and both children; Lam_Y = 0 of the node AND of each child, which is now structural because c_a and c_b
  swap sides when a child's hexagon flips), certified ordered on [0,1]: 16 bands.
* Per band and per octagon (node, left, right) the fan centre is chosen numerically among the 8 vertices and then
  certified. Pieces: 6 fan triangles per child, and Z itself (convex).
* Fan validity for octagons (corrected after referee 3b, B2): fan triangles >= 0, exterior wedge convex, and the
  six fan angles split into three consecutive arcs each of total angle <= 180 deg (cross(V_p - v, V_j - v) >= 0 for
  every j in an arc). Then the total is <= 540, and with the convex exterior wedge it lies in [180, 360]: winding 1.
  (The earlier "one consecutive pair <= 180" condition of sec. 3.5 only bounds the total by 900 deg for six angles.)
* Valid fan, final definition (referee 3b, degenerate-fan audit): the three-arc winding test AND, strictly on each
  real piece, every fan-triangle orientation and the exterior-wedge orientation > 0. Strictness gives: no vertex at
  the centre, no collinear triple, every sector and the exterior wedge strictly between 0 and 180 deg (needed by the
  vertex-plus-recession description of the complement regions), and winding 1 at every real node.
  This yside_hex_proof.py run uses only the closed (>= 0) test on its 16 bands. On the three real curves j = -3, -2,
  -1, which are band boundaries, its chosen fan centres coincide with another vertex (B_R = S(b), B = S(b),
  B_L = S(m)). Therefore Lemma Y (ii)/(iii) is re-certified ON THE REAL PIECES in ystrict_proof.py, with strictly
  non-degenerate fans (the same fans as for S1-S4), adopted from referee 3b's degenerate_fix.py. Interior
  disjointness on the real parameter set (FI-Y) rests on that run, not on any continuity argument.
* (Commentary only, no result depends on it.) On band boundaries the closed conditions of this run would pass to the
  boundary by Hausdorff continuity of the unions of fan triangles; this is not needed, since the real set is covered by
  ystrict_proof.py with strict fans.
* Certified: 2272 relations (containment of every child piece and of Z against the 7 complement regions of U_P;
  separation of every pair among Z, left pieces, right pieces), 28 relations needed band splits (4 to 31 boxes),
  11591 polynomials, 11294 Bernstein cells, smallest certified (unnormalised) Bernstein coefficient 12.0. Four relations
  use a separating line through two named points (band 4 and 11: A_R-B_L; band 7: z_am-c_m, i.e. Z's own side line
  at the shared contact, zero margin; band 8: Ap-z_mb).
* Unit intervals: the 135-degree cone argument of sec. 3.6, redone for the octagons (all 8 edges of U(I_(n+1)) miss
  the open cone; all vertices of U(I_n) in its closure; dX > dY): certified on [0, q_0].
* Cross-check [num]: real tree on [-2,0] to depth 8: 35860 point-in-container tests (hexagon vertices including the
  apexes, centroids, seam points), 0 violations.
Consequence (induction as in sec. 3.6): Y-side hexagons of distinct triples have pairwise disjoint interiors at all
depths, and no seam point lies in the interior of any of them. The remaining Y-side items are done elsewhere: (II) and with it fill-level (1a)/(1b) in sec. 3.8 (commit 18ddd60),
(2) in sec. 4.2 (e1e4449), (alpha_Y) in secs. 4.3/4.5 (1bbc107, f49074c), (beta3) for the top wall in sec. 4.1 (52a7fab).

### 3.8 Contact injectivity (II) on the Y side  [certified: `ystrict_proof.py`, 18ddd60; the first run's two failures and their resolution are described below]

Route agreed with the orchestrator/L10: fills meet dZ only at their contacts, so interior-disjointness (3.7) plus
(II) "contacts of distinct Farey pairs are distinct points" gives the fill-level statement. (II) follows from four
strict point facts at every node mu (contacts z = z_ab(mu), z_am, z_mb; grandchild contacts g):
(S1) z strictly outside U_L and U_R; (S2) z_am strictly outside U_R, z_mb strictly outside U_L; (S3) the four g strictly
inside U_mu; (S4) left g strictly outside U_R, right g strictly outside U_L. (Ancestor/descendant pairs by S1; pairs in
different subtrees: depth 1 by S2, depth 2 by S4, deeper ones lie in int U(grandparent) by S3, which misses U_R.)
They are certified only on the REAL parameter set: Q = rho (r+tau)/(r tau+1) takes the values rho_0 tau^(2j) (L10
Thm 4), i.e. the 2D regions Q <= rho_0/tau^2, Q >= rho_0 tau^4 and the curves Q = rho_0, rho_0 tau^2 (near Q = 1
S1 genuinely fails: z_ab = z_am = z_mb at Lam_Y = 0). Strict 2D criterion (bern2.Cert2.positive): all Bernstein
coefficients >= 0 and positive edge/corner coefficients on every real edge; s = 0, 1 and q = 0, 1 are not real.
Observation (exact): the curve Q = rho_0/tau^2 coincides with the transition curve L4.

Result: 106 of 108 relations certified. **Two fail**, mirror images of each other: S3 for the right child's z_mb in band
1 (s -> 0, i.e. r -> 0) and for the left child's z_am in band 18 (s -> 1). Diagnosis [num]: as s -> 0 the grandchild
contact converges to the fan centre v = S(b) of U_mu, and its direction from v appears to approach the boundary of the
exterior wedge at one value w* of the band coordinate; every certificate tried (single fan triangle, two adjacent
triangles, "inside all outer edges and outside W") has margin -> 0 near (s, w) = (0, w*). Not resolved; candidates:
an asymptotic expansion in s at that corner, or replacing S3 for these two grandchildren by a different
interior statement (e.g. at the great-grandparent).
Unit intervals for (II): the three contacts of I_n are strictly inside the open 135-degree cone at S(-n-1) and
strictly outside the closed one at S(-n) [num: margins 0.078, 0.0069]; certified later in `yunit_contacts.py` (sec. 4.4).

**Update (L10 NOTES 12.2/12.4).** The S3 degeneracy sits at Q = tau^(-5) (mirror tau^5), which is NOT real. The real
set Q = rho_0 tau^(2j) is now split as: the 2D region j <= -3 (exactly band 0: the curve Q = rho_0 tau^-6 coincides
with the transition curve R4, certified), the curves j = -2, ..., 3 (j = -2, -1 coincide exactly with P4, L4), and the
2D region j >= 4 (Q >= rho_0 tau^8). Near r -> 0 on j <= -3 the grandchild contact is strictly inside U_mu, but at
second order: about 0.019 s^2 from the edge c_b B, matching L10's exact a2(q) (cross(u, g - B) = a2 r^2 + O(r^3)).
The strict criterion handles the exact s^2 factor (exactly vanishing edge coefficients at the non-real edge s = 0).
**Result (after referee 3b's B2 fix and degenerate-fan audit): all 108 strict relations S1-S4 certified on the real
set, and Lemma Y (ii)/(iii) re-certified on the same real pieces with the same strictly non-degenerate fans: 1210
relations** (5831 polynomials, 5688 cells in total, smallest certified coefficient 244.9). Pieces: the open-topped 2D region j < -3, the curves j = -3, ..., 3,
and the 2D region j >= 4. On each piece the fan of every container is certified with the three-arc winding test and,
strictly on the piece, every fan-triangle orientation and the exterior-wedge orientation > 0 (this replaced an
earlier, weaker strict check that no vertex coincides with the fan centre; the earlier run's smallest certified
coefficient 14.7 came from those removed squared-distance tests, re-measured: 14.740). On the curves j = -3, -2, -1 one octagon vertex
coincides exactly with another (B_R = S(b), B = S(b), B_L = S(m): certified identities), so that container is a
heptagon there and is certified as such (the previous run, without this, failed exactly on these three curves). With the fill reduction this gives Y-side (II) and hence fill-level (1a)/(1b); also the inputs
gating secs. 4.2 and 4.4 are now in place.

## 4. Lemma G items

### 4.1 (beta3), top wall: every top-wall hexagon lies strictly below the seam graph  [certified: `topwall_beta3.py`, 52a7fab]

All top-wall hexagons of [n, n+1] lie in the root container Pi_Z (sec. 1.5). The seam is a strictly 1-Lipschitz graph
(L10 Thm 1 (d)), so each seam point P gives f(x) >= P_eta - |x - P_xi| (strict off P_xi); a roof segment is below f
if both endpoints are below one such cone. Normalising [-1-k, -k] by lam^k, every point is affine in
eps = (mu/lam)^k = tau^(-2k); real values eps = 1 or eps in (0, tau^-2]. Seam points: Farey points of the unit interval
to depth 5 (33 points, exact in Q(tau)), plus those of the next unit interval for k >= 1. Each of the 4 roof segments
is split into 4 pieces, each certified below one cone: eps = 1 by exact arb signs, eps in [0, tau^-2] by the 1D
Bernstein certificate plus exact endpoint signs. Smallest numeric margin 0.038 (normalised; Dw = 0.209 at k = 0).
This covers all n at once, including n -> -inf (eps -> 0). Mutation test: raising z_ab by 0.06 gives 10 failures.

### 4.2 (2) for the Y side  [proved: argument below, inputs certified in secs. 3.7, 3.8 and `yside2_parts.py` (e1e4449); reviewed by L10 (NOTES 12.6) and referee 3a]

Fill-level argument (what Lemma G uses): (i) every fill R avoids the seam: points of R other than its contacts lie
in int Z subset int U(node), which misses every container of a disjoint subtree, hence every seam point there; seam
points of the node's own subtree lie in the child containers, which meet R only at contacts; contacts are not seam
points. (ii) The fills of one unit interval form a connected set (parent and child fills share their contact).
(iii) The root contact z^Y(I_n) lies strictly below the seam, i.e. eta < f(xi) (throughout, "below the seam" means eta < f(xi)). (iv) Every unit container lies in {eta > 0}, {xi > 0} and in
{xi < 1/2}, except the vertex S(0) = (1/2, beta) for n = -1. Then each fill lies in the component {0 < eta < f(xi)}.
Certified here: (iii) by Lipschitz cones of exact seam points (margins 0.038 at eps = 1, 0.065 for eps <= tau^-2),
(iv) all octagon vertices (eta > 0, xi > 0, xi < 1/2), both eps cases. Node-level cones do NOT work for (iii) at every node (they fail for
Y-dominated nodes, q -> 1, where z^Y lies far left of its own interval), which is why the argument goes through
connectivity. Inputs "contacts are not seam points" and the deeper cases of (i) come from S1-S4 (sec. 3.8), now certified on the
real set. (L10 NOTES 12.6 reviewed this argument; the xi > 0 condition was added at its request.)

### 4.3 (alpha_Y), (alpha_P): seam vs wall containers, interior disjointness  [certified: `alpha_proof.py` 1bbc107, `alphaP_proof.py` ecbe4f5]

Top wall vs seam-Y (Y container of I_m, wall container of [n, n+1]), eps-family as in 4.1:
* n <= m-2 or n >= m+1: vertical lines; all Y_m octagon vertices have w_(m-1) <= xi <= w_(m+1).
* n = m-1: the horizontal line eta = S_eta(m): wall_(m-1) vertices have eta <= S_eta(m), Y_m vertices >= (exact
  zero margin: the two containers touch along it).
* n = m: z_wall(m) = z^Y(m) identically in eps; for m <= -2 the line through z of direction (1,1) (the shared tangent
  ray) separates all vertices; for m = -1 (eps = 1) each of the 6 fan triangles of the Y octagon is separated from
  the convex wall container by an exact line (z c_b, S(a) z, A z, c_a z).
Left wall vs seam-P (P container = Minkowski sum, vertices among 49 sums; left-wall heptagon with (along, height) =
(eta, xi)):
* n <= m-1: wall heights <= Dv_(m-1) <= S_xi(m) <= xi on the P container (Dv_n increasing in n, checked).
* n >= m+1: P-container eta <= v_(m+1).
* n = m: z_wall = z^P identically; the line through z of direction (1,1) separates (all m, including m = -1).
Hence seam-Y vs top-wall and seam-P vs left-wall hexagons have pairwise disjoint interiors, for all unit intervals.
Contact distinctness across families away from z_(n,n+1): certified in sec. 4.5 (`crosscontacts.py`, f49074c).

### 4.4 Unit-interval part of (II), Y side  [certified: `yunit_contacts.py` 8299b02; deeper contacts via S3, sec. 3.8 (18ddd60)]

For every n: the three root contacts z_ab, z_am, z_mb of I_n = [-n-1, -n] lie strictly inside the open 135-degree
cone at S(-n-1) and strictly outside the closed cone at S(-n). The violated side of the second cone switches with
q = q_n: certified on q/q_0 in [0, 1/2] and [1/2, 1] for z_ab, [0, 1/3] and [1/3, 1] for z_mb, by 1D Bernstein plus
exact endpoint signs. With the cone nesting of sec. 3.6/3.7 (U(I_m) in S(-n-1) + C^c for m > n, in S(-n) + closure C
for m < n), no root contact of I_n lies in another unit container. Deeper contacts of I_n lie in the interior of a
container inside U(I_n) by S3 (sec. 3.8), hence outside all other unit containers. S3 is certified on the real set (sec. 3.8), so the
unit-interval part of (II) holds.

### 4.5 Cross-family contact distinctness  [certified: `crosscontacts.py`, script 0525507, log f49074c]

Containers of seam and wall families meet only on the separating lines of 4.3. Contacts on them:
* vertical/horizontal strip lines: wall contacts lie strictly inside the open strips of their nodes (sec. 1.5);
* (Y m, wall m-1), eta = S_eta(m): non-root wall contacts are strictly lower (heights contract by sW, 1 - sW < 1);
  the root wall contact z_(m-1,m) equals the root Y contact of I_(m-1), strictly outside U(I_m) (4.4);
* (Y m, wall m) and (P m, left wall m), the (1,1) line l through the shared contact: every vertex of both child
  containers of either root lies strictly on its own side of l (all m via the eps-family; Y m = -1 by exact strict
  separating lines between fan pieces), so only z_(m,m+1) is on l;
* (P m, left wall m-1): Dv_(m-1) < S_xi(m) strictly, so those containers are disjoint.
Hence contact points of different families coincide only at the shared z_(n,n+1).
