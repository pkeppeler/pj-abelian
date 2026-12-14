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
