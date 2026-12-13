# Library: batch for the new lines (identity constructions, exact patch data, error bounds, SL(2,Z) sums, sequence classes)

Request: orchestrator, 2026-12-13. Librarian.
- Every arXiv id was checked against the arXiv API.
- [read] means I read the relevant passage in the full text. [abstract] means abstract only. [memory] means a bibliographic item I did not fetch, so verify before citing.
- Quotes are short and verbatim.

## 1. Caracciolo-Paoletti-Sportiello: the identity characterisation

**The id was wrong.** arXiv:0710.4473 is "Geothermal Casimir Phenomena" (Klingmüller-Gies). The correct paper is **S. Caracciolo, G. Paoletti, A. Sportiello, "Explicit characterization of the identity configuration in an Abelian Sandpile Model", J. Phys. A 41 (2008) 495003; arXiv:0809.3416. [read]**

- **What is characterised:** NOT the BTW (Z^2) identity on rectangles.
  - (a) **Cylinders:** "Cylinders, through their extra symmetry, allow an easy determination of the identity, which is a homogeneous function" (abstract). These are periodic in one direction, open/closed on the other two sides.
  - (b) **The directed "pseudo-Manhattan" lattice (= the F-lattice) on SQUARES of side 2L and 2L+1:**
    - Theorem 1: "Say L = 3l + s, with s = 1, 2, 3. Then, Id(L) is determined from Id(l) and a closed formula, and thus, recursively, by a deterministic telescopic procedure in at most floor(log_3 L) steps."
    - Explicit inequalities (11a)-(11e) give the zero set outside the corner copy.
    - Theorem 2 relates side 2L+1 to 2L.
    - The filling number is k_L = L(L+1)/2.
    - The limit has "exact triangles, all of the same shape (namely, shaped as half-squares) ... sides ... a fraction (1/2) 3^-k of the side", and "each quadrant of the configuration is self-similar under scaling of a factor 1/3".
- **Coverage:** 100% of the square, for the F-lattice only.
- **For Z^2 (BTW):** only observations. "In the BTW model, the exact configuration seems to be unpredictable"; "in the BTW the floor(L/2) size is partially contained in the corner of the L size, in an empirical way which strongly fluctuates with L, but is in most cases more than 50%".
- **No rectangle construction and no Z^2 construction.** This is the paper the LPS Annals bibliography calls "[4]".

## 2. Sadhu-Dhar: exact integer data of patches

**Ids correct.**
- **T. Sadhu, D. Dhar, "Pattern formation in fast-growing sandpiles", Phys. Rev. E 85 (2012) 021107; arXiv:1109.2908. [read Sec. III-V]**
- **D. Dhar, T. Sadhu, "A sandpile model for proportionate growth", J. Stat. Mech. (2013) P11006; arXiv:1310.1359. [read Secs. 5-6]**
- Related, not read: "Pattern formation in growing sandpiles with multiple sources or sinks", arXiv:0909.3192 (J. Stat. Phys. 2010); "Modelling proportionate growth", arXiv:1207.3076; Dhar-Sadhu-Chandra, EPL 2009, arXiv:0808.1732.

**Method** (single-source growth on periodic backgrounds, mostly the F-lattice; not the identity):
- **Linearity argument** (1109.2908 Sec. IV; 1310.1359 Sec. 5). The rescaled toppling function phi = lim T_N(R)/N^a is a polynomial of degree a in each periodic patch, with a in {1, 2}.
  - The reason is integrality: a higher Taylor term would force defect lines at an intermediate spacing.
  - Their status is heuristic: "The argument finally relies on the two observed (not rigorously established) features of the patterns".
  - At finite N: "the integer toppling function is exactly linear inside a patch even for any finite N, except for an additional periodic term of periodicity equal to that of the heights inside the patch."
