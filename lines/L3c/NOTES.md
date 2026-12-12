# L3c: corner renormalisation. Running log

## SUMMARY (final; one page)

**Hypotheses** (everything below is conditional on these):
* (H1) The brief's exact seam system (sec. 6 of the brief): the two per-coordinate Farey laws on every Farey interval of
  (-inf, 0], the two wall laws at every integer c <= 0, and the centre conditions S_xi(0) = 1/2, int S_eta = 1/2.
  These are conjectural input from the earlier analysis, supported by data, not derived here.
* (H2) Regularity: X = S_xi + S_eta increases in c, so normalised profiles take values in [0,1] (non-degenerate:
  0 < A1 < 1); X -> 0 at the corner with finite integrals.
* (H3) For the asymmetric part only: separation (each Farey interval satisfies the X law and the mirrored Y law
  separately). This is a selection rule, not a consequence of (H1); see caveat.

**Proved** (symbolic identities + elementary inequalities; one bound certified with arb interval arithmetic).
Scripts: `prove_unique.py`, `prove_wall.py`.
1. Symmetric corner, interval structure (sec. 8.1). The law at each split factors; exactly one root lies in [0,1]. The node
   map is r-independent: t = F(t_L, t_R) = (5 t_L t_R + 2 t_L + 2 t_R + 2)/(2 t_L t_R + 2 t_L + 2 t_R + 1), and it contracts
   (F_L + F_R <= 48/49 on [1,inf)^2; <= 0.1998 on its range [11/7, 5/2)^2, arb-certified). So t = tau at every interval:
   tau is the real root of 2 tau^3 - tau^2 - 3 tau - 2, and the mediant rule is
   sigma(r) = tau^2 (r + tau + 1)/((r + tau)(tau^2 + tau + 1)). **Unique.**
2. Symmetric corner, integer levels (sec. 9). Subtracting consecutive walls, the level ratio ell_n = X(-n-1)/X(-n)
   obeys ell_{n-1} = psi(ell_n), psi(l) = (3 tau + 2)/(7 tau + 3 - (2 tau - 1) l). psi maps [0,1] into [0.476, 0.568] with
   0 < psi' <= 0.1098. Every admissible sequence therefore has ell_n = lambda at every level:
   **lambda = real root of 7 l^3 - 10 l^2 + 11 l - 4 = 0.519959225036774**, and I_X/X = tau at every integer. **Unique.**
3. Asymmetric mode, given (H3): the cross wall forces I_Y/Y = 1/tau at every integer, and the level ratio is then the unique
   solution of a linear equation: **mu = 1/(tau^2 + tau + 1) = 0.176823238819** (also the root of 7 mu^3 - 26 mu^2 + 27 mu - 4).
   The Y self-wall holds identically, so the two-mode superposition is exact for any amplitude.
   Asymmetry decay mu/lambda = 0.340071 per level.
4. With the centre conditions: X(0) = (tau+1)/(tau^2+1), **beta = (1 + 2 tau - tau^2)/(2(1 + tau^2)) = 0.188939231**,
   **switch ratio = 2 sqrt(1/2 - beta^2) = 1.362794140** (orchestrator: real root of 13x^3 + 23x^2 - 21x - 47).
   This equals the legacy shoot.py baseline, which is therefore the solution of the seam system, not an ansatz.

**Numerical / measured, not proved:**
* Data agreement (sec. 1, 5): exact integer fits of P_n, Y_n on 19 verified identities (W = 150..7200). (meas - pred) * L stays
  bounded with no trend for lambda, tau, beta and mu/lambda. 1/L-extrapolated pulls: +0.19, -0.45, +0.35, +0.50.
  lambda per level at W = 7200: 0.51994, 0.51957, 0.51952, 0.51958 (n = 0..3); pooled 0.519987 +/- 0.00014.
  Cap slope (W >= 840): ratio 1.36285 +/- 0.00010 vs 1.362794 (pull 0.58).
* Seam points inside unit intervals: rms 6e-4 (W = 7200), 1.0e-3 (4800), shrinking with W. Consistent, but coarser than
  the integer-level checks.

**Caveat: branch selection (sec. 8.2).** Without (H3), the per-coordinate laws (H1) are not uniquely solvable.
* Mechanism: at nodes where rho = dY/dX is near 1 (Delta eta ~ 0, so the eta-law nearly degenerates) there is a
  second admissible root. On the corner tree this affects 145 of 8191 nodes to depth 12, the shallowest at depth 6.
  Each switch gives another exact solution, so separation is an extra selection.
