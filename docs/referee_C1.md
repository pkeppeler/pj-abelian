# Independent referee check of the LPS citations C1(a)-(f) (2026-12-12)

A fresh agent, not given the orchestrator's summary, read Levine-Pegden-Smart, "Apollonian structure in the abelian
sandpile" (arXiv 1208.4839v2) directly and checked `lines/L9/PROOF.md` secs. 4 and 6 against it. Scripts:
`analysis/referee/` (`roots2.py`: C^1 matching of Ford triples admits exactly two triangle shapes, LPS's and a
collinear one; `chord.py`: L10's T(r) satisfies the LPS chord rule to 1e-9 deg on both seam sides, 7 triples).

**Normalisation.** M(a,b,c) = (1/2)[[c+a, b],[b, c-a]], m(C) = M(centre, r+2): Hessian (A11, A22, A12) <-> circle centre
(A11 - A22, 2 A12), radius tr - 2. P_c / Y_c are Ford circles tangent to x = 0 from the right / left; wall pieces are
tangent to x = -2 / x = 2. All are in the band packing B. Two printed traps in LPS are avoided by PROOF.md: the Ford
formula in Sec. 4 is rotated, and in Sec. 2.2 A^- should read A - (tr A - 2) I.

| item | verdict | note |
|---|---|---|
| (a) Thm 1.2 | OK, attribution | Only quoted in GAFA; proved in LPS Annals 2017 (arXiv 1309.3267). Read cl Gamma as cl(P-down) (m as a sup). m(C) on dGamma: correct. |
| (b) Thm 5.5 | OK | Lemma 6.1 = medians / centroid; the splitting-point rule is the unnumbered paragraph after it. |
| (c) Prop 2.8 | OK | Hypotheses: U open, u in C^{1,1}(U), D^2 u in dGamma a.e. LPS write out only the supersolution half; PROOF.md has its own proof. |
| (d) Defs 5.6-5.8, Thm 7.1, Sec 7.2 | OK, wording | Z = cl S is the hexagon including the three outer degenerate triangles. The newly filled set R = Z minus those, bounded by three arcs. Convexity of R is not stated by LPS (derivable); L10 Lemma T needs it. |
| (e) Thm 7.2 | MISSING STEP (claim true) | Thm 7.2 gives existence of SOME C^{1,1} u on cl S with D^2 u = m(C) on each T_C. "Matching our outer pieces" needs: (i) the vertex triangle is forced (unique up to translation and real scaling, Thm 5.4 / 6.3); (ii) C^1-matched quadratics with given vertices and Hessians are unique up to one common affine function ((7.6)-(7.7)); add it to u_0 of (7.1). Printed Lemma 7.4 has inconsistent constants. |
| (f) Sec 7.2 | OVERSTATED, harmless | LPS prove mu(V) >= kappa mu(R) for a universal kappa. "4/21" is an unproved remark, and it is a fraction of the contact triangle, not of the gap. |

**Is the contact triangle forced? Yes, and it is automatic here.** The triangulation is unique up to translation and real
scaling. Point reflection is allowed, so Lam_Y < 0 is fine. So edge x_j x_k must be parallel to l^{1/2}(c_G - c_i), with G
the inner Soddy circle; acuteness alone does not give a fill. By LPS Lemma 7.5 / Obs. 2.6, three quadratics C^1-matched at
three non-collinear points have D^2 phi_i = B^- + alpha_i q_i-perp (x) q_i-perp, with B^- a Soddy circle. For our triples
the other Soddy "circle" is the common tangent line, which gives the degenerate (collinear) root. So C^1 matching at
non-collinear contacts (proved, L10 2a) forces the LPS shape. **This argument is not yet written in PROOF.md.**

**Contradiction with LPS (already being fixed).** L10 (G1) "gap inside its contact triangle" is false: the gap lies in the
contact triangle plus the three outer tangent triangles (Sec. 7.2), and the child vertices lie beyond the contact
triangle (Lemma 7.4). PROOF.md rows that used (G1) (the hull/(G3) step, |N'| = 0, C^1 at seam and walls, u* -> 0 at the
walls) must use the hexagon version, L10 NOTES secs. 8-9. A rigorous bound: the hexagon's contact angles are exactly
90 deg, so each outer triangle's base angle is <= 90 - 53.13 deg and its apex height <= (3/8) edge.

**Top risks.** (1) The fill step is not yet a citation-level argument. (2) Contact-triangle containment was attributed
to LPS, who contradict it; it is now restated with hexagons and needs propagating. (3) LPS text defects and
attribution (Thm 1.2 is proved in the Annals paper; Lemma 7.4 typos; the 4/21 figure). None looks fatal.
