# L28 certificates in the L8 build

Source: `lines/L28/lean/L28Certs.lean` at commit 1b67278 (branch `claude/sleepy-newton-ik980m`, merged there at d8c92f0; the file was last changed at 5475811, data extended to W = 3002), copied to
`SandpileL8/L28Certs.lean` with one header comment line giving the source; imported by `SandpileL8.lean` (default
target, so it is checked by the `build` job and listed in `AxiomCheck.lean`).

**Changes needed to compile: none.** The file compiles unchanged with Lean v4.21.0 / Mathlib v4.21.0 (about 7 s). Earlier source 9ffa4e5 (data to W = 2963) also compiled unchanged; it is replaced.

**Checks.**
* The 24 hypothesis values `c W = ...` (8 distinct W: 2946, 2974, 2987, 2990, 2993, 2996, 2999, 3002) agree with `lines/L28/data/c_W.tsv` at 1b67278
  (table W = 1..3002).
* Not vacuous: `c : ℕ → ℤ` is arbitrary, so the hypotheses are satisfiable (e.g. by the tabulated function); each
  theorem is a genuine infeasibility of the floor constraints at the listed points.
* Observations (no change made): `L28_K1_no_beatty` and `L28_K3_no_poly1` have identical statements (same points, same
  degree-1 form). `L28_K2_no_beatty_mod2` now uses the class `W ≡ 0 (mod 2)` (sample points 2946, 2974, 3002) and encodes it only through those points;
  that suffices (no formula matches the class if none matches these points), but the class itself is not in the
  statement.
