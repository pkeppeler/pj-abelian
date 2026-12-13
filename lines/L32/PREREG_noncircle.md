# Pre-registration: non-circle Hessians of L29's pattern catalogue (tangency points, "other")

Written and committed BEFORE any test below is run. Task from the orchestrator (2026-12-13 ~22:57 UTC).

## Data

- **Primary:** L29's committed true-patch data `lines/L29/data/w4800_patches.json` (563 patch records) and
  `w3001_patches.json` (315), read-only from the orchestrator branch.
  - Each record gives an exact integer function:
    F(X, Y) = a X²/2 + c XY + b Y²/2 + β·(X, Y) + γ + p[residue], with the lattice HNF and the residue rule of
    `lines/L29/data/README.md`.
  - Every owned cell was checked against U* by L29.
- **The 7801 catalogue** (`results/gen_catalog_7801.txt`) is a summary only. Its integer functions come from
  `prep.segmentation(7801)`, which is too slow to regenerate here; I have asked L29 for a dump. If one arrives, the same
  tests are rerun on it unchanged, and reported as a separate row.
- **Kinds**, as L29's `gen_catalog.py` assigns them, with r = a + b − 2:
  - band: A = (2, 0, 0), listed separately and not tested;
  - tangency point: r = 0, A ≠ (2, 0, 0);
  - circle: r > 0 and 1/r an integer;
  - other: everything else.
- **Geometry.** A ↦ circle with centre (a − b, 2c) and radius r (L15 convention). The packing circles are:
  - those with curvature c0 = 1/r, c0·centre integral (annals_odo's enumeration, both sides via X <-> Y);
  - the unit circles (integer A).
  The vertical period of the packing is 2 in centre-y (c -> c − k). All of this in exact rationals.

## T: tangency points. Hypothesis "rank-1 limit"

For a radius-0 Hessian A_t with point t = (a − b, 2c), and a packing circle C through t, A_C − A_t is a rank-1 PSD
matrix κ v vᵀ, with v a primitive integer vector (exact). Let w = (−v2, v1).

**T1 (circles).** List the packing circles through t, i.e. |t − centre_C| = radius_C exactly. Search: curvature
<= 400 (annals_odo K, as in L29's 7801 run) plus the unit circles. Expected: exactly two, tangent at t.

**T2 (exact identity), per circle C through t whose pattern is available:**
- The pattern is available if a catalogue record with the same A_C modulo c -> c + integer exists in the primary data.
  Otherwise it is generated with L29's `gen_catalog` map from annals_odo; if that is not possible, it is reported as
  "pattern unavailable", which is not a pass.
- T2 holds if there is a translation τ ∈ Z² such that D(x) = F_C(x + τ) − F_t(x) satisfies D(x + w) − D(x) = const on a
  box containing two full periods of both lattices (exact integers).
  - Equivalently, F_t = F_C∘τ − φ(v·x) + an affine function, for a one-variable function φ.
  - Report every τ (mod the C-lattice) that passes, and φ's second differences.

**Success (T).** Every tangency Hessian passes T1, and T2 for AT LEAST ONE of its two circles.

**Non-unique patterns** (several distinct records for one A_t). Success requires each of them to pass T2. The
explanation is then "different τ / different circle". If one fails, that is reported as unexplained.

**Failure (T).** Any tangency Hessian with no circle through t, or no (C, τ) passing T2. As a diagnostic only, and not
counted as success, I then test whether F_t equals the min of the two candidates
F_Ci∘τ_i − φ_i(v_i·x) + affine on the box.

**Non-vacuity gates.**
- (G1) For every tangency Hessian, T2 is also run against a packing circle NOT through t, of similar curvature. It
  must FAIL for all τ.
- (G2) A mutant that flips v to w must FAIL.
- (G3) The number of passing τ is reported. If every τ passes, the test is void for that Hessian, and it counts as a
  FAIL.

## O: other Hessians. Classification

Exactly one class per Hessian, by the first rule that applies, all exact:
- **O1, rank-1 relative of a packing circle.** A_C − A = κ v vᵀ (rank 1, κ > 0) for a packing circle C whose pattern is
  available, and the T2 identity holds for some τ. Same gates as T.
- **O2, wall-touching.** The record's owned bbox touches the grid's outer boundary (row 0 or col 0 of the quarter), or
  its symmetry axes (the last row / col of the quarter).
- **O3, band-adjacent.** Its owned cells are 4-adjacent to a cell owned by the band record (2, 0, 0), using the owner
  maps `w*_patch_owner.npz`.
- **O4, genuinely new.** None of the above.

Report the counts and the cell shares per class. There is no pass/fail for O: the result IS the classification. A
Hessian in O4 is a wall in the sense of the walls rule.

## What is reported regardless

Per Hessian:
- kind, cells, t or circle data;
- circles found, the T2 verdict with τ and φ;
- the gate results.

Every deviation from this text during the run is reported as a deviation, not silently absorbed.

---

# Addendum A (pre-registered before running; 2026-12-13 ~23:10 UTC): circle Hessians missing from annals_odo

**Data.** L29's list `lines/L29/results/gencat_7801.txt` (529a417): every line with status "circle not in annals
enumeration (K = 400)". L29 lists 6; the orchestrator said 9. The 6 are tested, and any others L29 names later are
tested the same way. Patterns come from `w7801_patches.json` (529a417).

**For each missing circle M** (exact: curvature c = 1/r, centre (a − b, 2c), w = c·centre):

- **(M1) Membership, decided exactly.**
  - (a) Is M a packing circle? Test annals_odo's enumeration at K = 2000, both sides, all vertical images
    (period 2 in centre-y).
  - (b) Proof of absence: a packing circle C (curvature <= 400, or a unit circle, or a band line) whose OPEN disk
    contains M, or which crosses M. Packing circles have disjoint interiors, so either fact proves M is not in the
    packing.
  - Expected (hypothesis H_M): M lies inside a packing disk C, internally tangent:
    |centre_M − centre_C| = r_C − r_M.
- **(M2) Relation to C under H_M.** A_C − A_M is rank-1 PSD. Run the T2 identity test of PREREG sec. T: is
  F_M = F_C∘τ − φ(v·x) + affine? It is gated exactly as there: G1, G2, and a VOID result if every τ passes.

**Success.** M1 decides membership for all 6 missing circles. Each is either a packing circle beyond the reduction or
K, with its quadruple given, or not in the packing, with the containing or crossing circle given.

M2 is reported per circle. It has no pass/fail threshold, since it is a hypothesis test.
