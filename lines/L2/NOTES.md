# L2 running log: seam geometry measurements

Conventions as in docs/brief.md: X = col+1, Y = row+1 lattice coordinates, xi = X/L, eta = Y/L, L = W+1, u = U/L^2.
Seam coordinates used in the baseline model: X = xi + eta, Y = xi - eta (context makes clear which X).

## 0. Method: exact Ford-piece fits (new, replaces the box-filter + least-squares fits of legacy/agentA)

* A Ford piece at c = p/q has Hessian A = (1+1/q^2, 1, p/q) (P side) or (1, 1+1/q^2, p/q) (Y side).
  Its integer potential is U = quadratic + linear + periodic, and the periodic part is periodic under the lattice
  Lambda = {v in Z^2 : A v in Z^2} = {(q k, v) : k = -p v mod q} (P side; transposed for Y), index q^2.
  The legacy fits used square boxes / no periodic term, so the periodic part (amplitude 0.6 - 2 lattice units) biased the
  linear parts; S = -q^2 (gP - gY) amplifies that bias by q^2 (~2e-3 at q = 12, W = 7200).
* Detection: q x q box sums of the integer second differences equal q^2 * Hessian exactly (a q x q box is a full residue
  system of Z^2/Lambda). Fit: linear part + one free value per residue class (q^2 classes), exact 2x2 normal equations
  after eliminating class means. Pieces are grown to all connected cells where U equals the fitted formula (|res| < 1e-3).
* Result: every accepted piece fits U **exactly** (max residual 1e-7 to 1e-9 in U units ~ 1e6-1e7, i.e. float rounding).
  So the linear parts and constants of the pieces at a given W carry no fitting error; the only error in S(c) is the finite-size
  error, estimated from W = 2400, 2880, 4800, 7200.
* Constant of a piece = constant + mean of the periodic part (continuum convention).

## 1. Seam points (first pass, q <= 12 on [-2, 0])  [data/seam_W{2400,2880,4800,7200}.json]

* Found (both P and Y piece exact): W=7200 ~70 fractions (q <= 12 mostly complete on [-1,0]), 4800 55, 2880 46, 2400 40.
* **The seam point at finite W is quantised at the lattice scale.** Because the fits are exact, S(c) at a given W is a
  lattice-determined number; its distance to the continuum value is O(1/L) and erratic in W (not a smooth 1/L law):
  e.g. S(-2) eta: 0.08779 (4800), 0.08797 (7200). Error per point ~1e-4 (7200) to 5e-4. So the |W7200 - W4800|
  difference (and the spread over 2400..7200) is the honest error, and ratios of small differences (dX, dY < 1e-2) are noise.
* Contact gap P(S) - Y(S): |gap| * L^2 = 0 .. 939 U-units, erratic in W (c = 0: 108, 11, -109, 939). No trend -> lattice-scale.

## 2. Task 3: baseline (shoot.py) interval-shape assumptions vs data  [task3.py, data/task3_table.txt, data/task3_intervals.json]

Definitions per Farey interval [a,b], r = k_b/k_a: m = mean of S over [a,b] in c (from linear parts of q_c: m = -J(w_b - w_a)/(b-a)),
theta = (m - S(a))/(S(b) - S(a)) per coordinate X = xi+eta, Y = xi-eta; implied tau_X = r thX/(1-thX), tau_Y = (1-thY)/(r thY);
sigma = (S(mu) - S(a))/(S(b) - S(a)) at the mediant. Baseline: tau = 1.7148059 for every interval and both coordinates,
sigma(r) from its split equations. Note: with constant tau the split equations close **exactly for every r** (second-moment
residual 1e-16 for r = 1/4..4, baseline.py), i.e. constant tau is a self-consistent fixed point of the recursion; the open
question is only whether the seam realises it.

Values at W = 2400 / 2880 / 4800 / 7200 (spread = error):