- **Integer data (eq. (5)-(8)).** T_N(R) = A_P + K_P . R + T_periodic(R). Since T_N is integer-valued, K_P . e_i is in Z for the basis vectors e_i of the pattern's period lattice. Hence **K_P = n_1 g_1 + n_2 g_2 with n_i integers, and g_i the reciprocal basis** (the dual lattice of the period lattice).
  - So the linear parts are exactly quantised.
  - The constants A_P are not fixed by this argument.
- **Constants (1310.1359 Sec. 6).** "phi_P(x, y) = a_P x + b_P y + c_P". The (a_P, b_P) form a hexagonal lattice whose nearest neighbours are adjacent patches. "The condition that three patches P, P', P'' meet at a point implies a condition on the coefficients c_P ... this condition implies that c_P satisfies a Laplace equation on the hexagonal lattice in the adjacency graph". "By solving the Laplace's equation on the infinite hexagonal lattice, we determine all the c_P's."
  - This applies to the continuum (rescaled) constants, not to the finite-N integer constants A_P.
  - For a = 2 (quadratic patches) the adjacency graph is "a square grid on a two-sheeted Riemann surface", and the quadratic coefficients are fixed by the integer patch label (l, m).
- **Discrete analytic functions** (1109.2908 Sec. VI). A discrete analogue F_p(z) of z^p for rational p on the F-lattice, used for the 1/2 < alpha <= 1 patterns. Not read in detail.
- **Bottom line:** gradients are exactly quantised by the dual lattice (rigorous given periodicity). Continuum constants come from a discrete Laplace equation on the adjacency graph. **Finite-N integer constants and phases are not determined.**

## 3. Aleksanyan-Shahgholian, "Discrete balayage and boundary sandpile"

**Id correct.** J. Anal. Math. 138 (2019) 361-403; arXiv:1607.01525v3. [read structure and theorems]
- Contents:
  - Theorem 4.2, the minimality principle (smallest supersolution);
  - Thm 4.5 / 4.6, directional monotonicity (for boundary sandpile / ASM point masses);
  - a uniform Lipschitz bound for the scaled odometer;
  - Thm 5.3, subsequence convergence and Lipschitz free boundary;
  - Thm 4.7, the ASM scaling-limit boundary is a locally Lipschitz graph.
- **No boundary-rounding or finite-size error bounds, and no rates.** Convergence is only along subsequences, by compactness. Not useful for quantitative discrete-obstacle errors.

## 4. Kalinin-Shkolnikov, "Tropical formulae for summation over a part of SL(2,Z)"

**Id correct.** Eur. J. Math. 5 (2019) 909-928; arXiv:1711.02089v4 (2024; differs from the published version, see its abstract). [read Secs. 1.1-1.3]
- **Theorem 2 (Sec. 1.2), the main tool.**
  - Setting: a concave f on [x_0, x_1], with tangent lines P_i x + Q_i y + c_{P_i,Q_i} = 0 at the endpoints, P_1 Q_2 - P_2 Q_1 = D > 0.
  - Sum over the pairs ((p_1,q_1),(p_2,q_2)) in SL^+(2,Z) . [[P_1,P_2],[Q_1,Q_2]], where SL^+(2,Z) is the monoid generated by [[1,1],[0,1]] and [[1,0],[1,1]] (the Stern-Brocot tree):
    - (1/2D) sum (c_{p1,q1} + c_{p2,q2} - c_{p1+p2,q1+q2})^2 = S, the area between the two end tangents and the graph;
    - (1/D) sum (c_{p1,q1} + c_{p2,q2} - c_{p1+p2,q1+q2}) = L, the lattice length of the two tangent segments minus the lattice length of the curve.
  - Here c_{p,q} is the support-function value (the tangent line with normal (p,q)).
- **Examples:**
  - the circle gives F(2) = 2(1 - pi/2) and F(1) = 2;
  - sum 1/((a+c)^2 (b+d)^2 (a+b+c+d)^2) = 1/3 over ad - bc = 1.
