# Pre-registration: W = 4800, no identity data at solve time, certified start

Sent to the orchestrator by message at 2026-12-13 ~23:14 UTC and committed here before the run starts. It will start
after the current 4800 solve (generated catalogue, `exp_cont.py --gencat`) has finished, to avoid memory contention.

Inputs:
* The continuum map (cont29: L14's evaluator, BASE/fill constants as in PREREG_idfree.md, identity-informed).
* Hessian list and patterns: from the construction (gencat on the continuum pieces, as in idfree.py).
* Rule, fixed as at W = 600: K = 3, delta = 3, block = 32, minpiece = W/3 = 1600.
* Start: floor(V), with undefined cells filled by the min of their neighbours, repaired to recurrence by burncheck.
  This is a proved lower bound by Lemma 8 (PIECES.md sec. 3g). No identity is used.
* Kernel lsys4, then the peel.
* The identity (lines/L1/data/w4800_h7200.q.2bit.xz) is loaded only afterwards, to compare.

Success, two parts:
1. The certified start: the repair terminates. Its gap to U* is reported (mean, max).
2. The PRE-PEEL least solution equals U* on every cell.

Stated expectation (not part of the criterion): (2) will most likely FAIL at 4800. At 600 the criterion held with
K = 3, but at 4800 the earlier criterion scans showed about 1.2k failing cells even with K = 2.5 and blocks (crease
cells, channel hits). If it fails I will report the failing-cell count, the max excess and the peel cost, and will not
re-tune.

Cost estimate:
* The repair is about 10^3 rounds x 8.6M cells, i.e. minutes.
* The solve is about 2.4 h and about 11 GB, as in the V-start run.
* K = 3 instead of 2.5 adds about 1.4x pairs, about 1.5e9 values, near the memory limit.

If the run does not fit in memory, I stop and report that, without changing the rule.

## Corrections after registration (recorded before the run started)

* Kernel: at bb9fa1f, idfree.py hard-coded lsys3, while this pre-registration says lsys4. ae14dd5 adds the kernel
  argument, which brings the code in line with the pre-registration. It also adds disk-backed storage of the version
  values for large W (memory only, the same system) and stage logging.
* maxpairs: ae14dd5 raised the per-piece cap on (versions x cells) from 1e9 to 1e10. build skips any piece above the
  cap, so the cap can change which pieces get domains. The run therefore logs the maximum per-piece pairs and the
  number of pieces a 1e9 cap would have skipped.
  - If that maximum is <= 1e9, the run matches this pre-registration.
  - Otherwise it is reported as DEVIATING (cap raised after registration).
  - No second run at 1e9 is made unless it is announced in advance, with both results reported.
