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
