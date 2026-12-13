# Route B: can the lower bound h_inf >= h rest on (a2) for finitely many circles?

L9, 2026-12-13. Orchestrator task (time-boxed). Scripts: `finitary/packing.py`, `finitary/slack.py`.

**Verdict: partially works. The exact lower bound h_inf >= h cannot be finitised this way.**
* What goes through [proved]:
  * the premise check;
  * an a2-free characterisation of u* as the solution for the LPS set;
  * the upper bound from (a1) alone;
  * a clean monotone-limit statement: h_inf >= h follows from (a2) along any exhausting sequence of circle sets.
* What fails: (a2) for a FIXED finite set C only gives h_inf >= top(u^C). With the present certification
  (Ford q <= 64, gasket bend <= 150), the only rigorous bound I can extract is far below h (about 0.46), and below
  the LPS-free K_L bound.
* Obstruction:
  * Finitely many certified circles leave a positive "slack" of 0.002-0.10 (in trace units) at every uncertified
    circle centre.
  * The cap edge is quadratically degenerate (u* - b = (h - eta)^2/2), so any such slack costs a square root in the
    cap height.
  * The exact statement therefore needs (a2), or something equivalent, for infinitely many circles.

## 1. Premise check: where (a2) enters PROOF.md  [checked]

(a2): m(C) is not in int Gamma (Annals maximality). (a1): m(C) is in Gamma (odometer existence).
* **Upper bound h_inf <= h.** This needs u <= u*, which needs u* to be a Gamma-supersolution: Hessians in cl Gamma.
  * For packing-circle Hessians this is (a1).
  * For the band diag(2,0) and the integer pieces it is elementary: integer witnesses (NOTES 4.9), T1 + T4 (NOTES 4.5).
  * Comparison is PROOF sec. 2.6. **No (a2).**
* **Lower bound h_inf >= h.** This needs u >= u*, i.e. u* is a Gamma-subsolution: Hessians not in int Gamma a.e.
  (Theorem V, subsolution half). (a2) is used for:
  * every Ford piece P_c, Y_c with 2 < tr < 3 (non-integer c);
  * the wall Ford families;
  * every LPS gasket piece inside the fills (PROOF 4.4 (iii), ledger P3).

  It is not used for the integer pieces (tr = 3: the elementary bound "Gamma in {tr <= 3}", NOTES 4.6) or the band
  (NOTES 4.5 1a).
* By c-periodicity (A -> A + n sigma, sigma = [[0,1],[1,0]], via the integer witness + n xy), (a2) for a circle transfers to
  all its z2-translates by 2Z. The corners (|c| -> inf) need no extra circles. Still needed: all Ford denominators q, and all
  gasket circles that occur in the fills, which is every circle of the packing.

So the premise is right: (a2) enters only through the subsolution half, i.e. only through h_inf >= h.

## 2. An a2-free reformulation  [proved, given LPS geometry]

Coordinates as in the brief: A = (a, b, c) <-> (z, t) = ((a - b, 2c), a + b). Two facts:
* (O) **Matrix order is the Lorentz order.** A - B is PSD iff t_A - t_B >= |z_A - z_B|, and PD iff the inequality is strict.
  (tr(A - B) = dt and det(A - B) = (dt^2 - |dz|^2)/4.)