* Effect: children's deviations cancel exactly in ancestors' laws and in the walls, so a switch at depth d moves the
  root by about kappa^d (kappa = 0.0919). Switching all 145 moves lambda by +4.7e-9, so beta and the ratio move below
  ~1e-8. **The numbers stand; which branch nature selects (presumably via the full piece geometry) is open but
  numerically irrelevant.**
* My earlier claim that separation is an output (coupled.py) was wrong: that test started on the separated branch.

---

Labels: **[M]** measured, **[D]** derived (argument given, checked symbolically or numerically), **[C]** conjectured / not proved.

Units: L = W + 1, xi = X/L from the left wall, eta = Y/L down from the top wall. X = S_xi + S_eta (diagonal),
Y = S_xi - S_eta (P/Y asymmetry). I_X = int_{-inf}^c X dc, etc.

Scripts (all in this folder): `extract.py` (exact U, top-left quadrant to scratch), `levels.py`, `measure.py`
(exact fits of P_n, Y_n for 19 band-regime identities -> `measure.json`), `fss.py` (finite-size analysis),
`consts.py` (closed forms), `tree_solve.py` (symmetric corner equation, bottom-up, uniqueness test),
`sigma_compare.py`, `climb.py` (stability of the wall recursion), `seam_pred.py` (predicted seam vs Ford points).

---

## 0. Summary

* **[D] The symmetric corner equation has a closed-form solution, and the solution is unique (shown numerically).**
  Mediant rule sigma(r) = tau^2 (r + tau + 1) / ((r + tau)(tau^2 + tau + 1)), with tau the real root of
  **2 tau^3 - tau^2 - 3 tau - 2 = 0** (tau = 1.714805916733986).
* **[D] lambda is the real root of 7 lambda^3 - 10 lambda^2 + 11 lambda - 4 = 0, lambda = 0.519959225036775.**
* **[D] The asymmetric mode is exact, not only linear**: Y decays per level by mu, the real root of
  **7 mu^3 - 26 mu^2 + 27 mu - 4 = 0**, mu = 0.176823238819493, so Y/X decays by mu/lambda = 0.340071 per level.
  X-mode + Y-mode superposition solves the full nonlinear corner system (interval laws and walls) for any amplitudes.
* **[D] Consequences at every integer c**: I_X / X = tau and I_Y / Y = 1/tau exactly.
* **[D] With the centre conditions this closes the seam problem**: X(0) = (tau+1)/(tau^2+1),
  beta = (1 + 2 tau - tau^2) / (2 (1 + tau^2)) = 0.188939231, h = sqrt(1/2 - beta^2) = 0.681397070,
  **switch ratio 2h = 1.362794140**. This is exactly the shoot.py "baseline" number. The constant-tau assumption
  there is no longer an ansatz: constant tau is the exact and (numerically) unique solution of the seam laws.
* **[M] Data agree to O(1/L) at all 19 widths (W = 150 to 7200)**: (meas - pred) * L stays bounded (no growth over a
  factor 48 in L) for lambda, tau, mu/lambda and beta. 1/L-extrapolated (W >= 600): lambda 0.519987 +/- 0.00014
  (pull +0.19), tau 1.71443 +/- 0.00083 (-0.45), mu/lambda 0.3411 +/- 0.0021 (+0.50), beta 0.18903 +/- 0.00026 (+0.35).
  Cap slope (W >= 840, integer-rounding error only): ratio 1.36285 +/- 0.00010, model 1.362794 (pull 0.58).
  The model is **not** in tension with the cap data; the "1.5 sigma low" statement in brief sec. 8 does not survive
  an honest error bar on the cap slope.
* What is not proved: uniqueness (exact linearisation, kappa = 0.0919 per child for every r; global = grid-based contraction 0.20, sec. 3); the seam laws themselves (brief sec. 6, conjectural
  input). Inside the unit intervals, the seam points agree with the measured Ford points to rms 6e-4 (7200) / 1e-3 (4800),
  shrinking with W. That is consistent with finite size, but these points are noisier than the integer levels.

---

## 1. Task 4 first: lambda per level [M]

