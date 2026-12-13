# L1 notes: large grids and precise constants

## SUMMARY (read this first; details and the running log below)

**Verified identities** (quarter burning test on Lap(integer U0); solver validated cell for cell vs fastid/brute
on 12 sizes of every parity combination and vs the stored 2400x3600, 4800x7200): H = round(1.5 W) at
W = 3001, 3600, 4201, 4800, 4801, 4802, 4803, 4804, 5000, 5401, 6000, 6601, 7801, 8400, 9001, 9600, 10800,
12000, 13200, 14400, 16800 (19200 NOT obtained, see below), plus 4800 x {6528, 6536, 6540} (pinch). With the stored ones:
34 widths 300..16800 at H/W = 1.5. Quarter identities in data/ (all < 1 MB), measurements in results/,
table.md / pulls.md / fits.txt.

**Limit, with error bars** (cell counts regressed on L = W+1, lattice quantisation treated as noise;
error = OLS se from residual scatter, "spread" = over minimum width 840/2000/3000/4800 and ansatz lin / +1/L):

| quantity | preferred fit | value | spread over fits | model (const tau) | alternative (L2 tau_X) |
|---|---|---|---|---|---|
| h = cap/W | cap = hL + c + d/L, W>=2000 (n=25) | 0.681401 +- 0.000032 | 0.681397 .. 0.681426 | 0.681397 (pull +0.1) | 0.681472 (pull -2.2) |
| ratio = 2h | same | **1.36280 +- 0.00006** | 1.36279 .. 1.36285 | 1.362794 | 1.362943 |
| beta = S_eta(0) | a + b/L, exact contacts, W>=2000 (n=22) | 0.188932 +- 0.000038 | 0.18885 .. 0.18903 | 0.188939 (pull -0.2) | 0.188671 (pull +6.8) |

* Pulls vs the model are within +-1.8 sigma in every fit (pulls.md); vs the alternative 0.7..6.8 sigma,
  beta fits 3.4..6.8 sigma.
* Model-independent test: the beta offset (beta_model - beta)(W+1) stays in [-0.3, +1.8] cells from
  W = 500 to 16800, with no growth. Against the alternative it grows roughly in proportion to W
  (-0.7 at 4800, -2.7 at 10800, -3.5 at 14400, -3.9 at 13200, -3.6 at 16800). cap - h(W+1) stays in
  [-0.12, +0.93] for the model at all 34 widths; for the alternative it drifts to -0.9 / -1.1 at 14400 / 13200.
* **Verdict: the measurements support the constant-tau baseline (ratio 1.362794, beta 0.188939) and exclude
  the L2 tau_X alternative and the brief's 1.36294. Measured ratio 1.36280 +- 0.00006.**

**W = 19200: not obtained.** Seeded from 14400. The first try at margin 6900 (0.36 W) overshot the burning test
after 3.2 h CPU (8.5e11 topplings, odometer mean 6158, max 16102). The automatic retry at margin 9660 ran about
4.5 h, then the container restarted and the process was lost (qid has no checkpointing). The run fits in memory:
2.7 GB qid + 0.6 GB python. A restart needs roughly 5-6 h uninterrupted; use margin >= 9660 directly.
The model-vs-alternative test (13084 vs 13085) is therefore still open at 19200. The verdict above rests on
3000..16800.

**Caveats.**
* beta and the cap are quantised: every exact P0/Y0 contact sits at half-integer lattice coordinates, and
  the P0 vertex is always cap +- 0.5 (no sub-cell information). Precision comes only from many widths.
  Lattice scatter at fixed W (4800..4804): beta*L range 1.4 cells, cap residual range 1.04 cells.
* Sub-piece pairing: Y0 and P0 are split by one-row defect lines into sub-pieces with linear parts differing
  by one lattice unit. "Largest component" fits (legacy seam.py) pair pieces that do not touch (gaps
  100..1300 lattice). I fit the 6 largest components per class and take the min-|gap| pair. Exact contact
  (|gap| < 1e-6 lattice) at every W >= 3001 except 4804; no contact at 300, 360, 420, 840, 1000, 1440, 2400,
  2880, 4804 (min gaps 5..118 lattice). Below the contact the centre column often carries a long dyy = 1
  non-P0 segment (e.g. 2151 rows at 14400): the touching P0 sub-piece is then off-axis. Per-width record in pulls.md.
