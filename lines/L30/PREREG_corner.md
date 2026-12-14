# L30 pre-registration: corner residue along W -> W/lambda (written before computing)

Route (WINDOW.md sec. 7 item 1, chosen with the orchestrator): is the corner mismatch
D = v_W + x(W'-W) - xy - v_W' (W'+1 ~ (W+1)/lambda) a fixed affine/defect correction, which would make it an explicit
corner filler, or a continuum-size mode?

Data: the lambda-chain 100 -> 193 -> 372 -> 716 -> 1378 (certified dumps from hs.c, as in sec. 4.1). Box: top-left
corner square of side floor(0.1 L').

Predictions (committed before the fits are run):
* P1 (negative for the route): the least-squares fit of D on the box by a general quadratic in (x, y) (6 terms) leaves
  max |residual| >= 0.25 max |D| at every one of the 4 chain steps. (So D is not a fixed quadratic/affine correction
  plus O(1).)
* P2: max |D| / L'^2 on the box lies in [5e-5, 2e-4] at every step (a continuum-size mode, as in sec. 4.1).
* Decision rule: if P1 holds at >= 3 of 4 steps, the corner-renormalisation route does not give an explicit filler
  with O(1) correction, and I stop it. If P1 fails at >= 2 steps, I pursue an explicit quadratic + defect correction.

## Result (computed after the commit above, `corner_fit.py d 100,193,372,716,1378`) [cert: exact D; fit in floats]

| step | box side | max abs D | / L'^2 | quadratic-fit max residual | / max abs D | P1 | P2 |
|---|---|---|---|---|---|---|---|
| 100 -> 193 | 19 | 10 | 2.66e-4 | 2.2 | 0.22 | fails | fails |
| 193 -> 372 | 37 | 10 | 7.19e-5 | 5.5 | 0.55 | holds | holds |
| 372 -> 716 | 71 | 51 | 9.92e-5 | 16.8 | 0.33 | holds | holds |
| 716 -> 1378 | 137 | 162 | 8.52e-5 | 68.1 | 0.42 | holds | holds |

* P1 holds at 3/4 steps; it fails only at the smallest step (box of 19 cells). P2 holds at 3/4, and its failure is
  also at the smallest step.
* The quadratic-fit residual grows: 2.2, 5.5, 16.8, 68.1, about L^1.6 over the last three steps. It is neither O(1)
  nor O(L).
* **Decision (by the pre-registered rule): the corner-renormalisation route does not give an explicit corner filler
  with an O(1) correction. Stopped.** The corner mismatch is a continuum-size mode (about 1e-4 L^2 on the 0.1 L box)
  that a fixed quadratic cannot absorb. It is the anisotropic Y mode of L9 (mu/lam per level), which shrinks only
  geometrically in depth, not to O(1) at any fixed relative scale.

## Disclosure: what was computed before the pre-registration commit 525a529
* P1 (the quadratic fit) had not been run before 525a529.
* P2's quantity was already known. WINDOW.md sec. 4.1 (commit 66d12b8) reports max |D| on the rho = 0.1 box along this
  same chain: about 1e-4 L'^2. So P2 was not a genuine prediction. It should be read as a consistency check.
* I had also seen the sign pattern of D at 400 -> 770 (sec. 4.1: a zero core, then + and - regions across a diagonal).