Method: on the exact integer potential U (DST solve, verified Lap(U) = e), fit the integer-Hessian pieces
P_n = (2,1,-n), Y_n = (1,2,-n) (largest component of each constant (dxx,dyy,dxy) region in the top-left quadrant).
Fits are **exact** (U - quadratic is affine to 1e-6 on 100% of patch cells, every level, every width). Linear coefficients
are integers or half-integers. Seam-theory dictionary (brief sec. 6, P_n = q_c + (xi - S_xi)^2/2 etc.):

    S_xi = (p_Y - p_P)/L,  S_eta = (q_P - q_Y)/L,  I_xi = -q_P/L,  I_eta = -p_Y/L.

So G_n := I_X + X = -(p_P + q_Y)/L and I_X = -(q_P + p_Y)/L are read off **integer** data. Under the self-similarity
(linear parts scale by lambda), G and I_X are pure X-mode quantities and must scale by exactly lambda per level.
Checks: I_eta(0) = 1/2 exactly (p_Y0 = -L/2), and the cap row count equals -q_P0 - 1/2 exactly (I_xi(0) = (cap + 1/2)/L).

lambda_n = G_{n+1}/G_n (ratio level n -> n+1), W = 7200 vs 4800:

| n | W=7200 | W=4800 | diff | L*X_n (cells) | 7200 - lambda* |
|---|---|---|---|---|---|
| 0 | 0.519938 | 0.519826 | 1.1e-4 | 4959 | -2.2e-5 |
| 1 | 0.519566 | 0.519391 | 1.7e-4 | 2578 | -3.9e-4 |
| 2 | 0.519516 | 0.519802 | 2.9e-4 | 1339 | -4.4e-4 |
| 3 | 0.519577 | 0.519048 | 5.3e-4 | 693 | -3.8e-4 |
| 4 | 0.518330 | 0.518349 | 1.9e-5 | 360 | -1.6e-3 |
| 5 | 0.518664 | 0.519174 | 5.1e-4 | 186 | -1.3e-3 |

Error model: the level-n structure is a sandpile of linear size L*X_n, so errors scale like 1/(L X_n) (grows by
1/lambda per level). Levels 0-3 at W = 7200 give lambda = 0.5196 +/- 0.0004; level 0 alone 0.51994 +/- 0.0001.
Old value 0.519 +/- 0.003 is consistent; the new error is ~10x smaller at level 0.

Pooled over 12 widths W >= 600, fit a + b/L of the level-0 ratio:
lambda (G) 0.519987 +/- 0.000143; lambda (I_X) 0.519896 +/- 0.000284; lambda (X, contact point) 0.520147 +/- 0.000782.

**Key qualitative fact [M]**: lambda_n is the same at n = 0 (where Y/X = 0.45, far from symmetric) as deep in the
corner. Asymmetry corrections to the X-scaling are below 1e-4, which motivated looking for an exact two-mode structure (sec. 4).

P/Y asymmetry Y_n/X_n (W = 7200): 0.4521, 0.1540, 0.0538, 0.0173, 0.0083, 0.0054, then exactly 0 (lattice-symmetric
patches from n = 6 on). Ratios 0.3406, 0.349, 0.32 (deeper: Y*L is a few cells, noise).

## 2. The symmetric corner equation [D]

Per-coordinate Farey law (brief): k_b^2 (m - S(a))^2 - k_a^2 (m - S(b))^2 = 2 k_a k_b Cov(S_xi, S_eta).
Rewrite with X, Y (dX_a = m_X - X(a), dX_b = m_X - X(b), same for Y). Difference and sum of the two coordinate laws:

    (D)  k_b^2 dX_a dY_a = k_a^2 dX_b dY_b
    (S)  k_b^2 (dX_a^2 + dY_a^2) - k_a^2 (dX_b^2 + dY_b^2) = 2 k_a k_b (Var X - Var Y)

(using Cov(xi, eta) = (Var X - Var Y)/4). With Y = 0: one scalar law for X. Normalise t = (X - X(a))/(X(b) - X(a)),
A1 = E t, A2 = E t^2 under uniform dc on [a,b], r = k_b/k_a:

    r A1^2 - (1 - A1)^2 / r = 2 (A2 - A1^2).

Mediant split: left child [a, med] has r_L = 1 + r and length fraction w1 = r/(1+r), right child [med, b] has
r_R = r/(1+r), w2 = 1/(1+r); sigma = t(med). Then A1 = w1 sigma A1(r_L) + w2 (sigma + (1-sigma) A1(r_R)),
A2 = w1 sigma^2 A2(r_L) + w2 (sigma^2 + 2 sigma (1-sigma) A1(r_R) + (1-sigma)^2 A2(r_R)).
The children of r are 1 + r and r/(1+r): this is the **Calkin-Wilf tree**, every positive rational once.

