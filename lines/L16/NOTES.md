# L16: the exact switch row / cap sequence c(W)

Labels: **[Lean]** machine-proved; **[proved]** short hand proof given here; **[certified]** exact integer computation with a
checked certificate; **[measured]** numerical observation; **[conjecture]**.

## 0. Summary (milestone 1; later sections are being filled in)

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

<!-- data sections appended below -->