- **Relevance to the seam with a ?-like profile:**
  - This is a Stern-Brocot / Farey decomposition of a convex curve by its support function, exactly the structure of de Rham's trisection curve (tangent slopes along Stern-Brocot, `literature_apollonian.md` Addendum).
  - It gives closed forms for area and lattice length as sums over Farey pairs of "tangent defects".
  - The authors do not mention de Rham or Minkowski ?.
- Also: Kalinin-Shkolnikov, "Tropical curves in sandpiles", C. R. Math. 2016 (arXiv:1509.02303); "Introduction to tropical series and wave dynamic on them", arXiv:1706.03062 (not read).

## 5. Quantitative convergence / finite-size corrections after 2017

**Nothing for Z^2 sandpile identities or Apollonian limits beyond Pegden-Smart Thm 22** (see `PS_THM22.md`). Searched:
- arXiv `abs:sandpile AND abs:rate AND abs:convergence`;
- `abs:"Abelian sandpile" AND abs:"quantitative"`;
- `abs:sandpile AND abs:"finite-size" AND abs:identity` (0 hits);
- the citer sweep of LPS.

Closest items:
- **R. Kaiser, E. Sava-Huss, (Überbacher), "On the structure of the sandpile identity element on Sierpinski gasket graphs", arXiv:2603.12006 (Comp. Appl. Math. 2026). [abstract + intro]**
  - "the second-order term in the scaling limit converges"; the identity decomposes as "the sum of a constant function and the Laplacian of the graph distance".
  - A genuine finite-size (second-order) result, but on the gasket, not Z^2.
  - Companion: Kaiser, Sava-Huss, arXiv:2308.12183 (first-order limit).
- **Kaiser, arXiv:2612.11003:** a positive-fraction central square on even squares. Not a rate.
- **A. Bou-Rabee, "Convergence of the random Abelian sandpile", Ann. Probab. 49 (2021); arXiv:1909.07849:** "a new quantitative proof of known results on stabilizability", via Armstrong-Smart quantitative homogenization. Random initial data, not a rate for deterministic patterns.
- **Jarai-Redig-Saada?, arXiv:1101.1437** ("Rate of convergence estimates for the zero dissipation limit in Abelian sandpiles"; authors not checked): about stationary measures, irrelevant.
- **Chen, Kudler-Flam, arXiv:1807.08748:** exact solutions on the gasket. Irrelevant to Z^2 rates.

## 6. Sequence-class background (for certificates)

- **Sturmian = aperiodic and balanced. [memory]**
  - M. Morse, G. A. Hedlund, "Symbolic dynamics II. Sturmian trajectories", Amer. J. Math. 62 (1940) 1-42.
  - Modern treatment: J. Berstel, P. Séébold, Ch. 2 "Sturmian words" in M. Lothaire, *Algebraic Combinatorics on Words*, CUP 2002. Theorem 2.1.13 there (numbering from memory): a one-sided infinite word is Sturmian iff it is balanced and aperiodic; mechanical words of irrational slope.
- **k-regular sequences. [memory]**
  - J.-P. Allouche, J. Shallit, "The ring of k-regular sequences", Theoret. Comput. Sci. 98 (1992) 163-197; part II, TCS 307 (2003) 3-29.
  - Book: *Automatic Sequences*, CUP 2003, Ch. 16.
  - Stern's sequence is the standard 2-regular example. Its summatory function is analysed by P. Dumas, LAA 438 (2013) 2107-2126, as used in Baake-Coons arXiv:1706.00187 (see `literature_apollonian.md`, Follow-up (a)).
