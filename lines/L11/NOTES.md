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
