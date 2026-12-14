# L31: c-only separator at the top step (written before evaluating it on any width)

Context (logs/ctable.log, `ctable.py`, recounted from scratch).
- Extracted mode tests 1851 widths, W >= 60.
- Wrong survivors by c' - c: -1: 875, 0: 1389, +1: 100. The rough mixed-log count was 67/122/13 (33/60/6%); the
  clean split is 37/59/4%, so the picture does not change.
- 691 widths have survivors that disagree on c (or are wrong on c). Every one has exactly two consecutive values:
  {c-1, c} in 606, {c, c+1} in 85. The truth survives in 681 of the 691.
- Prior stated before the test: about 25% that a cheap c-only separator exists, about 75% that c vs c-1 is also
  global.

## The test (fixed here; nothing evaluated yet)

For a survivor (b, yd, c'), compute pd' = T(c'+1) - R as in top_step.py. Its P0 cell at the rung is then:
- the tangent cell (-(W+1), -(c'+1), T(c'+1)) if pd' = 0;
- otherwise the upper cell (-(W+1), -c', T(c'+1) - pd').

P-quadratics use top_step.quad('P', k, cell). The test is that the P0 cell has a zero saddle (saddle value exactly 0,
exact rationals) with at least one of the width's stored P1 cells (feats 'P1' -> 'cells', first three entries
(a, b, e)), using quad('P', 1, cell). This is the P-side analogue of the Y0-Y1 chain law R2. It is not used in
survival: top_step checks only the P0-Y0 rung.

Decision rule per width:
1. Take the set of distinct c' among the survivors.
2. Keep the c' for which at least one survivor with that c' passes the test.
3. If exactly one c' is kept, output it.
4. Otherwise (zero or two kept) the width is undecided.

Scoring per width: right / wrong / undecided against the true c.

## Calibration (already-seen widths, named)

- The 321 widths of data/ctable_extracted.tsv with W < 1480. Widths with no P1 cells count as undecided.
- Stop rule: if calibration gives any wrong decision, or decides fewer than 50% of the 321, the test is reported as
  the clean negative and is not pre-registered.
- Otherwise a holdout pre-registration follows, appended here before it runs: the 370 widths with W >= 1480, fixed
  count, one wrong decision fails it.

## Calibration result (logs/csep_calib.log, `csep.py calib`)

- 321 widths: right 237, wrong 0, undecided 84 (83 with none kept, 1 with both kept). 74% decided.
- Per survivor (c' - c, passes):
  - c' = c: 240 pass, 249 fail.
  - c' = c - 1: 1 pass, 387 fail.
  - c' = c + 1: 0 pass, 34 fail.
- Stop rule not triggered.
- Caveat on what the test uses: the stored P1 cells are extracted from v_inf. This is the same status as top_step's
  extracted mode, which uses Y1 from v_inf. So this is a level-1 -> level-0 inference, not a from-scratch computation.

## Holdout pre-registration (appended before running)

- Widths: the 370 widths of data/ctable_extracted.tsv with W >= 1480, all of them.
- The test and the decision rule are exactly as above (`csep.py holdout`, unchanged from the calibration commit).
- Pass: 0 wrong decisions; one wrong decision fails it.
- Also reported: the decided fraction. The expectation from calibration is about 74%, stated, not scored.

## Holdout result: PASS (logs/csep_holdout.log)

- 370 widths: right 278, wrong 0, undecided 92 (all with none kept). 75% decided, against about 74% expected.
- Per survivor: c' = c: 278 pass, 412 fail. c' = c - 1: 0 of 487 pass. c' = c + 1: 0 of 66 pass.
- Combined with the widths where all survivors already share c (1160 of 1851 tested, extracted mode), c is pinned
  in 1160 + 237 + 278 = 1675 of 1851 tested widths (90.5%) [cert per width, exact rationals; measured coverage].
  None of these is wrong.
- Against the prior (25% that a cheap c-only separator exists): a separator exists and passed 0/370 wrong, but
  with a scope limit. It uses level-1 cells extracted from v_inf (P1, plus Y1 via top_step). So it moves the top
  step's c to level-1 data; it does not compute c from scratch.
- Open:
  1. The 176 undecided widths (84 + 92). In nearly all of them the true c' fails the test, so the stored P1 cell
     is not the true P0 cell's partner, or P0's cell is not of the constructed form.
  2. Whether P1 itself can come from level 2 the same way, which is where a recursion would start.

# Part 2: the pd' > 0 partner form (written before evaluating it on any width)

Diagnosis of the 176 undecided widths (exploratory, from the table):
- All 176 have pd > 0.
- In 167 of them a stored P0 cell other than the constructed upper cell chains to P1.
- On the calibration range, the stored P0 cells that chain to P1 when pd > 0 most often have the tangent form
  (-(W+1), -(c+1), T(c+1)), with e = T(-b): 1284 such cell pairs, against 345 for the upper cell.

## Rule 2 (fixed here)

For a survivor (b, yd, c'), compute pd' = T(c'+1) - R as before. Try these candidate P0 cells, in this order:
1. if pd' = 0: the tangent cell (-(W+1), -(c'+1), T(c'+1));
   if pd' > 0: the upper cell (-(W+1), -c', T(c'+1) - pd');
2. if pd' > 0: also the tangent cell (-(W+1), -(c'+1), T(c'+1)).

The survivor passes if any tried cell has an exact zero saddle with a stored P1 cell. The pairing uses
quad('P', 0, .) and quad('P', 1, .), exactly as in part 1. No stored P0 cell is used: the candidate cells are
built from the survivor alone.

The decision rule is unchanged: keep the c' with a passing survivor; decide iff exactly one c' is kept. Score right,
wrong or undecided. Script: `csep.py` with mode `calib2` / `holdout2` (rule 2), added in the same commit as this text.

## Calibration set (existing widths, named)

All 691 widths listed in data/ctable_extracted.tsv (committed at 3aea784), W 67..2961. This includes the 321 + 370
widths scored under rule 1. Stop rule: any wrong decision, or fewer decided than rule 1 (515), means report it and
do not run a holdout.

## Holdout plan (fresh widths; no data exists yet)

- Widths W = 2965..3164 (200 widths, outside feats' range 3..2964). They will be generated with run_range.sh only
  after the orchestrator has merged this commit into integration.
- Cost estimate: about 40 min wall time on 4 cores, as 4 chunks of 50 with one seeded scale each. Timing check: an
  existing chunk 2961..2964 reproduced its feats exactly, in 7.7 min including a 6 min seed.
- Holdout set: the fresh widths whose extracted-mode survivors disagree on c (ctable rule). Expected about 45 of
  the 200.
- Pass: 0 wrong decisions under rule 2; one wrong fails it. The decided fraction is reported.

## Part 2 calibration result: STOP (logs/csep_calib2.log)

- 691 widths: right 612, wrong 1 (W = 588), undecided 78 (70 with both c' kept, 8 with none).
- Per survivor:
  - c' = c: 1140 pass, 39 fail.
  - c' = c - 1: 58 pass, 817 fail.
  - c' = c + 1: 33 pass, 67 fail.
- The stop rule (any wrong decision) is triggered. Rule 2 is not run on a holdout, and no fresh widths are
  generated for it.
- Reading: the tangent cell is the true partner far more often (c passes 1140/1179, against 518 under rule 1). But
  it is also tangent-compatible for wrong survivors: 58 of the c-1 survivors and 33 of the c+1 survivors pass, which
  makes two-kept widths and one wrong decision.
- So the pd' > 0 partner form cannot be added in this unordered way. Rule 1 (part 1, holdout PASS) stands as the
  separator.
