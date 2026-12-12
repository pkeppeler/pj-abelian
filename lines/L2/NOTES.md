# L2 running log: seam geometry measurements

## One-page summary (final, after the sub-piece correction of sec. 10-11)

**Method.** Ford pieces are exact: U = quadratic + linear + a function periodic under Lambda = {v : A v in Z^2} (index q^2).
Fits have residual ~1e-8 (pieces.py). Defect lines split a piece region into sub-pieces whose linear parts differ by one
lattice unit, so a seam point must come from a P/Y sub-piece pair that **exactly touches** (|gap| < 1e-7). Several such pairs
can exist, 1-5 cells apart. This sets the real resolution: ~1e-4 to 7e-4 for q <= 2 at W = 7200, ~1e-3 at q ~ 10.

| claim | verdict | where |
|---|---|---|
| Ford pieces exact quadratic + Lambda-periodic | **verified** (all q <= 16 found) | 0 |
| Farey contact law, wall laws (c = 0, -1, -2) | consistent within lattice noise (residuals 1e-5 to 3e-4) | 3 |
| Centre S_xi(0) = 1/2, int S_eta = 1/2 | exact for the symmetric pairing; h^2 + beta^2 = 1/2 to ~1e-4 | 3 |
| beta = S_eta(0) | exact-contact 0.18866-0.18900 (W = 2000-7200), 0.18891 +- 0.00008 for 2400-7200; matches L1 to the cell. Earlier plateau 0.18864 **withdrawn** (wrong sub-pieces) | 10 |
| Baseline beta 0.188939 | **not excluded** by these data | 10 |
| Baseline tau = 1.7148 (interval shape) | **consistent**: at 7200 with the final pairing rule (sec. 12) theta_X[-1,0] = 0.63213 (model 0.63165), theta_Y = 0.36836 (0.36835), I_X/X = 1.7144 at c=0 and 1.7153 at c=-1 (tau 1.7148). The earlier "tau_X = 1.722, W-stable" was a pairing artefact: **withdrawn** | 2, 11, 12 |
| L7's thin intervals (spans 20-85 cells) | **unresolved**: theta there moves by up to 0.56 when the pairing changes; 3 of 43 stay outside [0,1] | 12 |
| Constant tau on other intervals | consistent within +-0.02-0.1 where measurable (k_a k_b <= 4) | 2 |
| Mediant split sigma(r) | consistent with all 48 seam points on [-1,0] at noise level (rms 0.003 / 0.005); q = 13-16 points within 0.0025 | 4, 8 |
| X/Y separation of the Farey law | consistent at ~1% (cannot test better) | 2 |
| S is a Minkowski ?-function | **no** (rms 0.18); gap ratios 0.71, 0.65, 0.63, 0.62, 0.59 follow the baseline sigma, which tends to 0.52 | 4 |
| 45-degree staircase at all scales | only asymptotically: off-diagonal chord share flat at 0.27 for Q = 5-9; contour diagonal directions enriched 2.4x | 4, 6 |
| Same-side and same-c creases straight (contact) | **yes** (hyperbola offset O(10) cells, not growing with L) | 5 |
| Cross P_a/Y_b (a != b) contact | **no** (offset ~ 5e-3 L, grows like L); finite-W cross adjacencies retreat as mediants get resolved (21 -> 6 shallow pairs, 4800 -> 7200) | 5, 9 |

