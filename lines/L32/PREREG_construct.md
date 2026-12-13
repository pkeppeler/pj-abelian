# Pre-registration: constructing the patterns of degenerate circles (tangency points) and negative-radius twins

Committed BEFORE the test runs on tangency or twin Hessians. Task from the orchestrator, 2026-12-13 ~23:12 UTC.
Development was done only on circle Hessians (the control class): the construction, the phase enumeration, the
positive control and the mutant gate below. The tangency and twin classes have not been run.

## Construction, from A alone (no data input)

LPS's obstacle form of Γ: A ∈ Γ iff some integer u with Lap u <= 3 (this project's convention) lies above
Q = q_A + β·x + γ.

**Definition.** For a phase (β, γ), u_{β,γ} is the LEAST integer function on Z² with Lap u <= 3 and u >= Q.
- It is unique if it exists. The admissible set is closed under min, as in L29's Lemma 1/2.
- It is periodic modulo an integer affine function on Λ_A = {v : A v ∈ Z²}. Q's fractional part is Λ_A-periodic for
  admissible β, and least solutions commute with the symmetries of the problem.
- It is computed on the torus Z²/Λ_A by the monotone Kleene iteration of L29's Theorem 4, from w = 0 (w = u − Q,
  with w ≡ −Q mod 1, w >= 0, Lap w <= 3 − tr A).
- Divergence (w > 10^6) means "no bounded solution for that phase", and is reported.

**Phases, all exact from A.**
- β is admissible iff q_A(λ) + β·λ ∈ Z for λ in a basis of Λ_A. These are classes mod Z² + A Z², i.e. modulo
  translation.
- γ ranges over the thresholds {frac(−Q_0(x)) : x ∈ Z²/Λ_A}. These are all fractional patterns up to a constant.

**The construction's output for A.** The set P(A) of distinct sandpile Laplacian patterns e = Lap u_{β,γ}, over all
phases.

## Gates, run in the same script on every invocation

- **(C) Positive control.** The 20 largest non-unit circle Hessians at W = 4800, and the 10 largest at 3001. For every
  one of them the data pattern must be in P(A), under translation (and the 8 symmetries). If the control fails, the
  construction is void and nothing below counts.
  - Development check, already seen: A = (1, 10/9, −2/3), (10/9, 1, −1/3), (2, 1/4, −1/2). Every phase matches the data.
- **(M) Mutant.** The constraint Lap u <= 2 instead of 3. It must FAIL the control. Development check, already seen:
  0 matches on 2/2.
- **(V) Non-vacuity.** Report |P(A)| per Hessian. Also, each matched data pattern must FAIL against P(A') for a
  different Hessian A' with the same det.

## Tested classes and success criteria

- **(T) Tangency points (degenerate circles):** all radius-0 Hessians except the band, at W = 4800 (38) and 3001 (19).
  - **Success T:** the data pattern ∈ P(A_t) for EVERY one.
  - That would make these cells constructed: 57,734 (0.852% of patch cells) at 4800 and 19,180 (0.750%) at 3001;
    170,018 (0.956%) at 7801 if rerun there.
- **(W) Negative-radius twins:** the "other" Hessians identified as A_C − r_C I. 14 at 4800 (13,628 cells, 0.201%),
  19 at 3001 (15,670, 0.613%), 17 at 7801 (18,660, 0.105%).
  - **Success W:** the data pattern ∈ P(A) for every one.
- **Partial outcomes** are reported per Hessian, with cells. A Hessian whose data pattern is NOT in P(A) is listed with
  |P(A)| and whether some phase diverges.
- **The unexplained Hessian** (1/19, 113/57, −24/19) at 4800, and its mirror at 7801, are run too, and reported as
  "unexplained" whatever the outcome. Same for the 6 missing circles (inside a packing disk), at 7801.
- **Non-uniqueness.** If |P(A)| > 1 and the data pattern is one of them, the selection among the phases is NOT
  explained by this construction, and that is reported.

The chain-of-tangent-circles limit (the orchestrator's suggestion) is NOT the primary construction here. If (T) fails,
it is the next attempt, under a new pre-registration.
