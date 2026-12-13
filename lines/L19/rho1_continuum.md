# L19 / Task 1: the continuum limit at rho = 1 (square boards), written

Branch `claude/line-L19-kaiser`. Status words as in `lines/L9/PROOF.md`: **Lean**, **cert**, **written**, **cited**; plus
[exact] (sympy reduction mod the cubic, `rho1_checks.py`) and [num] (floating point, stated precision). Nothing in this
file has been refereed. Paths: L9 = `lines/L9/{PROOF,NOTES}.md`, L10 = `lines/L10/NOTES.md`, L11 = `lines/L11/NOTES.md`,
L17 = `lines/L17/NOTES.md`.

Notation as in L17: tau = real root of 2t^3 - t^2 - 3t - 2, K = tau^2 + tau + 1, lam = tau^2/K, mu = 1/K. Square
W x W grid, n = W + 1, Omega = (0, 1)^2, top-left quadrant Q = [0, 1/2]^2, xi from the left wall, eta down from the top
wall, units of n. kappa := 1 - 1/tau = 0.4168436263.

**Referee status.** Refereed by referee 6 (`docs/referee_6.md`, fe7d132, on claude/sleepy-newton-ik980m): no class A;
K1 correct modulo C2, K2 correct given R1, R1's new steps sound. Findings B1, B2, C1-C8 are addressed in this version
(B1: sec. 1 of THEOREM.md, u_m = Ustar; B2: THEOREM.md 2.3 and 4; C1-C4, C6: THEOREM.md 2.1, 2.2, 4, 7; C5, C8:
rho1_continuum 4.3 and THEOREM.md 0.1; C7: rho1_continuum sec. 5 ledger).

---------------------------------------------------------------------------------------------------------------------

## 0. Statement

**Theorem R1 (rho = 1).** Let u_1 be the T1 limit on Omega = (0, 1)^2 (PROOF.md Step B with rho = 1: u_n -> u_1
uniformly on cl Omega, u_1 the unique viscosity solution of D^2 u in dGamma_3, u = 0 on dOmega). Let u*_1 be L17's
u*_rho at rho = 1, i.e. L10's construction with integer-level amplitudes **X0 = 1/tau, Y0 = 0** (sec. 1), reflected
from Q to cl Omega in xi = 1/2 and eta = 1/2. Then

    u_1 = u*_1   on cl Omega.

In particular, with xiL = 1/(2 tau) = 0.2915782 and Pi_full = [xiL, 1 - xiL]^2 (a square of side kappa):
* u_1 = q_0 := (xi - 1/2)^2/2 + (eta - 1/2)^2/2 + k0, k0 = -1/8 - xiL^2/2, on Pi_full: D^2 u_1 = I there;
* u_1 = P_0 := q_0 + (xi - xiL)^2/2 on the region P_0 (sec. 1.2), which is a Jordan domain containing the open rectangle
  (Dv, xiL) x (0.38, 1/2] (Dv = (1 - lam)/2 = 0.2400), and its reflections: Delta u_1 = 3 there. So every open set that
  contains Pi_full contains an open set on which Delta u_1 = 3 (used for the upper bound in THEOREM.md).

**Status: written, conditional on PROOF.md's trust base (sec. 0.1 there): C1 (in full, including C1(a)(a2), now under
review), C2, C3, the certificates named in the ledger (sec. 5) at the parameter value eps = 0, and the written steps of
PROOF.md, plus the new written steps of this file (secs. 2-4), which are unrefereed.** No new certificate is needed.
The proof is PROOF.md's Step D with the band replaced by the pillar; Steps A and C are not used.

What is genuinely different from the band proof (everything else is the band proof read at eps = 0, with h replaced by
1/2 and the axis point S(0) replaced by the pillar corner):
1. the centre: pillar Pi = [xiL, 1/2]^2 carrying q_0, P_0 bounded by the pillar's left edge and the axis eta = 1/2,
   Y_0 by its top edge and the axis xi = 1/2 (L17 1.2, proved there for every rho);
