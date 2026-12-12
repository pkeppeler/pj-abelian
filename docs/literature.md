# L4 literature report: the sandpile identity on rectangles (square-to-band transition, H/W ~ 1.3629)

Date of search: 2026-12-12.

## Access notes (read first)

- **Read in full:** the five local PDFs, converted with `pdftotext`. Quotes from them are verbatim, apart from line breaks and math typesetting lost in conversion. Page numbers are those of the arXiv PDF. Text files: `*.raw.txt`.
- **Blocked:** arxiv.org (`curl` got HTTP 403 from the proxy; WebFetch got ENOTFOUND) and www.aimsciences.org (WebFetch ENOTFOUND). After two blocked hosts I stopped trying to fetch websites, as instructed.
- **Snippet-only:** everything below that is not a local PDF comes from WebSearch result snippets. These are summaries produced by the search tool, not full texts I read. They are tagged **[snippet]**. Treat them as reliable only for the words they quote, and check them against the paper before relying on them.
- **Unrefereed:** some 2026 items are recent preprints or Zenodo records. They are tagged **[unrefereed]**.

---

## 0. Normalisation cheat-sheet for Gamma-bar (from the local PDFs)

**LPS GAFA (arXiv 1208.4839v2), Sec. 1.1, p. 2.** A 2x2 symmetric matrix A is "stabilizable" if there is u: Z^2 -> Z with
  "u(x) >= 1/2 x^t A x and Delta^1 u(x) <= 3 for all x in Z^2"   (1.1)
where Delta^1 u(x) = sum_{y~x}(u(y)-u(x)) is the unnormalised Laplacian.
- Gamma is the set of stabilizable matrices.
- Parametrisation (1.5): M(a,b,c) := 1/2 [[c+a, b],[b, c-a]]. Its trace is c.
- A proper circle C = {(x-a)^2+(y-b)^2 = r^2} is mapped to m(C) := M(a, b, r+2).
- B is the band packing B_0 (lines x=0 and x=2, circle (x-1)^2+y^2 = 1) together with its translates by (2k,0). P = {m(C) : C in B}.
- **Theorem 1.2 ([17]), p. 4:** "Gamma-bar = P-down" (the downward closure in the semidefinite order).
- **Facts 3.5/3.6, p. 11:** "If A is rational and tr(A) < 2, then A in Gamma"; "If A is rational and tr(A) > 3, then A not in Gamma".
- **Also p. 11:** the height function c_0(a,b) = sup{c | M(a,b,c) in Gamma} satisfies 2 <= c_0 <= 3, and "c_0(a,b) = 2 for all a in 2Z and b in R".
- **Translation symmetry, p. 11:** "c_0(a+2,b) = c_0(a,b) = c_0(a,b+2)". It follows from "1/2 x(x+1) - 1/2 y(y+1) and xy are both integer-valued discrete harmonic functions".
- **Tangency criterion, Sec. 2.2 (Observation 2.6), p. 8:** with A^- := A - 2(tr A - 2)I, two matrices of trace > 2 "are externally tangent if and only if A_1 - A_2^- has rank 1 and internally tangent if and only if A_1 - A_2 has rank 1".

**LPS Annals (arXiv 1309.3267v4), Sec. 1.1, pp. 1-2.** This paper uses the other normalisation: Delta g <= 1, with A_C = 1/2 [[r+x_1, x_2],[x_2, r-x_1]] for the circle with centre (x_1,x_2) and radius r.
- **Theorem 1.1:** "A in S_2 is integer superharmonic if and only if either A <= A_C for some circle C in B, or trace(A) <= 0."
- **Remark, p. 2:** "the condition trace(A) <= 0 in the Theorem pulls in a Cantor set of matrices in the trace(A) = 0 plane which are in the topological closure of the downset ... but not in the set itself."
- **Conversion between the two papers:** "It is straightforward to translate between the two versions using the function f(x) = 1/2 x_1(x_1+1), which has Delta f = 1" (p. 1). GAFA p. 3-4 says the same: "By adding x_1^2 to each such g_A and M(2,0,2) to each A". So Gamma-bar(GAFA) = Gamma-bar(Annals) + I, up to the period-2 translation of B. Every trace is shifted by 2.

**Derived remark (mine, not from the literature).** Integer-valued quadratics with Delta^1 = 2 exactly, i.e. all-2 patterns, have Hessians M(2k, 2m, 2) with k, m in Z. These points (a,b) = (2k,2m) are exactly where the radius-1 circles of B touch the lines x in 2Z. Hence I = M(0,0,2) = diag(2,1) - e1 e1^t = diag(1,2) - e2 e2^t. The all-2 Hessian is therefore rank-one connected to the two trace-3 peaks m(circle centre (+-1,0), r=1) = diag(2,1) and diag(1,2). C^1 interfaces with these peaks are straight lines with normals e1 and e2.

---

## 1. Local PDFs: what each says on questions (a)-(d)

### 1.1 Caracciolo, Paoletti, Sportiello, "Conservation laws for strings in the Abelian Sandpile Model"
EPL 90 (2010) 60003; arXiv:1002.3974 (v1, 21 Feb 2010).

**(d)(i) On the identity.** There is only one passage, p. 2:
> "We have only a partial knowledge of the group identity for each Lambda (see e.g. [9, 13]; recently a complete characterization has been achieved for a simplified directed lattice, the F-lattice [14]) nonetheless they are easily obtained on a computer and they provide a first example of the intriguing complex patches in which we are interested."