**What these data cannot decide.** Anything at the 1e-3 level that depends on the integer-c seam points: beta to better than
~1e-4, and tau_X vs tau_Y on [-1,0]. Interval shapes with k_a k_b > ~4. Deciding these needs larger W, or a
convention-free observable such as the cap row count (L1's W = 14400 test).

**Caveat on sections 2-9.** Sections 2-9 were written with the old pairing (largest sub-piece of each Hessian class). Those seam
points carry 1-24 cell ambiguity (sec. 12), which matters only for the 1e-3-level claims (all now withdrawn or downgraded above).
seam_points.json keeps the old pairing, with a header note saying so. seam_points_exact.json holds W = 7200, q <= 8 with the final rule.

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

## 3. Task 2: seam points with errors, and the exact laws  [seam_points.json, task2.py, data/task2_report.txt]

* seam_points.json: 63 fractions at W = 7200 (54 also at 4800); err = max|S(7200) - S(4800)|: median by q:
  q=1 1.1e-4, 2 3.3e-4, 3 4.2e-4, 4 5.9e-4, 5 8.0e-4, 6-7 ~9e-4, 8-12 1.0-1.8e-3 (max 5.3e-3).
  The per-point error is lattice quantisation at the piece scale (pieces at q ~ 10 are ~20 cells across), not a smooth 1/L.
* Farey contact law, all 26 edges with k_a k_b <= 6, four widths: (LHS - RHS)/(k_a k_b) within +-3e-4 absolute,
  typically 1e-5 - 1e-4, sign random in W, versus |dS|^2 scales 4e-5 - 9e-2. Frequently one coordinate is exactly 0 at a
  given W (the two contact pieces touch exactly). Consistent with exact laws + lattice noise; no systematic violation.
* Wall laws at c = 0, -1, -2: residuals within +-75e-6 at all four W (one coordinate often exactly 0); no trend.
* Centre: S_xi(0) = 1/2 and int S_eta = -w_xi(0) = 1/2 hold **exactly** at every W (12 widths, 600 - 7200; symmetry plus
  exact piece fits). h^2 + beta^2 = 1/2 holds to +-3e-4 (W >= 720), +-1e-4 (W >= 2000).

### beta = S_eta(0) vs W (exact P0/Y0 fits, centre.py, data/centre_vs_W.json)

| W | 600 | 720 | 840 | 1000 | 1200 | 1440 | 1680 | 2000 | 2400 | 2880 | 4800 | 7200 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| beta | .187188 | .187933 | .187277 | .188312 | .187760 | .187717 | .188281 | .188656 | .188463 | .188650 | .188607 | .188654 |
| 2h | 1.36273 | 1.36338 | 1.36385 | 1.36364 | 1.36303 | 1.36364 | 1.36288 | 1.36282 | 1.36318 | 1.36307 | 1.36284 | 1.36301 |

* beta rises up to W ~ 2000 and then sits at 0.18861 - 0.18866 (2400 low at 0.18846). Not a clean 1/L law.
  Estimate: beta_inf = 0.18864, error +-0.0001 (conservative, allows a slow residual drift).
  Then 2 sqrt(1/2 - beta^2) = 1.36295 +- 0.00006, consistent with the cap fit 1.36294 and with 2h (1.3630 +- 0.0002).
* Baseline beta 0.188939 is 3.0e-4 above: excluded at ~3 sigma (conservative error), more with the plateau scatter (5e-5).
  (The brief's crease-based 0.18854 at 4800 is 7e-5 below this exact-fit value 0.188607.)

### Caveat on the [-1,0] theta_X deviation (consistency check, measured)
The interval means above come from the piece linear parts (m = -J dw/dc, a seam-theory relation). Integrating the measured seam
points directly (leaf intervals of F_Q, Q = 4..9, leaf shapes from the baseline theta; bracket = monotone leaf bounds) gives
mean X on [-1,0] = 0.56611 (4800, Q=8), 0.56665-0.56671 (7200, Q=8/9) vs 0.56714-0.56717 from w (stable over W).
Mean Y: 0.14995 vs 0.14942. The point-integrated mean moves toward the w value with W (gap 1.06e-3 at 4800, 0.49e-3 at 7200,
i.e. ~4 lattice cells: an O(1/L) effect). The baseline thX corresponds to mean X 0.56687. So the theta_X deviation on [-1,0]
(3e-4 in mean X) is the same size as the O(1/L) disagreement between the two estimates of the same mean. The w-based value
is W-stable and is the quantity the model uses (wall laws are written in int S = -J w), but I rate the tau_X = 1.722 finding
as **suggestive, not established**.

## 4. Task 4: ?-function structure  [task4.py, data/task4_report.txt]

* Approach to c = 0 from the left, D_n = S(0) - S(-1/n): for n >= 6 the X component is exactly -1/L (lattice zero), so the
  approach is pure Y = xi - eta motion; similarly S(-1+1/n) - S(-1) is pure X motion for n >= 6. Gap ratios D_Y(n)/D_Y(n-1):
  measured (7200 / 4800) 0.712/0.713, 0.654/0.652, 0.626/0.614, 0.617/0.633, 0.590/0.568 (n = 2..6), noise beyond;
  baseline 1 - sigma_Y(1/(n-1)): 0.7115, 0.6599, 0.6302, 0.6109, 0.5974. Approach to -1: sigma_X ratios 0.711, 0.659, 0.627,
  0.614, 0.592 vs baseline 0.7115, 0.6599, 0.6302, 0.6109, 0.5974. **Not Minkowski** (ratio 1/2 at every step); in the
  baseline the ratio tends to 1 - sigma_Y(0+) = sigma_X(inf) = 0.5200 slowly, so asymptotically geometric with rate ~0.52.
* Normalised coordinates Xhat, Yhat on [-1,0] vs ?(c+1): rms difference 0.18 (no). Vs the baseline mediant-split recursion
  (sigma(r) at tau = 1.7148): rms 0.0027 (Xhat), 0.0048 (Yhat) over 40 points q <= 12, which is the measurement noise
  (err/dX ~ 0.003-0.004). **The universal split rule sigma(r) reproduces every measured seam point within error.**
  (sigma is insensitive to tau: tau 1.722 changes sigma_X(1) by +0.0014, below the resolution.)
* Staircase (agentA chord statistic): length-weighted off-diagonal ratio 0.41, 0.41, 0.41, 0.27, 0.27, 0.27, 0.27, 0.28
  for Q = 2..9 (complete F_Q); share of chords purely diagonal within 2 err grows 0/2 -> 15/28. The baseline curve gives
  0.408 (Q=4), 0.271 (Q=8), 0.216 (12), 0.156 (30), 0.126 (60): the off-diagonal share decays only slowly, and the data agree
  with it where they exist. So the "45-degree staircase at all scales" holds in the sense that the median chord becomes
  diagonal (median ratio 0.12-0.17 at Q = 7-12; baseline 0.067 at 12, 0.006 at 60), not in the sense that every scale is
  already a staircase.

## 5. Task 1b: are creases straight?  [creases.py, data/creases_report.txt]

Two pieces with indefinite Hessian difference meet along two straight lines iff the difference vanishes at its critical point.
Otherwise the crease is a hyperbola with vertex offset d = sqrt(2|gap|/|lambda|). With exact pieces, d*L in lattice cells:
* Same-side Farey neighbours P_a-P_b (86 pairs) and Y_a-Y_b (86): median d*L 9 / 15 / 12 (W = 2880/4800/7200), erratic,
  no growth with L: **contact**, straight creases in the limit. Same c, P_c-Y_c (45): median 0 / 8 / 8.5: contact.
* Cross pairs P_a-Y_b and Y_a-P_b (Farey neighbours, 172 pairs): d*L grows exactly like L (e.g. P_{-1}-Y_0: 177, 294, 443;
  ratios 1.66, 1.50 = L ratios). Median d/L = 5e-3. **No contact**: a P_a / Y_b crease, where such pieces are adjacent,
  is a genuine hyperbola arc, not a straight segment. (Consistent with the brief's 'extra cross-seam contact: refuted'.)

## 6. Task 1a: P/Y boundary contour, chord angles  [contour.py, data/contour_report.txt, data/contour_stats.json]

Zero contour of Gaussian-smoothed (dxx - dyy) in the seam window xi in [0.19, 0.52], eta in [0.12, 0.26] (c in [-1, 0]),
smoothing and chord lengths in units of L so that W = 4800 and 7200 compare at equal physical scales.
* Contour length converges once smoothing >= 0.002 L: 0.420 / 0.394 L (4800), 0.418 / 0.394 L (7200).
* Share of chords within 7.5 deg of +-45 deg (uniform: 0.167), smoothing 0.002 L, chord 0.002 / 0.004 / 0.008 / 0.016 / 0.032 L:
  4800: 0.38 0.40 0.41 0.36 0.33; 7200: 0.41 0.40 0.47 0.32 0.25 (n = 208 ... 12 chords). Axis-parallel share 0.06-0.17.
* Reading: a 2.4x enrichment of diagonal directions at every resolvable scale, the same at both widths, but far from a pure
  staircase (share 1). Matches the seam-point chord statistic (section 4) and the baseline curve, whose off-diagonal share
  decays only slowly with depth. The large-scale chords (>= 0.016 L, the q <= 3 structure) are mixed-direction.

## 7. Baseline vs data at integer c (all W-stable quantities)  [baseline_vs_data.py, data/baseline_vs_data.txt]

| c | qty | baseline | 2880 | 4800 | 7200 |
|---|---|---|---|---|---|
| 0 | S_eta (beta) | 0.188939 | 0.188650 | 0.188607 | 0.188654 |
| 0 | int S_xi (h) | 0.681397 | 0.681534 | 0.681421 | 0.681503 |
| 0 | rho | 0.107151 | 0.107244 | 0.107209 | 0.107223 |
| -1 | S_xi | 0.206612 | 0.206699 | 0.206519 | 0.206569 |
| -1 | S_eta | 0.151609 | 0.151163 | 0.151323 | 0.151437 |
| -1 | int S_xi / int S_eta | 0.323177 / 0.291102 | 0.323325 / 0.291045 | 0.323162 / 0.291085 | 0.323219 / 0.291140 |
| -2 | S_xi | 0.097993 | 0.097362 | 0.097376 | 0.097973 |
| -2 | S_eta | 0.088267 | 0.087643 | 0.087794 | 0.087974 |

* The baseline's S_eta is above every measured value at all three integer points (by 2.9e-4, 1.7e-4, 2.9e-4 at 7200).
  The integrals (int S, rho) and S_xi agree to ~1e-4, which is within the scatter. So the baseline's error is concentrated in
  the eta coordinate of the integer seam points (X too high, Y too low by the same amount), not in the moments.

## 8. Extra seam points q = 13-16 at 7200  [data/seam_W7200_q13_16.json, merged into seam_points.json, 71 points]
8 found (-2/13, -11/13, -3/14, -5/14, -9/14, -11/14, -4/15, -11/15). Distance to the baseline split-rule curve:
0.0002-0.0025 (max-norm). This is consistent with the expected error at q ~ 14 (~1.5e-3, no second width).

## 9. Cross P_a/Y_b adjacency: real or a resolution artifact?  [labelmap.py, adjacency.py, data/adjacency_W*.{json,txt}]
All exact Ford pieces painted (4800: q <= 8, 82 pieces; 7200: q <= 13, 143 pieces). Pieces within 3 cells count as adjacent.
* Cross adjacencies P_c|Y_c (same c, straight 45-degree creases through S(c)): 23 pairs at 4800, 46 at 7200.
* Cross P_a|Y_b with a != b: 30 at 4800, 63 at 7200. **Pairs with both q <= 7: 21 at 4800 -> 6 at 7200.** Most shallow ones
  vanish once the mediants are resolved (e.g. P-1/6|Y-1/7 (160 cells) is replaced by P-1/7|Y-2/13 and Y-1/7|P-2/13).
  The survivors are in the c < -1 level (P-11/6|Y-13/7, P/Y-7/5|-10/7, ...), where pieces are smaller by lambda ~ 0.52 and
  therefore less resolved.
* Reading (conjectural): the P/Y interface is P_c|Y_c straight creases plus a cross crease at the resolution limit, which
  moves deeper as W grows. Consistent with "no cross contact" (section 5). Not proven at this resolution.

## 10. CORRECTION: sub-piece pairing (prompted by L1, lines/L1/NOTES.md sec. 3)

Single-row lattice defect lines split the P0 and Y0 regions into sub-pieces whose linear parts differ by one lattice unit.
centre.py and the first seam_measure.py took the **largest** component of each Hessian class. At c = 0 that pair does not
touch: gap*L^2 = +11 (2880), -109 (4800), +939 (7200). I had read these gaps as lattice noise; that was wrong. Listing every
P0/Y0 sub-piece pair (12 largest components each, >= 50 cells; centre_subpieces.py, data/centre_subpieces.txt), the
exactly touching pairs (|gap| < 1e-7) are:

| W | contact (X, Y) lattice | beta exact contact | beta, largest components (old) | shift (cells) |
|---|---|---|---|---|
| 2000 | (1000.5, 377.5) | 0.188656 | 0.188656 | 0 |
| 2400 | (1202.5, 453.5) and (1198.5, 453.5) | 0.188880 | 0.188463 | +1 |
| 2880 | (1446.5, 544.5), P sub-piece of 52 cells | 0.188997 | 0.188650 | +1 |
| 4800 | (2400.5, 906.5) | 0.188815 | 0.188607 | +1 |
| 7200 | (3601.5, 1360.5) and (3599.5, 1360.5) | 0.188932 | 0.188654 | +2 |

These shifts match L1's table to the cell. Exact contacts are not unique: at 2400 and 7200 two P sub-pieces touch the same Y
sub-piece, at X offsets of +-1 cell from the centre column, with the same beta. Exact-contact beta over 2400-7200 is
0.18891 +- 0.00008, consistent with the baseline 0.188939. **The plateau 0.18864 and the "baseline excluded at 3 sigma"
claim are withdrawn.** The beta measurement carries a convention/lattice ambiguity of about 1-2 cells at these widths.

## 11. theta_X decomposition on [-1,0], both pairings (theta_dec.py)

Columns: W, X(-1), X(0), m_X (from w), theta_X, I_X/X(0), I_X/X(-1), (m_X - 0.56687)(W+1).
OLD (largest components): 2400 .357351 .688463 .566847 .63270 1.71627 1.72028 -0.05 | 2880 .357862 .688650 .567164 .63274
1.71573 1.71678 +0.85 | 4800 .357842 .688607 .567174 .63287 1.71567 1.71653 +1.46 | 7200 .358006 .688654 .567143 .63251 1.71567 1.71606 +1.97.
NEW (exact contact): 2400 .357768 .689713 .567264 .63112 1.71256 1.71595 +0.95 | 2880 .357862 .691079 .567164 .62813 1.70919
1.71581 +0.85 | 4800 .357842 .688815 .567174 .63247 1.71515 1.71653 +1.46 | 7200 .359395 .689071 .567282 .63058 1.71443 1.70866 +2.97.
Model: X(0) .688939, theta_X .631650, tau 1.714806.
The excess lived in the endpoints: the old convention put X(0) 1-2 cells low in a consistent way. At 7200, c = -1: the
largest pair has gap*L^2 = 13, and the exact contact (2237/1522-cell fragments) sits 5 cells away. With exact contacts,
theta_X and I_X/X scatter by +-0.002-0.004 around the model values.

## 12. Exact-contact seam points at W = 7200, q <= 8  [seam_points_exact.json, data/seam_W7200_exact.json, data/exact_report.txt]

The final pairing rule has three conditions:
* Consider sub-pieces with >= max(100, 3q^2+20) cells, from the 6 largest anchor components per Hessian class.
* Keep only P/Y pairs whose contact point lies within 3 cells of both pieces' bounding boxes.
* Among exactly touching pairs (|gap|*L^2 < 1e-3), take the one whose smaller piece is largest.
Two earlier rules failed. "Smallest |gap|" is arbitrary between exact pairs (gaps ~1e-10): it picked fragment pairs 33-48 cells
away for -2/5 and -1/5. Without the locality check, the contact point can lie away from both pieces.
* **Contact multiplicity > 1 for 35 of 41 points** (up to 8 exactly touching pairs). An exact contact is generic, not unique.
* Shift vs the old seam_points.json: median 2 cells, 24 of 41 shifted >= 1 cell, max 24 (-5/8), 20 (-1/7), 15 (-3/4, -1/8),
  12 (-11/6). So a seam point at finite W is defined only up to a few cells, and up to ~20 cells for some q = 4-8.
* [-1,0] at 7200: theta_X = 0.63213 (model 0.631650), theta_Y = 0.36836 (0.368350), I_X/X = 1.71443 (c=0), 1.71528 (c=-1),
  tau = 1.714806; X(0) = 0.689071, X(-1) = 0.358006. Agreement to 5e-4 in theta_X and 5e-4 in I_X/X. beta(7200) = 0.188932.
* L7's thin intervals (43 X/Y intervals with spans 20-85 cells at 7200, all with both ends at q <= 8): old / exact theta differ
  by up to 0.56 (e.g. [-1/7,-1/8] Y: 0.111 -> 0.671, model 0.338; [-2/3,-5/8] Y: 0.000 -> 0.429, model 0.179).
  With the exact rule, 3 remain outside [0,1]: [-15/8,-13/7] X 1.21 (span 33 cells), [-11/6,-9/5] Y 1.50 (20 cells),
  [-9/7,-5/4] X 1.00 (21 cells). A few-cell endpoint ambiguity on a 20-80 cell span gives theta errors of 0.1-0.5.
  **Verdict: unresolved, dominated by the pairing ambiguity. Not evidence against the model.**
