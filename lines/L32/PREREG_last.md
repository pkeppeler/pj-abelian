# L32 pre-registration: (1) H_least for the |P| = 2 phase choice, (2) boundary-layer scope

Written and committed before `excess_cmp.py` and `boundary_scope.py` are run.

## (1) H_least: is the realized (majority) phase the lower one?

Setting: each |P| = 2 Hessian (all twins; 11 / 13 / 15 at 3001 / 4800 / 7801), one beta class (representative beta from
`construct.phases`), gamma over the thresholds; each gamma gives the least solution u_gamma = Q_gamma + w_gamma,
Q_gamma = q_A + beta.x + gamma, and a pattern class (majority = realized, minority; `twin_phases.py`).

Normalization (fixed now). Raw u_gamma is ordered trivially by gamma (monotone in gamma, u_{gamma+1} = u_gamma + 1),
and mean-zero periodic parts cannot be ordered pointwise. So two normalizations with the same affine part are used:
- N1, excess over the obstacle: e_gamma = u_gamma - Q_gamma = w_gamma (periodic, >= 0).
- N2, same beta and affine part, gamma in [0, 1): n_gamma = u_gamma - (q_A + beta.x) = gamma + w_gamma.

Comparison: for every pair (gamma in the majority class, gamma' in the minority class), on all torus points:
"maj <= min" (pointwise <=, not equal), "min <= maj", "equal", or "incomparable". Per Hessian, H_least holds in a
normalization iff every pair is "maj <= min".

Outcomes (per width):
- H_least: all Hessians satisfy it (in N1, in N2, reported separately).
- Reverse: all pairs "min <= maj".
- Incomparable: otherwise. Reported as such, with the counts; no summary statistic is chosen after seeing the data.
- The only summary statistic, fixed now as secondary: mean of e_gamma over the torus, averaged over the class's gammas;
  "maj mean < min mean" per Hessian. Reported, not used for the verdict.
Rule read off 3001 (whichever outcome holds there, per normalization); held out at 4800 and 7801.

Gates:
- (C) comparator control: for consecutive gammas gamma < gamma' (any class), n_gamma <= n_gamma' must hold pointwise
  (monotonicity of least solutions in the obstacle), on 100% of the checked pairs.
- (N) non-vacuity: per width, at least one majority-minority pair must be comparable (not "incomparable") in a
  normalization for an H_least or Reverse verdict in that normalization; otherwise that verdict is "undecided".

## (2) Boundary-layer scope

For every tangency patch at 4800 and 7801 (38 and 102 patches), and, as a comparison class, the 10 largest circle
patches at each width: U* from L29 `common29.load_identity(W)` (read-only); Omega = owned cells; dist = taxicab
distance to the nearest unowned cell; deep = dist >= 4. The best phase / symmetry / translation of P(A) (fewest
Laplacian mismatches on cells with dist >= 2), u'' = its transported periodic least solution plus the exact harmonic
quadratic + affine fit on the deep cells (as in `local_fail7801.py`; if the fit is not exact, the patch is reported as
"not constructible").

Reported per patch: number of Omega cells with U* - u'' != 0, their dist profile and sign, max |U* - u''|. Counts:
patches with any nonzero difference; with nonzero only at dist 1 (invisible to the Laplacian test T); with nonzero at
dist >= 2 (T-visible).

Outcomes, fixed now:
- G "generic layer": at least half of the tangency patches at a width have U* - u'' != 0 on some Omega cell. Then the
  2 failures are the cases where the layer reaches dist >= 2.
- S "special": fewer than half. Then the layer is not generic, and the 2 failures are special.
- Reported separately for circles (comparison, no verdict).

Gates:
- (C) the 2 known failures (ids 936, 916 at 7801) must show nonzero differences at dist >= 2.
- (M) mutant: for the 5 largest tangency patches per width, transporting the best phase with a non-matching translation
  must make the deep-cell fit fail (not exact). Shows the fit can fail, so "exact" is not vacuous.