Here [13] is Le Borgne-Rossin and [14] is CPS 2008. The paper derives nothing about the identity on squares or rectangles.

**Densities, p. 2.**
> "for large Lambda, recurrent configurations must have average density rho(z) >= 2 + o(1) (this bound is tight). So structures with density rho > 2, rho = 2 and rho < 2 are said respectively recurrent, marginal and transient."

**Rectangle protocol, p. 2.** Adding a grain to z_max = 3 on a rectangle produces "an inner rectangle, of strings (1,0) and (0,1), equidistant from the border of Lambda and having j on its perimeter, and its corners are connected to the corners of Lambda with strings (1,1) and (-1,1)".

**(c) Seams and strings.**
- Patch-vertex condition, eq. (1), p. 2, attributed to Dhar-Sadhu-Chandra [11]: sum_alpha (rho_{alpha+1} - rho_alpha) exp(2 i theta_alpha) = 0. It "has non-trivial solutions only for l >= 4".
- Strings: momentum k with gcd(k_x, k_y) = 1, and "E = |k|^2 ... the unit tile has exactly marginal density, rho = 2, irrespectively of the density of the surrounding background" (p. 3).
- Each string decomposes uniquely as k <- (p, q) with det[p; q] in SL(2,Z), a recursive (Stern-Brocot-like) structure (p. 3).
- Toppling profile across an interface, eq. (2), p. 4:
  T^(alpha+1) - T^(alpha) = r^2/2 (rho_{alpha+1} - rho_alpha) sin^2(theta - theta_alpha) + r E~^(alpha) sin(theta - theta_alpha) + O(1).
- This adds a linear "string" term to the quadratic interface term. Eq. (4): sum_alpha E~^(alpha) exp(i theta_alpha) = 0, read as "a Snell's law for ASM strings".
- Conclusion, p. 4: "The resulting structure is a fractal, a Sierpinski triangoloid, where the theoretical formula (1) has infinitely many distinct realizations."

### 1.2 Levine, Pegden, Smart, "Apollonian structure in the Abelian sandpile"
GAFA 26 (2016) 306-336; arXiv:1208.4839v2 (22 May 2014).

**(d)(i) On the identity.** The main text of v2 says nothing about the identity, squares or rectangles. The bibliography still lists [4] CPS 2008 ("Explicit characterization of the identity configuration"), [8] Dartois-Magnien ("Results and conjectures on the sandpile identity on a lattice") and [16] Le Borgne-Rossin. None of the three is cited in the v2 text, so an earlier version may have discussed the identity. v1 could not be accessed.

**(b) Scaling limit.**
- **Theorem 1.1 (from [23] = Pegden-Smart), p. 2**, for the single source: s-bar_n -> s_inf = Delta v_inf weakly-* in L^inf, where "v_inf := min{w in C(R^2) | w >= -Phi and D^2(w + Phi) in Gamma-bar}". The inclusion is in the viscosity sense.
- **p. 3:** u_inf = v_inf + Phi is "the least function ... that is non-negative, grows like Phi at the origin, and solves the sandpile PDE D^2 u in dGamma in {u > 0}".
- Bounded domains and the identity are not treated.

**(ii) Gamma-bar.** See Sec. 0 above.
- Sec. 3 gives an algorithm. Lemma 3.1, p. 9: "A in Gamma if and only if the configuration Delta^1 ceil(q_A) is stabilizable". For rational A this can be checked on a torus (Lemmas 3.3-3.4).

**(c) Seams and Apollonian curves.**
- **Theorem 1.3 / Theorem 7.2.** Piecewise-quadratic C^{1,1} solutions with D^2 u in A(A_1,A_2,A_3)-down. Their pieces form an "Apollonian triangulation".
- **Corollary 1.4, p. 6.** If u_inf is quadratic on three regions U_1, U_2, U_3 with pairwise tangent Hessians in P, meeting pairwise at single points x_k of an acute triangle, "then u_inf is piecewise quadratic in R and the domains of the quadratic pieces form the Apollonian triangulation determined by the vertices x_1, x_2, x_3".
- **Global geometry, p. 6:** "Going beyond Corollary 1.4's dependence on local boundary knowledge would seem to require an understanding the global geometry of s_inf, which remains a considerable challenge."
- **Line defects, p. 6:** observed patches are "sometimes punctuated by one-dimensional 'defects' which are not relevant to the weak-* limit".
- **Lemma 7.5 (the "seam lemma"), p. 21.** If quadratics phi_1, phi_2, phi_3 agree in value and gradient pairwise at three points p_k in general position, then "There is a matrix B and coefficients alpha_i such that D^2 phi_i = B^- + alpha_i (p_j - p_k)^perp (x) (p_j - p_k)^perp". So the three Hessians differ by rank-one terms perpendicular to the opposite sides. The proof of Corollary 1.4 uses this, plus acuteness, to force the fourth Hessian to be the Soddy "successor" (pp. 24-25).
- **Theorem 5.5, p. 15.** An Apollonian curve "has a unique tangent line at each point gamma(alpha). This line is at angle alpha/2 to the positive x-axis. In particular, gamma is a convex curve."
- **Sec. 6, p. 16, "1/3 Bezier".** Lemma 6.1: the spline lines are the medians and meet at the centroid. The curve is generated recursively from (p_1, p_2, c), where c is the intersection of the end tangents:
  > "(1) find the splitting point s as the centroid of triangle p_1 p_2 c. (2) compute the intersections c_1, c_2 of p_1c and p_2c, respectively, with the line through s parallel to p_1p_2. (3) carry out this procedure on the triples (p_1, c_1, s) and (s, c_2, p_2)."

  Then (p. 17): "the 'generalized quadratic Bezier curves' with constant 1/3 described by Paoletti in his thesis [22] are Apollonian curves."

  Derived remark (mine): this is de Casteljau with ratio 1/3, i.e. c_1 = p_1 + (c - p_1)/3, c_2 = p_2 + (c - p_2)/3 and s = (c_1 + c_2)/2 = (p_1 + p_2 + c)/3. The parabola would use 1/2.
