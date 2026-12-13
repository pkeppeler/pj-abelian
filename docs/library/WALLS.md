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

---

## Follow-ups (orchestrator round 2, 2026-12-13)

### F1. Le Borgne-Rossin, HAL hal-00016377 [read in full; French]

- **Version.** The title page says "Identité du groupe du Tas de Sable sur des grilles rectangulaires", "ccsd-00016377, version 1 - 2 Jan 2006". It cites "Discrete Mathematics, 2002, 256, 3, pp. 775-790", but the text is the French LaCIM-style version. The abstract is in English and French.
- **Main claim (abstract):** "We prove that for q >= p(2 + 3 sqrt2)/2, this identity is made of 3 parts (x < p(2+3 sqrt2)/4, p(2+3 sqrt2)/4 < x < q - p(2+3 sqrt2)/4, x > q - p(2+3 sqrt2)/4). Extremal parts are symmetric whereas the central one has 2 grains of sand on every vertex."
  - The thresholds are q/p >= 3.121 and cap length <= 1.561 p.
- **Results in order:**
  - Prop. 3: the toppling radius of a pile of n grains on the 0-uniform grid satisfies r_0 <= sqrt(n)/2. The proof shows the active set restricted to I_r is recurrent, so it has >= #internal edges grains: 4r(r-1) <= n.
  - Thm 3: on 1- and 2-uniform grids, r_1 <= (3/4) sqrt n and r_2 <= (3/2) sqrt n, via the "rewriting rules" 41 -> 32, 42 -> 33, ...
  - Remark 2 (experimental): "r_0 = 0.383 sqrt n, r_1 = 0.484 sqrt n, r_2 = 0.800 sqrt n".
  - Thm 4: the identity equals the stabilisation of D = sum_{i=1}^{p/2} 2 D^(i). Here D^(i) has 1 grain on every vertex at distance i from the sink, and 2 on the corner diagonals (j, j), (n-j, j), (j, p-j), (n-j, p-j) for j <= i. Prop. 5: each D^(i) is equivalent to the identity, by induction, with D^(1) = beta.
  - The 3-part statement: the unstable part of D near each short side is treated as a single pile of the same total mass on a 2-uniform grid.
    - "En conjecturant que R' >= R, on peut utiliser les encadrements trouvés dans le théorème 3 pour majorer le rayon R. Cette conjecture est basé sur des intuitions provenant du phénomène physique modélisé. Nous avons une preuve plus complète et rigoureuse qu'il serait trop long d'exposer ici."
    - With pile height p^2/2 this gives "Théorème 5" (the 3-part identity) and the constant (2+3 sqrt2)/4.
- **On the "flip", the 0.68 constant and finite-size statements:**
  - **No discussion of a square-to-band flip, of a sharp threshold, or of any constant near 0.68 / 1.36.**
  - The only finite-size content is the sufficient condition q >= p(2+3 sqrt2)/2, stated for all p (no asymptotics).
  - The "borders conjecture" is exactly R' >= R above, i.e. that the corner mass spreads no further than one pile on the 2-uniform grid.
- **Difference from DM 2002 as cited:** the DM abstract is reported (snippet only, `literature.md` item 1) as "p > 2q", i.e. ratio 2, versus 3.12 here. I could not read the DM version, so I cannot say whether DM improved the bound or the snippet is misquoted. Upload the DM PDF to settle it.

### F2. CPS arXiv:0809.3416, Theorem 1: exact form [read Secs. "Pseudo-Manhattan lattice" and "Proof of the theorem"]

**Setting.**
- The F-lattice ("pseudo-Manhattan"), heights in {0,1}, on the 2L x 2L square.
- Id_r^(L) is the L x L top-right quadrant (index (1,1) at the lattice corner, (L,L) at the centre). Rotation symmetry gives the rest: (Id)_{i,j} = (Id)_{2L+1-j, i}.

**Statement of Theorem 1.** Write L = 3l + s, s in {1, 2, 3}.
- (i) Corner copy: Id^(L)_{ij} = Id^(l)_{ij} for i, j <= l (for s = 2, transposed).
- (ii) Outside the corner, Id^(L)_{ij} = 0 iff one of these holds (otherwise 1):
  - for i + j + s even:
    - (11a) i < l and |L - l - j| - i > 0;
    - (11b) j > l, i <= 2l and |2l + 1 - i| + j < 2l + s;
    - (11c) j = L - l;
  - for i + j + s odd:
    - (11d) i > l and |L - l - i| - j > 0;
    - (11e) i > l - 1 and |2l + s - j| + i < 2l.
  - For s = 2, transpose Id^(L) and Id^(l), but not the inequalities.
