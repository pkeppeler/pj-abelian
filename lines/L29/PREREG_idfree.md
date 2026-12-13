# Pre-registration: run with no identity data consumed at solve time, W = 600 (settings tuned on earlier identities)

Sent to the orchestrator by message at 2026-12-13 ~23:08 UTC, before `idfree.py` was written or run. The substance
is copied here.

Inputs:
* W, H = 900.
* The continuum piece map (cont29: L14's evaluator, closed forms plus LPS fills).
  - Its BASE/fill parameters are L14's: d = 6, D = 4, WD = 4, NL = 12, wall_min = 1e-3; fill max(4, W/1200).
  - They are fixed code constants, but L14 chose them partly while comparing V with identities. This is the one
    identity-informed input that cannot be removed without redoing L14's construction choices.
* Hessian list: from the continuum map, not from any segmentation.
  - Every continuum piece with >= minpiece cells has its float Hessian rationalized by limit_denominator(1000), checked
    exact.
  - Pattern and integer function come from gencat.generate: annals_odo for circles, a X(X-1)/2 + b Y(Y-1)/2 + c XY
    for integer Hessians.
  - Pieces whose Hessian is not a generable circle or integer get no domain and stay free cells.
* Bounds, by a rule fixed in advance: K = 3, delta = 3, block = 32, minpiece = 200 (= W/3).
  - Honesty note: the values are informed by earlier identity scans, and that cannot be unlearned. The rule is
    "generous" (K above every measured offset, blocks to localise failures). It was not tuned on this run.
* Start: floor(u_R) - 1, with u_R solving Lap u = 3 and u = 0 on the sink.
  - It is a lower bound because U* - u_R is superharmonic and 0 on the sink.
  - No V is used, so no start check is needed.
* Kernel lsys3, then the peel.
* The identity is loaded only after the solve, to compare.

SUCCESS = the PRE-PEEL least solution equals U* on every cell.
FAILURE = any pre-peel wrong cell. Post-peel exactness is not claimed as success.