- **Theorem 6.2.** Any three points in general position determine a unique Apollonian triangle, and all Apollonian triangles are affinely equivalent.
- **Lemma 6.4, p. 17.** The area is "4/7 A(T)". The proof of full measure (p. 23) also states "mu(V_l) = 4/21 A(Delta_0) exactly".
- **Remark 4.4 / Lemma 4.3.** The median rule for successor circles.

**(iii) Open problems, Sec. 8, p. 25.**
- "Problem 1. ... the analogous set Gamma(L) of stabilizable matrices for other lattices L is an intriguing open problem."
- "Problem 2. Is there a closed-form characterization of Apollonian curves?"
- Also: "the determination of their Hausdorff dimension".

### 1.3 Levine, Pegden, Smart, "The Apollonian structure of integer superharmonic matrices"
Ann. of Math. 186(1) (2017), p01; arXiv:1309.3267v4 (17 Jul 2017).

**(d)(i)** Says nothing about the sandpile identity. The only "identity" in the text is a group identity in a proof.

**(ii)** Theorem 1.1 and the normalisation are given in Sec. 0. In addition:
- **Theorem 1.2:** every C in B has a maximal integer superharmonic representative g_C that is L_C-periodic up to an affine term (eq. 1.5).
- **Theorem 1.3:** 90-degree-symmetric tiles T_C tile the plane by L_C, and "except when C has radius 1, each tile in T_C + L_C borders exactly 6 other tiles".
- **Ford circles (Sec. 4.2, p. 10).** "the reduced fractions ... are in algebraic bijection with the circles in B_0 that are tangent to the vertical line through the origin ... (p,q) -> (q^2, 1, 2pq)". This gives "the classical relationship between the Ford circles and the Farey fractions". This is the only Farey/Stern-Brocot structure in the local PDFs. The Ford-circle odometers have a closed form near the tile boundary. Lemma 4.1, p. 11: "g_pq(x) = ceil(p/q x_1 x_2) for x in [0,q]^2 \ [2,q-2]^2".
- **Diamond circles (Sec. 4.3).** C_k = (2k(k+1), 2k^2 - 1, 2k(k+1)), with a closed-form odometer.

**(iii) Open problems and remarks.**
- "Conjecture 1.4. If T is a primitive, regular, hexagonal tiling of Z^2 by 90 degree symmetric tiles, then T = T_C + L_C + v for some C in B" (p. 5).
- "An intriguing open problem is to describe the set of integer superharmonic matrices ... for periodically embedded graphs other than Z^2" (p. 6).
- "The weak-* limiting sandpile s ... appears to have the curious property that it is locally constant on an open neighborhood of the origin" (p. 6).
- On CPS: "we believe that the 2-dimensional backgrounds it generates are precisely the Laplacians Delta g_C for C in B" (p. 6).
- A self-contained proof of L_C = Lambda_C "can be found" is expected (p. 7).

### 1.4 Kalinin, Shkolnikov, "Tropical curves in sandpiles"
arXiv:1509.02303v2 (26 Oct 2015). Published version: C. R. Math. Acad. Sci. Paris 354 (2016); venue not verified this session.

**(d) On the identity.** One sentence, p. 2: "Unfortunately, it is little known about the structure of particular elements of the sandpile group [8]", where [8] is Le Borgne-Rossin. Also p. 3: "A stable state phi is recurrent if and only if it can be represented as phi = (3 + psi)° for some state psi."

**Regime.** The paper studies the linear (tropical) regime: a polygon of size N, starting from the state 3 plus finitely many grains. The odometer is rescaled as "F~_N(x) = 1/N F_N([Nx])" (Theorem 5, p. 5) and converges to a piecewise-linear tropical polynomial F_{Omega,P} ("the point-wise minimum of all polynomials F of all Omega-tropical curves that pass through P", Theorem 4).

The identity's potential grows like W^2 (the quadratic, Pegden-Smart/LPS regime), so this paper does not describe the identity's macroscopic patches. It describes only the thin one-dimensional defects. That last point is my inference from the scalings; the paper does not say it.

### 1.5 Kalinin, Shkolnikov, "Sandpile solitons via smoothing of superharmonic functions"
arXiv:1711.04285v1 (12 Nov 2017). Later published in Comm. Math. Phys. (2020); not verified this session.

