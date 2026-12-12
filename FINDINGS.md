# Findings log

Newest first. Every entry says what is measured, derived (with the argument) or conjectured.

## 2026-12-12 (later): the baseline model becomes a serious candidate

* **Correction (measured, checked by orchestrator after L3 flagged it).** A linear fit of the 10 caps
  W = 840..7200 gives cap = 0.681425 W + 0.86, slope +/- 0.000055, **ratio 1.36285 +/- 0.00011**
  (rms 0.33 cells; dropping W < 1200 moves it by < 1e-4). The previously quoted 0.68147 W + 0.77 /
  1.3629 +/- 0.0001 is not supported. With the model's slope h = 0.6813970699 fixed, residuals are
  -0.06..0.64 cells with no trend in W.
* **L3 (derived, sympy; commit 97279e6 on claude/line-L3-seam-solver).** In X = xi + eta, Y = xi - eta the
  two exact Farey laws are a cross law and a sum law. The baseline's interval family th(r, t, +-1) solves
  separated X and Y versions of the sum law ("separation", an extra assumption), sharing t is the cross
  law, and split_eqs is mediant additivity. With t constant on both children the split residual factors
  with 2t^3 - t^2 - 3t - 2, so **tau = real root = 1.714805916734 for every r and both coordinates**, with
  closed-form mediant splits. Linearised, dt_parent = 0.0919 (dt_L + dt_R) for all r: perturbations are
  killed going up the tree, so constant tau is locally forced; global uniqueness open.
* **L3 (measured).** Per-interval t from fitted pieces at W = 7200: 1.7211/1.7172 (X/Y) on [-1, 0], drifting
  toward tau from W = 4800; seam-point deviations from the model shrink 0.00085 -> 0.00051 (W 4800 -> 7200),
  S_eta(0) - model: -0.00054 -> -0.00028.
* **L6 (proved; commit c7d63a4 on claude/line-L6-bounds).** v_id >= v_obs, where v_obs solves the classical
  obstacle relaxation (v >= 0, Lap v <= 1, v = x(W + 1 - x) on the top wall); continuum free-boundary height
  0.5907, so ratio >= 1.1814 (weak). Integer certificates: cap >= 89/178/355/709 at W = 150/300/600/1200
  (actual 103/205/410/819). The convex hull of Gamma-bar is {trace <= 3}: no convex relaxation can do
  better; tighter lower bounds must use the non-convex structure.
* Status: the derivation chain now reads tau (exact cubic) -> interval shapes -> corner ratio -> wall laws
  and centre -> beta = 0.188939 -> ratio 2 sqrt(1/2 - beta^2) = 1.362794. Open: separation assumption,
  corner/wall/centre steps (L3 audit, L3c), uniqueness, and a sharper measurement of y0, beta (L1).

## 2026-12-12 (orchestrator): infrastructure, re-derivations, baselines

**Infrastructure (verified).**
* `solver/fastid` ported (int32 indices, shared `stab.h`); cross-checked against `solver/brute` on
  100x150 and 101x137: identical identities. The burning test rejected three overshooting guesses on
  101x137 before margin 82 passed, as designed.
* All 57 handoff identities re-verified (burning test + exact integer potential): 55 small grids and
  4800x7200, 7200x10800. Caps reproduce the brief exactly (840:573 ... 7200:4907). Table:
  `data/identities/INDEX.md`.

**Derived (short proofs, checked).**
* U_id is the pointwise minimal integer function with Lap <= 3 and 0 on the sink: if V is admissible and
  M = min(U_id, V) differs from U_id, the top level set S of U_id - M satisfies e(x) <= 3 - out_S(x) on S,
  i.e. it is a forbidden subconfiguration, contradicting recurrence.
* From Le Borgne-Rossin (Id = stab(w), w = Lap(band) = 2 + end-row loads) the odometer is >= 0, so
  U_id >= x(x - W - 1) everywhere. Combined with minimality: **no** admissible integer function on a finite
  rectangle goes below the band, although 1.5 x(x - W - 1) is admissible on the bi-infinite strip. The
  ends act globally.
* Centre column (Y0 on [0, beta], P0 on [beta, y0], band below), v(0) = 1/4 and C^1 matching give
  y0^2 + beta^2 = 1/2 exactly (same as the seam theory's c = 0 wall law). Switch = 2 sqrt(1/2 - beta^2).
* On the real axis of the LPS picture (c = 0), (a, b, 0) with a > 2 lies in Gamma-bar only if b <= 0:
  wherever u_xixi > 2 on a c = 0 piece, u is concave in eta.

**Measured (new).**
* Pillar regime is **linear in rho = H/W from rho = 1**: width/W = 0.4170 - 1.150 (rho - 1),
  height/W = 0.4171 + 1.570 (rho - 1) at W = 1200 (max residual 1.7 cells; W = 600: 0.4176 - 1.149,
  0.4176 + 1.578). The width line hits 0 at rho = 1.3625 (W = 1200), 1.3634 (W = 600), i.e. at the switch.
  At that point the pillar top sits at (rho - h)/2 = 0.188, i.e. at beta. So the switch may also be
  reachable from the square side if this regime is rigid. Opened line L5.

**Baseline model found in the handoff (not a result).**
* `legacy/agentB_unfinished/shoot.py`, run as is (paths fixed): constant interval-shape parameter
  tau = 1.7148059167 (it solves the split equations for every r, X and Y alike), corner ratio from it, then
  a one-parameter shooting on the wall laws to hit the centre condition. Output: beta = 0.188939,
  h = 0.681397, ratio 2 sqrt(1/2 - beta^2) = **1.362794**, insensitive to truncation depth (N = 25, 40, 60).
  Seam points vs W = 4800 measurements: max |diff| 0.0024 (c = -1/4), mean 0.0009, S(-1) off by 3e-4.
* Versus measurement (superseded, see above): ratio 1.3629 +/- 0.0001 (cap fit gives 1.36294), measured beta 0.18854 at W = 4800,
  rising with W (0.18750, 0.18833, 0.18854). The model sits ~1.5 sigma low on the ratio and its beta
  is ~3e-4 above the W = 4800 value. The constant-tau ansatz has no derivation. Status: baseline to beat
  or to justify; a sharper measurement of beta and of the ratio (line L1) can decide it.
