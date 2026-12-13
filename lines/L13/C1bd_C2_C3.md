# L13 tasks 4 and 5: C1(b), C1(d) cross-links; C2 and C3 pinned; Mathlib status

## 1. C1(b): strict convexity of Apollonian curves (LPS Thm 5.5)

**Used in PROOF.md:** ledger Fa (L10 11.5 (a): R meets dZ only at the three contacts), R (L10 10.2, convexity of R),
P5 (patch-boundary arcs rectifiable, finitely many hits per line), L10 9.2 ("a fill meets the line l through a contact
only at that contact"), Lemma T input (A).

**LPS's proof.** Thm 5.5 follows from Def. 5.1 (circle-defined curves) and Obs. 5.3 (density). Existence (Thm 5.4) uses
the contraction beta <= 2/3, derived from Prop. 4.5(2),(3), which LPS state without proof. Sec. 6 then derives the
centroid recursion from the median lemma (Lemma 4.3, complete proof).

**Independent proofs in the repo.**
* L12 Thm 1: LPS's recursion (p1, c, p2) -> (p1, c1, s), (s, c2, p2) *is* de Rham's 1:1:1 trisection of the polygon
  (2p1 - c, c, 2p2 - c), so the curve exists, with contraction 2/3 per level, without Prop. 4.5 (L12 "Limit").
* L12 Thm 4(a): C^1 and strictly convex (no segment); Lemma 3: rectifiable, explicit lengths. Classical: de Rham 1947
  secs. 1-4 (centroid rule, C^1, curvature), 1959 Thm I (`docs/literature_apollonian.md`).
* L13 `C11_extension.md` 1.4 (D1)-(D4): exactly the properties used, with short proofs or pointers to L12.

**What changes.** In Theorem F the arcs are *defined* as de Rham curves of control triangles whose apexes are given by
the tangent rule, and Proposition K proves that the recursion stays consistent with that definition. So for acute gaps
**C1(b) no longer rests on LPS** (not on Def. 5.1, Thm 5.4, Prop. 4.5; Thm 5.5 only as one source for C^1/strict convexity). It rests on de Rham
1947/1959 (classical), LPS Thm 5.5, and L12 (written, not refereed;
short) and de Rham (classical). The tangent rule at level 0 for our gaps is L10 Theorem 5 (Lean hexagons), which is
derived from the tangent rule; it matches the constructed patches to 7e-9 (L10 8.1).

Residual risk: **low**. Remaining unrefereed link: L12 Thm 4(a) (half a page).

## 2. C1(d): hexagon structure (Def. 5.6-5.8, Thm 7.1, sec. 7.2)

**Used:** Z = cl S is the convex hexagon with right angles at the contacts, containing the three outer degenerate
triangles; R = Z minus those, bounded by three arcs; L10 secs. 8-11 (G1), Lemma T (A), ledger FI-*, Fa, R.

**LPS:** Thm 7.1 is "proved in tandem" with Thm 7.2; the topology (the three new curves bound a triangle inside the gap
and leave three gaps) is asserted, not argued. Convexity of R is not stated (L10 10.2 proved it from Thm 5.5).

**Now proved in the repo** (`C11_extension.md`): Prop. T (T1) for every gap at every level: cl g = T u conv(gamma_1) u
conv(gamma_2) u conv(gamma_3), convex, bounded by the three arcs meeting only at the contacts, right angles there;
hexagon Z = T u Delta_1 u Delta_2 u Delta_3 with every Delta_s on the outer side of its edge and inside the other two
half-planes (condition (ii)); Prop. K and T2 (finite-level structure); Prop. M (full measure). At level 0, for our gaps,
the hexagon is explicit (L10 Theorem 5, **Lean**). Inputs: (D1)-(D4), LPS Lemma 4.3 (complete published computation),
the exact anchor, Jordan/theta-curve and Tietze-Nakajima.

**Which statements still rest only on LPS after L13:**
* C1(a) for the gasket circles and for Ford circles with q > 40 (Annals; `C1a_hessians.md`);
* LPS Lemma 4.3 (median lemma), used once (K3); complete proof in LPS, conclusion checked exactly and numerically;
* nothing else from GAFA (C1(c) Prop. 2.8 has the project's own proof, L9 NOTES 4.1, via CIL Lemma A.3).

Residual risk: **low**.

## 3. C2: Crandall-Ishii-Lions, pinned

**Edition.** M. G. Crandall, H. Ishii, P.-L. Lions, *User's guide to viscosity solutions of second order partial
differential equations*, Bull. Amer. Math. Soc. (N.S.) 27 (1992), no. 1, 1-67; arXiv math/9207212 (statements below
checked against the arXiv source).

**Lemma 3.1.** O subset of R^N, u in USC(O), v in LSC(O), M_a := sup_{O x O} (u(x) - v(y) - (a/2)|x - y|^2). If
M_a < inf for large a and (x_a, y_a) satisfy lim (M_a - (u(x_a) - v(y_a) - (a/2)|x_a - y_a|^2)) = 0, then
(i) a |x_a - y_a|^2 -> 0 and (ii) lim M_a = u(xh) - v(xh) = sup_O (u - v) whenever xh in O is a limit point of x_a.

**Theorem 3.2 (theorem of sums).** O_i locally compact in R^{N_i}, u_i in USC(O_i), phi C^2 near O = O_1 x ... x O_k,
xh a local maximum of u_1(x_1) + ... + u_k(x_k) - phi(x) relative to O. Then for each eps > 0 there are X_i with
(D_{x_i} phi(xh), X_i) in the closed superjet of u_i at xh_i and -(1/eps + ||A||) I <= diag(X_1, ..., X_k) <= A + eps A^2,
A = D^2 phi(xh). With k = 2, u_1 = u, u_2 = -v, phi = (a/2)|x - y|^2, eps = 1/a, CIL derive (displayed right after the
theorem) -3a I <= diag(X, -Y) <= 3a [[I, -I], [-I, I]], hence X <= Y.

**Hypotheses in our use** (L9 NOTES 2.6): O = cl Omega (compact, so maximisers exist and M_a < inf); u = ubar usc,
v = u_eps = u - eps q lsc. The maximisers lie in Omega for small a because limit points maximise ubar - u_eps, which
is <= eps Q < s on dOmega. Then Theorem 3.2 is applied with O_1 = O_2 = Omega (open, hence locally compact) at an
interior local maximum. All hypotheses hold.

**One input can be dropped.** PROOF.md cites "the textbook equivalence between test-function and semijet definitions
(CIL sec. 2)", which CIL leave as an exercise. Only the easy direction for closed semijets is needed, and it has a
three-line proof. If (p, X) is in J^{2,+}ubar(x0), then for every delta > 0 the quadratic
phi_delta(x) = ubar(x0) + p.(x - x0) + (1/2)(x - x0).(X + delta I)(x - x0) touches ubar from above at x0 locally (the
delta term beats the o(|x - x0|^2)). So X + delta I is not in int Gamma_3 for every delta > 0. Since int Gamma_3 is open,
X is not in int Gamma_3. The same argument for the supersolution gives Y - delta I in cl Gamma_3, so Y is in cl Gamma_3.
Both conditions are closed, so they pass to closed semijets. So C2 reduces to **Lemma 3.1** (elementary, with a proof in
CIL) and **Theorem 3.2** (deep: proof in CIL's appendix via sup-convolution, Alexandrov's theorem and Jensen's lemma
A.3). If C1(c) is replaced by L9's own proof, **Lemma A.3** is also used.

Residual risk: **very low** (the most-cited result of the field; hypotheses verified).

## 4. C3: Federer 2.10.25, pinned

**Edition.** H. Federer, *Geometric Measure Theory*, Grundlehren 153, Springer 1969, 2.10.25. For a Lipschitz
f: X -> Y, A in X, 0 <= k, m < inf:
    upper-int H^k(A n f^{-1}{y}) dH^m(y) <= (Lip f)^m alpha(k) alpha(m)/alpha(k + m) H^{k + m}(A),
under a side hypothesis. I could not access the book's text. Secondary sources ([Esmayli-Hajlasz, arXiv 2006.00419](https://arxiv.org/pdf/2006.00419);
[Wikipedia, Eilenberg's inequality](https://en.wikipedia.org/wiki/Eilenberg%27s_inequality)) state that Federer proves
it when Y is boundedly compact, or when the integrand is positive only on an H^m-sigma-finite set, and that his proof
needs Davies' increasing sets lemma. The full generality was proved later (Reichel; Esmayli-Hajlasz give a
self-contained proof).

**Our use** (PROOF.md 4.1 step 1): k = 0, m = 1, X = R^2, Y = R (boundedly compact), f = orthogonal projection onto a
line (Lip 1), A = one rectifiable curve Gamma_i of P5 (H^1(Gamma_i) < inf). So the number of points of Gamma_i on almost
every line in a fixed direction is finite (integral <= H^1(Gamma_i)). Applying this to each of the countably many curves
gives the stated "a.e. line meets N' n K in a countable set". Hypotheses hold (both alternatives).

**An elementary replacement.** For one rectifiable curve, this is the Banach indicatrix theorem (Banach 1925): if
p = f o gamma is continuous of bounded variation on [0, 1], then int N_p(y) dy = Var(p) <= length(gamma), where N_p(y)
counts the preimages. Card(Gamma_i n f^{-1}{y}) <= N_p(y). So C3 can be replaced by a classical real-variable theorem
with a one-page proof (Natanson, *Theory of Functions of a Real Variable*, ch. VIII). P5's curves come with
parametrisations: the seam is a 1-Lipschitz graph, the arcs are de Rham curves of finite length (L12 Lemma 3), and the
walls are segments.

Residual risk: **very low**.

## 5. Mathlib today, and what formalising C1(e), C2, C3 would take

(Based on Mathlib as of my knowledge in 2026; names are indicative, so check them before relying on them.)

* **Available.** Rademacher's theorem (`LipschitzWith.ae_differentiableAt` in finite dimension); Hausdorff measure and
  Lipschitz image bounds (`MeasureTheory.Measure.hausdorffMeasure`, `LipschitzWith.hausdorffMeasure_image_le`); bounded
  variation (`eVariationOn`, `BoundedVariationOn`); convexity, Lebesgue measure and change of variables for C^1/affine
  maps; semicontinuity.
* **C2 (viscosity solutions).** Mathlib has no viscosity solutions, semijets, sup-convolution, Alexandrov's theorem
  (a.e. second differentiability of convex functions) or Jensen's lemma. Theorem 3.2 needs all of them. Estimate: a
  large project (several thousand lines; months). Lemma 3.1 alone is easy (days).
* **C3.** The Eilenberg / coarea inequality is not in Mathlib. The route via the Banach indicatrix for curves of bounded
  variation is moderate (weeks): the indicatrix theorem plus measurability of N_p.
* **C1(e) as now proved (Theorem F).**
  * Analytic core: fillers, the segment Lipschitz estimate, extension from a dense set, Rademacher for the "no singular
    part" step. This is elementary and formalisable in a few weeks.
  * Circle algebra: A1-A5, Descartes, the area identities. Finite algebra, suited to `nlinarith`/`polyrith`, in weeks.
    L8 has already formalised the hexagons and the chord rule.
  * Connectedness argument (K2): needs continuity of the explicit maps and a connectedness argument on (0, inf)^3.
    Feasible; the anchor computation would be redone in Lean with Q(sqrt13) arithmetic.
  * De Rham curves (D1)-(D4): the limit construction, C^1 and strict convexity. Weeks.
  * Topology (T1, T2): uses the Jordan curve and theta-curve theorems, which are not in Mathlib. They can probably be
    avoided. Every set in the tiling is an explicit finite union of triangles and convex caps (T1 gives
    cl g = T u caps), so the decomposition cl g = V_0 u cl g'_1 u cl g'_2 u cl g'_3 could be proved by convex
    geometry alone. That is the recommended route for a formalisation.
  * Median lemma (LPS 4.3): a Moebius computation, formalisable with some effort.
  Overall: a few months of focused work. C2 is the dominant cost of formalising the whole chain.