* (M) **m(z) := sup_C (r_C - |z - c_C|)_+ = inf_C (r_C + |z - c_C|)** for the band packing.
  * ">=" direction: for any C and the circle C* realising m, |c - c*| >= r + r* (disjoint interiors), so
    r + |z - c| >= 2r + r* - |z - c*| >= m(z).
  * "<=" direction: every point of the residual set (including every circle's boundary) is a limit of circles of
    radius -> 0, and the inf is approached by tiny circles touching the circle C* at the boundary point nearest z (or at
    z itself when z is residual).
  * Numerically (`slack.py` (1)): the gap inf - sup with circles of bend <= K is 0.244 / 0.064 / 0.0058 (max over 400
    random z) for K = 50 / 300 / 3000, so it goes to 0.

Put **Gamma_LPS := {t <= 2 + m(z)}** (the closure of P-down; no maximality involved). By (O) and (M):

    complement of Gamma_LPS = union over C of (m(C) + open PD cone).

Consequences:
* **u* is the Gamma_LPS-solution, with no (a2) used.** Every circle centre m(C) = (c_C, 2 + r_C) lies on dGamma_LPS
  (t = 2 + m(c_C)). Gamma_LPS is closed and downward closed (m is 1-Lipschitz), so Theorem I, Theorem V and comparison
  apply to Gamma_LPS verbatim. Its band and integer pieces lie on dGamma_LPS too (unit-circle centres and tangency
  points).
* **(a1) => Gamma_LPS is in cl Gamma => u <= u*, hence h_inf <= h.** Same as L13; this is the upper bound.
* **(a2) for a set C of circles => Gamma is in Gamma^C** := {A : A is not > m(C) strictly, for all C in C} ∩ {tr <= 3}.
  Proof: if A is in Gamma and A > m(C) strictly, then a ball around m(C) lies below A, hence in Gamma (downward closed), so
  m(C) is in int Gamma, which contradicts (a2) for C. Gamma^C = {t - 2 <= min(1, M_C(z))} with M_C(z) = inf_{C in C}(r + |z - c|).
  It is closed and downward closed. By (M), the intersection over C of Gamma^C equals Gamma_LPS when C runs through all
  circles.
* **Lower bound from a finite C.** u is a Gamma-supersolution, hence a Gamma^C-supersolution (cl Gamma is in Gamma^C). Any
  Gamma^C-subsolution s <= 0 on dOmega satisfies s <= u: comparison for Gamma^C uses only downward closedness and (G2),
  which hold for any closed downward-closed set. So h_inf >= top(s) for every such s; in particular
  h_inf >= top(u^C) for the Gamma^C-solution u^C (Perron; existence standard given comparison and barriers).
* **Monotone limit [proved]:**
  * Let C_1 ⊂ C_2 ⊂ ... exhaust all circles, with (a2) known on each. Then Gamma^{C_K} decreases to Gamma_LPS, and u^{C_K}
    increases.
  * The limit is a Gamma_LPS-supersolution. If phi touches lim from below, then D^2 phi is in Gamma^{C_K} for every K,
    hence in their intersection Gamma_LPS. It has zero boundary values (barriers: tr = 4 below, 0 above).
  * So it is >= u* by comparison, while each u^{C_K} <= u* (Gamma_LPS ⊂ Gamma^{C_K}). Hence u^{C_K} -> u* uniformly (Dini).
  * With P6 (u* - b > 0 arbitrarily close above h), top(u^{C_K}) -> h, so **h_inf >= h**.
  * But this needs (a2) on every C_K, i.e. on all circles. That is exactly the dependence we wanted to remove.

## 3. Why a fixed finite C does not give h  [numerical slack + exact degeneracy]

**Slack.** At an uncertified circle C, slack(C) := min(1, M_C(c_C)) - r_C is the amount (in t = trace) by which the
finitary information still allows int Gamma to extend above m(C). Measured with C = {line-tangent circles with bend <= 64^2,
i.e. Ford q <= 64} ∪ {other circles with bend <= 150} (L13's certified set), using circles up to bend 3000 in one period
(`slack.py`, 9833 circles, 1901 certified):

| uncertified circles | n | slack min | slack max |
|---|---|---|---|
| gasket, bend 151-300 | 206 | 0.0135 | 0.0411 |
| gasket, bend 301-1000 | 1424 | 0.0061 | 0.0774 |
| gasket, bend 1001-3000 | 6302 | 0.0020 | 0.0987 |
| line-tangent (Ford q > 64) | (bend > 4096, not in this sample) | about 2/64^2 per neighbour | |

On an 81 x 81 grid in one period, sup_z (min(1, M_C(z)) - m(z)) = 0.125 (median 0.017).
* The slack does not go to 0 for deep circles. It is set by the smallest certified circle that bounds the gap, about 2 x
  its radius.
* Every LPS fill contains uncertified circles: from Farey denominators about 6 on, a triple's inner Soddy circle has bend
  above 150.
* So the uncertified Hessians are spread through essentially every acute-gap region, along the whole seam and the walls.

**Degeneracy at the cap edge.**
* On the centre column, u* - b = (h - eta)^2/2 above h (P0 piece), and = 0 below.
* So any rigorous lower bound of the form u >= u* - eps near the column gives only top(u) >= h - sqrt(2 eps).
* A local improvement near the edge is impossible: at the band Hessian diag(2,0) every trace-decreasing perturbation
  enters int Gamma (m >= 0 nearby). Concave bending of the subsolution is not allowed there, so the finitary error cannot
  be localised away from the cap edge.

**What a fixed C gives rigorously** (convex-correction subsolution):
* Construction: s = u* + (d/2)(|x - x0|^2 - R^2), with d = sup slack / 2, x0 = (1/2, 3/4), R^2 = 13/16.
  * D^2 s = D^2 u* + d I. This is not in int Gamma^C: at uncertified Hessians by the slack bound; at certified ones and at
    integer/band pieces by upward closedness.
  * s <= 0 on dOmega. (Here d uses the sup slack 0.125 over the grid, i.e. d = 0.0625.)
* Result: u >= u* - 0.025 near the centre column, so h_inf >= h - sqrt(0.05) ~ 0.46.
* This is worse than the LPS-free K_L bound h_L ~ 0.6708 (PROOF sec. 5; numerical value, rigorous inequality) and
  than the obstacle bound 0.59 (L6).
* Sharper subsolutions for Gamma^C (local corrections only where the Hessian is uncertified) might do better, but any
  value strictly below h is all a finite C can give. Whether top(u^C) < h strictly for the present C is not proved. It is
  expected: Gamma^C is larger than Gamma_LPS by a positive amount on an open set of Hessians that u* uses at positive
  density.

## 4. What would close the lower bound

* (a2) for all circles, i.e. a correct maximality proof. This is L13's repair of the Annals induction (Prop. 4.3 Claim,
  Lemma 10.5), which I did not duplicate.
* Or (a2) for an exhausting family C_K, certified uniformly, for example by an inductive certificate that passes from a
  Farey/Descartes parent to its children with a uniform finite check. Sec. 2's monotone-limit statement then gives
  h_inf >= h directly; no other part of PROOF.md needs to change.
* Not sufficient: any finite certification list, whatever its size (sec. 3).

## 5. Status for PROOF.md (proposed wording, not yet applied)

* Upper bound h_inf <= h (switch <= 2h): depends on C1 (a1) only. Unaffected by the Annals gap.
* Lower bound h_inf >= h: depends on (a2) for all circles. Its published proof has a gap (L13; referee 5 checking).
  (a2) is certified for Ford q <= 64 and gasket bend <= 150. This finite information does not suffice for the exact bound
  (this note). LPS-free fallback: h_inf >= h_L ~ 0.6708 (K_L, PROOF sec. 5); the value is numerical, the inequality
  rigorous.
* u* is the solution of the Gamma_LPS problem unconditionally (sec. 2). So "u = u*" follows from cl Gamma = Gamma_LPS, i.e.
  from (a1) + (a2) for all circles. It could also hold under less, if Gamma differs from Gamma_LPS only at Hessians that u*
  does not use; I see no way to exploit that.
