# L16: the exact switch row / cap sequence c(W)

Labels: **[Lean]** machine-proved; **[proved]** short hand proof given here; **[certified]** exact integer computation with a
checked certificate; **[measured]** numerical observation; **[conjecture]**.

## Status (line closed)

**Proved:**
* [Lean] the switch height is H_switch = 2c(W) + 3 and c < (W+1)/sqrt2 + 1.
* [proved] c(W) is nondecreasing (Lemma M).
* [proved] peeling lemma P, i.e. v_inf is recurrent on {v >= 1}.
* [proved] comparison lemma C (sec. 4.4).
* [proved] the centre-column moment identities that reduce c to one integer MY. Given the measured centre-column pattern,
  c is exactly the n with T(n) < g(xc) - MY <= T(n+1).
* [proved] the reduction lemma 4.2: an O(L) pointwise error at one axis point plus O(1) axis defects give an O(1) window.

**Certified exact switch rows:**
* every W = 1..3000 and W = 4779..4830 (`cW.tsv`, with the centre-column seam data);
* the 36 stored verified widths 300..16800 (`switch_rows_verified.md`), plus L14's 19200 and 24000.

**Measured:** delta = c - h(W+1) lies in [-1.28, 0.09] on every computed W >= 200. The pre-registered rule P1
(c = floor(h(W+1) - 0.20) for even W, floor(h(W+1) - 0.01) for odd W) was right on 95.2% of 1453 new widths.

**Open:** the O(1) window |c - h(W+1)| <= C. By sec. 4.2-4.5 it needs a pointwise O(L) error bound for v_inf at one
axis point. That bound amounts to a discrete generator, i.e. explicit barriers, down to the fractal residue, which is
the generator problem of L14/L18.
* The Pegden-Smart rate is a dead end: its hypothesis is a weak form of that problem, and even its best case,
  O(L^(15/16)), is vacuous at every computable size.
* No exact closed formula for c(W) was found. The residual is carried by the crossing rows of two defect lines on the
  centre column, and no shortcut for them is known.

## 0. Summary of task 1 (milestone 1)

