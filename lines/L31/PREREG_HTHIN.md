# Pre-registration: H_thin (thin top-step refutations are single-piece events)

Stated to the orchestrator in a message before the run, and accepted. Committed here afterwards.
Disclosure: the run (`logs/hthin.log`, cases `logs/hthin_cases.txt`, started at commit 54c922e) began after the
message was sent but before this file was committed. The first 2 records (W = 1000) had arrived when this file was
written. An earlier run on W = 84..560 (`logs/piececount_small.log`) was started before the test was stated. It is
excluded: at W <= 400 the segmentation finds only 1-20 patches.

* Object: B_h, the band refutation set at the minimal h (`bandtest.py`): the largest component of the largest
  removable set of the wrong completion inside rows [b - h, b + h], with b the candidate's own b.
* Hypothesis H_thin: B_h lies in one segmented patch of v_inf (all of its segmented cells in one patch, unsegmented
  share < 10%) iff h <= 3. Segmentation: L29's exact segmentation (`piececount.py`).
* Population: above-truth wrong top-step survivors with W >= 1000 for which v_inf is computed. The run uses 24 widths
  in 1000..2950 (`logs/hthin_cases.txt`), all of them the "no Y defect" alternative (yd = 0). Every thin case seen
  before was of this kind; candidates with yd > 0 are not covered.
* Scoring: a 2 x 2 table (thin / fat x one-patch / multi-patch). H_thin is supported only if every thin case is
  one-patch and at most 10% of fat cases are one-patch. Otherwise it fails, and the failure is reported.

## Result (logs/hthin.log, all 27 records; 0 errors)

|  | one-patch | multi-patch |
|---|---|---|
| thin (h <= 3) | 2 | 0 |
| fat (h > 3) | 0 | 25 |

* By the pre-registered criterion H_thin is SUPPORTED: every thin case is one-patch, and 0/25 (0%) of fat cases are.
* Weakness, stated plainly: both thin cases are at the same width, W = 2008: (378, 0, 1368) and (377, 0, 1369), with
  the same band (rows 376..379) and the same v_inf patch. So there is effectively one independent thin event. The fat
  side (25 cases, 24 widths) is the informative half: no fat refutation fits in one patch.
* Fat h in this population: 10..208 (median 48).

## Part 2: stronger test (pre-registered before any run; orchestrator's terms)

* Target: at least 5 independent thin events (h <= 3) at W >= 1000. Counted conservatively as one event per width
  (two thin candidates at one width count once).
* Search order, fixed now: `logs/hthin2_order.txt`, all W >= 1000 from the earlier above-truth scan that are not in
  `logs/hthin_cases.txt`, with their yd = 0 candidates. First the 92 widths whose true defect gap (b - yd)/b >= 0.2
  (every thin case seen so far had this), in increasing W; then the other 93, in increasing W.
* Procedure: `hthin2_run.py`. Per width: v_inf by hs.c `scale` from the certified W = 1000 seed (certified as usual);
  band h for every candidate; each thin case is segmented and gets the one-patch verdict of part 1 (largest component
  of B_h in one segmented v_inf patch, unsegmented share < 10%).
* Stop: at 5 independent thin events, or when the hs.c time (the `scale` runs, timed) reaches 4 h.
* Criterion: H_thin fails if any thin event needs more than one patch. If the budget runs out short of 5, the number
  found is reported as falling short.
* Log: `logs/hthin2.log`.

## Part 2 result so far: H_thin FAILS (first new thin event)

* W = 1036, candidate (194, 0, 706): h = 2; B_h = 202 cells, rows 195..196, columns 468..569, no unsegmented cells.
  It meets 2 segmented v_inf patches: 200 cells in one, 2 cells in another (row 196, columns 518..519, the two
  centre columns x = W/2, W/2 + 1). By the pre-registered criterion (all segmented cells in one patch) this thin
  event is multi-patch, so H_thin fails.
* Not counted, only noted: the 2 extra cells sit exactly on the mirror axis, so the failure may be a seam artefact of
  the segmentation. Any reformulation that excludes the axis would be a new hypothesis and needs its own
  pre-registration.
* The run continues to the pre-registered stop, for descriptive data; the verdict above does not change.

## Part 2 final (run stopped at the target: 5 independent thin widths)

