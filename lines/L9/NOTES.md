# L9: from the grid to the continuum, rigorously

Conventions as in `docs/brief.md`. Grid G_H = {1..W} x {1..H} (x = column, y = row, row 1 at the top), sink = the
lattice points outside G_H. Lap f(p) = sum over the 4 neighbours q of (f(q) - f(p)). U_H = least integer function with
U = 0 off G_H and Lap U <= 3 on G_H (Lean: `Ustar W H`). B(x) = x(x - W - 1), g(x) = -B(x) = x(W + 1 - x).

Status tags: **[proved]** every inequality written out here; **[recon]** reconstructed from a source I could not see;
**[assumed]** used as input, proved elsewhere or not at all; **[open]**; **[num]** numerical evidence only.

---------------------------------------------------------------------------------------------------------------------

## 1. T4: the switch height is exactly 2 c(W) + 2

### 1.0 Summary

Let v_inf be the least nonnegative integer function on the half-strip with Lap v <= 1 and top data g (sec. 1.2), and
c(W) the index of its last nonzero row. Then, **for every W >= 1 and every H >= 1, exactly**:

* the W x H potential has a row with U_H = B  **iff  H >= 2c + 2**;
* if H >= 2c + 2, then U_H(x, y) = B(x) + v_inf(x, y) + v_inf(x, H + 1 - y): the rows with U_H = B are exactly
  c + 1 .. H - c, and the two caps are frozen (independent of H);
* in terms of e = Lap U_H: for H >= 2c + 2, e = 2 on rows c + 2 .. H - c - 1, and row c + 1 (and H - c) has
  e = 2 + v_inf(x, c) in {2, 3} with at least one 3. So the full-width band of 2s exists iff H >= 2c + 3, and the
  brief's `cap_rows` equals c + 1.

No O(1) slack: H_switch(W) = 2c(W) + 2 (rows with U = B) = 2 cap_rows(W) + 1 (rows of 2s). Hence
**switch ratio = lim H_switch/W = 2 lim cap/W whenever the latter limit exists** (existence is T3).
Everything in this section is [proved] and elementary, including Le Borgne-Rossin's U_H >= B (sec. 1.1), which the
Lean development currently takes as a hypothesis. Numerically confirmed (sec. 1.5).

### 1.1 Le Borgne-Rossin: U_H >= B  [proved]

Definitions. A configuration is s: G -> Z. A **forbidden subconfiguration (FSC)** of s is a nonempty F in G with
s(p) < deg_F(p) for every p in F, where deg_F(p) = number of the 4 neighbours of p lying in F. s is **FSC-free** if it
has none. Toppling an unstable site z (s(z) >= 4): s(z) -= 4, s(q) += 1 for each neighbour q in G.
Write Lap_0 for the Laplacian with value 0 forced off G.

**Lemma A (comparison).** Let V: Z^2 -> Z, V = 0 off G, s := Lap_0 V FSC-free. Then V <= U' for every integer U'
with U' = 0 off G and Lap U' <= 3 on G.

