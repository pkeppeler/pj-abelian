# Library sweep: prior work per research line (L8, L13-L18)

Librarian (ex L12-lit). Date: 2026-12-13.

**How entries were verified.**
- Every arXiv ID below was checked against the arXiv API: title, authors, and journal ref where arXiv lists one.
- Tags:
  - **[read]**: I read the cited passage in the full text.
  - **[abstract]**: only the abstract.
  - **[snippet]**: search snippet only.
- Earlier deep dives are in `docs/literature_apollonian.md`.

---

## L14: continuum-seeded exact generator (fast exact identities, least action, seeded odometers)

1. **T. Friedrich, L. Levine, "Fast simulation of large-scale growth models", Random Struct. Algorithms 42 (2013) [venue from memory, not on the arXiv record]; arXiv:1006.1003. [read, intro + Sec. 2]**
   - Abstract: "We give an algorithm that computes the final state of certain growth models without computing all intermediate states ... Starting from an approximation for the odometer, we successively correct under- and overestimates and provably arrive at the correct final state."
   - It is written for "abelian stacks" (IDLA, rotor-router). On sandpiles: "We believe that it might be possible to extend our method to other types of abelian networks, such as the Bak-Tang-Wiesenfeld sandpile model".
   - Its Lemma 2 (least action principle) is the stack analogue of Fey-Levine-Peres Lemma 2.3.
   - **Why it matters:** this is exactly L14's plan (seed with W^2 u*(x/W), then correct over- and under-estimates). The correction loop and its termination proof transfer. The sandpile case is not done in the paper.
2. **A. Fey, L. Levine, Y. Peres, "Growth rates and explosions in sandpiles", J. Stat. Phys. 138 (2010) 143-159; arXiv:0901.3805. [abstract; lemma number via 1006.1003]**
   - "a strong form of the least action principle for sandpiles" (Lemma 2.3).
   - **Why:** the citable sandpile least action principle. Any toppling vector that stabilises dominates the odometer, which certifies a seeded solution from above.
3. **A. Fey, L. Levine, D. B. Wilson, "Driving sandpiles to criticality and beyond", PRL 104 (2010) 145703 (arXiv:0912.3206), and "The approach to criticality in sandpiles", PRE 82 (2010) 031121 (arXiv:1001.3401). [abstract]**
   - Large-scale sandpile computations, which use least-action-style speedups.
4. **W. Pegden, C. K. Smart, "Convergence of the Abelian sandpile", Duke Math. J. 162 (2013) 627-642; arXiv:1105.0111. [read earlier]**
   - Obstacle-problem characterisation of the rescaled odometer. This is the continuum object L14 seeds with.
5. **C. A. Alfaro, C. E. Valencia, M. C. Vargas, "Computing sandpile configurations using integer linear programming", Chaos Solitons Fractals (2023); arXiv:2008.13672. [title/authors verified]**
   - An ILP approach to recurrent and identity configurations. Likely too slow at W >= 4800, but it is an independent exact cross-check method.
- **Not found:** a published multiscale or seeded exact algorithm for the sandpile *identity* specifically. Searched: arXiv `abs:sandpile AND abs:"least action"` (1 hit, FLP above); web.

## L15 / L18: patterns, stability, defect lines, dimensional reduction, Apollonian counting

1. **W. Pegden, C. K. Smart, "Stability of patterns in the Abelian sandpile", Ann. Henri Poincaré 21 (2020); arXiv:1708.09432. [read]**
   - Thm 1 (Omega = (0,1)^2, cutoff 2): disjoint open Omega_k and doubly periodic patterns p_k with |Omega \ U_{k<=n} Omega_k| <= n^-delta, and p_k r-matches Delta u_n on a 1 - L^k n^(-alpha/4) r^(1/2) fraction of points.
   - "Open Problem 2. Improve the above estimate to a 1 - L_k n^-1 r fraction of points."
   - "when we select n = 3^m, then the patterns appear without any defects ... 'perfect Sierpinski' sandpiles have been investigated by Sportiello".
   - Thm 10 is the stability lemma: a recurrent function close to a pattern equals translated patterns on most of a ball.
   - **Why:** the only rigorous pattern-stability and defect-fraction result. L15's "every cell above size s" target is a sharpened Open Problem 2. The defect-free n = 3^m observation is a direct analogue to test on rectangles.
