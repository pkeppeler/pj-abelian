# L28 notes: K7 (cut-and-project / model-set formulas for c(W)), one-page summary

Conventions: L = W + 1, delta = c - hL, k(W) = c(W) - floor(hL), phi = {hL}, psi = {beta L}; beta = sqrt(1/2 - h^2)
= (1 + 16 tau - 8 tau^2)/26 is in Q(tau) [proved, check_beta_field.py]. Data: data/c_W.tsv, W = 1..3800 (hs.c-certified;
1..2963 from L16 and cross-checked on 2078 widths, 2964..3800 from L28's own chains).

## Certified / proved
* [cert] K7 with a 1-D internal circle (any t = a h + b beta, |a|+|b| <= 3, parity or not): >= 47 arcs per class
  (check_k7_1d.py, on 200..3002).
* [cert] K7_2, F(phi, psi, W mod 2) constant on convex pieces of [0,1)^2: >= 28 convex pieces (check_k7_2d.py verifies
  the committed blocking sets certs/k7_2d_blocking.json; orientation signs exact in Q(tau)). Weak bound.
* [cited, WALLS F4] no substitution / self-similar model set with inflation tau or 1/lambda (neither is an algebraic
  integer; Meyer needs Pisot/Salem). [cert, PARI] the fundamental unit of Q(tau) is eps = 470.917 (Pisot), so
  self-similarity under a unit is not testable at W <= 3800.

## Pre-registered tests and outcomes (all reported as scored)
| test | committed | question | data scored | outcome |
|---|---|---|---|---|
| K7-1 T1 | 5088601 | top-5 residual peaks within 5e-4 of S7 (a h + b beta + e/2, small) | unseen 1365..2963 | **PASS** 4/5 (null < 3e-5) |
| K7-1 T2 | 5088601 | top-10 peaks in module |a|+|b| <= 4 | same | **FAIL** 4/10 (mis-designed: failed in-sample too) |
| K7-1 T3 | a8e541a | top-6 peaks in module |a|+|b| <= 5 | same | **FAIL** 5/6 (0.14777 outside) |
| T4 | 197a734 | 2-D 5-NN predictor <= 6% error and <= phi-only baseline | 71 far widths 3001..24000 | **FAIL** 5/71 vs baseline 2/71 |
| K7-3 | bdfba45 | near-return D(0.005)/D(0.04) | 200..3002 | **INCONCLUSIVE** (design error: one rotation orbit, too few close returns) |
| K7-3b' | d6662a1 | pooled near-return c-disagreement, shifts |d| < 0.025, rate >= 0.03 = FAIL | unseen 3003..3500, 1741 pairs | **FAIL** for K7_2: rate 0.0615 |
| K7-4 | 099f44a | is ydef/b a function of (phi, psi, parity)? F <= 0.2 PASS, >= 0.5 FAIL | unseen 3501..3800, 1200 pairs | **INCONCLUSIVE**: F = 0.4875 (c-disagreement 0.0517) |

Post hoc (labelled, not pre-registered): disagreement vs torus shift has intercept 0.0425 +- 0.0125 on 200..3002
(finite-boundary window predicts 0); 1-NN error in (phi, psi) shrinks with exponent ~ -0.1 (polygon predicts -0.5).

## Reading
* Part of delta's spectrum sits at a h + b beta + e/2 inside Q(tau), confirmed out of sample (T1). That is the only
  positive K7 result.
* A 2-torus window with finite boundary length is disfavoured by two pre-registered failures (T4, K7-3b'): about 5-6%
  of widths disagree with their near-returns however small the shift. Only the >= 28-piece bound is certified.
* So c depends on something beyond (phi, psi, parity). The natural candidate, the Y-defect crossing phase, is read off
  the solved grid (a 3-coordinate test on c would be circular) and is itself not clearly a torus function (K7-4).
  A non-circular test needs a continuum formula for the defect-crossing phase (passed to L31).
