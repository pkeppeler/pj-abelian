# Sandpile identity on rectangles: handoff bundle

## identities/
- `w4800_h7200.2bit.xz`, `w7200_h10800.2bit.xz`: verified identities (passed the burning test).
  Format after `xz -d`: 2 bits per cell, 4 cells per byte, little end first
  (cell0 = b & 3, cell1 = (b>>2)&3, ...). Row-major, H rows of W columns.
  Unpack: `a = np.fromfile(f, np.uint8); x = np.stack([a&3, (a>>2)&3, (a>>4)&3, a>>6], 1).ravel()[:W*H].reshape(H, W)`
- `small_identities_raw.tar.xz`: the other computed identities as raw uint8 (values 0..3), row-major (H, W),
  named w{W}_h{H}.raw (widths 150..2880, including the pinch-off sweeps at W = 300, 600, 1200, 2400).

## code/
- `sandpile_identity.c`: brute force e = (6 - (6)°)°, writes raw uint8. `gcc -O3 -march=native`.
- `fastid.c`: reads int64 U0 guess, computes Laplacian, topples to stability, range check, burning test,
  prints "VERIFIED IDENTITY" or "NOT the identity (guess overshot)".
- `guess.py`: DST-I Poisson solver, exact_U(e) = rint(poisson(e)), density guess.
- `upscale2.py`, `upscale_any.py`: multigrid-style guess from the half-size identity (margin, learned correction, retry).
- `patches.py`, `seam.py`, `ford.py`: exact quadratic fits of constant-curvature components; cap ladder pieces
  P_n, Y_n, Z+-_n; Ford-pair seam points.
- `seamsys.py`: explicit seam-piece formulas and gap function.
- `sbsolve.py`, `fqsolve.py`, `pclosure.py`, `qclosure.py`, `seamsolve.py`: attempts to solve the seam system
  by least squares on Farey / Stern-Brocot meshes (did NOT converge to beta; see prompt).
- others: measurement and figure scripts.

## data/
- `seam_{2400,4800,7200}.json`: fitted pieces {name: {A: Hessian 2x2, g: linear part, r: constant}} in units
  where xi = x/W from the side wall, eta = y/W from the top wall, u = U/W^2.
- `ford_seam.json`: list of [c, S(c), v(c) = grad u at S, u(S)] for Ford pairs q <= 4, c in [-2, 0] (W = 7200 based).
- `patches_cap_{2400,4800}.json`, `center_w*.json`: cap patch fits, center column data.

## agentA/
- `ford8_7200_q12.json`, `ford_all_7200.json`, `ford8_4800.json`: 52 seam points (q <= 8 on [-1,0] plus some deeper)
  with position, gradient, value. Suspect points: -7/8, -1/8, -11/14. Abs error ~1e-3 (finite size).
- scripts and territory images.

## agentB_unfinished/, agentC_unfinished/: partial scripts from stopped agents (no results).
