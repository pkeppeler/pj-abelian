# L28 pre-registration K7-2: 2-D torus model (written before scoring the test widths below)

Class (orchestrator's steer): c(W) = floor(hL) + F({hL}, {beta L}, W mod 2), **L = W + 1** (L16 convention:
delta = c - h(W+1)), F piecewise constant on finitely many polygons of the 2-torus.

Already measured on the training range W = 200..2963, NOT pre-registered (disclosed):
* leave-one-out 1-NN error of k = c - floor(hL): phi only 0.066; (phi, psi) 0.053 (psi = {beta L}, metric
  sqrt(dphi^2 + (dpsi/3)^2)); 5-NN in (phi, psi/3): 0.043.
* scaling: (phi, psi) 1-NN error 0.065 / 0.061 / 0.055 / 0.053 at N = 345 / 691 / 1382 / 2764 (random subsets). A
  window with rectifiable boundary predicts error ~ N^(-1/2) (0.065 -> 0.023); observed exponent about -0.1.
  [measured] evidence against a polygon window.
* [cert] check_k7_2d.py: at least 28 convex pieces are needed on 200..2963.

Forward test (test widths never analysed for this class): every certified W > 2963 available when scored:
lines/L16/switch_rows_verified.md (W >= 3001), data/c_W_4779_4830.tsv, and W = 19200 (c = 13083), 24000 (c = 16354)
from L14/L16 (FINDINGS 18:49Z). Predictor fixed now: 5-NN majority in (phi, psi/3) within the same parity, trained on
W = 200..2963. Baseline: 5-NN in phi only.
* T4: the 2-D predictor's error rate on the test widths is <= 0.06 AND at most the baseline's.
  Passing is weak support for K7_2 (the in-sample rates are close); failing is evidence against.
Scorer: score_prereg_k7_2.py.
