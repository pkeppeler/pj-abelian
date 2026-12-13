# L29 rerun instructions

Dependencies: python3 with numpy, scipy, scikit-image; gcc. Every script runs from `lines/L29`. Caches go to
`$L29_SCRATCH`, default `/tmp/l29_scratch`. Each script recomputes any cache entry that is missing.

Reference identities:
* W = 200, 300, 600 (H = 1.5 W): brute force by `solver/brute`, which checks idempotence and the burning test. It runs
  automatically on first use (`common29.brute_full`) and is cached as `$L29_SCRATCH/brute_W_H.raw`. Times: 300 about
  35 s, 600 about 10 min.
* W = 4800: `lines/L1/data/w4800_h7200.q.2bit.xz`, the verified quarter identity.
* In both cases U* is recovered by the exact quarter Poisson solve plus rounding, and `lap_quarter(U) == e` is asserted.

Continuum map (`cont29.continuum`): L14's evaluator, read-only. It takes about 80 s at 600 and 5 min at 4800, plus about
70 s for the wall-tree base the first time. Segmentation (`prep.segmentation`): 1 s at 600, about 1 min at 4800.

| claim (PIECES.md) | command | runtime (warm cache) |
|---|---|---|
| sec. 3, W = 600 exact: delta = 3, K = 2, 0 wrong cells, 29/29 sub-patches | `python3 exp_cont.py 600 --K 2 --deltas 3 --solve 3 --kernel lsys3` (or `--kernel lsys` for the Jacobi kernel: 10686 iterations, about 1 min) | about 15 s |
| sec. 3, W = 600 criterion table over delta | `python3 exp_cont.py 600 --K 2 --deltas 0,1,2,3,4,6,8` (also `--K 1`, `--K 3`) | about 5 s |
| sec. 3, W = 600 blocks | `python3 exp_cont.py 600 --K 2 --deltas 0,1,2 --block 16` (and `--block 32`, `--block 64`) | about 5 s |
| sec. 3, W = 600, delta = 0 and 1 plus peel | `python3 exp_cont.py 600 --K 2 --deltas 0 --solve 0 --kernel lsys3` (and 1) | about 20 s |
| sec. 3, W = 300 | `python3 exp_cont.py 300 --K 2 --deltas 0,1,2,3,4,6 --minpiece 100`; solve: `--deltas 0 --solve 0` | seconds |
| sec. 2, oracle domains | `python3 exp_oracle.py 300 --K 2 --e 1 --close 2` (also `--e 0`, `--e -1`, ...; W = 600 the same) | 3 s (300), about 1 min (600) |
| sec. 2, dilation certificate | `python3 cert_dilate.py 600` (writes the content of `results/cert_dilate_600.txt` to stdout) | 2 s |
| sec. 3, W = 4800 criterion table | `python3 crit_stream.py 4800 --K 2.5 --delta 3 --block 32` (rows: `--K 2/2.5/3`, `--delta 0/3`, `--block 0/16/32`) | 1-3 min each |
| sec. 3, free-cell split | `python3 freesplit.py 600 --delta 3 --minpiece 200`; `python3 freesplit.py 4800 --delta 3` | seconds / 1 min |
| baseline (pure cell-level) | `python3 baseline.py 600` | 30 s |
| L30 data | `python3 emit.py 600` (rewrites `data/w600_*`) | 20 s |

What each run prints: one JSON line per configuration. The keys are documented at the top of each script. The
certifying keys are:
* `criterion_fail_cells`: 0 means Theorem 3 certifies that the least solution is the identity.
* `solved_wrong_cells`: cells where the least solution, computed from the proved lower bound without U*, differs from
  the identity.
* `after_peel_wrong_cells`: the same after Lemma 7's peel.

## Clean-copy check (git archive 8dd64af, empty $L29_SCRATCH, 2026-12-13)

`python3 exp_cont.py 600 --K 2 --deltas 3 --solve 3 --kernel lsys3` took 9 min 57 s in total, with these steps:

| step | time |
|---|---|
| brute-force identity | about 8 min (prints `600x900 brute: idempotent PASS, burning PASS`) |
| wall base | 72 s |
| continuum map | 83 s (4449 pieces) |
| segmentation | 1 s (29 patches) |

Expected JSON keys from that run:

| key | value |
|---|---|
| pairs | 1809706 |
| versions | 1601 |
| dom_cells | 56866 |
| cells | 135000 |
| free_frac | 0.5788 |
| criterion_fail_cells | 0 |
| pieces_big | 48 |
| pieces_matched | 17 |
| iterations | 225527416 (worklist pops) |
| solved_wrong_cells | 0 |
| after_peel_wrong_cells | 0 |
| subpatches_determined | 29 / 29 |
| subpatch_cells_determined | 78449 |

The Jacobi kernel (`--kernel lsys` or no flag) gives the same cell values in 10686 iterations.

`python3 emit.py 600` prints, among its meta keys:

| key | value |
|---|---|
| iterations | 10686 (emit uses the Jacobi kernel) |
| solved_wrong_cells | 0 |
| c_last_nonband_row_Y | 409 |
| versions_in_system | 1601 |
| records | 45 |
| cells_owned_by_records | 56866 |
| cells_free_only | 78134 |
| spot_checked_cells | 56866 |

It rewrites data/w600_pieces.json, which should match the committed file; diff it to check. emit.py was not part of
the clean-copy run.
