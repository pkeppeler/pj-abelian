# L3 summary (one page)

**Question.** Does the exact seam system (brief 3.6: per Farey pair the P-side and Y-side contact laws, plus walls, centre, corner)
determine beta without the legacy constant-tau ansatz?

**Answer.** Yes, as far as tested numerically: the unseparated system lands on the constant-tau tree and
**beta = 0.188939231201 = (1 + 2tau - tau^2)/(2(1 + tau^2))**, ratio 1.36279413987, lambda = 0.5199592250, where tau is the real
root of 2t^3 - t^2 - 3t - 2 (1.714805916734).

1. **What recur.py assumed [derived].** In X = xi+eta, Y = xi-eta the two exact laws per Farey pair are equivalent to
   a cross law and a sum law. th(r,t,s) parametrises the per-coordinate law, a shared t is exactly the cross law, and split_eqs is
   additivity. The legacy "separation" (separate X and Y laws) is extra: it involves int(xi^2+eta^2), which no piece formula
   contains, so no contact or wall condition can imply it. Without it there is 1 free parameter per split.
2. **Constant tau [derived].** It is an exact solution of the unseparated system for every interval ratio r and aspect ratio rho
   (sympy: e2 is proportional to 2t^3 - t^2 - 3t - 2), with closed-form splits sigma_X, sigma_Y. Linearisation:
   dt_parent = 0.0919409 (dt_L + dt_R) for all r and rho, so it is locally the unique bounded solution. The free parameter is fixed by
   existence of the infinite tree, not by a new law.
3. **Free-t solver [numerical].** `seam_solver.py`: t free on every node of depth-d Farey trees, arbitrary leaf closure, exact node
   relation solved bottom-up, walls/centre/corner hard. Known-answer tests pass (`tests.py`). For leaf closures t = 0.8 ... 10 and
   random, beta converges geometrically (x0.184 per level) to the value above. Spread at d = 10 is |d beta| <= 4e-9 and
   |d lambda| <= 1e-9 (final_spread.txt). Starts t = 1.3, tau, 2.5 and corner depth N = 20..60 agree to 1e-12. **No run landed on a non-tau solution:
   no beta differs from the closed form by more than 4e-9, and that residual is closure error decaying with d.** Box-image test: any
   solution with node t in [0.5, 20] has t = tau (root deviation 0.32 -> 7e-5 over d = 1..6). This is evidence, not a proof. It is
   consistent with L3c's finding of discrete second roots only at near-degenerate rho ~ 1 nodes with effect < 1e-8. My bottom-up
   solver uses nearest-root continuation and never selected them.
