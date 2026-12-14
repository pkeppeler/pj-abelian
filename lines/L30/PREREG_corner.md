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
