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
