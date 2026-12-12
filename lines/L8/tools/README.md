# tools

`gen_wz.py`: generator for the certificate lemmas `wz_*` in `SandpileL8/CertPilot.lean` (L11 Lemma WZ,
ported from `lines/L11/wall_hex_proof.py`). It mirrors the Lean definitions `hexW`, `contW`, `childL`, `childR` in sympy,
recomputes every check of `wall_hex_proof.py`, and writes one lemma per check. The lemma rewrites the expression as
`bern N q / bern D q'`, where the coefficients are the Bernstein-type coefficients of `(1+t)^n p(t/(1+t))`. Lean
re-verifies the identity by `field_simp; ring` and the signs by `norm_num`. So Python only proposes certificates; nothing
is trusted from it. Run with sympy installed: `python3 tools/gen_wz.py` (writes `wz_checks.lean` in the cwd). The
assembled file used two post-processing steps (an unfold line and `try ring`), applied by hand as recorded in CertPilot.lean.
