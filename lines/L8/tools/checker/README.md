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

## M4: all `ystrict_proof.py` test instances (`SandpileL8/YPoints.lean`, `YTest.lean`, `YT/`)

Run in this directory, in order (`REPO` = repository root; `ys_base2.py` / `ys_main2.py` are `ystrict_proof.py` split at
`TOT = 0`, with the log redirected, e.g. `L=$(grep -n "^TOT = 0" $REPO/lines/L11/ystrict_proof.py | cut -d: -f1)`,
`head -n $((L-1)) ... > ys_base2.py` (replacing the log path), `tail -n +$L ... > ys_main2.py`):

1. `m4_extract.py`: runs the script with recording hooks; every certified test instance (piece, test, box, strict or
   nonnegative) with its relation -> `m4_rec.pkl` (1399 records, 3513 distinct instances).
2. `m4_points.py`: the homogeneous forms of the 26 named points in the `σ = 2 tau` basis, the argument fractions of the
   children, and a check that each of the 34 roles' mirror equals its form -> `m4_points.pkl`;
   `m4_wsign.py`: the sign of each role's weight `W` -> `m4_wsign.pkl`; `m4_points_lean.py` writes `YPoints.lean`.
3. `m4_gen.py`: the 9 pieces' parametrisations `q = Qn/Qd` -> `m4_pieces.pkl`.
4. `m4_inst.py`: for every instance, the test polynomial exactly as the Lean checker builds it (`lring.py`, a mirror of
   `Checker/Ring.lean` without trimming) and a certificate tree found with `lchk.py` (an exact mirror of the Lean
   criterion) -> `m4_inst.pkl`, `m4_pieces2.pkl`.
5. `m4_emit.py [chunk]`: writes `YT/Piece*.lean` (piece data and `pieceOK`), `YT/T*.lean` (one theorem per instance,
   `testP_of` / `testN_of` + `decide +kernel`) and `YT.lean`.

## (b) cross-interval sign tests (`SandpileL8/YCrossT.lean`)

* `m6_cross.py`: the 31 tests of `YCrossGeo.lean` (cone functionals `η`, `ξ + η` of container/hexagon vertices at
  `r = 1`), polynomials exactly as `YCross.lean` builds them (`half`, `lin`, with the role forms parsed from
  `YPoints.lean`), `w`-split certificate trees with `lchk.py`; writes `YCrossT.lean`. Run from `lines/L8`:
  `python3 tools/checker/m6_cross.py`. Self-contained (no pickles).
