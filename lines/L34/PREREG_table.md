# Pre-registration: extension of the certified c(W) table to W = 3801..4800 (line L34)

Committed before any width above 3800 in this range was computed by this line. (Existing data above 3800:
`lines/L28/data/c_W_4779_4830.tsv`, and isolated widths.) Data so far: `lines/L28/data/c_W.tsv`, W = 1..3800.
Conventions as L28: L = W + 1, h from `lines/L28/common.py` (`H_ENC`), delta = c - hL, u(W) = c(W) - c(W-1).

Computation: `lines/L34/table/chain.sh` (unmodified `lines/L16/hs.c`, each width certified), four chains
3801..4050, 4051..4300, 4301..4550, 4551..4800, each started by `hs scale` from a certified W = 2400 solution.
The table is built with `lines/L28/build_table.py`.

**Two stages.** Stage 1 is scored on W = 3801..4300. The files for 4301..4800 are computed in the same run but are
not opened until a stage-2 pre-registration (hypotheses from the exception analysis on W <= 3800) is committed. That
later document will say that its widths were already computed and unread.

## Stage 1 predictions (calibration on W <= 3800 in brackets)

| | Prediction | PASS | FAIL |
|---|---|---|---|
| T1 | L16's rule P1: c = floor(hL - 0.20) for even W, floor(hL - 0.01) for odd W [right on 95.4% of 200..3000 and 94.3% of 3001..3800; blocks of 400 widths range 93.2% to 96.8%] | accuracy on 3801..4300 in [92.5%, 97.5%] | outside |
| T2 | The window does not widen [delta in [-1.277, 0.127] on 200..3800; minimum at 3118, maximum at 1597] | every delta on 3801..4300 in [-1.30, 0.13] | any outside |
| T3a | Increments stay in {0, 1, 2}, and 2 is rare [one in 3800, at W = 3119] | at most 2 increments of 2 on 3801..4300, none larger | otherwise |
| T3b | An increment of 2 is a catch-up after the largest lag [the only one follows delta(3118) = -1.277, the minimum of the table] | every increment of 2 at W has delta(W-1) <= -1.15 | any with delta(W-1) > -1.15; no score if there is no increment of 2 |
| T4 | L28's open case K4 with P = 982 (c - floor(hW + b) periodic with period 982) is excluded for every real b once pairs (W, W + 982) up to 4300 exist | L28's K4 search finds a violation on [W0, 4300] for some W0 <= 2814, the same W0 range as its other K2/K4 certificates | no violation found (reported as "still open", with the W0 reached) |
| T5 | Replication of the exploratory dilation scan (`lines/L34/prior/taskD_*.py`, D = 2, unchanged statistic) on W in [200, 4300]: no Pisot integer of O_K below 40 shows a signal. 38.077 is left out: it lies 0.07% from the rotation resonance (1 + h)/(3h - 2) | no such mark has local rank p < 0.01 | any has p < 0.01 |

Descriptive, no pass or fail: counts of u = 0, 1, 2; the rates of ydef > 0 and pdef > 0; P1 accuracy by parity; the
overlap rows 4779..4800 must equal `c_W_4779_4830.tsv` and the seed widths 3800 and 4050 must equal the table or the
neighbouring chain (any mismatch stops the scoring and is reported as a data error).

All outcomes are reported as scored, including failures and design errors.
