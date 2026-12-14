# Anatomy of the exceptional widths of c(W) (post hoc, W <= 3800 only)

Exploratory. Nothing here was pre-registered, and the search was not blind: many statistics were tried. The
predictions drawn from it are fixed in `../PREREG_table_stage2.md` and scored on unseen widths.
Data: `lines/L28/data/c_W.tsv`, `lines/L16/cW.tsv`, `lines/L31/data` (read only).

Rebuild (from this directory; caches are git-ignored): `a1_explore.py`, `a4_sigma.py`, `b1_exc.py`,
`a5_sigseq.py`, `c2_third.py`, `b2_l31sets.py`, `c1_pairs.py`, then `A_centre.py` .. `E_calib.py`. A clean rerun
reproduced `A_out.txt` .. `E_out.txt` and `exceptions.tsv` byte for byte. The exact statements in A and D were
re-checked with separate code.

## A. Centre column [measured, 0 violations on 1..3800 unless a range is given]

- T(c) < R <= T(c+1), R = T(c+1) - pdef, MY = T(b) - ydef, R + MY = g(xc); pdef = 0 or b < pdef <= c (200..3800).
  So c = ceil(triroot(R)) - 1. pdef = 0 at 19 widths, the last 1559.
- R is not simpler than delta: its first differences take 1714 distinct values in 3600 terms.
- Sum rule: Sigma = triroot(MY) + c + 1/2 - (h + beta) L has mean -1.505 (even W) and -1.998 (odd W), sd 0.165 and
  0.169, against 0.47 if b and c were independent. Because R + MY is fixed, Sigma is the one real number that
  fixes c. About a third of its variance is a function of ({hL}, {beta L}, parity).
- Steps of b: {0, 1, 2} at even W, {-1, 0, 1} at odd W; exceptions 992 and 3119.

## B. Exceptions of P1 on 200..3800 [measured]

- 174 (4.83%), all by one: 127 early, 47 late. All lie within -0.14 <= x < 0.11 of P1's threshold in the phase of
  hL (a band holding 25% of widths); inside it the rate is 19%, peaking at 52% just before the threshold.
- Isolated except for two adjacent pairs (1596/1597, 3118/3119).
- Margin of R is necessary, not sufficient: small R - T(c) captures all 127 early at 25% precision.
- No rule from quantities known before the solve decides them. Best attempt: torus 4-NN estimate of Sigma plus
  the sum rule, 135 wrong against 174.
- Against L31's sets (W <= 2964): P1 is right on 168 of 169 widths L31 leaves undecided, so the two rules are
  close to complementary.

## C. Near-return pairs [measured]

- Pairs of equal parity within 0.03 on the torus: 8187, of which 510 have different P1 error. What differs is
  Sigma (median difference 0.213 against 0.031 in controls).
- Coordinates from the cubic field add nothing: {1, h, beta} is a rational basis of the field, so any field
  element gives a finite cover of the same torus (R^2 <= 0.006 for the 13 tried).
- A weak spectral line at 0.29111, the continuum wall touch of Y_-1, and at fitted level-1 ladder slopes.
  Level 2 shows nothing. Adding the phase to the predictor does not reduce errors (138 against 135).

## D. The increment of 2 at 3119 [measured; cause not explained]

| W | c | delta | b | ydef | pdef | MY | R - T(c) |
|---|---|---|---|---|---|---|---|
| 3117 | 2124 | -0.596 | 587 | 0 | 972 | 172578 | 1153 |
| 3118 | 2124 | -1.277 | 589 | 0 | 590 | 173755 | 1535 |
| 3119 | 2126 | +0.041 | 587 | 0 | 2106 | 172578 | 21 |

At 3118 the Y block is long and R sits at its ceiling (pdef = b + 1). At 3119 b drops two rows, MY falls by
589 + 588, and triroot(R) rises 1.287, just over the 1.278 an increment of 2 needs. Every other step rises at most
1.011. On 200..3800 an increment of 2 occurs exactly where b drops by 2, and only at 3119. Why b dropped twice is
open; L31's ladder data stop at 2964.