**(d) On the identity.**
- Abstract, p. 1: "Thus we made a step towards understanding the phenomena of the identity in the sandpile group for a square where solitons appear according to experiments."
- Sec. 12.2, p. 15: "The sandpile on Z^2 exhibits a fractal structure; see, for example, the pictures of the identity element in the critical group [18]" (Levine-Propp). Also "As far as we know, only a few cases have a rigorous explanation." Then "Our research ... rigorously explains appearance of thin balanced graphs (which are called defects in [22]): in most of these fractal pictures one can find solitons which propagate along such graphs".
- No statement about squares versus rectangles, and no statement about which regime the identity is in.

**Results.**
- **Theorem 1, p. 2:** "For each p, q in Z, gcd(p,q) = 1 there exists a unique (up to a translation in Z^2) movable (p,q)-periodic line-shaped state. Furthermore, it is (p', q')-movable, where p'q - pq' = 1."
- Solitons are 3 + Delta theta_F, where theta_F is the canonical smoothing of F = min(0, p_1 x + q_1 y) (Remark 2.11).
- Triads and nodes come from min of 3 and 4 linear functions (Theorem 2).
- Acknowledgment, p. 3: thanks "Andrea Sportiello for sharing his insights on perturbative regimes".

---

## 2. Web literature, by question

### (a) The identity on rectangles and squares: what is known beyond Le Borgne-Rossin and Marguin

**1. Le Borgne, Rossin, "On the identity of the sandpile group", Discrete Math. 256(3) (2002) 775-790. [snippet]**
- Abstract: "the identity on grids of size p x q with p > 2q can be decomposed into three parts". The proof "rests on studying the toppling of a single pile of chips on an infinite, uniformly filled grid".
- The French résumé on the same ScienceDirect page reportedly says q > 2p, an orientation typo.
- A CORE copy titled "On the Identity of the Sandpile Group" (perhaps the LaCIM 2000 conference version) gives the condition as **q >= p(2+3*sqrt2)/2 (about 3.12 p)**, and says "Extremal parts are symmetric whereas the central one has 2 grains of sand on every vertex."
- So the known rigorous threshold for the three-part (band) regime is an aspect ratio of 2, or about 3.12 in the other version. Neither is sharp compared with 1.3629. Check this against the PDF the project already has.

**2. Dartois, Magnien, "Results and conjectures on the sandpile identity on a lattice", DMCS'03, DMTCS Proc. AB (2003) 89-102, doi:10.46298/dmtcs.2308. [snippet]**
- The burning algorithm is extended to an infinite lattice, "which allows one to prove that the first steps of the algorithm on a finite lattice are the same whatever its size".
- It introduces "a new configuration, which shares the intriguing properties of the identity, but is easier to study".
- It conjectures an O(n^3 log n) computation time.
- Conjecture 4.1 concerns the 2p x 2p identity: arm heights equal the neighbouring height minus one. A 2026 Zenodo note [unrefereed] says this rule fails at sides 18, 24 and 28.
- Excerpt: "for the identity in the central area of a 2p x 2p lattice, there is a whole square in the central area of the lattice where all squares contain exactly two grains".
- Full text not accessed. No rectangle-transition statement was found in the snippets.

**3. Marguin (1997).** Search found only a bibliography entry: "O. Marguin, Application de méthodes algébriques à l'étude algorithmique d'automates cellulaires et à l'analyse par ondelettes, 1997". Content not accessible.

**4. Dhar, Ruelle, Sen, Verma, "Algebraic aspects of Abelian sandpile models", J. Phys. A 28 (1995) 805-831; cond-mat/9408022. [snippet]**
- Shows small-square identities (App. C).
- A 2026 Zenodo note cites "Dhar, Ruelle, Sen and Verma's Question 2, §7" as asking whether the even-to-odd transfer holds at every size.
- One garbled snippet mentions a central square of "approximately 4/25"; this was not verified and its source is unclear.

**5. Moore, Nilsson, "The computational complexity of sandpiles", cond-mat/9808183. [snippet]** Notes that for odd n the identity is the (n-1)x(n-1) identity plus a central cross.

**6. Creutz, "Abelian sandpiles", Computers in Physics 5 (1991) 198.** The first identity pictures. Per Lang-Shkolnikov, CR Math 2022 [snippet]: "on many domains, this identity is composed of self-similar fractal patterns". The patterns look very similar on rectangles with the same aspect ratio, which "led to conjectured scaling limits".

**7. Caracciolo, Paoletti, Sportiello, "Explicit characterization of the identity configuration in an Abelian Sandpile Model", J. Phys. A 41 (2008) 495003; arXiv:0809.3416. [snippet]**
- Abstract: on "rectangular portions of Z^2 complex quasi-self-similar structures arise".
- The directed (pseudo-Manhattan / F-lattice) variant on squares "shows a remarkable exact structure, asymptotically self-similar".
- "cylinders, through their extra symmetry, allow an easy determination of the identity, which is a homogeneous function".
- Nothing on the Z^2 rectangle transition was found in the snippets.

**8. Paoletti, "Deterministic Abelian Sandpile Models and Patterns", Springer Theses 2014 (PhD Pisa 2012). [snippet]**
- Chapters: "Identity Characterization" (pp. 57-78; F-lattice formula; sections "A prolog: cylindric geometries", "Pseudo-Manhattan Lattice", "Manhattan Lattice") and "Pattern Formation" (pp. 79-123; strings and backgrounds; Sec. 5.6 "The Sierpinski triangle").
- Appendices include "generalized quadratic Bezier curves".
- Full text not accessed.