| W | thin candidate | h | B_h cells | v_inf patches met (>= 1% of B) | one-patch |
|---|---|---|---|---|---|
| 1036 | (194, 0, 706) | 2 | 202 | 2 (1): 200 + 2 centre-column cells | no |
| 1060 | (198, 0, 723); also (199, 0, 722), h = 3 | 2 | see log | 1 | yes (both) |
| 1098 | (206, 0, 748) | 2 | 238 | 1 | yes |
| 1190 | (223, 0, 811) | 2 | 114 | 2 (2): 112 + 2 cells | no |
| 1192 | (224, 0, 812) | 2 | 290 | 1 | yes |

* Outcome: H_thin FAILS (2 of 5 thin widths are multi-patch by the pre-registered owner-label count).
  (An earlier note here said both W = 1190 patches hold a real share; that was a misreading: the split is 112 + 2
  cells, and 2/114 = 1.75% passes the 1% filter.)
* Budget note: hs.c `scale` takes about 2 s per width (certified), so the 4 h hs.c budget never bound; the run
  covered the first 9 widths of the fixed order. The fat cases there have h = 19, 23, 19.

## Measurement defect found after the run (`axischeck.py`, logs/axischeck.log) [cert at W = 1036, 1190]

* Both multi-patch verdicts are labelling artefacts of the segmentation, not second pieces:
  - W = 1036: B = 202 cells, owners 200 (Hessian (-1, 2, 0)) + 2 (Hessian (0, 1, 0)). The (-1, 2, 0) patch's exact
    formula holds on all 202 cells; the 2 cells (row 196, columns 518..519) also fit the (0, 1, 0) formula. They
    are tie cells on a kink line, given to the first (largest) patch whose formula fits.
  - W = 1190: B = 114 cells, owners 112 + 2, same Hessians; the (-1, 2, 0) formula holds on all 114.
  - The segmenter does not otherwise split the centre columns: at W = 1000, 1060, 1500, 2008, in 657..1242 rows each
    where columns W/2 - 1 and W/2 + 2 share a patch, the centre columns never carry another label.
* Defect in the pre-registered criterion: it counted owner labels, and a tie cell belongs to every patch whose
  formula fits it. With "one patch's exact formula holds on every cell of B" all 5 thin events here are single-piece.
* The recorded outcome stays FAIL. A re-test with the exact-fit criterion needs a new pre-registration and widths not
  yet examined (the first 9 widths of logs/hthin2_order.txt are used).

## Part 3: exact-fit re-test H_thin' with a fat control (pre-registered before any run; orchestrator's terms)

* Criterion H_thin': for every thin event (h <= 3), a single patch's exact formula holds on every cell of B_h (the
  largest component of the band removable set at the minimal h). "Single patch" ranges over the segmented patches of
  v_inf meeting B_h; the formula test is exact (L15 segment.eval_F, as in axischeck.py). H_thin' fails if any thin
  event has no single formula fitting all of B_h.
* Widths: logs/hthin2_order.txt from position 10 on (positions 1..9 were used in part 2), in that order.
* Target: >= 8 independent thin widths (one per width). Stop at the target or after 4 h of wall time, whichever first.
* Control (so the test is two-sided): the same exact-fit check on every fat case (h > 3) in those widths. Reported:
  the number of fat B_h that one formula fits. If fat bands also fit one formula, H_thin' does not separate thin from
  fat, and that will be said plainly.
* Procedure: `hthin3_run.py`; log `logs/hthin3.log`.

## Part 3 result (logs/hthin3.log)

* Attempt record: a first run crashed at W = 1386 after 0.16 h (a caching bug: two candidates at one width with
  different strip heights shared one segmentation; logs/hthin3_crashed_attempt.log). It was fixed in 933c0a5
  without changing the criterion and rerun from position 10. The crashed run's time was carried into the wall budget.
  The 6 cases the crashed run finished were reproduced exactly by the rerun.
* STOP on the wall limit (4.14 h incl. the crashed attempt; the last width overran the 4 h check), SHORT of the
  target: 3 independent thin widths of the 8 required.

|  | single exact formula fits all of B_h | no single formula |
|---|---|---|
| thin (h <= 3) | 3 | 0 |
| fat (h > 3), control | 0 | 39 |

* Thin events: W = 1716 (323, 0, 1169), 1892 (356, 0, 1289), 1930 (363, 0, 1315). All h = 2, B_h = 354, 426, 462
  cells in two rows just above b, each inside one patch of Hessian (-1, 2, 0) with no unsegmented cells.