2. Lemma G1 (sec. 3), the rho = 1 version of L10 Lemma G, and its three new numerical facts, now exact (sec. 2);
3. the Y side is the transpose of the P side (sec. 1.3), so no Y-side certificate is used;
4. Theorem I is used in its rho = 1 form (sec. 4): two axes, no P6.

---------------------------------------------------------------------------------------------------------------------

## 1. The construction at rho = 1

### 1.1 Data  [proved: L17 1.1-1.3, `decouple_proof.py`; exact re-check `rho1_checks.py` Part 1]

L10's construction (seam by the mediant rule, Ford families P_c, Y_c, wall families, LPS fills of the acute gaps) with
X(-k) = X0 lam^k, Y(-k) = 0, X0 = (rho + 1)/(2 tau) = 1/tau. Consequences, each [exact]:
* Y = 0 at every Farey point (the mediant rule is linear and homogeneous in Y), so I_Y = I_Y2 = 0 and
  S_xi = S_eta = X/2: **the seam is the diagonal segment** {(s, s) : 0 <= s <= xiL}, S(0) = (xiL, xiL),
  xiL = X0/2 = 1/(2 tau). (L10 Theorem 1 (c) holds with equality, |S_eta(c') - S_eta(c)| = S_xi(c') - S_xi(c); the
  strict form is not used below, since the seam is explicit.)