**Universality is not an assumption.** The law is affine-invariant in S, so the equations on the subtree under an
interval involve only normalised profiles and the r values of the subtree, which depend only on r. If the subtree
solution is unique, sigma depends only on r. So "universal sigma(r)" follows from uniqueness (sec. 3).

**Closed-form solution.** For fixed r the law is solved by the one-parameter family A1 = tau/(tau + r),
Var = r (tau^2 - 1) / (2 (tau + r)^2). Put this in at r, 1 + r, r/(1+r) with the same tau. The mean equation gives

    sigma(r) = tau^2 (r + tau + 1) / ((r + tau)(tau^2 + tau + 1)),

and the second-moment equation's residual factors as (sympy)

    -r tau (tau + 1) (2 tau^3 - tau^2 - 3 tau - 2) / (2 (r + tau)^2 (tau^2 + tau + 1)^2).

The r-dependence factors out, so **one cubic fixes tau for every r at once**: tau = 1.714805916733986 (only real root;
discriminant -431). This is why legacy shoot.py's "tau = 1.7148059167 works for every r" held.
Values: sigma(1) = 0.711486, sigma(1/4, 1/2, 2, 4) = 0.7846, 0.7547, 0.6599, 0.6109. A1(1) = tau/(1+tau) = 0.631650.

**Wall at integers, symmetric part**: int X^2 = ((int X)^2 - X^2)/2 at each integer. For a geometric X (ratio lambda,
unit interval moments from the profile) it reduces to (2 tau - 1) lambda^2 - (7 tau + 3) lambda + (3 tau + 2) = 0.
Eliminating tau (resultant): **7 lambda^3 - 10 lambda^2 + 11 lambda - 4 = 0**, lambda = 0.519959225036775 (real root).
The other root of the quadratic, 5.655, grows toward the corner and is inadmissible. Identity: I_X/X = a1/(1 - lambda) = tau
exactly (checked to 1e-41).

## 3. Uniqueness [D numerically, not proved]

Given the children's moments, the law is a quadratic in sigma, so the tree can be solved **bottom-up** from arbitrary
leaf data at depth D (`tree_solve.py`). Root values vs D for 6 different admissible leaf closures (linear profile
(1/2, 1/3), Minkowski-like (1/2, 0.375), near-step (0.95, 0.95), tau = 1.3, 1.7148, 2.5):

* D = 4: lambda spread 2e-5; D = 8: 2e-8; D = 12: 1e-10; D >= 16: all equal to 0.5199592250 (machine precision).
  Leaf data are forgotten at about 0.18 per level. In every admissible case exactly one root lies in (0,1)
  (no ambiguity).
* A degenerate leaf (A1 = A2 = 0.05, near a step at the left end) has no admissible root: outside the basin.

So within the admissible class the symmetric corner equation has the unique solution of sec. 2.

**Contraction bound (`contraction.py`).** On the law manifold a node is one number t >= 1 (A1 = t/(t+r),
Var = r(t^2-1)/(2(t+r)^2); t >= 1 iff Var >= 0). Node map t = F(r; t_L, t_R). [D, sympy] At the fixed point
dF/dt_L = dF/dt_R = kappa for **every** r, with kappa = lambda^2 (2 tau - 1)/(3 tau + 2) = lambda/lambda_2 = 0.0919409
(lambda_2 = 5.655 the inadmissible wall root; the two expressions agree to 1e-16). So a leaf perturbation is damped by
2 kappa = 0.184 per level, which matches the observed 0.18. The upward wall recursion contracts by the same kappa.
[numerical, grid r in [1e-4, 1e4], children t in [1, 100]] F maps everything into [1.29, 2.47] and
|F - tau| <= 0.2006 max(|t_L - tau|, |t_R - tau|). Any bounded solution therefore has sup|t - tau| <= 0.2 sup|t - tau|,
i.e. t = tau: **uniqueness among bounded solutions, by a sup-norm contraction**. This is computer-assisted on a grid,
not interval arithmetic, so not rigorous. (At t_L = t_R = 100 exactly there is no admissible sigma; irrelevant, since
nothing maps there.)

