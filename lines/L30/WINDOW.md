# L30: a window theorem for c(W)

Branch `claude/line-L30-window`. Labels: **[proved]** argument given here; **[Lean]**; **[cert]** exact integer
computation with a checked certificate (burning test), for the W named; **[measured]**; **[conjecture]**.

Notation as in L16 NOTES: v = v_inf(W) on S = {1..W} x {1,2,...}, Lap v <= 1, v(x,0) = g(x) = x(W+1-x), v = 0 on
columns 0, W+1; L = W+1; c = last nonzero row; xc = floor(W/2) + 1; T(k) = k(k+1)/2;
k(V) = least k >= 0 with T(k) >= V.

## 0. Summary (milestone 1)

* **Reduction sharpened [proved, sec. 1].** c + 1 = min over rows y of m(y), where m(y) = y + k(v(xc, y)); m is
  nonincreasing in y. Consequences:
  - Upper side: **any** admissible w (an upper barrier) gives c <= y - 1 + k(w(xc, y)) at every row y. So
    w(xc, y1) <= Q(y1) + E gives **c <= hL + E/(hL - y1)** with no structural hypothesis. (N2) is not needed on this
    side.
  - Lower side: (N2) can be replaced by the weaker (N2'): v(xc, y1) <= T(c+1-y1). It allows any number of defect
    rows (n = 0), so K drops out. Under (N2') the readout is exact: c = y1 - 1 + k(v(xc, y1)). A lower barrier with
    v(xc, y1) >= Q(y1) - E then gives **c >= hL - 3/2 - 2E/(hL - y1)**. Together: |c - hL| <= 2 + 2E/(hL - y1),
    versus L16's 2K + 9 C0 + 2.
  - Half of (N2) is free: v(xc, y) >= T(c - y) + 1 on every row [proved].
* **(N2') [measured, all W = 20..1000 contiguous, plus 1600]:** holds at every row y >= y_top with y_top <= 0.187 L,
  i.e. from just below the Y0/P0 junction down. So at y* = 0.45 L the readout c = y* - 1 + k(v(xc, y*)) is exact
  on every certified W checked. **(N2') itself is not proved.** It is equivalent to a lower bound on c
  (sec. 2), so on the lower side the real input is a lower barrier, either at the axis point plus (N2'), or one
  that reaches the bottom row directly.
* **Barrier calculus [proved, sec. 1.4].** Upper barriers are minima of pieces with designated minimisers; their value
  errors do not propagate, so overshoot in small gaps (min-of-parents fills) costs nothing at the axis. Lower barriers
  are maxima of pieces, by a generalised Lemma C: the designated pieces' configuration must have no forbidden
  subconfiguration.
* **First barriers, tested exactly (sec. 3) [cert per W, measured scaling].** The optimal "crude residue" barriers
  v_+ (Lap <= 0 on the residue R_l) and v_- (Lap <= 2 on R_l), where R_l = cells with no periodic window of radius l.
  Every upper barrier whose Laplacian is <= 0 on R_l is >= v_+, so its support is >= c_+ (exact class certificate).
  Measured cost law, stable over W = 200..800 and l = 2, 4, 8: **c_+ - c = 0.27-0.33 |R_l| / L**. |R_2| grows like L^1.33
  here, so a filler that pays a unit deficit on R_2 gives an upper window growing like L^0.28 (17 -> 25 cells), not
  O(1). The relaxed side is different: c - c_- stays at 5-9 cells for l = 2 (W = 200..800), i.e. v - v_- = O(L) at
  the axis. Relaxing the constraint on the finest residue does not move c by more than O(1) here.
  The cost is in the Laplacian deficit, not in the residue as such: by sec. 1.4 a min-of-pieces barrier pays nothing
  for its gaps, if it glues.
* **Where the window lives [two-piece obstruction proved; localisation is an argument, not a theorem].** On the axis, Y0 and P0 meet tangentially
  (Y0 - P0 = ((y-b)^2 - (x-xc)^2)/2 + O(1) near the junction), so neither min(Y0, P0) (upper) nor max(Y0, P0) (lower; tangency) is a valid
  barrier near the junction. The junction S(0) is the accumulation point of the seam pieces. A barrier with
  finitely many pieces at a fixed relative scale therefore cannot pass through it, and the window theorem localises to the
  discrete seam near (xc, beta L). This is the same integer L16 and L31 isolate (the crossing rows).
* **Discrete corner renormalisation [measured, sec. 4.1].** At (W+1)/(W'+1) ~ lambda, v_W' = v_W + x(W'-W) - xy
  exactly on a corner square of 9-22 cells. Controls at ratios 1/2 and 2/3 are off by about 100. The exact core does not
  grow with W (10, 10, 18, 10 along a lambda-chain to 1378). Beyond it the mismatch is the continuum's, about L^2 rho^3
  on a box of relative side rho. So it yields corner pieces with O(L) margin only on relative scale L^(-1/3).
* **Side result [proved reduction + cert]:** for odd W, c(W+1) <= c(W) + 1 follows from two local inequalities on v_W
  via an explicit fold barrier; both hold for all odd W <= 399 (sec. 5).
* **Lemma 1b [proved]:** v is nonincreasing in y (moving plane through rows, using v <= g(x)).
* **Sharpest target (sec. 1.3):** O(1) window iff O(L)-accurate barriers at one axis point; O(L log L) accuracy gives
  O(log L). Neither is proved.
* **Rung at S(0) [proved + cert, sec. 8]:** the Y0-P0 zero saddle is automatic given the centre-column pattern, so it
  pins nothing. Y0's top slope s0 (the Y0-Y1 chain) pins (b, c, pd) uniquely at 600/1000/3001 once yd is known.
* **Certified wall (sec. 10):** no min of globally defined quadratic + bounded-periodic pieces (Lap <= 3, >= 0 on the
  sink) is within O(L) of U* at the axis. The error is >= 0.0086 L^2 (Y0 point) and >= 0.0048 L^2 (P0 point) at
  W = 600, 3001, 4800, each by an exact LP dual certificate. So domains, and gluing, are unavoidable. L29's u_R is
  0.017-0.045 L^2 below U* [measured].
* **Not done:** no explicit barrier with confined errors; no proof of (N1) or (N2'). No O(1) or O(log L) theorem yet.

## 1. Proved lemmas

### 1.1 Monotone structure
**Lemma 1 (rows increase toward the centre) [proved].** For 1 <= x <= W/2 and every y >= 1: v(x, y) <= v(x+1, y).
More generally v(x, y) <= v(2a+1-x, y) for x <= a, 2a + 1 <= L.
* Fold: v~(x, y) = v(2a+1-x, y) for x <= a, v~ = v for x >= a+1. Put w = min(v, v~).
* Row 0: v~(x, 0) = g(x') with x' = 2a+1-x, and g(x') - g(x) = (x'-x)(L - 2a - 1) >= 0, so w(x,0) = g(x). Column 0:
  w = min(0, v(2a+1, y)) = 0. And w >= 0.
* Lap w(p) <= Lap f(p) for f in {v, v~} attaining the min at p. If f = v: <= 1. If f = v~ at x < a: Lap v~(p) =
  Lap v(x', y) <= 1. At x = a: Lap v~(a, y) = Lap v(a+1, y) + v(a+1, y) - v(a, y), which is < Lap v(a+1, y) <= 1
  when v~ is the strict minimiser.
* So w is admissible, v <= w, i.e. v <= v~. Take a = x.
Hence the row maximum is on the centre column(s), and dxx v(xc, y) <= 0.

**Lemma 1b (v is nonincreasing in y) [proved; moving plane as in Aleksanyan-Shahgholian Thms 4.5/4.6, suggested by
the orchestrator].** v(x, y+1) <= v(x, y) for all x and all y >= 0 (row 0 = g).
* First, v <= G with G(x, y) = g(x): G is admissible (Lap G = -2, G >= 0, data equal), so v <= G. This gives the case y = 0.
* For a >= 1, reflect rows a+1..2a onto a..1: v~(x, y) = v(x, 2a+1-y) for a+1 <= y <= 2a, and v~ = v elsewhere. Put
  w = min(v, v~).
  - Rows a+1 < y <= 2a: the strict minimiser v~ has Lap v~ = Lap v(mirror) <= 1. For y = 2a the mirror of row 2a+1 is
    row 0, and v~ uses g there; g >= v(., 2a+1) because v <= G, so the actual neighbour value is not larger.
  - Row a+1: Lap v~(x, a+1) = Lap v(x, a) + v(x, a) - v(x, a+1), which is < 1 when v~ is the strict minimiser.
  - Sides: the mirror of 0 is 0. Rows <= a and >= 2a+1: w = v.
* So w is admissible, v <= w, and at y = a+1: v(x, a+1) <= v(x, a).
* [cert] Checked on 413 certified dumps (W = 3..400 and 600..3200): 0 violations.
* Diagonal reflections (x +- y = const) do not preserve the data on row 0 or the side columns, so they do not apply
  directly. Not pursued.

**Lemma 2 (restriction) [proved].** For any finite Omega in S, v restricted to Omega is the least integer function on Omega
with Lap <= 1 and v >= 0 there and boundary values v on the outer boundary. (If w is smaller somewhere, min(v, w extended by v)
is admissible on S.)

**Lemma 3 (monotone and non-expansive) [proved].** Consider the least integer v >= phi with Lap v <= kappa - 2 on a
region, boundary values b. It is nondecreasing in (b, phi), nonincreasing in kappa, and v(b + d, phi + d) = v(b, phi) + d.
So a sup-norm error d in boundary data or obstacle costs at most d. (Adding a constant keeps Lap.)

### 1.2 Downward propagation and the one-point readout
**Lemma 4 [proved].** Let F_m(y) = T(m - y) for y <= m and 0 for y >= m (Lap F_m <= 1 everywhere, F_m >= 0). If
v(xc, y1) <= F_m(y1) for some y1 >= 1, then v(x, y) <= F_m(y) for all x and all y >= y1; in particular c <= m - 1.
* By Lemma 1, v(., y1) <= v(xc, y1) <= F_m(y1) on the whole row.
* w = min(v, F~), F~ = F_m on rows >= y1 and +infinity above. On row y1, v is the minimiser. Where F_m is the strict
  minimiser (row >= y1 + 1), all neighbours lie in rows >= y1, so Lap w <= Lap F_m <= 1. Sides: min(0, F) = 0;
  row 0 untouched. So w is admissible and v <= w.

**Corollary 5 [proved].** Put m(y) = y + k(v(xc, y)) for 1 <= y <= c. Then:
1. c <= m(y) - 1 for every y (Lemma 4 with m = m(y)).
2. m is nonincreasing (Lemma 4 bounds v(xc, y') for y' > y), and m(c) = c + 1 (v(xc, c) = 1: row c is in {0,1}
   because Lap v(x, c+1) = v(x, c) <= 1, and it is nonzero at the centre by Lemma 1). So **c + 1 = min_y m(y)**.
3. Half of (N2) for free: k(v(xc, y)) >= c + 1 - y, i.e. **v(xc, y) >= T(c - y) + 1** for 1 <= y <= c.
4. (N2') at y1, i.e. v(xc, y1) <= T(c + 1 - y1), is equivalent to m(y1) = c + 1, i.e. to the **exact readout
   c = y1 - 1 + k(v(xc, y1))**. It then holds at every row below y1 (item 2). (N2) implies (N2'): if n_j <= 1 for
   j > y1 then v(xc, y1) = sum_{j > y1} (j - y1) n_j <= T(c + 1 - y1). Zero rows (defects) are allowed in any number.

### 1.3 Window from one axis point
Let Q(y) = (hL - y)^2/2 and a = hL - y1 > 0 (e.g. y1 = floor(0.45 L), a ~ 0.23 L).

**Theorem 6 [proved].**
* (Upper) If w is admissible (Lap w <= 1 on S, w >= 0, w >= g on row 0, w >= 0 on the side columns) and
  w(xc, y1) <= Q(y1) + E with 0 <= E, then c <= hL + E/a.
  Proof: v <= w, so c <= y1 - 1 + k(Q + E). k(V) <= sqrt(2V) + 1 (T(k) >= k^2/2), and sqrt(a^2 + 2E) <= a + E/a.
* (Lower) If v(xc, y1) >= Q(y1) - E with 0 <= E <= a^2/2, and (N2') holds at y1, then c >= hL - 3/2 - 2E/a.
  Proof: T(c+1-y1) >= v(xc, y1) >= Q - E; T(k) <= (k + 1/2)^2/2, so c + 3/2 - y1 >= sqrt(a^2 - 2E) >= a - 2E/a.
* So **(N1) at one point with E = C0 L plus (N2') gives |c - hL| <= 2 + 2 C0 L/a ~ 2 + 8.7 C0** (y1 = 0.45 L).
  The upper half needs only an upper barrier.

**Sharpest target [proved reduction].** By Theorem 6, |c - hL| <= C follows from integer barriers w_- <= v <= w_+
with |w_+/- (xc, y1) - Q(y1)| <= C' L at ONE axis point. Requirements:
* w_+ admissible;
* w_- a lower barrier in the sense of Lemma C / 1.4;
* y1 in the region where (N2') holds (measured: y1 >= 0.187 L; y1 = 0.45 L is safe).
That is relative accuracy O(1/L), the same as L16's (N1); the measured residual of v itself is in [0.043, 0.288] L.
**Weaker accuracy still gives a theorem:** with E = C' L log L at one point, Theorem 6 gives
|c - hL| <= 2 + 2 C' L log L / (hL - y1) = O(log L), for L large enough that E <= (hL - y1)^2/2. Generally an error E(L)
at one point gives a window O(1 + E/L). So **O(log L) on c is equivalent to O(L log L) barrier accuracy at one axis
point** (plus (N2') for the lower side). Nothing of the kind is proved yet.

### 1.4 Barrier calculus
**Upper barriers (min of pieces) [proved].** Let f_i be integer functions on domains D_i and w = min_i f_i. Suppose
every p in S has a designated minimiser i(p) with all four neighbours of p in D_{i(p)} and Lap f_{i(p)}(p) <= 1, and
w >= 0 on S, w >= g on row 0, w >= 0 on columns 0, W+1. Then w is admissible, so v <= w.
* Values never propagate: w(xc, y1) is the value of the piece(s) there. Overshoot elsewhere (e.g. min of the three
  parents in a small gap, which exceeds the continuum by about 0.09 d^2 on a d-cell gap, L14) costs nothing at the axis.
  The only constraint is gluing: at the rim of D_i, f_i must not be the only minimiser.
* An LPS odometer of a periodic stable pattern has Lap <= 1 on all of Z^2. So inside the region where such pieces
  are used, admissibility is automatic and only rims, row 0, the walls and w >= 0 need checking.

**Lower barriers (max of pieces; generalised Lemma C) [proved].** Let Y be finite, o = max_i o_i on Y and its outer
boundary dY. Each p in Y has a designated maximiser i(p) whose neighbours q all satisfy o_{i(p)}(q) <= o(q). Put
s^(p) = 2 + Lap o_{i(p)}(p). If s^ has no forbidden subconfiguration in Y (no nonempty A with s^(p) < deg_A(p) on A),
s_v <= 3 on Y and o <= v on dY, then o <= v on Y.
* Proof: as Lemma C (L16 4.4). A = argmax (o - v) = M > max_dY. For p in A, i = i(p): o_i(q) - v(q) <= o(q) - v(q)
  <= M - [q not in A], so s^(p) <= s_v(p) - 4 + deg_A(p) <= deg_A(p) - 1. So A is forbidden for s^.
* Lemma C is the one-piece case. Note: s^ <= s_o, so this asks more than recurrence of o itself.
* Trivial pieces: anything with Lap >= 1 (s^ >= 3 has no forbidden subconfiguration). Integer pieces P0, Y0 have
  s = 3. LPS patterns are the nontrivial recurrent pieces.

**Baseline explicit barriers [proved].** With trivial pieces only, Theorem 6 gives a linear-loss window. Upper:
F_m with T(m) >= g(xc) gives c < L/sqrt2 + 1 [Lean, cap_lt_sqrt2]. Lower: o = g(x) - s y + 3T(y), s the least integer
with min_y o(xc, y) <= 0 (s = sqrt(6 g(xc)) + O(1) = sqrt(3/2) L + O(1)). Lap o = 1, so o is recurrent; o <= g on row 0,
o <= 0 on the walls for y <= 2s/3 - 1, and o <= o(xc, .) <= 0 on the first row Y+1 where o(xc, .) <= 0. Lemma C on
rows 1..Y gives v >= o there, so c >= Y = s/3 - O(sqrt L) = 0.408 L - O(sqrt L).
The truth is 0.681 L. Closing the gap to O(1) needs the seam structure (sec. 4).

## 2. (N2) and (N2'): status

* [measured, `n2_check.py`] For every certified W = 20..1000 (contiguous scan, hs.c) and W = 800, 1600 (dumps):
  - (N2') holds at y* = floor(0.45 L);
  - m(y) is nonincreasing with minimum c + 1 (a consistency check of Cor. 5);
  - the exact readout c = y* - 1 + k(v(xc, y*)) holds;
  - y_top / L <= 0.187, where y_top is the highest row from which (N2') holds. This sits just below the Y0/P0 junction
    (beta = 0.189), so (N2') holds on the whole P0 part of the axis.
* [proved] (N2') at y1 is equivalent to c >= m(y1) - 1, a lower bound on c (Cor. 5.4). So (N2') cannot be proved
  without some lower-barrier input. Possible routes:
  (i) a lower barrier o with o(xc, c') >= 1, which gives c >= c' directly and makes (N2') unnecessary;
  (ii) a lower barrier at y1 together with any O(L) bound on sum_{j > y1} (j - y1)(n_j - 1), which is what the lower half of
       Theorem 6 uses (an O(L) slack D there costs D/a in c).
* (N2) as stated by L16 (n_j in {0,1}, at most K zeros) is stronger than needed: zeros are harmless.
* Measured fact behind (N2'), not proved: on the axis below the junction, dxx v(xc, y) = 0. Rows are flat at the centre
  (then n_j = s - 2 <= 1).

## 3. First barriers: the crude-residue optimum, tested exactly

Setup (`scale_map.py`, `hsk.c`, `residue_cost.py`):
* scale(p) = radius of the largest square window around p on which s = 2 + Lap v is periodic under two independent
  primitive vectors with |t|_inf <= 12. R_l = {scale < l}: seams, defect-line neighbourhoods, the residue and patterns
  with long periods.
* v_+ = least v >= 0 with Lap v <= 1 - 1_{R_l}; v_- = least with Lap v <= 1 + 1_{R_l}. Both are computed exactly
  and certified by the burning test with per-cell caps (peeling lemma with cap kappa = 3 + delta: removable iff
  deg_A >= s + 4 - kappa). Lemma 3 gives v_- <= v <= v_+.
* **Exclusion certificate for deficit fillers [proved statement + exact computation per W].** Class K_def(W, l): all
  admissible w (upper barriers) with Lap w <= 0 on R_l(W). Every w in K_def satisfies w >= v_+ (v_+ is the least
  element of K_def), so the c-bound obtainable from any w in K_def is at least c_+(W, l). The c_+(W, l) in the table
  are burning-certified.
  - So no barrier in K_def(W, 2) proves c <= hL + 16 at W = 200..800; at W = 800 none proves anything below c(800) + 25 = 570.
  - Data dependency: R_l is read off the certified v_inf(W), with scale_map.py's detector (periods <= 12).
  - The growth law c_+ - c ~ L^0.28 is measured, not proved. So the exclusion of K_def for the O(1) target is certified
    per W, and only conjectural as a statement for all W.
* (Same statement, older wording) **every admissible w with Lap w <= 0 on R_l satisfies w >= v_+**, so its support has height
  >= c_+. For the lower side, v_- is the least function when the constraint is relaxed on R_l. It bounds what a lower
  barrier can achieve if it is allowed one unit of slack there.
  (These sets are read off v itself, so they are diagnostics, not barriers usable in a proof.)

Results [cert per row: c, c_+, c_- exact and burning-certified; ratios measured]. The W = 800, l = 4 row came in after
the milestone-1 commit:

| W | c | l | \|R_l\| | \|R_l\|/L^2 | c_+ - c | c - c_- | v(xc,y*) | v_+ - v | v - v_- | (c_+-c)L/\|R\| | (c-c_-)L/\|R\| |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 200 | 136 | 2 | 11809 | 0.2923 | 17 | 7 | 1128 | 809 | 308 | 0.289 | 0.119 |
| 200 | 136 | 4 | 22440 | 0.5554 | 33 | 18 | 1128 | 1756 | 719 | 0.296 | 0.161 |
| 200 | 136 | 8 | 24824 | 0.6144 | 41 | 24 | 1128 | 2170 | 852 | 0.332 | 0.194 |
| 300 | 204 | 2 | 19953 | 0.2202 | 18 | 5 | 2485 | 1243 | 396 | 0.272 | 0.075 |
| 300 | 204 | 4 | 46217 | 0.5101 | 43 | 25 | 2485 | 3463 | 1450 | 0.280 | 0.163 |
| 300 | 204 | 8 | 53524 | 0.5908 | 54 | 31 | 2485 | 4432 | 1715 | 0.304 | 0.174 |
| 400 | 273 | 2 | 30193 | 0.1878 | 21 | 9 | 4395 | 1726 | 530 | 0.279 | 0.120 |
| 400 | 273 | 4 | 76989 | 0.4788 | 55 | 28 | 4395 | 5587 | 2189 | 0.286 | 0.146 |
| 400 | 273 | 8 | 94807 | 0.5896 | 75 | 39 | 4395 | 7737 | 2902 | 0.317 | 0.165 |
| 600 | 409 | 2 | 50702 | 0.1404 | 24 | 8 | 9857 | 3185 | 1040 | 0.284 | 0.095 |
| 600 | 409 | 4 | 155450 | 0.4304 | 68 | 42 | 9857 | 10887 | 4915 | 0.263 | 0.162 |
| 600 | 409 | 8 | 197347 | 0.5464 | 91 | 64 | 9857 | 15119 | 6800 | 0.277 | 0.195 |
| 800 | 545 | 2 | 74605 | 0.1163 | 25 | 6 | 17391 | 4208 | 1101 | 0.268 | 0.064 |
| 800 | 545 | 4 | 250649 | 0.3907 | 79 | 46 | 17391 | 16496 | 7547 | 0.252 | 0.147 |

(y* = floor(0.45 L). W = 800 at l = 8 and W = 1600 were still running; v_- is computed by
descents from v, which is slow for large R.)
Power-law slopes over L = 201..801 at l = 2 [measured]: |R_2| ~ L^1.33, c_+ - c ~ L^0.28 (17 -> 25), c - c_- flat
(7, 5, 9, 8, 6), v - v_- ~ L^0.94 (308 -> 1101).

Reading:
* The ratio (c_+ - c) L / |R| is 0.26-0.30 at every W and every l. It does not depend on which cells R contains,
  only on how many. So a unit Laplacian deficit anywhere in the cap moves c by about 0.28/L. This is the Green's-function
  heuristic of L16 4.3, now measured exactly.
* |R_2| grows like L^1.33 over this range (the detector sees periods <= 12 only). Hence any barrier that pays an
  O(1) Laplacian deficit on the fine residue costs Delta c ~ L^0.28. That beats Pegden-Smart's best possible 15/16
  but is not O(1). For O(1), the deficit set must have O(L) cells: only creases and defect lines.
* The relaxed side (Lap <= 2 on R_2) costs O(L) in value at the axis and O(1) in c over W = 200..800. The response
  is asymmetric: removing Laplacian on R costs 0.28/L per cell, adding it costs far less once R is the fine residue
  (0.064 at W = 800 and falling). For lower barriers this suggests the finest residue can be treated generously. Not
  proved, and the range is short.
* This kills "crude filler with a deficit" for the O(1) window. It does not kill crude fillers that are *above* v
  without a deficit (min of parents, sec. 1.4). Those pay nothing at the axis if they glue.

## 4. Where the window theorem lives

* On the axis, v = Y0 above b and P0 below, n jumps 2 -> 1, and the two pieces are tangent: on the axis
  Y0 - P0 = (y - b)^2/2 + O(y - b) >= -O(1). Off the axis Y0 - P0 = ((y-b)^2 - (x-xc)^2)/2 + linear, which is negative in
  the left and right wedges. That is where the seam pieces sit (L16 sec. 3, brief sec. 3.4).
* min(Y0, P0) equals P0 on the axis above b, and P0 there is below v. max(Y0, P0) fails as a lower barrier because of the
  tangency: on the axis below b, v = P0 and Y0 - P0 = (y - b)^2/2 + O(y - b) > 0 once |y - b| exceeds an O(1) constant,
  so max(Y0, P0) > v there. (Its convex crease with Lap > 1 is harmless for a lower barrier; fix from R14 sec. 13.)
  So neither the min nor the max of the two pieces is a barrier near (xc, b). Any upper barrier must contain seam pieces arbitrarily close to S(0) =
  (xc, beta L), and those pieces accumulate there.
* So a relative-scale cutoff (finitely many piece types, gaps of relative size < eps filled by min of parents) is
  plausible away from S(0) and the corners. Near S(0) the barrier must be resolved down to lattice scale. The window
  theorem is equivalent to controlling the discrete seam in an O(1)-relative neighbourhood of S(0), down to O(1) cells.
  This is L16's "two defect-line crossing rows" and L31's recursion target: a renormalisation of the seam at S(0)
  would make the barrier finite-type at each scale, with O(1) loss per scale, hence O(log L) at worst.
* Corners: see 4.1. The corner fractal is (asymptotically) self-similar. Discrete analogue of the renormalisation
  (FINDINGS 17:51Z): f = v_W - xy + (W' - W) x has Lap f = Lap v_W, row-0 data exactly g_{W'}, and 0 on the left
  wall. So it is an admissible piece for width W' > W near the left corner [proved]. It fails only on column W+1
  (Lap f = v_W(W, y) there), so it needs a domain. In U = v - g terms the relation reads U_W' = U_W - xy, the sign
  of L9's R f = lam^2 f(x/lam) - xi eta. The match is close only at ratio lambda (4.1).

### 4.1 Discrete corner renormalisation [measured, `corner_check.py`]
With f = v_W + x(W' - W) - xy (Lap f = Lap v_W on columns 1..W, row-0 data exactly g_W', 0 on the left wall
[proved]) and D = f - v_W':
* At (W+1)/(W'+1) close to lambda = 0.519959 (the exact corner ratio), D vanishes identically on a top-left corner square
  of side s0 and is O(1)-O(10) on 40 x 40:
  W = 100, W' = 194: s0 = 13, D in [-29, 31] on 40 x 40; W = 150, W' = 288..290: s0 = 3 at each, D in [-39, 11] to
  [-24, 29]; W = 200, W' = 386: s0 = 9, D in [-7, 15]; W = 400, W' = 770: s0 = 22, D in [-2, 9] on 40 x 40 and
  [-69, 38] on 80 x 80. **s0 is not monotone in W (13, 3, 9, 22)** and is sometimes tiny (3 at W = 150).
* Controls, same W: ratio 1/2 gives D in [0, 75..87] on 40 x 40, ratio 2/3 gives [-661..-618, 0]. So the agreement
  is specific to lambda: **the corner of v_W' is the corner of v_W plus the Lap-0 integer function x(W'-W) - xy, up to a
  small error, when W'+1 ~ (W+1)/lambda.** This is the discrete form of L9's R f = lam^2 f(x/lam) - xi eta.
* Caveat on gluing [proved]: if an admissible w equals v on a region N, then at every rim cell p of N the outer
  neighbours q satisfy sum_q (w - v)(q) <= 1 - Lap v(p) = 3 - s(p). So a piece that is exact on N can only be glued to
  pieces that are within the local slack of v just outside N. Fillers must be extensions of the exact neighbouring
  pieces (min of parents), not unrelated crude functions.
* Along the chain W = 100 -> 193 -> 372 -> 716 -> 1378 (`corner_check.py --chain 100 4`), the exact core does **not**
  grow: s0 = 10, 10, 18, 10. On boxes of side rho L', max |D| is 39, 101, 430, 1475 at rho = 0.2, i.e. about
  8e-4 L'^2, and about 1e-4 L'^2 at rho = 0.1. So D ~ L^2 F(rho) with F roughly rho^3: the discrete relation is the
  continuum's asymptotic (not exact) self-similarity (L9: the Y mode is off by mu/lam = 0.34 per level), plus an exact
  lattice core of O(1) cells. The large +/- regions of D are the top-wall (Y) and left-wall (P) sides of the corner.
* Use for barriers: f + max(-D) is an upper-barrier piece near the corner of width W' built from width W (an induction on W).
  Its rim must glue to the seam and wall pieces. With D ~ L^2 rho^3, a margin K = O(L) allows only rho ~ L^(-1/3).
  So an induction on W through corner pieces needs the O(log L) levels between relative scales L^(-1/3) and 1 built
  from fresh pieces. That route aims at O(log L), not O(1).
* Relevant to L31 (a recursion W -> lambda W).

## 5. Side result: increments of c through the fold barrier

[measured, L16 scan] c(W+1) - c(W) is in {0, 1} for every W = 3..1000.

**Proposition 7 [proved].** Let W be odd, xc = (W+1)/2, delta(j) = v_W(xc, j) - v_W(xc-1, j) >= 0. Suppose
* (C) Lap v_W(xc, j) + delta(j) <= 1 for all j >= 1 (the centre crease is no deeper than the slack there), and
* (R1) v_W(x, 1) <= x(W - x) + 3 for 1 <= x <= xc - 1, and v_W(xc, 1) <= xc(xc - 1) + 2.
Then w(x, y) = max(v_W(x, y-1), v_W(x-1, y-1)) (v_W moved down one row, centre column duplicated) is admissible for
W + 1, so v_{W+1} <= w and **c(W+1) <= c(W) + 1**.

Proof. By Lemma 1, w = v_W(x, y-1) for x <= xc and v_W(x-1, y-1) for x >= xc+1.
* Away from the two middle columns and below row 1, Lap w is a Laplacian of v_W.
* At x = xc (and xc+1 by symmetry), Lap w = Lap v_W(xc, y-1) + delta(y-1).
* On row 1 (row 0 := g_{W+1}): Lap w(x, 1) = [g_{W+1} - g_W](x) + (v_W(x,1) - g_W(x)) - 2 = x + s0(x) - 2 for x < xc, and
  xc + s0(xc) - 1 at xc.
* Sides and the bottom are as for v_W.

[cert] (C) and (R1) hold, i.e. the fold barrier is admissible, for every odd W in 3..399 (`fold_check.py`). For even W
it fails at every W tested, always and only on the centre column x = W/2 + 1, with Lap = 2: going from even W to odd W+1
creates the centre crease of Y0. Neither (C) nor (R1) is proved for general W; the even step is open. This bounds
increments only; it gives no window.

## 6. Min-of-pieces barriers from exact piece data [cert at W = 600 and 3001]

`piece_barrier.py pieces.json owner.npz v<W>.bin r-list`. Inputs:
* L29's records: w600_pieces.json (system output, 45 records, at 1b959e9) and w3001_patches.json (315 true patches
  segmented from L1's verified 3001 identity, at 4d3d645);
* v<W>.bin from hs.c.

Method:
* Barrier w_r = min(0, min_i F_i on D_i(r)). F_i is record i's exact formula (integer quadratic + periodic part, in
  exact integer arithmetic, checked to reproduce U* on every owned cell). D_i(r) is the owned set dilated by r.
* Admissibility test: Lap w <= 3 on every quarter cell, with mirror neighbours across the quarter edges. A pass
  would make w an upper barrier (w >= U*), and the readout would bound c.

| W | owned | r | cells with Lap w > 3 | / quarter | / L | next to an unowned cell | cells with w < U* | w - v at (xc, 0.45L) | readout bound (true c) |
|---|---|---|---|---|---|---|---|---|---|
| 600 | 42.1% | 0 | 4054 | 0.0300 | 6.7 | all | 0 | fallback | 694 (409) |
| 600 | | 5 | 3883 | 0.0288 | 6.5 | all | 600 | 0 | 409 (409) |
| 600 | | 10 | 3664 | 0.0271 | 6.1 | 3410 | 2133 | 0 | 409 (409) |
| 3001 | 75.6% | 0 | 64299 | 0.0190 | 21.4 | all | 0 | 0 | 2045 (2045) |
| 3001 | | 2 | 51147 | 0.0151 | 17.0 | 50608 | 10360 | 0 | 2045 (2045) |
| 3001 | | 5 | 50518 | 0.0150 | 16.8 | 44007 | 42292 | 0 | 2045 (2045) |
| 3001 | | 10 | 48276 | 0.0143 | 16.1 | 34554 | 134082 | 0 | 2045 (2045) |
| 4800 | 78.4% | 0 | 143770 | 0.0166 | 29.9 | all | 0 | 0 | 3271 (3271) |
| 4800 | | 2 | 104354 | 0.0121 | 21.7 | 103246 | 18555 | 0 | 3271 (3271) |
| 4800 | | 5 | 99768 | 0.0115 | 20.8 | 88163 | 74430 | 0 | 3271 (3271) |

Findings:
* **No valid barrier at either width** [cert]. At r = 0 every violation touches an unowned cell (residue, crease, or
  pieces the segmentation missed: seed < 40 cells or period > 12). Dilating does not help: extended pieces go below
  U* on growing sets (up to 134k cells at 3001, r = 10).
* Scaling of the violation count N(r=0) [measured, three widths; W = 4800 from L29 de4b58b, v4800 by hs scale, certified]:
  - local slopes 1.72 (600 -> 3001) and 1.71 (3001 -> 4800), so N ~ L^1.71 with spread 0.01;
  - the 600 records are L29 system output, not segmentation, so the clean pair is 3001 -> 4800;
  - fraction of the quarter 3.0%, 1.9%, 1.66%; per L: 6.7, 21.4, 29.9.
  - The violations track the unowned set U-: |U-| = 78k, 823k, 1.86M (slope 1.74 for 3001 -> 4800). N/|U-| is 0.052,
    0.078, 0.077, so it is stable at the two true-patch widths.
  - So the rim scales with the residue area at a fixed absolute resolution (seed 40, period <= 12). That residue has an
    apparent dimension of about 1.71-1.74, i.e. uncovered area ~ L^(2 - gamma) with gamma ~ 0.27. This matches L18's
    gamma = 0.28, and it is consistent with a converged exponent, not a drifting one (two clean widths only).
  - With dilation, the slopes are lower (r = 2: 1.52, r = 5: 1.45, 3001 -> 4800), but those barriers are invalid
    anyway (w < U* on 18k-74k cells).
  - Either way, the rim is not a confined O(L)-cell error set: N/L grows like L^0.7.
* The axis readout is exact wherever the axis point is covered. At 3001 the point (1501, 1350) is owned by P0
  (record 0), and w gives c <= 2045 = true c. **The value at the axis is never the problem; gluing is.**
* Consequence for the relative-cutoff idea: min of exact pieces plus extensions does not glue across the residue at
  W = 600 or 3001. A filler is needed whose values on the residue are explicit and admissible. "Extend the parents"
  dips below U*. The fallback U = 0 is far too high, so the pieces at its rim violate Lap <= 3. Whether the violation
  count becomes o(L^2) relative to a growing set of resolved pieces is open; a third width (L29 can emit 4800 or 7801)
  would give a slope.

## 7. Next steps
0. Route (b), the s0 ladder sum: pre-registered test DONE (PREREG_ladder.md). The sum telescopes exactly
   (2019/2019; s0 = b_0 + 1 always), so it neither accumulates nor contracts. The s0 bound is equivalent to
   bounding one level's wall row b_K to O(1), which is the same free-integer problem at every level (L31 2.4c).
   Measured: the b_k residual spreads are below 2 at every level k = 1..5. Route stopped.
1. Corner pieces (4.1): pre-registered test DONE (PREREG_corner.md). The mismatch is not a fixed quadratic plus O(1):
   the fit residual on the 0.1 L box grows from 2.2 to 68 along the chain. Route stopped.
   Disclosure: the quadratic fit (P1) was not run before the pre-registration; P2's max|D| had already been
   reported in sec. 4.1, so P2 was not a real prediction.
2. Min-of-pieces upper barrier at a certified W with true piece data (L29's piece generator, or a half-strip
   segmentation): resolve pieces above a relative size, fill smaller gaps by min of parents, find where gluing fails.
3. The seam at S(0): extract the discrete seam pieces near (xc, beta L) across W (with L31) and test whether a
   finite-type local barrier exists at each scale.

## 8. The Y0-P0 rung at S(0): what it forces on (b, yd)

Task from the orchestrator (with L31 45a9a98): which constraints does the rung put on Y0's block end b and Y-defect
row yd, using only the Y0/P0 formulas near S(0) and the zero-saddle criterion (L24 LAP Thm 13.2)?

**Rung lemma [proved].** Near the axis, write the Y0 cell below the Y defect as Y(x, y) = q(x) + f(y) and the P0 cell
above the P defect as P(y) (x-independent), where:
* even W: q(x) = -(x - xc)(x - xc + 1)/2 (columns xc-1, xc equal);
* odd W (centre crease): q(x) = -(x - xc)(x - xc - 1)/2 on the left (mirror on the right).
* In both cases q is integer-valued with dxx q = -1, q(xc) = 0, and q's continuous maximum is 1/8.
* f has dyy f = 2 and P has dyy P = 1, so h = f - P is integer-valued with leading coefficient 1/2:
  h(y) = (y - y*)^2/2 + h0.
* The saddle value of Y - P is 1/8 + h0. So **zero saddle <=> h0 = -1/8 <=> h vanishes at two consecutive integers m, m+1**
  (its roots are y* +- 1/2). That is: the two cells agree on two consecutive axis rows.
* Given the centre-column pattern (n = 2 on rows <= b, 1 below, single defects yd < b and pd > b+2), this holds
  **automatically** at m = b:
  - f(b+1) = 2v(b) - v(b-1) + 2 = v(b+1), because n_b = 2;
  - P(b) = 2v(b+1) - v(b+2) + 1 = v(b), because n_{b+1} = 1.
  So the rung point is at row b + 1/2, as in L31's (497.5, 189.5) at W = 1000, b = 189. (When yd or pd is adjacent to
  the junction, the same argument applies with the neighbouring cell.)
* **Consequence: the rung carries no information beyond the centre-column pattern.** The rung zero saddle,
  L16's two identities (g(xc) = sum j n_j, s0 = -1 - sum n_j) and the pattern are one system.

**What survives [cert, `rung_check.py`; table data from cW.tsv at 600 and 1000, hs.c dump at 3001].** Window b' = b +- 12.

| W | true (b, yd, c, pd, s0) | S1: rung + g-identity, s0 free: survivors (b', yd') | S2: true (s0, yd) given: (b', c', pd') | S3: true s0, yd free: survivors / their c' |
|---|---|---|---|---|
| 600 | (112, 0, 409, 283, -521) | 2072 (c' in 405..412) | 1, the true one | 114 / {409} |
| 1000 | (189, 145, 681, 213, -869) | 3455 (c' in 678..684) | 1, the true one | 189 / {681, 682} |
| 3001 | (566, 559, 2045, 982, -2610) | 10387 (c' in 2041..2048) | 1, the true one | 567 / {2045} |

Reading:
* The rung, even with L16's identity, does not pin (b, yd): thousands of pairs survive, with c' spread over about 8
  values.
* What pins everything is **Y0's top slope s0**, i.e. Y0's own cell. With s0 and yd, (b, c, pd) is unique at all three
  widths. With s0 alone, c is already unique at 600 and 3001, and two-valued at 1000. That is L16's 86% "contiguous
  (v0, s0) model", now explained: the rung is automatic, and s0 does the work.
* So the missing equation is on the **Y0-Y1 chain**, which fixes s0. L31's chain identity
  s0 = b1(Y) + (a1(Y) - xc + 1)/2 + 1 does exactly that. Plus the defect row yd, which moves c at most by one (W = 1000).
  The window question becomes: bound |s0 + (h + beta) L| by O(1), i.e. Y1's tangent slopes to O(1). That is the
  same "one level below the top" pin as L31's P1 formula, on the Y side.

**L29's corner-fill leak vs the residue rim [cert at W = 3001].**
* Gap cells = unowned cells within 3 (6) cells of both a P_k record ((2, 1, -k) in U) and a Y_k record ((1, 2, -k)).
* k = 1, 2, 3: 23, 28, 29 such cells (100, 153, 139 at radius 6). 50-65% of them are adjacent to a rim violation of the
  r = 0 piece barrier (sec. 6), and 15-21 violations touch each gap.
* k = 4: no unowned cell is within 6 of both P4 and Y4 at 3001.
* So yes, **the leak cells are residue-rim cells**: the rung interstices are places where the barrier fails. But they
  are a tiny part of the rim: about 60 of the 64,299 violations. The rim is dominated by the general residue.

## 9. The Y-side target: |s0 - s0_cont| <= C

The task (orchestrator, after L31's split): can the barrier method bound Y0's top slope s0 = v(xc, 1) - g(xc) to O(1)
uniformly in W? Together with L16's identity, that would give the O(1) window.

* [measured, cW.tsv, every certified W >= 200] s0 + (h + beta) L lies in [1.50, 3.62]:
  [1.50, 3.38] for W = 200..1000, [1.51, 3.49] for 1000..2000, [1.63, 3.62] for 2000..2963, [1.59, 3.39] for 4779..4830.
  The window is about 2.1 cells wide and shows no drift. (c - hL is in [-1.28, 0.13]; b - beta L in [-2.84, 0.25].)
* **Equivalence [proved, given the centre-column pattern].** Summing by parts down from row 0 on the axis: for
  y <= b, v(xc, y) = g(xc) + s0 y + y(y - 1) - (y - yd)^+. So a two-sided barrier with error E at one axis point
  (xc, y), 1 <= y <= b, gives |s0 - s0_cont| <= E/y + O(1); conversely an O(1) bound on s0 gives the axis values in the
  Y0 block to O(y). Also s0 = -1 - b - c + [yd > 0] + [pd > 0] (L16).
  **So "s0 to O(1)" is exactly the sharpest target of sec. 1.3, placed at a Y0 row (y ~ beta L / 2) instead of a P0
  row.** It is neither easier nor harder: it needs O(L) barrier accuracy at one interior axis point. Moving the
  point to the boundary row (y = 1) would need O(1) accuracy, which is harder.
* **Does the barrier leak at Y1's scale? [cert at W = 3001, 4800].** Take the r = 0 piece barrier of sec. 6 and count
  its violations inside the bounding boxes of the Y0, Y1 and P1 records:

| W | Y0 bbox: violations (/ area) | Y1 bbox | P1 bbox |
|---|---|---|---|
| 3001 | 6277 (0.026) | 9575 (0.025) | 26414 (0.023) |
| 4800 | 14596 (0.024) | 22581 (0.024) | 57115 (0.020) |

  Slopes 3001 -> 4800: 1.80 (Y0 box), 1.83 (Y1 box). The violation density inside Y1's box is a nearly constant 2.4%
  of its area (which grows like L^2). So the leak is not confined away from the Y ladder. It has the same density
  there as everywhere else.
* **Answer: no, not with the present method.** The barrier is exact at the axis point (value w - v = 0 there), but
  it is not admissible. Its failures fill a constant fraction (~2%) of every region at Y0/Y1 scale, growing like L^1.8.
  A bound on s0 needs the same missing object as sec. 6: an explicit residue filler that glues. Restricting to the Y
  side does not avoid the residue.

## 10. Upper barriers without domains: a certified Theta(L^2) wall; the lower bound u_R

The orchestrator's split. (1) How far is L29's proved lower bound u_R below U*? (2) Is min over whole records
(no domains, each shifted to be >= 0 on the sink) an O(L) upper barrier? (3) If not, give the smallest obstruction.

**(2) Whole records [proved validity; cert per W] (`global_records.py`).**
* Every record F_i is integer quadratic + LPS periodic part, defined on all of Z^2. Lap F_i <= 3 everywhere (checked
  on a full period block for every record).
* With s_i = max(0, -min_sink F_i), w = min_i (F_i + s_i) has Lap <= 3 on the grid and w >= 0 on the sink, so w >= U*.
  No gluing is needed. The four mirror images of every record are included.

| W | records | error at (xc, b/2) in Y0 | error at (xc, 0.45L) in P0 | smallest shift (P0 type) | shift quartiles / L^2 |
|---|---|---|---|---|---|
| 600 | 45 | 4676 = 0.0129 L^2 | 6058 = 0.0168 L^2 | 6045 = 0.0167 L^2 | 0.017 / 0.24 / 0.32 / 0.40 / 2.6 |
| 3001 | 315 | 119709 = 0.0133 L^2 | 158920 = 0.0176 L^2 | 158920 = 0.0176 L^2 | 0.018 / 0.32 / 0.43 / 1.36 / 4.8 |
| 4800 | 563 | 307134 = 0.0133 L^2 | 407914 = 0.0177 L^2 | 407772 = 0.0177 L^2 | 0.018 / 0.32 / 0.56 / 1.43 / 5.6 |

* The best record at both points is P0 (U Hessian (2, 1, 0)). Its shift is forced on the top sink row:
  min_X [X(X - L) + T(c+1)] = T(c+1) - g(xc) <= 0. So **s_P0 = g(xc) - T(c+1) = MY - pd**, the Y0 moment minus the P-defect
  row [proved; 6045 = 90300 - 84255 at W = 600]. That is beta^2 L^2/2 to leading order (0.0178 L^2).
* So a min of whole records is off by Theta(L^2) at both axis points. The ratio is constant in W, so this is a
  structural loss, not a lattice effect.

**(3) Certified obstruction for the whole class [cert per W] (`single_piece_lp.py`).**
* Class K_glob: every f = q + p on Z^2 with q a real quadratic, p periodic with |p| <= 2, Lap f <= 3 everywhere and
  f >= 0 on the sink. It contains every record, every shift, and much more: any Hessian, any rational data.
* A min of members has, at a point p0, the value of a single member there. So the best min-barrier equals the best member.
* Necessary conditions: a + b <= 3 (mean Laplacian) and q >= -2 on the sink. The LP "minimise q(p0)" has an exact
  rational dual certificate on 5-6 active constraints, checked in Fractions (G^T lambda = objective exactly, lambda >= 0).
  The record files have max |p| = 0.56, 1.18, 1.34, so Kp = 2 covers them.
* Certified lower bounds on f(p0) - U*(p0) for every f in K_glob and every min of members:

| W | at (xc, b/2), Y0 | at (xc, 0.45L), P0 |
|---|---|---|
| 600 | 3092 = 0.0086 L^2 | 1746 = 0.0048 L^2 |
| 3001 | 78887 = 0.0088 L^2 | 45879 = 0.0051 L^2 |
| 4800 | 202490 = 0.0088 L^2 | 117737 = 0.0051 L^2 |

  **This is a machine-checked wall [cert at each W shown; the constant is stable, and an all-W version would follow
  from the same LP in continuum units, not done]:** no upper barrier built as a minimum of globally defined
  quadratic-plus-bounded-periodic pieces can be within O(L) of U* at the axis. Domains, and therefore gluing, are
  unavoidable. With domains, the gluing fails on the residue rim (sec. 6, ~L^1.71 cells). The open object is
  therefore exactly: **domains plus a filler on an L^1.7-cell rim that glues.**
* Why the wall exists: each member must cover the whole sink alone. On the top row the data are -g(X) (U convention).
  A piece with the cap's curvature near the axis (P0) cannot follow g's curvature there, and a piece that follows g
  (Y0) cannot stay >= 0 down the side walls. Only the min over local pieces with domains reconciles them.

**(1) Lower side: u_R (L29's proved lower bound, Poisson with Lap = 3 and zero sink; mode series in floats, so
[measured]).**
* U* - u_R at (xc, b/2): 6232, 156042, 398791 = 0.0173 L^2 at all three widths.
* U* - u_R at (xc, 0.45 L): 16185, 401753, 1026929 = 0.0446 L^2.
* So u_R is Theta(L^2) below U*: the lower side is open too, not O(L). As in sec. 1.4, the trivial
  (Lap >= 1 in v terms) subsolutions lose a constant fraction of L^2. Lower barriers need recurrent patterns with
  s < 3, i.e. the generalised Lemma C with LPS pieces and their own gluing (max-of-pieces).

## 11. Least-action repair of the piece barrier (orchestrator's test) [cert at W = 600]

`repair.py` with hsk.c in obstacle mode (HSK_OBSTACLE=1: legal topplings from the obstacle, which give the least
admissible v >= obstacle by the least action principle; admissibility is checked exactly).
* Case A: obstacle = the sec. 6 barrier w_r as built. Unowned cells carry the fallback U = 0, i.e. v = g(X).
* Case B: obstacle = w_r on owned cells only; the residue is left free.

Results at W = 600, r = 5 (r = 5 is the smallest dilation at which the axis point is covered at 600):
* Case A [cert]: the repaired w' has support depth c(w') = 706 (true c = 409).
  - The raise covers 166,706 cells, 62% of the box; the maximum raise is 76,173.
  - At (xc, b/2) in Y0: w' - v = 25,513 = 42.5 L = 0.071 L^2.
  - At (xc, 0.45 L) in P0: w' - v = 70,808 = 117.8 L = 0.196 L^2.
  - Readout bound: c <= 671, true 409.
  - So the repair spreads to Theta(L^2) at the axis, as expected. The axis point had zero error before the repair;
    the raise reaching it is entirely the effect of the fallback values on the residue.
* Case B [proved + cert]: the least admissible function above the exact records on their owned cells is v_inf
  itself, because v_inf is admissible and lies above that obstacle, and nothing admissible lies below v_inf.
  So the repair is exact: w' - v = 0 everywhere, and the readout gives c <= 409.
  (Checked at W = 600, r = 0: certified, c(w') = 409.) A filler exists, but it is the least-action solve of the residue,
  not an explicit construction.
* W = 3001 (r = 0, axis owned by P0, barrier exact there) was started twice. The first attempt failed on a path
  bug; the second hit the 2 h background cap and was stopped unfinished. **Not run to completion; no result.**

What this rules out, and what it does not:
* Ruled out [cert at W = 600]: the explicit filler "fallback U = 0 on the residue, then least-action repair". Its
  error at the axis is Theta(L^2).
* Not ruled out: domain-based barriers as such. Case B shows the class contains v_inf itself, so no obstruction
  exists inside the domain class. The only open question is whether an EXPLICIT residue filler, one that can be written down and analysed for all
  W, glues within O(L) at the axis. Sec. 10's certified wall applies only to barriers without domains.
* Mechanism, heuristic: a least admissible majorant of scattered high values is pulled up over a wide region, the way
  a superharmonic majorant of a point obstacle decays only through the Green's function. So any filler whose residue
  values are O(L^2) too high pays Theta(L^2) at the axis. A usable filler must be within O(L) of v on the residue
  itself. That is again the generator problem.

## 12. Sharper translation of a sup-norm rate into a window [proved]

Everything about Pegden-Smart Thm 22 itself (its setting, eps-approximation, why route A fails) is in L16 NOTES 4.5.
That route stays closed by the user's rule; no hypothesis work is done here. This section only sharpens the
translation step, using Theorem 6 (sec. 1.3).

**Corollary 12.1 [proved].** Let L = W + 1, y1 = floor(0.45 L), a = hL - y1, Q(y) = (hL - y)^2/2. Suppose
|v(xc, y1) - Q(y1)| <= E at the single axis point (xc, y1). This holds, for example, whenever sup |U* - L^2 u-bar(./L)| <= E
and u-bar = Q on the lower axis.
* Upper side, unconditional: c <= hL + E/a + 1.
* Lower side, given (N2') at y1: if E <= a^2/2 then c >= hL - 3/2 - 2E/a.
* Proof: Theorem 6. The upper half uses only the readout c <= y1 - 1 + k(v(xc, y1)) (Cor. 5) and k(V) <= sqrt(2V) + 1.
  The lower half uses T(c + 1 - y1) >= v(xc, y1) from (N2').
* With E = K L^(2 - eps/8) (Thm 22's form) and a ~ 0.23 L: c - hL <= 4.4 K L^(1 - eps/8) + 1 and
  c - hL >= -(8.7 K L^(1 - eps/8) + 3/2).
  - The upper side needs nothing beyond the rate and u-bar = Q on the axis.
  - The lower side additionally needs (N2') at y1 (measured on every certified W, sec. 2; not proved).
  - Compared with L16 4.5: L16 had n^(1 - eps/8) only with the full (N2), and n^(1 - eps/16) without it. Here the
    upper side needs no (N2) at all, and the lower side needs only (N2'), which allows any number of defect rows.
* Inputs still required, unchanged from L16 4.5: (i) a sup-norm rate (Thm 22's eps-approximation hypothesis is open,
  and its natural proof fails for gamma < 1); (ii) u-bar = Q on the lower axis (PROOF.md's conditional limit
  identification, C1(a2)). The resulting window is vacuous at every computable size (L16 4.5, item 4).

## 13. Status at pause (2026-12-14)

L30 is paused at the orchestrator's request.

**Certified walls** (exact computations; each states its class):
* Sec. 3: deficit-type fillers (Lap <= 0 on the residue R_l) cost c_+ - c = 0.27-0.33 |R_l| / L, per W in 200..800. All-W
  growth ~L^0.28 is measured, not proved.
* Sec. 6: min-of-pieces barriers from exact piece data at W = 600, 3001, 4800 are not admissible. The rim violations
  scale like L^1.71 and track the residue area.
* Sec. 10: no min of globally defined quadratic + bounded-periodic pieces is within O(L) of U* at the axis. The error is
  >= 0.0086 L^2 (Y0 point) and >= 0.0048 L^2 (P0 point) at 600 / 3001 / 4800, by exact LP duals. So domains are
  unavoidable.
* Sec. 11: the explicit filler "fallback + least-action repair" is off by Theta(L^2) at the axis (W = 600). The
  domain class itself contains v_inf, so it is not obstructed.
* Corner route (PREREG_corner.md) and ladder route (PREREG_ladder.md): tested against pre-registered predictions and
  stopped. The corner mismatch is a continuum-size mode. The s0 ladder sum is an exact telescoping identity, so it
  neither accumulates nor contracts.

**Proved:**
* Lemmas 1, 1b (monotone in x and y); 2-4 (restriction, non-expansiveness, downward propagation).
* Cor. 5 (c + 1 = min_y m(y); half of (N2) free).
* Theorem 6 and Cor. 12.1 (one-point barrier accuracy E gives a window O(1 + E/L); upper side unconditional, lower
  side needs only (N2')).
* The barrier calculus (min/max of pieces, generalised Lemma C).
* Prop. 7 (increment step for odd W, conditional on two local inequalities).
* The rung lemma (the Y0-P0 zero saddle is automatic on the axis).

**Open:**
* An O(1) or O(log L) window for all W.
* Every route tried reduces to ONE integer per ladder level (Y0's top slope s0 = b_0 + 1, equivalently any single
  level's wall row), fixed by global minimality. L31 2.4c proves that no local law fixes it.
* Measured: that integer's residual spread is below 2 at every level, and c - hL stays in [-1.28, 0.13] for W >= 200.
* Missing object: an explicit residue filler within O(L) of v that glues (sec. 6, 11), or any other non-local
  handle on the per-level integer.

## Files
* `hsk.c`: exact least function with per-cell constraint shift, certified (generalised peeling lemma).
* `scale_map.py`: piece-scale map of v.
* `residue_cost.py`: sec. 3 table (default W = 200, 300, 400, l = 2, 4; reuses $L30_DUMPS).
* `n2_check.py`: sec. 2 checks (no args: certified scan W = 3..300 by itself).
* `corner_check.py`: sec. 4.1 (default W = 100, 150, 200, about 1 min).
* `piece_barrier.py`: sec. 6 (needs L29's piece json + owner npz and v<W>.bin from hs.c).
* `rung_check.py`: sec. 8 (needs lines/L16/cW.tsv; optional --dump W:v.bin for widths outside the table).
* `global_records.py`: sec. 10 (2) and (1); `single_piece_lp.py W H y0 U*(p0) Kp`: sec. 10 (3), exact LP dual.
* `repair.py`: sec. 11 (needs a barrier saved by piece_barrier.py and hsk.c built from this directory).
* `fold_check.py`: sec. 5 (no args: W = 3..149 by itself).
