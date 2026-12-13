# Predictions written before the runs finished (commit time is the timestamp)

Model values (proved, conditional on the L9 trust base): h = 0.681397, beta = 0.188939. Empirical offset band from
L1's 34 widths: cap - h(W+1) in [-0.12, 0.93].

| W | h(W+1) | cap predicted (offset band) | beta(W+1) |
|---|---|---|---|
| 19200 | 13083.50 | 13084 (only integer in [13083.38, 13084.43]) | 3627.8 |
| 24000 | 16354.21 | 16355 (only integer in [16354.09, 16355.14]) | 4534.7 |
| 28800 | 19624.91 | 19625 (only integer in [19624.79, 19625.84]) | 5441.6 |
| 33600 | 22895.62 | 22896 (only integer in [22895.50, 22896.55]) | 6348.5 |

## 33600 (added before the 33600 run started; the commit time is the timestamp)

* cap: 22896.
* beta_crease = (y + 1.5)/(W+1), with y = crease_last_Y0_row (L1's measure definition):
  * from L1's band (beta_model - beta)(W+1) in [-0.3, 1.8]: y in [6345.24, 6347.34], so **y = 6346 or 6347**.
  * from L14's three widths alone (offsets +1.32, +1.23, +0.13, so [0.13, 1.32]): y in [6345.72, 6346.91], so y = 6346.
    Three points make a weak band; this one is the narrow, riskier prediction.
* Seed: V + 0.6 env5, margin 672 (0.02 L), plain qidc (no peeling), as at 24000 and 28800.
