# L32 pre-registration: the 2 tangency failures at W = 7801 (ids 936, 916), local least solve

Written and committed before `local_fail7801.py` is run.

## Objects

- Patches: id 936, A = (25/24, 23/24, -19/24), det 288, 3000 cells; id 916, A = (35/26, 17/26, -27/52), det 208, 1831
  cells (W = 7801, L29 `w7801_patches.json`). U* = the true potential (L29 `common29.load_identity(7801)`, read-only;
  Lap U* = identity, exact).
- Omega = the patch's owned cells. Local least solve L_g: the least integer u on Omega with Lap u <= 3 at every cell of
  Omega, with u = g on the complement (Dirichlet environment g). Computed by Kleene iteration from below, started at
  ceil(phi), phi = the real solution of Lap phi = 3 on Omega with phi = g outside (phi <= every admissible u by the
  discrete maximum principle, so the start is below the least solution).
- Best phase: the (beta, gamma, symmetry, translation) of P(A) with the fewest Laplacian mismatches on interior owned
  cells (6 resp. 28, `construct_fail7801.log`). u' = that phase's periodic least solution, transported by the symmetry and
  translation and corrected by the exact harmonic quadratic + affine function fitted on the deep cells (taxicab distance
  >= 4 from an unowned cell). The fit must be exact on every deep cell, or u' is reported as not constructible.

## Prediction stated in advance

U* is the global least solution (L29 Thm 4, [cert] at W = 600), and min(u, v) of two functions with Lap <= 3 has
Lap <= 3. So L_{U*} = U* on Omega is **forced by theory**: the local solve with the true environment cannot come out
different unless U* is not least. This test is therefore a consistency check, not a discriminator. The discriminating
content is in (R) and (P).

## Outcomes, fixed before running

- **(T) true environment.**
  - O1 "boundary layer": L_{U*} = U* on all of Omega, including the 6 + 28 mismatch cells. Then the data cells are
    least for their local problem; the periodic construction is what is wrong there, and T as stated fails for these
    patches (not a segmentation artefact).
  - O2 "not least": L_{U*} != U* on some cell. Then I report where, whether L_{U*} equals u' there, and that this
    contradicts U* being least (a data / theory problem, to be raised with L29).
  - Predicted: O1.
- **(R) residues.** The torus residues of the mismatch cells occur at no deep owned cell. Predicted true (if the best
  alignment matches on all deep cells and both functions are periodic, a residue seen deep inside cannot mismatch). If
  false, the diagnosis in NOTES 10.2 is wrong and I say so.
- **(P) periodic environment.** L_{u'} = u' on Omega (the same local solve, with the periodic least solution as the
  environment). Predicted true. Together with O1 this shows that the 6 + 28 cells are set by the environment: the same
  patch formula region yields the data with the true surroundings and the periodic pattern with periodic surroundings.

## Gates

- **(C) control.** The true-environment local solve on the 3 largest tangency patches at 7801 that pass T must return U*
  on Omega exactly.
- **(M) mutant.** The local solve with Lap <= 2 and the true environment must NOT return U* on Omega (for both patches).
- **(N) non-vacuity.** L_{U*} and L_{u'} must differ on at least one cell of Omega for each patch. If they agree, (P)
  cannot discriminate and the verdict is reported as undecided.

Any gate failure is reported plainly, with the verdict withheld.
