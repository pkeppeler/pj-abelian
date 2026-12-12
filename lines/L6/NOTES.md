# L6: continuum formulation and rigorous bounds

Conventions as in `docs/brief.md`. B(x) = x(x - W - 1) (the band), v = U - B (odometer of
Le Borgne-Rossin, v_id >= 0). Lattice units unless stated; continuum xi = x/(W+1), eta = y/(W+1).

## 0. Summary of L6 (status: DONE)

**Proved (proofs written out in the cited sections):**
* **Lower bound, obstacle relaxation (sec. 1).** v_id >= v_obs. Exact int64 certificates give cap(W) >= depth(W) at
  W = 150, 300, 600, 1200. Continuum value: cap/W -> 0.5907, ratio >= 1.1814.
* **Lower bound, integrality relaxation K_L (sec. 5).** dxx + ceil(dyy) <= 3. Certified at W = 50..300, giving
  cap(W) >= 101, 135, 202 at W = 150, 200, 300 (measured 103, 137, 205). **Per-W rigorous ratio lower bound 1.3417
  in the limit.** The limit value 0.6708 rests on converged numerics.
* **Upper bound ratio <= sqrt 2 (sec. 3).** LB-R construction, re-derived and machine-checked. Structural obstructions
  (sec. 3.1) explain why simple explicit constructions cannot beat it: min-gluing never repairs a wall condition, and
  integer t = 3 pieces share no C^1 seams.
* **Best bracket: 1.3417 <= ratio <= 1.4142.** Measured 1.3629.
* **Gamma-bar (sec. 2).** It is a union of translated negative cones {A <= M(z_C) + (1 + r_C/2) I}, and its convex hull
  is {t <= 3}. So no convex relaxation beats the obstacle bound.
* **P3 (sec. 10.1), exact in Fractions.** All 1467 Ford pieces, the integer pieces and the 8 gaskets have Hessians on
  dGamma_3; every one is a Descartes circle of the band packing.

**Numerically supported (verified data, not proofs):**
* **Continuum Gamma-bar problem (sec. 4).** The monotone wide-stencil scheme reproduces cap = 0.6812-0.6814 vs 0.68147
  measured, h^2 + beta^2 = 1/2, and the pillar regime. Under exact Gamma-bar, u >= band comes out with no obstacle imposed.
* **u* closed form (sec. 7).**
  * Seam, Ford, wall and gasket pieces were reconstructed from the L3/L7/L10 laws.
  * The integer wall law is selected: consistency windows shrink to {0} by about x0.1 per level (sec. 7.5-7.7).
  * The left-wall family is consistent, and only P_0 touches the band at the cap corner (sec. 7.8).
* **C2 (sec. 10.2).** Corner rescaling R^n converges at rate exactly mu/lam = 0.3401.
* **P1b (sec. 10.3).** The barrier sandwich holds for all 113 pieces on their matched cells; the worst margin is 1.9e-3.
* **v_d, Lemma M' min construction.**
  * Corner-free window (sec. 12-13): coverage 0.9997, no undercut, top of supp(v - b) = h.
  * Full quadrant with L10's exact contact chains and LPS hexagons (sec. 15, 18), tiling everything except the truncated corner:
    * W = 4800: coverage 0.9988, min(v - u) -0.37/L, 0 undercut cells, (W) interior margin 0.925.
    * W = 7200: coverage 0.9990, min(v - u) -0.44/L, 0 undercut cells, (W) interior margin 0.933.
    * Top of supp at the centre: 0.68132 and 0.68116, vs h = 0.68140.
  * Overshoot (sec. 17): v - u > 1/L on 3.6% / 5.1% of the quadrant. In continuum units the excess is
    W-independent: 3.7% / 4.0% of the area has excess above 2e-4, and the maximum is 1.45e-3 / 1.48e-3.
    It sits in a few large acute gaps where v is the parents' min, the largest at xi 0.2-0.33, eta 0.42-0.59.
    "v matches u" therefore holds on the Ford, wall and band patches, not inside unfilled acute gaps.
* **L10's patch outlines (sec. 14).** For seam gap (-1, 0), 99.65% (P) and 99.98% (Y) of the data-labelled cells lie
  inside the predicted outlines, and every outlier is within 3 cells.
* **Cusp at S(-1/2) (sec. 16, 19).** Y is smooth and wide at S.
  * The data P_{-1/2} boundary tracks L10's regenerated outline within 4 lattice cells at every depth, at W = 4800 and
    7200. The distance is constant in cells, i.e. O(1/W).
  * The apparent slope drop 0.31 -> 0.20 was a measurement artefact: a lattice-width defect strip on xi = S_xi splits the
    labelled run.
  * The data are consistent with L10's log cusp but cannot separate it from a power law. The earlier p ~ 2 is withdrawn.
* **Centre-line "gap" (sec. 18).** It is a grid artefact: one grid column at xi = 0.5001, outside the quadrant. Coverage on
  xi <= 1/2 is 0.99998 (4800) and 0.999993 (7200), with only the truncated corner left. No hole and no omitted piece.

**Failures and withdrawn claims:**
* No explicit supersolution beats sqrt 2. The spline route gets stuck at the LB-R fixed point (sec. 8).
* K_L at W = 400/600 stalled and was stopped.
* The first wall-family "inconsistency" (sec. 7.2) was a root-finding artefact and is withdrawn (sec. 7.4).
* The vertical-crease kink reading is withdrawn.
* L10's (G3) disc is not usable as a domain: it undercuts by 12.6/L.

**Caveats on the v_d results:**
* (W) is checked numerically, not certified exactly, on domain boundaries.
* Chain polygon edges are straight.
* The construction is truncated: corner levels at 8-9; wall and seam depth at 4.
* The first LPS gasket level inside acute gaps is not added (sec. 17).
* Uncovered: only r < 0.003 at the corner (sec. 18).
* All v_d results are at two widths only.

## 1. Obstacle-relaxation lower bound (milestone 1)

### 1.1 Statement (proved)

Let v_obs be the minimal real function on the half-strip {1..W} x {1, 2, ...} with
v >= 0, Lap v <= 1 at every site, v = g := x(W+1-x) on the top sink row, v = 0 on the side sinks.
Then for every H, the identity on W x H satisfies v_id >= v_obs on the top half (and symmetrically
at the bottom), as long as supp v_obs fits (it occupies < H/2 rows here). In particular

    cap(W) >= depth(W) := number of rows from the top on which v_obs is not identically 0.

