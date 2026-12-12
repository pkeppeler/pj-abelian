# Findings log

Newest first. Every entry says what is measured, derived (with the argument) or conjectured.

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
* Versus measurement: ratio 1.3629 +/- 0.0001 (cap fit gives 1.36294), measured beta 0.18854 at W = 4800,
  rising with W (0.18750, 0.18833, 0.18854). The model sits ~1.5 sigma low on the ratio and its beta
  is ~3e-4 above the W = 4800 value. The constant-tau ansatz has no derivation. Status: baseline to beat
  or to justify; a sharper measurement of beta and of the ratio (line L1) can decide it.
