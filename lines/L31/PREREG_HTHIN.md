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