**9. Holroyd, Levine, Mészáros, Peres, Propp, Wilson, "Chip-firing and rotor-routing on directed graphs", Progr. Probab. 60 (2008); arXiv:0801.3306. [snippet]** Figure of the L x L identity for several L. Kaiser (item 12) cites this paper [HLM+08] as having stated the central-square problem as open.

**10. Klivans, "The Mathematics of Chip-Firing", CRC 2018. [snippet]**
- Lists as open: "prove that the identity element of the grid graph has a large square of constant value centered at the origin".
- Notes the 2n x 2n identity has a central square of 2s "whose size is linear in the size of the grid".

**11. Sportiello, "The limit shape of the Abelian sandpile identity", talk, Limit Shapes workshop, ICERM, 14 April 2015.**
- Cited in item 12 as [Spo15]: "In 2015, Sportiello [Spo15] announced an explicit characterization of the limiting geometry of the identity configuration on square domains." [snippet]
- Levine's slides "Circles in the sand" list, for the identity of the n x n grid, "Determine the limit shape!" with "Le Borgne-Rossin 2002, Sportiello 2015+". [snippet]
- **The most relevant item found, but no written version could be located.** Abstract, slides and video were not accessed.

**12. Kaiser, "On the central square of constant height of the identity sandpile in square boxes with wired boundary conditions", arXiv:2612.11003 (7 Dec 2026). [snippet][unrefereed]**
- Main result: for even side lengths, large enough, "the identity configuration contains a concentric square whose side length is at least a fixed positive fraction of that of the original domain and in which every vertex carries exactly two particles".
- Method: "Our proof combines the burning criterion with a discrete-to-continuum rigidity argument". It "does not require an identification of the continuum scaling limit".
- Open: "A natural next question concerns the precise asymptotic size of the central square."
- Squares only. No rectangle statement was found.

**13. Shmalo, "Odd square sandpile identities from even ones by duplicating the central cross of the potential", Zenodo 25015523 (2026). [snippet][unrefereed]**
- Claims u_{2c+1} is obtained from u_{2c} by duplicating the central row and column of the potential, so odd squares inherit Kaiser's theorem.
- A companion record, "Exact cross and central strip insertion in wired sandpiles" (Zenodo 25068563; author not confirmed), claims "a linear-size guarantee, with no exact asymptotic fraction asserted".
- A GitHub repo (ikorfale/errata-sandpile, made by an AI agent) reports exact identities for N up to 320, plus 384 and 512.
- Note: "central strip insertion" may be relevant to the band regime of tall rectangles; content not accessed.

**14. Lang, Shkolnikov, "Harmonic dynamics of the abelian sandpile", PNAS 116(8) (2019) 2821-2830; arXiv:1806.10823. [snippet]**
- Harmonic fields act on the identity: second- and third-order fields give "smooth stretchings, respectively translations", fourth-order fields give "magnifications and rotations".
- "the dynamics induced by H4a on a rectangular or a circular domain show the emergence of a central square and surrounding patches typical of the sandpile identity on a square domain".
- One snippet mentions the central square being "disassembled in the horizontal direction into many tropical curves and thus becomes a rectangle of shrinking width and growing height". This is under the harmonic dynamics, not the identity of a rectangle; exact wording not verified.
- Also: "corresponding results for the sandpile identity, such as a closed formula for its construction, are still missing", and "recently a proof for the scaling limit of the sandpile identity was announced".

**15. Lang, Shkolnikov, "Sandpile monomorphisms and limits", C. R. Math. 360 (2022) 333-341; arXiv:1904.12209. [snippet]** Tilings of polyforms give sandpile-group monomorphisms and the "first definition of scaling limits for the sandpile group on the plane". Open whether limits along different polyform sequences are isomorphic.

**16. Kalinin, "Pattern formation and tropical geometry", Front. Phys. 8 (2020) 581126. [snippet]**
- "more intricate instances of the line-shaped patterns, namely, in the identity element of the sandpile group of Omega, await an explanation".
- "the identity of the sandpile group for a cylinder consists of linear-shaped patterns" (Fig. 3).

**17. Melchionna, "The sandpile identity element on an ellipse", DCDS 42(8) (2022) 3709-3732; arXiv:2007.05792. [snippet]**
- Abstract: "The recurrent representative of the identity element of the sandpile group on this graph consists predominantly of a biperiodic pattern, along with some noise. We show that as the lattice spacing tends to 0, the fraction of the area taken up by the pattern in the identity element tends to 1."
- Setting: ellipses E_{A,k} with A in Gamma^+, where "The matrices A in Gamma^+ correspond exactly to the peaks of the cones in Theta".
- Has a section "The Sandpile Boundary Value Problem" characterising the identity.
- Exact definition of E_{A,k} not accessed.
- **This is the only rigorous scaling result for the identity on a Z^2 domain found**, and it covers a domain shape matched to a single peak, where there are no seams.

**18. Fractal graphs (for contrast). [snippet]**
- Kaiser, Sava-Huss, "Scaling limit of the sandpile identity element on the Sierpinski gasket", arXiv:2308.12183.
- Kaiser, Sava-Huss, Überbacher, arXiv:2603.12006 (Comp. Appl. Math. 2026): the identity = c*1 + Laplacian of distance to a corner; the second-order term converges.
- That paper still lists the Z^2 central-square conjecture as open.

