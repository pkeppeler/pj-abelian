# tools/checker: generators for the reflective-checker files

Python proposes data only (polynomials, fractions, signs); every identity and sign is re-checked in Lean by
`decide +kernel` through the checker's soundness theorems (`SandpileL8/Checker/`).

* `gen_m2_leaves.py`: `SandpileL8/YLeavesK.lean` from `ys_leaves.pkl` (written by `../ystrict/extract_leaves.py`).
* `ybuild.py`: Python mirror of `RE.norm` and of the reified builders (`YReify.lean`), used to size raw normal forms
  and to produce the argument fractions of the point lemmas.
* `gen_m3_hom.py`: the homogeneous point forms `(X, Y, W)` of `ystrict_proof.py` (`HOM`) for `S(a)`, `S(b)`, `gLmb` and
  the band-0 curves, converted to the `σ = 2 tau` basis with integer coefficients (`m3b.pkl`; runs `ystrict_proof.py`
  up to Part 3 through `ys_base.py`, see `../ystrict/extract_leaves.py`).
* `gen_m3_test.py` (+ `m3_helpers.py`): argument fractions for `gLmb`, the band substitution, and the constant `k1, k2`
  with `k1 · Qd^2 (±crossP)(s, q) = k2 · L` (`m3c.pkl`). `SandpileL8/YFaithK.lean` was assembled from this data; the
  general generator for all tests is M4.
