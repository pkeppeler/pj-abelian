# L28 pre-registration K7-1 (written before any analysis of c(W) for W > 1364)

Training range: W = 150..1364 (hs.c-certified c(W), data/c_W.tsv as of this commit). Nothing beyond W = 1364 has been
analysed for this test (the scan chains above 1364 were only monitored for timing).

## Observation on the training range [measured]
Let L = W + 1, k(W) = c(W) - floor(hL), phi = {hL}, and res(W) = k(W) minus its mean over the cell
(W mod 2, floor(40 phi)). The periodogram P(theta) = |sum res(W) e^{2 pi i theta W}|^2 / N on theta in [0, 1/2] has its
strongest peaks at 0.37031, 0.05173, 0.23315, 0.08540 (20-27x the mean level), all within 3e-5 of
a h + b beta + e/2 mod 1 (folded to [0, 1/2]) with small a, b, where beta = sqrt(1/2 - h^2) = 0.1889392312 is the
continuum Y0 half-width (L16 NOTES 3.2: c ~ L sqrt(1/2 - beta^2)). No parameter is fitted: h and beta are the proved
constants. The raw delta periodogram peaks are at h, 1/2 and h + 1/2, 2h + 1/2 (automatic for any integer sequence
near hL).

## Predictions for the test range W = 1365..Wtest (all certified W there; Wtest = top of the contiguous table when scored)
Same statistic (40 phi-bins per parity, cell means recomputed on the test range only), theta grid step 1e-5 on
[0, 1/2], peaks = local maxima separated by more than 0.002, ranked by P.

S7 = {h+beta+1/2, 2h+beta+1/2, 3h+beta, 4h+beta, beta, 1/2-beta, h-beta}, each folded to [0, 1/2]
   = {0.37034, 0.05173, 0.23313, 0.08547, 0.18894, 0.31106, 0.49246}.

* T1: at least 3 of the top 5 peaks lie within 0.0005 of S7.  (Null, peaks uniform on [0, 1/2]: per-peak hit
  probability <= 7 * 0.001 / 0.5 = 0.014; P(>= 3 of 5) < 3e-5.)
* T2: all top 10 peaks lie within 0.0005 of {a h + b beta + e/2 mod 1, folded : |a| + |b| <= 4, e in {0, 1}}.
  (Null per-peak hit probability <= 82 * 0.001 / 0.5 = 0.164; P(10 of 10) < 1.5e-8.)

Passing T1 and T2 = evidence that the spectrum of delta is pure point in the module Z h + Z beta + Z/2 (K7 plausible with
internal space the 2-torus ({hL}, {beta L}) times Z/2). It would NOT be a proof of anything. Failing either = recorded
as a failed prediction.

Scorer: score_prereg_k7.py (committed with this file; run unchanged).

## Addendum (committed after 5088601, still before any analysis of W > 1364)
Running the scorer on the TRAINING range 150..1364 gives T1 PASS (5/5) but T2 FAIL (7/10): T2 was mis-designed
(4h + beta, in S7, has |a| + |b| = 5 > 4; peaks 7 and 10, at 0.14772 and 0.17093, are outside the module bound).
T2 stays as written and will be reported as scored. Added test, fixed now on training data only:
* T3: all top 6 peaks lie within 0.0005 of {a h + b beta + e/2 mod 1, folded : |a| + |b| <= 5, e in {0, 1}}.
  (Null per-peak hit probability <= 122 * 0.001 / 0.5 = 0.244; P(6 of 6) < 2.1e-4.) In-sample: 6/6.