**Coupled asymmetric problem (`coupled.py`).** With finite asymmetry rho = dY/dX per interval (top-down,
rho = 0.774 on [-1,0] from the data-scale solution, also tested at rho = 3), per-node unknowns (sigma_X, sigma_Y),
laws (D) and the full (S) with rho^2 coupling, perturbed leaf closures for X and Y (linear/linear, tau 1.3 / mirror 2.5,
tau 2.5 / mirror 1.3, exact X / linear Y): the root converges to the decoupled solution, errors 1e-5 (D = 6) ->
1e-8 (D = 10) -> 1e-10 (D = 14). Coupled uniqueness is supported numerically.
Prescribed rules (task 1) violate the law: sigma = 1/2 gives residual -0.27 at r = 1 (lambda would be 0.5357);
sigma = 1/(1+r) gives -0.32 (0.5370); sigma = r/(1+r) gives -0.17 (0.5328). The brief's "S looks like
Minkowski ?" holds only qualitatively: sigma_X(1) = 0.7115, sigma_Y(1) = 0.2885, not 1/2.

Upward stability (`climb.py`): starting at a deep level with any I/X in [1, 3] (not on the mode), the wall recursion
converges to the geometric mode going up, contraction about 0.09 per level (= lambda/5.655). So the c = 0 data do not
depend on deep data. Y mode: the recursion is linear and converges in one step.

## 4. Asymmetric mode (task 3) [D]

(D) at the interval level is r^2 theta_X theta_Y = (1 - theta_X)(1 - theta_Y) (theta = normalised means). With
theta_X = tau/(tau+r): **theta_Y(r) = 1/(1 + r tau) = 1 - theta_X(1/r)**: the Y profile is the X profile of the
mirrored interval (r -> 1/r swaps the Calkin-Wilf subtrees). Mirroring turns the X law into the Y part of (S) with
-2 Var, so the mirror solution satisfies (S) exactly. **X-mode + Y-mode solves (D) and (S) exactly for any amplitude
ratio**: no linearisation needed.

Walls (sum and difference of the two coordinate wall laws, exact):

    int X^2 - ((int X)^2 - X^2)/2 = int Y^2 + ((int Y)^2 - Y^2)/2      (sum)
    (int X)(int Y) = X Y                                                 (cross)

Cross with I_X = tau X gives I_Y/Y = 1/tau and, eliminating, **7 mu^3 - 26 mu^2 + 27 mu - 4 = 0**, mu = 0.176823238819.
For the pure Y mode the right side of (sum) vanishes **identically** (evaluated: -1e-41), and the left side vanishes by
the X wall. So the two-mode superposition also satisfies the walls exactly, at any amplitude. This explains [M] in sec. 1:
lambda_0 equals the deep lambda although Y/X = 0.45 at c = 0.

Asymmetry decay per level: mu/lambda = 0.340071. Measured: 0.3406 (W=7200, n=0->1), 0.3407 (4800); pooled 1/L fit
0.3411 +/- 0.0021. (The brief's "18% -> 0.4% over five levels" used another normalisation; Y/X here goes
0.154 -> 0.0054 from n = 1 to n = 5, consistent with 0.34^4 = 0.0134 within lattice noise: Y*L is 7 cells at n = 5.)

## 5. Centre closure and the switch ratio [D, from the seam laws]

At c = 0: S_xi(0) = 1/2 gives X0 + Y0 = 1; int S_eta = 1/2 gives (tau X0 - Y0/tau)/2 = 1/2. Hence
X0 = (tau+1)/(tau^2+1) = 0.688939, Y0 = 0.311061, **beta = S_eta(0) = (1 + 2 tau - tau^2)/(2(1 + tau^2)) = 0.1889392**,
and the c = 0 wall gives h^2 + beta^2 = 1/2: h = I_xi(0) = 0.6813971 = cap/W, **ratio = 1.3627941**.
Same as shoot.py (0.188939, 1.362794); that script's constant tau, corner ratio and climb are this solution.

Data vs these values ((meas - pred) * L, should be O(1) if the prediction is the limit):

| quantity | range of L*(meas - pred) over W = 150..7200 | trend |
|---|---|---|
| lambda (G ratio, n=0) | -1.3 .. -0.1 | none |
| lambda (I_X ratio) | -0.6 .. +1.6 | none |
| tau = I_X/X at c = 0 | +2.2 .. +8.1 | none |
| beta | -2.6 .. -0.6 | none |
| (Y/X) decay n=0->1 | +2 .. +16 | none |
| cap - h W (rows) | +0.58 .. +1.32 (W >= 840) | none |