2. **L. Levine, W. Pegden, C. K. Smart, "The Apollonian structure of integer superharmonic matrices", Ann. of Math. 186 (2017); arXiv:1309.3267. [read earlier]**
   - Thm 1.2: every circle C in the band packing has a maximal integer superharmonic g_C that is L_C-periodic up to an affine term.
   - Thm 1.3: 90-degree-symmetric tiles T_C, and each tile borders 6 others except at radius 1.
   - Sec. 4.2: explicit Ford-circle odometers, g_pq(x) = ceil(p/q x_1 x_2) near the tile boundary (Lemma 4.1).
   - Sec. 4.3: diamond circles.
   - **Why:** the source of the exact periodic patterns and their integer data, which L15 needs per patch.
3. **A. Bou-Rabee, "Integer superharmonic matrices on the F-lattice", Adv. Math. 436 (2024) 109400; arXiv:2110.07556. [abstract]** The F-lattice analogue (overlapping circle packing). A model for how pattern classification transfers.
4. **A. Bou-Rabee, "Dynamic dimensional reduction in the Abelian sandpile", Comm. Math. Phys. 390 (2022) 933-958; arXiv:2009.05968. [abstract]**
   - "dimensional reduction, symmetry, and regularity of the Abelian sandpile persist during the parallel toppling process."
   - **Why:** a tool for one-dimensional (strip or defect-line) reductions.
5. **A. Bou-Rabee, "Convergence of the random Abelian sandpile", Ann. Probab. 49 (2021); arXiv:1909.07849**, and **"A shape theorem for exploding sandpiles", Ann. Appl. Probab. 34 (2024); arXiv:2102.04422. [abstract]** Methods only; not identity-specific.
6. **N. Kalinin, M. Shkolnikov, "Sandpile solitons via smoothing of superharmonic functions", Comm. Math. Phys. 378 (2020); arXiv:1711.04285. [read earlier]**
   - Thm 1: a unique movable (p,q)-periodic line-shaped state for every primitive (p,q).
   - **Why:** the candidate exact model of the one-row defect lines seen by L1/L15.
7. **S. Caracciolo, G. Paoletti, A. Sportiello, "Conservation laws for strings in the Abelian Sandpile Model", EPL 90 (2010); arXiv:1002.3974. [read earlier]**
   - Strings with momentum k, energy |k|^2, the SL(2,Z) composition rule, and the interface profile eq. (2).
   - **Why:** defect-line (string) bookkeeping between patches.
8. **D. Dhar, T. Sadhu, S. Chandra, "Pattern formation in growing sandpiles", EPL 85 (2009) 48002; arXiv:0808.1732.** The patch-vertex condition used by CPS.
9. **A. Kontorovich, H. Oh, "Apollonian circle packings and closed horospheres on hyperbolic 3-manifolds", J. Amer. Math. Soc. 24 (2011) [venue from memory]; arXiv:0811.2236. [read the relevant lines]**
   - "the number of circles of curvature at most T is asymptotic to c T^alpha ... Here alpha = 1.30568(8)". The value is McMullen's computation of the residual-set dimension.
   - C. T. McMullen, "Hausdorff dimension and conformal dynamics III: computation of dimension", Amer. J. Math. 120 (1998). Cited there; not opened.
   - **Why (L18):** the number of Apollonian pieces of size >= 1/W scales like W^1.3057. That is the natural prediction for how many patches a finite board resolves, and for the residue area exponent (2 - 1.3057 for the area covered by pieces below a cutoff, by the usual packing heuristics; check before use).
   - Caveat: Kontorovich-Oh count bounded packings. The band (strip) packing needs the Oh-Shah or "unbounded packing" variants; not checked.
- **Not found:** any published exact (cell-by-cell) description of the identity's patches on a rectangle.

## L16: convergence rates, finite-size corrections, explicit identity characterisations