| interval | qty | 2400 | 2880 | 4800 | 7200 | baseline |
|---|---|---|---|---|---|---|
| [-1,0] r=1 | thX | 0.6327 | 0.6327 | 0.6329 | 0.6325 | 0.63165 |
| | thY | 0.3675 | 0.3664 | 0.3675 | 0.3680 | 0.36835 |
| | sigX | 0.7057 | 0.7072 | 0.7103 | 0.7110 | 0.7115 |
| | sigY | 0.2927 | 0.2917 | 0.2870 | 0.2883 | 0.2885 |
| [-1,-1/2] r=2 | thX | 0.4688 | 0.4688 | 0.4645 | 0.4625 | 0.4616 |
| | thY | 0.2222 | 0.2186 | 0.2238 | 0.2256 | 0.2258 |
| | sigX | 0.6595 | 0.6647 | 0.6569 | 0.6586 | 0.6599 |
| | sigY | 0.2556 | 0.2512 | 0.2521 | 0.2500 | 0.2453 |
| [-1/2,0] r=1/2 | thX | 0.7778 | 0.7742 | 0.7783 | 0.7791 | 0.7742 |
| | thY | 0.5333 | 0.5326 | 0.5382 | 0.5377 | 0.5384 |
| | sigX | 0.7479 | 0.7455 | 0.7609 | 0.7573 | 0.7547 |
| | sigY | 0.3448 | 0.3391 | 0.3478 | 0.3458 | 0.3401 |
| [-2,-1] r=1 | thX | 0.6416 | 0.6345 | 0.6333 | 0.6344 | 0.6316 |
| | thY | 0.3784 | 0.3712 | 0.3744 | 0.3600 | 0.3684 |
| [-1,-2/3] r=3 | thX | 0.3676 | 0.3638 | 0.3684 | 0.3650 | 0.3637 |
| [-1/2,-1/3] r=3/2 | thX | 0.5371 | 0.5385 | 0.5371 | 0.5336 | 0.5334 |
| [-2/3,-3/5] r=5/3 | thX | 0.5357 | 0.5210 | 0.5263 | 0.5324 | 0.5071 |

Implied tau (7200, error from spread): [-1,0]: tau_X = **1.722 (1.721-1.725)**, tau_Y = 1.717 +- 0.005;
[-1,-1/2]: 1.72 / 1.72; [-1/2,0]: 1.76 +- 0.02 / 1.72; [-1,-2/3]: 1.73 / 1.68 +- 0.1; [-1/2,-1/3]: 1.72 / 1.77 +- 0.1.
Intervals with q_a q_b >= 6 have dX or dY of order 1e-3 and thetas are noise (table in data/task3_table.txt).

Separation ansatz (the baseline applies the Farey law to X and Y separately, f(X) = 2 k_a k_b Var X, f(Y) = -2 k_a k_b Var Y; only
their sum is the exact law): residual E_X = (VarX_sep - VarY_sep)/4 - Cov is 1e-5 vs Cov ~1.5e-3 on the four best intervals,
sign random over W: consistent with separation at the ~1% level (cannot test better: Cov itself scatters 1-3% over W).

Verdict (measured):
* tau constant: consistent within noise (+-0.02-0.1) on all intervals that can be measured, **except** [-1,0], where
  tau_X = 1.722 +- 0.002 differs from 1.7148 at ~3.5 sigma (thX = 0.6326 +- 0.0002 vs 0.63165, stable over four widths);
  tau_Y on [-1,0] = 1.717 +- 0.005 is consistent. So X and Y shapes are not obviously governed by one tau.
* sigma(r): agrees with the baseline at the 0.002-0.01 level on [-1,0], [-1,-1/2], [-1,-2/3]; [-1/2,0] sigma_X, sigma_Y sit
  0.003-0.008 above (1-2 sigma). Not decisive.
* Sensitivity (baseline machinery, not a prediction): replacing tau_X by the measured 1.722 in shoot.py's unit-interval
  moments (tau_Y kept) moves beta 0.188939 -> 0.188671 and the ratio 1.362794 -> 1.362943; tau_X 1.719 / 1.725 give
  ratio 1.362881 / 1.363005. d(ratio)/d(tau_X) ~ +0.02. The measured beta at 7200 is S_eta(0) = 0.188654 (4800: 0.188607).
  So the baseline's 1.5 sigma miss is of the size produced by the one shape number the data contradict. This is a plug-in of
  a measured number, not a derivation.