Seam points inside [-2, 0] (`seam_pred.py`, Ford fits from legacy/agentA): max |diff| 2.2e-3, rms 6.2e-4 at W = 7200
(52 points), rms 1.02e-3 at 4800 (21 points); on the 21 common points rms goes 1.02e-3 -> 6.2e-4 and the mean S_eta
offset -9.4e-4 -> -5.1e-4 from 4800 to 7200. That is consistent with finite-size convergence. Pointwise 1/L
extrapolation is noise-dominated (the Ford-point fits are not smooth in W), so these points test the prediction at
the 1e-3 level only.

## 6. Open / caveats

* The input "exact seam system" (brief sec. 6) is itself conjectural. Everything above is derived from it. The data
  agreement is the evidence that it is right.
* Uniqueness: linearisation is exact (kappa constant in r). The global statement is a grid-based contraction
  estimate; turning it into a proof needs interval arithmetic on F over r in (0, inf) (the r -> 0, inf ends look regular:
  kappa is r-independent) and t in [1, inf).
* Coupled asymmetric uniqueness: numerical only (sec. 3).
* Observation, not used: the tree contraction kappa equals the upward wall contraction lambda/lambda_2. This suggests the
  integer walls are the r -> infinity end of the same Farey structure (pair (-1/0, n/1)). Not checked.
* For the global problem the corner is now fixed. Any remaining discrepancy with the data would have to come from the
  seam laws themselves or from the centre conditions, not from the corner closure. At present there is no discrepancy
  beyond O(1/L).

## 7. Reconciliation with L3 (equation count; is "separation" assumed?)

**Which equations are imposed per split.** Unknowns per mediant: (sigma_X, sigma_Y), i.e. S_xi and S_eta at the
mediant. Equations per Farey interval: the brief's two per-coordinate laws, equivalently
(D) cross law r^2 A1 B1 = (1-A1)(1-B1) and (S) sum law [X-part] + rho^2 [Y-part] = 0 (NOTES sec. 2).
Moments A1, A2, B1, B2 of an interval are *not* unknowns: they are the actual moments of the profile, given by the
moment recursion from the sigmas below. The Calkin-Wilf tree has one interval per mediant, so there are 2 unknowns
against 2 equations per split.

**Where L3's "one free parameter per split" can come from.** If the moments are treated as independent unknowns (or the
tree is truncated), the free data sit at the leaves: 4 moment numbers per leaf minus 2 laws leaves 2 free numbers per leaf.
These are exactly the data the bottom-up solve shows to be forgotten: factor 2 kappa = 0.184 per level for the symmetric
part (exact linearisation), and about the same in the coupled runs (1e-5 -> 1e-8 -> 1e-10 at depth 6/10/14). In the
infinite tree the free leaf data do not survive. The "free parameter per split" is a property of finite truncations.

**Is separation assumed?**
* Symmetric problem (sec. 2-3): Y = 0, so (S) reduces to the X law. No separation is involved: r A1^2 - (1-A1)^2/r =
  2 Var is the sum law at Y = 0. lambda and the uniqueness statement for the symmetric corner do not use separation.
* Coupled problem (`coupled.py`): only (D) and the full (S) with rho^2 coupling are imposed. Separation (X-part = 0 and
  Y-part = 0 separately) is NOT imposed. Starting from non-separated leaf data (X and Y closures off their manifolds,
  rho = 0.774 and 3), the solution converges to the separated tau solution. [CORRECTED in sec. 8: this test started Newton on the
  separated branch. It shows the separated branch is locally stable, NOT that it is the only solution. Sec. 8 shows
  a second admissible branch at nodes with rho near 1, so separation is a genuine selection, as L3 says.]
* The two-mode wall analysis (sec. 4) uses the separated profiles.

**Same equation as globalsolve.py / shoot.py.** Yes. Its corner equation a2(l)/(1-l^2) = (1/2)(a1(l)^2/(1-l)^2 - 1),
with a1 = l + thX(1-l), a2 = l^2 + 2 l thX (1-l) + qX (1-l)^2, is my X-wall with the unit-interval moments of the tau profile.
Root 0.5199592250367745 = real root of 7 l^3 - 10 l^2 + 11 l - 4 (sec. 2). Measured per level and W-trend: sec. 1 and sec. 5
(pooled 1/L fit 0.519987 +/- 0.00014, pull +0.19; L*(meas - pred) bounded with no trend over W = 150..7200).


## 8. Computer-assisted proof (symmetric) and what fails for the coupled system

