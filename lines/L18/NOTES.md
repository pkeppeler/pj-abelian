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
5. **Sub-patch structure (measured, `subpatch.py`, P(-1,0), gens 1-3 at 4800 / 9600 / 16800).** Resolved patches are
   split by one-cell kink lines into 1-4 large sub-patches (each >= 15% of the largest). Counts: gen 1: 4 / 3 / 3;
   gen 2: (1,1,2) / (3,3,3) / (3,3,3); gen 3: mostly 3 at 4800, all 1 at 16800. When there are three, they are near-equal
   and the kink lines run from an interior junction to the patch's three cusps (its parent contacts), each sub-patch
   touching two of them. On a kink both neighbouring formulas hold (U* = min of the two), so kinks are not missing
   cells. The split depends on W and generation; it is not a fixed rule.

**Locality (task 3, milestone 2).**
6. **Exact boundary data reproduce the interior exactly (proved; certified on all 58 runs).** Least integer V on a
   region with Lap V <= 3 and V = U* on the one-cell outer layer equals U*: V <= U* (U* is feasible), and gluing V into
   U* gives a feasible function on the whole board (at layer cells the neighbours only went down), so V >= U* by
   minimality of U*. The layer thickness is irrelevant: the 5-point Laplacian only sees one layer.
7. **What boundary information is enough (measured, 58 runs, 9 interstice families, W = 3600-16800, regions of
   3.9k-150k cells; table in sec. 3).** Fraction of interior cells with wrong e = Lap V:
   * rounded continuum u* plus one fitted constant: **50-76% wrong everywhere** (never close);
   * continuum Hessians plus a best affine fit per bounding piece (3 fitted parameters each), rounded: 0-27%, median
     6.6%; exact only when the bounding pieces have integer Hessians (no periodic part);
   * the bounding pieces' exact integer formulas (Hessian, integer linear part, periodic part, the nearest sub-patch):
     0-30%, median 3.9%. The layer cells where those formulas fail (0-130 of 200-1000) are the only error source:
     with <= 2 failing cells the interior is exact (7 runs, up to 142k cells at W = 16800).
   * The errors are thin kink lines. About two thirds lie within 10 cells of the layer; the rest are lines crossing
     the region.
8. **Single-cell sensitivity (measured, `perturb.py`).** Raising one exact boundary value by 1 launches a kink line
   that reaches more than 0.3 of the region diameter in 57% (P(-1,0) "00", 4800), 27% (Y(-1,0), 4800) and 3%
   (Y(-1,0), 16800) of trials (median 2301 e-cells changed in the first case). Lowering a value by 1 never propagates
   (57-93% no change, otherwise a few cells). The patches carry nearly free defect lines whose positions are fixed
   by boundary data.

Verdict (task 4): sec. 4.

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

## 3. Locality runs

Region = fill region of one interstice of a gap fill, named by its path from the root interstice (child t of (i, j, k)
with gasket G is (G,i,j), (G,j,k), (G,i,k) for t = 0, 1, 2). The layer offset is how many cells outside the
interstice arcs the boundary layer lies (moving it into the bounding patches; 0 = on the arcs). "e wrong" = fraction of
region cells with Lap V != e. Solver: `lsolve.c` (monotone worklist iteration from the certified lower bound
floor(Poisson with Lap = 3) - 1, which converges to the least solution). Driver `locality.py`; table
`data/locality_summary.json` (generated by `locsummary.py`).

