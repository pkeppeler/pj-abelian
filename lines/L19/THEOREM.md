# L19: Kaiser's open question (lim L_m / 2m), as a theorem with explicit dependencies

Branch `claude/line-L19-kaiser`. Status words as in `lines/L9/PROOF.md` (Lean / cert / written / cited) plus [proved]
(written argument here, every step given, unrefereed), [num] (verified identities, `kaiser_check.py`). Kaiser =
R. Kaiser, "On the central square of constant height of the identity sandpile in square boxes with wired boundary
conditions", arXiv 2612.11003v1 (7 Dec 2026). His text is not reproduced; below are my summaries and two short quotes.

kappa := 1 - 1/tau = 0.4168436263, tau the real root of 2t^3 - t^2 - 3t - 2.

**Referee status.** Refereed by referee 6 (`docs/referee_6.md`, fe7d132, on claude/sleepy-newton-ik980m): no class A;
K1 correct modulo C2, K2 correct given R1, R1's new steps sound. Findings B1, B2, C1-C8 are addressed in this version
(B1: sec. 1 of THEOREM.md, u_m = Ustar; B2: THEOREM.md 2.3 and 4; C1-C4, C6: THEOREM.md 2.1, 2.2, 4, 7; C5, C8:
rho1_continuum 4.3 and THEOREM.md 0.1; C7: rho1_continuum sec. 5 ledger).

---------------------------------------------------------------------------------------------------------------------

## 0. Statements