**Searches with no relevant hits:** "sandpile identity rectangle aspect ratio", "identity transition square band", "1.36", "pillar", "cap" with identity. **No source states or depicts the square-to-band transition at H/W ~ 1.36, a cap height ~ 0.68 W, or any critical aspect ratio below 2.**

### (b) Scaling limit of the identity: what is proved

- **Pegden, Smart, "Convergence of the Abelian sandpile", Duke Math. J. 162(4) (2013) 627-642; arXiv:1105.0111.** Single source n*delta_0. Odometer and sandpile converge weakly-* to the obstacle problem above (LPS Thm 1.1). Snippet: the methods extend "to essentially any sandpile with a periodic initial configuration". Bounded domains and the identity are not covered in what I read.
- **Pegden, Smart, "Stability of patterns in the Abelian sandpile", Ann. Henri Poincaré 21 (2020); arXiv:1708.09432. [snippet] The closest rigorous work to this project.**
  - They study u_n on nOmega with "cutoff" 2. "Delta u_n + 1 is the unique recurrent configuration on the lattice inside nOmega that topples to the all-ones configuration", whereas "for the standard cutoff-3 case, the identity is the recurrent configuration equivalent to all zeros".
  - "the limit of (1) when Omega = (0,1)^2 has a piece-wise quadratic solution that can be explicitly computed by our earlier work"; "The construction is similar to that of a Sierpinski gasket, and the pieces are generated by an iterated function system".
  - **Key sentence:** "the ansatz of Sportiello can be used to adapt these methods to the square with cutoff 3, which yields the continuum limit of the sandpile identity on the square". They chose 2 because it "makes the rigorous determination of the scaling limit cleaner than it would be to confirm Sportiello's ansatz for the case where the cutoff is 3".
  - Main theorems: pattern stability ("when a recurrent function is close to [a pattern], then it is equal to translations ... in balls covering almost the whole domain") and a convergence rate when the limit is regular.
  - Exact eq. (1), the domain hypotheses and the theorem numbers were not accessed. Read this paper in full before anything else.
- **Melchionna 2022 (above):** proved convergence, in area fraction, of the identity on peak-adapted ellipses.
- **Kaiser 2026 (above):** a positive-fraction 2-square on even squares, proved without the continuum limit.
- **Bou-Rabee, "Convergence of the random Abelian sandpile", Ann. Probab. 49(6) (2021) 3168-3196; arXiv:1909.07849. [snippet]** Random initial states on bounded domains. The limit is the Laplacian of an obstacle problem "with two operators", one depending on the randomness. A template for bounded-domain or Dirichlet versions.
- **Bou-Rabee, "Integer superharmonic matrices on the F-lattice", arXiv:2110.07556. [snippet]** The F-lattice analogue of Gamma is "an overlapping circle packing". This proves a conjecture of Smart (2013) and "completely describes the scaling limit of the Abelian sandpile on the F-lattice". Relevant because CPS 2008 have an exact identity on the F-lattice.
- **Aleksanyan, Shahgholian, "Discrete balayage and boundary sandpile", J. Anal. Math. 138 (2019) 361-403; arXiv:1607.01525, and "Perturbed divisible sandpiles and quadrature surfaces", arXiv:1703.07568. [snippet]** Boundary-sandpile and balayage free-boundary problems. Scaling limits for single-source models; Lipschitz regularity of free boundaries. Nothing on the identity.
- **Not relevant to the identity (different regime), noted for completeness [snippet][unrefereed]:**
  - Kalinin, "Straight boundary segments in the limiting shapes of Abelian sandpiles", arXiv:2611.38060: single-source limit shape, background h <= 2.
  - Serrano, Shkolnikov, Varypaev, Kalinin, Lupercio, "Sandpile topplings generate a Monge-Ampère field...", arXiv:2611.38299, and Lupercio-Shkolnikov arXiv:2608.13500: dilute additions give a Monge-Ampère equation with Dirichlet data.

**Status.** I found no published theorem that U/W^2 converges for the identity on squares or rectangles. It is plausible under the Pegden-Smart framework, with Pegden-Smart 2020 saying explicitly that Sportiello's ansatz would give the square case, but no written proof or explicit square/rectangle solution was found.

### (c) Seams between Apollonian pieces, 1/3-Bezier curves, question-mark and Farey structure

- **LPS GAFA:** Lemma 7.5 (rank-one structure of three C^1-matched quadratics), Corollary 1.4 (local-to-global via acute triangles), Apollonian curves (Thm 5.5; Sec. 6 recursion; "generalized quadratic Bezier curves with constant 1/3"), area 4/7, and open Problem 2 (closed form). Details in Sec. 1.2.
- **Paoletti thesis:** an appendix on "generalized quadratic Bezier curves". Not accessed.
- **CPS 2010:** interface profile eq. (2), with quadratic density-jump and linear string terms; vertex laws (1) and (4); SL(2,Z) string composition k <- (p,q).
- **Dhar, Sadhu, Chandra, "Pattern formation in growing sandpiles", EPL 85 (2009) 48002; arXiv:0808.1732. [snippet]** Source of the vertex condition (1). On the F-lattice the patches are 3- or 4-sided polygons.
- **Kalinin-Shkolnikov 2017:** existence and uniqueness of solitons (thin seams of the linear regime) for every primitive direction, and triads with p_1 q_2 - p_2 q_1 = 1. Fits the unimodular (Farey-neighbour) rule of CPS.
- **Farey:** only the Ford-circle/Farey correspondence in the LPS Annals paper (Sec. 4.2) and the SL(2,Z)/unimodular rules in CPS and KS.
- **Minkowski question-mark function:** **no source links it to sandpiles** (searches for "sandpile" with "Minkowski question mark" or "Stern-Brocot" gave nothing).

