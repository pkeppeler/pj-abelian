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
