# Pre-registration: pattern catalogue from LPS's construction

Sent to the orchestrator by message at 2026-12-13 ~22:52 UTC, before `gen_catalog.py` was run. It is committed here
afterwards; the text is verbatim in substance.

* Generator: L23's annals_odo.py, read-only from the orchestrator branch. It enumerates the proper quadruples up to
  curvature K and builds Def. 9.3 odometers plus global_check's periodic extension; its own checks must pass.
* Map: catalogue Hessian A = (U_XX, U_YY, U_XY) -> circle with c0 = 1/(a+b-2) and w = c0 (a - b, 2c).
  - The vertical period is reduced by c -> c - k, i.e. the integer xy term -k XY.
  - g -> U = g + (X(X-1) + Y(Y-1))/2.
  - The orientation is fixed once, by a search over the signed axis permutations and translations.
* Comparison: the sandpile Laplacian pattern on Z^2 / Lambda, data vs generated (Lap g + 2), equal up to a translation
  in the fixed orientation. Equal patterns with equal Hessians imply that the integer functions differ by an integer
  affine function, so the version sets coincide.
* SUCCESS: for every circle Hessian in the W = 600 catalogue with curvature <= K, an exact pattern match in ONE common
  orientation, for all of them. Report the coverage of patch cells, every mismatch with its cause, and the non-circle
  Hessians (band, tangency points, other) with their cell share.
* FAILURE: any circle Hessian with no match in any orientation, or matches that need different orientations.
* Then repeat on the 7801 catalogue (the one used at 4800).

Deviation found during the run, reported, not a change of criterion: annals_odo enumerates one side of the packing
(c0 * x1 > 0). The mirror Hessians (b, a, c) are reached through the swap X <-> Y, and the orientation is compared
after composing with that swap. The common orientation is then the identity, or its negative.