* Control: no fat band fits a single formula (h from 5 to 244, median 30). In 5 fat cases B_h meets only one
  segmented patch, but that patch's formula still fails on B_h's unsegmented cells.
* Verdict: H_thin' is not refuted (3/3 thin single-formula), and the control separates (0/39 fat). But the target of
  8 thin widths was not met. With part 2 (5 thin widths, all single-formula under the exact-fit reading), that makes
  8 thin widths at W >= 1000 overall that are single-formula. Only part 3's 3 were tested under a criterion fixed in
  advance, so the pre-registered evidence is 3, SHORT.

## Part 4: size-matched control (pre-registered before running; orchestrator's request)

* For each of the 3 part-3 thin events (W = 1716, 1892, 1930), let B = B_h (two rows r, r + 1 just above b; columns
  x0..x1; mask M). Windows: the same mask M translated horizontally by s = +-k (x1 - x0 + 1), k = 1, 2, ..., kept
  while the translate lies inside columns 1..W. So the windows have the same cell count and two-row shape, sit in the
  same rows just above b, and are disjoint from B and from each other.
* For each window: the segmented v_inf patches meeting it, and whether one patch's exact formula holds on every cell
  (same test as part 3).
* Report: number of windows single-formula / total, per width and overall, with the patch Hessians.
* Reading fixed in advance: if most windows (> 50%) are single-formula, H_thin' says little beyond "small two-row
  strips near b sit inside one patch", and that will be said plainly. If few are, the single-formula property is
  specific to where thin events occur.
* Script `sizecontrol.py`, log `logs/sizecontrol.log`.

## Part 4 result: size-matched control (logs/sizecontrol.log)

* 0 / 20 same-shape windows are single-formula (W = 1716: 0/8, 1892: 0/6, 1930: 0/6). The windows next to B run into
  the Y_{+-1} pieces (Hessian (-1, 2, -+1)) and the (-13/8, 5/3, -+1/2) pieces; further out, the Ford webs.
* Reading fixed in advance: few windows are single-formula, so the single-formula property is specific to where thin
  events occur. It is not a property of every small two-row strip near b. On these 3 widths, B is the two-row slice
  of the central Y0 piece (Hessian (-1, 2, 0)): every neighbouring window of the same shape leaves it.

## Part 5: column-range prediction for thin events (pre-registered before computing; orchestrator's request)

* Prediction (one line): for every thin event (h <= 3) with candidate (b_true - 1, 0, c), the columns of B_h equal the
  column range, intersected over rows b_true and b_true + 1, of v_inf's segmented patch with Hessian (-1, 2, 0) that
  contains the axis cell (b_true, W/2 + 1).
* Widths: logs/hthin2_order.txt from position 43 on (positions 10..42 were used in part 3), in that order.
* Target: 3 independent thin widths. Stop at the target or after 4 h of wall time. Fat cases get only h (no test).
* Scoring: exact equality of the two column ranges, per thin event; reported with both ranges. One mismatch is a
  failure of the prediction.
* Script `colpredict_run.py`, log `logs/colpredict.log`. The count of part 3 stays frozen; this is a separate test.

## Part 5 result: FAIL (logs/colpredict.log)

* 19 widths tested (positions 43 to 61), 2 thin, 17 fat. Both thin events mismatch, so the prediction fails.
  * W = 2254: B is rows 425..426, columns 1015..1240 (226 wide). Predicted central-Y0 range is 937..1318 (382 wide).
  * W = 2448: B is rows 462..463, columns 1087..1362 (276 wide). Predicted central-Y0 range is 1017..1432 (416 wide).
* What survives [measured, 2 cases, not pre-registered]: B is strictly inside the central Y0 slice and centred on the
  axis (B centres 1127.5 and 1224.5; xc = 1128 and 1225). So B is a centred sub-interval of central Y0, not all of it.
  That fits part 3 (single formula) but means some other rule sets where B ends.
* Stop: the run was stopped by hand at 1.95 h, after W = 2464. That is earlier than the pre-registered stop (3 thin
  widths or 4 h). It was stopped because the result was already decided: one mismatch fails the prediction, and there
  were two. Stopping early can only cost thin events, and none of them could change a FAIL.
* Next (not yet pre-registered): what sets B's ends. One candidate is the off-axis column where u - v stops being a
  roof (thinmech2). I'll state it before testing it.