**Proof.** U_id has Lap U_id = e <= 3 and U_id >= B (Le Borgne-Rossin: Id = stab(Lap B + loads),
the odometer is >= 0). So v_id = U_id - B >= 0, and Lap v_id = e - Lap B. Lap B = 2 at all sites
(the side sinks have B = 0, consistent with B's formula), when B is evaluated with its own values on
the top/bottom sink rows; since U_id = 0 there, v_id = -B(x, sink) = g on those rows. Hence
Lap v_id <= 1 everywhere, v_id >= 0, boundary values as stated: v_id is in the relaxed class, so
it dominates its minimal element. (The minimal element exists: the class is closed under pointwise
min, since at a site where min(v1,v2) = v1, Lap min <= Lap v1.) Truncating the half-strip at a depth
below supp v_obs does not change v_obs (restriction/extension by 0 maps one class into the other).

Where v_id > 0 on a row, that row is not part of the frozen band; on the 4 widths checked below the
identity's cap equals (odometer depth) + 1 exactly, i.e. "cap" and "odometer support" are the same
thing up to the counting convention of `cap_rows`.

### 1.2 Exact-integer certificate (proved by computer for W = 150, 300, 600, 1200)

The floating-point v_obs is not itself a proof. `certify.py` builds an integer psi with
Lap psi >= K (K = 10^6) on D = {v_obs > 0}, psi = K g on the top sink, psi = 0 off D, all checked in
exact int64 arithmetic. Lemma: then K v >= psi on D for every v in the relaxed class (Lap(Kv - psi) <= 0
on D, Kv - psi >= 0 on the boundary of D, discrete minimum principle on the finite set D). psi is
floor(K phi) with Lap phi = 1 + 1e-5 on D (rounding costs at most 4 in Lap psi; slack min 7).

| W | certified depth (psi > 0) | identity odometer depth | identity cap_rows |
|---|---|---|---|
| 150 | 88 | 102 | 103 |
| 300 | 177 | 204 | 205 |
| 600 | 354 | 409 | 410 |
| 1200 | 708 | 818 | 819 |

So, rigorously, cap(W) >= 89, 178, 355, 709 for these W (every H large enough to hold both caps).
(`certificates.json`)

### 1.3 Continuum value (numerical, converged)

Primal-dual active set solve (`obstacle.py`, KKT violations <= 5e-9 in Lap, complementarity at round-off),
coarse-to-fine warm start. Free-boundary height on the centre column, sub-grid from sqrt(2 v) ~ (h - eta)
(fit on the last 7 rows):

| W | depth rows/(W+1) | h_fb at centre |
|---|---|---|
| 50 | 0.56863 | 0.58949 |
| 100 | 0.58416 | 0.58983 |
| 200 | 0.58706 | 0.59044 |
| 400 | 0.58853 | 0.59067 |
| 800 | 0.58926 | 0.59069 |
| 1600 | 0.59026 | 0.59068 |

Continuum obstacle cap: **h_obs = 0.5907 (+/- 1e-4)**, hence ratio >= **2 h_obs = 1.1814**.
Measured: cap/W -> 0.6815, ratio 1.3629. The relaxation loses 0.091 in cap/W (13%).

### 1.4 Why convex tightening is useless

Gamma-bar = {t <= 2 + m(z)} with m periodic under (2Z)^2 and max m = 1 (centres of the unit circles).
Its convex hull is {t <= 3} = {Lap <= 3}, which is exactly the relaxation already used. Any improvement
has to use the non-convex structure (t = 3 only at isolated z). See section 2.

## 2. Gamma-bar: normalisation check (verified)

`apollo.py` generates the band packing by Descartes reflections (lines x = 0, 2 carry their unit normal as
"curvature x centre"); curvatures 1, 4, 9, 12, 16, ... as in the brief; area fraction 0.989 at r >= 1/200.
`check_gamma.py`: least-squares quadratic fits of U_id on 24 x 24 windows of the W = 1200, H = 1800 identity
(top half, stride 4). On the 20983 windows with rms residual < 0.3, t - 2 - m(z) has max 0.0015 and
quantiles (1%, 50%, 99%) = (-0.001, 0.000, 0.0001): **every well-fitted patch lies on t = 2 + m(z)**
(on the boundary of Gamma-bar, as expected for a minimal function), none outside. The normalisation
{t <= 2 + m(z)}, (z, t) = ((a - b, 2c), a + b), m periodic under (2Z) x (2Z), is right.

Useful reformulation: t + |z - z_C| = 2 lambda_max(A - M(z_C)) with M(z) = [[z1/2, z2/2], [z2/2, -z1/2]], so

    Gamma-bar = {tr A <= 2}  u  U_C {A <= N_C},   N_C = M(z_C) + (1 + r_C/2) I,

a union of translated negative cones, one per circle (the floor t <= 2 is the r = 0 limit).
Convex hull of Gamma-bar = {t <= 3} (m is periodic with max 1), so **no convex relaxation beats the
obstacle problem of section 1**.

## 3. Rigorous upper bound: ratio <= sqrt 2 (Le Borgne-Rossin, re-derived and machine-checked)

V = B + T(y) + T(H + 1 - y), T(y) = (yb - y)(yb - y + 1)/2 for y <= yb, 0 for y > yb, with
yb = min{y : y(y+1)/2 >= max_x x(W + 1 - x)}.

Proof that V is admissible (integer, Lap V <= 3 with sink 0) when H >= 2 yb: T is integer and its second
difference is 1 for y <= yb and 0 for y > yb, so Lap V = 2 + 1[y <= yb] + 1[y >= H+1-yb] <= 3 (the two
indicators are disjoint for H >= 2 yb). Replacing V's own values on the sink by 0 only lowers Lap V where
those values are >= 0: on the side sinks V = T(y) + T(H+1-y) >= 0; on the top/bottom sink rows
V = -x(W+1-x) + yb(yb+1)/2 >= 0 by the choice of yb. Hence U_id <= V (minimality), and since U_id >= B,
U_id = B on rows yb .. H+1-yb: the odometer vanishes there, cap <= yb, and the band exists for H >= 2 yb.
yb/(W+1) -> 1/sqrt 2, so the switch ratio is <= sqrt 2 = 1.41421. Checked in exact integers for
W = 150 ... 4800 (`upper_sqrt2.py`, `upper_sqrt2.json`).

**Rigorous bracket so far: 1.1814 <= switch ratio <= 1.4142** (lower bound: section 1; the continuum
value 0.5907 of the obstacle problem is numerical, the per-W statements are certified).

### 3.1 Structural obstructions for better explicit constructions (proved, elementary)

* Min of blocks does not help at the wall. If V = min_i V_i with each V_i admissible on Z^2-like
  sense (Lap V_i <= 3 at the sites where V_i is active), the sink condition at a wall-adjacent site needs
  the active block to be >= 0 on the neighbouring sink site. In the continuum this reads
  min_i u_i >= 0 on the walls, i.e. **every** block is >= 0 on the walls. The block that contains the band
  must therefore satisfy the wall condition on its own; for a block of the form B + T(y) that forces
  T(0) >= 1/4, i.e. the LB-R depth 1/sqrt 2. Taking minima only intersects supports.
* Relative to the band, rank-one convex corrections are admissible only along the axes:
  (2,0,0) + tau l l^T has z = (2,0) + tau (cos 2th, sin 2th), and tau <= m(z) holds for small tau only if
  |cos 2th| = 1 (near (2,0) only the two unit circles centred (1,0), (3,0) matter).
* Pieces with integer Hessian and t = 3 differ by trace-zero (indefinite) matrices, so two such pieces
  can never share a C^1 seam along a line; they meet only at min-type (concave) kinks or at isolated
  contact points. C^1 seams need a trace jump (e.g. P0 = (2,1,0) over the band (2,0,0)).
So any construction beating sqrt 2 needs a genuinely 2-D piece arrangement (as the identity has: Y0 above
the centre crease, P0 below it, side pieces in between), not a min of simple blocks.

## 4. The continuum problem: formulation and numerical validation

### 4.1 Candidate scaling limit

u = minimal function on [0,1] x [0, rho] with u = 0 on the walls and D^2 u in Gamma-bar in the viscosity
sense (every smooth psi touching u from below has D^2 psi in Gamma-bar), optionally with the obstacle
u >= band = xi(xi - 1) (the continuum image of Le Borgne-Rossin's v_id >= 0). Using the union-of-cones form
of section 2, "D^2 u in Gamma-bar" = "at each point, D^2 u <= N_C for some circle C, or tr D^2 u <= 2".

### 4.2 Monotone wide-stencil scheme (`monotone.py`, `mono_nb.py`, `howard2.py`)

Grid h = 1/N. A <= N_C is imposed along the lattice directions e with |e| <= R (second differences with
truncated arms at the walls, so the scheme is monotone); the floor option is the 5-point Laplacian
<= 2 + floor. The minimal discrete solution is the least fixed point of u <- max(band, min_o T_o u)
(T_o monotone), reached by nested policy iteration (outer: option per point; inner: Howard on the
directional max, exact sparse solves), certified by the Gauss-Seidel residual (<= 5e-16 everywhere).
Variants:
* **outer(r0)**: circles with r >= r0 (all periodic copies with |z1| <= 5, |z2| <= 14) and floor r0.
  m' = max(r0, m_{r>=r0}) >= m, so Gamma' contains Gamma-bar: in the limit h -> 0 the minimal u is a
  lower bound on the Gamma-bar one (cap smaller). Finite R relaxes further (also a lower bound).
* **inner(r0)**: same circles, floor 0: Gamma' inside Gamma-bar (cap larger) once R -> infinity.
* **gz**: integer Hessians only (unit circles + the t = 2 lattice points (2Z)^2), no floor.
Sanity: outer(1) (= Lap <= 3) reproduces the obstacle value (0.5878 at N = 40, 0.5902 at N = 80).

### 4.3 Results (centre column; h = median of eta + sqrt(2v) on the stretch with v_etaeta = 1;
beta = crease, intersection of linear fits of v_eta on the v_etaeta = 2 and = 1 stretches)

Every solution has exactly the identity's centre-column structure: v_etaeta = 2 (Y0) from the wall to
beta, = 1 (P0) from beta to h, = 0 (band) below; and **h^2 + beta^2 = 1/2 to <= 1e-4 in every run**
(`colstats.json`). Cap heights h (measured: 0.68147, beta 0.1885-0.1890):

| variant | R | N=40 | N=80 | N=160 |
|---|---|---|---|---|
| outer r0=1/4 | 2 | 0.67710 | 0.67712 | 0.67705 |
| outer r0=1/4 | 3 | 0.67812 | 0.67787 | 0.67775 |
| outer r0=1/4 | 4 | 0.67900 | 0.67808 | 0.67784 |
| outer r0=1/9 | 2 | 0.68005 | 0.67966 | |
| outer r0=1/16 | 3 | 0.68194 | 0.68139 | 0.68121 |
| outer r0=1/16 | 4 | 0.68347 | 0.68177 | 0.68139 |
| inner r0=1/4 | 3 | 0.68252 | 0.68184 | 0.68160 |
| inner r0=1/4 | 4 | 0.68415 | 0.68241 | 0.68187 |
| gz (integer Hessians) | 2 | 0.68085 | 0.68057 | 0.68047 |
| gz | 3 | 0.68657 | 0.68617 | 0.68608 |

Reading (numerical, not proved): values decrease with N (wide-stencil error, roughly 1/N^1.5) and increase
with R and with smaller r0, as they should. outer(1/16) sits at ~0.6812-0.6814 (N -> inf), inner(1/4) at
~0.6816-0.6819: **the measured 0.68147 is bracketed by the continuum relaxations to ~3e-4**.
The integer-Hessian-only model gz is clearly too stiff (>= 0.686 and rising with R): the Ford pieces
(circles of radius 1/4 and below) lower the cap by >= 0.005.

### 4.4 Square and pillar regime from the same continuum problem (full rectangle, inner r0=1/16, R=3, N=80)

| rho | centre block width (continuum) | height | identity fit (W=1200): width, height |
|---|---|---|---|
| 1.00 | 0.4125 | 0.4125 | 0.4170, 0.4171 |
| 1.10 | 0.2875 | 0.5625 | 0.3020, 0.5741 |
| 1.20 | 0.1875 | 0.7125 | 0.1870, 0.7311 |
| 1.30 | 0.0625 | 0.8875 | 0.0720, 0.8881 |
| 1.35 | 0.0125 | 0.9625 | 0.0145, 0.9670 |

(grid resolution 1/80 = 0.0125). The continuum problem reproduces the whole phase diagram (square, linear
pillar laws, pinch near 1.36, cap) with no fitted input.

### 4.5 Is u >= band a consequence? (task 1)

Full rectangle rho = 1.5, no obstacle imposed:
* outer(r0) (floor r0 > 0): u dips below the band in the middle by 1.6e-3 (r0 = 1/4), 3.3e-4 (1/9),
  1.8e-4 (1/16) at N = 40; N = 80 gives 1.5e-3 for r0 = 1/4. The dip shrinks with the floor.
* inner(r0) (exact floor t <= 2) and gz: **no dip** (min(u - band) = 0 to 1e-16), and the solution equals
  the obstacle solution.
So numerically the obstacle is implied by Gamma-bar plus the walls; the dip is an artefact of the
relaxed floor. (Not proved: near the band point z = (2,0) Gamma-bar is degenerate, (1+e) band is itself
admissible, so no local maximum-principle argument works; the mechanism is global, through the caps.)
The 1.5 xi(xi-1) strip profile never appears.

## 5. Integrality relaxation K_L: a much better rigorous lower bound

### 5.1 Lemma (proved)

Let Phi be a real function on the W x H grid with Phi = 0 on the sink, and suppose that at every
interior site x with Phi(x) > B(x)

    dxx Phi(x) + ceil(dyy Phi(x)) > 3          (dxx, dyy = axis second differences, sink values 0).

Then Phi <= U_id everywhere.

**Proof.** Suppose M = max(Phi - U_id) > 0, attained at x0 (interior, since both vanish on the sink).
Phi(x0) > U_id(x0) >= B(x0) (Le Borgne-Rossin), so the hypothesis applies at x0. Phi - M <= U_id with
equality at x0, hence dxx Phi(x0) <= dxx U_id(x0) and dyy Phi(x0) <= dyy U_id(x0). U_id is integer,
so dxx U_id, dyy U_id are integers with sum e(x0) <= 3, and
dxx Phi + ceil(dyy Phi) <= dxx U_id + dyy U_id <= 3 at x0. Contradiction. []

Equivalently U_id lies in K_L = {U >= B, U = 0 on sink, for each x some integer n with
dxx U <= 3 - n, dyy U <= n}, which is closed under min; its minimal element U_L is <= U_id.
K_L is strictly inside the obstacle class (it implies Lap U <= 3). Its continuum version is
Gamma_L = {a + ceil(b) <= 3} (c free), a union of boxes {a <= 3 - n, b <= n}; it contains Gamma-bar
(check: m(z) <= dist(z1, 2Z) because m is 1-Lipschitz and vanishes on the lines x in 2Z, and
{t <= 2 + dist(a - b, 2Z)} = {a + ceil(b) <= 3}). Pointwise, this is the most one can extract at a
touching point: the only constraint on an integer U at a single site is that its second differences are
integers with dxx + dyy <= 3 (diagonal differences are unconstrained there).

### 5.2 Computation and certificate

U_L = minimal element of K_L = the monotone scheme of section 4 at N = W + 1 (lattice units), axis
directions only, options n in [-10, 13] (`kl.py`). Certificate (`certify_kl.py`): P = floor(K Phi),
K = 2^40, Phi = max(B, U_L + eps chi), eps = 1e-8, chi = |x - (xc, 1)|^2 - C <= 0 (adds 2 eps to both
second differences, so the fixed-point equality becomes strict); the lemma's condition is checked on P in
exact int64 (D1 + K ceil(D2/K) > 3K wherever P > K B). A sabotaged Phi (+1 where v > 0.5) is rejected
(484 violations). For W = 150, U_L <= U_id holds directly against the stored identity (to 3e-10 float
round-off; the certificate itself is exact).

Every K_L solution has the identity's centre-column structure (dyy U = 2, then 1, then 0) and
h^2 + beta^2 = 1/2 again.

### 5.3 Results

| W | K_L odometer depth (rows, certified) | identity odometer depth | h_L (sub-grid, centre column) | beta_L | h^2 + beta^2 |
|---|---|---|---|---|---|
| 50 | 33 | | 0.67010 | 0.22549 | 0.49988 |
| 100 | 67 | | 0.67081 | 0.22353 | 0.49996 |
| 150 | 100 | 102 | 0.67087 | 0.22341 | 0.49997 |
| 200 | 134 | 136 | 0.67085 | 0.22349 | 0.49999 |
| 300 | 201 | 204 | 0.67079 | 0.22368 | 0.50000 |

(certificates: `kl_cert_*.json`, all exact checks passed; W = 400, 600 appended below when done.)

**Continuum K_L value: h_L = 0.6708 +/- 1e-4** (W = 100 ... 300 agree to 8e-5; the discrete depth sits
~1 row above the continuum free boundary). Hence **switch ratio >= 2 h_L = 1.3417**, versus 1.1814 from
the obstacle problem and the measured 1.3629: the integrality relaxation closes 87% of the gap.
What K_L ignores: the cross term (c free) and the smaller circles; its crease sits at beta_L = 0.2235
instead of the measured 0.1885, and h^2 + beta^2 = 1/2 converts that into the 0.0106 cap deficit.

Status of the claim: per-W bounds are proved (exact certificate). The limit statement
liminf cap/W >= 0.67086 rests on the numerically observed convergence of the discrete K_L problems
(a monotone, consistent scheme for the continuum Gamma_L problem), not on a proof.

## 6. Summary: bracket on the switch ratio (cap/W -> 0.68147, ratio 1.3629 measured)

| bound | cap/W | ratio | status |
|---|---|---|---|
| obstacle (Lap <= 3, v >= 0) | 0.5907 | 1.1814 | proved per W (certified W = 150..1200); limit numerical (converged 2e-5) |
| **integrality K_L** (dxx + ceil dyy <= 3) | **0.6708** | **1.3417** | proved per W (certified W = 50..300); limit numerical (converged 1e-4) |
| outer continuum relaxations of Gamma-bar | 0.6812-0.6814 | 1.3624-1.3628 | numerical lower bound for the continuum Gamma-bar problem |
| measured | 0.68147 | 1.3629 | |
| inner continuum (circles r >= 1/4, floor 0) | 0.6819 (R=4, N=160) | 1.3638 | numerical, R -> inf not reached |
| integer-Hessian-only continuum | >= 0.686 | >= 1.372 | numerical |
| explicit integer V (LB-R) | 0.7071 | 1.4142 | proved for all W |

Best rigorous bracket: **1.3417 <= ratio <= 1.4142**, with the lower end proved at each certified W
(cap(W) >= 101, 135, 202 rows at W = 150, 200, 300; measured 103, 137, 205) and its limit value
resting on converged numerics of the K_L problem. Without that numerical step the fully proved
statement is per-W only.

What failed / open:
* No explicit construction beats sqrt 2. Section 3.1 explains why simple ones cannot: min-gluing never
  repairs a block's wall condition, and t = 3 integer pieces share no C^1 seams. The identity escapes through
  the (0, 2, c) wall layer with continuously varying c (rational c needs periodic patterns), Y0 in a thin
  wedge and Ford pieces around the crease (see the Hessian map at W = 1200: (0, 1.9, c) along the top,
  (1, 2, 0) wedge, (2, 1, 0) below, Ford (1.25, 1, +-0.5) and (1.33, 0.75, +-0.5) at the sides).
  A wall-layer block 3 C(y,2) + y Psi(x) with Psi concave integer is admissible (Lap <= 3) and vanishes on
  the top sink, but it cannot be glued to the band block by min or by C^1 seams.
* Continuum barrier (max of quadratics with Hessians outside Gamma-bar) cannot certify anything at all:
  a single such piece either has a > 2 (then it cannot beat the band at the centre, given the side walls)
  or b > 0 (then {q > band} is unbounded). The useful certificates are the non-quadratic ones of section 5.

K_L at W = 400 and 600 was stopped after 26 CPU-minutes without converging: the nested policy iteration
stalls into its Gauss-Seidel fallback at these sizes. Per the orchestrator, no further K_L sweeps.
The bound stands on W <= 300 (certified) and the converged continuum value 0.6708.

## 7. Candidate solution u* from the closed form (orchestrator task, in progress)

Code: `ustar/`. `seam_solver.py` is L3's, copied verbatim. `seam.py` rebuilds S, int S and int S_xi S_eta at every
Farey point (depth 8 under each unit interval, c in [-30, 0]) with constant tau, and `pieces.py` builds
q_c, P_c, Y_c from them (L7 sec. 1 conventions, top-left quadrant, c <= 0).

Checked:
* Reconstruction: beta = 0.1889392312, h = 0.6813970699. The wall laws at n = 0..3 and the centre law
  R(0) + 1/8 = h^2/2 hold to 1e-16.
* (a) Every P_c / Y_c Hessian (5882 pieces, k <= 20) lies on dGamma-bar: |t - 2 - m(z)| <= 1e-9 (the 1e-9 is
  the precision of the circle list). True by construction: they are Ford-circle centres.
* (c) Every tangent contact is exactly C^1. |gap| <= 2e-16 over 3073 P_c/Y_c pairs, 6132 P/P and 6132 Y/Y
  Farey-neighbour pairs (c >= -12); P_n and Y_n touch their walls (min on the wall = 0, n = 0..12);
  P_0 - [xi(xi-1) + (eta-h)^2/2] = 0 identically (`contacts_check.py`). This confirms the reconstruction is
  exact; it is not independent of the seam laws.
* LPS fillability: every Farey triple (a, mediant, b) of P (and of Y) pieces gives a triangle of the three
  pairwise contact points. All 3060 (c in [-6, 0]) are acute, angles in [53.26, 67.38] deg, identical for P
  and Y (`triangles.py`, `triangles.json`). So the interior Apollonian triangulation that LPS
  (Cor. 1.4 / Thm 7.2) fill such triangles with exists in each; that is where interior-circle pieces such as
  (4/3, 3/4, +-1/2) (curvature 12, seen in the W = 1200 Hessian map) live. Their quadratics are then fixed
  by tangency to the three corner pieces.
* Data, W = 4800 (`hesslabel.py`): take sample points whose window-averaged (60 x 60) Hessian identifies a
  closed-form piece to L1 distance < 0.01 (32% of samples; i.e. points well inside a patch). The closed-form
  piece's value matches U/L^2 within 0.277/L everywhere, median 0.155/L. So the linear and constant parts
  from int S and int S_xi S_eta are confirmed, not only the Hessians. The few label pairs flagged as
  non-tangent neighbours (1-3 samples each) are non-neighbour fractions with a small unresolved patch between
  them: resolution artefacts, not evidence of non-tangent contacts.
* A global formula does not exist in the simple sense: neither min nor max over the pieces reproduces u (far
  pieces with large |c| go to -inf). u* must be assembled patch by patch.

Wall layers: the structural gap.
* Between consecutive Y_n wall contacts the top wall carries a second Ford family, (1/k^2, 2, p/k) (circles
  tangent to the line x = -2), plus its gaskets. The left wall carries (2, 1/k^2, p/k) likewise. L3/L7's
  system does not contain these. In the data, u = eta^2 + eta psi(xi) holds to 1e-5 over the first 60 rows
  at xi = 0.125, 0.25, 0.375, 0.5 (`walllayer.py`). Patches with Hessian on the wall lines cover about 0.5%
  (top) and 1.7% (left) of the quadrant cap at 16-32 window resolution.
* `wallfamily.py` builds the top-wall family recursively. Each wall piece W_{p/k} is fixed by gap = 0 with
  its two Farey parents (level 0: Y_n, Y_{n+1}) plus min on the wall = 0, i.e. 3 equations for 3 unknowns.
  On [-1, 0] and [-2, -1] to depth 4:
  * 22 of 26 nodes: unique valid solution; wall contacts ordered; contacts inside the domain; triangles
    acute (53.8-67.4 deg).
  * 4 nodes have no valid solution: c = -3/4, -5/4, -1/5, -9/5, all children of an integer Y_n at depth
    2-3. The tangency equations do have solutions there, but the contact points lie above the wall
    (eta < 0) or the wall contact falls outside its parents' range.
  * Reading: near the Y_n wall-touch points, the wall pieces cannot meet their parents by tangency inside the
    domain. All wall pieces have b = 2, and L7's Lemma 1 allows concave creases exactly along e2 when b = 2.
    So the wall layer is presumably glued partly by vertical min-creases, not only by tangencies. Its geometry
    is then not fixed by tangency laws; it needs the minimality (obstacle-like) condition at the wall.
* What this means for the closed form: the seam laws use the walls only through "Y_n touches the top wall"
  (S2c), i.e. min of Y_n on the wall = 0. That is consistent with the data (one-sided wall gaps, L7 sec. 5).
  Whether a complete admissible wall layer exists next to these Y_n is not yet shown. That is the one place
  where u* could still fail.

Not done yet: the monotone-scheme residual of the assembled u* (it needs the wall layer and the gasket
fillings) and the left-wall family.

### 7.1 Kink criterion (Pegden-Smart viscosity sense, per orchestrator, 2026-12-12 16:06)

The viscosity sense is Pegden-Smart 1708.09432, Prop. 5, with Gamma_3 = Gamma-bar here:
* a smooth phi touching u from below has D^2 phi in Gamma_3;
* a smooth phi touching u from above has D^2 phi in the closure of the complement.

A solution of D^2 u in dGamma_3 then has **no kinks of either sign**:
* concave kink: -M|x|^2 + p.x touches from above with Hessian in int Gamma_3;
* convex kink: +M|x|^2 + p.x touches from below with Hessian outside Gamma_3.

At a C^1 rank-one crease between A and B in dGamma_3, test Hessians satisfy <= min(A, B) from below and
>= max(A, B) from above, and both conditions hold by downward closure.

So the check on u* is:
1. every piece in dGamma_3;
2. u* C^1 everywhere, i.e. every adjacency is a tangency;
3. u* = 0 on the walls;
4. regularity at the accumulation sets: seam, corners, cap tip.

This **withdraws my reading in 7** that the wall layer could be glued by vertical concave creases (Lemma 1 of
L7 allows such creases only as concave min-kinks, and these are excluded by the subsolution side).

### 7.2 Wall family: tangency-only construction is inconsistent (robust)

`wallsearch.py` searches all solution branches; `wallroots.py` finds all real roots of the two conics by
dense scan plus Newton.
* **No branch assignment gives a consistent top-wall Ford family on [-1, 0] or [-2, -1], already at
  depth 3.** Consistent means: wall contacts ordered, both child-parent contacts in the domain (eta >= 0).
* The dead ends are always the nodes next to an integer Y_n wall contact: -3/4, -5/4, then -1/5, -9/5.
* Shifting the Y_n wall offsets by delta = +-1e-4, +-1e-3, +-1e-2 (relaxing the integer wall law) does
  not restore consistency. So **this is not evidence against the integer wall law**; the tangency-only
  model of the wall layer is what fails.

Data (W = 4800, 12-window Hessians next to Y_{-1}'s wall contact xi = 0.2911):
* The wall Ford pieces are present: W_{-3/4} ~ (0.06, 2, -0.75) at xi 0.31-0.33, W_{-2/3} = (0.11, 2, -0.67),
  and others with c ~ -0.78, -0.73, -0.70, -0.64.
* W_{-3/4} sits where the second root predicts (wall contact xi = 0.3259). But that root's tangency points with
  both parents lie above the wall (eta = -0.035 and -0.012). In the domain it therefore does not meet its
  parents at C^1 contacts.
* In the first ~8 rows the data shows a = 0 +- 0.06, b = 2 and c varying continuously in xi. This is the
  degenerate line family (0, 2, c) (eta(eta + 2c xi + alpha)), i.e. u = eta^2 + eta psi(xi), the analogue of
  q_c on the seam.
* Depth of the top of the W_{-2/3} patch at xi = 0.345: 86 / 142 / 180 rows at W = 2400 / 4800 / 7200, i.e.
  0.036 / 0.030 / 0.025 L. Inconclusive: it shrinks in L units but is measured away from the touch point.

**Reading.** Near each Y_n wall contact the wall pieces are separated from their Farey parents by the
degenerate layer u = eta^2 + eta psi(xi). Its Hessian is (eta psi'', 2, psi'), which lies on dGamma_3 only at
eta = 0 or where psi'' = 0. Whether this layer survives in the continuum (thickness O(L) in lattice units) or is
a lattice boundary layer (O(1) rows, or o(L)) decides whether u* as "pieces + tangencies" can be C^1 at the walls.
* If it survives, items 2 and 3 of 7.1 need an explicit wall construction that is not a Ford tangency tree.
* If it vanishes, the wall Ford patches must reach the wall with contacts accumulating there, and the
  tangency tree above must be replaced by contacts on the wall itself.
Either way, **criterion item 2 at the walls is the open point**. The seam side (P/Y families, interior
triangles) passes every check made.

### 7.3 Y_n does reach the wall (thickness of the wall layer at the touch points)

`ustar/touchdepth.py`: Y_n = (1, 2, n) is an integer quadratic, so its cells are detected exactly
(dxx = 1, dyy = 2, |dxy| = |n| on a 3 x 3 block). The table gives the minimum depth of the Y_n patch over
columns within 0.01 L of the closed-form touch point xi_n, as rows (depth/L) and the column where it is attained.

| W | Y_-1 (xi_n = 0.29110) | Y_-2 (0.15686) | Y_-3 (0.08156) |
|---|---|---|---|
| 1200 | 7 (0.0058) at 0.29059 | 7 (0.0058) at 0.15654 | 10 at 0.08077 |
| 2400 | 13 (0.0054) at 0.29030 | 12 (0.0050) at 0.15618 | 7 at 0.08205 |
| 4800 | 8 (0.0017) at 0.29098 | 13 (0.0027) at 0.15643 | 12 at 0.08186 |
| 7200 | 15 (0.0021) at 0.29079 | 14 (0.0019) at 0.15651 | 13 at 0.08221 |

The gap between Y_n and the wall stays at 7-15 rows while L grows sixfold, so depth/L -> 0. The touch column
agrees with the closed form to <= 7e-4. So **Y_n touches the wall in the continuum, at the predicted point**
(S2c, the input of the integer wall laws, confirmed directly), and the degenerate layer is a lattice boundary
layer, at least at the touch points.

That makes the failure in 7.2 sharper. The wall Ford pieces next to Y_n (W_{-3/4}, W_{-5/4}, ...) exist in the
data, but tangency with both Farey parents puts their contact points above the wall. Either their contacts with
Y_n and the neighbouring wall piece lie on the wall itself (a boundary contact, not an interior tangency), or
the Farey-parent assignment near a wall-touch point differs from the LPS strip picture. Open; this is the item
that blocks "u* C^1 everywhere" (criterion 2 of 7.1) at the walls.

### 7.4 CORRECTION to 7.2: the wall family is consistent on [-1, 0]; the failure was numerical

At c = -3/4 the two tangency conics are nearly tangent, and the 2-D grid scan of `wallroots.py` missed a close pair of
roots. `ustar/wall1d.py` solves each node as nested 1-D problems instead:
* parametrise W_c by its wall-touch point xw (min on the wall = 0 fixes gx and r0);
* solve ge(xw) from tangency to one parent;
* bracket xw on gap with the other parent.

Results (depth 4, exhaustive over branches):
* **[-1, 0], exact integer wall law: consistent.** All 15 nodes have exactly one admissible root: wall-touch
  ordered, both contacts inside the domain. Touch points:
  -4/5: 0.298839, -3/4: 0.310444, -5/7: 0.324628, -2/3: 0.337523, -5/8: 0.351708, -3/5: 0.368471,
  -4/7: 0.383945, -1/2: 0.395551, -3/7: 0.407156, -2/5: 0.422630, -3/8: 0.439394, -1/3: 0.453578,
  -2/7: 0.466473, -1/4: 0.480658, -1/5: 0.492263.
  The contact heights repeat in a mirrored pattern (e.g. -4/5: (0.00774, 0.01161) vs -1/5: (0.01161, 0.00774)).
* **Data (W = 7200, window-60 maps) agrees:**

  | c | data (window 60) | closed form |
  |---|---|---|
  | -3/2 | 0.2239 | 0.22398 |
  | -4/3 | 0.2604-0.2623 | 0.26127 |
  | -3/4 | 0.307-0.309 | 0.31044 |
  | -2/3 | 0.3363-0.3368 | 0.33752 |
  | -1/2 | 0.3951-0.3963 | 0.39555 |

  The window estimator is biased by the wedge shape. All patch tops shrink with W.
* **Wall law forced, not just accepted (on [-1, 0]):** shifting both Y_n constants by delta = +-1e-3 (so min of Y_n
  on the wall = delta) makes the very first node unsolvable. A finer delta scan is running.
* **[-2, -1]:** the same solver fails after 5 nodes (c = -9/5 is found, a later node has no root). Being diagnosed
  with a finer xw grid; possibly the same near-endpoint miss.

The obstruction reported in 7.2 is withdrawn for [-1, 0].

### 7.5 Exact-branch wall solver: consistent on [-1,0], [-2,-1], [-3,-2]; the wall law is selected

`ustar/wallexact.py`: for fixed wall-touch xw, gap(W, F) is a quadratic polynomial in ge, so both branches are in
closed form. No more missed near-double roots; the [-2,-1] failure in 7.4 was one of them.

Depth 4, exhaustive over branches (`wallexact_D4.json`):

| interval | delta = 0 | +1e-5 | -1e-5 | +1e-4 | -1e-4 |
|---|---|---|---|---|---|
| [-1, 0] | **consistent** (15/15) | fails at -4/5 | fails at -4/5 | fails at -3/4 | fails at -3/4 |
| [-2, -1] | **consistent** (15/15) | fails at -9/5 | consistent | fails at -7/4 | fails at -9/5 |
| [-3, -2] | **consistent** (15/15) | fails at -11/4 | fails at -11/4 | fails at -8/3 | fails at -8/3 |

delta = shift of the Y_n constants, i.e. min of Y_n on the wall = delta (delta = 0 is the integer wall law
R = 1/2(I_xi^2 - S_xi^2), resp. the eta version). At depth 3, |delta| <= 1e-5 was still consistent (on [-1,0]).
So the admissible window in delta shrinks with depth. Depth 5 with 1e-6 and 1e-7 is running.

Reading:
* **The top-wall Ford family exists, is C^1-consistent (every adjacency a tangency inside the domain), and
  matches the data, given the closed-form Y_n.**
* **Its consistency selects the integer wall law**: deviations of the Y_n wall offsets are rejected, with a
  tolerance that shrinks with the depth of the wall tree. This is the forcing direction the orchestrator asked
  about, shown numerically to depth 4 (5 running), not proved.
* The failure modes at delta != 0 are of two kinds: no root at all ('inf'), or a branch whose gap reaches a
  minimum |gap| ~ 4e-7 .. 8e-6 without changing sign (near-double root). The second kind means delta moves a
  tangency off the real axis.

### 7.6 Scheme residual of the assembled u* (centre column + quadrant cap, wall layer from data)

`ustar/residual.py`, `residual.json`. Setup:
* u* is the closed-form piece wherever the W = 7200 window-60 Hessian identifies one. Library: 993 pieces, i.e.
  P_c, Y_c with c in [-12, 0] and k <= 12, the 30 wall pieces of 7.5, P_0, band. That covers ~31-33% of grid points.
* Elsewhere u* takes the data value U/L^2.
* Operator: the inner scheme of section 4 (circles r >= 1/16, floor 0, R = 3), full width by mirror symmetry,
  eta < h - 4/N.
* Residual |T u - u| in units of h^2:

| N | data, all points (median / 99% / max) | u* patch interiors | u* at patch edges | u* unlabelled |
|---|---|---|---|---|
| 80 | 0.0009 / 0.039 / 0.110 | 0 / 0 / 0 | 0.078 / 0.22 / 0.22 | 0.004 / 0.10 / 0.13 |
| 160 | 0.0001 / 0.032 / 0.102 | 0 / 0 / 0 | 0.24 / 0.71 / 0.90 | 0.003 / 0.37 / 0.84 |
| 320 | 0.0005 / 0.032 / 0.101 | 0 / 0 / 0 | 0.25 / 2.6 / 3.5 | 0.002 / 1.4 / 2.6 |

* **Patch interiors: residual exactly 0** at all N. Each closed-form piece is an exact fixed point of the scheme,
  since its Hessian lies on dGamma-bar.
* **The data itself is a near fixed point**: median <= 1e-3 h^2, max 0.10 h^2, flat in N.
* **Patch edges: not a clean test.** No edge stencil is entirely closed-form: the window labelling leaves a band of
  ~30 cells unlabelled along every boundary. The edge residual therefore measures the O(1/L) data-model offset
  (~0.25/L, matching the value checks of 7) divided by h^2; that is why it grows like N. It carries no information
  about the C^1 gluing.
* A clean edge test needs patch boundaries built from the model: the sector geometry at each tangent contact plus
  the LPS gasket fillings. Not done.

Status of the orchestrator's criterion (7.1):
1. every piece's Hessian in dGamma-bar: **verified** (by construction; P/Y families and the wall family);
2. C^1 everywhere:
   * **verified at every tangent contact** of the constructed families: seam Farey tree, P_c/Y_c, P_0/band,
     top-wall tree to depth 4 on [-3, 0];
   * **not verified as a complete tiling**: gasket fillings, left wall, and the edge geometry are assumed from
     LPS/data;
3. u* = 0 on the walls: touch points verified (Y_n, wall family); between touches, the wall layer is the
   accumulating wall family;
4. accumulation sets (seam, corner, cap tip): not addressed beyond what L3c/L7 proved for the seam laws.

### 7.7 Window analysis: the integer wall law is selected (windows shrink to {0} geometrically)

`ustar/wallbisect.py`, `wallbisect_-1.json`, `wallbisect_-2.json`. delta = common shift of the Y_n constants (min of
Y_n on the wall). The window [delta_-, delta_+] is the set of delta for which the wall tree is consistent to depth D,
found by bisection with every ancestor held at the same delta. Gap scale = max |gap| along a node's admissible
branch at delta = 0. Self-similar: identical at all nodes of a level.

| interval | D | delta_+ | delta_- | centre | width | centre/width | gap scale at depth D |
|---|---|---|---|---|---|---|---|
| [-1,0] | 1 | 1.78e-3 | < -1e-2 | | | | 5.45e-3 |
| | 2 | 4.53e-4 | -6.26e-4 | -8.7e-5 | 1.08e-3 | -0.080 | 6.06e-4 |
| | 3 | 4.87e-5 | -5.05e-5 | -8.9e-7 | 9.92e-5 | -0.009 | 6.73e-5 |
| | 4 | 4.87e-6 | -4.87e-6 | 0 | 9.74e-6 | 0.000 | 7.48e-6 |
| | 5 | 5.05e-7 | -5.05e-7 | 0 | 1.01e-6 | 0.000 | 8.31e-7 |
| [-2,-1] | 1 | 7.50e-4 | < -1e-2 | | | | 2.25e-3 |
| | 2 | 1.91e-4 | -2.21e-3 | -1.0e-3 | 2.40e-3 | -0.42 | 2.50e-4 |
| | 3 | 1.98e-5 | -1.20e-4 | -5.0e-5 | 1.40e-4 | -0.36 | 2.78e-5 |
| | 4 | 2.05e-6 | -1.24e-5 | -5.2e-6 | 1.45e-5 | -0.36 | 3.09e-6 |

(Bisection resolution: ratio 1.05.)

* **Gap scale per level: exactly x 1/9** (5.45e-3, 6.06e-4, 6.73e-5, 7.48e-6, 8.31e-7). Window width per level:
  x ~0.09-0.1. Width/scale stays O(1) (0.9-1.6). So, as the orchestrator noted, each window is set by its own node's
  gap scale.
* **Centring.**
  * [-1,0]: the windows are centred; centre/width -> 0.
  * [-2,-1]: the windows are lopsided (centre/width ~ -0.36, constant), but the centre shrinks with the width
    (-1.0e-3, -5.0e-5, -5.2e-6). It goes to 0, not to some delta* != 0.
* **Conclusion (numerical): the infinite wall tree is consistent only at delta = 0.** Consistency of the C^1 top-wall
  Ford layer therefore selects the integer wall law exactly. Extrapolated: window ~ 1e-3 x 10^-(D-2) -> {0}.
* **Fold at the integer contacts.** Follow the chain W_{-1/2}, W_{-2/3}, W_{-3/4}, ... toward Y_{-1}'s touch point
  0.291102 (touches 0.395551, 0.337523, 0.310444, 0.298839, 0.294110, 0.292248). The two tangency roots in ge at the
  admissible xw are separated by 6.96e-2, 2.32e-2, 7.74e-3, 2.58e-3, 8.60e-4, 2.87e-4: **ratio exactly 1/3 per step**.
  The configuration approaches a double root (fold) at the integer wall contact. This is why the 2-D scan missed roots
  there, and it is the bifurcation structure a proof of S2c has to handle. On the generic interior nodes the roots are
  transversal (the orchestrator's probe: slope ~5e-4 per unit xw at -4/5).

### 7.8 Left-wall family and the cap corner (orchestrator's (c), plus item 4 of (b))

`ustar/leftwall.py` (`leftwall_D4.json`): the exact-branch solver run in swapped coordinates (P_n plays Y_n's role).
Wall pieces have Hessian (2, 1/k^2, c).
* **Consistent to depth 4 on [-1, 0] and [-2, -1]** (15/15 nodes each, unique admissible roots, all contacts in
  the domain), with the exact integer wall law.
* P_n wall touches: P_-2 at eta = 0.162536, P_-1 at 0.323177, P_0 at 0.681397 = h, the cap corner.
* q - band > 0 at every contact of every wall piece (smallest values come from the pieces next to the corner).

Cap corner (0, h) (`ustar/cornerchain.py`): the chain W_{-1/m} accumulates at P_0's wall touch.

| piece | wall touch eta | P_0 contact (xi, eta) | h - eta_contact | gap(W, band) |
|---|---|---|---|---|
| W_-1/2 | 0.502287 | (0.17911, 0.62169) | 5.97e-2 | 1.78e-3 |
| W_-1/3 | 0.601793 | (0.07960, 0.66150) | 1.99e-2 | 1.98e-4 |
| W_-1/4 | 0.648229 | (0.03317, 0.67476) | 6.63e-3 | 2.20e-5 |
| W_-1/5 | 0.668130 | (0.01327, 0.67919) | 2.21e-3 | 2.45e-6 |
| W_-1/6 | 0.676238 | (0.00516, 0.68066) | 7.37e-4 | 2.72e-7 |
| W_-1/7 | 0.679432 | (0.00197, 0.68115) | 2.46e-4 | 3.02e-8 |
| W_-1/8 | 0.680660 | (0.00074, 0.68132) | 8.19e-5 | 3.35e-9 |

* h - eta shrinks x 1/3 per step: the same fold rate as at the top-wall integer contacts.
* **gap(W, band) > 0 for every corner piece**, and equals 1/2 (h - eta_contact)^2 exactly. So no wall piece touches
  the band: W - b >= gap > 0 everywhere. Only P_0 touches the band, along eta = h, where P_0 - b = 1/2 (h - eta)^2
  identically.
* min of W - b on the segment from each wall touch to its P_0 contact is 0, attained at the wall, where u = b = 0.
* **Item 4 (strict positivity, growth at the cap edge), model-level:**
  * inside the cap, u* - b > 0 on every constructed piece;
  * u* - b vanishes only on the band line eta >= h and on the side wall (where u = b = 0);
  * at the cap edge the growth is exactly quadratic, 1/2 (h - eta)^2, on the P_0 patch;
  * near the corner the adjacent wall pieces sit at heights >= 1/2 (h - eta_contact)^2 above b, with contacts
    approaching the corner geometrically.
  * This is consistent with L9's discrete growth (c - y)^2/2. Positivity on the patches is shown here only at the
    contacts and along the constructed segments, not on full patch polygons (geometry not built).

### 7.9 Toward model-built geometry: gasket pieces confirmed, patch shapes not yet determined

* **Patches meet only at points.** No kinks are allowed (7.1). Two tangent pieces whose Hessian difference is
  indefinite agree in value and gradient only at their contact point: along the zero lines of the difference the
  gradients differ. So such patches can share only the contact point, never a boundary segment; segments are possible
  only across rank-one (PSD) differences (e.g. P_0/band). The tiling is a packing of patches touching at points, with
  a residual set in between, as in LPS.
* **Simple triangulation guess fails** (`ustar/tritest.py`, `gasket.py`).
  * (i) Seam gaps with vertices (z_ab, S(a), S(b)): the new contacts z_am, z_mb are not on the edges; relative
    distance up to 0.14 (P) and 4.1 (Y). Expected: P_a meets the degenerate seam piece q_a along the whole line
    xi = S_xi(a) (rank-one difference), not at the point S(a).
  * (ii) Interior gaps of mutually tangent triples (P_a, P_m, P_b): the gasket piece does exist, with the
    Descartes-circle Hessian (curvatures 12, 28, 76 for the first triples) and linear part fixed by three
    tangencies. But its contacts are not on the edges of the contact triangle (edge parameters t up to 1.62, i.e.
    outside the segment). So patches are not "the triangle of a piece's three contacts".
* **Gasket pieces vs data** (`ustar/gasketdata.py`, W = 4800, window-60 Hessian match):
  * P-side curvature 12, (4/3, 3/4, -1/2) in triple (-1, -1/2, 0): one of its two linear-part roots matches the data
    within 0.244/L on all 322 matched cells (the other root is off by 4.6/L).
  * Curvature 28, (8/7, 25/28, -9/14) and (8/7, 25/28, -5/14): within 0.18-0.41/L on 27 and 22 cells (several roots
    close; small patches).
  * Y-side analogue (25/28, 8/7, -9/14): within 0.11-0.26/L on 5 cells.
  * Others: no matching cells at this window.
  * So **the LPS interior fill exists in the identity with the model's values** (orchestrator's step 2, done as a
    spot check).
* **Not done: patch shapes**, hence no unfilled-area-per-depth, no Cantor-part segment sums, and no clean model-only
  residual. Either of these would fix the shapes: LPS's explicit description of patch shapes in an Apollonian
  triangulation (paper needed), or a numerical route, i.e. the monotone scheme restricted to the model's Hessians,
  whose solution's patch labels then give the shapes.
* (b)4, top of supp(u* - b) on the centre column: exactly h = 0.6813970699, since P_0 - b = 1/2 (h - eta)^2 there
  and the column above is Y_0/P_0 (section 4 and L7).

## 8. Finite-piece C^{1,1} supersolutions (orchestrator route (i), Pegden-Smart style): first attempt

`super/spline.py`: C^1 piecewise-quadratic spline v on the quarter [0, 1/2] x [0, H].
* Mesh: criss-cross triangulation, one quadratic per triangle.
* Linear constraints: C^1 across every interior edge (value at 3 points, gradient at both ends); even symmetry about
  xi = 1/2; C^1 glue to the band b = xi(xi-1) on eta = H; v >= 0 on both walls, via nonnegative Bernstein
  coefficients (a sufficient condition).
* Each triangle's Hessian is constrained to one chosen cone of Gamma-bar: tr <= 2, or A <= N_C as a 2x2 PSD
  constraint.
* If feasible, v is a C^{1,1} supersolution with finitely many pieces. With L9's comparison, u <= v, so
  h_inf <= H.

Results (numerical solver status only; SCS, since Clarabel fails on the redundant equalities):
* Sanity: all triangles in the P_0 cone (A <= diag(2,1)) reproduces LB-R: feasible at H = 0.7072, infeasible at 0.7000.
* Cone assignment copied from the fine numerical continuum solution (rescaled or not): infeasible even at 0.7072
  on 4x6 and 8x12 meshes. A coarse triangle cannot carry the fine structure (wall layers, Ford pieces) with one
  cone.
* Continuation from LB-R (re-assign each triangle to the cone with the largest margin for the current Hessian):
  stuck at 0.7072. LB-R puts every Hessian at the apex of the P_0 cone, so it is a fixed point of the greedy
  reassignment, i.e. a local optimum of the combinatorial cone choice.
* Hand-designed seeds (Y_0 cone in a top-centre block, floor cone in a top layer, P_0 elsewhere), 8x12 mesh:
  one seed (beta = 0.28 H, xi > 0.25, layer 0.08 H) is feasible down to H ~ 0.7068 (ratio ~1.4137, just below
  sqrt 2 = 1.41421). The other 5 seeds are infeasible at 0.7072. Not certified: solver status
  "optimal_inaccurate", no exact verification yet.

**Status: no useful finite-piece upper bound yet.** The obstruction is combinatorial, not analytic. Beating LB-R
needs the right arrangement of cones near the top wall: Y-type pieces over the centre, a wall layer, side pieces.
A greedy or data-copied assignment does not find it.
Options:
* a mixed-integer search over a small cone menu per triangle (MISOCP; no solver installed here);
* building the coarse stages from the model's own pieces (P_0/Y_0/P_n/Y_n + wall trees), with spline
  placeholders only in the gaps: needs the patch geometry of 7.9;
* local mesh refinement at the top wall.

## 9. Local-min test (orchestrator, for Lemma M finite-depth supersolutions)

Question: is u locally the min of its model pieces, so that v_d = min{q_i on D_i} over finitely many exact pieces
is a supersolution with top(v_d) = h? Data: W = 4800, units of 1/L. A uniform finite-size offset of about -0.25/L
is present on every patch (the on-patch medians are -0.1 .. -0.3); read the numbers relative to it.

* `ustar/localmin.py` (`localmin.json`), neighbourhood = 2 x patch diameter, 75 pieces: seam P/Y with c in [-2,0] and
  k <= 8, wall families on [-2,0] to depth 3, gasket roots, P_0.
  * **Small pieces pass:** min(q - u) >= -0.4 for every patch of diameter <~ 0.015.
  * **Large pieces fail at this scale**, with continuum-size dips:

    | piece | min(q - u) | piece | min(q - u) |
    |---|---|---|---|
    | P_-1 | -121 | Wleft_-1/2 | -147 |
    | P_0 | -85 | Wleft_-2/3 | -29 |
    | Y_-1 | -67 | P_-1/2 | -22 |
    | Y_0 | -53 | Wleft_-3/2 | -19 |
    | P_-2 | -33 | Wtop_-1/2 | -11 |
    | P_-2/3 | -7.9 | gasket(-1,-1/2,0), data-matching root | -5.4 |

    The dips are attained far from the patch, typically at the edge of the 2 x diameter box.
* `ustar/localmin2.py` (`localmin2.json`), exact distance from the Hessian-matched patch, for the 8 largest seam pieces:
  * min(q - u) stays at the on-patch offset (-0.19 .. -0.29) out to 48-96 lattice cells (0.01-0.02 in xi, eta);
  * it falls to -0.4 .. -2.4 at 192 cells (0.04), a genuine continuum dip.
  * So **u is locally the min of its pieces only in tight neighbourhoods** (~0.01-0.02 here, larger for larger
    patches). Lemma M domains D_i must be tight dilations of the patches, not 2 x diameter boxes.
* `ustar/gapmin.py`, gasket gaps: on the cells of the gasket patch (curvature 12 and 28), min of the three parents
  minus u.

  | gap | cells | min | median | max |
  |---|---|---|---|---|
  | (P_-1, P_-1/2, P_0) | 26012 | -0.19 | +1.75 | +3.41 |
  | (P_-1, P_-2/3, P_-1/2) | 7085 | -0.22 | +0.01 | +0.29 |
  | (P_-1/2, P_-1/3, P_0) | 4831 | -0.25 | -0.06 | +0.17 |

  **So the min of the parents is >= u (up to the offset) inside these gaps.** It is an admissible placeholder fill there,
  as the orchestrator's plan needs.

Reading: the Lemma M route is viable, but only with tight domains D_i around the true patches. For gaskets these are
LPS's Apollonian triangles (now described in docs/literature.md, Addendum 2). The seam and wall gaps need their own
shapes (L10). Gap placeholders = min of the three parents passes the test in the three gaps checked.

## 10. Checklist items for L9's Theorem I (orchestrator's narrower tasks)

### 10.1 P3: every piece's Hessian is on dGamma_3, certified exactly (`ustar/p3_exact.py`, `p3_exact.json`)

All in Fractions.
* **Ford pieces:** 1467 pieces with k = 2..40, c in [-3, 0]. Circle ((1/k^2, 2p/k), 1/k^2), with centre_x = r
  (tangent to x = 0) and exactly tangent to the circles of both Farey parents. It is therefore the Descartes circle
  of (parent, parent, line x = 0), a member of the band packing, and A = m(C) is on dGamma_3. The Y pieces, the top
  wall pieces and the left wall pieces are the images of these circles under the packing symmetries:
  * top wall: (x, y) -> (x - 2, y);
  * Y: (x, y) -> (-x, y), i.e. the reflection x -> 2 - x followed by the translation by -2;
  * left wall: x -> 2 - x.

  0 failures.
* **Integer pieces (k = 1):** (2, 1, n), (1, 2, n) have a + b = 3. Witness: the integer quadratic
  x^2 + y(y-1)/2 + n x y (and its mirror), with Lap = 3.
* **Gaskets:** 8 triples checked. Each is an exact Descartes circle (rational centre, integer curvature), exactly
  tangent to all three parents and not tangent to x = 0:

  | triple | curvature | Hessian |
  |---|---|---|
  | (-1, -1/2, 0) | 12 | (4/3, 3/4, -1/2) |
  | (-2, -3/2, -1) | 12 | (4/3, 3/4, -3/2) |
  | (-1, -2/3, -1/2) | 28 | (8/7, 25/28, -9/14) |
  | (-1/2, -1/3, 0) | 28 | (8/7, 25/28, -5/14) |
  | (-1/3, -1/4, 0) | 52 | (14/13, 49/52, -7/26) |
  | (-1, -3/4, -2/3) | 52 | (14/13, 49/52, -19/26) |
  | (-2/3, -3/5, -1/2) | 76 | (20/19, 73/76, -23/38) |
  | (-3/4, -5/7, -2/3) | 148 | (38/37, 145/148, -53/74) |

* **No piece outside the packing.**

### 10.2 (C2) Corner self-similarity (`ustar/corner_c2.json`)

Rescaling: R^n q := q_{c0-n}(lam^n x)/lam^{2n} + n xi eta. This maps the level-n piece of a family back to cross
term c0. lam = 0.5199592250, mu = 0.1768232388.

For the P and Y Ford families, base fractions c0 in (-1, 0] with k <= 8, n = 0..15:
* max over c0 of |coeffs(R^{n+1}) - coeffs(R^n)| (linear part and constant) goes 5.99e-2, 2.04e-2, 6.92e-3, ...,
  5.63e-9. **Ratio 0.3401 at every step = mu/lam = 0.340071**;
* the rescaled coefficients stay bounded and converge (max |coeff| -> 0.9352).

The wall families and gaskets are fixed by their parents through covariant tangency equations, so they inherit this.
Not tabulated separately: I only built the wall trees on [-3, 0].

### 10.3 P1b: barrier sandwich on the matched patches (`ustar/p1b.py`, `p1b.json`)

Check: max(2 xi(xi-1), 2 eta(eta - 3/2)) <= q <= 0 for the closed-form q, on each piece's Hessian-matched patch cells
at W = 4800. Pieces: seam P/Y with c in [-2, 0], k <= 8; P_0; wall families on [-2, 0] to depth 3; the gasket roots
that match the data.
* **Passes for all 113 pieces.**
* Worst margins: max q = -1.88e-3 (Wtop_-8/5), min(q - barrier) = +3.02e-3 (Wleft_-2/5).
* Gaskets have large margins: q <= -0.145, q - barrier >= +0.24.
* Caveat: checked on the matched cells (patch interiors at window resolution), not on full patch closures.

## 11. Data side of the seam-gap geometry (for L10), W = 7200

`ustar/gapmap.py` (`gapmap_7200.json`, plot `gapmap_7200.png`): per-cell piece labels from the window-24 mean Hessian
(L1 < 0.01) against Ford P/Y (k <= 12), the exact gaskets of 10.1, and the band. Region xi in [0.14, 0.5],
eta in [0.08, 0.5]. Also the model seam S(c), c in [-1, 0], and the model Farey contacts.

![gap map](gapmap_7200.png)

What is in the P-side seam gaps of [-1, 0] (counts are cells at W = 7200):
* **Every patch is a curvilinear triangle with cusped vertices** (LPS's Apollonian triangles), for Ford and gasket
  pieces alike. The white straight lines inside the big patches are lattice-level phase lines of the periodic
  patterns, not continuum creases.
* **The model Farey contacts sit at shared vertices**:
  * P_-1|P_0 at (0.358, 0.502): the bottom tip of P_-1 / left foot of P_0;
  * P_-1|P_-1/2 at (0.269, 0.369);
  * P_-1/2|P_0 at (0.447, 0.369);
  * P_-2/3|P_-1/2 at (0.335, 0.303);
  * P_-1/2|P_-1/3 at (0.389, 0.311).
* **Gaskets fill the gaps between P triangles, below the seam**, exactly the circles certified in 10.1:
  * curvature 12 for (P_-1, P_-1/2, P_0): 79715 cells, xi 0.32-0.39, eta 0.36-0.44;
  * curvature 28: (-1, -2/3, -1/2) and (-1/2, -1/3, 0);
  * curvature 52: (-1/3, -1/4, 0) and (-1, -3/4, -2/3);
  * curvature 76: (-2/3, -3/5, -1/2);
  * curvature 148: (-3/4, -5/7, -2/3).

  No unexpected Hessians were seen.
* **The model seam runs through a thin band of tiny high-k P/Y pieces.** Y triangles sit above it and P triangles
  below it; 74872 cells with Hessian near (1, 1, c) (the degenerate family) lie along it.
* **P_a vs q_a:** the P_a patches extend well to the right of xi = S_xi(a):

  | piece | S_xi(a) | patch right edge xi |
  |---|---|---|
  | P_-1 | 0.2066 | 0.334 |
  | P_-1/2 | 0.3612 | 0.4236 |
  | P_-2/3 | 0.2933 | 0.3276 |
  | P_-1/3 | 0.4282 | 0.4690 |

  So the patch is not bounded by the line xi = S_xi(a). That line enters only as the axis of the P_a tip (below).
* **Tips at the seam** (`ustar/tips.py`, window 12; distance from S(c) to the nearest matched cell, tip direction as
  an angle from +xi, eta down):

  | c | S(c) | Y_c dist (rows, 7200 / 4800) | P_c dist /L (7200 / 4800) | P_c tip dir |
  |---|---|---|---|---|
  | -1 | (0.2066, 0.1516) | 5.7 / 6.9 | 0.0097 / 0.0092 | 93 deg |
  | -3/4 | (0.2576, 0.1985) | 12.1 / 6.4 | 0.0034 / 0.0021 | 98 deg |
  | -2/3 | (0.2933, 0.2202) | 5.9 / 11.6 | 0.0057 / 0.0070 | 95 deg |
  | -1/2 | (0.3612, 0.2323) | 4.9 / 6.7 | 0.0094 / 0.0081 | 91 deg |
  | -1/3 | (0.4282, 0.2374) | 7.2 / 5.5 | 0.0063 / 0.0080 | 86 deg |
  | -1/4 | (0.4595, 0.2242) | 14.1 / 7.6 | 0.0031 / 0.0043 | 79 deg |
  | -3/5 | (0.3317, 0.2409) | 2.5 / 0.9 | 0.0010 / 0.0008 | 113 deg |
  | -2/5 | (0.3939, 0.2488) | 2.5 / 2.2 | 0.0001 / 0.0008 | 149 deg |

  * **Y_c reaches S(c)** within a few lattice rows, not growing with W.
  * **The P_c tip points straight down from S(c)** (85-98 deg for the large pieces), i.e. along the line xi = S_xi(c),
    where P_c - q_c = (xi - S_xi)^2/2k^2 vanishes.
  * But the measured P_c tip stops about 0.006-0.010 L below S(c) for c = -1, -1/2, -1/3, -2/3, with no clear W-trend.
    This is inconclusive: a cusp narrower than the window is invisible, so the detection distance of a cusp tip can be
    O(1) in L units. It needs an exact (window-free) test along the line xi = S_xi(c).

## 12. First numerical v_d (Lemma M' min construction), corner-free window

Window xi in [0.2, 0.5], eta in [0.15, 0.7] (touches no wall). W = 4800, units 1/L; the uniform offset is about -0.25.
`ustar/vd.py` uses disc domains, `ustar/vdhull.py` convex-hull domains.
* Pieces: model only. Ford P_c, Y_c at Farey depth <= 3 in [-1, 0]; the integer P_-1, P_0, Y_-1, Y_0; the
  first-level gaskets (P side), as Descartes circles with 3 tangencies, the root chosen by a geometric rule;
  the band on eta >= h.
* Domains: the piece's vertex set (contacts with its parents, plus S(c)), as a disc or as the convex hull, dilated
  by rho about its centroid.
* v = min over the pieces whose domain contains x.

| domains | rho | coverage | min (v - u) | 99% (v - u) | dips < -1 (cells, by piece) | top supp(v - b), centre |
|---|---|---|---|---|---|---|
| discs | 1.00 | 0.88 | -3.83 | +15.7 | P_0: 1154 (above the crease, xi ~ 0.5, eta ~ 0.15) | 0.6813 |
| discs | 1.30 | 0.98 | -13.1 | +10.3 | P_-1 10648, P_-1/2 3401, Y_0 3048, P_0 1154, ... | 0.6813 |
| hulls | 1.00 | 0.53 | **-0.28** | +0.62 | none | 0.6807 |
| hulls | 1.15 | 0.62 | -2.67 | +0.91 | P_0 130, P_-1 71 | 0.6813 |
| hulls | 1.30 | 0.69 | -10.1 | +1.12 | P_-1 774, P_0 771, P_-1/2 395 | 0.6813 |

Reading:
* With the tight hull domains the min construction is clean: **v >= u everywhere it is defined**, up to the uniform
  offset. The top of supp(v - b) on the centre column is h to grid resolution.
* But coverage is only 53%. The big Ford pieces (P_0, P_-1, P_-1/2, Y_0) have patches much larger than the hull of
  their contact vertices: the patches are cusped Apollonian triangles reaching far past the vertex triangle.
* Any enlargement large enough to cover them makes the big pieces undercut their neighbours: P_0 above the
  Y_0/P_0 crease; P_-1 inside P_0's region near (0.39, 0.56).
* **So v_d needs the true patch outlines of the big Ford pieces**, i.e. LPS's Apollonian curves (1/3-Bezier
  recursion), with L10's cusp data at S(a) (L10 2.3). Generic dilations do not work, and the data rules out the
  cheap shortcut.

## 13. v_d from L10's exact contact chains: end-to-end check on the corner-free window

`ustar/vdchain4.py` (`vdchain4_3_{4,8}.json`, plot `vd_chain.png`; earlier stages `vdchain.py` .. `vdchain3.py`).
Window xi in [0.2, 0.5], eta in [0.15, 0.7], W = 4800, units 1/L. Everything is model-only: L10's l10core for the
seam and Ford pieces, my exact-branch wall solver for both wall families. No data enters the construction.

Domains (v = min over the domains containing x):
* **Ford P_a, Y_a** (Farey depth <= d = 3 in [-1, 0], plus the integer pieces): the polygon S(a) -> z_{a,c} over the
  Farey-neighbour chains of a on both sides, down to D past the parents.
  * P_0 also passes through its left-wall-family contacts, down to the corner (0, h), and the band edge eta = h.
  * P_-1 passes through its left-wall contacts and its wall touch (0, 0.3232).
  * Y_-1 and Y_0 pass through their top-wall touches.
* **Acute gaps:** every P-side and Y-side Farey contact triangle (z_am, z_mb, z_ab) down to depth d + D with diameter
  > 3e-4. Piece = min of the three parents.
* **Wall families** (left wall on [-1, 0], top wall on [-1, 0], depth 4):
  * piece domain = triangle (wall touch, contact with parent a, contact with parent b);
  * gap = contact triangle with the min of the three.
* **Seam gaps** at depth d: the polygon S(a) -> P_a chain -> z_ab -> P_b chain -> S(b) -> seam arc back to S(a), and
  its Y-side mirror. Piece = min(P_a, P_b, Y_a, Y_b).
  * **L10's (G3) disc of radius 2.17 (dX + dY) is NOT usable as a domain.** It is a valid enclosure, but it spills
    into the neighbouring Ford patches, where min(P_a, P_b, Y_a, Y_b) undercuts u by up to 12.6/L (113k cells,
    vdchain3).
* **Band** on eta >= h.

Results:

| stage | D | coverage | min (v - u) | undercut cells (< -1) | (W) margin | top supp(v - b), centre |
|---|---|---|---|---|---|---|
| Ford + acute gaps (vdchain) | 4 / 8 | 0.941 / 0.918 | -0.89 / -0.28 | 0 / 0 | 0.94 / 0.93 | 0.68132 |
| + left-wall family (vdchain2) | 4 / 8 | 0.992 / 0.969 | -0.89 / -0.28 | 0 / 0 | 0.94 / 0.93 | 0.68132 |
| + top wall, depth-d seam discs (vdchain3) | 4 / 8 | 1.000 / 1.000 | -12.6 / -12.6 | 112819 (all in discs) | 0.97 | 0.68132 |
| **+ seam-gap polygons (vdchain4)** | 4 / 8 | **0.9997 / 0.9997** | **-0.37 / -0.37** | **0** | **0.937 / 0.935** | **0.68132** |

The uniform finite-size offset is about -0.28 (q01 = -0.279); median v - u = -0.18; q99 = +3.98, attained in the
gasket gaps, where v is the min of the three parents and sits above u, as it may.

(W) margin = fraction of covered cells where the active piece is more than 2 grid cells inside its own domain, or a
tied piece is.

**Reading.** With L10's exact contact chains as domains, the min construction built from the model alone:
* reproduces the verified identity on the whole window, to the uniform O(1/L) offset;
* has no undercut anywhere;
* has 99.97% coverage; the only uncovered cells are at the window corner (0.20, 0.158), next to the [-2, -1] interval,
  which is not built;
* puts the top of supp(v - b) at h on the centre column, to grid resolution.

This is the end-to-end numerical check of L10's construction the orchestrator asked for.

Not yet a proof. The polygon edges are straight between consecutive contacts, which is exact only up to the
acute-gap triangles (G1). Condition (W) is not certified exactly (93.5% of cells have the interior margin; the rest
are on domain boundaries, where Lemma M' needs a tied interior witness). The corners and the [-2, -1] side are
outside the window.

## 14. Test of L10's predicted patch outlines (seam gap (-1, 0)) against W = 7200

`ustar/test_outline.py` (`test_outline.json`). Input: L10's lines/L10/patch_outlines_-1_0.json (branch
claude/line-L10-seam-fill, commit 6adc4ae), built from contact points and the LPS Apollonian-curve recursion only.
Data labels: window-8 mean Hessian within L1 0.03 of (5/4, 1, -1/2) (P_-1/2), (1, 5/4, -1/2) (Y_-1/2), and the
curvature-12 gasket (4/3, 3/4, -1/2).

| | P_-1/2 | Y_-1/2 |
|---|---|---|
| predicted outline xi range | [0.2693, 0.4472] | [0.3360, 0.4012] |
| predicted outline eta range | [0.2323, 0.3688] | [0.1976, 0.2429] |
| data-labelled cells near the outline | 324319 | 30651 |
| **fraction of labelled cells inside the outline** | **0.9965** | **0.9998** |
| labelled cells outside: distance in cells (median / 99% / max) | 1 / 2.2 / 2.8 | 1 / 1 / 1 |
| fraction of the outline interior labelled | 0.936 | 0.867 |
| closed-form piece minus u on the patch (1/L): min / median / max | -0.24 / -0.22 / -0.18 | -0.25 / -0.24 / -0.23 |

* Every data cell of these patches lies inside L10's predicted outline up to <= 3 lattice cells.
* The interior is filled except for a boundary band, consistent with the window erosion (w/2 = 4 cells along the
  perimeter) and with the cusp at S(m), which no window resolves.
* The piece values sit at the uniform finite-size offset.
* Fill region of (-1, -1/2, 0): all 4041 curvature-12 gasket cells nearby lie inside L10's fill_abm region
  (fraction 1.0000).

**L10's outlines are confirmed by the identity to lattice resolution.**

## 15. Model-only v_d on the full quadrant (both walls, corner), W = 4800 and 7200

`ustar/vdfull.py` (`vdfull_*.json`, plot `vd_full_7200.png`). Quadrant xi in (0, 1/2], eta in (0, 3/4].
Levels [-n-1, -n], n = 0..NL-1, from l10core: c < -1 is evaluated exactly through X(c-n) = lam^n X(c),
Y(c-n) = mu^n Y(c), which is L10's Proposition K. Per level:
* Ford P/Y, Farey depth <= d = 3, plus the integer pieces, with contact-chain polygons (D = 4). The integer pieces are
  closed through their wall-family contacts and wall touches; P_0 also through the band corner (0, h).
* Acute gaps: **L10's exact LPS hexagons** Z = z_ab + c(r) Lam H(r) (P side; Y side swapped, with Lam_Y), down to
  depth d + D. Piece = min of the three parents.
* Seam gaps at depth d: Jordan polygons, with min(P_a, P_b, Y_a, Y_b).
* Left- and top-wall Ford families (exact-branch solver, depth 4):
  * (touch, parent contacts) triangles;
  * their contact triangles;
  * **wall gaps**: (touch_i, contact_{i,i+1}, touch_{i+1}) with min of the two pieces.
* Band on eta >= h.

| W | levels | domains | coverage | min (v - u) | q01 (offset) | undercut (< -1) | (W) margin | top supp(v - b), centre | corner coverage, r < 0.005 / r >= 0.005 | wall strips (0.01), left / top |
|---|---|---|---|---|---|---|---|---|---|---|
| 4800 | 8 | 2041 | 0.9988 | -0.37 | -0.275 | **0** | 0.925 | 0.68132 (h = 0.68140, grid 6e-4) | 0.63 / 1.00 | 0.999 / 0.997 |
| 7200 | 9 | 2171 | 0.9990 | -0.44 | -0.249 | **0** | 0.933 | 0.68116 (grid 5.6e-4) | 0.88 / 1.00 | 1.000 / 0.998 |

(4 levels without wall gaps: coverage 0.980, wall strips ~0.5, nothing inside r < 0.04 of the corner.)

* **No undercut anywhere on the quadrant at either W.** The minimum (in a seam-gap polygon near c = -3/4) is
  -0.37 / -0.44, i.e. the uniform finite-size offset (q01 -0.275 / -0.249 in units 1/L), which is O(1/W) in
  continuum units.
* **The only uncovered cells (0.1%)** are one grid column at xi = 0.5001 outside the quadrant, plus the innermost
  r < 0.005 of the corner (below the resolved levels). Sec. 18 corrects the earlier "near (0.49, 0.34)", which was the centroid of this set.
* **v_d's support ends at h** on the centre column.
* **Taken together:** a construction with no fitted inputs (L3c/L10 laws, LPS hexagons, Farey contact chains, wall
  trees) reproduces the verified identity on the whole quadrant to O(1/W), with no undercut.

Caveats (unchanged):
* chain polygon edges between consecutive contacts are straight; the acute gaps are now exact hexagons;
* (W) is not certified exactly at domain boundaries;
* corner levels beyond 8-9, and wall/seam depths beyond 4, are truncated.

## 16. Cusp check at S(-1/2) (L10's prediction), numerically supported only, and inconclusive for P

Test: L10 predicts P_{-1/2} meets S(-1/2) in a cusp tangent to xi = S_xi, while Y_{-1/2} has a smooth horizontal boundary there.
Method (ustar/cusp.py, ustar/cusp2.py): Hessian labels on the identity at W = 4800 and 7200 (window w = 4 and 8 cells),
width of the labelled run on each row at distance delta below S(-1/2). Output: ustar/cusp_4800.json, cusp_7200.json.

Y_{-1/2}: labelled from delta = 2 cells, width about 310 cells at S (W = 7200), shrinking upward away from S.
Wide at S, no pinch. Consistent with a smooth boundary through S. This part agrees with L10.

P_{-1/2}: the first raw fit gave width ~ delta^p with p = 1.97 (w = 4) and 2.86 (w = 8) at W = 7200, which looked like a cusp.
That fit is an erosion artefact: a window-w label loses about w cells of width, so raw width = true width - O(w) and
the log-log slope near the first labelled row is inflated. With the erosion added back (width + w) and fitting only delta < 0.02 L:

| W | w | linear slope d(width)/d(delta) | log-log exponent of width + w |
|---|---|---|---|
| 4800 | 4 | 0.311 | 0.89 |
| 4800 | 8 | 0.306 | 0.94 |
| 7200 | 4 | 0.190 | 0.91 |
| 7200 | 8 | 0.200 | 1.04 |

Reading: at fixed W the corrected width is linear in delta (exponent about 1), i.e. a wedge at lattice resolution,
not delta^2. But the wedge slope is not converged: it falls from about 0.31 to about 0.20 between W = 4800 and 7200
(same continuum window). A true continuum corner would give a W-independent slope; a cusp would give a slope that keeps
falling to 0 as W grows. The data are compatible with the cusp, with a lattice smoothing layer of width that scales like a fixed number of cells,
but do not establish it. Two W values cannot tell slope -> 0 from slope -> c > 0.
Status: Y smooth at S is supported. P cusp is not confirmed and not refuted. The previously quoted p of about 2 is withdrawn.
Deciding it would need W = 9600+ or a direct comparison of P's boundary with the predicted tangency curve.

## 17. Overshoot of v_d: area where v - u > 1/L (orchestrator's last item)

From the saved full-quadrant v_d - u grids of sec. 15 (same runs: W = 4800, 8 levels; W = 7200, 9 levels;
units 1/L; quadrant grid, stride 3 / 4). Fractions are of the whole quadrant (xi in (0, 1/2], eta in (0, 3/4]).

| W | v - u > 1/L | > 2/L | > 5/L | continuum excess > 2e-4 | > 5e-4 | > 1e-3 | > 2e-3 | max excess (continuum) |
|---|---|---|---|---|---|---|---|---|
| 4800 | 0.0361 | 0.0176 | 0.0018 | 0.0373 | 0.0134 | 0.0022 | 0 | 1.45e-3 |
| 7200 | 0.0513 | 0.0301 | 0.0074 | 0.0399 | 0.0143 | 0.0024 | 0 | 1.48e-3 |

* The lattice-unit fraction grows with W. The continuum-unit fractions and the maximum are stable across W,
  so the overshoot is a genuine O(1) continuum gap error, not a finite-size effect.
* It is concentrated in 4 (W = 4800) or 7 (W = 7200) connected regions. The larger ones are:
  * xi 0.20-0.33, eta 0.42-0.59: area 0.026 / 0.033, max 1.5e-3;
  * xi 0.31-0.41, eta 0.39-0.47: area 0.008 / 0.012, max 8e-4;
  * xi 0.36-0.43, eta 0.13-0.18: area 0.002 / 0.005, max 4.8e-4;
  * xi 0.11-0.13, eta 0.23-0.26: max 2.8e-4.

  These are the bright acute-gap triangles of vd_full_7200.png, where v is the parents' min.
* **First LPS gasket level inside each acute gap: not done.** Adding it means building the gasket pieces in every
  acute hexagon (P and Y side, all levels), splitting each hexagon into the child's domain and the three new
  sub-gaps, and rerunning. That is more than the one-hour budget, so I skipped it per the instruction. How much it would shrink the
  overshoot is not measured.

## 18. The "centre-line gap near (0.49, 0.34)": a grid artefact, case (a)

From the saved coverage grids of sec. 15. The uncovered set at each W has exactly two connected components:

| W | component | cells | area (continuum) | extent |
|---|---|---|---|---|
| 4800 | corner | 19 | 7.4e-6 | xi, eta <= 0.0027 |
| 4800 | last grid column | 1091 | 4.3e-4 | xi = 0.50010, eta in [0.0002, 0.6813] |
| 7200 | corner | 8 | 2.5e-6 | xi, eta <= 0.0012 |
| 7200 | last grid column | 1227 | 3.8e-4 | xi = 0.50007, eta in [0.0001, 0.6812] |

* The column component is the single grid column whose centre is (i st + 1)/L > 1/2. That is outside the quadrant
  xi in (0, 1/2], where the domains end at the symmetry line. Above eta = h it is covered by the band, which is defined
  everywhere. Its area is h st / L, one grid stride wide.
* On xi <= 1/2, coverage is 0.99998 at W = 4800 and 0.999993 at W = 7200. Only the corner cells remain, and they shrink as levels are added.
* "(0.49, 0.34)" was the **centroid** of the uncovered set: that column (mean eta = h/2 = 0.34) plus the corner cells.
  It was never a place. I misreported it in sec. 15 and to the orchestrator as a localised gap.
* **Verdict: (a).** There is no hole and no omitted piece. The construction tiles the quadrant up to the truncated corner.

## 19. Overlay of the data P_{-1/2} patch on L10's regenerated outline (commit 3e45dee, 30 chain steps)

`ustar/overlay.py` and `ustar/overlay2.py` (outputs `overlay_*.json`, `overlay2_*.json`). The outline is copied to
`ustar/l10/patch_outlines_-1_0_3e45dee.json`.
Method: for each row at depth delta below S(-1/2), take the model horizontal cut [ml, mr] of P.patch_m. Then take the
outermost P-labelled cells (window 4) within +-12 cells of the cut, and record unlabelled runs inside the span separately.

| delta | delta (cells) 4800 / 7200 | model cut (cells) 4800 / 7200 | offset left, right (cells, + = data inside) 4800 | 7200 |
|---|---|---|---|---|
| 0.003 | 14 / 22 | 4.5 / 5 | +3, -1 | -4, -3 |
| 0.005 | 24 / 36 | 7 / 10 | +3, 0 | -3, -3 |
| 0.010 | 48 / 72 | 15 / 22 | +3, 0 | -3, -2 |
| 0.015 | 72 / 108 | 25 / 37 | +4, 0 | -3, -2 |
| 0.020 | 96 / 144 | 36 / 54 | +1, -1 | -3, -2 |
| 0.030 | 144 / 216 | 64 / 96 | +1, 0 | -3, -2 |

All rows from 3 cells to delta = 0.03: W = 4800 offL median +1 (5-95%: 0..3.4), offR 0 (-1..0); W = 7200 offL -3 (-4..-2), offR -2 (-4..-1).

* **The data boundary tracks L10's outline to within 4 lattice cells on both sides, at every delta, at both W.** The offset
  has no trend in delta and is constant in cells, so the continuum distance scales like 1/W. This passes the
  orchestrator's test. The sign differs between the two W (data 0-3 cells inside at 4800, 2-4 outside at 7200), which is
  within window erosion (w/2 = 2) plus cell-centre rounding. I do not read anything into it.
* **This explains the 0.31 -> 0.20 slope of sec. 16, as a measurement artefact.** At W = 7200 a vertical unlabelled
  strip, 8 cells wide at window 4 (so about 4 columns of actual defect), runs at xi = 0.3611 = S_xi(-1/2). It goes
  from 19 cells below S down through the whole patch and is present on 251 of 267 rows. Sec. 16 measured the labelled
  run **nearest S's column**, so at 7200 it counted only one half of the split patch. At W = 4800 a 4-cell strip at
  xi = 0.3590 appears only from 77 cells below S, so the nearest run there was the whole patch for delta < 0.016.
  Measured as the outer span, the data follow the model cut (+-4 cells) at both W, and the 0.20 value disappears.
  Sec. 16's P slope numbers should be read with this correction.
* **The defect strip is lattice-scale.** Its width in cells is the same order at both W, so it has zero continuum width
  and does not affect u. Its Hessian label at window 4 is about (1, 1, -1/2), a window straddling a phase shift of the
  period-2 P pattern. I did not resolve its exact lattice structure. Its position (on the vertical through S(m) at 7200,
  2e-3 left of it at 4800) is an observation only.
* **Log versus power law:** the model width/delta drifts from 0.22 (delta = 0.003) to 0.44 (delta = 0.03) over this window.
  The data match it up to the constant cell offset. A +-4-cell offset swamps the difference between delta/ln(1/delta)
  and delta^p at delta below about 0.005, so the data cannot separate the two laws. They are consistent with L10's log cusp
  and support it in the sense that matters: the boundary is the model boundary to O(1/W).
