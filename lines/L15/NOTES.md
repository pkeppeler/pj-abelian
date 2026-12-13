# L15: exact patch structure of the sandpile identity (patterns, integer data, defect lines)

Branch `claude/line-L15-patches`. Labels: **[proved]** argument given here; **[certified]** exact integer/rational
computation on verified identities (no floating point in the decision); **[measured]** numerical or statistical;
**[conjecture]**. "U" is the exact potential U* of a verified identity (Lap U = e, U = 0 off the grid), recovered from
the stored quarter identity by an exact Poisson solve plus rounding and checked by `lap_quarter(U) == e` (`common.py`).

## SUMMARY (milestone 1: segmentation and pattern identification; later milestones are appended below)

* **Segmentation** (`segment.py`) [certified per patch]. A patch is a maximal 4-connected region on which
  U = Q + p exactly, Q a quadratic with rational coefficients and p periodic. Cells are tested exactly (integer
  arithmetic). At W = 4800: 564 patches, 78.4% of the quarter (80.2% counting the mirrored margin); all widths so far
  give 75.7-78.3% coverage of the quarter (W = 3001..6000; the rest of the grid: patch boundaries, defect creases,
  small pieces below the seed size ~40 cells, and the fractal residue).
* **Period lattice = LPS's L_C** [certified, all 5371 patches at 10 widths]: the period lattice found from the data
  equals {v in Z^2 : A v in Z^2} (LPS Thm 1.2, eq. 1.4) for every patch.
* **Classes of Hessians** (circle of A = (a, b, c): centre (a - b, 2c), radius a + b - 2; `packing.py` generates the band
  packing exactly):
  - circle points of the band packing: 4737 patches, 54.0M quarter cells (88% of patched cells);
  - the band (2, 0, 0): 7.2M; tangency points (radius 0, trace 2): 418 patches, 0.9M;
  - "other" (radius < 0, or a circle not in the packing, e.g. (29/28, 83/84, -17/28)): 206 patches, 0.33M (0.5%), all
    small (< 8k cells). These are periodic integer patterns below the peaks of LPS's Gamma.
* **det(lattice) = curvature** for every circle-point patch [certified]. 
* **One pattern per Hessian** [certified on 10 widths]: for every circle-point Hessian, all its patches, at all widths,
  carry the same Laplacian pattern up to translation (656 Hessians; patterns also agree under c -> c + 1, which adds an
  integer xy term). Exceptions: 6 patches at tangency-point Hessians (trace 2), where two different periodic patterns
  occur with the same Hessian (not a contradiction: LPS's uniqueness is for peaks).
* **Identification with LPS's odometers** (`lps_match.py`) [certified]: LPS's two explicit families were implemented
  from the paper's statements (Lemma 4.1, the Ford circles C_pq by the parent recursion; Lemma 4.6, the diamond circles
  C_k). For every observed Hessian that is a Ford or diamond circle up to a lattice symmetry (54-84 Hessians per width,
  all large patches), the observed Laplacian pattern equals LPS's exactly, after a signed permutation of axes and a
  translation: 725/725 tests over 10 widths, 0 failures. The other circle Hessians (general Apollonian circles) are not
  compared yet. LPS's general construction (sec. 5) is not implemented.
* **The coset of the linear part is fixed by the Hessian** [certified, 127 Hessians x 9 widths]: beta mod M_A,
  M_A = Z^2 + A Z^2, is the same for every patch with Hessian A. So the integer data of a patch is: one point of a fixed
  coset of the lattice M_A (det M_A = 1/curvature), plus the constant. The phase of the periodic pattern is
  determined by beta mod Z^2 (the map t -> A t mod Z^2 is injective on Z^2/L_C).

## SUMMARY, milestone 2: the integer data (widths 3001..6601, 12 widths)