Proof. Suppose m := max_G (V - U') >= 1 (max over the finite G; V - U' = 0 off G). Let F = {p in G: (V - U')(p) = m},
nonempty. For p in F and a neighbour q: (V - U')(q) <= m; if q is not in F then (V - U')(q) <= m - 1 (if q in G, by
integrality; if q off G, it is 0 <= m - 1). So Lap(V - U')(p) = sum_q [(V - U')(q) - m] <= -(4 - deg_F(p)). Hence
s(p) = Lap V(p) <= Lap U'(p) - 4 + deg_F(p) <= 3 - 4 + deg_F(p) = deg_F(p) - 1 < deg_F(p) for all p in F: F is an
FSC of s, contradiction. []

**Lemma B (FSC-freeness is preserved).** (i) s FSC-free, s' >= s pointwise => s' FSC-free.
(ii) s FSC-free, s' = s after toppling an unstable z => s' FSC-free.

Proof. (i) For any nonempty F some p in F has s(p) >= deg_F(p), and s'(p) >= s(p). (ii) Let F be an FSC of s'.
If z not in F: s(p) <= s'(p) < deg_F(p) on F (toppling only adds outside z), so F is an FSC of s. If F = {z}:
s'(z) < deg_F(z) = 0, but s'(z) = s(z) - 4 >= 0. Otherwise F' = F \ {z} is nonempty and for p in F',
s(p) = s'(p) - [p ~ z] < deg_F(p) - [p ~ z] = deg_F'(p): F' is an FSC of s. Contradiction in every case. []

**Lemma C (a FSC-free floor).** r := 2 + [y = 1] + [y = H] (so r = 3 on the end rows; r = 4 if H = 1) is FSC-free.

Proof. Let F be nonempty; pick p0 = (a, b) in F with b minimal, then a minimal. (a - 1, b) and (a, b - 1) are not in
F, so deg_F(p0) <= 2 <= r(p0). []

**Proposition 1.1.** Let w := Lap_0 (B 1_G) = 2 + g(x)([y = 1] + [y = H]). Let o be the odometer of stabilising w
(o >= 0 integer, s := w + Lap_0 o stable, 0 <= s <= 3). Then U_H = B + o on G. In particular U_H >= B, and
e = Lap_0 U_H = s.

Proof. (1) Lap_0(B 1_G) on G: B's natural values on the side sinks are B(0) = B(W + 1) = 0; on the rows y = 0, H + 1
the natural value B(x) is replaced by 0, adding -B(x) = g(x) once for each adjacent end row. Lap B = 2 (second
difference in x of x(x - W - 1) is 2, in y is 0). So w is as stated, and w >= r since g(x) >= W >= 1 on 1 <= x <= W.
(2) Stabilisation exists and is finite (finite graph, every site connected to the sink; standard). w is FSC-free by
Lemma C and B(i); each legal toppling keeps it FSC-free by B(ii); so s is FSC-free. (3) V := B 1_G + o has
Lap_0 V = w + Lap_0 o = s <= 3, so V is admissible and U_H <= V; by Lemma A, V <= U_H. []

Lean route without a stabilisation library: let o be the least integer o >= 0 with w + Lap_0 o <= 3 (exists by the
same min-closure argument as `exists_least`; o = -B works as a member since then B + o = 0). Run the toppling loop
u_0 = 0, u_{k+1} = u_k + delta_z (z unstable for w + Lap_0 u_k). Invariants: (a) u_k <= o [if u_k <= o and
u_k(z) = o(z) then Lap_0 o(z) >= Lap_0 u_k(z) because o >= u_k at the neighbours, so w + Lap_0 o(z) >= 4, impossible];
(b) w + Lap_0 u_k FSC-free (Lemma B(ii)). Termination: sum(o - u_k) decreases. At the end u is stable and u <= o, so
u = o by leastness. Then Lemma A on V = B 1_G + o. Only finite sums and well-founded induction on a natural number.

### 1.2 The two problems in odometer form  [proved]

For an integer v on G_H define its boundary data v(x, 0) = v(x, H + 1) = g(x), v(0, y) = v(W + 1, y) = 0.
**Class V_H**: v >= 0 on G_H and Lap v <= 1 on G_H (with that boundary data).
Then U is admissible with U >= B iff v := U - B is in V_H: on G_H, Lap_0 U = Lap v + Lap B = Lap v + 2, because
v = 0 - B on the sink. With Prop. 1.1, **v_H := U_H - B is the least element of V_H**, and v_H <= g on G_H
(because U_H <= 0: the zero function is admissible).

**Half-strip** S = {1..W} x {1, 2, ...}, data v(x, 0) = g(x), v(0, y) = v(W + 1, y) = 0. **Class V_inf**: v >= 0 on S,
Lap v <= 1 on S. It is nonempty (the Le Borgne-Rossin T(y) = tri(yb - y) for y <= yb, 0 below, with
tri(yb) >= max g; at y = 1, Lap T = 1 - (T(0) - g(x)) <= 1; at the side columns the zero sink only lowers Lap; this is
`lbr_admissible` restricted to the top half). It is closed under pointwise infima of arbitrary nonempty subfamilies
(values in N, so the infimum at each p is attained by some member v_p, and Lap(inf)(p) <= Lap v_p(p) <= 1). Let
**v_inf := inf V_inf**, the least element. v_inf <= T, so v_inf = 0 on rows >= yb.
**c(W) := max{y >= 1: v_inf(., y) != 0}** (c := 0 if v_inf = 0, which happens only for W = 1). Convention
v_inf(x, 0) = g(x).

### 1.3 Three lemmas  [proved]

**Lemma D (truncation at a zero row).** Let v be in V_H or V_inf and let 1 <= y0 <= H (resp. y0 >= 1) with
v(., y0) = 0. Then v~ := v on rows < y0, 0 on rows >= y0 (same top/side data) is in V_inf.

Proof. v~ >= 0. Rows y <= y0 - 1: all neighbours used are on rows <= y0, where v~ = v (row y0 is 0 for both), so
Lap v~ = Lap v <= 1. Row y0: Lap v~(x, y0) = v(x, y0 - 1) (with v(x, 0) = g(x) if y0 = 1), while
Lap v(x, y0) = v(x, y0 - 1) + v(x, y0 + 1) >= v(x, y0 - 1) since v(x, y0 + 1) >= 0 (it is g(x) >= 0 if y0 = H).
So Lap v~(x, y0) <= 1. Rows > y0: v~ = 0 around, Lap = 0. []

Consequences: (D1) v_inf has no zero row among 1..c (truncating v_inf at such a row y0 < c gives an element of V_inf
that vanishes on row c, contradicting leastness). (D2) If v_H has a zero row y0, then v_inf <= v~_H, so v_inf = 0 on
rows >= y0, i.e. **c <= y0 - 1**.

**Lemma E (domain monotonicity).** v_H(x, y) >= v_inf(x, y) and v_H(x, y) >= v_inf(x, H + 1 - y) on G_H.

Proof. Extend: v^ := v_H on rows 1..H and v^ := g(x) on rows >= H + 1 (1 <= x <= W). v^ >= 0. Rows 1..H: the
neighbour on row H + 1 is g(x) in both problems, so Lap v^ = Lap v_H <= 1. Row H + 1:
Lap v^ = [g(x+1) + g(x-1) - 2g(x)] + v_H(x, H) + g(x) - 2g(x) = -2 + v_H(x, H) - g(x) <= -2 (using g(0) = g(W+1) = 0,
consistent with the side data, and v_H <= g). Rows >= H + 2: Lap v^ = -2. So v^ is in V_inf and v_inf <= v^.
The second inequality follows by the symmetry y -> H + 1 - y of V_H (so v_H is symmetric). []

### 1.4 Theorem T4  [proved]

**Theorem.** Let W >= 1, c = c(W). For every H >= 1:

(i) If H >= 2c + 2, then v_H(x, y) = v_inf(x, y) + v_inf(x, H + 1 - y) on G_H, the rows with U_H = B are exactly
c + 1, ..., H - c, and U_H on rows 1..c is the same for all such H.

(ii) If H <= 2c + 1, no row of G_H has U_H = B.

(iii) For H >= 2c + 2: e(x, y) = 2 for c + 2 <= y <= H - c - 1; e(x, c + 1) = e(x, H - c) = 2 + v_inf(x, c), which is
in {2, 3} and equals 3 for some x (for c >= 1).

Proof. (i) Put v1(x, y) = v_inf(x, y), v2(x, y) = v_inf(x, H + 1 - y), w = v1 + v2 on 0 <= y <= H + 1.
Boundary: w(x, 0) = g(x) + v_inf(x, H + 1) = g(x) since H + 1 > c; likewise w(x, H + 1) = g(x); w = 0 on the sides.
w >= 0. Lap is linear, so Lap w = Lap v1 + Lap v2. Lap v1 <= 1 everywhere and Lap v1(x, y) = 0 for y >= c + 2 (v1 = 0
on rows >= c + 1). Lap v2 <= 1 and Lap v2(x, y) = 0 for H + 1 - y >= c + 2, i.e. y <= H - c - 1. Since H >= 2c + 2,
every y has y >= c + 2 or y <= c + 1 <= H - c - 1, so at each site one term is 0 and the other is <= 1: Lap w <= 1.
So w is in V_H and v_H <= w. By Lemma E, v_H >= max(v1, v2). v1 lives on rows <= c and v2 on rows >= H + 1 - c >= c + 3:
disjoint supports, so max(v1, v2) = v1 + v2 = w. Hence v_H = w. Rows c + 1..H - c are zero; rows 1..c are nonzero by
(D1), and rows H + 1 - c..H by symmetry. The top c rows equal v_inf, independent of H.

(ii) Let y0 be a zero row of v_H. By (D2), c <= y0 - 1; by symmetry H + 1 - y0 is a zero row too, so c <= H - y0.
Thus H >= 2c + 1, and if H = 2c + 1 then y0 = c + 1. In that case
Lap v_H(x, c + 1) = v_H(x, c) + v_H(x, c + 2) >= v_inf(x, c) + v_inf(x, H + 1 - (c + 2)) = 2 v_inf(x, c)
(Lemma E; for c = 0 both terms are the boundary data g(x)). Pick x with v_inf(x, c) >= 1 (exists by definition of c;
for c = 0 any x, g(x) >= 1): Lap v_H(x, c + 1) >= 2 > 1, contradiction. So H >= 2c + 2.

(iii) e = Lap_0 U_H = 2 + Lap v_H. For c + 2 <= y <= H - c - 1, v_H vanishes on rows y - 1, y, y + 1, so e = 2.
On row c + 1: Lap v_H(x, c + 1) = v_H(x, c) + v_H(x, c + 2) = v_inf(x, c) + 0. And v_inf(x, c) = Lap v_inf(x, c + 1) <= 1,
integer, >= 0, not identically 0. []

**Corollaries.** (1) H_switch(W) := min{H: some row has U_H = B} = 2c(W) + 2, and the property is monotone in H.
The full-width band of 2s (rows of e = 2 between the caps) first appears at H = 2c + 3; at H = 2c + 2 the state is
"none" (rows c + 1, c + 2 are U = B rows, but each contains a 3). This is exactly L5's observation (16:52Z) that the
frozen cap equals the 'none' state at the last H before the band (4800 x 6544: c = 3271, 2c + 2 = 6544).
(2) For H >= 2c + 3, `cap_rows` = c + 1. Since c < yb < (W + 1)/sqrt 2 + 1, H >= 1.5 W implies H >= 2c + 3 once W >= 60, so every
cap in the brief and in L1's tables is c(W) + 1 exactly, i.e. a property of the half-strip problem alone.
(3) Switch ratio = 2 lim c(W)/W, if the limit exists; liminf/limsup statements transfer the same way with no error term.

### 1.5 Numerical check  [num, exact integers]

* `halfstrip.c`: v_inf as the odometer of stabilising 2 + g(x)[y = 1] on W x D (D = 0.75(W + 1) + 10; the result has a
  zero row, so by Lemma D and its converse it equals v_inf). `t4_check.py` checks v_inf >= 0, Lap v_inf <= 1, no zero
  row inside the cap.
* Identities computed independently with `solver/brute` ((6 - stab 6) stab, idempotence and burning test PASS), exact
  integer potential, then the theorem's statements tested as equalities of integer arrays.
* `t4_scan.py`: every W = 1..60 and every H = 1..2c + 5: "row with U = B" iff H >= 2c + 2, and "all-2 row strictly
  between the caps" iff H >= 2c + 3. All pass (`t4_scan.json`). Note: at tiny W all-2 rows can occur *inside* a cap
  (W = 2, H = 2, 3; W = 4, row 1), which is why the band is defined through U = B, not through e.
* `t4_check.py` for W = 100, 150, 200, 300 at H = 2c - 1 .. 2c + 4: exact sum formula for H >= 2c + 2, zero rows exactly
  c + 1..H - c, all-2 rows exactly c + 2..H - c - 1, cap_rows = c + 1. c + 1 = 103 (W = 150), 137 (200) match the
  brief's caps. Half-strip alone: W = 600 gives c + 1 = 410 (brief: 410).

### 1.6 For L8 (formalisation map)

Existing: `Admissible`, `Ustar`, `B`, `lbr_admissible`, `band_rows` (hypothesis U >= B). Suggested additions:
1. `FSC s F`, Lemma A (`le_of_fscFree`), Lemma B(i), B(ii), Lemma C; the toppling loop of sec. 1.1 => `Ustar_ge_B`
   (discharges the hypothesis in `band_rows` and `integrality_lemma`).
2. `HalfAdm W v` := (v >= 0 on S) and (Lap with data g on row 0, 0 on the sides) <= 1; `vinf` = pointwise inf
   (Nat-valued, so `sInf` per site works); `vinf_le_T`; `c W` := last nonzero row (exists since vinf = 0 on rows >= yb).
3. Lemma D, Lemma E, Theorem (i)-(iii). All arguments are finite case splits and linear inequalities over Z.

---------------------------------------------------------------------------------------------------------------------

## 2. T1: convergence to the viscosity solution, cutoff 3, rectangle and half-strip

### 2.0 Summary

For the rectangle Omega = (0,1) x (0, rho), n = W + 1, grid G_n = Z^2 cap n Omega = {1..n-1} x {1..H_n},
H_n = ceil(rho n) - 1, the rescaled potentials u_n(zeta) = n^-2 U_n(round(n zeta)) converge **uniformly on the closed
rectangle** to the unique continuous viscosity solution of D^2 u in dGamma_3 in Omega, u = 0 on dOmega. The half-strip
(cap) version follows from the rectangle one through T4 (sec. 2.7).

The proof follows Pegden-Smart's structure (Gamma defined by integer witnesses; half-relaxed limits; comparison), but
on a bounded domain with explicit barriers it is short and self-contained. I could not see their Duke proof, so this
is **my reconstruction, not theirs**; every step is written out below. External inputs: the Crandall-Ishii-Lions
theorem of sums (User's Guide, Bull. AMS 1992, Lemma 3.1 and Theorem 3.2) and the textbook equivalence of test-function
and semijet definitions [both standard, assumed]. Nothing from Pegden-Smart's Prop. 6 (the trace bounds) is needed.
Status: **[proved] modulo those two standard citations** (plus CIL Lemma 3.1, the penalisation lemma). An independent
referee pass (subagent, 17:2xZ) found no fatal error; its fixable gaps (domain of the T4 identification in 2.7,
monotone tail t, closed balls for the Hessian bounds, barrier constant, lattice rounding in the half-relaxed lemma)
are fixed in this version. Please scrutinise steps 2.3 and 2.4: they are where the
integer structure enters.

### 2.1 Gamma_3 and the equation  [proved]

Gamma_3 := {A symmetric 2x2 : there is w: Z^2 -> Z with Lap w <= 3 on Z^2 and w(y) >= y.Ay/2 - o(|y|^2)}.
(o(|y|^2): liminf_{|y| -> inf} (w(y) - q_A(y))/|y|^2 >= 0, q_A(y) = y.Ay/2.)

* (G1) Downward closed: B <= A, w a witness for A => w is a witness for B (q_B <= q_A). Hence the closure is downward
  closed too.
* (G2) For every eps > 0: cl(Gamma_3) - eps I is contained in int Gamma_3. Proof: let A in cl(Gamma_3). For |E| < eps/2
  (operator norm), A - eps I + E <= A - (eps/2) I. Pick C in Gamma_3 with |C - A| < eps/2; then C >= A - (eps/2) I, so
  A - (eps/2) I and everything below it is in Gamma_3 (G1). So the ball of radius eps/2 around A - eps I lies in
  Gamma_3. []
* (G3) Gamma_3 = Gamma_PS + diag(1, 0), where Gamma_PS is Pegden-Smart's set (cutoff 2): s(y) = y1(y1 - 1)/2 is
  integer-valued with Lap s = 1 and s = q_diag(1,0) + O(|y|), so v -> v + s maps cutoff-2 witnesses to cutoff-3
  witnesses and back. (Hence also Gamma_PS + diag(1,0) = Gamma_PS + diag(0,1).) With the normalisation of the brief,
  cl(Gamma_3) = {t <= 2 + m(z)} (L6 sec. 2, checked numerically there, not here).
* Linear terms are free: p.y = o(|y|^2), so the witness condition only constrains the quadratic part.

Viscosity notions (Omega open, test functions phi in C^2):
* u lower semicontinuous is a **supersolution** if phi touching u from below at x0 in Omega (u - phi has a local min
  at x0) implies D^2 phi(x0) in cl(Gamma_3).
* u upper semicontinuous is a **subsolution** if phi touching from above at x0 implies D^2 phi(x0) not in int Gamma_3.
* A **solution** of "D^2 u in dGamma_3" is a continuous function that is both.

### 2.2 Barriers  [proved]

0 is admissible, so U_n <= 0. phi1(x, y) = 2x(x - n) and phi2(x, y) = 2y(y - H_n - 1) have Lap = 4 > 3 and are <= 0 on
the sink lines; the maximum-principle argument of Lean `phi_le` (applied to each) gives U_n >= max(phi1, phi2) on G_n.
So with xi_n = round(n xi)/n etc.:

    max(2 xi_n (xi_n - 1), 2 eta_n (eta_n - (H_n + 1)/n)) <= u_n(xi, eta) <= 0.

Consequences: |u_n| <= C (C = (rho + 1)^2/2, since (H_n + 1)/n <= rho + 1/n), and both half-relaxed limits (below) are 0 on dOmega.

Half-relaxed limits on cl(Omega): u^*(zeta) = limsup_{n -> inf, zeta' -> zeta} u_n(zeta'),
u_*(zeta) = liminf_{...}. u^* is usc, u_* is lsc, u_* <= u^*, and both vanish on dOmega by the barriers.

### 2.3 Lemma L (local witnesses give global ones)  [proved]

Let A be symmetric, R_j -> inf, and v_j: Z^2 -> Z with v_j(0) = 0, Lap v_j <= 3 at every point of B_{R_j}, and
v_j(y) >= p_j.y + q_A(y) on B_{R_j} for some p_j in R^2. Then A in Gamma_3.

Proof. Replace v_j by v_j - floor(p_j).y (integer, same Laplacian) and p_j by its fractional part, so p_j in [0,1)^2.
Lower bounds: v_j(y) >= L(y) := min_{p in [0,1]^2} p.y + q_A(y), independent of j. Upper bounds by induction on |y|_1:
K(0) = 0; if y ~ y' with |y'|_1 = |y|_1 - 1 and v_j(y') <= K(y') for all large j, then Lap v_j(y') <= 3 gives
v_j(y) <= 4 v_j(y') + 3 - (sum of the other three neighbours) <= 4K(y') + 3 - 3 min_{z ~ y'} L(z) =: K(y).
So for each y, v_j(y) ranges in a finite set of integers. A diagonal subsequence has v_j(y) eventually constant
=: v(y) for every y, and p_j -> p. Every inequality involves finitely many values, so Lap v <= 3 on Z^2 and
v(y) >= p.y + q_A(y) >= q_A(y) - sqrt2 |y| on Z^2. So v witnesses A in Gamma_3. []

### 2.4 Step 1: u_* is a supersolution  [proved]

Let phi in C^2 touch u_* from below at x0 in Omega; WLOG strictly on cl B(x0, d0) contained in Omega (subtract
|x - x0|^4). Put A = D^2 phi(x0), fix eps > 0, and d1 <= d0/2 with |D^2 phi - A| <= eps on cl B(x0, 2 d1) (inside cl B(x0, d0)).
Standard half-relaxed-limit lemma (proof: note u_n(x/n) = n^-2 U(x) exactly at lattice points; take zeta_k -> x0, n_k with u_{n_k}(zeta_k) -> u_*(x0) and
compare with the lattice point round(n_k zeta_k), where phi differs by o(1); minimise
D_k(x) := U_{n_k}(x) - n_k^2 phi(x/n_k) over Z^2 cap cl B(n_k x0, d0 n_k); any limit point of the minimisers divided by
n_k is a minimum point of u_* - phi on the ball, hence x0 by strictness): there are n = n_k -> inf and minimisers x_k
with x_k/n -> x0. For |y| <= d1 n and k large (|x_k/n - x0| <= d1), Taylor with mean-value remainder gives
    U(x_k + y) - U(x_k) >= n^2 [phi((x_k + y)/n) - phi(x_k/n)] = p_k.y + y.D^2phi(z*)y/2 >= p_k.y + q_{A - eps I}(y),
p_k = n Dphi(x_k/n), z* on the segment, inside B(x0, 2 d1). v_k(y) := U(x_k + y) - U(x_k) is integer, v_k(0) = 0,
Lap v_k <= 3 on B_{d1 n} (those points are in G_n). Lemma L: A - eps I in Gamma_3. eps -> 0: A in cl(Gamma_3). []

### 2.5 Step 2: u^* is a subsolution  [proved]

Let phi touch u^* from above at x0 in Omega, strictly on cl B(x0, d0) in Omega, A = D^2 phi(x0), and suppose
A in int Gamma_3. Pick eps > 0 with A + 2 eps I in Gamma_3 and a witness w: Lap w <= 3 on Z^2,
w(y) >= q_{A + 2eps I}(y) - t(|y|)|y|^2, where t(r) := sup_{|y| >= r} max(0, (q_{A+2epsI}(y) - w(y))/|y|^2) is
nonincreasing and -> 0 (witness condition). Pick d <= d0 with |D^2 phi - A| <= eps on
cl B(x0, d) (the Taylor segments below stay in it), and eta := (u^* - phi)(x0) - max_{d/2 <= |z - x0| <= d} (u^* - phi)(z) > 0 (strict max, usc, compact annulus).
Half-relaxed lemma (as in 2.4, with max): n = n_k -> inf, maximisers x_k of D_k over Z^2 cap cl B(n x0, d n),
x_k/n -> x0, D_k(x_k)/n^2 -> (u^* - phi)(x0), and (usc of limsup*) for k large D_k(x) <= D_k(x_k) - eta n^2/2 on the
lattice annulus An_k = {x: d n/2 <= |x - n x0| <= d n}; also |x_k - n x0| <= d n/4.

Competitor: m_k := round(p_k) in Z^2 (p_k = n Dphi(x_k/n)), and
    W_k(x) := U(x_k) - 1 + w(x - x_k) - w(0) + m_k.(x - x_k),
integer with Lap W_k <= 3 on Z^2. For x in An_k, y = x - x_k (so d n/4 <= |y| <= 5 d n/4):
    U(x) = D_k(x) + n^2 phi(x/n) <= U(x_k) - eta n^2/2 + p_k.y + q_{A + eps I}(y)       (Taylor, |D^2phi - A| <= eps),
    W_k(x) >= U(x_k) - 1 - w(0) + m_k.y + q_{A + 2 eps I}(y) - t(d n/4)|y|^2,
    W_k(x) - U(x) >= eta n^2/2 - 1 - w(0) - |m_k - p_k| |y| + (eps/2 - t(d n/4))|y|^2
                  >= eta n^2/2 - 1 - w(0) - (5 sqrt2/8) d n > 0          for k large (t(d n/4) <= eps/2).
Define U~ = min(U, W_k) on Z^2 cap cl B(n x0, d n), U~ = U elsewhere. On An_k, U~ = U. A point with W_k(x) < U(x) lies
in |x - n x0| < d n/2, so its 4 neighbours are in the ball and U~ <= W_k there: Lap U~(x) <= Lap W_k(x) <= 3. At points
with U~ = U: Lap U~ <= Lap U <= 3 (on G_n). U~ = U = 0 off G_n (the ball is inside n Omega). So U~ is admissible and
U~(x_k) <= U(x_k) - 1, contradicting the leastness of U. Hence A is not in int Gamma_3. []

Remark: the slope mismatch |m_k - p_k| <= 1 costs O(n) against a gain of order n^2. That is why the non-integer linear
part of the touching function is harmless; no fine Diophantine approximation is needed at this scale.

### 2.6 Step 3: comparison, and the theorem  [proved modulo CIL]

**Comparison.** Omega bounded. ubar usc on cl(Omega) a subsolution in Omega, u lsc on cl(Omega) a supersolution in
Omega, ubar <= u on dOmega. Then ubar <= u on cl(Omega).

Proof. Suppose s := max (ubar - u) > 0. Let q(z) = |z|^2/2, Q = max_{cl Omega} q, choose eps with eps Q < s, and
u_eps = u - eps q. If psi touches u_eps from below at z, psi + eps q touches u from below, so
D^2 psi in cl(Gamma_3) - eps I (strict supersolution). ubar - u_eps >= ubar - u, so its max is >= s, while on dOmega it
is <= eps Q < s. Doubling: Phi_a(z, z') = ubar(z) - u_eps(z') - |z - z'|^2/(2a), maximised at (z_a, z'_a). By CIL
Lemma 3.1, |z_a - z'_a|^2/a -> 0 and limit points are max points of ubar - u_eps, which are interior; so z_a, z'_a are
in Omega for small a. CIL Theorem 3.2 gives X, Y with (p, X) in the closed superjet of ubar at z_a, (p, Y) in the closed
subjet of u_eps at z'_a, and X <= Y. The sub/super conditions pass to closed semijets because the complement of
int Gamma_3 and cl(Gamma_3) - eps I are closed sets. So X not in int Gamma_3, while Y in cl(Gamma_3) - eps I, hence
(downward closed) X in cl(Gamma_3) - eps I, which is inside int Gamma_3 by (G2). Contradiction. []

**Theorem T1 (rectangle).** For every rho > 0: u_n -> u uniformly on cl(Omega), where u in C(cl Omega) is the unique
viscosity solution of D^2 u in dGamma_3 in Omega with u = 0 on dOmega. In addition max(2xi(xi-1), 2eta(eta-rho)) <= u <= 0.

Proof. u^* is a usc subsolution (2.5), u_* a lsc supersolution (2.4), u^* <= 0 <= u_* on dOmega (2.2). Comparison:
u^* <= u_*, so u^* = u_* =: u is continuous; equality of the half-relaxed limits on a compact set gives uniform
convergence (if sup |u_n - u| >= delta along a subsequence at points z_n -> z, then u^*(z) >= u(z) + delta or
u_*(z) <= u(z) - delta). Uniqueness: two continuous solutions with zero boundary data compare both ways. []

What this does NOT give: any rate, any regularity beyond continuity (Pegden-Smart get C^{1,alpha} from 1 <= tr <= 2 via
their Prop. 6; the analogue 2 <= tr <= 3 needs Prop. 6's tr <= 1 part, which I could not reconstruct and did not need),
and nothing about which explicit function u is. That is T2 (L6).

### 2.7 Half-strip (cap) version  [proved]

Let v_inf be as in sec. 1 and v-hat_n(xi, eta) := n^-2 v_inf(round(n xi), round(n eta)), n = W + 1. Take rho = 3/2.
For n >= 35, 2c + 2 <= 2 yb <= sqrt2 n + 2 <= H_n (sec. 1, yb the LB-R depth), so by T4(i), v_inf = U_n - B on rows
y <= H_n - c (there v_inf(x, H_n + 1 - y) = 0, and both sides vanish on rows c + 1..H_n - c). Since
H_n - c >= (3/2 - 1/sqrt2) n - 2 > 3n/4 + 1 for n large, this covers eta <= 3/4. Hence, by T1,

    v-hat_n -> vbar := u_{3/2} - xi(xi - 1)   uniformly on [0, 1] x [0, 3/4],

and vbar = 0 for eta >= 1/sqrt2 (v_inf <= T_yb); extend vbar by 0 to the half-strip. The same argument with any
rho >= 3/2 shows that the top half of u_rho does not depend on rho. vbar >= 0, vbar = xi(1 - xi) on eta = 0.

### 2.8 Numerical illustration [num]

`t1_conv.py`: v_inf at n = 150, 300, 600, 1200 on nested lattices; sup |v-hat_n - v-hat_2n| and the centre-column
profile against (h - eta)^2/2 (h = 0.6813970699, reference only). n = W + 1 = 150, 300, 600, 1200:
c/n = 0.6800, 0.6800, 0.6800, 0.6808; sup |v-hat_n - v-hat_2n| = 9.0e-4, 6.7e-4, 1.9e-4 (consistent with T1, no rate
claimed); max |v-hat_n(1/2, eta) - (h - eta)^2/2| on 0.45 < eta < h: 1.37e-3, 8.3e-4, 2.5e-4, 1.6e-4 (roughly 1/n:
the P0 parabola down to the band, at the model's h). `t1_conv.json`.

---------------------------------------------------------------------------------------------------------------------

## 3. T3: the discrete cap converges to the continuum cap

### 3.0 Summary

**Theorem T3.** c(W)/W -> h_inf := sup{eta : vbar(., eta) is not identically 0}, the top of the support of
vbar = u - xi(xi - 1) for the viscosity solution u of T1 (h_inf := 0 if vbar = 0). Consequently (T4) the switch
ratio exists and equals 2 h_inf, and cap_rows/W -> h_inf.

Status: **[proved] given T1** (sec. 2). No nondegeneracy estimate and no Kaiser-type rigidity is needed: the
discrete exactness of the band comes from a one-line barrier (Lemma 3.1), the same LB-R parabola that gives the
sqrt2 bound, re-applied below an arbitrary row. **The numerical value h_inf = 0.681397... is [assumed]: it is T2
(L6), i.e. that the closed-form u* is the viscosity solution and that u* - b vanishes exactly on eta >= h.**

What T2 must supply for the value: only that the top of the support of u* - b is the line eta = h, i.e.
u* - b = 0 for eta >= h and u* - b is not identically 0 on rows arbitrarily close to h from above in the cap (e.g.
the centre column profile (h - eta)^2/2 on the P0 stretch). This is slightly weaker than strict positivity of u* - b in
the whole cap.

### 3.1 Lemma (barrier below any row)  [proved]

Let y0 >= 1, M := max_x v_inf(x, y0), and k >= 0 an integer with k(k + 1)/2 >= M. Then v_inf = 0 on all rows
y >= y0 + k. In particular c(W) <= y0 + ceil((sqrt(8M + 1) - 1)/2) <= y0 + sqrt(2M) + 1.

Proof. T(y) := tri(y0 + k - y) for y <= y0 + k, 0 for y >= y0 + k (tri(j) = j(j+1)/2). Its second difference in y is
1 for y <= y0 + k and 0 beyond; it is constant in x. Define v~ = v_inf on rows <= y0 and v~ = min(v_inf, T(y)) on rows
> y0. Then v~ >= 0, integer, same boundary data (row 0 untouched). Check Lap v~ <= 1 at p = (x, y):
* p on a row <= y0, or v~(p) = v_inf(p): v~ <= v_inf at the neighbours, so Lap v~(p) <= Lap v_inf(p) <= 1.
* y > y0 and v~(p) = T(y) < v_inf(p): neighbours (x +- 1, y) have v~ <= T(y) (or the side datum 0 <= T(y)); (x, y + 1)
  has v~ <= T(y + 1); (x, y - 1) has v~ <= T(y - 1) if y - 1 > y0, and if y - 1 = y0 then v~ = v_inf(x, y0) <= M <=
  tri(k) = T(y0). So Lap v~(p) <= T(y + 1) + T(y - 1) - 2T(y) <= 1.
So v~ is in V_inf and v~ <= v_inf; leastness gives v_inf = v~ <= T on rows > y0, and T = 0 on rows >= y0 + k. []

(y0 = 0 with M = max g is exactly Le Borgne-Rossin's sqrt2 bound. The same proof works verbatim in V_H on the top
half of a rectangle.)

Why this is special to the band: it needs a global obstacle (U >= B, i.e. v >= 0, from sec. 1.1) whose coincidence set
is the band, and a 1-D integer barrier with Lap = 1 that matches the obstacle exactly below a row. For Kaiser's central
square (piece (1,1,0)) there is no such global obstacle, which is presumably why he needs the trace/recurrence
rigidity machinery. For our cap the obstacle structure makes the "limsup" direction elementary.

### 3.2 Proof of T3  [proved given T1]

n = W + 1. By 2.7, v-hat_n -> vbar uniformly on [0,1] x [0, 3/4], vbar continuous, vbar = 0 for eta >= 1/sqrt2,
so h_inf <= 1/sqrt2.

liminf: let eta < h_inf. By definition of sup there are eta' in (eta, h_inf] and xi' with a := vbar(xi', eta') > 0.
For n large, v_inf(round(n xi'), round(n eta')) > a n^2/2 > 0, so c >= round(n eta') >= n eta' - 1/2 > n eta. Hence
liminf c/n >= eta for every eta < h_inf.

limsup: let eta0 in (h_inf, 3/4) and y0 := ceil(n eta0). vbar(., eta0') = 0 for eta0' >= h_inf, so by uniform
convergence (and continuity of vbar), M_n := max_x v_inf(x, y0) = o(n^2). Lemma 3.1: c <= y0 + sqrt(2 M_n) + 1 =
n eta0 + o(n). So limsup c/n <= eta0 for every eta0 > h_inf.

Hence c/n -> h_inf, and c/W -> h_inf. By T4, H_switch(W)/W = (2c + 2)/W -> 2 h_inf and cap_rows/W = (c + 1)/W -> h_inf. []

### 3.3 Measurements [num, exact integers]

* Lemma 3.1 is sharp to one row at every tested width: min over y0 of (y0 + k(y0)) equals c + 1 for W = 50, 100, 200,
  300, 600 (`t3_decay.py`, `t3_decay.json`). The last rows have M = 1, 3 (= tri(1), tri(2)), i.e. the column maximum
  is an exact integer parabola at the bottom of the cap.
* Nondegeneracy profile: with d = c + 1 - y0, 2M(y0)/d^2 lies in [1.002, 1.2] for 5 <= d <= 0.3 W (W = 600; median
  1.011, decreasing with W: 1.10, 1.057, 1.031, 1.021, 1.011 for W = 50 .. 600). So M(y0) ~ (h n - y0)^2/2: the
  quadratic growth of the P0 piece (v_etaeta = 1) right up to the band, matching the barrier's curvature. Not needed
  for the proof; it says the bound of Lemma 3.1 is asymptotically tight, not just sufficient.

---------------------------------------------------------------------------------------------------------------------

## 4. T2, analytic side: when is an explicit u the viscosity solution?

Orchestrator's task (17:23Z): give the cleanest sufficient condition, say what extra structure of the piece
decomposition makes it hold, and say what is needed at walls and corners. The construction and its numerics stay
with L6. Notation: Omega = (0,1) x (0, rho), rho = 3/2 (any rho > sqrt2 works, sec. 2.7). "D^2u(x) in dGamma_3" means
D^2u(x) in cl(Gamma_3) and D^2u(x) not in int Gamma_3.

### 4.0 Interface: Theorem I (identification) -- the statement all lines target

Omega = (0,1) x (0, 3/2), b = xi(xi - 1), h = 0.6813970699... (L6/L7 closed form). u* is built on the closed top-left
quadrant Q = [0, 1/2] x [0, 3/4] and extended to cl Omega by the reflections xi -> 1 - xi, eta -> 3/2 - eta.

**Theorem I.** Suppose u* on Q has a decomposition Q cap Omega = (union_j D_j) union N', with D_j pairwise disjoint,
relatively open in Q cap Omega, and u* = F_j on D_j, satisfying:

* **P1 (walls and corners).** Either (P1a) sup |Du*| < inf on Q cap Omega and u* -> 0 at a dense set of points of
  Q cap dOmega; or (P1b) max(2 xi(xi - 1), 2 eta(eta - 3/2)) <= u* <= 0 on Q. [sec. 4.12]
* **P2 (C^1).** u* in C^1(Q cap Omega), with Du* continuous up to the axes xi = 1/2 and eta = 3/4 (inside Omega).
* **P2-axis.** d_xi u* = 0 on {xi = 1/2} and d_eta u* = 0 on {eta = 3/4}. Sufficient: every piece whose closure meets
  the axis is symmetric there (c = 0 and gx = -a/2; for eta = 3/4: c = 0 and ge = -(3/4) b, b = the eta-eta coefficient). Checked for Y0, P0, b (sec. 4.13).
* **P3 (Hessians on dGamma_3).** Each F_j is either a quadratic whose Hessian is on dGamma_3, certified by:
  an integer (a, b, c) with a + b = 3 (on dGamma by sec. 4.6 and 4.9); or diag(2,0) (sec. 4.5); or a Ford/packing
  centre m(C), C in the band packing (sec. 4.11, LPS Thm 1.2). Or D_j is an acute contact triangle and F_j is the LPS
  Apollonian fill (LPS GAFA Thm 7.2: C^{1,1}, Hessians in dGamma a.e.).
* **P4 (local Hessian bound).** For every compact K in Omega, sup_j ess sup_{D_j cap K} |D^2 F_j| < inf.
* **P5 (small residual).** For every compact K, N' cap K lies in a countable union of rectifiable curves (segments,
  Apollonian arcs, the seam, contact points). Then |N'| = 0, and a.e. line in every direction meets N' cap K in a
  countable set (Eilenberg's inequality, Federer 2.10.25).
* **P6 (band and cap edge).** u* = b on {h <= eta <= 3/4}, and for every eta < h there are xi and eta' in (eta, h) with
  u*(xi, eta') > b(xi) (e.g. P0 = b + (eta - h)^2/2 on the centre column just above h).

Then u* = lim u_n uniformly (T1), c(W)/W -> h and cap_rows/W -> h (T3), and H_switch(W)/W = (2c + 2)/W -> 2h (T4):
**switch ratio = 2h = 1.3627941...**

Proof. P5 and Lemma R (any two directions) with P4 and P2 give u* in C^{1,1}_loc on the open quadrant; the reflections
preserve C^{1,1} across the axes by P2-axis (sec. 4.13). P3 gives D^2 u* in dGamma_3 a.e.; reflected Hessians stay on
dGamma_3 because Gamma_3 is invariant under the lattice reflections (w(x, y) -> w(-x, y) maps witnesses of (a, b, c) to
witnesses of (a, b, -c)). P1 gives continuity on cl Omega with zero boundary values (sec. 4.12). Theorem V: u* is the T1
solution. P6: top(u* - b) = h, and T3, T4 finish. []

Who checks what:
| P | construction / proof | exact or numerical checks | Lean |
|---|---|---|---|
| P1 | L10 (wall fills), L9 (sec. 4.12 reduction) | L6: sup \|Du*\| or the barrier sandwich, piece by piece | - |
| P2 | L10 (seam, walls, Farey interfaces) | L6: gap = 0 at contacts (2e-16 already) | - |
| P2-axis | L9 (sec. 4.13) | L6: symmetry of axis pieces (done for Y0, P0, b) | easy |
| P3 | LPS (cited) | L6: each circle in the band packing (exact rational arithmetic) | L8: integer witnesses, tr <= 3 lemma |
| P4 | L10 | L6: max piece Hessian on compacts away from the corners | - |
| P5 | L10 (seam Lipschitz graph, Apollonian arcs) | L6/L9 numerics (chord slopes in [-1, 1]) | - |
| P6 | L6/L7 (P0 - b = (eta - h)^2/2) | exact algebra | L8 |

### 4.1 Verification theorem  [proved; interior part = LPS GAFA Prop. 2.8]

**Theorem V.** Let u in C(cl Omega) with u = 0 on dOmega, u in W^{2,inf}_loc(Omega) (equivalently Du locally
Lipschitz in Omega), and D^2u(x) in dGamma_3 for a.e. x in Omega. Then u is a viscosity solution, so by T1 it is the
scaling limit: u = lim u_n, and (T3) c(W)/W -> sup{eta : (u - b)(., eta) is not identically 0}.

Proof. Two order facts: cl(Gamma_3) is downward closed (G1), and the complement of int Gamma_3 is upward closed
(if B >= A and B in int Gamma_3, then a ball around B lies in Gamma_3 and A + E <= B + E puts a ball around A
in Gamma_3). Both sets are closed. u is twice (Peano) differentiable a.e. (Rademacher applied to Du), with
pointwise Hessian = the a.e. weak Hessian.
* Subsolution. phi in C^2 touches u from above at x0; WLOG strictly on cl B(x0, r). u - phi is semiconvex near x0
  (u in C^{1,1}, phi in C^2). Jensen's lemma: for small delta, the set K of points x in B(x0, r) at which
  u - phi + p.x has a local max for some |p| <= delta has positive measure. So K contains a point x where u is twice
  differentiable and D^2u(x) is not in int Gamma_3. At that local max, D^2u(x) <= D^2phi(x). By upward closedness,
  D^2phi(x) is not in int Gamma_3. Let r, delta -> 0: such x -> x0, D^2phi(x) -> D^2phi(x0), and the complement of
  int Gamma_3 is closed. So D^2phi(x0) is not in int Gamma_3.
* Supersolution. phi touches from below: phi - u has a local max and is semiconvex (u is semiconcave). The same
  argument gives D^2phi(x) <= D^2u(x) in cl(Gamma_3), so D^2phi(x) in cl(Gamma_3) (downward closed), and in the
  limit (closed) D^2phi(x0) in cl(Gamma_3).
* Boundary: u = 0 on dOmega by hypothesis. T1's uniqueness concludes. []

Citation: LPS GAFA (arXiv 1208.4839) Prop. 2.8 proves exactly the interior statement (u in C^{1,1}, D^2u in dGamma
a.e. => D^2u in dGamma in the viscosity sense) with a self-contained proof: perturb by -eps|x|^2/2 + p.x, and the
touching set has positive measure because the slope map is Lipschitz onto a ball. That is Jensen's lemma proved in
place (orchestrator's reading; I have not seen the PDF). The one-sided versions (Lemma V) follow from the same proof,
because each inclusion uses only its own one-sided a.e. condition. CIL remains cited only for comparison (sec. 2.6);
LPS Prop. 2.7 states comparison without proof.
Degenerate ellipticity costs nothing: only the two order facts and closedness are used. Nothing is assumed at the
corners or walls beyond continuity up to dOmega with zero values (W^{2,inf} is required only on compact subsets of
the open rectangle).

### 4.2 Why "C^1 + quadratic pieces of full measure" is not enough  [example; uses LPS Thm 1.2 via 4.11]

1-D obstruction: F(s) = int_0^s Cantor(t) dt is C^1, F'' = 0 a.e., but F' has a Cantor part. 2-D version for our
equation: u = b(xi) + kappa F((xi + eta)/sqrt2) is C^1 with D^2u = diag(2, 0) in dGamma_3 a.e. At s0 = 1/4 (= 0.020202..._3, a two-sided
accumulation point of the Cantor set, self-similar under s -> 1/4 + (s - 1/4)/9 with Cantor(s) scaled by 1/4), the
mean increase of Cantor on [s0, s] is of order |s - s0|^{log 2/log 3} on both sides, so F lies above its tangent by >= M(s - s0)^2/2
locally, for every M. So phi = b + kappa(tangent + M(s - s0)^2/2) touches from below with
D^2phi = diag(2, 0) + kappa M e e^T, e = (1,1)/sqrt2. In the brief's coordinates z = (2, kappa M), t = 2 + kappa M,
and m(2, z2) = 0 for small z2 (the line x = 2 of the band packing): D^2phi is not in cl(Gamma_3), so u is not a
supersolution. [m(2, z2) = 0 for every z2: x = 2 is a boundary line of the band packing (period 2 in x), circles only touch it,
so (2, z2) is inside no circle; certificate of sec. 4.11.] So Theorem V genuinely needs W^{2,inf}, i.e. no singular part in D(Du).

### 4.3 Lemma R: W^{2,inf} from a piece decomposition  [proved]

**Lemma R.** Let u in C^1(Omega). Suppose Omega = (union of disjoint open sets D_j) union N', and fix two linearly
independent directions e1, e2. Assume for every compact K in Omega there is C_K with:
(i) |Du(x) - Du(y)| <= C_K |x - y| whenever the segment [x, y] lies in D_j cap K for one j;
(ii) for i = 1, 2 and a.e. line l in direction e_i, N' cap l cap K is countable.
Then Du is Lipschitz on every compact parallelogram P in Omega with sides parallel to e1, e2, with constant
kappa C_P (kappa depends only on the angle between e1 and e2). Hence u in W^{2,inf}_loc(Omega). If moreover |N'| = 0
and on each D_j the a.e. Hessian lies in dGamma_3, then all hypotheses of Theorem V hold in Omega.

Proof. 1-D fact: if f is continuous on [a, b] and D^+f(t) := limsup_{s -> t+} (f(s) - f(t))/(s - t) <= 0 for all t
outside a countable set E, then f is nonincreasing. [Suppose f(b) - f(a) = delta > 0. Put eps = delta/(2(b - a)) and
F(t) = f(t) - f(a) - eps(t - a). Then F(a) = 0 and F(b) = delta/2. Pick y in (0, delta/2) outside the countable set
F(E), and t* = sup{t : F(t) <= y}. Then t* < b, F(t*) = y, so t* is not in E, and F > y on (t*, b]. Hence
D^+F(t*) >= 0, i.e. D^+f(t*) >= eps > 0. Contradiction.]
Take a line l = {x + t e1} meeting P in a segment, with N' cap l cap P countable (a.e. line, by (ii)). Let
g(t) = Du(x + t e1). At t with x + t e1 outside N', the point lies in some open D_j; a small segment around it lies
in D_j cap K, so by (i) limsup_{s -> t} |g(s) - g(t)|/|s - t| <= C |e1|. For any unit nu, apply the 1-D fact to
t -> +-<g(t), nu> - C|e1| t. This gives |g(s) - g(t)| <= C |e1| |s - t| on l cap P. Continuity of Du extends this
from a.e. line to every line in direction e1 meeting P; likewise for e2. For x, y in P, go from x along e1 to a
point z and then along e2 to y, staying in P. Then |x - z| + |z - y| <= kappa |x - y|. []

### 4.4 What the piece structure of u* must provide (application of Lemma R)

Take e1 = vertical and e2 = a direction of slope 2 (any two directions steeper than 45 degrees). Expected
decomposition: D_j = the open P_c/Y_c/integer pieces, the open acute LPS triangles (filled by Apollonian
triangulations), the wall-layer pieces and triangles, the band and its reflection; N' = the seam curve, triangle
edges, contact points, crease lines, and the line eta = h. Then:
* Countably many segments and points meet a.e. line in a countable set.
* **The seam must not be "Cantor-like" for lines in e1, e2.** It suffices that the seam is a 1-Lipschitz graph
  eta = f(xi): then it meets every line steeper than 45 degrees in at most one point. Numerically it is.
  `S_xi` is strictly increasing in c, and the chord slopes between consecutive Farey seam points lie in [-1, 1] at
  depths 4, 6, 8 (range -0.999 .. 1.000 at depth 8 on [-1, 0]; L6's `seam.py`, run by L9). Structural reason
  (conjectural): P_c - Y_c = ((xi - S_xi)^2 - (eta - S_eta)^2)/2k^2 vanishes on the two 45-degree lines through S(c),
  so a seam built from P/Y contacts stays in the cones |d eta| <= |d xi|. Consequence: the seam is rectifiable.
  Total variation of S_eta on [-1, 0] is 0.228 at depth 8, below the S_xi span 0.293. The polygonal length on
  [-1, 0] grows 0.3546, 0.3629, 0.3691, 0.3750, 0.3796 over depths 4..8 and is bounded by sqrt2 * 0.293 = 0.415.
* Inside each LPS triangle, W^{2,inf} with Hessians in dGamma_3 must come from LPS (Thm 1.3 / 7.2: piecewise-quadratic
  C^{1,1} fillings with Hessians on the packing). [recon: I have not seen the proof; the constant in (i) is then the
  max piece Hessian, which is bounded on compacts away from the corners.]

### 4.6 One-sided version (Lemma V) and finite objects  [proved]

**Lemma V.** Let v in C^{1,1}_loc(Omega) be continuous on cl Omega.
(a) If D^2 v in cl(Gamma_3) a.e., then v is a viscosity supersolution in Omega.
(b) If D^2 v is not in int Gamma_3 a.e., then v is a viscosity subsolution in Omega.
Proof: the two bullets of the proof of Theorem V, each separately (each uses only its own one-sided a.e. condition
and its own order fact). Degenerate ellipticity causes no trouble. []

**Lemma M (finite min / max, no regularity needed).** If locally v = min_i q_i, a finite min of C^2 functions with
D^2 q_i in cl(Gamma_3) everywhere (e.g. quadratics with Hessian in cl Gamma_3), then v is a supersolution. If locally
s = max_i q_i with D^2 q_i never in int Gamma_3, then s is a subsolution.
Proof. If phi touches min_i q_i from below at x0 and q_j is active at x0, then phi <= v <= q_j with equality at x0, so
phi touches q_j from below and D^2 phi(x0) <= D^2 q_j(x0) in cl Gamma_3. Max: phi >= s >= q_j, so
D^2 phi(x0) >= D^2 q_j(x0), which is not in int Gamma_3, and the complement of int Gamma_3 is upward closed. []
So concave creases are allowed in supersolutions and convex creases in subsolutions. A C^1 finite piecewise-quadratic
v with pieces bounded by finitely many algebraic curves is C^{1,1}_loc by Lemma R (an algebraic curve of bounded degree
meets a.e. line in boundedly many points), so Lemma V applies to it too.

**Continuum obstacle [proved].** u >= b on cl Omega, b = xi(xi - 1): U_n >= B (Prop. 1.1), so
u_n(xi, eta) >= B(round(n xi))/n^2 -> b uniformly, hence u = lim u_n >= b.

**Corollary (rigorous two-sided bounds from finite objects).** Let u be the T1 solution (rho = 3/2) and, for a
function f, let top(f) := sup{eta <= 3/4 : f(xi, eta) > b(xi) for some xi}. Then h_inf = top(u) (T3; u >= b), and:
* if v is a supersolution (Lemma V(a) or M), continuous on cl Omega, with v >= 0 on dOmega, then u <= v
  (comparison, sec. 2.6, with ubar = u), so {u > b} is inside {v > b} and **h_inf <= top(v)**;
* if s is a subsolution, continuous, with s <= 0 on dOmega, then s <= u, so **h_inf >= top(s)**.
Switch ratio in [2 top(s), 2 top(v)]. Both are certified by finitely many checks: each piece Hessian in cl Gamma_3
(resp. not in int Gamma_3), C^1 or the correct-sign creases, and the boundary signs.

How to certify membership of a Hessian, finitely:
* A in Gamma_3: exhibit an integer w with Lap w <= 3 and w - q_A bounded (for rational A, periodic, so one period
  is a finite check; LPS Lemma 3.1 / L6's torus check).
* A not in int Gamma_3: elementary if tr A = 3, because **Gamma_3 is inside {tr <= 3}** [proved: if tr A > 3 and w
  witnesses A, take A' = A - delta I with tr A' > 3; then w - q_{A'} >= delta|x|^2/2 - o(|x|^2) -> +inf attains a global
  min at some x0, where 0 <= Lap(w - q_{A'})(x0) = Lap w(x0) - tr A' < 3 - 3: contradiction. The discrete Laplacian of
  q_{A'} is exactly tr A'.] Hence int Gamma_3 is inside {tr < 3}. Also diag(2,0) (sec. 4.5, 1a). For other boundary
  Hessians (trace in (2,3)): the LPS certificate of sec. 4.11 (A = m(C), C in the band packing, is on dGamma_3).

### 4.7 Limit theorem  [proved]

**Theorem L.** Let v_d in C(cl Omega) with v_d = 0 on dOmega, v_d -> v uniformly on cl Omega. Assume that for every
compact K in Omega, sup_d ||D^2 v_d||_{L^inf(K)} < inf, and that for a.e. x, D^2 v_d(x) converges to some
A(x) in dGamma_3 (e.g. eventually constant, with the constant in dGamma_3). Then v is the T1 solution.

Proof. On K, the Dv_d are equi-Lipschitz and v_d converges uniformly, so Dv_d -> Dv uniformly on compacts (Arzela-Ascoli
plus uniqueness of the limit), and Dv is Lipschitz: v in C^{1,1}_loc. D^2 v_d -> D^2 v in distributions, and
D^2 v_d -> A a.e. with a uniform bound on K, so by dominated convergence D^2 v_d -> A in L^1(K). Hence D^2 v = A a.e.,
which lies in dGamma_3 (a closed set: cl Gamma_3 minus the open int Gamma_3). Theorem V applies. []
Why each hypothesis is there: the uniform C^{1,1} bound excludes a Cantor part in the limit (sec. 4.2). A.e. convergence
of the Hessians is needed because dGamma_3 is not convex, and weak-* limits of Hessians in dGamma_3 can leave it
(example: Y0 = (1,2,0) and P0 = (2,1,0) are both on dGamma_3, but their average (3/2, 3/2, 0) has z = (0,0),
t = 3 > 2 = 2 + m(0,0), so it is outside cl Gamma_3 altogether [sec. 4.11]). Without it, if the v_d are supersolutions, one only gets that v is a
supersolution (stability of supersolutions under uniform limits, cl Gamma_3 closed), which by itself gives h_inf <= top(v).

### 4.8 Corners and walls

Nothing in 4.1, 4.6, 4.7 needs Hessian bounds up to dOmega. Theorem V, Lemma V and Theorem L use C^{1,1} only on
compact subsets of the open rectangle, and the boundary enters only through continuity on cl Omega and the boundary
values (= 0, or the sign condition in the Corollary). Comparison (2.6) needs only semicontinuity up to the boundary.
So ln(1/r) Hessian growth at the four corners is harmless, **provided v is continuous at the corners with value 0**
(for u*: sup over |x - corner| = r of |u*| -> 0). The same holds along the walls (the wall-layer Hessians may be
unbounded toward the walls without harm).

### 4.5 Checklist for u* (for L6)

Status: V = verified (by whom), N = numerical, O = open, R = from a source not checked here.

| # | Property (on the rectangle 1 x 3/2, by symmetry from the top-left quadrant) | Status |
|---|---|---|
| 1 | Every piece Hessian is in dGamma_3 (Ford centres P_c, Y_c, integer pieces, wall Ford family, LPS gasket pieces) | P/Y: N (L6 7(a), 1e-9) + R (LPS circle description); wall family and gasket: O |
| 1a | Band Hessian diag(2,0) is in dGamma_3 | **V (L9)**: in Gamma_3 via the witness B; not in int Gamma_3 because by T4 + T1 the true limit equals b on an open strip (rows c+1..H-c, c/n <= 1/sqrt2 + o(1)), and a viscosity subsolution touched by phi = b from above forces diag(2,0) not in int Gamma_3 |
| 2 | u* in C^1(Omega): every adjacency is a tangency, including the reflections across xi = 1/2 (needs d_xi u* = 0 there) and eta = 3/4 | Farey neighbours: N (L6, 2e-16); centre line and accumulation at the seam: O |
| 3 | Decomposition as in 4.4 with \|N'\| = 0; seam a 1-Lipschitz graph over xi | Lipschitz graph: N (L9, depth 8); a proof from the P/Y cone structure: O |
| 4 | Piece Hessians bounded on compacts of the open rectangle (\|c\| -> inf only at the corners) | N (by construction); O as a statement for the wall layers |
| 5 | Each acute contact triangle is filled with a C^{1,1} Apollonian triangulation whose pieces are in dGamma_3 | R (LPS Cor 1.4, Thm 7.2) + N (acuteness, L6: 3060 triangles, angles 53-67 deg) |
| 6 | Wall layers exist and satisfy 1-5 | O (L6 7.2-7.4: consistent on [-1,0] to depth 4) |
| 7 | u* continuous on the closed rectangle, = 0 on the walls, -> 0 at the four corners | walls: N partly (P_n, Y_n touch the walls); corners: O (need sup over \|x - corner\| = r of \|u*\| -> 0; the ln(1/r) Hessian growth is harmless for Theorem V) |
| 8 | u* - b = 0 exactly for h <= eta <= 3/2 - h, and not identically 0 on rows just above h | V by construction (P0 - b = (eta - h)^2/2, L6) given 1-7 |

| 9 | Finite-depth objects (L6, PS-style): each supersolution v_d is a min of quadratics with Hessians in Gamma_3 (or C^1 with them), each subsolution a max with Hessians not in int Gamma_3; v_d >= 0, s_d <= 0 on the walls | per object: finite exact checks (Lemma M, Corollary 4.6); certify Hessians by periodic witnesses (in Gamma_3) or tr = 3 / LPS (not in int) |
| 10 | For the limit route (Theorem L): uniform interior Hessian bounds over depth, and a.e. convergence of D^2 v_d to a point of dGamma_3 | O |

If 1-7 hold, Theorem V + T1 give u* = lim u_n, and T3 gives c(W)/W -> h = 0.6813970699..., switch ratio 2h.
Nothing in this chain needs a rate or C^{1,alpha} up to the boundary.

### 4.9 Lemma M with domains, and the finite-depth upper bound  [proved]

Setting: finitely many C^2 functions q_i (e.g. quadratics) and closed sets D_i covering cl Omega;
v(x) := min{q_i(x) : x in D_i}. Call i **active** at x if x in D_i and q_i(x) = v(x).
**Condition (W)** at x: some active i has x in int D_i (interior relative to cl Omega if x is on dOmega).
Equivalently (the orchestrator's formulation): for every i with x in dD_i, either q_i(x) > v(x), or some j has
x in int D_j and q_j(x) = v(x). [Equivalence: take any active i; if x is in int D_i we are done, otherwise x is in dD_i
and q_i(x) = v(x), so the second alternative gives an active interior j. Conversely (W) gives the witness directly.
"v <= q_j near x" is automatic for x in int D_j.]

**Lemma M'.** (a) v is lower semicontinuous on cl Omega, always. (b) At every x where (W) holds, v is upper
semicontinuous, so v is continuous on the set where (W) holds. (c) If (W) holds at every x in Omega and every
D^2 q_i lies in cl Gamma_3 (on D_i suffices), then v is a viscosity supersolution in Omega.
Mirror: s := max{q_i(x) : x in D_i}, (W) with the same wording, D^2 q_i never in int Gamma_3 => s is usc, continuous
where (W) holds, and a subsolution.

Proof. (a) f_i := q_i on D_i, +inf off D_i, is lsc (D_i closed, q_i continuous); v = min_i f_i is a finite min of lsc
functions. (b) Let j be active with x in int D_j. For y near x, y in D_j, so v(y) <= q_j(y) -> q_j(x) = v(x).
No circularity: (b) uses only the existence of one active interior piece, not continuity of v. (c) Let phi touch v
from below at x in Omega and j as in (b). Near x, phi <= v <= q_j, with equality at x, so phi touches q_j from below
and D^2 phi(x) <= D^2 q_j(x) in cl Gamma_3, hence D^2 phi(x) in cl Gamma_3 (downward closed). The mirror is the
same with the inequalities reversed and upward closedness of the complement of int Gamma_3. []

**Corollary U (finite-depth upper bound, no limit theorem).** Let v be as in Lemma M'(c) on Omega = (0,1) x (0, 3/2),
with v >= 0 on dOmega and v = b on the strip {h' <= eta <= 3/2 - h'}. Then h_inf <= h', i.e. the switch ratio is
<= 2h' (and cap_rows/W -> h_inf <= h').
Proof. v is lsc (M'(a)), a supersolution (M'(c)), and >= 0 = u on dOmega. The comparison of sec. 2.6 needs only ubar
usc (u is continuous) and the supersolution lsc, so u <= v. With u >= b (sec. 4.6) this gives u = b on the strip, so
top(u) <= h', and h_inf = top(u) (T3). [] (Continuity of v is not needed for this direction.)

**Band junction check (for L6's v with h' = h).** Pieces near eta = h: b with D_b = {h <= eta <= 3/2 - h} (closed),
P0 = b + (eta - h)^2/2 (identically, L6) with D_P0 reaching eta = h + delta. On eta = h: x is in dD_b, b is active
(P0 = b there, and nothing below), and P0 is active with x in int D_P0: (W) holds with witness P0. On
h < eta <= h + delta: P0 > b, so v = b and P0 is strictly inactive on its boundary eta = h + delta. Hessians:
diag(2,0) is in Gamma_3 (witness B); diag(2,1) is in Gamma_3 via the integer witness x(x-W-1) + y(y-1)/2, Lap = 3.
More generally **every integer Hessian (a, b, c) with a + b <= 3 is in Gamma_3** via the witness
a x(x-1)/2 + b y(y-1)/2 + c xy (integer-valued, Lap = a + b). This covers P_n = (2,1,-n) and Y_n = (1,2,-n).
Ford pieces need periodic witnesses; pieces with trace <= 2 are in Gamma_3 by Pegden-Smart Prop. 6 (shifted) [R]
or by an explicit witness. So the band junction is fine. The cap side of L6's v is L6's to check, piece by piece,
with (W) at every domain-boundary point, including the wall corners (relative interiors in cl Omega).

### 4.10 The lower-bound side: what it needs

(i) **Any lower bound on h_inf must use non-membership information about Gamma_3.** Monotonicity: if
Gamma_3 were replaced by a larger downward-closed Gamma' (keeping b's Hessian on dGamma'), the least supersolution
would decrease, and so would top(u). Supersolutions and witnesses only certify membership, so they can only give upper
bounds. A lower bound needs that certain Hessians are not in int Gamma_3. Elementary certificates exist only for
tr = 3 (sec. 4.6) and diag(2,0) (sec. 4.5, 1a). The Ford-centre Hessians (trace in (2,3)) need LPS's description of
cl Gamma as the Apollonian band packing set (LPS GAFA Thm 1.2; certificate in sec. 4.11). This is the irreducible external input for
h_inf >= h.

(ii) **Explicit finite subsolutions look obstructed.** With only tr >= 3 pieces plus b, the best one can do is roughly
the Lap = 3 Poisson solution: s - b at xi = 1/2 is -1/8 + (12/pi^3) e^{-pi eta} + ... > 0 only for eta < ~0.36. To
approach h, a finite-depth s must use the model's boundary pieces and must cap every unresolved gap (seam and gasket
neighbourhoods) with a piece that is active inside the gap and strictly inactive on the gap boundary. A single
quadratic cap f against a neighbour q_i needs f - q_i < 0 on the outer boundary arc and > 0 inside. Over a gap
surrounded by pieces on all sides, this forces D^2 f below the neighbours' Hessians in the surrounding directions,
while D^2 f must stay outside int Gamma_3. For three mutually tangent neighbours on dGamma_3 the natural candidate is
the next Soddy piece, which leaves three smaller gaps: the regress does not terminate at finite depth. Shifting
pieces down by eps_i does not help at indefinite contacts: whichever piece has the smaller shift stays active along a
whole cone that reaches into the other's patch, where it exceeds u. That contradicts s <= u, which comparison forces.
I found no way around this and believe the explicit finite-subsolution route is the wrong tool. [assessment, not a theorem]

(iii) **The route that does work: identification through u* itself.** Lower bound = Theorem I (top of sec. 4)
applied to u*, which gives top(u) = h exactly. (Correction, orchestrator 17:44Z: Theorem L does not apply to L6's
min-type v_d. Their concave creases put a negative singular part in D^2 v_d, so there is no uniform W^{2,inf} bound.
Theorem L is for C^1 finite objects only.) No subsolution is constructed. The non-interiority of the Ford Hessians enters
through LPS Thm 1.2 (sec. 4.11).

(iv) A partial, LPS-free lower bound is available in principle: L6's K_L relaxation uses only integrality. U_id >= U_L
per W is proved (L6 5.1), and K_L's depth gives cap/W >= 0.6708 numerically. Making it a limit statement needs a
T1-type convergence for the K_L class. The proof of sec. 2 should adapt, since K_L is defined by local integer
conditions with a least element. Then the switch ratio is >= 2 h_L ~ 1.342 rigorously, but well short of 1.3628. [open, not attempted]

### 4.11 Exact dGamma_3 certificate from LPS Thm 1.2, and the normalisation check

Source (orchestrator's reading of LPS GAFA, docs/literature.md Addendum 2): cl Gamma = P-down, with the
parametrisation A = M(x, y, t) <-> (z, t) = ((a - b, 2c), a + b), gives

    cl Gamma = {(z, t) : t <= 2 + m(z)},   m(z) = max over circles C of the band packing B of (r_C - |z - centre_C|)

(m is taken as the positive part). For A = m(C), the Hessian at the centre of C in B, t = 2 + r_C and m(centre_C) = r_C,
because packing interiors are disjoint and no other circle contains centre_C. So A is in cl Gamma, and A + eps I
(t + 2 eps at the same z) is not, so **A is on dGamma**. This certifies every Ford-centre piece (P_c, Y_c, the wall
Ford families, LPS gasket pieces) as on dGamma_3, provided the circles are exactly in B.

**Normalisation (Gamma_3 here vs LPS's Gamma).** (a) Closures and interiors agree whatever the witness convention:
"w >= q_A - o(|x|^2)" vs LPS's exact "w >= q_A". If w witnesses A in the o-sense, then w + C_eps >= q_{A - eps I} exactly,
and integer constants keep Lap. (b) Cutoff and Laplacian: everything I have proved independently agrees with
t <= 2 + m and with no other normalisation:
* Gamma_3 is inside {tr <= 3} (sec. 4.6) <-> max m = 1 (unit circles);
* every integer (a, b, c) with a + b <= 3 is in Gamma_3 (sec. 4.9): (3,0,0) -> z = (3,0), the centre of a unit circle,
  t = 3 = 2 + 1; (2,1,-n) -> z = (1,-2n), a unit-circle centre, t = 3; (1,2,-n) -> (-1,-2n), likewise; trace <= 2
  always satisfies t <= 2 <= 2 + m;
* diag(2,0) is on dGamma_3 (sec. 4.5, 1a, via T1 + T4) <-> z = (2,0) is a tangency point of the circles centred
  (1,0) and (3,0), so m = 0 and t = 2 = 2 + m;
* L6 sec. 2: well-fitted Hessians of U_id (our cutoff-3 object, unnormalised Laplacian) lie on t = 2 + m(z) to 1.5e-3.
A factor-of-scale error (e.g. a normalised Laplacian, cutoff 3/4) would break the first two items. So Gamma_3 here is
LPS's cl Gamma in the brief's coordinates. [consistency verified; the identification itself rests on LPS Thm 1.2]

### 4.12 Checklist item 7: walls and corners  [proved reductions]

**Lemma B1 (Lipschitz route).** If u* is in C^1(Q cap Omega) with |Du*| <= G there, then u* is G-Lipschitz on the convex
set Q cap Omega, so it extends uniquely and continuously to Q. If u* -> 0 at a dense set of boundary points of Q in
dOmega, the extension is 0 on all of Q cap dOmega. []
How to get sup |Du*| < inf despite ln(1/r) Hessians: on compacts away from the corners, Du* is Lipschitz (P4, P5,
Lemma R). Suppose |D^2 u*| <= C(1 + ln(1/r)) a.e. near a corner (r = distance to the corner) and Du* is bounded at
one point. Integrating along a ray toward the corner gives |Du*| <= |Du*(x1)| + C int_0^1 (1 + ln(1/r)) dr < inf,
since ln is integrable at 0. Lemma R makes this rigorous: Du* is Lipschitz with constant sup over the segment of the
bound, applied on short segments. Near the walls away from the corners the wall-layer Hessians must be bounded (P4 up to
the wall), or have an integrable blow-up of the same kind.
What L10/L6 must supply: (i) a bound |D^2 F_j| <= C(1 + ln(1/dist(x, corners))) on every patch near the four corners
(measured: cross curvature ~ 1.5 ln(1/r)) and up to the walls; (ii) every wall-adjacent piece -> 0 at its wall
points, e.g. Y_n, P_n and the wall Ford pieces touch the wall with min = 0 (L6: done for n = 0..12), and the wall
contacts are dense on the walls.

**Lemma B2 (barrier route).** If L <= u* <= 0 on Q with L = max(2 xi(xi - 1), 2 eta(eta - 3/2)), then u* is continuous
on Q cap dOmega with value 0. Proof: L is continuous and vanishes on dOmega. [] This needs no Hessian information
at all. The sandwich is necessary for the true solution (T1 theorem), so it is a fair test. It is checkable piece by
piece: each quadratic F_j satisfies F_j <= 0 and F_j >= L on its patch, and both are quadratic inequalities on a patch.
Near a corner, L ~ -2 min(xi, eta) and u* must be O(r) with slope <= 2 in each direction. In the self-similar corner
(u -> lambda^-2 u(lambda x) - xi eta per level), u* = O(r^2 ln(1/r)), so the sandwich should hold with room.
[the O(r^2 ln) is my reading of the brief's corner scaling: per level of c, u gains -xi eta, which is O(r^2) times the
number of levels ~ ln(1/r); not verified]

### 4.13 Centre lines (P2-axis)  [proved]

**Lemma S.** Let f be C^1 on [a, 1/2] x I (Du continuous up to xi = 1/2), d_xi f(1/2, eta) = 0 for eta in I. Its even
reflection f(1 - xi, eta) is C^1 on [a, 1 - a] x I. If Df is also Lipschitz on the half, the reflection has Lipschitz
gradient (constant at most doubled). Proof: d_eta f and xi -> d_xi f are continuous across xi = 1/2. The reflected
d_xi changes sign and agrees (= 0) on the axis, and d_eta agrees by symmetry. For the Lipschitz claim, split a segment
at its axis crossing. []
**Sufficient piece condition:** every piece whose closure meets xi = 1/2 inside Omega is a quadratic symmetric about
xi = 1/2 (cross term c = 0 and gx = -a/2). Then the reflection reproduces the same quadratic and there is no interface
at all. Checked on L6's table: P0: a = 2, gx = -1.0; Y0: a = 1, gx = -0.5; band b: a = 2, gx = -1. All exact.
Accumulation point S(0) = (1/2, beta): the non-symmetric Farey pieces P_{-1/q}, Y_{-1/q} accumulate there. C^1 at that
one point needs Du* continuous at S(0) from the quadrant, which is part of P2 (L10), with limit Du(Y0) = Du(P0)
there. d_xi of Y0 vanishes on the axis, so Lemma S applies.
eta = 3/4 lies inside the band (h < 3/4), where u* = b does not depend on eta. Nothing to check there.

---------------------------------------------------------------------------------------------------------------------

## 5. LPS-free lower bound: the K_L relaxation in the limit

### 5.1 Setting (L6 sec. 5)

K_L(n) = real functions U on Z^2 with U = 0 off G_n, U >= B on G_n, and at every p in G_n some integer k with
dxx U(p) <= 3 - k and dyy U(p) <= k (axis second differences, sink values 0). Facts:
* U_id is in K_L (it is integer with dxx + dyy = e <= 3, take k = dyy U_id; and U_id >= B by Prop. 1.1). [proved]
* K_L is closed under pointwise min (same k at a point where the min is attained). Its elements satisfy
  max(B, 2y(y - H - 1)) <= U <= 0: the zero function is in K_L with k = 0. For the lower bound, at a minimum of
  U - 2y(y - H - 1): dxx U >= 0 and dyy U >= 4, so k >= 4 and dxx U <= -1, a contradiction. So second differences are
  bounded on G_n, only finitely many k occur, and a decreasing sequence has a limit in K_L (pass to a subsequence with
  constant k at each of the finitely many sites). Hence a least element U_L exists. [proved]
* U_L <= U_id, so rows where U_L > B are rows where U_id > B: **c(W) >= c_L(W)** := last row with U_L > B. [proved]

Continuum set: Gamma_L = {A = (a, b, c) : a + ceil(b) <= 3}, c free. Gamma_L is closed and downward closed
(a' <= a, b' <= b), and G2 holds for it with the same proof.

### 5.2 Theorem T1_L (convergence, obstacle form)  [proved, modulo CIL as in 2.6]

u_{L,n}(zeta) := n^-2 U_L(round(n zeta)) -> u_L uniformly on cl Omega (rho = 3/2), where u_L is the unique continuous
function with u_L = 0 on dOmega, u_L >= b, which is a viscosity supersolution of "D^2 u in Gamma_L" in Omega and a
viscosity subsolution of "D^2 u not in int Gamma_L" in {u_L > b}.

Proof (changes from sec. 2 only).
* Barriers: max(b_n, 2 eta(eta - (H_n + 1)/n)) <= u_{L,n} <= 0, so u^* = u_* = 0 on dOmega (b < 0 but the max -> 0).
* Supersolution (local, no compactness lemma needed): if phi touches u_* from below at x0, then at the discrete minimum
  points x_k of U_L - n^2 phi(./n), dxx U_L(x_k) >= dxx[n^2 phi(./n)](x_k) = a_k and dyy U_L(x_k) >= b_k, where
  (a_k, b_k) -> (a, b) = the diagonal of D^2 phi(x0) (Taylor). With the k of U_L at x_k: a_k <= 3 - k and b_k <= k,
  so a_k + ceil(b_k) <= 3. In the limit a + ceil(b - eps) <= 3 for every eps > 0, i.e. D^2 phi(x0) - eps I is in
  Gamma_L for every eps; closedness gives D^2 phi(x0) in Gamma_L. Also u_* >= b.
* Subsolution in {u^* > b}: if phi touches u^* from above at x0 with u^*(x0) > b(x0) and A = D^2 phi(x0) is in
  int Gamma_L, pick eps, k with a + 2 eps <= 3 - k and b + 2 eps <= k. The competitor
  Phi(x) = U(x_k) - 1 + n^2[phi(x/n) - phi(x_k/n)] + eps|x - x_k|^2/2 is real-valued (no rounding needed), and its
  axis second differences are <= a + 2 eps and b + 2 eps near x_k for n large, with the same k. As in 2.5,
  Phi > U on the annulus. min(U, Phi) stays >= B where Phi < U, because there U >= B + c n^2 (u^*(x0) > b(x0)) while
  U - Phi <= O(eta' n^2) with eta' small. So min(U, Phi) is in K_L and is smaller at x_k, a contradiction.
* Comparison (obstacle version): as in 2.6. At the doubling maximum, ubar(z_a) > u_eps(z'_a) + s/2 >= b(z'_a) - eps Q + s/2,
  so for eps, a small, ubar(z_a) > b(z_a), and the subsolution condition applies there. The rest is unchanged.
  Uniqueness and convergence follow as in 2.6. []

### 5.3 Consequence

**liminf c(W)/W >= h_L := top(u_L - b)** (the liminf argument of 3.2 applied to U_L: any point with u_L - b > 0 forces
U_L > B, hence U_id > B, on that row for n large). Also c_L(W)/W -> h_L: the barrier lemma 3.1 works verbatim in K_L
(T has dxx = 0 <= 3 - 1 and dyy <= 1 = k).

Value: L6's K_L computation is exactly the discrete problem U_L (their monotone scheme at N = W + 1, lattice units),
with h_L (centre column, sub-grid) = 0.67010, 0.67081, 0.67087, 0.67085, 0.67079 for W = 50 .. 300, and certified
discrete depths 67/101, 100/151, 134/201, 201/301 rows. With T1_L these numbers are now known to converge to the
continuum h_L, so the numerically supported statement is **switch ratio >= 2 h_L ~ 1.3417, using no LPS input**.
Status: the inequality liminf c/W >= h_L is [proved]; the value h_L ~ 0.6708 is [num]. To make it a rigorous number,
one needs a subsolution certificate for the K_L obstacle problem: s <= 0 on dOmega, s usc, with D^2 not in int Gamma_L
where s > b, so s <= u_L and h_L >= top(s - b). Here int Gamma_L's complement is explicit ({a + ceil(b) >= 3} union
{b integer, a + b >= 2}), so a piecewise-quadratic max-type s (Lemma M' mirror) is a finite exact check with no LPS.
[open; a natural next task for L6's K_L code]

---------------------------------------------------------------------------------------------------------------------

## 6. Corners (Theorem I, P1 and P4 near the four corners)

### 6.1 What is exactly self-similar and what is not  [proved algebra + num]

Seam (L10 sec. 1, [proved there]): with X = S_xi + S_eta, Y = S_xi - S_eta, X(c - 1) = lam X(c), Y(c - 1) = mu Y(c)
exactly, lam = 0.5199592, mu = 1/K = 0.1768232, mu/lam = 0.340071. So S(c - 1) = L S(c) with L = lam on the
diagonal (1,1) and mu on the antidiagonal (1,-1): anisotropic.

Pieces: q_c(x) = x.A_c x/2 - (J I_c).x + K_c with A_c = [[1, c], [c, 1]], I_c = int_{-inf}^c S, K_c = int S_xi S_eta.
Try a renormalisation of the form q_{c-1}(x) = alpha q_c(Mx) + beta xi eta. In the basis (1,1), (1,-1), A_c = diag(1 + c, 1 - c)
and xi eta is diag(1, -1)/2-type. Matching the c-dependent part for all c forces alpha M^T diag(1,-1) M = diag(1,-1), so
M = m B with B a Lorentz boost (or reflection) in that basis; the constant part needs M^T M to be a multiple of I,
which excludes boosts, so M is isotropic: M = m I (up to the xi <-> eta reflection), alpha = m^-2. The constant part then forces beta = -1. So the only candidate is

    R f(x) := lam^2 f(x/lam) - xi eta      (m = 1/lam fixed by the X-mode linear parts: I_{c-1} = L I_c).

It is exact for the X (symmetric) mode and fails only through the Y mode, because I_{c-1} = L I_c is not lam I_c.
**Hessians transform exactly** (D^2 R f(x) = D^2 f(x/lam) - [[0,1],[1,0]]: c -> c - 1). The walls are preserved
(xi eta = 0 on both walls). The band packing is invariant under z2 -> z2 - 2 (c -> c - 1), so wall Ford families and
LPS fills (determined by tangency data, LPS Cor 1.4 uniqueness) transform covariantly up to the Y-mode shift.
Numerical check on L6's piece table (integer q pieces, c = -n): the affine residual q_{-n-1} - R q_{-n}, scaled to the
level, has linear part (-1, +1) x 0.0599, 0.0204, 0.00692, 0.00235, 8.0e-4, ..., 4.0e-6 (n = 0..9), ratio 0.3401 per
level = mu/lam, along the Y direction exactly. The constant part decays by 0.1156 = (mu/lam)^2. So the corner is
**asymptotically** exactly self-similar under R, with geometric error (mu/lam)^n. It is not exactly self-similar.

### 6.2 Proposition C (corner reduction)  [proved]

Corner at 0, quadrant Q0 = {xi, eta >= 0} cap {|x| < r0}, annulus A = {lam r0 <= |x| <= r0} cap Q0. Define the
rescaled level-n pictures u_n(y) := lam^{-2n} u*(lam^n y) + n y1 y2 for y in A. Assume:
(C1) u_n in C^{1,1}(A) with sup_n ess sup_A |D^2 u_n| =: M2 < inf;
(C2) sup_n sup_A (|u_n| + |Du_n|) =: M0 < inf.
Then for 0 < |x| = r <= r0 in Q0, with N(r) = ln(r0/r)/ln(1/lam) + 1:
    |u*(x)| <= C r^2 (1 + ln(1/r)),  |Du*(x)| <= C r (1 + ln(1/r)),  |D^2 u*(x)| <= M2 + N(r)  a.e.,
with C depending on M0, r0, lam. In particular u* -> 0 and Du* -> 0 at the corner, Du* is bounded near the corner
(P1a), and the Hessian grows like ln(1/r)/ln(1/lam) = 1.529 ln(1/r). That matches the measured "cross curvature
~1.5 ln(1/r)" (brief 3.6), a consistency check on the identification of R.

Proof. Every x in Q0 with 0 < |x| <= r0 is x = lam^n y with y in A, n = n(x) >= 0, and lam^{n+1} r0 <= r <= lam^n r0, so
n <= ln(r0/r)/ln(1/lam) <= N. From the definition, u*(lam^n y) = lam^{2n}(u_n(y) - n y1 y2), so
|u*(x)| <= lam^{2n}(M0 + n r0^2/2) and lam^{2n} <= r^2/(lam^2 r0^2). Differentiating, Du*(x) = lam^n (Du_n(y) - n (y2, y1)),
so |Du*(x)| <= lam^n (M0 + n r0) <= r (M0 + n r0)/(lam r0). And D^2 u*(x) = D^2 u_n(y) - n [[0,1],[1,0]], so
|D^2 u*(x)| <= M2 + n a.e. []

### 6.3 What must be supplied (for L10 / L6), and why it should hold

* (C1) comes almost for free from Hessian covariance: D^2 u_n(y) = D^2 u*(lam^n y) + n sigma (sigma = [[0,1],[1,0]]).
  At level n the pieces have c in [-n-1, -n] + O(1). Adding n sigma shifts them back to the level-0 labels, so the set of
  Hessian values on A is the same finite-parameter family at every n (P_c, Y_c with c in a bounded window, wall Ford
  families (1/k^2, 2, p/k), (2, 1/k^2, p/k) with p/k in a bounded window, LPS fill Hessians), all bounded.
  Needed: the Hessians are bounded on the level-0 annulus up to the walls, and C^{1,1} within A holds (Lemma R on A,
  i.e. P2, P5 there).
* (C2): u_n is affine-close to u_{n+1} on each piece, with error O((mu/lam)^n) by 6.1 (numerically for the integer
  q pieces; L10 should confirm for P/Y Ford pieces, wall families and fills, which are built from the same seam data
  by covariant rules). Then u_n is Cauchy in C^1(A), hence bounded. The pattern of domains also moves by
  O((mu/lam)^n) (seam positions), which is harmless for (C2) because u* is C^1 and the pieces agree to first order
  at the interfaces.
* Alternative without any convergence: (C2) holds if every piece meeting level n, after rescaling, has linear and
  constant coefficients bounded uniformly in n. This is a finite check per level that L6 can run to n = 20 or so.
  The bound in 6.1 shows decay.
* Walls near the corner: (C1) needs Hessians bounded up to the walls on A. The wall-layer families have bounded
  Hessians at fixed level (b = 2 or a = 2, the other entry 1/k^2 <= 1, cross p/k in a window), so nothing blows up at
  the walls away from the corner.

Conclusion: with (C1) and (C2), P1 holds at the corners by Lemma B1 (u* = 0 on the walls near the corner, Du* bounded)
or directly (|u*| <= C r^2 ln(1/r) -> 0). Also P4 is irrelevant at the corners (compacts avoid them) and Theorem I's
hypotheses near the corners reduce to the level-0 annulus. "Exact self-similarity" is not needed: the Y mode breaks it
by (mu/lam)^n, and only uniform boundedness of the level pictures is used.

### 5.4 K_L subsolution certificate: STOPPED (orchestrator, 18:20Z). The ~1.33 bound is not certified; the method is only sketched.

Goal: a max-type subsolution s for the K_L obstacle problem (Lemma M' mirror), s <= 0 on the walls, with
top(s - b) as large as possible. This would certify h_L >= top(s - b) and switch ratio >= 2 top(s - b), with no LPS.

Facts established [proved]:
* The complement of int Gamma_L contains the "staircase" {a >= 2, b >= 0} u {a >= 1, b >= 1} u {a >= 0, b >= 2}
  (c free), and equals it for b >= 0. Every C^2 piece with Hessian in the staircase is a classical subsolution, and
  finite maxes are too (Lemma M). All model pieces of u* except LPS gasket pieces are in the staircase (P_c, Y_c,
  q_c, wall Ford families, integer pieces, band). The gasket pieces, e.g. (4/3, 3/4, +-1/2), are not; necessarily
  so, since h > h_L.
* Domain-free pieces cannot work. Each piece is convex along vertical lines (b >= 0), so a piece that is <= 0 on the
  top and bottom walls and > b near the cap edge is impossible. Global quadratics give top ~ 0.19, and separable or
  1-D-in-eta pieces give top <= 1/2.

Structure of the discrete K_L solution [num, `kl/kl_discrete.py`, W = 60, 100, full 1 x 1.5 rectangle, Jacobi
fixed point to 1e-11]: C^{1,1}, four smoothly glued regions in the top-left quadrant, whose boundaries are near-straight
rays from the corner:
* side region: dxx = 2, dyy in (0, 1); u = xi^2 + gamma(eta) xi; dxy ~ -2.5 at the wall.
* P region: dyy = 1, dxx in (1, 2); u = eta^2/2 + p(xi) eta + r(xi).
* transition: dxx = 1, dyy in (1, 2); u = xi^2/2 + phi(eta) xi + psi(eta).
* Y region: dyy = 2, dxx in (0, 1); u = eta^2 + alpha(xi) eta.
All four Hessian types lie in the staircase, and the regions meet tangentially (C^1). A max-type subsolution must
therefore reproduce these tangency curves almost exactly: each piece's domain must end on a curve where it ties a
neighbouring piece whose domain continues. That is a free-boundary construction, comparable in size to the K_L
solve itself.

Attempts [num]: differential-evolution searches over polynomial families with horizontal domain boundaries
(11 parameters) and with ray domain boundaries (16 parameters, 3 regions, no transition region), checked on a
321 x 161 grid with margin 2e-3, both plateau at top = 0.455. This is not certified, and it is far below
h_L ~ 0.67. Diagnosis: no transition region, and too few degrees of freedom to place the tangency curves.

Plan if pursued:
(i) Take the four region forms with 1-D coefficient functions as splines.
(ii) Fit them to the discrete U_L at W = 300 (L6's certified run).
(iii) Lower everything by a small eps relative to b, and set domains as the fitted regions plus overlaps, with
    explicit tie and strictness checks.
(iv) Verify the staircase conditions, the wall signs and the (W) condition exactly: univariate polynomial
    inequalities on segments plus 2-D polynomial checks on boxes by interval arithmetic.
Expected outcome: a certified bound a few 1e-3 below 0.6708. Effort: substantial.
