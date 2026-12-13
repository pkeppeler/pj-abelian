# L18: fractal regions at finite W (gap fills, residue, locality)

Branch `claude/line-L18-fractal`. Labels: **proved** (argument given here), **certified** (exact computation, every
cell checked), **measured** (numerical statistic, method stated), **conjecture**.

## SUMMARY (milestone 1: depth of agreement and residue; locality and verdict follow)

Data: the exact potentials U* of the L1 identities at W = 3600, 4800, 6000, 7801, 9600, 12000, 14400, 16800
(H = 1.5 W), recomputed from `lines/L1/data` by the quarter Poisson solve; Lap U* = e is checked on every quarter
cell (`getU.py`). Six acute gaps: P(-1,-1/2,0), P(-1,-2/3,-1/2), P(-1/2,-1/3,0), P(-2,-3/2,-1), Y(-1,-1/2,0),
Y(-1,-2/3,-1/2) (written below as P(-1,0), P(-1,-1/2), ... by their outer Farey pair).

1. **Continuum fill generator** (`fill.py`). Exact rational Descartes circles of the band packing, the LPS contact
   recursion (child touches parent i at centroid(z_ij, z_ik, c_i)), child quadratic = parent + (x - z)^T dH (x - z)/2.
   Every child is checked to C^1-touch all three parents (gaps < 4e-7 relative, i.e. float accumulation).
   Measured on the P(-1,0) fill: each generation g covers a fixed share of what is left; unfilled area after g is
   0.843^g (to 3 digits for g = 1..7). Counting by physical size s (max side of a piece's contact triangle):
   N(size >= s) ~ s^-1.78 and unfilled(s) ~ s^0.28 on 1e-3 <= s/L <= 1e-2.
2. **Exact, window-free patch test** (`detect.py`, `lattice.py`). For a piece with rational Hessian A the period
   lattice is Lam_A = {v : A v in Z^2} (index = bend of the circle, checked). A patch is a maximal 4-connected set
   where U* equals ONE exact formula Q_A + linear + Lam_A-periodic (integer arithmetic, learnt at a seed cell).
   This finds sub-patches separated by one-cell defect lines, with no windows and no thresholds on Hessians.
3. **Depth of agreement (measured, all 48 gap x W runs).** Let rho = (piece size in cells) / (longest reduced
   period vector of Lam_A). Piece "found" = at least half of its predicted patch carries its exact formula.

   | rho | <1 | 1-1.5 | 1.5-2 | 2-2.5 | 2.5-3 | 3-3.5 | 3.5-4 | 4-5 | 5-6 | 6-8 | 8-12 | >=12 |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|
   | pieces | 5332 | 1328 | 1125 | 477 | 173 | 163 | 142 | 288 | 226 | 182 | 136 | 391 |
   | found | 0.000 | 0.001 | 0.08 | 0.08 | 0.19 | 0.96 | 0.86 | 0.77 | 1.00 | 0.92 | 0.92 | 0.99 |

   * **A finite board reproduces the Apollonian fill piece by piece down to pieces about 3 periods across**
     (rho ~ 3), and essentially never below rho ~ 2.5. It is not a one-cell cutoff: the smallest found pieces are
     25-85 cells across with periods 10-45 cells (max bend 2000-2200 at W = 14400-16800).
   * Found pieces sit where the continuum puts them: best-fit position offset of the continuum quadratic is
     0.1-1.2 cells (median per run), and the uniform value offset (U* - L^2 q)/L is +0.12..+0.24, as in L6.
   * In generations: rho shrinks by a factor 3.0 per generation (measured 2.98-3.00 on P(-1,0)), so the resolved
     depth is g ~ 1 + log_3(rho_1/3) with rho_1 = 0.0276 L for P(-1,0): one more generation per factor 3 in W.
     The resolved piece count therefore grows like W^1 in the long run (3x pieces per generation); fitted
     exponents on 3600..16800 are 1.1-1.3 (noisy, with generation jumps). This is not the circle-packing exponent
     1.3057 because resolution is decided by rho, and rho is nearly constant within a generation.
   * **Not monotone in W.** Example: all gen-4 pieces of P(-1,0) are found at 4800 and 14400 but not at 16800
     (26/27); P(-1,-1/2) at 12000 resolves fewer pieces than at 7801. In the bad cases the patches exist (correct mean
     Hessian) but are cut by dense defect lines into many small sub-patches.
4. **Residue (measured).** Residue = cells of the fill region carrying no exact formula of any fill piece (parents
   included).
   * Fraction 2.5%-36% (median about 17%) with no trend over 3600..16800. The continuum prediction (unfilled area
     after the resolved generations, ~ W^-0.155) would move it only by a factor 0.79 over this range; the
     W-to-W scatter is a factor 2-5, so the geometric decay is not visible at these sizes.
   * It is much smaller than the continuum unfilled area left by the resolvable pieces (43-71% of the region).
     Tiny unresolvable pieces are mostly **absorbed**: in the continuum-unresolvable part of the region 47-97%
     (median ~0.75) of the cells carry the exact formula of a neighbouring resolved piece. Inside the resolvable
     area the exact formulas cover 79-100% (median ~0.95).
   * Structure: not mainly thin lines. Components of thickness <= 2 cells hold 1-82% of the residue (median ~0.15);
     thick parts (>= 5 cells from any covered cell) hold up to 50%; the largest blobs are 2-22k cells and sit in
     unresolved interstices and in fragmented patches.
   * Co-variation: over the 8 widths, residue fractions of gaps that share a big parent piece co-vary:
     P(-1,-1/2) vs P(-2,-1) (share P_-1): r = 0.93; P(-1,0) vs P(-1/2,0) (share P_0): 0.77; the two Y gaps (share
     Y_-1): 0.63; other pairs -0.28..0.38. Measured on 8 points; suggests the parent's integer data controls the fill.
5. **Sub-patch structure (measured, W = 9600, gens 1-2).** Every resolved gasket patch is split into exactly three
   sub-patches of near-equal size by three one-cell kink lines from an interior junction to the patch's three cusps
   (= its contacts with its three parents). Each sub-patch touches exactly two of the three contacts. On the kink
   lines both neighbouring formulas hold (U* = min of the two), so they are not missing cells.

Locality (task 3) and the verdict (task 4): in progress, see sec. 3-4.

## 1. Method details

* Coordinates: crop of the quarter, col x -> X = x + 1, row y -> Y = y + 1, xi = X/L, eta = Y/L, L = W + 1.
* Fill pieces: quadratic in (xi, eta) units, U ~ L^2 q(X/L, Y/L). Size of a piece = longest side of the triangle of its
  three parent contacts (cells). Predicted patch = curvilinear triangle through its parent contacts, sides = LPS arcs
  (de Rham 1/3 recursion) with end tangents at angle arg(C_parent - C_G)/2 (`fill.patch_outline`).
* Patch formula: R(x) = U(x) - x^T A x/2. On a patch R = l + phi with l linear, phi Lam_A-periodic, so
  R(s + v) - R(s) = l(v) for v in Lam_A, and phi is read per coset near the seed. All in integers (scaled by 2d, d =
  common denominator of A). Seeds: cells where U(x+v) - 2U(x) + U(x-v) = v^T A v for v = v1, v2, v1 + v2 (these three
  values determine A) on a 5x5 neighbourhood, deepest first. Components with less than half their cells within
  2 + pmax cells of the predicted outline are discarded: they are strips along the null lines of q_G - q_neighbour
  through a contact, where two quadratics agree to within rounding.
* Owner map: each cell goes to the piece whose kept component containing it is largest. Overlap cells (two formulas
  hold) are 15-32% of the region: kink lines, null-line strips, and absorbed small pieces.
* Files: `data/detect_summary.json` (per gap x W: counts by generation and by rho, offsets, residue),
  `data/residue_summary.json` (coverage split and residue structure).