* **Negative: no rounding of the scaled continuum reproduces the integer data** [measured, `integer_data.py`,
  `rule_r2.py`]. Over 2458 (width, sub-piece) cases of Ford/wall pieces with >= 2000 quarter cells:
  - R0 (beta = coset point nearest to L g) is right for 4.1% of sub-pieces (12.9% of their cells);
  - R1 (nearest to L g + c_piece, c fitted on the other widths) is right for 20.6% (32.8% of cells).
  beta - L g wanders over about one lattice unit with W, also between the consecutive widths 4800..4804. Contact
  points miss L z_cont by 1-4 cells (median about 1.2, max about 10). Floor, nearest and per-piece offsets are all
  covered by R1's fitted-offset family; parity and coset conditions are automatic (next item). None works.
* **Exact local laws that the integer data DO satisfy** [certified unless noted]:
  1. *Coset law*: beta mod M_A (M_A = Z^2 + A Z^2) depends only on the Hessian (127 Hessians x 9 widths).
  2. *Half-integer contacts*: for adjacent patches with different Hessians, the critical point z of Q_i - Q_j lies in
     (1/2 Z)^2 in 9862/9884 cases (12 widths; the 22 exceptions are small patches with large curvature). Hence
     beta_j = beta_i + (A_i - A_j) z exactly: linear parts propagate through the contact graph.
  3. *Gap law* [measured, exact rationals]: with p normalised to mean 0, the contact gap (Q_i - Q_j)(z) is a function of the ordered Hessian
     pair. 9377/9414 contacts take the modal value of their pair. Mod 1, the gap is single-valued in 1139/1142 pairs
     that occur more than once, e.g. -3/16, -41/144, -8/27, 0. So gamma_j is fixed by gamma_i, beta_i and z.
  4. *Wall law*: every wall-type patch (U_YY = 2 at the top wall, U_XX = 2 at the left) that reaches the boundary
     row/column has min F = 0 exactly on the sink line (529/529, W = 4800..4804). This is the discrete integer wall law
     of L10 Thm 3. It is partly forced by U = 0 on the sink.
  Consequence: given the Hessians (the packing) and the band's exact data (beta = (-L, 0), gamma = 0), **all integer data
  are determined by the contact points z_ij in (1/2 Z)^2** (plus the rare integer ambiguity in the gap law). The
  finite-W information is exactly "which half-integer point is the contact".
* **The W-dependence is dominated by one global mode slaved to the cap** [measured, `corrector.py`]. Write
  U = L^2 u(x/L) + L phi_W(x/L). At 23 fixed continuum points in large pieces, phi_W = 0.02..0.3 (an O(L) value offset,
  i.e. O(1) slopes). Its W-to-W fluctuation is 84% one mode. That mode matches the vertical rescaling mode
  psi = -eta u_eta of the continuum (cosine 0.989; it vanishes on the band, as the exact band requires). Its amplitude
  eps_W correlates with the cap offset cap - h L at r = 0.89 (0.94 with the joint fit of `rule_r2.py`). So, at the level of integer data, the finite grid is
  "continuum + a W-independent O(1) corrector field + one global vertical-rescaling mode set by the cap". The cap is L16's
  quantity.
* **Rule R3** [measured, leave-one-width-out]: beta = coset point nearest to L g + d(xi) + eps_W grad psi(xi). Here d(xi)
  is the corrected dbeta of the nearest sub-piece of the same piece at another width, and eps_W comes from the cap
  through a linear fit on the other widths. R3 gets beta exactly right for 46.7% of sub-pieces and 77.7% of their cells (vs
  20.6% / 32.8% for R1). It is a good model, not an exact rule. It uses data from other widths and does not predict
  gamma, which needs the value field to O(1/L) relative precision, i.e. the exact contact points.