### (d) Answers specific to the local PDFs (summary)

- **(i) Identity on squares or rectangles:**
  - LPS (both papers): nothing in the text. GAFA v2 still carries uncited references to Le Borgne-Rossin, Dartois-Magnien and CPS 2008.
  - KS 2015: one sentence ("little known").
  - KS 2017: abstract sentence plus Sec. 12.2, saying solitons explain the thin defects seen in identity pictures.
  - CPS 2010: one sentence ("partial knowledge").
  - **No local PDF says anything about rectangles.**
- **(ii) Gamma-bar:** see Sec. 0, with both normalisations, the facts c_0 in [2,3] and c_0 = 2 on a in 2Z, and the period-2 symmetry.
- **(iii) Open problems:**
  - LPS GAFA Problems 1-2, Hausdorff dimension, and the "global geometry" remark.
  - LPS Annals Conjecture 1.4, other lattices, and local constancy at the origin.
  - KS 2017: "A lot of work is to be done in future".
- **Kalinin-Shkolnikov on "which regime":**
  - Neither paper discusses the identity's regime.
  - Their regime is linear (odometer about N, tropical).
  - The identity's macroscopic structure is quadratic (U about W^2, LPS/Pegden-Smart). Its line defects are the KS solitons, which are invisible in the weak-* limit (LPS GAFA p. 6).
- **CPS on the identity:** the 2010 paper derives nothing about the identity. The relevant CPS paper is the 2008 J. Phys. A one: exact identity on F-lattice squares, homogeneous identity on cylinders, and "quasi-self-similar" structure on Z^2 rectangles, which they do not solve. Snippet only.

---

## 3. Gaps: what nobody seems to have done

1. **The square-to-band transition in W x H rectangles.** No paper, preprint, talk abstract or picture was found that identifies it, nor the critical ratio H/W ~ 1.3629 or the cap height ~ 0.68147 W. The only rigorous rectangle result is Le Borgne-Rossin's sufficient condition for the three-part structure (p > 2q in the Discrete Math abstract; q >= p(2+3*sqrt2)/2 in another version). It is not sharp and gives no cap geometry.
2. **A written scaling limit of the identity on a square or rectangle.**
   - Sportiello announced one for squares (ICERM 2015). Pegden-Smart (2020) say his ansatz plus their methods would give it, but proved only the cutoff-2 (all-ones class) square case.
   - No written construction of the cutoff-3 (identity) continuum solution was found for squares, let alone rectangles, nor its dependence on aspect ratio.
   - Kaiser (2026) proves a positive-fraction central 2-square only for even squares, and lists the exact asymptotic size as open.
3. **A boundary-value (Dirichlet / wired) formulation of the sandpile PDE for the identity on general convex domains.** No paper states it with existence and uniqueness. It seems implicit in Pegden-Smart 2020 and in Melchionna's "Sandpile Boundary Value Problem" section, both not accessed in full.
4. **Global seam theory.** LPS handle Apollonian triangulations seeded by three pairwise-tangent pieces meeting at an acute triangle (Corollary 1.4). They state that the global geometry "remains a considerable challenge". No work was found on how a band-packing solution meets a domain boundary or "frozen" regions, or how its topology changes as a domain parameter varies (a bifurcation).
5. **A closed form for Apollonian curves** (LPS Problem 2) and the Hausdorff dimension of Apollonian triangulations: open.
6. **Minkowski question-mark function in sandpiles:** nothing found. The Farey/SL(2,Z) structure appears only through Ford circles (LPS Annals §4.2) and the string/soliton unimodularity rules (CPS 2010; KS 2017).
7. **Not accessed** (would most likely close or sharpen the gaps above):
   - Pegden-Smart 1708.09432 full text: eq. (1), the theorem on (0,1)^2, and the remark on Sportiello.
   - Sportiello ICERM 2015 (slides or video).
   - Kaiser 2612.11003 full text.
   - Le Borgne-Rossin and Dartois-Magnien full texts, to settle the p > 2q versus (2+3*sqrt2)/2 discrepancy and the cap structure in their proof.
   - Melchionna 2007.05792 (the boundary value problem).
   - Paoletti thesis Ch. 4 and the Bezier appendix.
   - The Zenodo note on "central strip insertion".


## Addendum (2026-12-12): full texts uploaded by the user

* **Pegden-Smart, "Stability of patterns in the Abelian sandpile", arXiv:1708.09432v2.** Problem (1): the pointwise
  least u_n : Z^2 -> Z with Lap u_n <= 2 in Z^2 cap n Omega and u_n >= 0 outside. "We know from [15] the quadratic
  rescalings u_n(x) = n^-2 u_n([nx]) converge uniformly as n -> infinity to the solution of a certain partial
  differential equation ... The arguments establishing this are relatively soft and apply in great generality."
  ([15] = Pegden-Smart, Convergence of the Abelian sandpile, arXiv:1105.0111.) Sec. 2.5: cutoff 2 vs 3 differ by
  adding multiples of q(x) = x1(x1+1)/2; "for the standard <= 3 cutoff ... the identity element is the unique
  recurrent configuration equivalent to the all-zeros configuration". They chose 2 because it "makes the rigorous
  determination of the scaling limit cleaner than it would be to confirm Sportiello's ansatz for the case where the
  cutoff is 3". Sec. 4: explicit piecewise-quadratic solution of D^2 u in dGamma on (0,1)^2, u = 0 outside, for cutoff 2,
  via supersolutions generated by an iterated function system (Theorem 15, from [11, 12]).
