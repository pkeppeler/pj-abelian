# L28 pre-registration L31-1 (written before running any class test on L31's per-level data)

Data: lines/L31/data/table.tsv at orchestrator branch commit 34665c7 or later (W = 200..1210 when written), read-only.
Quantities: the tangent-cell slopes (a, b) of the ladder pieces Y_k, P_k, k <= 5, as functions of W on the widths where
the cell exists; L31 [proved given rules]: c = 2W + 2 a1 + b1 with (a1, b1) = (P1_a, P1_b).
Tests (exact, balanced-word violations as in check_k1k2k4k8.py, on the widths where the quantity is defined; a
violation needs all four widths Wa, Wa+n, Wb, Wb+n defined):
* For each quantity q and m in 1..12: is q(W) = floor(alpha_r W + beta_r) on each residue class r mod m excluded?
Predictions, fixed now:
* P-L1: at least one of P1_a, P1_b is NOT residue-class Beatty for any m <= 12 (if both were, c would be a 2-torus
  rotation sequence with few lines, which the failed T4 disfavours).
* P-L2 (exploratory, no stake): which of a1, b1 carries the non-Beatty part.