* **Task 1 done.** L1's `cap` is exactly `cap_rows = c(W) + 1` of the Lean development, so the switch height is
  **H_switch(W) = 2c(W) + 3 = 2 cap + 1** and the first band row is c + 2. Re-extracted from every stored verified
  identity (36 widths in L1's table, 300..16800), with the full Lean row pattern checked on the stored e:
  0 mismatches. Table: `switch_rows_verified.md`. Each row is computer-proved given the burning-test-verified identity
  and the Lean theorem `band_of_twos_iff`.
* **Independent route** [certified]: `hs.c` computes v_inf (Lean `vinf`) directly on the half-strip, exactly, and certifies
  it is the least admissible function (peeling lemma, sec. 2). It never builds a W x H grid. It agrees with the
  orchestrator's independent v_inf code for all W <= 120 (cell for cell at W = 120), with L1's caps at the 10 verified
  widths it has reached so far, and with a brute-force scan over H at W = 5, 17, 30, 57, 100, 101, 150, 199
  (`switch_scan.py`: the least H with a band of 2s is 2c + 3, monotone in H, no stray rows of 2s).
* **Cheapest exact computation of c(W).** H is irrelevant: c(W) is a half-strip quantity. The box of depth c + 2
  suffices and certifies itself (sec. 2), i.e. about 0.68 W rows, versus 1.5 W for L1's grids and 2c + 3 ~ 1.36 W for
  the smallest grid that shows the band.

## 1. Task 1: L1's extraction vs the Lean definition

* Lean (L8 `Switch.lean`): `capC W` = c = last nonzero row of v_inf. For H >= 2c + 3: `band_row_iff` (Ustar = B exactly on
  rows c+1..H-c), `e_values` (e = 2 on rows c+2..H-c-1; row c+1 has e = 2 + v_inf(x, c) in {2,3} with a 3),
  `band_of_twos_iff` (a row with Ustar = B and e = 2 exists iff H >= 2c + 3).
* L1 `measure.cap_rows_q` / `sandpile.core.cap_rows`: from the centre row upward while rows are all 2; returns the
  0-based index t of the first band row = number of rows above the band. By `e_values`, t = (c + 2) - 1 = c + 1.
  So **L1 cap = c + 1**, not c. Nothing to fix in the extraction itself, but every L1 formula "cap - h(W+1)" is
  (c + 1) - h(W+1); the brief's delta(W) = c - h(W+1) is L1's residual minus 1.
* `check_caps.py` does not reuse L1's function. It finds c from the rows and asserts the whole pattern: centre row all 2,
  rows c+2..centre all 2, row c+1 in {2,3} with a 3, H >= 2c + 3, and (for full files) both reflection symmetries.
  It reads the 2-bit quarter files directly (quarter = rows 0..ceil(H/2)-1, which contain the centre row).
* Result: 36/36 widths, cap = c + 1 everywhere. **[certified given the stored identities + Lean]**.
* Width count: L1's table has 36 rows (the brief says 34); all 36 are verified identities at H ~ 1.5 W.

## 2. The half-strip solver and its certificate

Problem (Lean `HalfAdm`, `vinf`): least integer v >= 0 on S = {1..W} x {1,2,...}, Lap v <= 1 on S, v(x,0) = g(x) = x(W+1-x),
v = 0 on the side columns 0 and W+1.

**Sandpile form.** On a box {1..W} x {1..D} with v = 0 on row D+1, put s = 2 + [y = 1] g + Lap_box v (Lap_box uses 0
outside the box). Then Lap v <= 1 iff s <= 3. So the least box solution is the odometer of stabilising s0 = 2 + [y=1] g
(least action principle; Lean `least_action` in Burning.lean is the same statement on the grid).

**Lemma P (peeling) [proved].** Let v be admissible (v >= 0, Lap v <= 1, boundary data as above). Then v is the least
admissible function iff there is no nonempty finite A in {v >= 1} with deg_A(p) >= 3 + Lap v(p) for all p in A
(deg_A(p) = number of lattice neighbours of p in A).
* (<=) If such A exists, v - 1_A is admissible: it is >= 0; for p in A, Lap(v - 1_A)(p) = Lap v(p) + 4 - deg_A(p) <= 1;
  for p not in A the Laplacian only drops; the boundary data are unchanged. So v is not least.
* (=>) Let w be admissible with w != v and w <= v (take w = min(v, v_inf)). m = max(v - w) >= 1 is attained (v - w has
  finite support, inside supp v). Let A = {v - w = m}, so A is in {v >= 1}. Then v - 1_A = min(v, w + m - 1): on A both equal
  w + m - 1, off A v <= w + m - 1. The minimum of two functions with Lap <= 1 has Lap <= 1 wherever it is evaluated
  (at p take the one attaining the min: its neighbours are >= the min's, its centre equal), and on row 0 the minimum
  is min(g, g + m - 1) = g. So v - 1_A is admissible, which is exactly the degree condition on A.
* The union of two sets with the degree condition has it (degrees only grow), so there is a largest one, and it is what
  survives the burning algorithm: start with {v = 0} burnt; burn p whenever s(p) = 2 + Lap v(p) >= #unburnt
  neighbours. (A surviving p has deg >= s(p) + 1 = 3 + Lap v(p); a member of any valid A never burns.)
  So **v is least iff every cell burns** (Dhar's test with the zero set pre-burnt).
* `hs.c` uses the survivors to correct an overshooting guess: v -= 1_A keeps admissibility and strictly decreases; repeat
  until nothing survives. So the result is exact for any guess, and the guess only affects run time.

**Lemma T (box -> half-strip) [proved].** If the certified least box solution v_D has row D identically 0, then its
zero extension is v_inf and c(W) = last nonzero row of v_D.
* The zero extension is admissible on the half-strip: below row D+1 it is 0 with Lap = 0, on row D+1 Lap = v(., D) = 0.
* It is least there by Lemma P: any removable A lies in {v >= 1}, which is inside the box, and the degree condition is
  the same in the box and in the strip. (Equivalently: v_inf <= extension, and v_inf restricted is box-admissible.)
* `hs.c` checks row D = 0 and that c <= D - 2; otherwise it enlarges D and continues from the current v.

**Lemma M (monotone guess) [proved].** v_inf(W+1)(x) >= max(v_inf(W)(x), v_inf(W)(x-1)) on the strip.
* Restrict v_inf(W+1) to columns 1..W. Its side values are >= 0 instead of 0 and its row-0 data
  x(W+2-x) >= x(W+1-x): replacing them by the W-data only lowers Lap at the adjacent cells. So it is in HalfAdm(W) and
  >= v_inf(W). The shifted bound follows by the reflection x -> W+2-x.
* Corollary **[proved]**: c(W+1) >= c(W) (c is nondecreasing).
* With this guess (<= v_inf(W+1)), legal topplings alone already give v_inf(W+1) exactly; the peeling check is then an
  independent confirmation, and it has never fired on a monotone step ("descents" = 0 in every scan row).

**Validation.** W = 1..120 against `analysis/check_t4_switch.py`'s `vinf` (monotone fixed-point iteration, written by the
orchestrator): all c equal, v equal cell for cell at W = 120. Against L1's verified identities at 300, 360, 420, 500, 600,
720, 840, 1000, 1200, 2400 (the last from a scaled guess with 81-1358 descents, so the peeling path is exercised): all equal.

## 3. Structure

### 3.1 Shape of v_inf at the bottom of the cap [measured: every certified W in 3..W_max, no exception]
* Row c is identically 1 and row c - 1 is nonzero in every column. So supp v_inf is the full rectangle {1..W} x {1..c},
  and row c+1 of e is all 3s (Lean `e_values` only says "in {2,3} with a 3").
* On the centre column xc = floor(W/2) + 1, v(xc, c + 1 - k) = k(k+1)/2 = T(k) over long stretches: the bottom piece is
  v = T(c + 1 - y), i.e. U = B + T(c+1-y) with (dxx, dyy) = (2, 1). This is P0, with its vertex at y = c + 3/2.

### 3.2 Exact centre-column reduction [proved identity + measured pattern]
Write n_j = dyy v(xc, j) (= dyy U, since B depends on x only). Since v(xc, c+1) = v(xc, c+2) = 0 and v(xc, c) = 1,
summation by parts gives, **for every column x with v(x,c) = 1** (so every column, by 3.1):

    g(x) = v(x, 0) = sum_{j=1}^{c+1} j * n_j(x),    n_{c+1} = 1,        and   sum_{j=1}^{c} n_j(x) = -1 - s0(x),

with s0(x) = v(x,1) - g(x) the top slope. Pattern on the centre column [measured, all W]: n_j in {0, 1, 2}, with
* a top block of 2s (Y0; dxx U = 1 for even W, 0 for odd W, where the centre column is a crease), rows 1..b, holding
  at most one row with n = 1 ("Y defect");
* then 1s (P0) down to row c, holding at most one row with n = 0 ("P defect": one-row defect line crossing the axis).
Let R = g(xc) - MY with MY = sum of the rows j with n_j = 2. Then T(c+1) = R + d with d = the P-defect row
(d = 0 if none), 0 <= d <= c. Hence the **exact rule** (given the pattern):

    c = (least n with T(n) >= R) - 1,     i.e.   T(c) < R <= T(c+1),   c = ceil( sqrt(2R + 1/4) - 1/2 ) - 1.

So c is a deterministic, monotone function of ONE integer, the Y0 moment MY on the centre column. Verified on all W
(`seam_check.py`). Continuum: R ~ L^2/4 - (beta L)^2/2 gives c ~ L sqrt(1/2 - beta^2) = hL, L1's h_from_beta.

**Decomposition of delta** [measured]: delta(W) = c - hL = -X(W) + rho(W), where X = (MY - beta^2 L^2/2)/(hL) is the
Y0-moment excess in cap rows, and rho is the rounding of the rule above. rho lies in [-1.50, -0.50] for every W (width exactly
1, as it must), and X has a spread of about 0.5 at fixed parity (even W: X in [-0.44, 0.07]; odd W: [-0.62, -0.12]).
That is why the residual window of c is about 1.3 cells wide and no floor(hL + const) can fit.

**What MY depends on.** The two centre-column equations fix (b, c) from (g(xc), s0) only when the Y block has no
defect. A contiguous-block model (no Y defect, at most one P defect) predicts c from (v0, s0) exactly in 86% of W,
and is off by +1 otherwise. With both defects present, the free information is the pair of rows where two defect lines
cross the centre column (b - beta L itself ranges over about 2.3 rows). Those lines come from the 2D seam (sub-piece
boundaries of Y0 and P0). I found no 1D or few-number shortcut for them; see sec. 4.

## 4. Theory: what is proved, and what a bound |c - hL| <= C needs

### 4.1 Proved
* [Lean] H_switch = 2c + 3; c < (W+1)/sqrt2 + 1 (`cap_lt_sqrt2`), i.e. c - hL < 0.0258 L + 1. Only linear.
* [proved, sec. 2] c is nondecreasing in W (Lemma M).
* [proved] the centre-column moment identities of 3.2. Pure summation by parts, using only v(x,c+1) = v(x,c+2) = 0 and
  v(x,c) = 1, so they hold on every column where row c is 1. That row c is all 1s is [measured], not proved.
* [conditional, PROOF.md] c/W -> h. No rate.

### 4.2 Reduction lemma for the fallback bound [proved]
Let L = W+1, y* = floor(0.45 L), k = c + 1 - y*, Delta = hL - (c+1). On the axis the continuum odometer is
Q(y) = (hL - y)^2/2 for beta L <= y <= hL (the continuum P0 piece). Assume
* (N2) structure: on the centre column, rows y* .. c carry n_j in {0, 1} with at most K zeros (P0 with K defect rows);
* (N1) rate: |v(xc, y*) - Q(y*)| <= E.
(N2) gives v(xc, y*) = T(k) - D with 0 <= D <= K k. So k/2 - k Delta - Delta^2/2 - D lies in [-E, E], which gives

    -(2K - 1) - 2E/k  <=  Delta  <=  1/2 + E/k        (using |Delta| <= k for the lower side).

With k ~ (h - 0.45) L = 0.23 L and **E = C0 L**: |c - hL| <= 2K + 9 C0 + 2. **So an O(1) window for the switch row
follows from first-order pointwise convergence at ONE axis point, plus O(1) defects on the lower axis.**
Measured: K <= 1 for every W computed (sec. 3.2), and |v(xc,y*) - Q(y*)| / L is O(1) (see sec. 5).

### 4.3 Why I could not prove (N1), and what would
* (N1) is a rate O(1/L) in relative sup norm (v ~ L^2, error O(L)). For this problem (Apollonian/fractal limit) no
  convergence rate of any order is known; PROOF.md has convergence only (C1, viscosity/Gamma). The only quantitative
  sandpile rate in the literature (librarian sweep, docs/library/SWEEP.md sec. L16 at 04cb0e1) is Pegden-Smart
  (arXiv 1708.09432) Thm 22: sup |u_n - n^2 u(x/n)| <= C n^(2 - eps/8) when the limit is "eps-approximated" (their
  Def. 21). Not checked for our half-strip limit; if it applied, the lemma gives |c - hL| = O(L^(1 - eps/8)) with (N2).
  The sweep found no finite-size-correction result for sandpile identities. A rate L^(-alpha) only gives |c - hL| = O(L^(1-alpha)) via
  the lemma, or O(L^(1-alpha/2)) without (N2).
* Barrier route (an explicit discrete super- and subsolution within O(L) of L^2 u*). Sampling L^2 u* and rounding gives
  Lap errors of order 1 on a positive fraction of cells, because a piece's linear part is irrational in lattice units.
  Fixing that mass with a superharmonic correction costs O(L^2), i.e. O(L) in c. The errors must be confined to an O(L)-cell
  set (creases and defect lines) to cost only O(L log L) at the axis, giving |c - hL| = O(log L). That needs integer
  "lattice pieces" whose linear parts are matched across seams by defect lines. That is exactly the discrete structure the
  true solution has (one-row defect lines, sub-piece linear parts off by one unit), and it must be produced down to the
  fractal residue. This is L14/L15/L18's programme (seeded solver, patch structure, piece-by-piece generator).
  A proof of the window would be a by-product of such a generator, with an estimate of its residue.
* (N2) looks more tractable: P0 is one large periodic piece, and the defect lines crossing the lower axis come from
  its two contacts. But it is useless without (N1).
* Conclusion: **no proved O(1) bound.** The best proved statements are c(W) nondecreasing, c < L/sqrt2 + 1, and c/W -> h
  (conditional). The reduction lemma says exactly what is missing: an O(L) pointwise error at one axis point.

### 4.4 Comparison lemma (suggested via the orchestrator, after Melchionna Lemma 4.4) [proved]
Write s_f = 2 + Lap f (the box/half-strip configuration of sec. 2), on a finite region Y with outer boundary dY.
Call f *recurrent on Y* if no nonempty A in Y has s_f(p) < deg_A(p) for all p in A (deg_A = number of neighbours in A,
the full graph degree being 4). This is the forbidden-subconfiguration test.
* **Lemma C.** If s_v <= 3 on Y and o is recurrent on Y, then max_Y (o - v) <= max_dY (o - v).
  Proof: let M = max_Y (o - v) > max_dY (o - v) and A = {p in Y : (o-v)(p) = M}. For p in A, every neighbour outside A
  (including the dY ones) has o - v <= M - 1, so Lap(o - v)(p) <= -(4 - deg_A(p)). Then
  s_o(p) <= s_v(p) - 4 + deg_A(p) <= deg_A(p) - 1. So A is forbidden for o, a contradiction. The same argument with
  the roles swapped needs v recurrent on Y and s_o <= 3.
* **Lemma P is the recurrence of v.** Lemma P (sec. 2) says v_inf is least iff no A in {v >= 1} has
  deg_A(p) >= 3 + Lap v(p) = s_v(p) + 1 for all p in A. That is exactly "v is recurrent on {v >= 1}". So both
  directions of Lemma C hold for v_inf on any Y in {v >= 1}. Recurrence restricts to sub-regions, so the suggestion
  that the comparison holds on any sub-region is correct.
* **What (N1) reduces to.** v_inf(xc, y*) is pinned to within C0 L if there are two explicit integer barriers:
  - an upper one o+ with Lap o+ <= 1, o+ >= g on row 0 and o+ >= 0 on the sides (no recurrence needed, since v is least);
  - a lower one o- that is recurrent on a box Y (rows 1..m, columns 1..W) and is <= 0 on the sides and bottom of dY and
    <= g on row 0 (Lemma C, since v >= 0 and s_v <= 3);
  - both within C0 L of Q at the one axis point.
  Lemma C removes one difficulty: the lower barrier does not need to know v on an interior boundary. It does not remove
  the main one (sec. 4.3). Each barrier is a global integer object, within O(L) of L^2 u* at the axis. As argued there,
  that needs lattice pieces glued along defect lines. A small region Y around the P0 patch does not help on its own:
  its boundary passes through cells where v is unknown, and bounding v there to O(L) is the same problem again.
  I did not construct either barrier. **Status: Lemma C proved; (N1) still open.**

### 4.5 Does Pegden-Smart Thm 22 apply? (orchestrator task; quotes from docs/library/PS_THM22.md on claude/sleepy-newton-ik980m)
**Verdict: not with any input that exists. It would apply given one new lemma (eps-approximation of u*). The route
that lemma suggests (one LPS pattern per piece) is blocked by the residue exponent. And if the lemma were proved, the
resulting window would say nothing at any size we can compute.**

Statements [cited, PS 2020, arXiv 1708.09432v2]:
* (1) u_n = least integer u with Lap u <= 2 in nOmega and u >= 0 outside, for Omega bounded and convex.
* Def. 21: u-bar is eps-approximated if, for a 1 - K n^-eps fraction of x, some integer u is recurrent on
  B_{n^(1-eps)}(x) and within K n^(2-3eps) of n^2 u-bar there.
* Thm 22: eps-approximated implies sup |u_n - n^2 u-bar(./n)| <= L n^(2 - eps/8), with L not explicit.

1. **Setting [proved, apart from one routine renormalisation].**
   * L8's `Admissible` is: U = 0 off the grid and Lap U <= 3 on it. `Ustar` is the least such U, which is not
     restricted in sign on the grid. So U* is exactly PS problem (1) with 3 in place of 2 and zero exterior data, on
     Omega = (0,1) x (0, H/W). That is bounded, convex and has exterior balls.
   * The librarian's caveat (a) about nonzero boundary data does not arise. It comes from converting to their
     cutoff-2 normalisation via q = x1(x1+1)/2, which we do not need. I checked the orchestrator's reading against the
     Lean definition, and it is right.
   * Constant 3 instead of 2: Gamma_3 = Gamma_2 + diag(1,0) [proved: add or subtract q on Z^2, where there is no
     boundary]. The analogues of their Prop. 6 follow: tr A <= 2 implies A in Gamma_3, and A in Gamma_3 implies
     tr A <= 3.
   * Their sec. 5 (recurrence as a maximum principle, Lemma 23 with |Lap| <= const, the Thm 22 argument) uses the
     constant only through these bounds. [plausible; I have not read the proof line by line, and the PDF is not
     reachable from this container.]
   * Uniqueness of u-bar for Gamma_3 with zero data is PS Duke 2013 with the same shift. [open, routine]
2. **What our use needs.** Thm 22's sup bound at the axis points gives E = L n^(2-eps/8) in (N1). Lemma 4.2 then gives:
   * |c - hL| <= C n^(1 - eps/8) if (N2) also holds [N2 is measured only];
   * |c - hL| <= sqrt(2E) + 2 = C n^(1 - eps/16) without (N2). Proof: v = 0 at row c+1 forces Q(c+1) <= E, and
     v >= 1 wherever Q > E.

   Both need u-bar = Q on the lower axis, which is PROOF.md's conditional limit identification (C1(a2), which has
   the gap noted there).
3. **Is u* eps-approximated? [open; the obvious route fails]**
   * *Route A, one pattern per ball.* Inside a piece where u* is quadratic with a circle Hessian A_C, the LPS
     odometer g_C (integer, A_C-periodic up to an affine term, period ~ sqrt(curvature)) approximates n^2 u*.
     - Error: at most O(curvature) from the periodic part. A linear-part mismatch of at most 1 costs at most
       n^(1-eps) <= n^(2-3eps) for eps <= 1/2.
     - So any ball of relative radius r = n^-eps inside one piece of curvature <= n^(2-3eps) is fine, provided g_C
       is recurrent on it. That last point is an extra cited input (LPS Annals), close to the maximality half
       C1(a2) that has the gap.
     - **But** a ball inside a single piece needs a piece of size >= r. So the exceptional fraction is at least the
       area left uncovered by pieces of size >= r, about r^gamma.
     - L18 measures gamma = 0.28 (fit over s in [1e-3, 1e-2] L) and 0.155 (per-generation law: 3x pieces, 0.843x
       uncovered area, 1/3 size). The Apollonian heuristic 2 - 1.3057 ~ 0.69 is also < 1.
     - Def. 21 needs this fraction <= K r with the same eps that sets the radius. For gamma < 1 that fails for every
       eps > 0. [proved given gamma < 1; gamma is measured]
     - The same obstruction appears for PS's own square: a triadic residue of (8/9)^k at size 3^-k gives
       gamma = 0.107. So their one-line "Thm 15 implies alpha-approximated" must use approximants built from the
       explicit recursive construction inside the residue, not single patterns. We have no such construction.
       Building one is the L14/L18 generator programme.
   * *Route B, Hessian continuity in the residue (my suggestion, not checked).* A ball that straddles many small pieces
     can still use one pattern if D^2 u* varies by <= r across it. Then error ~ n^2 r^2 * r = n^(2-3eps), and a
     circle of curvature ~ 1/r keeps the periodic error at O(1/r) <= n^2 r^3 when eps < 1/2.
     - L18's size-vs-bend scatter (log-log slope -0.34, i.e. Hessian radius ~ size^2.9, very noisy) hints that deep
       pieces have Hessian spread far below their physical size. So this route is not obviously dead.
     - It needs three proved inputs, none of which exists:
       (i) the full piece decomposition of u* on the rectangle, not just the cap and lower axis that PROOF.md covers;
       (ii) a quantitative size-vs-Hessian-radius law for pieces;
       (iii) a perimeter bound for pieces of size >= r^0.34. Measured perimeter is constant per generation, so this
             gives an exceptional fraction ~ r log(1/r). That would also cost a (log n)^(1/8) factor in Thm 22's
             constant (L^8 must beat K log n). A small change, but outside the theorem as stated.
4. **What the window would say [proved arithmetic].**
   * eps < 1/2 is forced by Def. 21, so the best possible exponent is 1 - 1/16 = 15/16 with (N2), and 31/32 without.
   * Even with L = 1, n^(15/16) = 2826 at n = 4800 and 12778 at n = 24001, against c = 3271 and 16354. n^(31/32)
     exceeds hL at both sizes. At n = 10^6 it is still 421697 against hL = 681397.
   * So there is nothing to test against the table: every verified row, including L14's c = 13083 (W = 19200,
     delta = -0.505) and 16354 (W = 24000, delta = -0.211), satisfies any such bound trivially. Both also satisfy the
     pre-registered P1 and P2.
   * eps is not explicit on either route. L is not explicit in Thm 22.
