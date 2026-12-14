# Pre-registration, stage 2: c(W) on W = 4301..4800 (line L34)

Stage 1 is `PREREG_table.md` (commit d05d7fe). This document fixes the stage-2 predictions.

**State of the data when this was committed.** The chains for 4301..4550 and 4551..4800 were started at
2026-12-14T20:22:10Z by `table/chain.sh` and were running. Their output files
(`scratchpad/table/c4301`, `c4551`) had not been opened by this line or by the analysis below: only the
directory listings and the process list were looked at. The chains for 3801..4300 were also unfinished and unread.
The existing rows 4779..4830 in `lines/L28/data/c_W_4779_4830.tsv` were not used in the analysis; they overlap 22
widths of the block, and a prediction below that could be scored on them alone is not possible (see "Limits").

**Where the hypotheses come from.** Post hoc exploration of W <= 3800 in `anatomy/` (scripts, outputs, and
`anatomy/README.md`). Calibration numbers in brackets come from `anatomy/E_out.txt`: nine blocks of 500 widths
starting at 1301, 1551, ..., 3301, each scored with training data ending 501 widths below the block, which is the
geometry of the real test (block 4301..4800, training 200..3800).

**Scoring is fixed** by `table/score_stage2.py` at this commit, run as
`python3 table/score_stage2.py TABLE.tsv` with the default block and training range. On the calibration blocks it
reproduces `anatomy/E_out.txt` (checked at 1301, 2801, 3301).

Notation: L = W + 1; h, beta the cap and Y-block slopes (`lines/L28/common.py`, `anatomy/lib.py`); MY, ydef, pdef,
R the centre-column columns of the table; b the top Y row, T(b) = MY + ydef; triroot(n) = sqrt(2n + 1/4) - 1/2;
P1 = floor(hL - 0.20) for even W, floor(hL - 0.01) for odd W.

Sigma(W) = triroot(MY) + c + 1/2 - (h + beta) L.

## Predictions

| | Prediction | PASS | FAIL | Calibration | Null |
|---|---|---|---|---|---|
| H1 | Sum rule: Sigma stays within a narrow band around -1.52 (even W) and -2.02 (odd W). Statistic: centred value Sigma + [W odd]/2 + 1.52 | rms <= 0.19 and at most 6 widths with absolute value above 0.45 | otherwise | rms 0.154 to 0.171; 0 to 3 widths outside | b and c independent: sd 0.47. c replaced by P1 with the same MY: sd 0.29, about 26 outside per 500 |
| H2 | Sigma is partly a function of the two phases ({hL}, {beta L}) and parity. Predict Sigma for each block width as the mean over its 4 nearest same-parity training widths on the torus, invert the sum rule for c (`anatomy/sumrule.py`), and count wrong c against P1's count | P1 wrong minus predictor wrong >= 5 | <= 0 | -1, 6, 5, 9, 8, 8, 10, 14, 10 | no torus information: about 0, spread about 5 |
| H3 | Sigma (block parity means removed) carries a spectral line in W at f = 0.291102, the continuum wall-touch constant of Y_-1 (`lines/L2`, `lines/L6`). Statistic: periodogram power divided by variance | >= 6.0 | < 3.0 | 10.0, 12.3, 10.0, 7.0, 9.1, 8.5, 9.6, 7.4, 6.7 | white noise: P(power >= 6) = 0.0025 |
| H4 | Steps of b stay in {0, 1, 2} at even W and {-1, 0, 1} at odd W | at most 1 exception | 2 or more | 2 exceptions in 3601 widths (992, 3119); 0 or 1 per block | none stated |

Between PASS and FAIL (H2 difference 1 to 4, H3 power 3.0 to 6.0) the outcome is reported as inconclusive.

Known weaknesses, stated before scoring:

- H1 tests that a measured regularity continues. Its nulls are weak. A PASS adds little; a FAIL would be informative.
- H2's first calibration block fails (-1) and the second-lowest is exactly at the threshold. Calibration blocks
  overlap, so the nine numbers are not independent.
- H3's calibration falls with W (last two blocks 7.4 and 6.7 against a threshold of 6.0). A decaying line would end
  up inconclusive or FAIL, and that is a legitimate outcome: it would say the line is a finite-size feature.
- H4 has an expected 0.3 exceptions in 500 widths under the calibration rate; it can only fail on a real change.

Conditional, no score if empty: every increment of 2 in the block has a b-step of -2 [the only case, 3119].

Descriptive, no pass or fail: parity means of Sigma, P1 accuracy, counts of u, the range of delta, the exact rules
T(c) < R <= T(c+1) and pdef = 0 or b < pdef <= c (the first is asserted by `build_table.py`; a violation of either
is reported).

## Limits

- Not tested: the exceptions of P1 one by one. The exploration found no rule in quantities available before the
  solve that decides them (best non-circular attempt: 135 wrong against P1's 174 on 200..3800, which is H2).
- The overlap rows 4779..4800 must equal `c_W_4779_4830.tsv`; a mismatch stops the scoring and is reported as a
  data error.

All outcomes are reported as scored, including failures and design errors.