- So there are 3 residue classes s, times 2 parities of i + j, with 5 half-plane/strip inequalities. All are of the form |a - i| +- j <> b, i.e. 45-degree lines. This gives the chequerboard right triangles of Fig. 5.
- Filling number: k_L = L(L+1)/2. That is how many copies of the frame identity Id_f relax to Id_r.
- Theorem 2: side 2L+1 from side 2L, by inserting a middle row and column with alternating 0/1 by parity.

**What is carried between scales.** Only the l x l corner Id^(l), embedded unchanged. Everything else is closed-form. The proof works with the toppling counts T^(L) (eq. (17): Id_r = k_L b - Delta T):
- Define T-hat^(L)_ij := T^(L)_ij - k~(L) b^+_ij - floor((L-i+1)/2) - floor((L-j+1)/2), with k~(L) = floor((L-1)(L+2)/4).
- Theorem 3: T-hat vanishes on the quadrant's inner edges (i = L or j = L) and for i + j > L + l, and T-hat <= 0.
- Theorem 4: M^(L) := -(T-hat^(L)_{L-i,L-j} - T-hat^(l)_{L-i,L-j}) (with T-hat^(l) put in the l x l corner, zero elsewhere) is an explicit piecewise "quadratic + parity" function (eq. (21)).
  - It uses theta(n) = 1_{n>0}, max(0, j - l - 1), and q(n) = 0 (n <= 0), (n+1)^2/4 (n odd), n(n+2)/4 (n even), on arguments +-i +- j - const.
  - Key identity (22): the discrete second difference of q(+-i +- j - a) is 1/2 on one parity class and 0 otherwise. This produces the chequered regions.

**Proof strategy.**
- (a) Check that (17) holds for the difference "size L minus size l embedded". This reduces to the deterministic region i > l or j > l. All functions there depend on L only through L mod 2, 3 or 4, so "it suffices to check numerically the theorems for 12 consecutive sizes". They checked L <= 64.
- (b) Recurrence of the candidate by the burning test, again split into the self-similar corner and the deterministic part. The inner borders burn by an explicit cascade.
- The vanishing of T-hat on the corner copy's edges (19a) is what lets the four quadrants of T-hat^(l) be pasted without interaction ("crucial to the possibility of having the telescopic reconstruction procedure").

**What L29/L31 could emulate on Z^2:**
- Work with toppling counts.
- Subtract an explicit "quadratic + floor" baseline (here k~ b^+ plus row/column floors).
- Prove that the remainder vanishes on the boundary of a scaled corner copy (decoupling).
- Express the rest as piecewise quadratic-plus-parity in a finite number of residue classes.
- Verify by finitely many sizes plus a burning test.

The F-lattice works because heights are in {0,1}, so all patches are 0/1 chequerboards with 45-degree boundaries, and the scale factor is exactly 3. On Z^2 the patches are LPS patterns with curved (Apollonian) boundaries, so the "finite number of residue classes" step is the likely obstacle.

### F3. Kaiser, Sava-Huss, Überbacher, arXiv:2603.12006: the gasket second-order term [read Sec. 1 and the statement of Sec. 3]

- **Thm 1.1:**
  - (I1) (1/5^n) (g_n * id_n)(x) -> 4 int G(x,y) dmu(y);
  - (I2) the second-order term is -(1/3) d(x), with d the shortest-path distance to the three corners;
  - (I3) the same at post-critically finite points.
- **Mechanism.** An exact identity on each approximation graph: "after convolving the sandpile identity with the stopped Green function on SG_n, we obtain g_n * id_n = (8/3) h_n - (1/3) d_n, where d_n denotes the distance to the closest corner, and h_n is the function with Laplacian equal to 1 at every non-corner vertex". Equivalently, id_n = (8/3) . 1 - (1/3) Delta d_n in the interior: "a decomposition of the sandpile identity into the sum of a constant function and the Laplacian of the graph distance" (Sec. 3).
  - The limits then follow from analysis on fractals: Green function scaling (Lemma 2.1, (3/5)^n g_n = G on V_n), effective resistance, and harmonic extension.
