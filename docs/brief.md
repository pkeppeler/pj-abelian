# Research brief: where does the sandpile identity switch shape?

Shared context for every research line. Read it fully before working. Rules at the bottom are binding.

## 1. Problem

Abelian sandpile on a W x H grid of the square lattice, sink = the outer boundary (every boundary cell
loses grains over its missing edges). Its identity element e (the recurrent configuration equivalent to 0)
has a striking shape:

* Square grids: a central square of 2s inside a structured frame.
* Taller grids: the central square narrows into a **pillar**, vanishes, and reappears as a **full-width band**
  of 2s. From then on the top and bottom **caps freeze** (identical for every taller H).
* The switch happens at **H/W = 1.36285 +/- 0.00011** (linear fit of caps; earlier quoted as 1.3629 +/- 0.0001).

**Goal: derive this number from first principles (an exact equation or construction), not fit it.**

## 2. Conventions

* Arrays (H, W), row 0 = top. Discrete Laplacian Lap(U)(x) = sum of the 4 neighbours - 4U(x), sink value 0.
* Potential: e = Lap(U), U integer, U = 0 on the sink, U <= 0. U is the **pointwise minimal** integer function
  with Lap(U) <= 3 (proof: if V is admissible and M = min(U, V) != U, the top level set of U - M is a forbidden
  subconfiguration of e, contradicting recurrence).
* Continuum: xi = x/(W+1) from the left wall, eta = y/(W+1) down from the top wall, u = U/(W+1)^2.
* Hessian triple (a, b, c) = (dxx, dyy, dxy) of a quadratic patch. Map to the plane: centre (a - b, 2c),
  radius a + b - 2 (Levine-Pegden-Smart). Patches of the identity are circles of the **Apollonian band
  packing** between the lines x = 0 and x = 2 (79% of cells exact on 4800 x 7200; curvatures 1, 4, 9, 12 seen).
  * square / pillar piece (1,1,0) = the point (0,0); band piece (2,0,0) = the point (2,0), U = x(x - W - 1);
  * P_n = (2,1,-n) (unit circle at (1, -2n)), Y_n = (1,2,-n) (unit circle at (-1, -2n));
  * Ford pieces at c = p/q: P-side (1 + 1/q^2, 1, p/q), Y-side (1, 1 + 1/q^2, p/q).
* Two quadratic pieces whose Hessians differ by an indefinite matrix meet along two straight lines through
  their contact point (the critical point of the difference, where the difference vanishes: "gap = 0").

## 3. Established facts (verified, see FINDINGS.md for provenance)

1. **Caps** (rows above the central band, H/W = 1.5): 150:103, 200:137, 240:164, 300:205, 360:246, 420:287,
   500:342, 600:410, 720:492, 840:573, 1000:682, 1200:819, 1440:982, 1680:1146, 2000:1364, 2400:1636,
   2880:1963, 4800:3272, 7200:4907. Linear fit (W >= 840, 10 caps): cap = 0.681425 W + 0.86, slope +/- 0.000055,
   i.e. ratio 1.36285 +/- 0.00011 (rms residual 0.33 cells). [Corrected 2026-12-12: the earlier
   '0.68147 W + 0.77, 1.3629 +/- 0.0001' is not supported by these caps.] Widths 300-720 sit on 41/60
   (exactly when 60 | W): a finite-size plateau, not the limit. Switch ratio = 2 * cap / W in the limit.
2. **Not** 41/30, **not** (1 + sqrt 3)/2. Do not propose closed forms by matching digits.
3. **Obstacle (Le Borgne-Rossin 2002)**: Id = stab(w) with w = 2 everywhere plus end-row loads
   j(W + 1 - j). Hence U_id = band + v with odometer v >= 0, i.e. **U_id >= x(x - W - 1)** everywhere.
   This is why the strip solution 1.5 x(x - W - 1) (Lap = 3) never appears on finite rectangles.
   Cap problem: v minimal >= 0 with Hessian in Gamma_LPS - (2,0,0), v = x(1-x) on the top wall,
   0 on the side walls; cap = height of supp v.