Setting (Kaiser's): Q_m = {-m, ..., m-1}^2 with wired boundary (sink outside), e_m its identity, u_m the integer potential
(Delta u_m = e_m on Q_m, u_m = 0 off Q_m), q(i, j) = i(i+1)/2 + j(j+1)/2, h_m = u_m - q, A_i = h_m(i, 0),
B_i = h_m(i, i), r_m = min{i : A_i > B_i} (or m). L_m = side of the largest concentric square on which e_m = 2 (concentric
squares of Q_m are the Q_s, side 2s). This is our W x W grid with W = 2m; Kaiser's (i, j) is our cell (i + m + 1, j + m + 1).

**Theorem K1 (reduction; [proved] modulo C2 and Kaiser's discrete lemmas D1-D7 of sec. 2, which I re-proved).**
Let u_1 be the T1 limit at rho = 1 (PROOF.md Step B) and

    sigma := sup{ s >= 0 : D^2 u_1 = I on the open centred square of side s }      (side in units of W + 1).

Then sigma > 0, and

    lim_{m -> inf} L_m / (2m)  =  lim_{m -> inf} r_m / m  =  sigma.

Moreover sigma = sup{ s : Delta u_1 = 2 in D'(centred open square of side s) } (the largest centred square on which u_1
is a quadratic with Hessian I is also the largest on which its Laplacian is 2).

**Theorem K2 (value; conditional on Theorem R1, i.e. u_1 = u*_1, `rho1_continuum.md`).** sigma = 1 - 1/tau. Hence

    lim L_m / (2m) = lim r_m / m = 1 - 1/tau = 0.4168436...

Both directions (liminf >= and limsup <=) are proved, conditional on R1. No rate.

What this answers. Kaiser (sec. 7) asks to determine lim L_m/(2m) "and to identify its value explicitly". K1 proves the
limit exists (Kaiser has liminf > 0 only) and reduces it exactly to one continuum quantity; K2 identifies it.

### 0.1 Dependencies

| input | used for | status |
|---|---|---|
| D1-D7 (Kaiser secs. 2-4: comparison by burning, angular/diagonal/transverse monotonicity, the central constant region, convexity and quadratic growth beyond it) | K1, K2 | [proved]: Kaiser's proofs, read line by line, no gap; my summaries in sec. 2. [num]: every statement holds on 88 verified even squares, 2m = 2..4800 |
| Kaiser's eq. (3.4) liminf r_m/m > 0 (proof of his Thm 1.1): his Lemma 5.2, Prop. 5.3, and the Laplacian-bound half of Prop. 5.1 | K1 only (sigma > 0); not needed for K2 | [proved]: read line by line, no gap (sec. 2.3) |
| Step B (T1) at rho = 1: u_n -> u_1 uniformly on [0, 1]^2 | K1, K2 | PROOF.md sec. 2: proved modulo **C2** (Crandall-Ishii-Lions) |
| Theorem R1: u_1 = u*_1 | K2 only | `rho1_continuum.md`: written, conditional on **PROOF.md's trust base (sec. 0.1 there), including C1(a) in full**, i.e. (a1) existence and (a2) maximality for every circle of the band packing; (a2)'s published proof has a gap (FINDINGS 14:37Z, under review by referee 5) |
| from R1: u_1 = q_0 on the pillar [xiL, 1 - xiL]^2 | K2, lower bound | R1 + L17 1.2 |
| from R1: Delta u_1 = 3 on int P_0, which meets every neighbourhood of the pillar | K2, upper bound | R1 + L17 1.2 + rho1_continuum sec. 2 |

So **K1 does not depend on C1 (LPS) at all**, and K2 inherits exactly R1's trust base. If C1(a)(a2) were to fail,
K1 would still hold and only the value of sigma would be open. One part of R1 is now LPS-free: "I is on dGamma_3" (the
pillar Hessian), by the integral shift A -> A + diag(1, -1) (w0 = (x(x-1) - y(y-1))/2, Lap w0 = 0), which maps I to the band
Hessian diag(2, 0), on dGamma_3 by L9 4.5 row 1a, whose inputs are Step A (Lean), T4 / L9 NOTES 2.7 (written) and T1
(modulo C2) (`rho1_continuum.md` 4.3). The Ford pieces still need C1(a).

**Unconditional corollary.** K1 itself is the unconditional part (modulo C2): the limits exist, coincide, are
positive, and equal sigma, whatever u_1 is. Nothing further about the value of sigma follows without R1.

**Does u_1 <= u*_1 (needs only (a1)) give a one-sided bound on lim r_m/m? No.** Precisely: the lower bound
sigma >= kappa is equivalent to H(t, 0) <= 0 for t < kappa, i.e. 4(u_1(zeta_t) - u_1(c)) <= t^2/2 with c the centre
and zeta_t the axis point. u_1 <= u*_1 bounds the first term by u*_1(zeta_t) = u*_1(c) + t^2/8, so it gives sigma >= kappa
**if in addition u_1(c) >= u*_1(c)**, a lower bound at the single point c, which needs a subsolution (the (a2) side). The
upper bound sigma <= kappa needs Delta u_1 != 2 next to the pillar; u_1 <= u*_1 is consistent with u_1 being a Hessian-I
quadratic on a larger square (it only requires that quadratic to lie below u*_1, which P_0 >= q_0 allows), so no bound.
Why neither direction can drop the identification. Lower bound: one needs H(t, 0) = 0 for t < kappa (sec. 3), a
comparison of u_1 at two points (the centre and an axis point); a one-sided bound u_1 <= u*_1 (which needs only (a1))
controls neither difference. Upper bound: one needs Delta u_1 != 2 next to the pillar, which is a statement about u_1
itself, not about a bound for it.

---------------------------------------------------------------------------------------------------------------------

## 1. Convention map  [proved]

* Grid: Kaiser's Q_m = {-m..m-1}^2 is our {1..W}^2 with W = 2m, cell X = i + m + 1. Wired boundary = our sink outside
  the grid. The identity is unique, so e_m = our e, and u_m = our exact integer potential U (U <= 0, Lap U = e, U = 0
  off the grid; unique by the maximum principle). `kaiser_check.py` uses our U directly.
* **u_m = Ustar** (referee 6, B1; proof from `docs/referee_6.md` sec. 2). T1 is a statement about Ustar, the least
  integer function with Lap <= 3 on the grid and 0 off it (PROOF.md 1). (i) u_m is admissible (Lap u_m = e_m <= 3), so
  Ustar <= u_m. (ii) Ustar - delta_x is not admissible and only its Laplacian at x changes (by +4), so Lap Ustar(x) >= 0:
  c := Lap Ustar is stable and in the class of 0. (iii) If c had a forbidden set F, Ustar - 1_F would be admissible (on F
  its Laplacian is c(x) + 4 - deg_F(x) <= 3, off F it decreases), contradicting leastness. So c is recurrent, hence
  c = e (the unique recurrent configuration in the class of 0), and Ustar = u_m (uniqueness of the Dirichlet problem).
  This is the content of Lean `sandpile_identity` (PROOF.md 1, `Burning.lean`: e = Lap Ustar is the identity).
* Centre: Kaiser's centre (-1/2, -1/2) is the corner shared by our four central cells (W/2, W/2), (W/2 + 1, W/2), ....
  Concentric squares have even side 2s; Q_s is our {m - s + 1, ..., m + s}^2. Odd W has no such centre and is not
  covered (sec. 6).
* Scaling: Kaiser rescales by m with x = (z + (1/2, 1/2))/m in (-1, 1)^2; we rescale by n = W + 1 = 2m + 1 with
  zeta = X/n in (0, 1)^2. For our cell X = z + m + 1: zeta - (x + 1)/2 = (z + m + 1)/(2m + 1) - (z + m + 1/2)/(2m)
  = O(1/m) uniformly. Sides: a centred square of half-side s in x is a square of side s in zeta, so
  "L_m/(2m) -> sigma" and "the limit square has side sigma in units of W + 1" are the same statement. The finite-size
  difference between 2m and W + 1 is one cell (kappa = 0.42 cell in the predicted L).
* Quadratic: q(i, j)/m^2 = |x|^2/2 - 1/(4m^2) exactly, since i(i+1)/2 = ((i + 1/2)^2 - 1/4)/2.

---------------------------------------------------------------------------------------------------------------------

## 2. Kaiser's discrete inputs, re-proved  [proved; num]

All are statements about one fixed m; e = 2 + Delta h on Q_m with -2 <= Delta h <= 1, h integer, h invariant under
i -> -i-1, j -> -j-1 and i <-> j. Lemma 2.1 below is the only tool; everything else is a choice of function and set.

* **D1 (integer comparison, his Lemma 2.1).** D finite, f, g integer on D u dD, Delta f restricted to D recurrent,
  Delta g <= 3 on D, f <= g on dD imply f <= g on D. Proof: on the set F where f - g attains a positive maximum M, every
  neighbour outside F has f - g <= M - 1 by integrality, so Delta f(x) <= Delta g(x) - (4 - deg_F(x)) <= deg_F(x) - 1,
  i.e. F is a forbidden subconfiguration. Checked: correct; recurrence of the restriction holds because a forbidden
  subconfiguration of e|_D is one of e.
* **D2 (his Lemmas 3.1, 3.2).** e(0, 0) = 2, so h(1, 0) = h(0, 0) (Delta h(0,0) = 2(h(1,0) - h(0,0)) is even in [-2, 1],
  and e(0,0) = 0 would make the four central cells forbidden). And -u(m-1, j) >= m - j (D1 on the square of side
  2(m - j) with the quadratic q shifted, which is >= 0 on its outer boundary).
* **D3 (Prop. 3.3, angular monotonicity).** h(i+1, j-1) >= h(i, j) for 0 <= j <= i <= m-1. Proof: minimum principle for
  k = h(i+1, j-1) - h(i, j) on the triangle with its mirror image across the axis, boundary values from D2 and the
  diagonal symmetry; the axis vertices need the separate count he gives (e(i, 0) <= I_L + I_U). Checked: every
  neighbour case, including j = 1, the diagonal j = i and i = m - 1 (excluded since k(m-1, .) >= 0 by D2).
* **D4 (Prop. 3.4, diagonal concavity).** B_0, C_0, B_1, C_1, ... (C_i = h(i+1, i)) is concave and nonincreasing.
  Proof: Delta h <= 1 at (i, i) and (i+1, i), using D3 for the two off-diagonal neighbours of (i+1, i), and B_0 = C_0.
* **D5 (Prop. 3.5, transverse monotonicity).** h(i, j-1) >= h(i, j) for 1 <= j <= i <= m-1. Proof: D1 with f = u and
  g(i, j) = u(i, j-1) + j on the triangle, boundary data from the axis symmetry, D4 and u = 0 off Q_m.
  Hence **(3.3): B_i <= h(i, j) <= A_i for 0 <= j <= i**, A nondecreasing, B nonincreasing, G = A - B nondecreasing.
* **D6 (Cor. 3.6).** Quote: "The corrected potential h_m is constant on Q_{r_m}. In particular, if r_m >= 2, then
  e_m(x) = 2 for every x in Q_{r_m - 1}." So **L_m >= 2 r_m - 2**.
* **D7 (Lemmas 4.1, 4.2, Prop. 4.3, quadratic growth).** For r_m <= i: a_i := A_{i+1} - A_i is nondecreasing and
  a_{i-1} < a_{i+1} (the column maximiser sets F_i, resp. F_i u F_{i+1}, of h - a_i x would be forbidden; the
  endpoints of the columns are excluded because B_i < A_i). Quote: "If r_m < m, then, for every r_m <= j <= m - 1,
  A_j - A_0 >= floor((j - r_m)^2/4)." Checked: the index ranges (i <= m - 2 resp. m - 3), the use of (3.3) for the
  left and right neighbour columns, and the induction a_{r-1+l} >= floor(l/2) and its sum floor((j - r)^2/4).

### 2.1 Numerical check of D1-D7  [num, `kaiser_check.py`, log `kaiser_check.log`]

88 verified even squares (every 2m in 2..160, and 200, 240, 280, 300, 600, 1200, 2400, 4800; each passes
`solver/verify` (stability 0 <= e <= 3 and Dhar's burning test, i.e. recurrence; logged in `verify_ids.log`, 88/88
PASS) and the exact class-of-0 check e = Lap U, U integer, inside `kaiser_check.py` (`sandpile.core.exact_U`);
`kaiser_check.py` itself does not test stability or recurrence). Tested on each: all
symmetries of h; D2; D3 (k >= 0 on the whole triangle); D4 (concavity and monotonicity of the interlaced sequence); D5
(l >= 0 on the whole triangle); A, B, G monotone; D6 (h constant on Q_r and e = 2 on Q_{r-1}); D7 (Lemma 4.1 at every
i >= r, Lemma 4.2 at every i >= r, Prop. 4.3 at every j >= r). **0 failures.**

### 2.2 An observation [num, not proved]

**L_m = 2 r_m - 2 exactly for every 2m >= 8 tested** (85 of 85: every even 2m in 8..160 and 2m = 200, 240, 280, 300, 600, 1200, 2400, 4800; also at 2m = 4, so 86 of the 88 files; referee 6 confirms it independently at 2m = 400, 500, 700, 800; exceptions 2m = 2 (L = 2, r = 1) and 2m = 6 (L = 4,
r = 2)). So Kaiser's lower bound L_m >= 2r_m - 2 (D6) appears to be sharp: e is never 2 on all of Q_{r_m}. Not needed.

### 2.3 Kaiser's continuum part (used only for sigma > 0 in K1)

The compactness half of his Prop. 5.1 is replaced here by T1. Its second half is NOT supplied by T1 and is used: the
limit H satisfies -2 <= Delta H <= 1 in D'(-1, 1)^2. Proof: the summation by parts of Lemma 3.2 (d) below, with
-2 <= Delta h_m <= 1 (stability of e_m) in place of Delta h_m = 0 (referee 6, B2). Lemma 5.2 (a continuous H on the unit disc
with H(0) = 0, -2 <= Delta H <= 1 and quarter-turn symmetry is O(|x|^2): the harmonic part has no terms of degree < 4)
and Prop. 5.3 (no D4-symmetric H with those Laplacian bounds, H(t, 0) >= t^2/4 and H(t, t) <= 0: a log-averaged
2-homogeneous blow-up r^2 g(theta) gives g'' + 4g <= 1, and testing against sin 2theta on [0, pi/4] with
g'(0) = g'(pi/4) = 0 forces g(0) <= 1/4, then g = 1/4 identically, contradicting g(pi/4) <= 0). Checked: the comparison
with (R^2 - |x|^2)/2, the iteration M(rho R)/(rho R)^2 <= 1/rho^2 + M(R)/(2R^2), the homogeneity estimate, and the
integration by parts [g' sin 2theta - 2 g cos 2theta] = 2 g(0). No gap found.

---------------------------------------------------------------------------------------------------------------------

## 3. The rescaled corrected potential  [proved, modulo C2]

Define on (-1, 1)^2 (Kaiser's coordinates) H_m(x) = (h_m(z) - h_m(0, 0))/m^2 at x = (z + (1/2, 1/2))/m, bilinear in
between, and

    H(x) := 4 u_1((x + 1)/2) - 4 u_1(1/2, 1/2) - |x|^2/2.

**Lemma 3.1.** H_m -> H uniformly on [-1 + 1/(2m), 1 - 1/(2m)]^2 (hence locally uniformly on (-1, 1)^2), and H is
continuous, invariant under the symmetries of the square, H(0) = 0.
Proof. u_m(z)/m^2 = (n/m)^2 u_n(zeta) with zeta = X/n, n = 2m + 1, X = z + m + 1 (round(n zeta) = X exactly).
(n/m)^2 -> 4, u_n -> u_1 uniformly on [0, 1]^2 (T1), u_1 uniformly continuous and |zeta - (x+1)/2| = O(1/m); so
u_m(z)/m^2 = 4 u_1((x+1)/2) + o(1) uniformly over lattice points, including z = 0 (x = (1/(2m), 1/(2m)) -> 0, so the
centre value converges to 4 u_1(1/2, 1/2)). The q part is exact (sec. 1). Bilinear interpolation of a uniformly
convergent lattice family with a uniformly continuous limit converges uniformly. Symmetry: e and U are invariant under
the symmetries of the grid. []

**Lemma 3.2 (limits of D3-D7).** (a) t -> H(t, 0) is nondecreasing and >= 0 on [0, 1); t -> H(t, t) is nonincreasing
and <= 0. (b) If r_m <= rho0 m + o(m) along a subsequence, then H(t, 0) >= (t - rho0)^2/4 for rho0 <= t < 1.
(c) If r_m >= s m along a subsequence, then H = 0 on the open square (-s, s)^2.
(d) If e_m = 2 on Q_{s_m} with s_m >= s m along a subsequence, then Delta H = 0 in D'((-s, s)^2).
Proof. (a) A_i nondecreasing, A_i >= A_0; B_i nonincreasing; pass to the limit with Lemma 3.1. (b) D7 at
j = floor(tm) (eventually r_m <= j <= m - 1): H_m((j + 1/2)/m, 1/(2m)) >= floor((j - r_m)^2/4)/m^2 -> (t - rho0)^2/4.
(c) D6: h_m = h_m(0) on Q_{r_m}, so H_m = 0 at all lattice points of [-(r_m - 1/2)/m, (r_m - 1/2)/m]^2 and on that
square by interpolation; every x with |x|_inf < s is eventually inside. (d) For phi in C_c^inf((-s, s)^2), discrete
summation by parts on the lattice (1/m)(Z^2 + (1/2, 1/2)) gives sum H_m Delta_m phi = sum phi Delta_m H_m = 0 for m large,
because Delta_m H_m(x) = Delta h_m(z) = e_m(z) - 2 = 0 at every lattice point of supp phi (those z lie in Q_{s_m}).
Delta_m phi -> Delta phi uniformly and H_m -> H uniformly on supp phi, so int H Delta phi = 0. []

---------------------------------------------------------------------------------------------------------------------

## 4. Proof of Theorem K1  [proved, modulo C2 and D1-D7; sigma > 0 also uses Kaiser's Lemma 5.2, Prop. 5.3 (sec. 2.3)]

Let s_1 := sup{t in [0, 1) : H(t, 0) = 0}. By Lemma 3.2 (a) and continuity, {t in [0, 1) : H(t, 0) = 0} is [0, s_1]
(or [0, 1) if s_1 = 1; only the sup is used).
* **lim r_m/m = s_1.** If liminf r_m/m = rho0 < s_1, pick t in (rho0, s_1): Lemma 3.2 (b) gives H(t, 0) > 0, but
  H(t, 0) = 0. If limsup r_m/m = rho1 > s_1, Lemma 3.2 (c) with s in (s_1, rho1) gives H(t, 0) = 0 for t < s, so
  s_1 >= s. Contradiction both ways.
* **H = 0 on (-s_1, s_1)^2** (Lemma 3.2 (c) along the whole sequence, r_m/m -> s_1). Conversely, if H = 0 on a centred
  open square of half-side s then H(t, 0) = 0 for t < s. So s_1 = sup{s : H = 0 on (-s, s)^2}. Since H = 0 on a centred
  square iff u_1 is a quadratic with Hessian I there (H is D4-symmetric with H(0) = 0, so an affine H on a centred
  square is 0), and half-side s in x is side s in zeta (sec. 1), **s_1 = sigma**.
* **sigma > 0**: Kaiser's proof of his Thm 1.1, i.e. his eq. (3.4) liminf r_m/m > 0 (sec. 6 of his paper; the theorem's
  statement is the consequence e_m = 2 on Q_floor(cm)). Directly with our unique limit: if s_1 = 0, Lemma 3.2 (b) with
  rho0 = 0 gives H(t, 0) >= t^2/4, Lemma 3.2 (a) gives H(t, t) <= 0, and sec. 2.3 gives -2 <= Delta H <= 1 and the D4
  symmetry; Kaiser's Prop. 5.3 says no such H exists.
* **liminf L_m/(2m) >= sigma**: D6 gives L_m >= 2 r_m - 2.
* **limsup L_m/(2m) <= sigma.** Suppose L_m >= 2 s m along a subsequence with s > sigma, i.e. e_m = 2 on Q_{s_m},
  s_m >= s m. By Lemma 3.2 (d), H is harmonic on (-s, s)^2 (Weyl's lemma). H = 0 on the open subsquare
  (-sigma, sigma)^2, which is nonempty because sigma > 0. A harmonic function on a connected open set that vanishes on
  a nonempty open subset vanishes identically (real analyticity). So H = 0 on (-s, s)^2, and s_1 >= s > sigma = s_1.
  Contradiction.
* The same argument shows that sigma = sup{s : Delta H = 0, i.e. Delta u_1 = 2, in D'((-s, s)^2)}. []

Remarks. (1) Uniqueness of the limit (T1's comparison, C2) is used to have one H for the whole sequence; with
subsequential limits only (Kaiser's Prop. 5.1, elementary) the same argument gives, along any subsequence on which
H_m converges, convergence of L_m/(2m) and r_m/m to that subsequence's sigma. (2) Kaiser's lower bound constant 1/4 in
D7 does not matter; any quadratic lower bound beyond r_m suffices.

---------------------------------------------------------------------------------------------------------------------

## 5. Proof of Theorem K2  [proved, conditional on R1]

By R1 and L17 1.2 (rho1_continuum.md sec. 0): u_1 = q_0 on the square Pi_full = [xiL, 1 - xiL]^2 of side
1 - 2 xiL = 1 - 1/tau = kappa, so D^2 u_1 = I there and **sigma >= kappa**. (Directly: H = 0 on [-kappa, kappa]^2,
so Lemma 3.2 (b) forbids liminf r_m/m < kappa. This lower bound needs neither Kaiser's sec. 5 nor unique
continuation.)
For **sigma <= kappa**: u_1 = P_0 = q_0 + (xi - xiL)^2/2 on the region P_0, which contains the open set
(Dv, xiL) x (0.38, 1/2), Dv = 0.2400 (rho1_continuum.md sec. 2: all other P-side material lies in xi <= Dv or
eta <= 0.3800, and P_0's boundary contains the axis segment from (0, 1/2) to (xiL, 1/2) and the pillar edge). On it
Delta u_1 = 3 != 2. Every centred square of side s > kappa contains points (xi, 1/2 - delta) with
xiL - (s - kappa)/2 < xi < xiL and delta small, which lie in that open set. So Delta u_1 = 2 fails on every centred
square of side > kappa, and by K1 (last line) sigma <= kappa. (Directly, without K1's last line: if e_m = 2 on Q_{s_m}
with s_m/m >= s > kappa, Lemma 3.2 (d) makes H harmonic on (-s, s)^2, but Delta H = Delta u_1 - 2 = 1 on an open
subset. This direct route needs neither Kaiser's sec. 5 nor unique continuation.)
Hence sigma = kappa = 1 - 1/tau. []

So, conditional on R1, the whole proof of K2 uses: D1-D7 (elementary), T1 (C2), and R1. Kaiser's continuum section
(secs. 5-6) is not needed for K2.

---------------------------------------------------------------------------------------------------------------------

## 6. What is not proved, and where it fails

* **No rate.** K1/K2 give L_m = 2 kappa m + o(m). An O(1) statement (the data say |L_m - (2m + 1) kappa| <= 1.2 cells
  at 2m = 300..4800) would need a pointwise rate in T1 along the axis, which is L16's open (N1).
* **Odd sides.** Kaiser's lemmas use the even geometry (centre at a cell corner; D2's four-cell argument; the axis
  reflection i -> -i-1). At odd W the centre cell is not 2 (L17: W = 301 gives L = 0), so the concentric statement is
  about a different object; not attempted.
* **Dependence on C1(a)(a2).** K2's value rests on R1, which uses (a2) for every Ford circle of the band packing and for
  the gasket circles of the fills (as PROOF.md does). If the Annals maximality gap (FINDINGS 14:37Z) is repaired, or
  L9's route B (finitely many circles plus a limit) succeeds, K2 follows unchanged. K1 is unaffected either way.
* **R1 itself is unrefereed** (new written steps: Lemma G1, the homothety transfer, Theorem I1; see
  rho1_continuum.md sec. 6).
* Pegden-Smart, "Stability of patterns" (arXiv 1708.09432) is not used. Per the brief, its Thm 1 controls patterns
  on a 1 - L n^(-r) fraction of points, which cannot exclude single defects; I did not read it. The cell-level
  exactness here comes from D6-D7 (burning plus integrality), not from pattern stability.

---------------------------------------------------------------------------------------------------------------------

## 7. Numbers  [num, `kaiser_check.log`]

| 2m | r_m | L_m | 2r_m - 2 | r_m/m | L_m/2m | (2m+1) kappa | max_j \|A_j - A_0 - cont_j\|/m^2 |
|---|---|---|---|---|---|---|---|
| 300 | 64 | 126 | 126 | 0.4267 | 0.4200 | 125.47 | 0.0029 |
| 600 | 126 | 250 | 250 | 0.4200 | 0.4167 | 250.52 | 0.0018 |
| 1200 | 251 | 500 | 500 | 0.4183 | 0.4167 | 500.63 | 0.0009 |
| 2400 | 502 | 1002 | 1002 | 0.4183 | 0.4175 | 1000.84 | 0.0004 |
| 4800 | 1002 | 2002 | 2002 | 0.4175 | 0.4171 | 2001.27 | 0.0002 |

cont_j = ((j + 1/2) - kappa m)_+^2 / 2 is the axis trace of K2's H, H(t, 0) = (t - kappa)_+^2/2 (from P_0 along the
axis), in lattice units. The last column is the uniform distance of the measured axis trace from it; it decays roughly like
1/m (an observation; Lemma 3.1 requires only o(1)). Kaiser's D7 constant 1/4 is half the true 1/2. L_m agrees with (2m + 1) kappa within 1.2
cells (L17's measurement, reproduced here from fresh identities made with the repo's own solvers, so not independent code;
referee 6's independent generator `analysis/referee6/ident.c` agrees at every common size up to 600); L = 2r - 2 in every case.

Referee 6's additional sizes (independent code; fe7d132, `docs/referee_6.md` sec. 4):

| 2m | r_m | L_m | L_m/2m | (2m+1) kappa |
|---|---|---|---|---|
| 400 | 85 | 168 | 0.4200 | 167.15 |
| 500 | 106 | 210 | 0.4200 | 208.84 |
| 700 | 147 | 292 | 0.4171 | 292.21 |
| 800 | 168 | 334 | 0.4175 | 333.89 |

All within 1.2 cells of (2m + 1) kappa. L_m is even, so a residual up to about one cell is forced by parity. Referee 6 also
found e = 3 on the K2 rectangle except for a single one-cell column of 2s at 2m = 700 and 800: a line defect, of density
O(1/n), consistent with Delta u_1 = 3 in D' but showing that K2 does not give e = 3 cell by cell there.

## 8. Files

* `THEOREM.md` (this file), `rho1_continuum.md` (Theorem R1).
* `verify_ids.log`: `solver/verify` (stability, burning) on all 88 identities, 88 PASS.
* `kaiser_check.py` / `.log`: D1-D7 and r_m, L_m on verified identities. `gen_ids.sh`: how the identities were made
  (brute force up to 301, from-coarse doubling to 4800; files outside the repo).
* `rho1_checks.py` / `.log`: exact margins and float cross-checks for R1.