* I_X(0) = tau X0 = 1 (PROOF.md 4.2's geometric series, mod the cubic), so the left-wall touches are
  v_{-k} = I_xi(-k) = lam^k/2 and the top-wall touches w_{-k} = lam^k/2. In particular **v_0 = w_0 = 1/2**: P_0 touches
  the left wall at the axis point (0, 1/2), Y_0 the top wall at (1/2, 0).
* Centre (L17 1.2, all rho; here etaT = xiL): Pi = [xiL, 1/2]^2 with u* = q_0 (Hessian I); P_0 = q_0 + (xi - xiL)^2/2,
  Y_0 = q_0 + (eta - xiL)^2/2. C^1 along xi = xiL (P_0 | q_0) and eta = xiL (Y_0 | q_0), rank-one differences;
  d_xi = 0 on xi = 1/2 for q_0 and Y_0, d_eta = 0 on eta = 1/2 for q_0 and P_0; P_0(0, 1/2) = 0 with zero gradient
  along the wall (pin); Y_0(1/2, 0) = 0 likewise.

### 1.2 Regions of Q (to be proved in sec. 3)

* Pi = [xiL, 1/2]^2;
* C_P = {(xi, eta) : 0 <= xi <= xiL, xi <= eta <= 1/2} (closed trapezoid: left wall segment [(0,0),(0,1/2)], axis
  segment [(0,1/2),(xiL,1/2)], pillar left edge [(xiL,1/2),S(0)], seam [S(0),(0,0)]);
* C_Y = its transpose {0 <= eta <= xiL, eta <= xi <= 1/2}.
Q = Pi u C_P u C_Y, with pairwise disjoint interiors (elementary). P_0 is the Jordan domain bounded by
S(0) -Gamma^S_{P_0}(-1)-> z^P_{-1,0} -Gamma^L_{P_0}(-1)-> (0, 1/2) -[eta = 1/2]-> (xiL, 1/2) -[xi = xiL]-> S(0)
(L17 1.2), Y_0 its transpose.

### 1.3 Transposition  [proved: algebra; num cross-check]

With Y = 0, the piece formulas of l10core / l17core give Y_c(xi, eta) = P_c(eta, xi) for every Farey c (L17 9.1:
P_c has coefficients (1 + 1/k^2, 1, c, -I_eta - S_xi/k^2, -I_xi, R + S_xi^2/(2k^2)), Y_c has
(1, 1 + 1/k^2, c, -I_eta, -I_xi - S_eta/k^2, R + S_eta^2/(2k^2)); with S_xi = S_eta and I_xi = I_eta these are
transposes). The top-wall family is seeded by Y_n and the left-wall family by P_n (L10 Thm 3, the same recursion with
the coordinates swapped), so **top wall = left wall transposed**. The LPS fill of a transposed triple is the transposed
fill (Gamma_3 is invariant under (x, y) -> (y, x), which maps integer witnesses to integer witnesses; as in PROOF.md 4.3,
define the fill of the image gap as the image of the fill). Hence **u*_1(xi, eta) = u*_1(eta, xi)** on Q, and every
Y-side object (seam-Y hexagons, top-wall hexagons, Y_c patches, gaps, chains) is the transpose of the corresponding
P-side object. [num cross-check, `rho1_checks.py` Part 2: Y_c vs P_c^T at 1025 Farey points of [-1, 0] and the two wall
families on [-1, 0], [-2, -1]: identical in float64.]

### 1.4 Homothety: the band certificates at eps = 0 cover rho = 1  [proved]

L11's unit-interval certificates normalise level k by its X increment and write the Y amplitude as eps times the band
value; eps = 0 is the pure X mode. At rho = 1 the Y amplitude is 0 at every level, and every object entering the
certificates (seam points, contacts, Ford-piece linear parts, hexagon vertices, wall touches v_c, w_c and increments
Dv, Dw) is linear in the X-mode data (L17 1.1), hence equals s_k times the eps = 0 normalised object, with a scale
s_k > 0 per level. Every certified relation is a sign of a quantity homogeneous of degree 1 (or a ratio, or an
orientation) in those objects, so it is invariant under positive homotheties centred at the corner. Hence **every
certificate that covers eps = 0 at every level covers rho = 1.** Checked per row in sec. 5. The comparisons with fixed
lines (eta < h in the band, here eta < 1/2 and xi < xiL) are NOT homothety invariant and are done exactly in sec. 2.

---------------------------------------------------------------------------------------------------------------------

## 2. The exact facts that replace E1-E3, B1, B2  [exact, `rho1_checks.py` Part 1, log `rho1_checks.log`]

* (E1') w_0 = 1/2 and (E2') v_0 = 1/2 (sec. 1.1).
* (E3') The seam is the diagonal segment from the corner (0, 0) to S(0) = (xiL, xiL), xiL = 0.2915782 < 1/2. It meets
  the walls only at the corner, and the closed pillar only at S(0).
* (B1') L10 (B1), which is amplitude-free: left-wall hexagons of a Farey interval [c, c'] in [n, n+1] lie in
  (0, Dv_{c,c'}] x (v_c, v_c') with Dv_{c,c'} = v_c' - v_c <= v_{n+1} - v_n. Since v_{-k} = lam^k/2 the largest
  increment is that of [-1, 0]: **Dv = (1 - lam)/2 = 0.2400204 < xiL = 0.2915782** (margin 0.0515578). So all
  left-wall material lies in {0 < xi < xiL, eta < 1/2}. Top wall: the transpose.
* (B2') L10 (B2), amplitude-free: seam-P hexagons of [a, b] lie in the open strip S_xi(a) < xi < S_xi(b), with
  eta <= eta(z^P_ab), and every subtree contact has eta below its parent's z_ab. S_xi(b) <= S_xi(0) = xiL, and the
  largest root contact is z^P_{-1,0} = (0.2400204, 0.3799898) (pure X mode, r = 1: shear point (tau/(tau+1), 1),
  L11 2.2), **eta(z^P_{-1,0}) = 0.3799898 < 1/2** (margin 0.1200102); deeper unit intervals scale by lam^k. So all
  seam-P material lies in {0 < xi < xiL, eta < 1/2}. (L17 2.4 quotes 0.380 for this number.)
* (B4) at z^P_{n,n+1}: amplitude-free (Lam_P > 0, Dv > 0), unchanged.
* Below the seam: seam-P hexagons lie in {eta > f(xi)} = {eta > xi} (FI-P, L11 2.5, for all dX, dY >= 0, so in
  particular dY = 0); left-wall hexagons lie on the P side (G-b3L, L10 12.1, affine in eps on [0, 1], eps = 0 included).

So **all P-side material (seam-P and left-wall hexagons, hence fills and chains) lies in the open set
int C_P u (relative interiors of the left wall segment, at the touches only)**, precisely: in
{0 < xi < xiL, xi < eta < 1/2} except for wall touch points (0, v_c) and seam points S(c), which lie on dC_P.
[num cross-check, Part 2: 1022 P-side hexagons of depth 9 on [-1, 0] and [-2, -1]: max xi = 0.291578 (-> xiL only at
S(0)), max eta = 0.379990, min (eta - xi) = 5e-8 > 0 (-> 0 only at seam points).]

---------------------------------------------------------------------------------------------------------------------

## 3. Lemma G1 (Lemma G at rho = 1)

**Lemma G1.** Under secs. 1-2 and the certified inputs of sec. 5 (all at eps = 0), Q is the union of the closures of:
Pi; P_0 and Y_0; the integer patches P_n, Y_n (n <= -1); the gap regions G^P(n, n+1), G^L(n, n+1) and their transposes
G^Y(n, n+1), G_W(n, n+1) (n <= -1); and the corner point. Their interiors are pairwise disjoint, each closed region is
bounded by the Jordan curve listed in L10 11.3, except:
* Pi: the square [xiL, 1/2]^2;
* P_0: S(0) -Gamma^S_{P_0}(-1)-> z^P_{-1,0} -Gamma^L_{P_0}(-1)-> (0, 1/2) -[eta = 1/2]-> (xiL, 1/2) -[xi = xiL]-> S(0);
* Y_0: the transpose of P_0.
Inside each gap, L10 Lemma T gives the tiling into fills, Ford patches and subgaps, as in the band proof.

Proof (sequential cross-cuts; compare L10 11.3 step by step).

**Step 0 (pillar).** The polygonal arc K0 = [(xiL, 1/2), S(0)] u [S(0), (1/2, xiL)] has its endpoints on dQ (on the
axes eta = 1/2 and xi = 1/2) and its relative interior in int Q (0 < xiL < 1/2). It is a cross-cut of the closed
square Q: Q = Pi u Q', Pi = [xiL, 1/2]^2, Q' = cl(Q \ Pi). Nothing but q_0 meets int Pi: all P-side material is in
{xi < xiL} (sec. 2), all Y-side material in {eta < xiL} (transpose). (Band: Step 0 cut off the band with eta = h;
the role of (B1), (B2), (E3) there is played here by (B1'), (B2'), (E3').)

**Step 1 (seam).** By (E3') the seam is the straight segment from the corner (0, 0) (on dQ') to S(0) (on dQ', the
corner of the pillar), with relative interior {(s, s) : 0 < s < xiL} in int Q'. It is a cross-cut of Q':
Q' = C_P u C_Y with the two trapezoids of sec. 1.2. By sec. 2 all seam-P and left-wall material lies in C_P, and by
transposition all seam-Y and top-wall material in C_Y. (Band: the seam ended on the axis at S(0) = (1/2, beta); here
it ends at the pillar corner. The band needed (G2c-side)(2) and (beta3) for both sides; here only the P side, at
eps = 0, plus transposition.)

**Step 2 (P side, induction downward from n = 0).** This is L10 11.3 Step 4 (the mirror of Step 2) verbatim, with
v_0 = 1/2, so the start cut is the analogue of the band's.
* Start: cut C_P by A_0 := Gamma^S_{P_0}(-1) u Gamma^L_{P_0}(-1), from S(0) through z^P_{-1,0} to (0, v_0) = (0, 1/2).
  Endpoints: S(0) is the vertex of C_P where the seam meets the pillar edge; (0, 1/2) is the vertex where the left
  wall meets the axis. Relative interior in int C_P: the seam chain lies in seam-P fills of [-1, 0], hence in
  {xi < xiL, xi < eta <= 0.38} except at its seam endpoint S(0) (sec. 2, B2' strict strip); the wall chain lies in
  left-wall fills of [-1, 0], hence in {0 < xi <= Dv < xiL, eta < 1/2, eta > xi} except at its touch endpoint
  (0, 1/2) (B1', G-b3L). The two chains meet only at z^P_{-1,0} (alpha_P + L10 11.2: closed fills of different
  families meet only at the shared contact). So A_0 is a simple arc, a cross-cut of C_P. It cuts off the face bounded
  by A_0, the axis segment [(0, 1/2), (xiL, 1/2)] and the pillar edge [(xiL, 1/2), S(0)]: this is P_0. The other face
  is R_0, bounded by the left wall segment [(0, 0), (0, 1/2)], A_0 and the seam [S(0), (0, 0)].
  Which face is which: the axis segment and the pillar edge are boundary of C_P and are not met by A_0 except at its
  endpoints, so they lie on the boundary of exactly one face, and the face containing them is the one whose boundary
  is A_0 + axis + edge (theta-curve theorem). (Band: identical, with the axis segment [S(0), (1/2, h)] and the line
  eta = h in place of the pillar edge and the axis eta = 1/2.)
* Induction: given R_{n+1} (n <= -1) bounded by the left wall [(0, 0), (0, v_{n+1})], the chain Gamma^L_{P_{n+1}}(n)
  from (0, v_{n+1}) to z^P_{n,n+1}, the chain Gamma^S_{P_{n+1}}(n) from z^P_{n,n+1} to S(n+1), and the seam from
  S(n+1) to the corner, make the three cuts (a) Gamma^S_{P_n}(n+1) (cuts off G^P(n, n+1)), (b) Gamma^L_{P_n}(n+1)
  (cuts off G^L(n, n+1)), (c) Gamma^S_{P_n}(n-1) u Gamma^L_{P_n}(n-1) (cuts off the patch P_n); what is left is R_n.
  Validity of each cut (simple arc, endpoints on the current boundary, relative interior in the current open region)
  is proved exactly as in L10 11.3 Step 2/4, from these inputs only: Lemma T (i) for chain simplicity (seam chains:
  FI-P; wall chains: FI-W and B1); seam material off the wall and vice versa (E3', B1', G-b3L); different unit
  intervals disjoint (B2 open xi-strips for seam-P; B1 open eta-strips for the left wall); seam vs wall disjoint
  except at z^P_{n,n+1} (alpha_P); within one family and one unit interval (G2c-side)(1) (FI-P, FI-W); the
  one-sided entry at S(n) (relative-interior point of the seam piece of dR_{n+1}; the side eta < xi is outside C_P),
  at (0, v_n) (relative-interior point of the wall segment) and at z^P_{n,n+1} (B4); for cut (c) the referee-3a B1
  fix with the left-wall strips v_{n-1} < eta < v_n. None of these uses h, the axis, or the Y amplitude, and each is
  certified at eps = 0 (sec. 5).
* The theta-curve theorem gives each piece as a Jordan domain bounded by the listed arcs.
* Consequence used in THEOREM.md sec. 5: **the open rectangle (Dv, xiL) x (0.38, 1/2) lies in P_0.** It lies in
  int C_P (there xi < xiL < 0.38 < eta < 1/2), it is connected, and it misses A_0, whose seam part has
  eta <= eta(z^P_{-1,0}) = 0.37999 and whose wall part has xi <= Dv (sec. 2). Its closure meets the relative interior
  of the axis segment [(0, 1/2), (xiL, 1/2)], which lies on dP_0 and not on dR_0, so the rectangle is in the face P_0.

**Step 3 (corner).** R_n lies in the disc of radius C lam^{-n} about the corner: its boundary is the wall segment
[0, v_n] (v_n = lam^{-n}/2) plus chains of P_n of size O(lam^{-n}) (G3 and B1 scale with the unit-interval increments
X0 lam^{-n}; the Y increments are 0). So the intersection of all R_n is the corner point.

**Step 4 (Y side).** Apply the transposition (xi, eta) -> (eta, xi) to Steps 1-3: it maps C_P onto C_Y, P-side
objects onto Y-side objects (sec. 1.3), cross-cuts onto cross-cuts and Jordan domains onto Jordan domains.

Collecting: Q = Pi u (faces of C_P) u (faces of C_Y) u {corner}, interiors pairwise disjoint. []

Remark (what is easier than in the band). The band's Lemma G needed the Y-side inputs (alpha_Y), (beta3) top,
(gamma_Y), FI-Y, FII-Y, FII-U, S-Y, Lam_Y != 0; here they are all transposes of P-side inputs. The only additions are
Step 0 (a polygonal cut, elementary) and the three comparisons of sec. 2 (exact, with margins >= 0.05).

---------------------------------------------------------------------------------------------------------------------

## 4. Theorem I at rho = 1, and the verification of P1-P5

### 4.1 Theorem I1  [written; the proof of L9 NOTES 4.0 with two axes]

Omega = (0, 1)^2, Q = [0, 1/2]^2, u* on Q extended to cl Omega by xi -> 1 - xi and eta -> 1 - eta. Suppose u* has a
decomposition Q cap Omega = (union_j D_j) u N' satisfying P1-P5 of L9 NOTES 4.0 and
* P2-axis': d_xi u* = 0 on {xi = 1/2} and d_eta u* = 0 on {eta = 1/2} (inside Omega).
Then u* = u_1.
Proof: L9 NOTES 4.0 verbatim. P5 + Lemma R + P2 + P4 give u* in C^{1,1}_loc of the open quadrant; Lemma S (4.13),
applied once for each axis (its proof is one-dimensional in the reflected variable), keeps C^{1,1} across both axes
and at their crossing (1/2, 1/2) (split a segment at its axis crossings); reflected Hessians stay on dGamma_3
(Gamma_3 is invariant under the lattice reflections); P1 gives continuity with zero boundary values; Theorem V gives
that u* is the viscosity solution; uniqueness (Step B) gives u* = u_1. P6 of the band is used there only to compute
h and is not needed here. []

### 4.2 P1-P5 and P2-axis' for u*_1

| item | at rho = 1 | source |
|---|---|---|
| P1c corners | written: outer localisation from Lemma G1 Step 3, \|D^2 u*\| <= C(1 + ln 1/r), integrate along rays, Lemma B1 (PROOF.md 4.5 verbatim; mu-terms vanish) | PROOF.md 4.5, Lemma G1 |
| P1w walls | written: touches dense (L10 6.6, amplitude-free), each touching piece has min 0 on the wall (L10 Thm 3; P_0 at (0, 1/2), Y_0 at (1/2, 0), sec. 1.1) | L10 6.5, 6.6 |
| P2a contacts | proved for all amplitudes (L17 2.1, sympy) | `decouple_proof.py` Part 1 |
| P2g gaps | written + C1(e): sec. 4.4 of PROOF.md; chord rule Lean (amplitude-free) | PROOF.md 4.4 |
| P2s seam | written (L10 2.4, 8.2; oscillation O(dX + dY) = O(dX) over a seam gap) | L10 |
| P2w walls | written (hexagon version) | L10 3.2, 8 |
| P2 centre | C^1 across xi = xiL (P_0 \| q_0) and eta = xiL (Y_0 \| q_0): rank-one differences vanishing on the edge [proved, L17 1.2]. At S(0): the P_0, Y_0, q_0 gradients agree at S(0), and the seam-gap pieces accumulating at S(0) have gradients converging to Du*(S(0)) by P2s (the oscillation over [a, 0] is O(X(0) - X(a)) -> 0) | L17 1.2, L10 2.4 |
| P2-axis' | pieces whose closure meets xi = 1/2 inside Omega: Y_0 and q_0, both symmetric about xi = 1/2 (no cross term, gx = -a/2); meets eta = 1/2: P_0 and q_0, symmetric about eta = 1/2 [proved, L17 1.2]. Top-wall material meets xi = 1/2 only at (1/2, 0) on dOmega (B1': top-wall xi in (w_c, w_c') with w_c' <= 1/2) | L17 1.2, L9 4.13 |
| P3 Hessians | Ford and wall pieces: packing-circle centres, C1(a). Fills: C1(e) / Theorem F. Pillar: I. I in cl Gamma_3 by the witness x(x-1)/2 + y(y-1)/2 (Lap = 2); I not in int Gamma_3: LPS-free by the shift lemma of 4.3 (I + diag(1,-1) = diag(2,0), L9 4.5 row 1a); also by C1(a) (z = 0 tangency point, m(0) = 0). | PROOF.md P3, C1(a) |
| P4 Hessian bounds | written: entries <= \|c\| + 3, q_0 has I; compacts meet levels >= -N_K by Lemma G1 Step 3 | L10 4.2 item 4 |
| P5 residual | seam (a segment), Apollonian arcs (C1(b) / de Rham), walls, the pillar edges (two segments) | L10 1.2, 6.4 |
| N0 | written + C1(f) / Theorem F | L10 2.4, 3.2, 8 |

### 4.3 Side result: I is on dGamma_3 without LPS  [proved, elementary; orchestrator's suggestion, checked here]

**Shift lemma.** Let w0(x, y) = (x(x-1) - y(y-1))/2. It is integer-valued and Lap w0 = 1 - 1 = 0. If w witnesses A
(w integer, Lap w <= 3, w >= x.Ax/2 - o(|x|^2), the convention of L9 NOTES 2.0/4.11), then w + w0 witnesses
A + diag(1, -1): Lap(w + w0) = Lap w <= 3, and w0 = x.diag(1,-1)x/2 - (x - y)/2, whose linear part is o(|x|^2). The
same with -w0. So **A in Gamma_3 iff A + diag(1, -1) in Gamma_3**: Gamma_3 is invariant under this translation,
hence so are its closure and interior. (In LPS's exact convention, w >= q_A, the linear term is absorbed as in
L9 NOTES 4.11 (a); closures and interiors agree.)
**Consequence.** I + diag(1, -1) = diag(2, 0). diag(2, 0) is not in int Gamma_3 by L9 NOTES 4.5 row 1a (LPS-free: by
Step A (Lean) + T1 the true band limit equals b on an open strip, and a subsolution touched from above by b). So
**I is not in int Gamma_3**, and with the witness x(x-1)/2 + y(y-1)/2 (Lap = 2), **I is on dGamma_3 without C1**, using
Step A (Lean), the half-strip identification T4 (L9 NOTES 2.7, written) and T1 (modulo C2), which are row 1a's inputs. In LPS coordinates this is the translation z -> z + (2, 0) taking the tangency point 0 of the c = 0 circles to
the tangency point (2, 0) of the band Hessian.
Alternative route (also LPS-free, needs Kaiser): Kaiser's eq. (3.4) (the content of his proof of Thm 1.1, plus the
Laplacian-bound half of his Prop. 5.1, see THEOREM.md 2.3) makes u_1 a quadratic with Hessian exactly I on
an open centred square (THEOREM.md sec. 3), and u_1 is a viscosity subsolution, so I is not in int Gamma_3.
Either way this removes C1(a) from the pillar row of P3 only; the Ford pieces, wall pieces and fills still need C1(a)
in full, so R1 as a whole still depends on (a2).

---------------------------------------------------------------------------------------------------------------------

## 5. Ledger at rho = 1 (against L17 9.2 and the certificates)

"eps = 0 covered" means: the certificate's parameter set contains the pure X mode at every level, so it covers rho = 1
by the homothety of sec. 1.4. I opened each script or log named below and checked the parameter range.

| row (PROOF.md 4.2) | status at rho = 1 | evidence checked here |
|---|---|---|
| D0 centre closure | proved: I_xi(0) = I_eta(0) = 1/2 at X0 = 1/tau [exact] | `rho1_checks.py` Part 1; L17 1.2; Lean `IX0_eq` homogeneous in X0 |
| P1c, P1w, P2a, P2g, P2s, P2w, P4, P5, N0 | as in sec. 4.2 | - |
| P2x axes | proved, two axes | L17 1.2 |
| P3 | C1(a) (Ford, walls, pillar) + C1(e); pillar also via 4.3 | - |
| FI-W walls | **Lean** (`lemma_WZ`, normalised by (w_a, Dw), depends on r only) | amplitude-free |
| FI-P seam-P | **cert**, all dX, dY >= 0 (Minkowski sum of mode containers; L11 2.5 "General (dX, dY)") | `pside_hex_proof.py`; dY = 0 included. Normalisation: per node, shear frame with S(a) = 0 and unit increment, so the certificate is scale-free; no eps parameter |
| FII-PW (II') | written, amplitude-free (open strips, strictly decreasing eta) | L10 11.5 |
| FII-X, P half | **cert**: L11 case covering eps in [0, tau^-2] contains eps = 0; L17 `crosscontacts_P_pillar.py` on e in [0, 1] | L17 7b, `crosscontacts_P_pillar.log`. Same normalisation as alpha_P (`Spt(X0 lam, e Y0 mu)`, `dX = X0(1 - lam)`, touches `vv(i)` linear in X0, e Y0): at e = 0 every coordinate is X0 times a function of tau, and every test is a strict side of a line or a coordinate comparison (degree 1), so the homothety applies (my reading of the script) |
| G-aP (alpha_P) | **cert**: `alphaP_proof.py` case 2 "eps in [0, tau^-2]" (log: ALL CHECKS PASSED) contains eps = 0 at every level, including m = -1 by sec. 1.4; also L17 `alphaP_pillar.py` on e in [0, 1] | both logs end "ALL CHECKS PASSED". Mechanism confirmed by referee 6 (`docs/referee_6.md` 3.2): case 2 is Bernstein in s = tau^2 e on [0, 1], s = 0 included; data linear in X0 at e = 0; tests are signs of coordinate differences |
| G-b3L (beta3 left) | **cert**, affine in eps on [0, 1] | L10 12.1, `leftwall_beta3.py`: (i), (ii) are affine in eps and homogeneous of degree 1 in (X0, Y0, X(d), Y(d)), certified at eps = 0 and 1 |
| G-E (E1'-E3') | [exact] | sec. 2 |
| G-B (B1', B2') | written + [exact] margins 0.0516 and 0.1200 | sec. 2 |
| G-B4 | written, amplitude-free | L10 11.1 (B4) |
| G Lemma G | **Lemma G1, written here** (sec. 3), unrefereed | - |
| T, F, Fa, R | written, generic; used for the P side only (F at Lam_P > 0) | L10 7.4, 9.2, 10.2, 11.5 |
| H explicit hexagons | Lean, amplitude-free | - |
| L (Lam_Y != 0) | not needed: Lam_Y = Lam_P > 0 (Q = 0); the Y side is the transpose | - |
| FI-Y, FII-Y, FII-S3, FII-U, S-Y, G-aY, G-b3T, G-gY, FII-X Y half | **not used**: replaced by the transposes of FI-P, FII-PW, alpha_P, beta3 left, FII-X P half | sec. 1.3 |
| Pi-Y, Pi-P | not needed as separate inputs: sec. 2 shows all P-side material in {xi < xiL}, and Pi-Y is its transpose | - |
| Steps A, C | not used | - |
| Step B (T1) | proved for every rho, modulo C2 | PROOF.md 2 |

Differences from L17 9.2 found in this check: none of substance. L17 lists "alpha_P: L11 case 2 at e = 0"; that case's
label is "m <= -2", and covering m = -1 at eps = 0 needs the observation of sec. 1.4 that the certificate depends on m
only through the normalisation and eps (or L17's own `alphaP_pillar.py`, which runs m = -1 on e in [0, 1]). L17's
"B2' ... 0.380" is 0.3799898 exactly (sec. 2).

---------------------------------------------------------------------------------------------------------------------

## 6. What a referee must check here (highest risk first)

1. **Lemma G1 Step 0 / start cut**: that the face cut off by A_0 is P_0 and that no other material touches the pillar
   edge or the axis segment (relies on the strictness in B1', B2' and on FI-P's open strip at S(0)).
2. **Sec. 1.4 (homothety transfer)**: that each certificate used is a statement about degree-1 homogeneous quantities
   of the X mode at eps = 0. In particular alpha_P at m = -1.
3. **Theorem I1**: Lemma S at the crossing point (1/2, 1/2) of the two axes (only q_0 lives there, so this is trivial:
   q_0 is symmetric under both reflections).
4. P2 at the pillar corner S(0) (accumulation of seam-gap pieces; same argument as the band's S(0), which was on the
   axis).

## 7. Files

* `rho1_checks.py` / `.log`: Part 1 exact algebra (sec. 2), Part 2 float cross-checks (secs. 1.3, 2).