1. **Pegden-Smart 2020 (above), Thm 22. [read]**
   - "If u-bar is epsilon-approximated, then there is an L > 0 such that sup |u_n(x) - n^2 u-bar(n^-1 x)| <= L n^(2 - epsilon/8)."
   - Definition 21 gives the regularity needed. The proof adapts Caffarelli-Souganidis ("A rate of convergence for monotone finite difference approximations ...") via doubling of variables.
   - **Why:** the only quantitative convergence rate for a sandpile scaling limit on a bounded domain, so a template for bounding c(W) - h W.
   - The exponent is weak (n^(2-eps/8)). An O(1) bound |c(W) - h(W+1)| <= C is far beyond it.
2. **Caracciolo, Paoletti, Sportiello, J. Phys. A 41 (2008) 495003; arXiv:0809.3416. [grep]**
   - Exact identity on the F-lattice and cylinders. Z^2 rectangles are only "quasi-self-similar".
3. **Le Borgne, Rossin, Discrete Math. 256 (2002) 775-790; HAL hal-00016377. [read HAL version]**
   - Band structure for q >= p(2+3 sqrt2)/2, conditional on a stated conjecture. Details in `docs/literature_apollonian.md`, Q3.
4. **G. Paoletti, PhD thesis, Pisa 2012 (open access at tesidottorato.depositolegale.it, handle 20.500.14242/127753). [read]** Ch. 4 (identity characterisation), App. C (1/3-Bezier curves).
5. **A. Sportiello, "The limit shape of the Abelian sandpile identity", ICERM Limit Shapes workshop, April 2015.** Cited by Pegden-Smart [17]. No written version found.
- **Not found:** any finite-size correction for sandpile identities. arXiv `abs:sandpile AND abs:"rate of convergence"`, `"convergence rate"` and `quantitative` gave nothing relevant except Bou-Rabee 1909.07849 (random sandpile; a rate is not its main result).

## L17: identity on square and rectangular grids

- Le Borgne-Rossin 2002; Dartois-Magnien 2003 (DMTCS Proc. AB, doi:10.46298/dmtcs.2308); CPS 2008; Paoletti 2012: all read, see `docs/literature_apollonian.md` Q3.
- **D. Dhar, P. Ruelle, S. Sen, D. Verma, "Algebraic aspects of Abelian sandpile models", J. Phys. A 28 (1995); cond-mat/9408022.** Small-square identities and the rank of G for L1 x L2 rectangles.
- **D. Dhar, "Theoretical studies of self-organized criticality", Physica A 369 (2006) 29-70.** Review; cited by Friedrich-Levine. Not opened.
- **A. Melchionna, "The sandpile identity element on an ellipse", DCDS 42 (2022); arXiv:2007.05792. [grep]** The identity on peak-adapted ellipses is biperiodic up to o(1) area. A model for a rigorous one-patch identity theorem.
- **R. Kaiser, arXiv:2612.11003 (Dec 2026). [read]**
  - A central square of 2s of side at least a fixed fraction, for even squares.
  - "It would be interesting to determine the limit lim L_m/2m and to identify its value explicitly." The project's conditional value is 1 - 1/tau.
- **Not found:** any square-regime (pillar) result for rectangles with 1 < H/W < 1.3628.

## L13: complete proofs for C^{1,1} extension / fill regularity (LPS Thm 7.2)

1. **J. C. Wells, "Differentiable functions on Banach spaces with Lipschitz derivatives", J. Differential Geom. 8 (1973) 135-152. [snippet]** The C^{1,1} Whitney extension on Hilbert space, with an explicit construction on R^n.
2. **E. Le Gruyer, "Minimal Lipschitz extensions to differentiable functions defined on a Hilbert space", GAFA 19 (2009) 1101-1118. [snippet]** The sharp constant for the C^{1,1} extension of 1-jets (the Glaeser-Whitney condition).
3. **D. Azagra, E. Le Gruyer, C. Mudarra, "Explicit formulas for C^{1,1} and C^{1,omega}_conv extensions of 1-jets in Hilbert and superreflexive spaces", J. Funct. Anal. (2018); arXiv:1706.02235. [abstract]**
   - "a variant of this formula provides explicit C^{1,1} extensions of general (not necessarily convex) 1-jets satisfying the usual Whitney extension condition, with best possible Lipschitz constants".
   - Companion paper: "Explicit formulas for C^{1,1} Glaeser-Whitney extensions of 1-fields in Hilbert spaces", arXiv:1706.01721.
   - **Why:** if L13 can verify the Whitney-Glaeser inequality for the jet (u, Du) on the closed union of filled pieces, these give a complete, explicit, citable C^{1,1} extension. That route replaces LPS's one-sentence Thm 7.2.
