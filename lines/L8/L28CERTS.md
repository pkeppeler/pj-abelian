# L28 certificates in the L8 build

Source: `lines/L28/lean/L28Certs.lean` at commit 9ffa4e5 (branch `claude/sleepy-newton-ik980m`; the file is byte-identical to 9a5732f), copied to
`SandpileL8/L28Certs.lean` with one header comment line giving the source; imported by `SandpileL8.lean` (default
target, so it is checked by the `build` job and listed in `AxiomCheck.lean`).

**Changes needed to compile: none.** The file compiles unchanged with Lean v4.21.0 / Mathlib v4.21.0 (about 5 s).

**Checks.**
* The 16 hypothesis values `c W = ...` agree with `lines/L28/data/c_W.tsv` at the same branch head (W = 2874, 2877,
  2880, 2883, 2886, 2889, 2905, 2915, 2921, 2924, 2927, 2940, 2943, 2946, 2949, 2962).
* Not vacuous: `c : ℕ → ℤ` is arbitrary, so the hypotheses are satisfiable (e.g. by the tabulated function); each
  theorem is a genuine infeasibility of the floor constraints at the listed points.
* Observations (no change made): `L28_K1_no_beatty` and `L28_K3_no_poly1` have identical statements (same points, same
  degree-1 form). `L28_K2_no_beatty_mod2` encodes the class `W ≡ 1 (mod 2)` only through its three odd sample points;
  that suffices (no formula matches the class if none matches these points), but the class itself is not in the
  statement.
