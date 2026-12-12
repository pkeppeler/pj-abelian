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

## Addendum (supersedes parts of Q1/Q2 below): de Rham 1947 already contains most of it

**Source.** G. de Rham, "Un peu de mathématiques à propos d'une courbe plane", Elemente der Mathematik 2 (1947), Nr. 4, pp. 73-76 (secs. 1-4) and Nr. 5, pp. 89-97 (secs. 5-8).
- Read in full via the Göttingen GDZ OCR of PPN378850199_0002 (scan pages 77-79 and 94-101), reached from the geodesic.mathdoc.fr records ELMA_1947__2_140463 / _140466.
- The OCR is rough; formulas are partly garbled, prose is legible.
- Lead found through Northshield (Monthly 2010) and Urbiha (Math. Commun. 2001, Remark 7).
- Confidence: high for the prose statements below; medium for formula details.

**What de Rham 1947 says.**
- **Sec. 1. The construction.** He trisects a square: "Les points qui divisent en trois parties égales les côtés d'un polygone fermé ... sont les sommets d'un nouveau polygone ... disons que P' se déduit de P par trisection." The problem came from a request for "l'équation" of the curve used in shaping hammer handles. He announces that he will prove the curve "n'a aucun arc analytique", and he names Minkowski's "point d'interrogation" and the Stern sequence as the tools.
- **Sec. 2. The centroid rule, which is LPS's 1/3 rule.**
  - "on joint le centre de gravité du triangle d'ordre n aux deux extrémités de sa base principale, ce qui fournit les bases principales des deux triangles d'ordre n+1, et l'on mène par le centre de gravité une parallèle à la base principale."
  - Also: "Les arcs de la courbe C contenus respectivement dans un triangle T d'ordre n et dans un triangle T' d'ordre n' sont affines."
- **Sec. 3.** The dyadic parametrisation t -> M(t).
- **Sec. 4. C^1 and infinite curvature.**
  - The curve "a en chaque point une tangente", and the tangent varies continuously.
  - At M_0 the radius of curvature is 0, and by affinity "le rayon de courbure de C est nul en chacun des sommets de tous les polygones Q_n", i.e. at every dyadic point.
  - Hence "Aucun arc de C ne peut donc être analytique."
- **Sec. 5. Stern-Brocot side vectors.**
  - The sides of P_n, scaled by 3^n/2, form a sequence Pi_n of integer vectors: Pi_0 = (i, j), Pi_1 = (i, i+j, j), Pi_2 = (i, 2i+j, i+j, i+2j, j). "la suite Pi_n se déduit de Pi_{n-1} en intercalant, dans chaque intervalle compris entre deux vecteurs consécutifs ..., la somme de ces deux vecteurs."
  - Consecutive vectors span unit area.
  - (d) A side of P_n with slope b/a (in lowest terms) has projections 2a/3^n and 2b/3^n.
  - The slopes form the "suites de Brocot" (Stern-Brocot).
  - (l) The angle between consecutive sides of P_n is at most arctan(1/n).
- **Sec. 6, Théorème. Explicit formulas.**
  - Write t in binary as k_1 ones, then k_2 zeros, then k_3 ones, and so on.
  - The tangent slope is the continued fraction m = k_1 + 1/(k_2 + 1/(k_3 + ...)).
  - The coordinates x(t), y(t) are given by explicit alternating series, formulas (3) and (4). Their terms are built from the convergents A_n/B_n and powers 3^-(k_1+...+k_n).