* The "cap = floor(aW + b) exactly" model (section 5) passed 6 out-of-sample predictions but is REFUTED
  by W = 4800..4804 (section 8). Its window [1.3627976, 1.3628655] is withdrawn; it was only ever
  0.01 cell away from excluding the model anyway.
* The brief's cap fit (0.68147 W + 0.77, ratio 1.36294) does not reproduce: OLS on the same points gives
  0.681425 W + 0.855.

**Costs** (1 core per run, ~0.9-1.1e8 topplings/s; RSS python + qid):
4800: 88 s, 0.8 GB; 9600: 1371 s (2 tries), 2.8 GB; 12000: 1950 s, 3.8 GB; 14400: 2132 s, 5.9 GB;
16800: 5884 s, 8.1 GB. Doubling guesses have max error 0.26-0.39 W, so margins of 0.30-0.42 W are
needed. Steps of 1.1-1.25x need about 0.12-0.29 W, but the error is erratic (7200->8400 took 4 tries).
The correction learned at the previous doubling does not transfer.

---

Running log, newest results at the bottom of each section. "Verified" = burning test PASS in the quarter
domain on Lap(integer U0) (see qid.c), which by symmetry is the full burning test.

## 1. Quarter-symmetric solver (done, verified)

* `qid.c`: stabilises Lap(U0) on orbit representatives (Wq = ceil(W/2), Hq = ceil(H/2)) with mirror
  transfers (even L: self-loop on the last rep; odd L: centre receives 2q from c-1, sends q back), then
  the burning test in the quarter. Writes the quarter identity and the exact potential U = U0 + odometer.
* `qpipe.py`: quarter Poisson (DST-I axis by axis on the symmetric extension, odd modes only, memory a few
  quarter arrays), quarter Laplacian, bilinear coarse density, margin loop.
* `validate.py` (result in `validate_result.json`): qid == fastid == brute cell for cell, and U exact, on
  30x45, 31x45, 30x47, 31x46, 1x1, 2x3, 3x2, 57x80, 80x120, 101x137, 120x163, 151x226 (all parity
  combinations). A +1 overshoot of U0 at one symmetric orbit is rejected in every case. Quarter Poisson
  agrees with the full DST solve to 2e-12.
* Pipeline reproduces the stored verified 2400x3600 and 4800x7200 identities cell for cell.

## 2. Guesses, cost

* Speed: ~1.1e8 topplings/s single core (stack-based, multi-toppling). 4800x7200: 88 s, 1.05e10 topplings,
  ~1.2 GB peak. Cost ~ (quarter cells) x (mean odometer) and the mean odometer ~ margin - mean(guess err).
* Raw guess error (Poisson of the bilinear coarse density minus exact U):
  - doubling 1200->2400: max 629 (0.262 W), mean 247, min -112; 2400->4800: max 1361 (0.284 W).
  - The correction learned at the previous doubling does not transfer: subtracting lam * upsampled d gives
    residual spread 765 (lam 1) .. 1210 (lam 4) vs raw 741 at 2400. Scaling the coarse exact U directly
    (s^2 U_c(x/s)) has the same O(W) error; Richardson extrapolation in W is worse (error not smooth in W).
  - The error is piecewise affine with kinks along patch boundaries (misplaced pieces, O(1) cells).
  - Ratio matters a lot: 4800->5000 (x1.04) max 382 (0.076 W); 4800->6000 (x1.25) max 659 (0.110 W),
    min -1328; 4800->3600 (x0.75) max 325, mean -651.
  - => chains of ~x1.2 steps with margin ~0.14 W (`chain.sh`), instead of doublings with 0.30 W.
* 9600 with margin 0.30 W (2880) from 4800 overshot (536 s wasted), retried at 4032.

