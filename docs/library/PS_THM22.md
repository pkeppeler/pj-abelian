# Library: Pegden-Smart, "Stability of patterns in the Abelian sandpile", Def. 21 / Thm 22 (for L16)

W. Pegden, C. K. Smart, Ann. Henri Poincaré 21 (2020); arXiv:1708.09432v2 (26 Jan 2020). Read from the arXiv v2 PDF. Short quotes only; page numbers are those of that PDF.

## 1. Definition 21 (Sec. 5, p. 13), verbatim

> "Definition 21. We say that u-bar is eps-approximated if eps in (0, 1/2) and there is a constant K >= 1 such that the following holds for all n >= 1: For a 1 - K n^-eps fraction of points x in Z^2 ∩ nOmega, there is a u : Z^2 -> Z that is recurrent in B_{n^{1-eps}}(x) ⊆ nOmega and satisfies max_{y in B_{n^{1-eps}}(x)} |u(y) - n^2 u-bar(n^-1 y)| <= K n^{2-3eps}."

Notation:
- **No allowed-Hessian set, no pieces, no named error set appear in the definition.**
  - The "error set" is implicit: the at most K n^-eps fraction of lattice points of nOmega where no local recurrent approximant exists.
  - Pieces and Hessians enter only when the definition is applied (Thm 15, Sec. 6).
- "recurrent in X" is Def. 4 (p. 4): "Delta v <= 2 in X and sup_Y (v - w) <= sup_{X\Y} (v - w) holds whenever w : Z^2 -> Z satisfies Delta w <= 2 in a finite Y ⊆ X."
- B_R is the Euclidean ball.

## 2. Theorem 22 (p. 13), verbatim, with its standing hypotheses

> "Theorem 22. If u-bar is eps-approximated, then there is an L > 0 such that sup_{x in Z^2} |u_n(x) - n^2 u-bar(n^-1 x)| <= L n^{2-eps/8} holds for all n >= 1."

**Standing hypotheses (Sec. 5 opening, p. 13).** "Throughout this section, fix a bounded convex set Omega ⊆ R^2 and functions u_n : Z^2 -> Z and u-bar in C(R^2) that solve (1) and (2), respectively."

**What u_n is: eq. (1), p. 1.** "for a bounded open set Omega ⊆ R^2 with the exterior ball condition. For each integer n > 0, let u_n : Z^2 -> Z be the point-wise least function that satisfies Delta u_n <= 2 in Z^2 ∩ nOmega, u_n >= 0 in Z^2 \ nOmega".
- Sandpile reading (p. 1): "Delta u_n + 1 is the unique recurrent configuration on Z^2 ∩ nOmega equivalent by topplings to the all-1's configuration in the square-lattice sandpile dynamics with toppling cutoff 3".
- So: domain nOmega, sink outside (u_n >= 0 there, i.e. Dirichlet zero), starting configuration all-1's.
- **This is not the identity.** Sec. 2.5 (p. 6): "for the standard <= 3 cutoff ... the identity element is the unique recurrent configuration equivalent to the all-zeros configuration". They chose cutoff 2 because it "makes the rigorous determination of the scaling limit cleaner than it would be to confirm Sportiello's ansatz for the case where the cutoff is 3".
  - The conventions are translated by q(x) = x_1(x_1+1)/2 (Delta q = 1).
  - On a bounded domain, adding q changes the exterior/boundary data, so the identity problem is (1) with nonzero boundary data, not (1) itself.

**What u-bar is: Prop. 5, p. 4, from [15] = Pegden-Smart, Duke 2013.**
- "D^2 u-bar in dGamma in Omega, u-bar = 0 on R^2 \ Omega", in the viscosity sense.
- Gamma = {A : there is v : Z^2 -> Z with v(x) >= 1/2 x.Ax + o(|x|^2) and Delta v(x) <= 2 for all x}.
- Prop. 6: A in Gamma implies tr A <= 2; tr A <= 1 implies A in Gamma; Gamma is downward closed.
- Consequences: 1 <= tr D^2 u-bar <= 2, and "a unique solution u-bar in C^{1,alpha}(Omega) for all alpha in (0,1)".
- This is a constraint/obstacle-type PDE with Dirichlet zero data, not an obstacle problem with an explicit obstacle.

## 3. Which limits are known to be eps-approximated

- **Only one claim, for the square Omega = (0,1)^2 with cutoff 2 (Sec. 6, proof of Thm 1, p. 15):** "First observe that Theorem 15 implies that u-bar is alpha-approximated for some alpha > 0."
  - This is asserted without a written argument.
  - Thm 15 (p. 11, "[11, 12]") is itself stated with "we omit the proofs, giving only the explicit construction". It gives:
    - pieces Omega_k with sum |Omega_k| = |Omega| and |Omega_k| <= k^-delta;
    - D^2 u-bar = P_k in Gamma^+ on Omega_k;
    - |V_k| <= L^k;
    - |{x : B_r(x) ⊆ Omega_n}| >= |Omega_n| - L |Omega_n|^(1/2) r.