Script `prove_unique.py` (sympy identities + python-flint arb branch-and-bound); `coupled_roots.py`, `coupled_branches.py`.

### 8.1 Symmetric corner: PROVED (given the seam laws)

Hypotheses. (H1) Every Farey interval [a,b] in [-1,0] satisfies the scalar law r A1^2 - (1-A1)^2/r = 2 Var (Y = 0;
brief's per-coordinate laws at Y = 0). (H2) The normalised profile takes values in [0,1] (X monotone on each interval),
and A1 is in (0,1) (non-degenerate). Moments are the true moments of the profile.

Steps (each checked symbolically in `prove_unique.py`):
1. Under (H1)-(H2) every interval has a parameter t >= 1 with A1 = t/(t+r), Var = r(t^2-1)/(2(t+r)^2).
   (The law with Var >= 0 gives t^2 >= 1; A1 in (0,1) excludes t <= -1. Var <= A1(1-A1) also gives t <= 1+sqrt2, not needed.)
2. Given the children's t_L, t_R, the parent law is, up to the positive factor r^2(r+1)^2, a product f1(sigma) f2(sigma)
   of two factors linear in sigma. f1 has its root outside [0,1] for every r > 0, t_L, t_R >= 1 (it would need
   r(t_R+1) + t_R <= 0). f2 gives sigma2 = (3r t_R + 2r + 3 t_L t_R + 2 t_L + 3 t_R + 2)/(2r t_L t_R + 2r t_L + 2r t_R + r + 5 t_L t_R + 2 t_L + 2 t_R + 2),
   with 1 - sigma2 = (2 t_L - 1)(r (t_R+1) + t_R)/(...) > 0. **The admissible sigma is unique and explicit.**
3. The parent's t = r A1/(1-A1) is then
       **F(t_L, t_R) = (5 t_L t_R + 2 t_L + 2 t_R + 2)/(2 t_L t_R + 2 t_L + 2 t_R + 1), independent of r.**
   So r -> 0 and r -> inf need no separate treatment. The tree equation is t(r) = F(t(1+r), t(r/(1+r))).
4. F(tau,tau) = tau iff 2 tau^3 - tau^2 - 3 tau - 2 = 0 (F(t,t) - t = -(cubic)/(2t^2+4t+1)).
5. F_L = (2t_R - 1)(3t_R + 2)/D^2 > 0, F_R = (2t_L - 1)(3t_L + 2)/D^2 > 0, D = 2(t_L+1)(t_R+1) - 1. With u = t_L+1,
   v = t_R+1 >= 2: (2t-1)(3t+2) = 6x^2 - 11x + 3 <= 6x^2 and D >= 7uv/4, so
   **F_L + F_R <= (96/49)(1/u^2 + 1/v^2) <= 48/49 < 1 on [1,inf)^2** (elementary).
6. F is increasing in both arguments, F(1,1) = 11/7 and F < 5/2 (F - 5/2 = -(6t_L+6t_R+1)/(2D)). So every node
   (each one is a parent) has t in [11/7, 5/2). arb branch-and-bound: F_L + F_R <= 0.1998 on [11/7, 5/2]^2
   (233 boxes, rigorous upper bounds).
7. Conclusion: M := sup over nodes |t - tau| <= 1 (finite by 6). By the mean value theorem on the convex box,
   |t_node - tau| = |F(t_L,t_R) - F(tau,tau)| <= 0.1998 max(|t_L - tau|, |t_R - tau|) <= 0.1998 M, so M <= 0.1998 M,
   M = 0. **Every interval has t = tau: the solution is unique, sigma(r) is the closed form of sec. 2.** Existence:
   t = tau is consistent, and the moment recursion with sigma2 at every node converges (weights < 1).
   kappa = F_L(tau,tau) = (2tau-1)(3tau+2)/(2tau^2+4tau+1)^2 = 0.0919409 (r-independent; = lambda/lambda_2).

What is still numerical. The integer-level (wall) recursion: uniqueness of the geometric mode is shown by the upward
contraction kappa (sec. 3, numerical; the quadratic's other root 5.655 is excluded because it grows toward the corner).
A proof would apply the same treatment to the wall map. This is straightforward but not done.

### 8.2 Coupled system (finite asymmetry): separation is NOT forced. Branch structure.

Node state: X parameter t (any A1 gives t), Y mean fixed by (D) to B1 = 1/(1 + r t) (exact), plus a deviation
e = EX/2 (X-law defect), with (S) EX + rho^2 EY = 0.
* **[D] The children's deviations cancel exactly in the parent's (S)**. A child's e enters the parent's X second moment
  as w (1-sigma_X)^2 e and its Y second moment as w (1-sigma_Y)^2 e/rho_child^2. Since rho_child = rho (1-sigma_Y)/(1-sigma_X)
  (resp. sigma_Y/sigma_X), the rho^2-weighted sum cancels. Checked numerically to 1e-14. The same cancellation holds
  in the sum wall (int X^2 - int Y^2). So the t's satisfy a closed node equation given rho, and e never feeds upward.
* **[D] The separated branch exists at every node for every rho**: sigma_X = sigma2(t_L, t_R, r) makes EX = 0; the Y law
  is the mirror problem (r -> 1/r, children swapped), whose t is F(t_R, t_L) = F(t_L, t_R) (F is symmetric), consistent with (D).
* **[M] A second admissible root exists.** For random (r, rho, t_L, t_R) with t in [1, 1+sqrt2], 1327 of 20000 samples
  have an extra root with sigma_X, sigma_Y in [0,1], 0 <= Var <= A1(1-A1) for X and Y, and t >= 1. It sits in a band
  around rho = 1 (children at tau: r = 1/8: rho in [0.47, 0.95]; r = 1/3: [0.64, 1.0]; r = 3: [1.05, 1.57];
  r = 8: [1.0, 2.1]). At r = 1, rho = 1 the root set is a whole curve.
  Origin: rho = 1 means Delta eta = 0 on the interval, the eta-law degenerates to 0 = 0, and only one equation is left
  for (sigma_X, sigma_Y). Near rho = 1 this unfolds into a second branch.
* **On the actual corner tree** (rho0 = 0.774 on [-1,0], separated solution): 145 of 8191 nodes to depth 12 admit the
  alternative branch (shallowest at depth 6: r = 3.25, rho = 1.025). Switching any of them gives another exact solution
  of the per-coordinate laws: the ancestors stay on the separated branch, consistent because e cancels. So
  **the brief's exact system has more than one solution; separation is an extra selection** (agreeing with L3's
  diagnosis; here the freedom is a discrete branch choice at near-degenerate nodes, not a continuous parameter).
* **Size of the effect.** Switching all 145 nodes (depth <= 12, rho-feedback ignored) moves the root t by -5.9e-7 and lambda
  by +4.7e-9. Deeper switches are damped by about kappa per level. beta and the switch ratio are affected at most at the
  1e-8 level, far below data resolution. The predicted numbers stand; the selection question is only conceptual.
* Not done: an interval proof for the coupled system. It is not true as stated (non-uniqueness). What can be proved
  is that the separated branch is the unique solution on the sub-tree of nodes with rho outside the two-root band,
  plus the bound above on the effect of the others.


## 9. Integer-level wall recursion: PROVED (`prove_wall.py`)

Walls at -n and -(n+1), with unit-interval moments a1(ell), a2(ell) of the tau profile (proved, sec. 8.1). Subtracting and
dividing by X_n^2: q_{n+1} := I_{n+1}/X_{n+1} = g(ell_n) = ((3tau+2) - (2tau+1) ell)/(2(tau+1) ell), and
q_n = ell_n q_{n+1} + a1 = h(ell_n) = ((5tau+2) - (2tau-1) ell)/(2(tau+1)). Since q_n = g(ell_{n-1}) and g is strictly
decreasing: ell_{n-1} = psi(ell_n) = (3tau+2)/(7tau+3 - (2tau-1) ell_n). On [0,1], psi is increasing, the denominator is
>= 5tau + 4 > 0, psi([0,1]) = [0.4762, 0.5682], and psi' <= psi'(1) = (3tau+2)(2tau-1)/(5tau+4)^2 = 0.1098. Every admissible
sequence (ell_n in (0,1) for all n >= 0) gives ell_0 = psi^N(ell_N), so |ell_0 - lambda| <= 0.1098^N -> 0, and likewise at
every level. Fixed points of psi: (2tau-1) l^2 - (7tau+3) l + (3tau+2) = 0, lambda = 0.5199592 (the other root 5.655 is
outside [0,1]). psi'(lambda) = kappa = 0.0919409. Y mode (given separation): I_Y/Y = 1/tau at each integer from the cross
wall, then 1/tau = m/tau + m + theta_Y (1-m) gives m = mu = 1/(tau^2 + tau + 1) uniquely.