## 3. Measurement definitions (measure.py) and a caveat

* cap = rows above the central full-width band of 2s (as sandpile.core.cap_rows).
* The Y0 = (1,2,0) and P0 = (2,1,0) regions are split by single-row lattice defect lines into sub-pieces
  whose linear parts differ by one lattice unit. "Largest component" fits (legacy seam.py) can therefore pair
  pieces that do not touch: gap 108 (W=2400) to 1288 (W=4800) lattice units. Fix: fit the 6 largest
  components of each Hessian class and take the P/Y pair with minimal |gap|. Exact contacts then have
  |gap| ~ 1e-7 lattice units and the contact point is always at half-integer lattice coordinates.
  Non-touching cases (min gap >= 1 lattice unit) are kept in the table but excluded from fits.
* beta_crease = (last Y0 row above the P0 run on the centre column + 1.5)/(W+1). Equal to S_eta(0) of
  the exact contact whenever it exists (all W >= 3000 so far).
* At some widths a segment with dyy = 1 that is not P0 (a (1,1,0) needle) sits between Y0 and P0 on the
  centre column: 107 rows at W = 2400 (P0 and Y0 do not touch, min gap 108), 182 rows at W = 5401,
  1-2 rows elsewhere. Non-monotone in W.
* Odd W: at the exact centre column Y0 has period-2 dxx (0/2), so the crease uses dyy only; the touching
  sub-pieces are then just off the centre column (S_xi(0) = 0.49983 at W = 3001).
* The P0 vertex (y0_fit) of the sub-piece touching Y0 is always exactly cap +- 0.5 cells: it carries no
  information beyond the integer cap. Not used as an independent estimator.

## 4. Check of the brief's cap fit

* Brief: cap = 0.68147 W + 0.77 (W >= 840), ratio 1.36294. Ordinary least squares on the same ten points
  (840 ... 7200) gives **cap = 0.681425 W + 0.855**, ratio 1.362850. The brief's number does not reproduce.

## 5. The cap is an exact rounded line so far (beatty.py)

* Hypothesis H_floor: cap(W) = floor(a W + b) exactly (no fluctuation beyond rounding).
* All 24 widths 300 ... 9600 (stored + new) are consistent with H_floor. Feasible slopes (exact rational
  pairwise bounds): 4579/6720 = 0.6813988 < a < 1799/2640 = 0.6814394, i.e. **ratio in [1.3627976, 1.3628788]**.
  Lower edge set by the pair (2880, 9600), upper by (720, 6000). OLS residuals are all within +-0.54 cells.
* The baseline h = 0.681397 (ratio 1.362794) is outside this window by only 0.01 cell at the binding pair:
  not decisive.
* beta (last Y0 row on the centre column) is NOT an exact rounded line: min extra slack 0.38 cells (all W),
  0.26 cells (W >= 2400). The crease has O(1)-cell excursions, the cap does not (so far).
* **Out-of-sample predictions, written before these runs finished** (commit time is the timestamp):
  7801 -> 5317, 8400 -> 5725, 9001 -> 6134, 10800 -> 7360, 12000 -> 8178, 13200 -> 8996,
  14400 -> 9813 or 9814, 16800 -> 11449, 19200 -> 13084.

## 6. W = 14400 and first out-of-sample checks (verified identities)

* 14400x21600 from 7200 (doubling), margin 4320 passed first try: 2.1e11 topplings, 2132 s, peak RSS
  python 4.1 GB + qid 2.0 GB. cap 9813, beta (exact contact) 2720.5/14401 = 0.188910,
  S(-1) = (0.206548, 0.151552), S(-2) = (0.098014, 0.088223). On the centre column a 2150-row dyy = 1 segment
  sits between the contact and the P0 run (P0 tip far below the contact; the touching P0 sub-piece is off-axis).
* 9600x14400 (from 4800): margin 2880 overshot, 4032 passed; cap 6543, beta 0.188782.
* Predictions from section 5 vs results: 7801 -> 5317 (got 5317), 8400 -> 5725 (got 5725),
  14400 -> 9813/9814 (got 9813). 3/3.