4. **Centre column**: Y0 (1,2,0) on top down to eta = beta, P0 (2,1,0) from beta to y0, band below.
   C^1 matching with v(0) = 1/4 gives **y0^2 + beta^2 = 1/2**, so switch = 2 sqrt(1/2 - beta^2).
   Measured beta (centre crease): 0.18750 (W=1200), 0.18833 (2400), 0.18854 (4800). The whole problem
   reduces to beta = S_eta(0).
5. **Pillar regime** (W = 1200): pillar width 500 (H/W = 1), 362 (1.1), 272 (1.1667), 178 (1.2333),
   86 (1.3), 40 (1.3333), 18 (1.35), 8 (1.3567), 4 (1.36), gone at 1.3633, band (2 rows) at 1.3667.
   Height 500, 690, 814, 940, 1066, 1128, 1160, 1172, 1178. Width shrinks ~1.15 cols per extra row,
   height grows ~1.57 rows per row, **linearly from H/W = 1 on**. Central square at H = W has side
   ~0.4167 W (W = 600, 1200). Linear extrapolation of the width hits 0 near H/W ~ 1.362.
6. **Seam theory (conjectural)**: inside the cap, side-wall pieces (P family) meet top-wall pieces
   (Y family) along a seam S(c), c in (-inf, 0] (c = cross curvature dxy). Everything else is locally rigid.
   * q_c = quadratic with Hessian (1,1,c) touching u at S(c); its linear part is -J int S, constant
     int S_xi S_eta, integrals from the corner (J swaps coordinates).
   * Ford piece p/q: q_c + (xi - S_xi)^2 / 2q^2 (P side), q_c + (eta - S_eta)^2 / 2q^2 (Y side).
     18 Farey contacts + 6 wall touches hold to 7e-5 on the data.
   * Exact system: for Farey neighbours a < b with denominators k_a, k_b,
     k_b^2 (m - S(a))^2 - k_a^2 (m - S(b))^2 = 2 k_a k_b Cov, per coordinate (m = mean of S on [a, b],
     Cov = covariance of its two coordinates on [a, b]).
   * Walls at each integer c: int S_xi S_eta = 1/2((int S_xi)^2 - S_xi^2) = 1/2((int S_eta)^2 - S_eta^2).
   * Centre: S_xi(0) = 1/2, int S_eta = 1/2. At c = 0 this gives h^2 + beta^2 = 1/2.
   * Corner is self-similar: u -> lambda^-2 u(lambda x) - xi eta per unit of c, lambda = 0.519 +/- 0.003;
     cross curvature ~1.5 ln(1/r); P/Y asymmetry 18% -> 0.4% over five levels.
   * S looks like a Minkowski ?-function (lingers at simple fractions; gap to 0 halves: 0.139, 0.071, 0.040).
   * Local rules do not close (5 unknowns vs 4 equations per fraction); the leftover is fixed only by
     the envelope dv = H(c) dS in the limit.
7. **Refuted / failed (do not redo)**: fixed tip angles; right-angle rule; extra cross-seam contact;
   1/3-Bezier seam arches (miss 0.02-0.03); free Bezier (0.0036, ~30x noise); LB-R parabola;
   seam on an LPS triangle boundary; chord-mean rule. Least-squares mesh solves of the seam system drift
   (beta 0.238 -> 0.200, 0.244 -> 0.208 under refinement; one 0.195 was an early-stop artefact).
   Diagnosis: overdetermined laws + biased mesh closures; needed: a closure consistent with the singular
   structure, with walls / centre / additivity as hard constraints.