- **Cut-and-project for a non-integer cubic. [abstract]**
  - Facts about tau (my computation): 2t^3 - t^2 - 3t - 2 has roots 1.71480592 and -0.6074 +- 0.4628 i (modulus 0.7636).
    - tau is **not an algebraic integer**.
    - 2 tau = 3.4296 is a root of x^3 - x^2 - 6x - 8, an algebraic integer, but **not Pisot** (its conjugates have modulus 1.527).
    - So the standard unimodular Pisot / Rauzy-fractal model sets do not apply directly. A natural window needs a **2-adic component** in the internal space.
  - The right framework: **M. Minervino, J. Thuswaldner, "The geometry of non-unit Pisot substitutions", Ann. Inst. Fourier 64 (2014); arXiv:1402.2002**, and **M. Minervino, W. Steiner, "Tilings for Pisot beta numeration", arXiv:1310.1277**. These build cut-and-project / Rauzy-type windows in R^r x C^s x (product of p-adic fields) for non-unit Pisot numbers.
  - Caveat: tau itself is neither a unit nor Pisot. A cut-and-project description of sequences with frequency tied to tau would use tau only as an irrational slope (Sturmian / mechanical word), not as a substitution eigenvalue, unless the project finds a substitution.
  - General reference [memory]: M. Baake, U. Grimm, *Aperiodic Order Vol. 1*, CUP 2013 (model sets, Ch. 7).

## 7. Le Borgne-Rossin open version

- **Yes, partly.** HAL **hal-00016377** (https://hal.science/hal-00016377) is the French text "Identité du groupe du Tas de Sable sur des grilles rectangulaires", which appears to be the LaCIM 2000 conference version. [read]
  - Thm 5: band structure for q >= p(2+3 sqrt2)/2, conditional on a stated conjecture.
- The **published Discrete Math. 256 (2002) 775-790 version** (doi:10.1016/S0012-365X(02)00347-3) is listed by OpenAlex as bronze open access on ScienceDirect, but its PDF was blocked to me by a bot check.
- No arXiv version exists (none found).

## 8. Renormalisation / substitution descriptions of the identity

- **CPS 2008 Thm 1 (item 1):** an exact ternary renormalisation (L = 3l + s gives Id(L) from Id(l)) for the F-lattice identity on squares. The only exact renormalisation of a sandpile identity on a planar lattice found.
- **Paoletti thesis Ch. 4 (Pisa 2012):** the same F-lattice results plus Manhattan-lattice heuristics, and Z^2 corner self-similarity observations (corner of the L identity matches the floor(L/2) identity in a fluctuating fraction). [read earlier]
- **Gasket graphs:** Kaiser-Sava-Huss (2308.12183) and Kaiser-Sava-Huss-Überbacher (2603.12006) give exact recursive structure of the identity on Sierpinski gasket approximations.
- **Dartois-Magnien (DMTCS Proc. 2003):** Conjecture 4.1, a recursive rule for 2p x 2p identities (a Zenodo note reports failures at sides 18, 24, 28; see `literature.md`).
- **Lang-Shkolnikov, "Harmonic dynamics of the abelian sandpile", PNAS 2019 (arXiv:1806.10823):** continuous deformations (scalings, translations) of the identity under harmonic fields. Not a renormalisation of the identity itself.
- **Not found:** any substitution or renormalisation description of the Z^2 identity on squares or rectangles (arXiv `abs:sandpile AND abs:renormalization AND abs:identity`; `abs:sandpile AND abs:substitution`).

## Could NOT fetch (ask the user to upload if needed)

- Le Borgne-Rossin, Discrete Math. 256 (2002), published version (ScienceDirect bot check).
- O. Marguin, PhD thesis (1997), Lyon (not online).
- A. Sportiello, ICERM 2015 talk (no written version found).
- P. Dumas, Lin. Alg. Appl. 438 (2013) 2107-2126 (not attempted; publisher).
- Morse-Hedlund 1940; Allouche-Shallit TCS 1992/2003; the Lothaire chapter; Baake-Grimm (bibliographic data from memory, not fetched).
- G. de Rham, Rend. Sem. Mat. Torino 16 (1957) (journal archive says "Soon available").