- **Sec. 7. Minkowski's ?.** "La fonction t de m, définie par les formules (1) et (2), a été introduite par Minkowski, qui l'a désignée par le symbole ? (point d'interrogation)." He adds that by Denjoy it has zero derivative a.e., and "Il est probable que la fonction m de x jouit de propriétés analogues". That conjecture is the one proved in 1959 (Thm III).
- **Sec. 8. Stern's sequence.**
  - The projections on Oy of the vectors of Pi_n are the first 2^n + 1 terms of u_0 = 0, u_1 = 1, u_{2h} = u_h, u_{2h+1} = u_h + u_{h+1}, which is Stern's diatomic sequence ("0112132314352534154738572 ...").
  - "le terme de rang h de la suite de Brocot B_n est égal à u_h / u_{2^n - h}. C'est aussi la valeur de m(h/2^n)."
  - Closing remark: m(t) satisfies the functional equations m((1+t)/2) = 1 + m(t) and m(t/2) = m/(1+m), and is the unique continuous solution.

**Consequences for the project's claims.**
- **LPS Apollonian curve = de Rham trisection curve: (i).** De Rham 1947 sec. 2 states LPS's centroid/parallel rule verbatim, 65 years before LPS, and sec. 1 identifies it with 1:1:1 corner cutting. LPS cite only Paoletti, and Paoletti does not cite de Rham.
- **LPS Problem 2 ("closed-form characterization"): essentially answered in 1947.**
  - De Rham gives the tangent slope as a continued fraction of the binary run lengths of t, equivalently Minkowski's ?.
  - He gives the coordinates as explicit series, and the side vectors through Stern's sequence.
  - Nobody seems to have pointed out that this answers Problem 2 (see Q1 item 5: no follow-up found).

### Per-item answers to the orchestrator's follow-up (items from lines/L12/NOTES.md secs. 1-3)

| Item | Status | Reference |
|---|---|---|
| (1) LPS curves = de Rham trisection corner cutting of the tangent polygon (2p1 - c, c, 2p2 - c), at every level | **(i)** | de Rham 1947 secs. 1-2 (centroid rule, affinity of all sub-arcs). LPS's own Lemma 6.1 / Sec. 6 is the same rule. |
| (2) gamma(k/2^n) = e1 + 3^-n sum_{j<k}(v_j + v_{j+1}), v_j = (-s(2^n - j), s(j)); y(t) = lim 3^-n sum_{j < t 2^n} s(2j+1), x(t) = y(1-t) | **(i) in substance, (ii) as written** | De Rham 1947 sec. 5 gives side vectors = (2/3^n) x (Stern-Brocot vectors) and sec. 8 says their components are Stern's u_h. Curve points are the side midpoints (sec. 2), so consecutive dyadic points differ by 3^-n(v_j + v_{j+1}). That is the project's formula, up to frame (de Rham's frame is the square, i.e. c at the corner). The Stern partial-sum form of y(t) is not written out. His explicit x, y in sec. 6 are continued-fraction series instead. Northshield (Monthly 2010) and Urbiha (2001) do not name the normalised partial sums as a function either. |
| (3) tangent at gamma(t) = (-(1-u), u), u = ?^{-1}(t) | **(i)** | De Rham 1947 sec. 7 (t as a function of m is Minkowski's ?) and sec. 8 (m(h/2^n) = u_h/u_{2^n-h}). Also Northshield 2010 Thm 6.1-6.2: s(k)/s(2^n+k) = ?^{-1}(k/2^n), the discrete form, since s(2^n+k) = s(k) + s(2^n-k). Our L12-lit check, ?(m/(1+m)) = t on 2047 points, agrees. |
| (4) the depth-n arc over Farey interval [p/q, p'/q'] has l1-length (q + q') 3^-n | **(ii)**: immediate, not stated | De Rham 1947 sec. 5(d) gives a side of slope b/a projections 2a/3^n and 2b/3^n. Each depth-n arc is convex and monotone in both coordinates, so its l1-length is the l1-norm of its chord, 3^-n(v_j + v_{j+1}), which gives the stated sum. Not stated as such anywhere I found. |
| (5a) tangent modulus ~ 1/log(1/delta), not Hölder | **(ii)** | Upper bound: de Rham 1947 sec. 5(l) (angle between consecutive sides of P_n <= arctan(1/n), with sides of length ~3^-n). Sharpness at dyadic points: Paoletti App. C (C.10), heuristic. "Zero Hölder exponent": Khoruzhevskii 2026, attributing it to de Rham. Sharp arclength exponent: Protasov 2004 (not read). |
| (5b) curvature +inf at dyadic points | **(i)** | de Rham 1947 sec. 4 (radius of curvature 0 at every vertex of every Q_n) |
| (5c) curvature 0 at arclength-a.e. point; finite and nonzero nowhere | **(i)** | De Rham 1959 Thm III: m(x) is singular and nowhere has a nonzero derivative. Lebesgue-a.e. x equals arclength-a.e. on arcs of bounded slope. Conjectured in 1947 sec. 7. |
| (5d) curvature +inf at a.e. tangent direction | **(ii)**: one-line corollary | The inverse of a singular homeomorphism is singular, so dx/dm = 0 for a.e. m. Follows from 1959 Thm III; not stated there. |
| (5e) arclength singular w.r.t. the Minkowski measure (d t = d?) | **(i)**, modulo restatement | De Rham 1959 Thm IV: x(t) and y(t) are singular functions of t when gamma_1 + gamma_2 != 1 (here 2), so ds/dt = 0 for a.e. t. Since t = ?(...) of the tangent slope, this is the stated singularity. Not phrased with "Minkowski measure". |

**Other leads checked.**
- **Northshield, "Stern's diatomic sequence 0,1,1,2,1,3,2,3,1,4,...", Amer. Math. Monthly 117 (2010) 581-598. [full text]**
  - Row sums of the diatomic array are 3^(n-1) + 1.
  - Sec. 6 is the Conway box function / ?^{-1} via s(k)/s(2^n+k). He writes: "The results of this section are surely known; I have seen hints ... but am unable to give a specific reference". He does not cite de Rham 1947 for it, though de Rham has it.
  - No normalised-partial-sum singular function and no curve.
- **Northshield, "Three analogues of Stern's diatomic sequence", Fibonacci Q. 52(5) (2014); arXiv:1503.03433. [full text grep]** Singular functions for analogues (Fig. 3, "Singular function associated with {b_n}"). No trisection curve.
- **Urbiha, "Some properties of a function studied by de Rham, Carlitz and Dijkstra and its relation to the (Eisenstein-)Stern's diatomic sequence", Math. Commun. 6 (2001) 181-198. [full text]** Remark 7: "In the reference [R] De Rham starts with two linearly independent vectors i, j ... thus generating the Stern's diatomic sequence." Here [R] is de Rham 1947.
- **Bacher, arXiv:1703.07268; Yamada, arXiv:2004.00278; Bettin-Drappeau-Spiegelhofer, arXiv:1704.05253.** Stern/? background. No trisection curve.
- **Dubuc and Dyn-Levin:** not checked (low expected value now).
- **De Rham 1957 (Torino): still unread.** 1947 sec. 8 and 1959 both point to it for the functional-equation viewpoint.

---

## Q1. Apollonian curves: identification, closed form, LPS Problem 2

*(Written before the 1947 paper was read. Where it says "(ii)" or "not found" for the de Rham identification or the ?-link, the Addendum above supersedes it.)*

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
  - ~~de Rham 1947~~: e-periodica failed, but GDZ had it. It was read later; see the Addendum.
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
| ... = de Rham 1:1:1 trisection (omega = 1/3) curves | (i) | de Rham 1947 secs. 1-2 (the centroid/parallel rule verbatim) |
| Apollonian curves are C^1, strictly convex | (i) | de Rham 1947 sec. 4; LPS Thm 5.5; Protasov 2004 Thm 2 |
| No arc is C^2 with nonzero curvature / no analytic arc | (i), stronger: curvature 0 a.e., nowhere finite nonzero | de Rham 1947 sec. 4 (no analytic arc); de Rham 1959 Thm III |
| Curvature infinite at dyadic points | (i) | de Rham 1947 sec. 4 |
| Tangent modulus ~ 1/log, not Hölder | (ii) | de Rham 1947 sec. 5(l) (upper bound); Paoletti App. C; Khoruzhevskii 2026 |
| Tangent slope via Minkowski ? (and Stern: m(h/2^n) = s(h)/s(2^n - h)) | (i) | de Rham 1947 secs. 6-8; Northshield 2010 Thm 6.2 (discrete form) |
| Side vectors = (2/3^n) x Stern-Brocot vectors; explicit coordinates | (i) | de Rham 1947 secs. 5, 6, 8 |
| l1-length (q + q') 3^-n of Farey arcs | (ii), immediate from de Rham 1947 sec. 5(d) | (see Addendum) |
| LPS Problem 2 answered or worked on | No follow-up to LPS found. The question is essentially answered by de Rham 1947, which no citer of LPS notes. | de Rham 1947 sec. 6 |
| Switch ratio 2h = 1.3627941..., cubic 2t^3 - t^2 - 3t - 2 | (iii) | none; best prior: Le Borgne-Rossin q >= 3.12 p (HAL) / p > 2q (DM) |
| Cap height ~ 0.6814 W | (iii) | none; Le Borgne-Rossin cap bound ~1.56 p |
| Kaiser's lim L_m/2m = 1 - 1/tau | (iii) | Kaiser 2612.11003 lists it as open |
| Mathlib JCT / theta-curve | Mathlib: none. JCT in external Lean 4 repos (README claims). Theta-curve: none in any system | items 28-31 |

---

## Follow-up (orchestrator round 2, items a-e), 2026-12-12

### (a) Position through Stern's sequence: y(t) = lim 3^-n sum_{j < t 2^n} s(2j+1), x(t) = y(1-t). **(i), known, in two separate literatures that do not cite each other.**

- **Baake, Coons, "A natural probability measure derived from Stern's diatomic sequence", Acta Arith. 183 (2018); arXiv:1706.00187. [full text]**
  - They define mu_n := 3^-n sum_{m < 2^n} s(2^n + m) delta_{m/2^n}, show the weak limit mu is "purely singular continuous, with a strictly increasing, Hölder continuous distribution function" F, and prove "F is Hölder continuous with exponent log2(3/tau)", where tau is the golden ratio (Cor. 3.3).
  - Prop. 3.1, via P. Dumas, "Joint spectral radius, dilation equations, and asymptotic behavior of radix-rational sequences", Lin. Alg. Appl. 438 (2013) 2107-2126: the Stern summatory function is sum_{n <= x} s(n) = 3^(floor(log2 x)+1) f_0(2^<log2 x> - 1) + O(x^(log2 tau + eps)).
  - Here (f_0, f_1) is the unique solution of the dilation equation f(t) = (1/3)[S_0 f(2t) + S_1 f(2t-1)], with S_0 = [[1,0],[1,1]] = U^T and S_1 = [[1,1],[0,1]] = U, f = 0 for t <= 0 and f = (1/2, 1/2) for t >= 1.
  - Cor. 3.4: F = f_0 + f_1.
  - They do not mention de Rham, curves or corner cutting.
- **My check (exact rationals, Python).** At t = 1/2, 1/4, 3/4, 3/8, 5/16, with n = 14 for the sum, the project's y(t) equals 2 f_0(t) exactly, and 1 - y(1-t) equals 2 f_1(t), with f computed from Baake-Coons' dilation equation at dyadics. So the project's coordinates are Baake-Coons' (f_0, f_1), up to the reflection and scale of the frame. Their F (distribution function of the Stern measure) is the normalised l1-arclength of the trisection curve.
- **De Rham 1947 sec. 5 and sec. 8** (see Addendum) give the same object as a curve: side vectors (2/3^n) x (Stern-Brocot vectors) with Stern components. Sec. 6 gives the coordinates as continued-fraction series, not as Stern partial sums.
- **Reznick, "Regularity properties of the Stern enumeration of the rationals", J. Integer Seq. 11 (2008) 08.4.1; arXiv:math/0610601. [full text]**
  - "Apparently, de Rham [5] was the first to consider the sequence (s(n)) per se". Here [5] is de Rham 1947.
  - (2.18): ?(s(l)/s(2^(r+1) - l)) = l/2^r.
  - No coordinate function.
- **Northshield, Monthly 2010 [full text]:** row sums 3^(n-1) + 1, and the box function / ?. No partial-sum function. **Urbiha 2001 [full text]:** no partial-sum function.
- **Not checked:** Dilcher-Stolarsky (Stern polynomials, which are polynomial analogues, so a low chance of a hit); Allouche-Shallit, "The ring of k-regular sequences" (general theory: Stern is 2-regular, and Dumas's theorem is the summatory-function result for such sequences); Coons, arXiv:1511.07535.
- **Status:** the formula is (i). It is Baake-Coons / Dumas's f_0, and its link to the trisection curve is in de Rham 1947. The explicit statement "the Baake-Coons distribution function is the l1-arclength of de Rham's trisection curve" was not found. That link is (ii) at best, and probably unpublished.

### (b) The arc over a depth-n Farey interval [p/q, p'/q'] has l1-length exactly (q + q') 3^-n. **(ii): immediate from known facts, not found stated.**

- **My check (exact):** for all 254 dyadic intervals [m/2^n, (m+1)/2^n] with 1 <= n <= 7, 2(F((m+1)/2^n) - F(m/2^n)) equals (s(2^n+m) + s(2^n+m+1)) 3^-n. Here F = f_0 + f_1 is Baake-Coons' function, in the project's normalisation of total l1-length 2. The tangent at m/2^n is s(m)/s(2^n+m) in lowest terms (Northshield Thm 6.1; de Rham 1947 sec. 8), so the denominators are q = s(2^n+m) and q' = s(2^n+m+1).
- **Ingredients:** de Rham 1947 sec. 5(d) (a side of slope b/a has projections 2a/3^n and 2b/3^n) plus convexity and monotonicity of each arc. Baake-Coons compute mu on dyadic intervals only asymptotically (their proof of Thm 3.2), not in this closed form.

### (c) Protasov 2004: the arclength regularity exponent at omega = 1/3. **(i) for the global exponent; partly for the typical one.**

**Source.** V. Yu. Protasov, "О гладкости кривых де Рама" (Izv. RAN Ser. Mat. 68(3) (2004) 139-180; English: Izv. Math. 68 (2004) 567-606). [full text, Russian, Math-Net.Ru PDF; formulas partly garbled in text extraction]
- **Global exponent.** Intro, translated: "for the boundary value omega = 1/3 the derivative of the curve is continuous, i.e. Gamma in C^1, although the Hölder exponent of this derivative is zero."
  - In his convention alpha_f = k + (Hölder exponent of f^(k)), so at omega = 1/3, alpha_f = 1 and alpha_f' = 0.
  - Prop. 3: for 1/4 <= omega <= 1/3, the joint spectral radius is rho^ = 1 - 2 omega (= 1/3 at omega = 1/3), and the lower spectral radius is rho_v = sqrt(rho(T_1 T_0)) = (omega + sqrt(4 omega - 7 omega^2))/2 (= (1 + sqrt5)/6 = 0.5393 at omega = 1/3).
  - The local exponent of f' lies between log(omega(1-2omega))/log rho - 2 at rho = rho^ and at rho = rho_v (Cor. 4; formula (31)).
  - At omega = 1/3 this gives alpha_min = log(1/9)/log(1/3) - 2 = **0**, attained at dyadic t (Prop. 4), and alpha_max = log(1/9)/log((1+sqrt5)/6) - 2 = **1.558...** (my evaluation of his formula).
  - Cor. 6: every value in [alpha_min, alpha_max] is attained on a dense set.
- **Typical exponent.**
  - Thm 4 / Cor. 7: for omega != 1/4 the exponent at Lebesgue-a.e. t, alpha_av = log(omega(1-2omega))/log rho_bar - 2 with rho_bar a Lyapunov exponent, satisfies alpha_av > 1. Hence f'' = 0 a.e.
  - Note that t is the dyadic corner-cutting parameter; at omega = 1/3, Lebesgue in t is the Minkowski measure on tangent directions.
  - "Автору неизвестно точное значение rho ни для какого omega, кроме, разумеется, omega = 1/4", i.e. the exact Lyapunov exponent is unknown for every omega except 1/4. Formula (38) gives an integral representation, log rho = int_0^1 g(v(t)) dt, with g as in (37).
- **Arclength-typical points.** Prop. 7: for a.e. x (abscissa, equivalently arclength), alpha_f'(x) >= -log2(4 omega(1 - 2omega)). At omega = 1/3 this is **log2(9/4) = 1.1699**.
- **Comparison with the project:**
  - The project's numerical local exponent of about **1.21 at arclength-typical points** is consistent with Protasov's lower bound of 1.17 (Prop. 7), and lies inside [0, 1.558]. Protasov gives no exact value to compare with.
  - The project's Lyapunov exponent of about **0.3964**: I cannot map it onto Protasov's rho_bar without the project's definition. Protasov's rho_bar is the t-typical (Minkowski-measure) Lyapunov exponent of T_0, T_1. If the project's value is an arclength-typical exponent, it is a different quantity (cf. his Prop. 7 vs Thm 4).
  - For the record, alpha_av = 1.21 would correspond under his formula to -ln rho_bar = ln 9/3.21 = 0.684.
  - **Status:** the exact typical exponent at omega = 1/3 is (iii), not in the literature. Protasov explicitly says it is unknown.

### (d) The family f_0 = aU, f_1 = bU^T + (translation), a + b + sqrt(ab) = 1. **(iii) for the constraint; the family is not de Rham's two-ratio trisection.**

- **Not de Rham's two-ratio trisection.**
  - De Rham 1959 sec. 3, eq. (13) (OCR) gives the maps of the general trisection (beta_1 : alpha : beta_2) with linear parts [[alpha, beta_1],[0, beta_1]] and [[beta_2, 0],[beta_2, alpha]].
  - Their eigenvalue pairs {alpha, beta_1} and {alpha, beta_2} are double (Jordan-type, as aU and bU^T require) only if alpha = beta_1 = beta_2, i.e. the symmetric 1:1:1 case a = b = 1/3. That case satisfies a + b + sqrt(ab) = 1.
  - The conditions alpha = beta_1 and alpha = beta_2 separately are exactly de Rham's C^1 boundary lines 2beta_1 + beta_2 = 1 and beta_1 + 2beta_2 = 1 (as summarised by Hormann-Mancinelli, CAGD 2024). So the asymmetric trisection curves have at most one Jordan map.
  - Hence the project's family is not de Rham's asymmetric trisection family (eigenvalue argument, mine; confidence medium-high).
- **Within de Rham 1957.** Any two affine contractions with f_0(P_1) = f_1(P_0) define a de Rham curve, so the family lies trivially inside de Rham's 1957 general class (Rend. Sem. Mat. Torino 16, 101-113; not read).
- **Not found:**
  - WebSearch `"a+b+\sqrt{ab}=1" OR "a + b + √(ab) = 1" de Rham curve Jordan block ...` and `de Rham curves asymmetric corner cutting two parameters ...` returned nothing.
  - The nearest hits are unrelated: Hare-Sidorov arXiv:1502.07330 (Jordan-block self-affine sets with interior) and Tetenov-Kutlimuratov (self-affine Jordan arcs, Demonstr. Math. 2022).
  - Protasov 2004 treats only the symmetric one-parameter omega family. Dubuc was not checked.
- **Status:** the constraint a + b + sqrt(ab) = 1, and the reading of the seam as the l1-arclength of the member (tau^2/K, 1/K) at ?(c): **(iii)**.

### (e) Mutual singularity of the coordinate / arclength measures of such curves (slope +-1 a.e. of a difference of arclengths). **(ii): standard ergodic-theory mechanism; no statement for these curves found.**

- **Mechanism (mine, standard).**
  - Pull back to {0,1}^N via the dyadic parameter. The l1-arclength measure of such a curve is mu(w) = 1^T A_w v / (normalisation), with A_w a product of the two linear parts and v a positive vector.
  - When 1^T is a left eigenvector of A_0 + A_1, as for (1/3)(U + U^T), whose column sums are 1, this is a shift-invariant matrix-product measure.
  - For positive (or eventually positive) matrices such measures are ergodic (quasi-Bernoulli / Gibbs). Two distinct ergodic shift-invariant measures are mutually singular (e.g. Walters, An Introduction to Ergodic Theory, Thm 6.10(iv)).
  - Mutual singularity of the two arclength measures gives slope +-1 a.e. for the difference of the two arclength functions in a common parameter.
  - Caveats: the project's maps are not literally positive; it needs to check the eventual-positivity / cone condition, and which measure is invariant for an asymmetric member.
- **Classical special case:** de Rham-Salem singular functions with different parameters are distribution functions of distinct Bernoulli measures, hence mutually singular (Kakutani dichotomy).
- **Related but not this:** Baake-Coons prove mu (the symmetric member) is singular w.r.t. Lebesgue. De Rham 1959 Thm IV proves singularity w.r.t. the t-parameter. Okamura (arXiv:1205.3632, 1507.05829) and "Dyadic potential theory and de Rham functions" (arXiv:2607.07344) prove singularity w.r.t. Lebesgue. None of them treats two members against each other.
- **Not found:**
  - arXiv API `all:"de Rham" AND all:"mutually singular"`: 0 hits.
  - `all:"matrix product measure" AND all:ergodic`: 0 hits (query probably too narrow).
  - WebSearch on asymmetric de Rham families and mutually singular arclength: nothing.
- **Status:** (ii). A citable general theorem exists (distinct ergodic measures are mutually singular), but ergodicity of these specific arclength measures needs its own check or a reference. Feng's work on matrix-product (quasi-Bernoulli) measures is the place to look; not read today.

### Summary of round 2

| Item | Status | Key reference |
|---|---|---|
| (a) y(t) via Stern partial sums | (i) | Baake-Coons 2018 Prop. 3.1 + Dumas 2013 (y = 2 f_0, checked exactly); de Rham 1947 secs. 5, 8 (curve side) |
| (a') "Baake-Coons F = l1-arclength of de Rham's curve" | (iii) as an explicit statement | none found |
| (b) l1-length (q + q') 3^-n | (ii) | de Rham 1947 sec. 5(d); checked exactly on 254 intervals |
| (c) global exponent of the tangent at omega = 1/3 | (i): 0 | Protasov 2004, intro and Prop. 3; local range [0, 1.558] |
| (c') typical exponent / Lyapunov at omega = 1/3 | (iii): unknown; lower bound 1.17 a.e. x | Protasov 2004 Thm 4, Prop. 7, and his remark that rho is unknown |
| (d) family aU, bU^T with a + b + sqrt(ab) = 1 | (iii) | not de Rham's asymmetric trisection (eigenvalues) |
| (e) mutual singularity | (ii) | standard ergodic dichotomy; specific ergodicity not referenced |

### Round 3 note: de Rham 1957 (Torino) is not reachable online (checked 2026-12-12)
- Citation: G. de Rham, "Sur quelques courbes définies par des équations fonctionnelles", Rend. Sem. Mat. Univ. Politec. Torino 16 (1956-57) 101-113.
- Reprinted in G. de Rham, Oeuvres mathématiques (Enseign. Math., Genève 1981), and in G. A. Edgar (ed.), Classics on Fractals (Addison-Wesley 1993) pp. 285-298, as "On some curves defined by functional equations".
- The journal's archive page for Vol. 16 (seminariomatematico.polito.it/rendiconti/cartaceo/16.html) says "Soon available. You can also mail your request to us." No PDF is linked.
- The zbMATH query by author and year returned no review text. WebSearch (extended) found no full-text copy.
- **So item (d) ("is this the de Rham 1957 family?") stays open as far as the 1957 paper goes.**
  - What is known about it: Vepstas's summary (chap-takagi.pdf) describes it as the general two-affine-map construction with the continuity condition d_0(p_1) = d_1(p_0), with examples (Cesàro-Faber/Lévy, Koch-type, and Minkowski ?).
  - So the project's family lies inside it trivially.
  - Whether de Rham singles out the Jordan-block subfamily or the constraint a + b + sqrt(ab) = 1 needs the paper. The Edgar reprint (a library copy) is the practical route.
- (c) and (e) were answered in round 2 above (commit 9e58055), which crossed with the orchestrator's round-3 message.