- **Transfer to planar O(1) / O(log) bounds: essentially none.**
  - The method is an exact closed form for the identity (constant + Laplacian of an explicit integer function, the graph distance). It relies on the gasket's finite ramification and a 3-corner boundary.
  - On a Z^2 rectangle no such closed form is known; it would be exactly an explicit integer odometer.
  - The transferable idea is structural only: if one can write id = c + Delta(explicit integer function f) on the finite graph, then the odometer is explicit and the error is controlled by f directly.
  - No inequality, comparison principle or rate in the paper is usable as an O(1)/O(log) bound for a planar obstacle problem.

### F4. Non-unit cubic: practical recipe (Minervino-Thuswaldner arXiv:1402.2002; Minervino-Steiner arXiv:1310.1277) [read abstracts and Sec. 3 of 1402.2002]

**What the papers do.** For a **non-unit Pisot** number alpha (an algebraic integer, Galois conjugates of modulus < 1, norm not +-1), and an irreducible substitution with that Pisot root:
- **Representation space** (1402.2002 Sec. 3): K = Q(alpha), K_alpha = K_infinity x prod_{p | (alpha)} K_p. Then K_sigma = prod_{p in S_alpha \ {p_1}} K_p, where p_1 is the expanding real place, so the remaining archimedean places plus the p-adic completions at the primes dividing (alpha).
  - Lemma 3.1: multiplication by alpha contracts uniformly, with mu(alpha M) = alpha^-1 mu(M).
- **Rauzy fractals** are defined three equivalent ways: via numeration (Dumont-Thomas expansions), via Arnoux-Ito duals and stepped surfaces, and as duals of multi-component model sets in Sing's cut-and-project scheme.
  - Tiling holds under (super/strong) coincidence or finiteness conditions. 1310.1277 does the same for beta-numeration and proves the equivalence of all tiling collections with the weak finiteness property (W).
- **Recipe for a model-set description with a non-unit Pisot alpha:**
  1. Find a substitution, or beta-numeration, with dominant eigenvalue alpha.
  2. Build the internal space from the non-expanding archimedean places plus the p-adic places for each prime p | (alpha).
  3. Window = Rauzy fractal, the closure of the projected prefix/numeration set.
  4. Check strong coincidence and (W) for the tiling and pure point property.

**Caveat for the project's tau (2t^3 - t^2 - 3t - 2; my computation):**
- tau is **not an algebraic integer**, and 2 tau is an algebraic integer (root of x^3 - x^2 - 6x - 8) but **not Pisot** (conjugate modulus 1.527). So **neither tau nor 2 tau can be the Pisot inflation factor these papers need.**
- More fundamentally, the inflation factor of any substitution (a Perron-Frobenius eigenvalue of an integer matrix) is an algebraic integer, so **tau cannot be a substitution inflation factor**.
- By Meyer's theorem (Y. Meyer, *Algebraic Numbers and Harmonic Analysis*, 1972; also Lagarias, "Geometric models for quasicrystals I", 1999 [memory]), a self-similar Meyer set with factor lambda forces lambda to be Pisot or Salem. So 2 tau fails too.
- **What remains possible:** a cut-and-project (model set) description with tau as an irrational **slope or frequency**, not an inflation factor.
  - Examples: a Sturmian/mechanical word with slope a rational function of tau, or a 3D lattice Z^3 projected along (1, tau, tau^2) with a polygonal or interval window.
  - Since Z + Z tau + Z tau^2 is a rank-3 Z-module, this is an ordinary Euclidean model set (internal space R^2). No p-adic factor is needed unless a self-similarity (multiplication by tau) is also required.
- **Practical advice for L28's K7 class:** test whether the sequence is a mechanical word or a 1D model set with rank-3 module Z[1, tau, tau^2] (window = interval or polygon). Do not expect a substitution or self-replicating structure with factor tau. Self-similarity, if any, must come from a different (Pisot) multiplier, e.g. a unit in Q(tau)'s ring of integers. That needs checking for this field and is not done here.

### F5. Berend-Frougny 1994 (for L31): exact statement and scope

**Citation (Crossref-verified):** D. Berend, Ch. Frougny, "Computability by finite automata and Pisot bases", *Mathematical Systems Theory* 27 (1994) 275-282, doi:10.1007/BF01578846. Note the page range 275-282; Frougny's survey prints 274-282. I did not get the full text: the Springer page gave no abstract to my scraper, and the academia.edu copy was not tried.

