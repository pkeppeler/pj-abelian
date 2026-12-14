# L32 pre-registration: is the |P| = 2 phase choice fixed by position (which side of the line)?

Written and committed before `twin_side.py` is run.

## Why the parent circle is not the reference

Descriptive look (not a test): a twin's parent packing circle (A_C = A + r_C I) is usually not physically adjacent to the
twin patch (nearest parent patch centroid hundreds to thousands of cells away), and at 3001 most twins have no parent
patch at all. So "side relative to the parent circle" has no local meaning. What does occur is twins in mirror pairs:
A and its reflection A' (c -> -c, up to the harmonic shift), both present at the same width and placed symmetrically
about a line (e.g. (37/21, 8/35, -17/7) and (37/21, 8/35, -18/7) at col 317, rows 779 and 1139). That line is the
reference.

## Definitions

- Pair: two twin Hessians A, A' at the same W with A' equivalent to the reflection of A (c -> -c; a, c shifted by
  integers, a + b fixed). Side S of a member: the sign of its centroid displacement from its partner along the axis of
  the larger displacement (+1 for the larger coordinate).
- Class labels: per Hessian, the two pattern classes of P(A) labelled majority / minority by their number of gamma
  thresholds (`twin_phases.py`). Data class = the class the data pattern is in.

## Hypotheses and rule (read off 3001 only)

- H_pos: the data class depends on S (one side takes the majority class, the other the minority).
- H_maj: the data class is the majority class on both sides (position not needed).
- At 3001 I record which of H_pos / H_maj is consistent with every pair. That one is the rule; it is then tested on
  4800 and 7801 (held out). If neither is consistent at 3001, no rule is claimed.

## Gates

- (N1) S must take both values at each width (at least one complete pair), else the verdict at that width is
  "undecided".
- (N2) A tie (equal threshold counts) makes majority undefined; such Hessians are excluded and counted.
- (N3) Reflection consistency: for each pair the threshold-count split of P(A) and P(A') must be equal (the reflection
  maps phases of A to phases of A'); if not, the majority labels are not comparable across the pair and I say so.
- Twins without a partner are counted and reported (feature undefined for them).