4. **Data [measured].** Caps follow h(W+1) + O(1) (residuals -0.10..0.64, no trend; the brief's 1.3629 fit was not reproducible).
   Beta measurements sit a constant 1.5-2.5 cells below the model (O(1/W)). Per-interval t drifts toward tau with W, and the cross law
   holds to 0.3%.
5. **Not derived by L3.** The wall laws (hold in the data to 2.5e-5), the centre conditions, and completeness of the local system.

Files: `seam_solver.py`, `tests.py` (+`tests_output.txt`), `run_convergence.py` (`convergence.txt`), `run_robust.py`
(`robust.txt`), `adversarial.py`/`adv_wide.py` (`adv_*.txt`), `node_lin.py`, `sym1.py`, `sym2.py`, `upmap.py`, `greedy.py`,
`measure_t.py`, `compare_B.py`, `final_spread.txt`. Detailed log below.

---

# L3 running log: self-consistent seam solver

Labels: **[D]** derived (argument given, checked numerically), **[M]** measured, **[N]** numerical evidence
(not a proof), **[C]** conjecture.

## Milestone 1 (2026-12-12): what `recur.py` / `shoot.py` actually assume

Files: `measure_t.py`, `node_lin.py`, `upmap.py`, `greedy.py`, `compare_B.py`, `legacy_run/` (agentB
scripts with paths fixed, unchanged otherwise).

### 1.1 The exact Farey law, re-derived [D]

q_c(x) = 1/2 x.H(c).x + w(c).x + rho(c), H(c) = [[1,c],[c,1]], envelope => w' = -J S, rho' = S_xi S_eta.
For Farey neighbours a < b (denominators k_a, k_b, D = b - a = 1/(k_a k_b)), with m = mean of S on [a,b]
and C = Cov(S_xi, S_eta) on [a,b]:

  q_a - q_b = -D [ (xi - m_xi)(eta - m_eta) + C ].

P_a - P_b adds (xi - S_xi(a))^2/2k_a^2 - (xi - S_xi(b))^2/2k_b^2. The eta-derivative vanishes only at
xi = m_xi; there the cross term is 0, so gap = 0 reads

  k_b^2 (m_xi - S_xi(a))^2 - k_a^2 (m_xi - S_xi(b))^2 = 2 k_a k_b C        (P side)

and the same in eta for the Y side. Note: only int S and int S_xi S_eta enter; int S_xi^2, int S_eta^2 never do.
(Without the envelope assumption the same laws hold with m := J(w_a - w_b)/D, C := (rho_b - rho_a)/D - m_xi m_eta;
this is what `measure_t.py` uses on data.)

Rotate to X = xi + eta, Y = xi - eta and write Q_Z = k_b^2 (m_Z - Z_a)^2 - k_a^2 (m_Z - Z_b)^2,
B = k_b^2 (m_X - X_a)(m_Y - Y_a) - k_a^2 (m_X - X_b)(m_Y - Y_b). Since 4 C = Var X - Var Y, the two laws are
equivalent to

  (cross)  B = 0,            (sum)  Q_X + Q_Y = 2 k_a k_b (Var X - Var Y).

### 1.2 Where th(r, t, s) and split_eqs come from [D]

* Normalise one coordinate on [a,b]: theta = (m - Z_a)/(Z_b - Z_a), v = normalised variance, r = k_b/k_a.
  `th(r,t,+1)` = {theta = t/(t+r), v = r(t^2-1)/(2(t+r)^2)} is the one-parameter solution family of
  r theta^2 - (1-theta)^2/r = 2v, i.e. of **Q_X = +2 k_a k_b Var X** (checked symbolically).
  `th(r,t,-1)` = {theta = 1/(1+rt), v = r(t^2-1)/(2(1+rt)^2)} solves **Q_Y = -2 k_a k_b Var Y**.
  t = k_b (m_X - X_a) / (k_a (X_b - m_X)).
* Using one t for both coordinates is **exactly the cross law**: with theta_X = t/(t+r), B = 0 <=> theta_Y = 1/(1+rt).
* Splitting the sum law into the two separate laws Q_X = 2kk Var X, Q_Y = -2kk Var Y ("separation") is **an extra
  assumption**: it involves Var X and Var Y individually (int xi^2 + eta^2), which no piece formula contains, so no
  contact condition can produce it.
* `split_eqs`: the mediant splits [a,b] into [a,mu] (ratio 1+r, length fraction r/(1+r)) and [mu,b]
  (ratio r/(1+r), fraction 1/(1+r)); sigma = normalised value at mu. e1 = additivity of the mean, e2 = additivity of
  the second moment. Pure bookkeeping, correct.

Counting. Exact system per split: unknowns sigma_X, sigma_Y, t_L, t_R; equations: additivity of mean X, mean Y and
of E[X^2 - Y^2] (with laws built in) = 3. **One free parameter per split** (the brief's "5 unknowns vs 4").
Baseline: adds E[X^2+Y^2] as a 4th additive quantity with the separation law => 0 free per split.
In the exact system the third equation is e2X - rho^2 e2Y = 0 (rho = dY/dX of the parent); the baseline imposes
e2X = 0 and e2Y = 0.

### 1.3 Constant tau is an exact algebraic solution [D]

Symbolically (sympy), with t_L = t_R = t, solving e1 for sigma and substituting into e2:

  e2 = -r t (t+1) (2t^3 - t^2 - 3t - 2) / (2 (r+t)^2 (t^2+t+1)^2)   (X),  same with (rt+1)^2 for Y.

So constant t works **for every r and both coordinates iff 2t^3 - t^2 - 3t - 2 = 0**: tau = 1.714805916734 (the only
real root; the legacy 1.7148059167 is this number), with closed-form splits

  sigma_X(r) = tau^2 (r + tau + 1) / ((r + tau)(tau^2 + tau + 1)),   sigma_Y(r) = (r tau + tau + 1) / ((r tau + 1)(tau^2 + tau + 1)).

Since it satisfies e2X = e2Y = 0, it satisfies the exact system for **any** rho. So the baseline seam is an exact solution of
the exact Farey laws, not merely of the separated model.

### 1.4 Is it forced? Linear: yes. Global: numerically yes, not proved.

* **Linearisation [D]** (`node_lin.py`, symbolic in `sym2.py`): around constant tau, eliminating sigma, each
  coordinate's e2 gives the *same* relation

    dt_parent = 0.0919408742 (dt_L + dt_R)      for every r and both X and Y (exact, symbolic)

  so the exact relation e2X - rho^2 e2Y = 0 gives it for every rho (except the measure-zero rho where the X and Y
  coefficients cancel, e.g. r = 1, rho = 1). Consequences:
  * the baseline's 4x4 node system is rank-deficient at tau (both second-moment rows are proportional) - this is why
    `node.py`/`path.py` behaved erratically;
  * in the exact system |dt_parent| <= 0.184 max|dt_child|, so by induction any bounded perturbation is 0: the
    constant-tau tree is **locally the unique bounded solution**; the free parameter per split is fixed by existence of
    the infinite tree, not by a new law. Downward, deviations grow by 1/0.184 = 5.44 per level.
* **Nonlinear [N]** (`greedy.py`): from the root (r = 1, rho = 0.774) with t0 off tau, choose each free parameter to keep
  children closest to tau. Deviations grow x5-6 per level and nodes lose admissible solutions (sigma in (0,1)) at
  |log dev| ~ 1: t0 = 1.7165 dies at depth 6, 1.73 at depth 5, 1.9 at depth 3; 1.5 limps (part of the tree infeasible each
  level). Greedy is not exhaustive.
* **Global upward map [N]** (`upmap.py`): parent t as a function of (t_L, t_R) on a wide grid (r in 0.1..10, rho in 0.05..20,
  t in 0.05..20) is a log-contraction on only 53% of the grid (median constant 0.78), so global uniqueness does not follow
  from a simple contraction argument. Open.

Verdict: constant tau is **not an independent ansatz**: within the exact Farey laws it is an exact solution and the locally
unique bounded one; the separation law it was derived from is unjustified but turns out to be satisfied by it.
Global uniqueness is supported numerically, not proved.

### 1.5 Data checks [M]

* Per-interval t from fitted pieces (gradients and values only, `measure_t.py`), W = 7200 (W = 4800):
  [-1,0]: t_X 1.7211 (1.7315), t_Y 1.7172 (1.7174); [-1,-1/2]: 1.7209/1.7167 (1.7351/1.7342);
  [-1/2,0]: 1.7632/1.7195 (1.8182/1.7046); [-2/3,-1/2]: 1.7721/1.7705 (1.8627/1.8000); [-1,-2/3]: 1.7246/1.6818.
  Cross law t_X = t_Y holds to ~0.3% on the big intervals; values drift toward tau with W. Deep / thin intervals are noise.
* Seam points vs constant-tau model (`compare_B.py`): mean max|diff| over the 11 points present in both sets
  0.00085 (W = 4800) -> 0.00051 (W = 7200); S_eta(0): -0.00054 -> -0.00028 (beta_7200 = 0.18865). Deviations are mostly
  negative in eta and shrink with W at about W^-1.3..-1.6, i.e. consistent with convergence to the model.
* **Caps [M]**: the model predicts cap = h (W+1) + O(1) with h = 0.6813970699. Residuals cap - h(W+1) for the ten widths
  W = 840..7200: -0.05, -0.08, 0.64, 0.11, 0.57, 0.52, -0.03, -0.10, 0.61, 0.26 (no trend). A free linear fit of the same ten caps
  gives slope 0.681425 (ratio 1.36285), 0.681411 without W=840 (1.36282), 0.681389 without W<=1000 (1.36278); rounding alone
  gives sd 1e-4 on the ratio. I could not reproduce "0.68147 W + 0.77"; the cap data do **not** put the model 1.5 sigma low.

### Next

Build a solver that does not assume constant t: unknown t on every node of a deep Farey tree under each unit interval, arbitrary
leaf closure, exact node relation solved bottom-up (contracting direction), sigma/rho top-down, walls + centre + corner tail as hard
constraints. Test: insensitivity to leaf closure, depth, tail length, start.

## Milestone 2: exact-system solver (`seam_solver.py`)

Unknowns: X, Y at integers 0..-N, corner-tail amplitude eps, and a free shape t on **every node** of a full Stern-Brocot
subtree of depth d under each unit interval (2^d leaves each). No constant-t assumption, no interpolation closure:
* per node the exact relation e2X - rho^2 e2Y = 0 (sigma eliminated by the exact mean equations), solved **bottom-up**
  for the parent t (the contracting direction), sigma and children rho top-down, iterated to 1e-14;
* leaf t = arbitrary closure (input), to be shown irrelevant;
* walls at every integer (2 eqs), centre S_xi(0) = 1/2 and int S_eta = 1/2 (hard), corner tail = the two linear corner
  modes of the wall recursion (lambda, mu) at the deepest interval's t, shooting in eps (brentq, xtol 1e-15);
* outer loop: unit-interval t's -> walls/centre -> rho per unit interval -> subtrees -> t's, until |d beta| < 1e-13.

### Known-answer tests (`tests.py`, output in `tests_output.txt`)
* T1: trees built **top-down by an independent path** (brentq on t_R for chosen t_L, values up to |log t/tau| = 0.60, depth 3-4):
  the bottom-up solver, given only the leaves and the root rho, recovers every node t to 1e-15 and every rho to 1e-14.
  (Top-down construction itself fails beyond depth ~4-5: deviations grow ~5x per level, which is the instability of 1.4.)
* T2: the real function built from the closed-form tau split rule on [-1, 0], integrated numerically: interval t's match tau and
  the separated laws hold for 255 Farey pairs, with residual falling with construction depth: max |t/tau - 1| = 2.8e-2, 4.4e-3,
  6.9e-4, 2.0e-4 at depth 14, 17, 20, 22 (only discretisation error). So the constant-tau seam is a genuine function obeying the laws.
* T3: leaves = tau reproduce legacy shoot.py exactly: beta 0.1889392312, ratio 1.3627941399, h^2 + beta^2 - 1/2 = 1e-16.

### Convergence (`run_convergence.py` -> `convergence.txt`, `run_robust.py` -> `robust.txt`)
beta - 0.18893923120064 versus subtree depth d (N = 40):

| leaf closure | d=1 | d=2 | d=3 | d=4 | d=6 | d=8 | d=10 |
|---|---|---|---|---|---|---|---|
| t = 0.8 | +6.9e-3 | +1.2e-3 | +2.2e-4 | +4.1e-5 | +1.4e-6 | +4.7e-8 | +1.6e-9 |
| t = 1.2 | +3.7e-3 | +6.7e-4 | +1.2e-4 | +2.3e-5 | +7.7e-7 | +2.6e-8 | +8.8e-10 |
| t = 1.5 | +1.5e-3 | +2.7e-4 | +4.9e-5 | +9.0e-6 | +3.0e-7 | +1.0e-8 | +3.5e-10 |
| t = 2.5 | -4.2e-3 | -7.9e-4 | -1.5e-4 | -2.7e-5 | -9.0e-7 | -3.1e-8 | -1.0e-9 |
| t = 4.0 | -9.0e-3 | -1.7e-3 | -3.2e-4 | -5.9e-5 | -2.0e-6 | -6.7e-8 | -2.3e-9 |
| t = 10 | -1.6e-2 | -3.0e-3 | -5.6e-4 | -1.0e-4 | -3.5e-6 | -1.2e-7 | -4.0e-9 |
| random log-unif [1.2,3] | -6.9e-4 | +2.2e-4 | -4.0e-5 | -5.7e-6 | -1.8e-7 | -8.6e-9 | -2.5e-10 |
| t = tau | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Ratio of successive errors = 0.182-0.184 per level = 2 x 0.0919 (the linear constant of 1.4), for every closure.
Corner depth N = 20, 30, 40, 60 and start t = 1.3, tau, 2.5: identical beta to 1e-12 at fixed closure (robust.txt).
All nodes admissible (sigma in (0,1)) in every run.

**Result [D, modulo global uniqueness]: beta = 0.18893923120 +/- 1e-11 (closure spread at d = 10 is 4e-9; extrapolated in d it
goes to 0), switch ratio 2 sqrt(1/2 - beta^2) = 1.36279413987, h = 0.68139706993.** Identical to the legacy baseline: the
self-consistent exact system lands on the constant-tau tree, it does not merely assume it.

### Comparison with measurements [M]
* Offsets in cells, (beta_model - beta_measured)(W+1): centre crease 1.73 (W=1200), 1.46 (2400), 1.92 (4800); Ford-fit S_eta(0)
  2.59 (4800), 2.08 (7200). Roughly constant 1.5-2.5 cells, i.e. an O(1/W) finite-size offset, not a drift away from the model.
  The "measured limit 0.1886" depends entirely on the assumed convergence law: 1/W fits of the crease data give 0.18875-0.18889,
  a W^-2 fit gives 0.18861. With cell quantisation (+-0.5 cell = +-1e-4 at W=4800) the data cannot separate these. The model
  value 0.188939 is consistent with an O(1/W) approach.
* Caps: cap - h_model(W+1) in [-0.10, +0.64] for all ten W in 840..7200, no trend (1.5).
* h = int S_xi(0) from Ford fits: 0.68163 (4800), 0.68150 (7200) vs model 0.681397.
* Corner ratio lambda: model 0.5199592 (from tau) vs measured 0.519 +/- 0.003.
* Walls at c = 0, -1, -2 hold in the W=7200 data to 2.5e-5; centre int S_eta(0) = 0.50000.

### Global uniqueness probe (`adversarial.py`, `adv_wide.py`) [N]
Root t of one unit-interval subtree as a function of its depth-d leaves (all other nodes solved exactly), worst case over leaf sets:
constants, log-uniform random, alternating extremes, half/half, plus (for [1.05, 4]) a greedy search that flips leaves to maximise
the root deviation.

| leaves in | d=1 | d=2 | d=3 | d=4 | d=6 |
|---|---|---|---|---|---|
| [1.05, 4], rho = 0.1 / 0.77 / 3 | 1.5e-1 | 2.9e-2 | 5.3e-3 | 9.7e-4 | 3.3e-5 |
| [0.5, 20] (admissible sets only), rho = 0.1 / 0.77 / 3 | 3.2e-1 | 6.0e-2 | 1.1e-2 | 2.0e-3 | 6.9e-5 |

(max |log t_root/tau|; identical for the three rho; the search never beat the constant-leaf extremes.) The image of a large leaf box
shrinks by ~0.185 per level, so any exact solution whose node t's stay in [0.5, 20] has t = tau at every node (each node is the root
of a subtree whose depth-d values lie in the box, for every d). Leaf sets with t <= 0.5 at the bottom are often non-admissible (the
only parent solutions have sigma = 0 or 1, i.e. a jump). Not covered: trees with t escaping to 0 or infinity along paths
(degenerate, discontinuous seams), and node values outside the sampled sets. This is numerical evidence, not a proof.

## Summary (L3)
* recur.py's th(r,t,s) = parametrised solutions of the per-coordinate Farey law; shared t = exact cross law; separate X/Y laws =
  unjustified "separation" ansatz; split_eqs = additivity. Exact system has 1 free parameter per split.
* Constant tau (root of 2t^3 - t^2 - 3t - 2) is an exact solution of the exact system, with closed-form splits, and it is the
  unique bounded one: linearly proved (dt = 0.0919 (dt_L + dt_R)), globally supported numerically (box images shrink x0.185/level).
  The missing condition behind "5 unknowns vs 4 equations" is the existence of the infinite tree (instability selects tau);
  no extra local law is needed.
* Self-consistent solver with free t per node, arbitrary leaf closure, walls/centre/corner hard: **beta = 0.18893923120,
  ratio = 1.36279413987**, closure/depth/start/N spread < 4e-9 at depth 10, converging geometrically (x0.184/level) to the same value.
* Data are consistent: caps follow h(W+1) + O(1) with no trend, beta measurements sit a constant ~1.5-2.5 cells below the model
  (O(1/W) offset), per-interval t drifts toward tau with W.
* Still assumed, not derived here: the wall laws at integers (hold in data to 2.5e-5), the centre conditions, and the claim that
  Ford contacts + envelope are the complete local system (brief 3.6).