| region | W | layer offset | cells | layer mismatches (formula) | e wrong: formula | per-piece affine continuum | continuum + 1 const | exact |
|---|---|---|---|---|---|---|---|---|
| P(-1,0) 0 | 4800 | 4 | 106934 | 32 | 0.0485 | 0.059 | 0.634 | 0 |
| P(-1,0) 0 | 4800 | 0 | 102062 | 11 | 0.0252 | 0.000 | 0.633 | 0 |
| P(-1,0) 00 | 3600 | 4 | 19005 | 11 | 0.0984 | 0.051 | 0.694 | 0 |
| P(-1,0) 00 | 4800 | 4 | 32916 | 7 | 0.0379 | 0.124 | 0.681 | 0 |
| P(-1,0) 00 | 4800 | 0 | 30320 | 0 | 0.0000 | 0.076 | 0.665 | 0 |
| P(-1,0) 00 | 6000 | 4 | 50614 | 7 | 0.0003 | 0.031 | 0.667 | 0 |
| P(-1,0) 00 | 7801 | 4 | 84271 | 4 | 0.0237 | 0.023 | 0.693 | 0 |
| P(-1,0) 00 | 9600 | 4 | 126416 | 32 | 0.0013 | 0.020 | 0.756 | 0 |
| P(-1,0) 00 | 9600 | 0 | 121256 | 26 | 0.0563 | 0.057 | 0.744 | 0 |
| P(-1,0) 000 | 16800 | 4 | 128682 | 77 | 0.0570 | 0.102 | 0.680 | 0 |
| P(-1,0) 000 | 16800 | 0 | 123342 | 57 | 0.0206 | 0.093 | 0.679 | 0 |
| P(-1,0) 001 | 16800 | 0 | 81312 | 27 | 0.0649 | 0.129 | 0.709 | 0 |
| P(-1,0) 002 | 16800 | 0 | 108892 | 2 | 0.0000 | 0.076 | 0.693 | 0 |
| P(-1,0) 01 | 4800 | 4 | 24914 | 12 | 0.0400 | 0.161 | 0.623 | 0 |
| P(-1,0) 01 | 4800 | 0 | 22606 | 5 | 0.0048 | 0.001 | 0.621 | 0 |
| P(-1,0) 01 | 9600 | 4 | 94975 | 29 | 0.0209 | 0.033 | 0.702 | 0 |
| P(-1,0) 01 | 9600 | 0 | 90383 | 11 | 0.0566 | 0.057 | 0.691 | 0 |
| P(-1,0) 010 | 16800 | 0 | 89633 | 2 | 0.0000 | 0.061 | 0.632 | 0 |
| P(-1,0) 011 | 16800 | 4 | 55017 | 16 | 0.0921 | 0.232 | 0.577 | 0 |
| P(-1,0) 011 | 16800 | 0 | 51549 | 1 | 0.0000 | 0.085 | 0.577 | 0 |
| P(-1,0) 02 | 4800 | 4 | 36044 | 26 | 0.1005 | 0.070 | 0.648 | 0 |
| P(-1,0) 02 | 4800 | 0 | 33220 | 6 | 0.0742 | 0.001 | 0.643 | 0 |
| P(-1,0) 02 | 9600 | 0 | 132846 | 21 | 0.0212 | 0.022 | 0.695 | 0 |
| P(-1,0) 1 | 4800 | 4 | 106936 | 18 | 0.0004 | 0.185 | 0.625 | 0 |
| P(-1,0) 1 | 4800 | 0 | 102064 | 26 | 0.0598 | 0.210 | 0.624 | 0 |
| P(-1,0) 10 | 9600 | 4 | 138445 | 42 | 0.0527 | 0.078 | 0.668 | 0 |
| P(-1,0) 10 | 9600 | 0 | 132829 | 21 | 0.0215 | 0.023 | 0.667 | 0 |
| P(-1,0) 102 | 16800 | 4 | 125405 | 4 | 0.0001 | 0.064 | 0.715 | 0 |
| P(-1,0) 11 | 9600 | 4 | 94973 | 27 | 0.0207 | 0.021 | 0.607 | 0 |
| P(-1,0) 11 | 9600 | 0 | 90385 | 14 | 0.0565 | 0.058 | 0.603 | 0 |
| P(-1,0) 2 | 4800 | 4 | 80025 | 23 | 0.0005 | 0.181 | 0.743 | 0 |
| P(-1,0) 2 | 4800 | 2 | 78009 | 25 | 0.0514 | 0.207 | 0.737 | 0 |
| P(-1,0) 2 | 4800 | 0 | 76009 | 69 | 0.1353 | 0.236 | 0.735 | 0 |
| P(-1,0) 2 | 4800 | -2 | 74026 | 124 | 0.0327 | 0.197 | 0.743 | 0 |
| P(-1,0) 2 | 4800 | -4 | 72066 | 435 | 0.1827 | 0.138 | 0.749 | 0 |
| P(-1,0) 2 | 4800 | -8 | 68217 | 764 | 0.3042 | 0.141 | 0.741 | 0 |
| P(-1/2,0) root | 4800 | 0 | 82676 | 24 | 0.0392 | 0.221 | 0.630 | 0 |
| P(-1/2,0) 0 | 9600 | 0 | 106510 | 0 | 0.0000 | 0.000 | 0.661 | 0 |
| P(-1/2,0) 1 | 9600 | 4 | 100173 | 6 | 0.0001 | 0.021 | 0.673 | 0 |
| P(-1/2,0) 1 | 9600 | 0 | 95405 | 0 | 0.0000 | 0.000 | 0.687 | 0 |
| P(-2,-1) root | 4800 | 4 | 48735 | 35 | 0.0316 | 0.023 | 0.631 | 0 |
| P(-2,-1) root | 4800 | 0 | 45543 | 14 | 0.0564 | 0.001 | 0.629 | 0 |
| Y(-1,-1/2) root | 4800 | 4 | 38992 | 18 | 0.0472 | 0.213 | 0.630 | 0 |
| Y(-1,-1/2) root | 4800 | 0 | 36136 | 18 | 0.0577 | 0.202 | 0.602 | 0 |
| Y(-1,-1/2) root | 9600 | 4 | 150200 | 19 | 0.0005 | 0.068 | 0.552 | 0 |
| Y(-1,-1/2) 0 | 16800 | 4 | 133184 | 16 | 0.0002 | 0.098 | 0.527 | 0 |
| Y(-1,-1/2) 0 | 16800 | 0 | 127680 | 15 | 0.0475 | 0.044 | 0.499 | 0 |
| Y(-1,-1/2) 1 | 16800 | 0 | 142551 | 17 | 0.0005 | 0.056 | 0.497 | 0 |
| Y(-1,0) root | 3600 | 4 | 3871 | 51 | 0.2888 | 0.178 | 0.684 | 0 |
| Y(-1,0) root | 4800 | 4 | 6486 | 69 | 0.0846 | 0.072 | 0.660 | 0 |
| Y(-1,0) root | 6000 | 4 | 9800 | 73 | 0.1786 | 0.251 | 0.684 | 0 |
| Y(-1,0) root | 7801 | 4 | 15996 | 67 | 0.0688 | 0.036 | 0.646 | 0 |
| Y(-1,0) root | 9600 | 4 | 23713 | 66 | 0.0716 | 0.061 | 0.569 | 0 |
| Y(-1,0) root | 9600 | 0 | 21513 | 10 | 0.0480 | 0.103 | 0.522 | 0 |
| Y(-1,0) root | 12000 | 4 | 36355 | 130 | 0.0881 | 0.273 | 0.656 | 0 |
| Y(-1,0) root | 14400 | 4 | 51690 | 72 | 0.0358 | 0.023 | 0.673 | 0 |
| Y(-1,0) root | 16800 | 4 | 69703 | 58 | 0.0255 | 0.016 | 0.664 | 0 |
| Y(-1,0) root | 16800 | 0 | 65875 | 1 | 0.0000 | 0.000 | 0.659 | 0 |
