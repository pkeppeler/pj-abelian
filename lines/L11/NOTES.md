# L11: computer-assisted proof of the tiling inputs (G2), (G2')

Branch `claude/line-L11-containment`. Tags as in L10: **[proved]** (script exits nonzero on failure, log committed),
**[num]**, **[open]**. Inputs: L10 NOTES secs. 1-5, formulas as stated there.

## 1. Wall (G2')  [proved]  (script `wall_proof.py`, log `wall_proof.log`)

### 1.1 Statement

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

## 2. P side of (G2)  [proved]  (scripts `pside_proof.py`, `certify.py`; log `pside_proof.log`)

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