**Statement, as restated by Frougny** in "Non-standard number representation: computer arithmetic, beta-numeration and quasicrystals" (survey, IOS Press 2003; https://www.irif.fr/~cf/publications/cargese.pdf [read]), Sec. 4.1, citing [22] = Frougny, Math. Systems Theory 25 (1992), [7] = Berend-Frougny, and [25] = Frougny-Sakarovitch, IJAC 9 (1999):
- **Definitions.**
  - beta > 1 is real. A_beta = {0, ..., ceil(beta) - 1} is the canonical alphabet.
  - A digit set D is a finite alphabet of non-negative integers.
  - Normalisation nu_D : D^N -> A_beta^N maps any infinite word (d_j)_{j>=1} with x = sum d_j beta^-j in [0,1] onto the greedy beta-expansion of x. That is, real numbers in [0,1] and infinite words; transducers, Büchi-type.
- "**Theorem 3** If beta is a Pisot number then for every alphabet D of non-negative digits normalization nu_D on D is computable by a finite transducer. Conversely, if beta is not a Pisot number, then for any alphabet D of non-negative digits, D ⊇ {0, ..., floor(beta), floor(beta)+1}, the normalization nu_D on D is not computable by a finite transducer."
- "The transducer realizing normalization cannot be sequential."
- Pisot means "an algebraic integer > 1 such that all its algebraic conjugates are smaller than 1 in modulus."
- Attribution: the direct (Pisot) half is Frougny 1992. The converse is Berend-Frougny 1994. Its proof goes through the zero automaton: recognisability of the representations of 0 on the alphabet {-c, ..., c}.

**Hypotheses, summarised:**
- beta is any real > 1. No algebraicity is assumed for the converse.
- The alphabet is finite, non-negative, and must contain {0, ..., floor(beta)+1} for the converse.
- The normalisation is greedy expansions of reals in [0,1] (infinite words).
- Finite-word (integer) versions for linear numeration systems U are in Frougny 1992 and Frougny-Sakarovitch 1999. Those are not checked here.

**Application to L31's base 1/lambda**, with lambda such that 1/lambda is the real root of 4x^3 - 11x^2 + 10x - 7. My numerics: 1/lambda = 1.92322773, complex conjugates 0.41339 +- 0.85967 i (modulus 0.95390).
- 1/lambda is **not an algebraic integer** (leading coefficient 4), hence **not Pisot**. So the converse half applies directly: for every non-negative digit alphabet D ⊇ {0, 1, 2}, normalisation in base 1/lambda is **not** computable by a finite transducer.
- Note that the conjugate moduli < 1 do not help, since integrality fails.
- 2 tau (an algebraic integer, but with a conjugate of modulus 1.527) is likewise not Pisot. The same conclusion holds for base 2 tau.
- **Caveat:** this is the real-number (infinite-word, greedy) normalisation. A finite-automaton structure in another sense is not excluded by this theorem. Examples: automatic recognition of a particular integer sequence, or a non-greedy representation.

**What does treat non-integral algebraic bases:**
- **Rational bases p/q:** S. Akiyama, Ch. Frougny, J. Sakarovitch, "Powers of rationals modulo 1 and rational base number systems", *Israel J. Math.* 168 (2008) 53-91, doi:10.1007/s11856-008-1056-4 (Crossref-verified; not on arXiv; not read).
  - From my memory of the abstract: every positive integer has a unique finite representation in base p/q with digits {0, ..., p-1}, and the language of these representations is **not context-free** (so a fortiori not regular).
  - This is the standard reference showing that non-integral algebraic bases leave the finite-automaton world.
- Follow-ups [titles verified on arXiv]:
  - Akiyama-Marsault-Sakarovitch, "Auto-similarity in rational base number systems", arXiv:1305.6757;
  - Marsault-Sakarovitch, "On sets of numbers rationally represented in a rational base number system", arXiv:1208.5412 (CAI 2013);
  - Morgenbesser-Steiner-Thuswaldner, "Patterns in rational base number systems", arXiv:1203.4919 (J. Fourier Anal. Appl. 19 (2013)).
- **Non-integral algebraic, non-rational bases (like 1/lambda):** no automata-theoretic positive result found. The Pisot/Salem obstruction (Meyer) and the Berend-Frougny converse both point to no finite-automaton normalisation.
