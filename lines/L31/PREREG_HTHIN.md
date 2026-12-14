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
| 1098 | see log | 2 | 238 | 1 | yes |
| 1190 | (223, 0, 811) | 2 | 114 | 2 (2) | no |
| 1192 | (224, 0, 812) | 2 | 290 | 1 | yes |

* Outcome: H_thin FAILS (2 of 5 thin widths are multi-patch). At W = 1190 both patches hold >= 1% of B, so that
  failure is not confined to the centre columns.
* Budget note: hs.c `scale` takes about 2 s per width (certified), so the 4 h hs.c budget never bound; the run
  covered the first 9 widths of the fixed order. The fat cases there have h in 19..23 and above (see log).
