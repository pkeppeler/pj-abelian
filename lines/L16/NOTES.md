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

## 3. Structure (in progress)

### 3.1 Shape of v_inf at the bottom of the cap [measured, all W <= 1256 so far]
* Row c is identically 1 (all W >= 2), and row c - 1 is nonzero everywhere. So the support of v_inf is the full
  rectangle {1..W} x {1..c}, and row c+1 of e is all 3s.
* On the centre column, v(xc, c + 1 - k) = k(k+1)/2 for many rows: the bottom piece is v = T(c + 1 - y), i.e.
  U = B + T(c+1-y) has Hessian (dxx, dyy) = (2, 1): it is P0. Its vertex sits at y = c + 3/2.
