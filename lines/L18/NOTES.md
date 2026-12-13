# L18: fractal regions at finite W (gap fills, residue, locality)

Branch `claude/line-L18-fractal`. Labels: **proved** (argument given here), **certified** (exact computation, every
cell checked), **measured** (numerical statistic, method stated), **conjecture**.

## SUMMARY

**Verdict (task 4, sec. 4).** The fractal parts can be generated hierarchically, one interstice at a time from the
exact integer data around it. But not with "integer data from the parents plus small solves at the finest scale":
* the integer linear part of a child is not fixed by a parent at a cusp (ambiguous by 1-2 lattice units);
* a patch carries kink lines that span it, whose placement is set by boundary data;
* unresolved pieces are absorbed into neighbours over large areas.
So each interstice needs a least-action solve over its whole area. The residue is not global in the strict sense:
exact data on a closed curve determine everything inside (proved), and the bounding pieces' formulas supply all but
a few cusp and kink cells. It is not local in the "small patches" sense either: one wrong boundary cell can rewrite
e along a line across the region.

Results by task: items 1-5 depth of agreement and residue (milestone 1), 6-8 locality (milestone 2), 9 cusp test.

Data: the exact potentials U* of the L1 identities at W = 3600, 4800, 6000, 7801, 9600, 12000, 14400, 16800
(H = 1.5 W), recomputed from `lines/L1/data` by the quarter Poisson solve; Lap U* = e is checked on every quarter
cell (`getU.py`). Six acute gaps: P(-1,-1/2,0), P(-1,-2/3,-1/2), P(-1/2,-1/3,0), P(-2,-3/2,-1), Y(-1,-1/2,0),
Y(-1,-2/3,-1/2) (written below as P(-1,0), P(-1,-1/2), ... by their outer Farey pair).