* With 28 widths (300 ... 14400) the exact-floor model is still feasible: ratio in [1.3627976, 1.3628655].
* OLS (W >= 840, n = 22): cap slope 0.681415 +- 0.000020 (ratio 1.362831 +- 0.000052); with a 1/W term
  0.681391 +- 0.000031 (ratio 1.362782 +- 0.000071). beta slope 0.188906 +- 0.000041 (lin),
  0.188940 +- 0.000060 (lin + 1/W) -> ratio(beta) 1.362813 / 1.362794.

## 7. More widths, predictions 6/6, pinch at W = 4800

* New verified: 9001 (cap 6134), 10800 (7360), 12000 (8178). Predicted 6134, 7360, 8178. Running total of
  out-of-sample cap predictions: 6/6 (7801, 8400, 9001, 10800, 12000, 14400).
* 30 widths: exact-floor window unchanged, ratio in [1.3627976, 1.3628655]. OLS W >= 840 (n = 24):
  cap lin 1.362828 +- 0.000036, lin + 1/W 1.362785 +- 0.000052; beta lin 0.188912 +- 0.000029
  (ratio 1.362809), lin + 1/W 0.188944 +- 0.000043 (ratio 1.362792). Figure: fits.png.
* Pinch at W = 4800 (pinch.py, results/pinch_w4800.json): pillar width 16 at H = 6528, 6 at 6536,
  2 at 6540 (H/W = 1.3625). Pillar death therefore at H = 6541-6542 (ratio 1.3627-1.3629), consistent
  with 2 h W = 6541.6. Not continued past 6540 (cost, see next point).
* Near the pinch the guess fails badly even from a 4-row-shorter verified identity (6536 -> 6540 needed
  margin ~4300 = 0.9 W after six overshoots; 2400x3264 -> 4800x6536 needed 7745). So U_e changes by O(W)
  under small changes of H near the transition: the potential is far from continuous in H there.
  This is an observation from the margin loop (an overshoot proves guess > U_e somewhere), not a measured
  potential difference.

## 8. Exact-floor model REFUTED by neighbouring widths; lattice scatter at fixed W

* Verified 4801, 4802, 4803, 4804 (chain from 4800, margin 0.15 W). Caps for W = 4800..4804:
  3272, 3273, 3273, 3274, 3274. A rounded line with slope 0.6814 must rise by 2 or 3 over 4 steps and
  the 4801/4804 pair needs a < 2/3: impossible. Exact rational check (pairwise bounds): infeasible.
  Minimal extra slack 0.022 cells (beatty.txt): residuals at 4800..4804 span 1.04 cells
  (cap - h_model (W+1): +0.61, +0.93, +0.25, +0.57, -0.11), i.e. just outside a pure-rounding band.
  So the cap is "linear + bounded lattice noise ~ +-0.55 cells", not an exact Beatty sequence. The
  out-of-sample predictions of sections 5-7 were line-plus-noise successes, not evidence of exactness, and
  the floor window [1.3627976, 1.3628655] is withdrawn as a bound.
* beta at fixed W (4800..4804): offsets vs the model (cells) 0.60, 1.79, 0.98, 1.16, 0.35; 4804 has no
  exact contact (min gap 40 lattice). Lattice scatter of beta*L at fixed W: ~0.5 cells rms, range 1.4.

## 9. W = 19200 attempt (failed, not a result)

* `run.py 19200 28800 data/w14400_h21600.q.2bit.xz 14400 21600 --margin 6900 --save`: 19200x28800 (quarter 9600x14400).
  21.5M negative start cells, 851208081375 topplings, odometer mean 6157.5, max 16102, cpu 11478 s; burning test FAIL (overshoot).
* The auto-retry at margin 9660 started 19:39 UTC. The container restarted before 00:11 UTC and the run was lost. No identity
  was saved, and no cap or beta is measured.
* Margin needed at 16800 (from 14400) was within 0.30 W; at 19200 (ratio 1.33 step from 14400) 0.36 W was not enough.