5. **Bottom line.** Thm 22 is the right template, and the setting matches, modulo the routine Gamma_3 renormalisation.
   The hypothesis, though, is a statement about discrete approximants inside the fractal residue, i.e. a weak form of
   the generator problem in 4.3. Proving it would give a sublinear but vacuous-at-scale rate, O(n^(15/16)) at best.
   It does not touch the O(1) window that the data show.

## 5. Data (certified c(W); pre-registered predictions scored)

Files:
* `cW.tsv`: W, c, MY, b, ydef, pdef, s0 for W = 1..3000 (contiguous) and 4779..4830. Built by `build_table.py` from hs.c
  scans, using git blob 4d8b637 of `hs.c` built with gcc -O3 -march=native; a rebuild is byte-identical to the binary
  that ran.
* Every row is certified (least admissible by the peeling test, row D = 0). Rows for the same W from different runs
  agree. Increments are 0 or 1 on 1..3000. (Not beyond: c(3118) = 2124 and c(3119) = 2126, an increment of 2,
  found by L34 and already present in L28's data/c_W.tsv; note added by the orchestrator.)
* The 4779..4830 window was seeded by a scaled solve at W = 4779 (1975 s, 261 descents), then a monotone scan.

**Pre-registration v1** (`prereg_v1.tsv`, committed in 3762434 before any of these W were computed; scored by
`score_prereg.py`, P4/P5 by `seam_check.py`):

| prediction | W 1600..3000 (1401 W) | W 4779..4830 (52 W) | expected | outcome |
|---|---|---|---|---|
| P1 exact c by the parity floor rule | 1332 (95.1%) | 51 (98.1%) | 90-96% | hit |
| P2 delta in [-1.35, 0.15] | all; range [-1.258, 0.085] | all; [-1.122, 0.020] | all | hit |
| P3 increments in {0, 1} | all | all | all | hit |
| P4 centre-column pattern and exact T-rule | all | all | all | hit |
| P5 contiguous (v0, s0) model exact | 1222/1453 (84.1%), both windows | | 80-90% | hit |

* Every P1 miss sits just outside the rule's window, never far off. The rule allows delta in (-1.20, -0.20] for even W
  and (-1.01, -0.01] for odd W. The misses have delta in [-0.198, -0.094] (even) or [-0.009, 0.085] (odd), just
  above the window, or in [-1.258, -1.026], just below it.
* delta reached 0.085, above the in-sample maximum of 0.068 but inside the P2 band.
* All 70 misses are off by exactly 1: 57 have c = pred + 1 and 13 have c = pred - 1.
* L14's certified caps at W = 19200 and 24000 (c = 13083, 16354; delta = -0.505, -0.211) also satisfy P1 and P2.

**Whole data set** (`seam_check.py` on 3050 records, W >= 3):
* the moment identity, the pattern, the exact T-rule and the closed formula hold on 3050/3050;
* defect classes: (Ydef, Pdef) = (0,1) 1283, (1,1) 1749, (0,0) 7, (1,0) 11;
* for W >= 200: rho in [-1.501, -0.500]; X in [-0.464, 0.072] for even W and [-0.653, -0.091] for odd W.

**Measured inputs to lemma 4.2:**
* (N2) holds with K <= 1 on every W >= 200.
* (N1) residual: (v(xc, 0.45L) - Q)/L lies in [0.043, 0.288]. That is O(1)·L, the size that would give the O(1)
  window. It is measured, not proved.

**Parity split vs centring** (orchestrator's question after Friedrich-Levine):
* c(W) is defined without any axis: it is the last nonzero row of v_inf. So the even/odd offset in delta
  (mean -0.70 for even W, -0.50 for odd W) cannot be an artifact of how the centre column is chosen.
* It does track the axis geometry. For odd W the centre column is a crease of Y0 (dxx U = 0); for even W it is not
  (dxx U = 1). That changes MY at the O(1) level (X ranges above).
* Measured, not explained further.