4. **D. Azagra, C. Mudarra, "Whitney extension theorems for convex functions of the classes C^1 and C^{1,omega}", Proc. LMS 114 (2017); arXiv:1507.03931. [abstract]** The convex variant, relevant if the pieces are glued under a convexity structure.
- **Not found:** any later paper giving a complete proof of LPS's fill regularity (Thm 7.2) or of the 4/21 / kappa shrinking. All 54 arXiv citers of LPS GAFA and Annals were grepped on 2026-12-12; see `literature_apollonian.md`.

## L8: verified polynomial positivity / Bernstein checkers, reflection

1. **E. Martin-Dorel, P. Roux, "A reflexive tactic for polynomial positivity using numerical solvers and floating-point computations", CPP 2017, pp. 90-99, doi:10.1145/3018610.3018622; HAL hal-01510979. ValidSDP library: github.com/validsdp/validsdp. [snippet]**
   - Coq reflexive tactics (`validsdp`, `posdef_check`). The SOS/SDP certificate is checked in Coq with rigorous floating-point error bounds.
   - **Why:** the closest mature analogue of a reflective positivity checker. Its design is the separation "untrusted solver, then reflective checker".
2. **R. Zumkeller, "Global optimization in type theory", PhD thesis, École Polytechnique 2008; and "Formal global optimisation with Taylor models", IJCAR 2006. [snippet]** Bernstein-basis global optimisation in Coq.
3. **C. Muñoz, A. Narkawicz, "Formalization of Bernstein polynomials and applications to global optimization", J. Autom. Reasoning 51 (2013); NASALib `Bernstein`.** The multivariate Bernstein with subdivision, in PVS.
4. **Y. Bertot, F. Guilhot, A. Mahboubi, "A formal study of Bernstein coefficients and polynomials", Math. Struct. Comp. Sci. 21 (2011).** Coq/SSReflect.
5. **A. Solovyev, T. Hales, "Formal verification of nonlinear inequalities with Taylor interval approximations", NFM 2013; arXiv:1301.1702.** The Flyspeck pattern: precomputed domain-splitting certificates, replayed in HOL Light.
6. **Lean 4 specifics.**
   - **Kernel Nat.** The Lean reference ("Natural Numbers" chapter, lean-lang.org/doc/reference) says: "In the kernel, there are special Nat literal values that use a widely-trusted, efficient arbitrary-precision integer library (usually GMP). Basic functions such as addition are overridden by primitives". So a reflective checker over Nat/Int literals is cheap under `decide +kernel` / `rfl`.
   - **`decide` vs `decide +kernel`.** Zulip archive threads ("fastest tactic for proving Nat literal inequalities"; "Strange stack overflow / timeout") report that elaborator `decide` is slow and recursion-limited. `decide +kernel` skips the elaborator's whnf.
   - **LeanCert** (github.com/alerad/leancert): its kernel trust mode uses `decide +kernel`.
   - **Mathlib:** `positivity` (with a Bernstein extension), `linear_combination`, `polyrith` (external search, emits `linear_combination`), `norm_num`. See `literature_apollonian.md` Q4.
   - **Shen, Guo, Liu, Zhi, "Automated tactics for polynomial reasoning in Lean 4", arXiv:2604.13514. [abstract]** Certificate-based Gröbner verification with a *computable* multivariate polynomial representation in Lean 4. **Why:** a computable polynomial type is what a reflective Bernstein checker over Q(tau) needs. Check their representation before building one.
- **Not verified:** whether `bv_decide` depends on `Lean.ofReduceBool` (it is not relevant to L8 if `native_decide` is banned anyway).
