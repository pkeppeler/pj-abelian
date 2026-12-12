# L6: continuum formulation and rigorous bounds

Conventions as in `docs/brief.md`. B(x) = x(x - W - 1) (the band), v = U - B (odometer of
Le Borgne-Rossin, v_id >= 0). Lattice units unless stated; continuum xi = x/(W+1), eta = y/(W+1).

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
