# L18: how to rerun the NOTES sec. 6 results

Measured on 4 cores and 15 GB RAM. The times below are per run unless stated otherwise.

```
export L18_WORK=/path/to/scratch            # big intermediate files go here; nothing in it is committed
gcc -O2 -o $L18_WORK/lsolve lines/L18/lsolve.c && export L18_LSOLVE=$L18_WORK/lsolve
pip install numpy scipy matplotlib
```

## A. Steps that run from committed data only (no identity files)

| result (NOTES) | command (from `lines/L18`) | input | output | time |
|---|---|---|---|---|
| 6.1 table: rule R2 pinned / ambiguous / contradicted, gap law, collinearity | `python3 twocusp_rule.py` | `data/tc2_records.json.xz` (2938 sub-patch records, 395 kB), used when `$L18_WORK` has no `tc2_*.json` | `data/twocusp_summary.json` (compact), `$L18_WORK/twocusp_summary_full.json` | 13 s |
| 6.1 step sizes (8-24 cells, median 15) | `python3 twocusp_step.py` (after the line above) | same, plus `$L18_WORK/twocusp_summary_full.json` | `data/twocusp_step.json` | 1 s |
| 6.2 kink endpoint table | `python3 kinksummary.py` | `$L18_WORK/kinks_*.json` (step B3); the committed result is `data/kinks_summary.json` | `data/kinks_summary.json` | 1 s |

Check: rerunning `twocusp_rule.py` from the committed records reproduces `data/twocusp_summary.json` byte for byte.
`twocusp_step.py` gives the same 962 rows; only their order depends on whether the records come from the committed
file or from a fresh `glob`.

## B. Steps that need the identity files

All of these first need the exact potentials. Inputs are the committed quarter identities in `lines/L1/data/`
(xz, < 1 MB each). `getU.py` writes crops of U* to `$L18_WORK/U<W>.npz`; these are large (17 MB at 3600, 376 MB at 16800).

| step | command | output | time |
|---|---|---|---|
| B0 exact U* crops | `for W in 3600 4800 6000 7801 9600 12000 14400 16800; do python3 getU.py $W $L18_WORK; done` | `U<W>.npz` (checks Lap U* = e on every quarter cell) | ~1 min total |
| B1 sub-patch / cusp records (6.1) | `python3 twocusp.py W a b side 4` for W in the 8 widths and (a b side) in `-1 0 P`, `-1 -1/2 P`, `-1/2 0 P`, `-2 -1 P`, `-1 -1/2 Y`, `-1 0 Y` | `tc2_<side><a>_<b>_W<W>.json` (5.4 MB total) | 10 s - 3 min each; ~25 min for all 48 with 2 in parallel |
| B2 = A | `python3 twocusp_rule.py; python3 twocusp_step.py` | as in A, now from the fresh records | 14 s |
| B3 kink endpoints (6.2) | `python3 kinks.py W a b side 4`, same 48 combinations | `kinks_<tag>.json`, then `python3 kinksummary.py` | 10 s - 3 min each; ~20 min with 3 in parallel |
| B4 coupling radius (6.3) | `python3 coupling.py W a b side parentpath rc` for the 13 rows of the 6.3 table (`R` = root path) | one JSON line per run (committed: `logs/coupling.log`) | 20 s - 6 min each; ~30 min with 2 in parallel |
| B5 centre-column defect lines (6.4) | `python3 centre.py 3600 4800 6000 7801 9600 12000 14400 16800; python3 centre_end.py` | `data/centre_defects.json` (recomputes the full quarter U* itself; needs only `lines/L1/data`) | ~4 min + ~3 min |

Logs of the committed runs: `logs/twocusp_collect.log` (B1), `logs/twocusp_rule.log` (A),
`logs/kinks_summary.log` (B3), `logs/coupling.log` (B4), `logs/centre.log` and `logs/centre_end.log` (B5).

## C. Earlier sections (1-5), for completeness

All of these need B0.
* Detection: `detect.py W a b side` (~0.5-10 min each), then `stats.py`, `residue.py`.
* Locality: `locality.py W a b side path`, with `L18_ERODE=-4` for the offset-4 layer (seconds to 4 min), then
  `locsummary.py`.
* Perturbation: `perturb.py W a b side path n`.
* Cusp tests: `cusp.py`, `cuspcand.py`.
* Continuum statistics: `continuum.py a b side min_size out.npz` needs no identity files (~1 min).