1. **Continuum fill generator** (`fill.py`). Exact rational Descartes circles of the band packing, the LPS contact
   recursion (child touches parent i at centroid(z_ij, z_ik, c_i)), child quadratic = parent + (x - z)^T dH (x - z)/2.
   Every child is checked to C^1-touch all three parents (gaps < 4e-7 relative, i.e. float accumulation).
   Measured on the P(-1,0) fill: each generation g covers a fixed share of what is left; unfilled area after g is
   0.843^g (to about 1% for g = 1..6; the polygonal outlines are approximate). Counting by physical size s (max side of a piece's contact triangle):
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

9. **Cusp inheritance test (measured, `cusp.py`, `cuspcand.py`, P(-1,0) gens 1-2 at W = 9600 and 16800).**
   * Near each contact, U* equals both the parent's and the child's exact formula on 32-160 cells, covering 11/12 to
     33/33 cosets of the child lattice (mostly with two translates each). So the parent's formula shares enough
     cells with the child to pin it, provided one knows where they agree.
   * But that set is not predictable a priori. Among all integer variants of the child formula (lattice translate
     t in Z^2/Lam_G times integer linear part m in {-2..2}^2, best constant each; 300-825 candidates), agreement with
     the parent near the cusp ranks the true one:
     * W = 9600: 1st (strictly or tied) in 4 of 12 cusps, 2nd-7th otherwise;
     * W = 16800: 1st in 4 of 11, 2nd-27th otherwise.
     Competitors are within 1-4 cells of score. The translate is essentially always right: every top-3 candidate has
     t = 0, except one at 9600. But m is ambiguous by +-1-2. That is exactly the freedom realised by the sub-patches and their kink lines.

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

## 2. Continuum fill: numbers used above (measured, `continuum.py`, P(-1,0) fill to size 3e-4 L)

* 60538 pieces. Unfilled fraction after removing pieces of size >= s: 0.84 (s = 0.063 L), 0.51 (0.01), 0.38 (0.004),
  0.26 (0.001). Slope of log(unfilled) vs log s = 0.28, of log N vs log s = -1.78 on [1e-3, 1e-2] L.
* Curvature counting on our packing (measured, librarian's request via the orchestrator): circles of the P(-1,0) gap
  fill with bend <= T: 280 (T = 1e3), 10613 (1.6e4), 392111 (2.5e5), 5869140 (2e6). The log-log fit on 1e4..2e6
  gives exponent 1.30564, which matches the Apollonian constant 1.30568 (Kontorovich-Oh/McMullen). The gap fill is
  a curvilinear triangle of a bounded gasket, so the strip-packing caveat does not arise inside one gap. The
  resolved count does not follow this exponent (it follows rho, sec. 1 item 3).
* Size vs bend: wide scatter, log-log slope -0.34; pmax/sqrt(bend) in [1.00, 1.10] (reduced lattice basis).
* Resolution by rho >= 3 is decided generation by generation, since rho is nearly constant within a generation. At
  W = 3600-7801 gens 1-4 are resolvable (40 pieces, unfilled 0.51); at 9600-16800 gens 1-5 (121 pieces, 0.43);
  gens 1-6 from about W = 30000 (364 pieces, 0.36). Long-run laws: N_resolved ~ W, unfilled ~ W^-0.155 (both from
  "3x pieces and 0.843x area per generation, 3x W per generation").

## 4. Verdict for an exact generator (task 4)

What a piece-by-piece generator would need, and what the data say.

| step | status |
|---|---|
| Piece Hessians, placement, parent-child tree | **exact from the continuum** (fill.py: rational circles, C^1-checked); found patches sit within 0.1-1.2 cells of the continuum placement (measured) |
| Which pieces appear at width W | rho = size/period >= 3 (measured transition, sec. 1 item 3); smaller ones are absorbed into neighbours (47-97% of their area carries a neighbour's formula) |
| Periodic pattern phase of a child | pinned by the parent near a cusp: every top-3 candidate has the true lattice translate except one (item 9; measured, 23 cusps at 9600 and 16800) |
| Integer linear part of a child (sub-patch data) | **not pinned** by one parent: ambiguous by +-1-2 lattice units (item 9). Patches split into 1-4 sub-patches by kink lines, with a W-dependent count (item 5) |
| Kink lines | nearly free: one +1 boundary error launches a line across the region in 3-57% of trials (item 8). Positions set by boundary data, not by local geometry |
| Interior of an interstice from its boundary | **determined** by exact data on a closed curve (proved); bounding pieces' formulas supply all but 0-130 layer cells; with those few cells right the solve is exact (certified on 7 runs up to 142k cells) |
| Continuum data as boundary | useless (50-76% wrong); continuum Hessians plus fitted affine parts, rounded: 0-27% wrong |

Reading.
* **Hierarchical generation is plausible**: a top-down recursion that solves each interstice by least action, given
  the bounding pieces' exact integer data and the cusp cells. This is local in the tree sense: an interstice
  depends only on its boundary. The evidence is item 7 plus the proof in item 6.
* **"Small solves only at the finest scale" is not supported.** Three reasons:
  (a) each interstice solve must cover its whole area, because absorbed small pieces and kink lines span it;
  (b) the child's integer linear part was not obtained from parent data by any local rule found here;
  (c) the cusp cells are not supplied by the bounding pieces' formulas. They belong to the neighbouring
      interstice's fill, so sibling interstices couple through tiny cusp neighbourhoods.
* **Is the residue global?** Not in the strict sense: there is no dependence beyond a closed curve (proved). Two
  measurements suggest a W-dependent control parameter carried by the big pieces' integer data:
  * residue fractions jump by 2-5x between widths;
  * they co-vary between gaps that share a big parent (r = 0.93, 0.77, 0.63 on 8 widths; measured).
  That parameter is L15's lane (rounding rule for patch data). The fractal part looks slaved to the big pieces'
  integer data plus cusp data, not to anything farther away.
* **Open, testable next steps.**
  * Score each sub-patch against BOTH cusps it touches (item 5: each touches two). This may pin m; conjecture: two
    cusps determine the sub-patch data.
  * Check whether the kink-line endpoints are exactly the cusps and junctions (then the kink geometry is finite data
    per piece).
  * Solve an interstice with cusp neighbourhoods taken from the sibling's solve, to measure the coupling radius.

## 5. Files

* `fill.py` continuum gap fill (exact circles, LPS recursion, predicted outlines); `continuum.py` its statistics.
* `lattice.py` period lattice Lam_A; `getU.py` exact U* crops (scratch only, not committed).
* `detect.py` exact patch detection per gap and W; `stats.py`, `residue.py`, `viz.py` tables, residue, owner maps;
  `subpatch.py` sub-patch structure; `eper.py` a defect-tolerant periodicity check. It is too sensitive to kink
  lines (bands of width ~period) to be used as a presence test, and is kept only as a cross-check: correct lattice
  0.6-0.96 vs parents' 0.03-0.27 on gens 1-4.
* `locality.py` + `lsolve.c` local least-action solves with exact / formula / continuum boundary data; `locsummary.py`;
  `perturb.py` single-cell sensitivity; `cusp.py`, `cuspcand.py` cusp inheritance.
* `data/*.json` all tables quoted here (small); `fig/patchmap_P-1_0_W4800.png` owner map with predicted outlines.
* Reproduce: `gcc -O2 -o lsolve lsolve.c`; `export L18_WORK=<scratch> L18_LSOLVE=<path>/lsolve`; `python3 getU.py W $L18_WORK`;
  then `python3 detect.py W a b side`, `python3 locality.py W a b side path` (L18_ERODE=-4 for the offset-4 layer).

## 6. Reopened: two-cusp determination, kink endpoints, coupling radius (orchestrator request, 2026-12-13 evening)

Data: the 8 stored widths 3600..16800, the 6 acute gaps, gasket pieces of generations 1-4 with rho >= 3.
Everything is computed on exact U*; the integer data (beta, gamma) are exact rationals in L15's convention:
U* = x^T A x/2 + beta.x + gamma + p, with p Lam_A-periodic of mean 0 and x = global 1-based (X, Y).

### 6.0 Summary

* **Two cusps do not pin a sub-patch's integer data [measured, out of sample].** Fixing the Hessian, the coset
  (L15 coset law), the exact data of both parent sub-patches at its two cusps, the gap law and a continuum window
  leaves **exactly one free integer per sub-patch**:
  * the admissible candidates lie on a line, an arithmetic progression (789/792 collinear);
  * their number grows linearly with the window (x2.0 when the window doubles);
  * each step moves both contact points by 8-24 cells (median 15).
  With window +-32 cells the truth is admissible in 904/906 cases but pinned in only 38. With +-8 cells 368 are
  pinned, 233 ambiguous (2-4 candidates) and 305 contradicted (the true contact lies more than 8 cells from L x the
  continuum contact).
* **Kink endpoints [measured]: 97.4% of 2395 kinks** (1177 pieces) run cusp -> junction, cusp -> cusp,
  junction -> junction or end at a child contact; 2.6% end elsewhere on the patch boundary. Since F_a - F_b is
  affine, a kink is the line F_a = F_b, and a junction is the common point of three such lines. **So kink geometry
  is finite data per piece, fixed by the sub-patch formulas** [proved given L15 law 4 + this measurement].
* **Coupling through a shared cusp [measured, 13 runs].** Only 4-8 boundary cells near a cusp lie in the sibling
  interstice. Using the sibling's solve there instead of exact data:
  * changes nothing in 7/13 runs;
  * changes 14-81 e-cells within 6-18 cells of the cusp in 2/13 runs;
  * launches a region-crossing kink in 4/13 runs (1148-5780 e-cells, reaching 108-466 cells).
  The radius is bimodal: about the window size, or the whole region.
* **Verdict.** The hierarchy does **not** close top-down with zero free integers. Per resolved sub-patch there remains
  **one free integer** (a discrete position along a line, in steps of about 15 cells). On top of that come the
  sub-patch count and split, which kinks exist, and the 69% of sub-patches that touch fewer than two proper cusps
  (no two-cusp constraint at all). The free integers sit at the cusps: they are the half-integer contact points, one
  degree of freedom per sub-patch after the gap law.
* **Centre column (L16 MY) [measured].** The defect lines crossing the axis are straight lattice lines inside the
  Ford pieces P0 / Y0: horizontal (dbeta = (0, 1)) or slope -1 (dbeta = (1, 1)). They run 50-6240 cells from the axis
  and in 9 of 10 cases end inside P0 / Y0: past the traced end, 73-100% of cells still carry the P0 / Y0 Hessian. The
  exception is W = 9600, where the line runs to xi = 0.035, the end of P0 near the left wall. The ends are 260-6300
  cells from every seam point S(c) and every Ford-Ford contact (Farey depth <= 6). **They are not gasket-fill kinks
  and do not start at cusps the two-cusp rule controls.** They belong to the Ford-level sub-piece structure (L15/L16
  lane). I could not tie their endpoints to any continuum feature [open].

### 6.1 Two-cusp rule R2 (task 1)

`twocusp.py` collects every sub-patch S (exact-formula component >= 50 cells on its piece's predicted patch) of every
resolved gasket piece, its exact (beta, gamma), and for each of its piece's three cusps it touches (distance <= 3 + pmax)
up to four parent formulas from the parent sub-patches nearest to the cusp. Totals:
* 2938 sub-patches, 5331 sub-patch/cusp pairs;
* every contact point is in (1/2 Z)^2 [cert, 5331/5331];
* gap law: the gap is a function of the Hessian pair for gen 1 (98.7% of cusps), gen 2 (87%), and less for gens 3-4
  (63%, 36%) with the nearest parent formula. Allowing the 4 nearest parent sub-patches, 2325 cusps have a "proper"
  contact (gap equal to the modal gap of that Hessian pair on the OTHER widths).

Rule R2 (stated before scoring; `twocusp_rule.py`). Candidates beta' = beta + n1 b1 + n2 b2 over the basis of
M_A = Z^2 + A Z^2 (the coset law, so lattice translates of the pattern are included). Gamma' is set by the gap law at
cusp i. Admissible iff:
* both contact points are half-integer;
* both lie within R cells (sup norm) of L x the continuum cusp;
* the gap law at cusp j gives the same gamma'.
Nothing is fitted on the scored width: the gap values come from the other widths, the window from the continuum.

| rule | window R | pinned | ambiguous | contradicted | (sub-patches with < 2 proper cusps) |
|---|---|---|---|---|---|
| R2 | 8 | 368 | 233 | 305 | 2032 |
| R2 | 16 | 162 | 688 | 56 | 2032 |
| R2 | 32 | 38 | 866 | 2 | 2032 |
| R2 without the gap law | 8 / 16 / 32 | 50 / 0 / 0 | 551 / 850 / 904 | 305 / 56 / 2 | 2032 |

* Admissible counts at R = 32: median 4, q90 8, max 22. 789/792 sets with >= 3 members are collinear, and
  n_adm(R = 32)/n_adm(R = 16) = 2.0 (median). So the residual is a 1-parameter family: **one free integer**.
* `twocusp_step.py`: the step along the family shifts both contacts by 8-24 cells (q10-q90, median 15), so a
  continuum window of a few cells would pin it. But the true contacts sit up to 35 cells from L x the continuum
  contact (q90 13; L15 saw 1-10), so the continuum cannot choose the member.
* By generation at R = 8, pinned / ambiguous / contradicted:
  * gen 1: 9 / 82 / 0;
  * gen 2: 85 / 102 / 49;
  * gen 3: 210 / 41 / 144;
  * gen 4: 64 / 8 / 112.
* The gap law does the real work: without it, no sub-patch is pinned at R >= 16.

### 6.2 Kink endpoints (task 2; `kinks.py`, `kinksummary.py`, data/kinks_summary.json)

Kinks are dashed at the period scale: cells on the line F_a = F_b where both formulas hold, with the L15 crease
cells in between. Pieces of S_a & S_b are bridged by pmax/2 and kept if longer than 2 pmax; ends are the farthest pair.
Classes:
* cusp: <= 3 + 1.5 pmax from a parent contact;
* junction: <= 2 + pmax from another kink of the piece;
* childcusp: near a contact with a child;
* boundary: otherwise.
Over 1177 pieces (n_sub histogram 0:55, 1:378, 2:137, 3:403, 4:109, 5+:95):

| end pair | count |
|---|---|
| cusp + junction | 1509 |
| junction + junction | 324 |
| cusp + cusp | 271 |
| childcusp + junction | 137 |
| childcusp + cusp | 71 |
| childcusp + childcusp | 21 |
| boundary + (anything) | 62 |

Gen 1: 135/135 kinks end at cusps/junctions; gen 2: 341/347. The tolerances are generous for gen-4 pieces (pmax ~ 20 cells
against sizes 60-150), so the gen-4 numbers are weaker evidence.

### 6.3 Coupling radius (task 3; `coupling.py`, logs/coupling.log)

Interstices I = parent path + "0" and J = parent path + "2" share the cusp z_Gi. J is solved with the bounding pieces'
formulas. I is then solved with formula data plus, within rc of the shared cusp, either U* (fexact) or J's solution
(fsib); the two are compared.

| region (parent) | W | rc | e-wrong formula / fexact / fsib | cells from J | fsib vs fexact: e-cells, reach (cells from cusp) |
|---|---|---|---|---|---|
| P(-1,0) root | 4800 | 12 | 2574 / 2574 / 1792 | 5 of 19 | 2899, up to 415 |
| P(-1,0) 1 | 4800 | 12 | 2819 / 2819 / 2819 | 5 of 21 | 0 |
| P(-1,0) 2 | 4800 | 12 | 0 / 0 / 0 | 7 of 24 | 0 |
| P(-1,0) 0 | 9600 | 16 | 6825 / 6841 / 6822 | 6 of 29 | 30, up to 15 |
| P(-1,0) 1 | 9600 | 16 | 2862 / 2921 / 2862 | 5 of 29 | 81, up to 18 |
| P(-1,0) 2 | 9600 | 16 | 5764 / 38 / 5764 | 7 of 32 | 5780, up to 466 |
| P(-1,0) 00 | 16800 | 20 | 2544 / 2544 / 2544 | 7 of 40 | 0 |
| P(-1,0) 01 | 16800 | 20 | 3 / 3 / 3 | 8 of 36 | 0 |
| P(-1,-1/2) root | 9600 | 16 | 7739 / 7739 / 7739 | 5 of 29 | 0 |
| P(-1/2,0) root | 4800 | 12 | 2202 / 2962 / 2202 | 5 of 18 | 1148, up to 108 |
| P(-2,-1) root | 4800 | 12 | 1299 / 1305 / 1299 | 4 of 20 | 24, up to 9 |
| Y(-1,-1/2) root | 4800 | 12 | 95 / 81 / 95 | 4 of 21 | 14, up to 13 |
| Y(-1,-1/2) root | 9600 | 16 | 0 / 0 / 2616 | 5 of 29 | 2616, up to 262 |

The cusp neighbourhood is mostly not shared: 10-33 of the 18-40 layer cells within rc of the cusp lie in the bounding
pieces' cusp tips, not in J. Supplying exact data there (fexact) removes the formula-mode errors in 1 run
(P(-1,0) 2 at 9600: 5764 -> 38). In the others the errors come from elsewhere on the boundary.

### 6.4 Centre column (task 4 last item; `centre.py`, `centre_end.py`, data/centre_defects.json)

| W | b (Y block end) | Y defect row (eta) | P defect row (eta) | line direction (dbeta) | length (cells) | end (xi, eta) | nearest seam/Ford contact |
|---|---|---|---|---|---|---|---|
| 3600 | 678 | - | 1344 (0.374) | (0, 1) | 49 | (0.487, 0.374) | 498 cells |
| 4800 | 905 | 796 (0.166) | 2301 (0.479) | Y (0,1), P (0,1) | 298 / 573 | (0.438, 0.166) / (0.381, 0.480) | 260 / 1073 |
| 6000 | 1132 | - | 1415 (0.236) | not resolved (formulas sampled +-3 rows coincide) | - | - | - |
| 7801 | 1471 | - | 4229 (0.542) | (0, 1) | 1422 | (0.318, 0.542) | 1789 |
| 9600 | 1811 | - | 6473 (0.674) | (0, 1) | 4469 | (0.035, 0.674) | 4469 |
| 12000 | 2265 | - | 6441 (0.537) | (0, 1) | 2119 | (0.324, 0.537) | 2739 |
| 14400 | 2719 | 879 (0.061) | 4870 (0.338) | (1, 1) both | 382 / 1191 | (0.474, 0.088) / (0.417, 0.421) | 1494 / 2367 |
| 16800 | 3172 | 1837 (0.109) | 10837 (0.645) | (0, 1) both | 86 / 6240 | (0.495, 0.109) / (0.129, 0.645) | 1339 / 6269 |

The tracer follows F_a = F_b while U* = min(F_a, F_b) within one row of the line, and stops after 3 failing columns.
Past 9 of the 10 ends the cells keep the defect piece's Hessian (73-100%), so those lines end (or turn, or meet other
lines) inside P0 / Y0, not at a piece boundary or cusp. At W = 9600 (0%) the line runs to the end of P0 near the left
wall (xi = 0.035), far from any gasket cusp.
* [measured] The free integer MY of L16 is set by Ford-level defect lines.
* [open] Their endpoints, possibly junctions with further P0/Y0 defect lines, are not explained here.

### 6.5 Status labels

* [cert]: half-integer contacts (5331/5331); the exact (beta, gamma) extraction (rational, integer arithmetic).
* [measured]:
  * the gap law (98.7% gen 1 -> 36% gen 4 with the nearest parent formula);
  * all R2 counts, collinearity and step sizes;
  * kink-endpoint classes;
  * coupling runs;
  * centre-column lines.
* [proved]: kinks are the lines F_a = F_b (given L15 law 4: same Hessian and pattern, so F_a - F_b is affine) and
  three kinks meet at the common zero of three affine functions. So given the sub-patch formulas, kink geometry
  needs no further data.
* [open]:
  * a rule for the one residual integer per sub-patch;
  * the 69% of sub-patches with < 2 proper cusps;
  * the origin of the P0/Y0 defect lines that set MY.

Reproduce: `python3 twocusp.py W a b side 4` for all widths/gaps, then `twocusp_rule.py` (writes the full summary,
compacted in the commit), `twocusp_step.py`; `kinks.py W a b side 4` + `kinksummary.py`; `coupling.py W a b side
parentpath rc`; `centre.py W ...` then `centre_end.py`. Logs in `logs/`.