Results for milestones 3-4 so far:
* **Defect lines: sub-pieces combine by min, and the crease is a local least fill** [certified, 7 widths]. Adjacent
  same-Hessian patches (sub-pieces) i, j have beta_j - beta_i in M_A (always). U = min(F_i, F_j) away from a one-cell
  crease along {F_i = F_j}, a line perpendicular to beta_j - beta_i. Take the strip between them (cut back near the line
  ends, where a third piece enters, until the outer boundary carries U = min(F_i, F_j) exactly). On that strip, the least
  integer function with Lap <= 3 and boundary data min(F_i, F_j) (`localsolve.py`) equals U at every cell:
  W = 3001, 4800, 4801, 4802, 4803, 4804, 6000: 1646/1646 pairs, 1,935,721/1,935,721 strip cells, 12,254 crease cells
  where U < min(F_i, F_j). The principle is [proved]: U* is the least admissible function, so on any region it is the
  least admissible function with its own boundary values. The [certified] content is that min(F_i, F_j) carries the
  correct boundary values.
* Between patches with different Hessians, min(F_i, F_j) is the right boundary data only on 24% of the strip (W = 4800).
  Where it is, the fill is again exact (964/964 pairs). A full rule for those boundaries is open.

## 1. Data and conventions

* Identities: `lines/L1/data/*.q.2bit.xz` (verified quarter identities, H = round(1.5 W)). Quarter = rows 0..Hq-1,
  cols 0..Wq-1 of the top-left; X = col + 1, Y = row + 1; L = W + 1; continuum xi = X/L, eta = Y/L, u = U/L^2.
* A = (a, b, c) means U_XX = a, U_YY = b, U_XY = c (forward mixed difference). LPS's normalisation (Delta g <= 1) is
  g = U - (X(X-1) + Y(Y-1))/2, Hessian A - I. Circle of A: centre (a - b, 2c), radius a + b - 2 (LPS eq. 1.3 shifted).
* Patch integer data: Q(X, Y) = (a X^2 + 2c XY + b Y^2)/2 + beta . (X, Y) + gamma, p of mean zero on the lattice.

## 2. Segmentation method (`segment.py`)

1. Second differences d = (dxx, dyy, dxy). For each cell, the shortest v1 and shortest independent v2 with
   d(y + v) = d(y) on a 9 x 9 window (|v|_inf <= 12). In 2D these successive minima form a basis; canonical HNF.
2. Seeds: components of equal (HNF, d-sums over the HNF box) = (lattice, Hessian).
3. Exact data at a seed: D_v U is affine for v in the lattice with slope A v, which gives A; beta from
   U(x + v) - U(x) = x.A v + v.A v/2 + beta.v; p from one fundamental domain.
4. Region growth: the 4-connected component of {cells where U = F and also at the 4 neighbours} containing the seed,
   plus its 4-neighbours with U = F. Grown until it stops. Patches overlap only on lines where two F's agree.
Limitations: periods with |v|_inf > 12 are missed (patches with curvature >~ 150, all small); seeds need ~40 cells.

## 3. Pattern identification (`patterns.py`, `lps_match.py`, `packing.py`)

* LPS statements used, from the arXiv v4 text: Thm 1.2 (L_C, maximality), Lemma 4.1 (Ford recursion: frame values
  ceil(p x1 x2/q) on [0,q]^2 \ [2,q-2]^2, four parent-copy rules on E1..E4, three lattice rules), Lemma 4.5/4.6 (diamond
  circles: tile T_k = {max(|x1|, |x2-k|, |x1| + |x2-k| - 1) <= k}, Laplacian 1 on T_k \ T'_k and
  (-1)^(x1+x2) - 1{x1=0} on T'_k).
* The Ford construction is run exactly (all five prescriptions on [0, q]^2 are checked for consistency, as in LPS's
  proof); its Laplacian on a period box is compared with the observed e - 2 under the 8 signed permutations M with
  M^T A_LPS M = A - I and all translations.
* An earlier "torus maximality" test was dropped: LPS's maximality clause concerns infinite connected X, and a periodic
  X can be disconnected, so the torus test is not equivalent.