* **Kaiser, arXiv:2612.11003v1.** Theorem: on Q_m = {-m, ..., m-1}^2 the identity has a concentric square of 2s of side
  at least a fixed positive fraction of 2m, for all large m. Sec. 7: "It would be interesting to determine the limit
  lim L_m / 2m and to identify its value explicitly." (Our conditional prediction: 1 - 1/tau = 0.41684.)
* Also uploaded but not relevant here: Colomo-Sportiello, arXiv:1605.01388 (six-vertex arctic curves, tangent method);
  Betea, "Limit shapes in the Schur process" (ICERM 2015 slides).

## Addendum 2 (2026-12-12): LPS GAFA Sec. 2.3, 5-7 read for patch shapes and certificates (orchestrator)

The user uploaded arXiv:1208.4839v2 again. (L4 already had a copy; sec. 1.2 above covers the statements, but nobody had
mined Secs. 5-7 for the geometry L6 needs.) Summary in my words; page numbers are those of the arXiv PDF.

* **Prop. 2.8, p. 9 (with proof, no Jensen):** u in C^{1,1}(U), D^2u(x) in dGamma for a.e. x => D^2u in dGamma in the
  viscosity sense. The proof perturbs a touching quadratic by -eps|x|^2/2 + p.x, uses that the touching-point set A
  maps onto a ball of slopes by a Lipschitz map (so |A| > 0), and picks a point of A where D^2u exists. This is the
  interior half of L9's Theorem V with a self-contained published proof. Prop. 2.7 (comparison) is stated without
  proof ("standard machinery").
* **Certificate for dGamma (derived from Thm 1.2 + (1.5)).** M(x,y,t) <= m(C) iff r_C + 2 - t >= |(x,y) - centre(C)|.
  So cl Gamma = {M(x,y,t) : t <= 2 + m(x,y)} with m(z) = max over C in B of (r_C - |z - centre(C)|) (the depth of z inside
  the packing). For A = m(C) with C in B, the centre of C lies in no other circle (disjoint interiors), so
  m(centre) = r_C and A is exactly on dGamma. Every model Hessian whose circle is in the band packing (plus translates)
  is therefore certified, given LPS Thm 1.2 ([17]).
* **Patch shape = Apollonian triangle (Defs. 5.6-5.8, Thm. 5.5, Lemma 6.1, Lemma 6.4).** Bounded by three Apollonian
  curves that meet tangentially at the three vertices (interior angles 0, cusps). Each curve has a monotone tangent
  angle (alpha/2), and the curves bow into the patch, so the patch lies strictly inside the Euclidean triangle of its
  vertices. Area 4/7 of that triangle. Tangent lines at the vertices are the medians of the vertex triangle. Each
  curve is the 1/3 Bezier recursion of sec. 1.2 from its endpoints and the intersection of its end tangents.
* **Outer pieces = degenerate Apollonian triangles (Def. 5.7, Sec. 7.1).** The three pieces bounding the gap occupy,
  near it, the region between one Apollonian curve and the two tangent lines at its ends. Straight sides of adjacent
  outer pieces meet at right angles. Starting function (7.1): u_0 = 1/2 x^t A_4^- x + 1/2 (v_i.(x - p_j))^2 on T_{A_i}, where
  A_i = A_4^- + v_i (x) v_i and A_4 is the successor.
* **Where a child touches its parents (Remark 5.9, Claim in 7.1, Lemma 7.4).** A child triangle meets each parent at
  one of its own vertices, which lies on the parent's facing boundary curve (the right-angle condition). Lemma 7.4
  gives the child explicitly. With p_i the parents' mutual contacts and v_i perpendicular to p_j - p_k, the child piece
  is phi_0 = 1/2 x^t B^- x + (beta/2)|x - X_0|^2 + linear, with beta = 2(tr B - 2) so that the Hessian is B. (The
  printed lemma writes "tr(B)" for beta and is not consistent about it; rederive before use.) It touches parent i at
  y_i = X_0 + t_i v_i with t_i/(v_i.p_j) > 1, i.e. **beyond the parents' contact triangle**, on the ray from X_0
  perpendicular to the opposite side. As printed, X_0 has trilinear coordinates ((tr A_i - tr B)/tr A_i)^(-1/2), with
  the same notational caveat. This explains L6's edge parameters > 1.
* **Full measure (Sec. 7.2).** Each child takes a fixed fraction of its gap (4/21 of the parents' contact triangle), so
  the unfilled area at level t is at most (1 - kappa)^t times the initial gap. The fill is C^{1,1} (Thm 7.2).
* **Scope (p. 6).** LPS cover only fills of acute three-piece gaps from local boundary data. Gaps that involve our seam
  (degenerate pieces q_c) or the walls are outside LPS; those are ours to prove.
