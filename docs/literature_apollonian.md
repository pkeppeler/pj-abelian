# L12 literature report: Apollonian curves, de Rham trisection curves, prior art for the switch ratio, Lean tooling

Date of search: 2026-12-12. Literature line L12. Companion link list: `docs/literature_apollonian_sources.txt`.

## How to read this

- **Access levels.** Each source is tagged:
  - **[full text]**: I read the text (PDF via `pdftotext`, or the publisher's OCR).
  - **[README]**: a repository's own README, i.e. a self-description. I did not build or audit the code.
  - **[snippet]**: search-engine summary only. Trust it only for the words it quotes.
- **Quotes.** Quotes are verbatim, apart from line breaks and math lost in text extraction. The de Rham 1959 quotes come from e-periodica's OCR, which garbles some symbols; where OCR lost a symbol I say so.
- **Claim status labels** used below:
  - **(i)** already known, with a reference;
  - **(ii)** partly known;
  - **(iii)** not found anywhere.
- **Systematic citation sweep (Q1, Q3).**
  - OpenAlex lists 79 works citing LPS GAFA (W1911280028) or LPS Annals (W1522261889), counted as the union of both lists.
  - I downloaded the full text of all 54 that have an arXiv version and grepped them. Patterns: `apollonian curve|apollonian triangle|bezier|bézier|de rham|question.mark|corner.cutting|trisection|problem 2|closed.form characteri`, and for Q3 `1\.36[0-9]|0\.681|aspect ratio|1\.3627|0\.6814` plus `rectang`.
  - Semantic Scholar's citation list for LPS Annals (47 entries) added 4 titles not in OpenAlex, none on topic. The GAFA list was rate-limited (HTTP 429) on both tries.
  - Google Scholar was not queried, since it blocks automated clients.

---

## Q1. Apollonian curves: identification, closed form, LPS Problem 2

### Sources

**1. Levine, Pegden, Smart, "Apollonian structure in the Abelian sandpile", GAFA 26 (2016) 306-336; arXiv:1208.4839v2. [full text]**
- Sec. 6, p. 17: "the 'generalized quadratic Bezier curves' with constant 1/3 described by Paoletti in his thesis [22] are Apollonian curves."
- Sec. 8: "Problem 2. Is there a closed-form characterization of Apollonian curves?"
- LPS cite neither de Rham nor any corner-cutting or subdivision literature.
- Confidence: high.

**2. G. Paoletti, "Deterministic Abelian Sandpile Models and Patterns", PhD thesis, Univ. Pisa 2012 (Springer Theses 2014). [full text]** Open-access copy: tesidottorato.depositolegale.it handle 20.500.14242/127753 (`tesi.pdf`).
- Appendix C, "Generalized quadratic Bézier curve" (thesis pp. 138-140), generalises de Casteljau's midpoint rule to x_C' = (1-c)x_A + c x_C, x_C'' = (1-c)x_B + c x_C, x_D = (x_C' + x_C'')/2.
  - "The Bézier case corresponds to c = 1/2. The geometric construction of Sierpiński profiles ... corresponds to the case c = 1/3."
- Regularity at the bisection (dyadic) points:
  - For c != 1/2 the curve behaves locally as |x|^gamma, with gamma = ln((1-c)/2)/ln c.
  - "c = 1/3 is the smallest value of c such that the curve is C^1". (As printed; with his formulas the C^1 range appears to be c >= 1/3.)
  - For c = 1/3 the recursion matrix is a Jordan block (1/3)[[1,1],[0,1]]. This gives "f(x) ~ -x/ln x" near a bisection point, and "the first derivative is still continuous, and the second derivative has an integrable singularity of the form ~ 1/(x (ln x)^2)".
  - He also mentions "the curious point c = 0.6478... (root of 2c^4 + c - 1 = 0)".
- Paoletti cites neither de Rham nor Minkowski. The thesis has no "de Rham", "Minkowski" or "question mark" anywhere (grep).
- Confidence: high.

**3. Identification with de Rham (derived here; not found stated anywhere).**
- Paoletti's c = 1/3 rule, and hence LPS's 1/3 rule, is corner cutting in the ratio 1:1:1, i.e. omega = 1/3, applied to the control polygon (2p_1 - c, c, 2p_2 - c). In de Rham's terms this is "trisection" with beta_1 = alpha = beta_2 = 1/3.
- Algebra: the cut points on the two sides at c are c - (2/3)(c - p_i) = p_i + (c - p_i)/3, which are LPS's c_1 and c_2. The new edge's midpoint is (p_1 + p_2 + c)/3, which is LPS's centroid s.
- In de Rham's 1959 normalisation, M(0) = (0,0), S_1 = (1,0), M(1) = (1,1). That is exactly LPS's triple with p_1 = (0,0), c = (1,0), p_2 = (1,1). De Rham's dyadic parameter t is then LPS's recursion depth address.
- The orchestrator already checked this numerically (FINDINGS 19:47Z, 4.4e-16).
- **Status (ii).** Each half is published: LPS = Paoletti c = 1/3; Paoletti c = 1/3 = de Rham 1:1:1 trisection. No source states that the two coincide, and none cites the other side.

**4. Closed form via Minkowski's ?(x) (derived here; partly known).**
- **Published part.** De Rham 1959 (Q2, source 5), Sec. 3, eq. (13), gives the functional equations of the tangent slope m(t) of a trisection curve in his normalisation. Read from the OCR:
  - m(t/2) = gamma_1 m(t) / (1 + gamma_1 m(t)),
  - m((1+t)/2) = (gamma_2 + m(t)) / gamma_2,
  - with gamma_i = beta_i/alpha.
  - The ratio convention gamma_i = beta_i/alpha is my reading. It is consistent with de Rham's own parabola case gamma_1 = gamma_2 = 1/2 (beta = 1/4, alpha = 1/2, Chaikin).
- **For 1:1:1 (gamma_1 = gamma_2 = 1)** the equations become m(t/2) = m/(1+m) and m((1+t)/2) = 1 + m.
  - Put x = m/(1+m). The two maps become x -> x/(1+x) and x -> 1/(2-x).
  - These are the two standard self-similarities of Minkowski's function: ?(x/(1+x)) = ?(x)/2 and ?(1/(2-x)) = (1+?(x))/2.
  - Bounded solutions are unique (the maps contract), so **?(m(t)/(1+m(t))) = t**, i.e. m(t) = ?^{-1}(t)/(1 - ?^{-1}(t)).
- **Check (mine).** In exact rational arithmetic, all 2047 dyadic points of depth <= 10 of the LPS recursion (p_1, c, p_2) = ((0,0),(1,0),(1,1)) satisfy ?(m/(1+m)) = t exactly, where m is the slope of the chord p_1 p_2 at each split point (LPS Lemma 6.1: the tangent at s is parallel to p_1 p_2). Zero mismatches. The script was not committed; it is about 30 lines and easy to redo. It recurses (p_1, c, p_2) -> (p_1, c_1, s), (s, c_2, p_2) in `Fraction`s, and computes ? of a rational from its continued fraction [0; a_1, a_2, ...] as 2 * sum_k (-1)^(k+1) 2^-(a_1+...+a_k).
- **Consequence for LPS Problem 2.** The tangent direction of an Apollonian curve has a closed form through ?, after one affine normalisation. With LPS Thm 5.5 (tangent angle alpha/2 at gamma(alpha)), this also relates LPS's circle parameter alpha to the dyadic address.
  - The position, however, has no elementary closed form. De Rham's Thm IV says x(t) and y(t) are singular functions when gamma_1 + gamma_2 != 1. Here gamma_1 + gamma_2 = 2, so position is only given as an integral against a singular measure.
- **Status (ii).** The functional equation is de Rham's. The identification with ?(x) for the trisection curve was not found in de Rham 1959, Paoletti, LPS, Vepstas's de Rham and Minkowski notes, Wikipedia (De Rham curve; Minkowski's question-mark function; and the latter's talk page), Okamura 1205.3632 / 1507.05829, or Bárány-Kiss-Kolossváry 1608.04558.
  - **Not checked:** de Rham 1957 (Rend. Sem. Mat. Torino 16, 101-113), which 1959 cites for the related singular function, and de Rham 1947 and 1956. Any of these could contain it. See "not found".
  - Confidence that it is in the literature somewhere: moderate. The identity is short and de Rham was aware of Minkowski-type functions.

**5. LPS Problem 2: has anyone worked on it? Nothing found.**
- None of the 54 arXiv-available works citing LPS mentions Apollonian curves, Bezier, de Rham, corner cutting or a closed form. The only hits for "Problem 2" are unrelated problems in Aleksanyan-Shahgholian 1607.01525, Pegden-Smart 1708.09432 ("Open Problem 2. Improve the above estimate...") and 2608.23545.
- Levine's survey (Levine-Peres, "Laplacian growth, sandpiles and scaling limits", Bull. AMS 2017, arXiv:1611.00411) has no hit either. [full text grep]
- **Status of Problem 2: (iii), no published work found.**

### What I searched and found NOTHING for (Q1), 2026-12-12
- **WebSearch:**
  - `"Apollonian curves" sandpile closed form characterization`: only LPS itself.
  - `"Apollonian curve" OR "Apollonian curves" "de Rham" OR "corner cutting" OR "Bézier" -network`: nothing linking them.
  - `"generalized quadratic Bézier" ... Paoletti appendix`: nothing beyond the thesis.
- **arXiv API:**
  - `abs:sandpile AND abs:Apollonian`: only 1309.3267 and an unrelated Apollonian-network paper.
  - `all:"trisection" AND all:"de Rham"`: 0 hits.
  - `abs:"question mark function" AND abs:curve`: 0 hits.
- **OpenAlex citer sweep:** see "How to read this".
- **Not done:**
  - MathOverflow: one web search returned no thread.
  - zbMATH: author page seen only as a search result, not queried.
  - Google Scholar: blocked.

---

## Q2. De Rham trisection curves: parametrisation and regularity

### Sources

**5. G. de Rham, "Sur les courbes limites de polygones obtenus par trisection", L'Enseignement Math. (2) 5 (1959) 29-43. DOI 10.5169/seals-35472. MR 108796. [full text, e-periodica OCR]**

This is the key source. It defines trisection with ratios beta_1 : alpha : beta_2 and the natural dyadic parametrisation t -> M(t), normalised so that M(0) = (0,0), S_1 = (1,0), M(1) = (1,1). Here m(t) is the tangent slope, m(x) the same slope as a function of the abscissa x, and x(t), y(t) the coordinates of M(t). Its theorems, for 1:1:1 (gamma_1 = gamma_2 = 1):
- **Theorem I (no corners).** m(t) is continuous at every non-dyadic t. At dyadic t it is continuous or discontinuous according as gamma < 1 or gamma > 1.
  - The OCR loses the inequality sign, so the boundary case gamma = 1 is not legible.
  - That 1:1:1 is C^1 is stated by Protasov (source 6) and Khoruzhevskii (source 9), and follows from Paoletti's c = 1/3 analysis. Confidence that 1:1:1 is C^1: high.
- **Theorem II.** "Sauf dans le cas où gamma_1 = gamma_2 = [1/2, lost in OCR], la fonction m(t) n'a pour aucune valeur de t une dérivée non nulle." So m(t) is singular.
- **Theorem III (curvature).** "Sauf dans le cas où gamma_1 = gamma_2 = [1/2] la fonction m(x) n'a pour aucune valeur de x une dérivée non nulle. La fonction m(x) est donc aussi une fonction singulière, ce qui signifie que la courbure de C est presque partout nulle."
  - So: **the curvature is zero almost everywhere, and at no point does a finite nonzero curvature exist.** Curvature equals m'(x)/(1+m^2)^{3/2}, and m'(x) is never finite and nonzero.
- **Theorem IV (position).** If gamma_1 + gamma_2 != 1, then a x(t) + b y(t) has nowhere a nonzero derivative, so x(t) and y(t) are singular. This applies to 1:1:1.
- **Theorem V.** For gamma_1 + gamma_2 = 1 there is the relation gamma_2 x(t) + gamma_1 y(t) = t. For gamma_1 = 1 - gamma_2 != 1/2 this reduces to "une fonction singulière très simple et connue" (the Salem/de Rham-Lebesgue type singular function, via eq. (13) and f(t/2) = gamma_1 f(t), f((1+t)/2) = gamma_1 + (1 - gamma_1) f(t)). This case is not the 1:1:1 case.
- **Parabola.** For gamma_1 = gamma_2 = 1/2 the curve is the parabola (x+y)^2 - 4y = 0.
- **Sec. 3, eq. (13).** Functional equations for x, y and m. These give the ?-function link of Q1, source 4.
- **Footnote.** It cites the earlier papers: "Sur une courbe plane", J. Math. Pures Appl. 35 (1956) 25-42 (the case gamma_1 = gamma_2, via functional equations); "Un peu de mathématiques à propos d'une courbe plane", Elemente der Math. 2 (1947) 73-76 and 89-97; and "Sur quelques courbes définies par des équations fonctionnelles", Rend. Sem. Mat. Torino 16 (1957) 101-113.
- Confidence: high for II, III and IV as stated for 1:1:1. Medium for the exact OCR wording of the exceptional case.

**6. V. Yu. Protasov, "On the regularity of de Rham curves", Izv. Math. 68(3) (2004) 567-606. [abstract + secondary quote]**
- Abstract (Geodesic/Math-Net.Ru): "We find explicitly the sharp exponent of regularity of such a curve for any omega. Regularity is understood in the natural parametrization using the arclength as a parameter. We also obtain a formula for the local regularity ... and describe the sets of points with given local regularity."
- Chari-Frisch-Kelleher-Rogers (arXiv:1703.03380, p. 6) quote it as "Theorem 2.5 ([10] Theorem 2). A de Rham curve is C^1 if r in (0, 1/3]. Moreover if r in (0, 1/4) the curve is not C^2 but has Hölder continuous derivative with Hölder exponent [explicit formula]."
- I did not read the paper itself. The omega = 1/3 exponent is therefore not confirmed from the source.
- Confidence: high that 1/3 is C^1; medium on the details.

**7. Paoletti thesis, App. C (above).**
- At c = 1/3, near every bisection point, the curve minus its tangent is ~ |x|/|ln|x||. Hence the tangent's modulus of continuity at those points is ~ 1/|ln delta|, and **the tangent is not Hölder for any positive exponent** (my reading of his (C.10)).
- The second derivative blows up like 1/(x ln^2 x), so the curvature is infinite at the dense set of bisection points.
- This is a heuristic derivation ("assuming self-consistently a Lipschitz regularity").
- Confidence: medium-high.

**8. Bárány, Kiss, Kolossváry, "Pointwise regularity of parameterized affine zipper fractal curves", Nonlinearity 31 (2018); arXiv:1608.04558v2. [full text]**
- Sec. 5: in the linear (dyadic) parametrisation, for omega in (0,1/4) U (1/4,1/3) U (1/3,1/2), v is differentiable a.e. with derivative zero, with a multifractal spectrum of pointwise Hölder exponents.
- "For omega = 1/3, the matrices does not satisfy the dominated splitting condition. For this case, we refer to the work of Nikitin [30]." Ref. [30] is P. Nikitin, "The Hausdorff dimension of the harmonic measure on de Rham's curve", J. Math. Sci. 121(3) (2004) 2409-2418. Not read.
- So omega = 1/3 is explicitly the exceptional, boundary case in modern multifractal work.
- Confidence: high.

**9. G. Khoruzhevskii, "Area of the limit curve for symmetric nonstationary corner-cutting schemes", arXiv:2607.16332 (2026). [full text] [unrefereed]**
- "for 0 < c < 1/3 the limit curve is differentiable, and in the modern formulation the boundary case c = 1/3 also remains C^1, although the derivative has zero Holder exponent." Attributed to de Rham 1956.
- Confidence: medium (secondary).

**10. K. Okamura, "On regularity for de Rham's functional equations", arXiv:1507.05829, and "Singularity results for functional equations driven by linear fractional transformations", arXiv:1205.3632 (J. Theoret. Probab.). [full text grep]**
- Background only: ?^{-1} as the solution of a de Rham functional equation with f_0(x) = x/(x+1); singularity theorems.
- No corner-cutting or trisection-curve statement.

**11. Other corner-cutting and subdivision background (not read in full; [snippet]).**
- Chaikin (1974) is omega = 1/4, the quadratic B-spline.
- de Boor, "Cutting corners always works", CAGD 4 (1987).
- Hormann and Mancinelli, "Curvature continuous corner cutting", CAGD (2024).
- Dyn-Levin's subdivision survey (Acta Numerica 2002) and Dubuc's de Rham transforms were not checked.
- None of these is needed for the 1:1:1 facts above.

### Status of the project's Q2-type claims
- **"No arc of an Apollonian curve is C^2 with nonzero curvature" (FINDINGS 19:47Z): (i), already known and stronger.** De Rham 1959 Thm III: curvature is zero a.e., and is nowhere finite and nonzero. Paoletti App. C adds infinite curvature at dyadic points. Cite de Rham 1959 rather than prove it.
- **"Apollonian curves are C^1 / strictly convex": (i).** LPS Thm 5.5; de Rham 1959 Thm I plus convexity; Protasov 2004.
- **Hölder exponent of the tangent: (ii).**
  - Reported as zero (Khoruzhevskii, attributing it to de Rham).
  - Logarithmic modulus at dyadic points (Paoletti).
  - Protasov 2004 has the sharp arclength exponent, not read.
- **Tangent slope in terms of ?(x): (ii).** See Q1, source 4.

### What I searched and found NOTHING for (Q2), 2026-12-12
- WebSearch:
  - `Chaikin corner cutting ratio 1/3 de Rham curve differentiable curvature zero almost everywhere`: nothing on curvature. De Rham 1959 itself was found via the e-periodica TOC.
  - `de Rham trisection curve tangent slope "question mark" ... Minkowski`: nothing.
  - `mathoverflow de Rham curve trisection curvature zero almost everywhere Minkowski question mark`: no MO thread.
  - `Nikitin "harmonic measure" "de Rham's curve" ...`: paper not located online.
- arXiv API `all:"de Rham curve"`: 4 hits (2607.16332, 2207.03425, 1703.03380, 1608.04558). None ties the trisection curve to ?.
- **Not accessed:**
  - de Rham 1947: the e-periodica OCR endpoint returned HTTP 503, then an empty body.
  - de Rham 1956 (JMPA).
  - de Rham 1957 (Torino; reprinted in G. Edgar, "Classics on Fractals", 1993, pp. 285-298).
  - Protasov 2004 full text.
  - Nikitin 2004.
  - **Next step if the ?-link matters for priority: read de Rham 1957 in Edgar's "Classics on Fractals".**

---

## Q3. Prior art for the switch ratio 2h = (tau^2+2tau-1)/(tau^2+1) = 1.3627941... and cap height h ~ 0.6814 W

### Sources checked

**12. Y. Le Borgne, D. Rossin, "On the identity of the sandpile group", Discrete Math. 256(3) (2002) 775-790. DOI 10.1016/S0012-365X(02)00347-3. HAL hal-00016377.**
- [full text of the HAL version] The HAL file is the French text "Identité du groupe du Tas de Sable sur des grilles rectangulaires", which appears to be the LaCIM 2000 version.
- Abstract: "We prove that for q >= p(2+3 sqrt2)/2, this identity is made of 3 parts."
- Théorème 5 (p. ~11): two symmetric borders of size about p(2+3 sqrt2)/4 x p (that is, ~1.56 p), and a 2-uniform central band of size q - 2 p(2+3 sqrt2)/4, edged by columns of 3s.
- The proof uses an explicit conjecture: "En conjecturant que R' >= R, on peut utiliser les encadrements trouvés dans le théorème 3 pour majorer le rayon R. ... Nous avons une preuve plus complète et rigoureuse qu'il serait trop long d'exposer ici."
- The published Discrete Math abstract reportedly says p > 2q ([snippet], per docs/literature.md). The publisher PDF was blocked (bot check), so I could not reconcile the two versions.
- The thresholds 3.12 (or 2) and the cap bound 1.56 p are sufficient conditions, far from 1.3628 and 0.6814. No sharp ratio, no cubic.
- Confidence: high.

**13. A. Dartois, C. Magnien, "Results and conjectures on the sandpile identity on a lattice", DMTCS Proc. AB (2003) 89-102. [full text]**
- Squares only (2p x 2p central square of 2s, Conjecture 4.1). No aspect-ratio statement.
- Cites [BR00] (Le Borgne-Rossin, LaCIM 2000).

**14. Caracciolo, Paoletti, Sportiello, "Explicit characterization of the identity configuration in an Abelian Sandpile Model", J. Phys. A 41 (2008) 495003; arXiv:0809.3416. [full text grep]**
- "on rectangular portions of Z^2 complex quasi-self-similar structures arise". No ratio.

**15. Paoletti thesis (2012). [full text]**
- Ch. 4 (identity) and Ch. 5 (patterns): no aspect-ratio threshold, and none of the constants.
- The rectangle passages concern the "rectangle protocol" on z_max, and Le Borgne-Rossin-style corner statements for squares.

**16. Dhar, Sadhu, Chandra, "Pattern formation in growing sandpiles", EPL 85 (2009); arXiv:0808.1732. [full text grep]** Nothing.

**17. Kalinin, Shkolnikov, arXiv:1502.06284 (Adv. Math. 2026), 1509.02303, 1711.04285. [full text grep]** Nothing on rectangle ratios.

**18. Pegden, Smart, "Stability of patterns in the Abelian sandpile", AHP 21 (2020); arXiv:1708.09432. [full text]**
- Cutoff-2 square (0,1)^2 only. Says Sportiello's ansatz would give the cutoff-3 square. No rectangles, no ratio.

**19. Melchionna, "The sandpile identity element on an ellipse", DCDS 42 (2022); arXiv:2007.05792. [full text grep]**
- The only "rectangle" is an auxiliary geometric rectangle in a proof (p. ~30). No ratio.

**20. Levine, Peres, "Laplacian growth, sandpiles and scaling limits", Bull. AMS 54 (2017); arXiv:1611.00411. [full text grep]** Nothing.

**21. Lang, Shkolnikov, "Harmonic dynamics of the abelian sandpile", PNAS 116 (2019); arXiv:1806.10823. [full text grep]**
- Under the H4a harmonic dynamics, "The central square thus becomes a rectangular of shrinking width and growing height."
- This concerns dynamics on a fixed domain, not the identity of a W x H rectangle as H/W varies. No constant.

**22. Kaiser, arXiv:2612.11003 (Dec 2026). [full text grep]**
- Squares only. "It would be interesting to determine the limit lim L_m/2m and to identify its value explicitly."
- No rectangle statement.

**23. Others swept.**
- Full-text grep (`1.36x`, `0.681`, `aspect ratio`, `1.3627`, `0.6814`), no relevant hit: Dhar-Ruelle-Sen-Verma cond-mat/9408022; Moore-Nilsson cond-mat/9808183; Holroyd et al. 0801.3306; CPS 2010 (1002.3974, whose only hit is "aspect ratio depending on momentum", about strings); all 54 arXiv citers of LPS; Bou-Rabee 1909.07849 and 2110.07556; Sierpinski-gasket identity papers 2308.12183 and 2603.12006.
- "Rectangular sandpile rings and their p-primary structure", arXiv:2612.16423 (Dec 2026): title from the arXiv listing only, abstract not fetched (API rate limit). From the title it concerns the algebraic structure of the sandpile group, not the identity's geometry. Unverified.
- "Algebraic limits of sandpiles", arXiv:2506.09912: algebraic (extended sandpile group; spanning-tree divisibility on rectangles). Not about the identity's geometry.

### Status of the project's Q3 claims
- **H_switch/W -> 2h = (tau^2+2tau-1)/(tau^2+1) = 1.3627941..., with tau the real root of 2t^3 - t^2 - 3t - 2: (iii), not found anywhere.**
  - No source states a square-to-band switch ratio below 2.
  - The only rigorous rectangle statement is Le Borgne-Rossin's sufficient condition (q >= 3.12 p in the HAL version, itself conditional on a stated conjecture; p > 2q per the DM abstract snippet).
- **Cap height ~ 0.6814 W: (iii).** Le Borgne-Rossin bound the caps by about 1.56 p, without sharpness.
- **The cubic 2t^3 - t^2 - 3t - 2, the ratio's cubic 13x^3 + 23x^2 - 21x - 47, and the numbers 1.3627941 / 0.6813970 / 1.71480591: (iii).** An exact-string web search for the three decimals found nothing relevant.
- **Kaiser's open limit lim L_m/2m (project's conditional value 1 - 1/tau = 0.41684): (iii)** in print. Kaiser lists it as open.

### What I searched and found NOTHING for (Q3), 2026-12-12
- WebSearch:
  - `"1.3627941" OR "0.6813970" OR "1.71480591"`: no relevant page.
  - `sandpile identity rectangle aspect ratio transition central square band critical ratio`: only Lang-Shkolnikov, Melchionna, a YouTube animation on a 243x81 rectangle, and unrelated physics.
- arXiv API, sorted by date:
  - `abs:sandpile AND abs:identity`: 29 hits back to 1997, none on rectangle ratios.
  - `abs:sandpile AND abs:rectangle`: 4 hits, none relevant.
  - `abs:sandpile AND abs:"scaling limit"`: 0 hits; query syntax may have failed.
- **Not accessible:**
  - Marguin's 1997 thesis.
  - Sportiello's ICERM 2015 talk (no written version found by L4 either).
  - The AIM 2013 chip-firing open-problem list (aimath.org returned HTML, not the PDF).
  - The published Discrete Math version of Le Borgne-Rossin.

---

## Q4. Formal verification in Lean 4

### Checking polynomial-inequality certificates

**24. Mathlib Bernstein material (Mathlib as indexed by Loogle, queried 2026-12-12). [Loogle declarations]**
- `Mathlib.RingTheory.Polynomial.Bernstein`: `bernsteinPolynomial`, `.sum` (partition of unity), `.linearIndependent`, `.flip`, the derivative lemmas, `.variance`.
- `Mathlib.Analysis.SpecialFunctions.Bernstein`: `bernstein`, `bernstein_nonneg`, `bernsteinApproximation_uniform` (Weierstrass), and a `positivity` extension `Mathlib.Meta.Positivity.evalBernstein`.
- **Not found by name:** degree elevation, de Casteljau subdivision, or "positive Bernstein coefficients imply positivity on [0,1]".
  - The last is a few lines from `bernsteinPolynomial.sum` plus `bernstein_nonneg`.
  - Subdivision identities are polynomial identities, provable by `ring`/`linear_combination`.
- Confidence: high for presence; medium for absence (name search only).

**25. Mathlib tactics relevant to exact Q(tau) certificates.**
- **`linear_combination`.** An identity in Q(tau) is a polynomial identity modulo 2t^3 - t^2 - 3t - 2. Supply the quotient as the coefficient of the cubic hypothesis; `ring` normalises it in the kernel. This is exactly how L8 proved `lam_mul_K` (FINDINGS 21:19Z).
- **`nlinarith` / `positivity` / `norm_num`.** Sign of a + b tau + c tau^2 from rational bounds lo < tau < hi.
  - `norm_num` produces kernel-checked rational arithmetic.
  - The Lean 4 kernel has GMP-accelerated `Nat` literal operations, so large rationals are cheap. (This is Lean 4 kernel design; confidence high, not re-checked today.)
- **`polyrith`.** Still in Mathlib (`Mathlib.Tactic.Polyrith`, per Loogle). It only searches for a `linear_combination` certificate using an external service, so it adds no trust and is not needed.
- **Recommended route without `native_decide`.** Write the certificate checker as a `Bool`-valued function over ℤ/ℚ data, prove a soundness lemma once, and discharge each instance with `decide` or `decide +kernel` (kernel reduction, no compiler trust). Cost: kernel reduction can be slow for thousands of Bernstein coefficients.

**26. LeanCert (alerad/leancert), Lean v4.36.0, Mathlib rev fc4f59e5. [README]**
- "Verified interval arithmetic for Lean 4". "LeanCert separates finding a certificate, checking it, and interpreting it."
- Trust modes:
  - `native` (default) uses `native_decide`;
  - `kernel` uses `decide +kernel`, "Lean kernel only; never falls back";
  - `auto` tries kernel first.
- Rational, dyadic and affine interval evaluation; global bound certificates.
- PR #123 adds a `bernstein_bound` tactic for rational polynomials ([snippet]; merge status not checked).
- **Gap:** coefficients in Q(tau) are not mentioned. Our coefficients would need either rational interval enclosures of tau, or an encoding as triples over ℚ.
- Confidence: medium (self-description).

**27. Other systems (for design ideas; [snippet] unless noted).**
- **PVS:** Muñoz and Narkawicz, "Formalization of Bernstein polynomials and applications to global optimization", J. Autom. Reasoning 51(2) (2013) 151-196; NASALib `Bernstein` library and strategies. Multivariate Bernstein with subdivision, proof-producing. The closest existing analogue of our certificates.
- **Coq/Rocq:**
  - Bertot, Guilhot, Mahboubi, "A formal study of Bernstein coefficients and polynomials", Math. Struct. Comp. Sci. 21 (2011): de Casteljau and Bernstein coefficients in SSReflect, used for root isolation.
  - Zumkeller's Bernstein global optimisation in Coq (thesis 2008).
  - Melquiond's CoqInterval (`interval` tactic) for real-interval bounds.
- **Isabelle:**
  - The `approximation` method (Hölzl; HOL-Decision_Procs).
  - Wenda Li's Sturm-Tarski AFP entry (2014) and certificate-based univariate decision procedures (Li-Passmore-Paulson).
  - An AFP entry named `Bernstein_Polynomials` was not found: the URL redirected and gave no abstract.
- **HOL Light / Flyspeck:** Solovyev and Hales, "Formal verification of nonlinear inequalities with Taylor interval approximations", NFM 2013, arXiv:1301.1702. Uses precomputed "solution certificates" that record the domain splitting, re-checked in HOL Light. This is the Flyspeck pattern: an untrusted search, then a cheap verified replay.

### Jordan curve theorem and theta-curve theorem in Lean 4

**28. Mathlib (Loogle, 2026-12-12).**
- No declaration with "JordanCurve" in its name.
- No "Brouwer".
- `Mathlib.Geometry.Polygon.Basic` exists (definitions: `Polygon`, `.vertices`, `.HasNondegenerateEdges`).
- Winding numbers exist only as `AddCircle.windingNumber` (fundamental group of the circle).
- So **Mathlib itself has no Jordan curve theorem, polygonal or general.** Confidence: high.

**29. rkirov/jordan_pick (Lean v4.35.0, Mathlib rev 56a00585). [README]**
- Claims sorry-free proofs with only the three standard axioms, of:
  - the **polygonal Jordan curve theorem** `Pick.compl_boundary_atMost_two` ("the complement of a simple polygon's boundary has at most two connected components", via the winding number as a signed ray-crossing count);
  - the **continuous Jordan curve theorem** `JordanCurve.jordan_curve`, the exact lean-eval `jordan_curve` statement, by Maehara's proof via a 2D Brouwer fixed point theorem `JordanCurve.Brouwer.brouwerFPT`;
  - Pick's theorem.
- Confidence: medium (README only; build not run).

**30. alok/JordanCurveTheorem (Lean v4.35.0, Mathlib v4.35.0 = 56a00585). [README]**
- Kanovei-Reeken nonstandard proof. "The full theorem is proved in Lean."
- Public declaration `Reeken.jordanCurveTheorem`: complement = two disjoint open path-connected regions, inside bounded and simply connected, common boundary.
- Claims no `sorry`, no extra axioms, no `native_decide`, plus a second-kernel check (Nanoda).
- An earlier search snippet said "not yet proved". The README now says proved.
- Confidence: medium.

**31. TuriMath/jordan-curve-theorem (Lean v4.36.0, Mathlib rev fc4f59e5). [README]**
- An AI-agent lab. "Status. verified, Tier 3"; proof via covering-space lifts of exp and winding numbers.
- Confidence: low-medium.

**32. Related (not checked):**
- Reformalization of the JCT, arXiv:2607.01734: Mizar to Lean, HOL Light to Lean, HOL Light to Agda.
- kim-em/isoperimetric, which uses jordan_pick's Jordan machinery.
- The lean-eval problem page `lean-lang.org/eval/problems/jordan_curve/` says Mathlib had no JCT when it was written.

**Theta-curve theorem: (iii), no formalisation found in any system** (search `"theta-curve theorem" OR "theta curve theorem" formalization Lean OR Isabelle OR Coq OR "HOL Light"`). For the project, the practical route is to derive the needed theta-curve statement from the polygonal JCT in jordan_pick, or to avoid it.

### What I searched and found NOTHING for (Q4), 2026-12-12
- Loogle: `"JordanCurve"` 0; `"Brouwer"` 0; `"simpleClosed"` 0; `"IntervalArith"` 0.
- WebSearch theta-curve query above: nothing.
- Isabelle AFP `entries/Bernstein_Polynomials.html`: no entry content.
- Not checked: the Lean Zulip archive, the Mathlib PR queue for JCT or Bernstein (one snippet mentions mathlib4 PR #43736, "Bernstein certificate for coherence bounds"; status unknown).

---

## Summary table of the project's claims

| Claim | Status | Reference |
|---|---|---|
| LPS Apollonian curves = Paoletti's c = 1/3 generalized quadratic Bezier curves | (i) | LPS GAFA Sec. 6, p. 17 |
| ... = de Rham 1:1:1 trisection (omega = 1/3) curves | (ii): each half known, link not stated | Paoletti App. C (C.5); de Rham 1959 Sec. 1 |
| Apollonian curves are C^1, strictly convex | (i) | LPS Thm 5.5; de Rham 1959 Thm I; Protasov 2004 Thm 2 |
| No arc is C^2 with nonzero curvature | (i), stronger: curvature 0 a.e., nowhere finite nonzero | de Rham 1959 Thm III |
| Curvature infinite at dyadic (bisection) points; tangent modulus ~ 1/log | (ii), heuristic in Paoletti | Paoletti App. C (C.10) |
| Tangent slope: ?(m/(1+m)) = t (closed form via Minkowski ?) | (ii): functional equation known, identification not found | de Rham 1959 eq. (13) + standard ? identities |
| LPS Problem 2 answered or worked on | (iii) | none found |
| Switch ratio 2h = 1.3627941..., cubic 2t^3 - t^2 - 3t - 2 | (iii) | none; best prior: Le Borgne-Rossin q >= 3.12 p (HAL) / p > 2q (DM) |
| Cap height ~ 0.6814 W | (iii) | none; Le Borgne-Rossin cap bound ~1.56 p |
| Kaiser's lim L_m/2m = 1 - 1/tau | (iii) | Kaiser 2612.11003 lists it as open |
| Mathlib JCT / theta-curve | Mathlib: none. JCT in external Lean 4 repos (README claims). Theta-curve: none in any system | items 28-31 |