8. **Near miss to scrutinise**: `legacy/agentB_unfinished/shoot.py` (constant shape parameter
   tau = 1.7148059167 for every Farey interval, universal mediant split sigma(r)) gives
   beta = 0.188939, ratio 1.362794, S(-1) = (0.20661, 0.15161) vs measured (0.20652, 0.15132), 11 seam
   points within 0.0024 (worst at c = -1/4). Update (L3): tau is exactly the real root of
   2t^3 - t^2 - 3t - 2, constant tau solves the exact Farey laws for every r, and it is linearly forced;
   but the X/Y 'separation' of the sum law is an extra assumption. The ratio 1.362794 is within 0.5 sigma
   of the corrected cap fit. Serious candidate; the remaining steps (corner, walls, centre) are being audited.

## 3b. Current candidate (2026-12-12)

The seam system has an exact, numerically unique solution: ratio = real root of 13x^3 + 23x^2 - 21x - 47
= 1.362794 (tau, lambda, mu, beta in closed form; see FINDINGS.md). Status: derived from the seam
system; the seam system itself and uniqueness are not yet proved. Measurement (28 verified widths to 14400, L1):
cap ratio 1.362831 +- 0.000052 (linear) / 1.362782 +- 0.000071 (+1/W), beta 0.188940 +- 0.00006 (+1/W); the
pre-registered cap at W = 14400 (model 9813, alternative 9814) came out 9813.

## 4. Repository map

* `solver/`: `fastid` (identity from an integer potential guess, rigorously verified), `brute`
  (W^4 reference), `verify` (burning test of a stored configuration). `make -C solver`.
* `sandpile/core.py`: DST Poisson solve, exact integer potential, loaders (.raw, .2bit.xz), cap and
  centre-block measurement. `sandpile/identity.py`: brute / from-coarse pipelines (python -m sandpile.identity).
* `data/identities/`: verified identities: `w4800_h7200.2bit.xz`, `w7200_h10800.2bit.xz`,
  `small_identities_raw.tar.xz` (55 grids incl. pinch sweeps at W = 300, 600, 1200, 2400). Index in
  `data/identities/INDEX.md`. Load with `sandpile.core.load(path, W, H)`.
* `legacy/`: the earlier chat's code and data, verbatim (paths inside point to the old machine:
  `/home/claude` and `big/`). Seam/Ford fits: `legacy/data/seam_*.json`, `legacy/data/ford_seam.json`
  ([c, S, v, u(S)] for q <= 4, W = 4800), `legacy/agentA/ford8_7200_q12.json` and `ford_all_7200.json`
  (52 seam points to q = 12 at W = 7200, with fitted P/Y pieces).
* Fast pipeline: identity at W/2 -> bilinear density -> exact Poisson solve at W -> subtract the
  correction learned at the previous doubling and a margin -> topple -> verify. 4800 x 7200 ~10 min,
  7200 x 10800 ~21 min on 2 cores. Margin grows with W; rejected guesses are detected by the burning test.

## 5. Literature (short)

Le Borgne-Rossin 2002 (split for p >= sqrt2 q, caps in [q/2, q/sqrt2], ~0.68q, flip unexplained);
Marguin 1997 thesis (band for p/q > 1.369); Levine-Pegden-Smart, Annals 2017 + arXiv 1208.4839
(Apollonian structure, tips along medians, 1/3-Bezier curves; a closed form for one Apollonian curve
left open); Melchionna arXiv 2007.05792 (ellipses); Paoletti thesis (exact only for a directed variant);
Caracciolo-Paoletti-Sportiello (O(r) bounds, too weak); Kalinin-Shkolnikov (other regime).

## 6. Rules (binding)

* Verify numerically before stating anything. Separate measured / derived / conjectured explicitly.
* **No numerology**: never propose a constant because its digits match. Earlier guesses 41/30 and
  (1 + sqrt3)/2 were wrong. A derivation must produce the number, not be tuned to it.
* Report failures plainly, with the numbers. A clean negative result is a deliverable.
* Do not call early-stopped or loose-tolerance fits predictions. State tolerances and convergence.
* An identity is only "verified" if it passed the burning test and came from Lap(integer U).
* Keep outputs small in git: summaries, JSON/CSV tables, scripts, small PNGs. No raw arrays > 5 MB
  (compress identities with `sandpile.core.save_2bit_xz`).