- **Nothing on Apollonian-gasket limits in general, the identity, rectangles, or other domains.** The general results are "leaving the more general results for later" (p. 2).
- Remark 20 (p. 13): the intersection points of the explicit pieces are triadic rationals. Related: Open Problem 3 / the n = 3^m defect-free observation (p. 3).

## 4. Where eps enters the proof; constants

- **Lemma 23 (p. 13-14).** Hypotheses: Omega open, bounded, convex; u on n^-1 Z^2 with |Delta u| <= 1 in Omega and u = 0 outside; v in C(R^2) with |Delta v| <= 1 in Omega and v = 0 outside; max(u - v) = epsilon > 0.
  - Note: this "epsilon" is the size of the gap, a different quantity from Def. 21's eps. The paper reuses the letter.
  - Conclusion: there is "a delta > 0 depending only on Omega" such that the doubled-variable maxima (x*, y*) lie at distance >= delta epsilon from the boundary. "the set of possible maxima (x*, y*) as the slopes (p,q) vary covers a delta^10 epsilon^8 fraction of (n^-1 Z^2 ∩ Omega) x Omega."
  - The proof uses Lipschitz bounds "with a constant depending only on the convex set Omega", the touching map's delta^-5 epsilon^-4-Lipschitz inverse (from [4, Lemma 6.1], with the discrete ABP inequality [9, 10]), and a covering argument.
- **Proof of Thm 22 (p. 14-15).** Take the gap epsilon = L n^(-eps/8). The covered fraction is then L^8 delta^10 n^-eps.
  - Choosing L large (depending on K and delta(Omega)) makes this exceed the exceptional fraction K n^-eps of Def. 21. That is where the 8th power, and hence the exponent eps/8, comes from.
  - Then a local recurrent approximant w with error K n^(2-3eps) on B_{n^{1-eps}} is compared against the quadratic penalty delta epsilon |z|^2 >= (K+1) n^(2-3eps) on |z| >= n^(1-eps), contradicting the maximum principle for recurrent functions.
- **Dependence:** eps enters through (i) the measure of the exceptional set (K n^-eps) and (ii) the approximation radius n^(1-eps) and error K n^(2-3eps). It does not enter through a number of pieces or a modulus.
  - L depends on K and on delta = delta(Omega). It is not made explicit ("for L > 1 to be determined ... if L > 1 is large enough").
  - No explicit formula for L in terms of eps or Omega is given.
- Piece counts (|V_k| <= L^k, |Omega_k| <= k^-delta) are used only in Sec. 6 (Thm 1), to go from the convergence rate to pattern matching.

## 5. Sink boundary / Dirichlet data

- **Yes for the zero-Dirichlet, all-1's, cutoff-2 problem on a bounded convex Omega:**
  - (1) imposes u_n >= 0 outside nOmega (sink);
  - (2) imposes u-bar = 0 outside Omega;
  - Lemma 23 uses "u = 0 in n^-1 Z^2 \ Omega" and "v = 0 in R^2 \ Omega" with Omega convex.
  - A rectangle is bounded, convex, and satisfies the exterior ball condition, so Thm 22 applies to (1) on a rectangle, provided the eps-approximation hypothesis is verified there.
  - Not the torus or the whole plane.
- **Caveats for the identity on a W x H rectangle:**
  - **(a) Boundary data.** The identity corresponds to the cutoff-3 problem with all-zeros, which in PS's convention means adding q = x_1(x_1+1)/2, i.e. nonzero, n-dependent exterior data. Lemma 23 is written for zero exterior data. Extending it to smooth nonzero data looks routine (it only uses Lipschitz bounds and boundary separation), but it is not in the paper.
  - **(b) Laplacian bounds.** Lemma 23 is stated with |Delta u| <= 1 and |Delta v| <= 1. For the actual problems, the Laplacian is bounded but with other constants (e.g. 1 <= tr D^2 u-bar <= 2). The statement is loose on constants, not on substance.
  - **(c) Verifying the hypothesis.** The eps-approximation itself is the real work. For the square it is asserted from the explicit solution (Thm 15). For the project's rectangle it would need local recurrent approximants (odometers of the patch Hessians, i.e. LPS patterns) on all but an n^-eps fraction, with error n^(2-3eps). That needs patch-size and patch-count control analogous to Thm 15(1)-(4).
