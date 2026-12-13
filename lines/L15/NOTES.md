# L15: exact patch structure of the sandpile identity (patterns, integer data, defect lines)

Branch `claude/line-L15-patches`. Labels: **[proved]** argument given here; **[certified]** exact integer/rational
computation on verified identities (no floating point in the decision); **[measured]** numerical or statistical;
**[conjecture]**. "U" is the exact potential U* of a verified identity (Lap U = e, U = 0 off the grid), recovered from
the stored quarter identity by an exact Poisson solve plus rounding and checked by `lap_quarter(U) == e` (`common.py`).

## FINAL SUMMARY (milestone 3). Data: 19 verified widths, W = 3001..16800 (incl. 4800..4804, 9600, 16800)

**What is exact (cell for cell on the 19 widths analysed), or exact up to the stated exceptions.**
1. *Patches* [certified per patch]. 76-78% of the quarter is covered by patches. A patch is a maximal region on which
   U* = Q + p exactly: Q a rational quadratic, p periodic. Each patch is described by its Hessian A (a point of
   the band packing), LPS's periodic pattern for A, and its integer data (beta, gamma). Cells inside patches of >= s
   quarter cells, as a fraction of the quarter: 0.76-0.78 (s = 100), 0.75-0.78 (1e3), 0.55-0.73 (1e4),
   0.26-0.57 (1e5); table in sec. 7.
2. *Patterns = LPS* [certified]. For circle-point Hessians, the period lattice is LPS's L_C = {v : A v in Z^2} and
   det = curvature. There is one pattern per Hessian over all widths. For every Ford and diamond circle the pattern
   equals LPS's odometer Laplacian (Lemmas 4.1, 4.6, implemented here): 1849/1849 tests over 19 widths. General
   Apollonian circles are not compared, since LPS sec. 5 is not implemented. Patterns with periods beyond 12 cells
   are not segmented (selection limit of the scan).
3. *Integer-data laws*:
   - [certified] coset law: beta mod (Z^2 + A Z^2) depends only on A (283 Hessians, 19 widths);
   - [certified] contacts between different-Hessian neighbours lie in (1/2 Z)^2: 22103/22134 (19 widths);
   - [measured, exact rationals] gap law: the contact gap is a function of the Hessian pair, 21117/21189 contacts.
   Hence all integer data follow from the band's exact data (beta = (-L, 0), gamma = 0) and the contact points, up to
   the 0.3% of contacts that break the gap law (they differ by an integer) and the 0.1% non-half-integer contacts.
4. *Defect lines* [certified, 14 widths]. A defect line is a boundary between sub-pieces with the same Hessian.
   - U = min(F_i, F_j) off a one-cell crease along F_i = F_j, perpendicular to beta_j - beta_i (which lies in M_A).
   - The crease is the least Lap<=3 fill of min(F_i, F_j). Every pair whose strip could be cut back to exact
     boundary data is reproduced at every cell: 6074/6074 pairs, 9.70M strip cells, 110k crease cells. 5 pairs at W = 16800
     could not be cut back within the iteration limit (14 wrong cells); 1 pair at 10800 was skipped (a patch function
     with a defective periodic part).
   - The jump beta_j - beta_i is a shortest vector of M_A in 26% of cases (2001/7584), and a short vector otherwise
     (|.|^2 / min^2 = 4, 2, 5/4, ...).

**What is NOT exact: the rule fixing the integer data at finite W.** No rounding of the scaled continuum works
[measured, 5531 (W, sub-piece) cases, 19 widths]:
* nearest coset point to L g: 3.4% of sub-pieces (20% of cells);
* plus a per-piece offset fitted on the other widths: 21% (44% of cells);
* contact points sit 1-4 cells (max about 10) from L x the continuum contacts, irregularly in W, including W = 4800..4804.
The best model found (R3) takes the local O(1) corrector from neighbouring widths plus one global mode. It gets beta
right for 37% of sub-pieces and 73% of their cells, but it does not predict gamma. So **0% of cells are predicted
exactly from the continuum alone.**

**Structure of the finite-W deviation** [measured]. U = L^2 u(x/L) + L phi_W(x/L) with phi_W = 0.02..0.3, so
beta - L g = O(1). The W-to-W variation of phi_W is 79% one mode, the vertical rescaling mode psi = -eta u_eta
(cosine 0.993 over 19 widths; it vanishes on the exact band). Its amplitude tracks the cap offset cap - hL with slope about 1 once a
slow W-trend is allowed (R^2 = 0.68; cap alone R^2 = 0.34 over 16 widths, 0.80 over the first 12). So the finite-W
integer data are roughly "continuum + W-independent O(1) corrector field + one global mode tied to the cap + O(1)
lattice noise". The O(1) noise is what decides each contact point.

**Bottom line for "exact grid from equations".**
* Given the Hessians (packing), LPS patterns, and one half-integer contact point per contact, everything inside patches
  and along defect lines is determined exactly (laws 1-4).
* The contact points are the irreducible finite-W unknowns: about 2 integers per patch, about 1200 patches at W = 9600 and 1850 at 16800.
  Nothing tested predicts them from the continuum.
* The remaining 22-23% of cells are not described: a boundary layer within 3 cells of patches (5.6% at 4800, 2.8% at
  16800) and gap regions (16% at 4800, 20% at 16800), mostly aperiodic fractal residue (L18's lane).

## SUMMARY (milestone 1: segmentation and pattern identification)

* **Segmentation** (`segment.py`) [certified per patch]. A patch is a maximal 4-connected region on which
  U = Q + p exactly, Q a quadratic with rational coefficients and p periodic. Cells are tested exactly (integer
  arithmetic). At W = 4800: 564 patches, 78.4% of the quarter (an earlier 80.2% summed cells per patch and double-counted shared
  boundary lines); all widths so far give 75.7-78.4% coverage of the quarter (W = 3001..6000; the rest of the grid: patch boundaries, defect creases,
  small pieces below the seed size ~40 cells, and the fractal residue).
* **Period lattice = LPS's L_C** [certified, all 5371 patches at 10 widths]: the period lattice found from the data
  equals {v in Z^2 : A v in Z^2} (LPS Thm 1.2, eq. 1.4) for every patch.
* **Classes of Hessians** (circle of A = (a, b, c): centre (a - b, 2c), radius a + b - 2; `packing.py` generates the band
  packing exactly):
  - circle points of the band packing: 4737 patches, 54.0M quarter cells (88% of patched cells);
  - the band (2, 0, 0): 7.2M; tangency points (radius 0, trace 2): 418 patches, 0.9M;
  - "other" (radius < 0, or a circle not in the packing, e.g. (29/28, 83/84, -17/28)): 206 patches, 0.33M (0.5%), all
    small (< 8k cells).
  - [19 widths, 15505 patches] circle 13396 patches / 291.8M quarter cells (86.7%), band 39.0M (11.6%),
    points 1590 / 4.9M (1.5%), other 500 / 0.9M (0.3%). Non-unique patterns: 27 patches, all at tangency points. The
    3 lattice mismatches (period lattice of index 2 in {Av in Z^2}) are all non-circle patches. These are periodic integer patterns below the peaks of LPS's Gamma.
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

## SUMMARY, milestone 2: the integer data (widths 3001..6601, 12 widths; numbers superseded by the final summary where they differ)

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

## 4. Integer data: laws and rounding tests (`integer_data.py`, `contacts.py`, `walllaw.py`, `rule_r2.py`)

* Coset law [certified]: beta mod M_A is the same for every patch with Hessian A (283 Hessians, 19 widths, 0
  exceptions). M_A = Z^2 + A Z^2 has det 1/curvature. The phase of the LPS pattern is beta mod Z^2.
* Contacts [certified per contact]: for adjacent patches with det(A_i - A_j) != 0, z = critical point of Q_i - Q_j.
  In 22134 cases (19 widths) z lies within 3 cells of both patches. Of these, 22103 have z in (1/2 Z)^2: fractional
  parts (1/2, 0) 8613, (0, 0) 7374, (0, 1/2) 5744, (1/2, 1/2) 372. The 31 exceptions have other fractional parts
  (1/6, 4/5, 3/5, 3/4, ...) and were not investigated. A_i - A_j is indefinite in all but one case, as for tangent circles.
* Gap law [measured; the values are exact rationals]: gap = (Q_i - Q_j)(z) with mean-zero p. 2107 ordered Hessian
  pairs occur more than once; 2046 have a single gap value and 2101 a single value mod 1. 21117/21189 contacts take
  the modal value of their pair. Common values: -3/16, -41/144, 0, -8/27, -47/432, -25/64. No closed form for the gap
  in terms of the two LPS patterns has been derived yet; that would turn the law into a theorem.
* Wall law [certified, W = 4800..4804]: wall-type patches that reach the boundary row/column have min F = 0 on the
  sink line (529/529).
* Rounding tests (sub-pieces >= 2000 quarter cells; scored on every sub-piece; leave-one-width-out wherever a fit is
  used; 19 widths, 5531 sub-pieces):

  | rule | beta exact (sub-pieces) | cell-weighted |
  |---|---|---|
  | R0: coset point nearest to L g | 3.4% | 19.7% |
  | R1: nearest to L g + c_piece | 20.8% | 43.5% |
  | R2: R1 with c_piece + eps_W grad psi (eps_W from the cap) | 19.3% | 29.3% |
  | R3: nearest to L g + local dbeta of the nearest same-piece sub-piece at another width + eps_W grad psi | 37.2% | 72.6% |
  | R3': R3 without the eps term | 33.4% | 74.5% |

  None reaches 100%; gamma is not predicted by any of them. Contact points are 1-4 cells (median ~1.2, max ~10)
  from L z_cont (`contact_cont.py`, W = 4800..4804).

## 5. The first-order corrector (`corrector.py`)

* phi_W(xi) = (U(x) - L^2 u(x/L))/L at 21-23 fixed continuum points inside large Ford/wall patches (the continuum piece
  with the patch's Hessian, L10 closed forms). Values 0.02 (near the left wall) to 0.3 (P_{-1/2}, P_{-1/3}): the
  discrete U* lies above L^2 u by up to 0.3 L.
* SVD of the W-deviations (19 widths): first mode 79.4% of the variance. Its direction has cosine 0.993 with
  psi = -eta u_eta, the first-order effect of a vertical rescaling of the continuum. The alternatives score lower:
  -xi u_xi 0.84, the full scale mode 0.91, a vertical shift 0.78. psi vanishes on the band, consistent with the band
  being exact at every W.
* Amplitude: corr(eps_W, cap - hL) = 0.89 on the first 12 widths, 0.58 on 16 widths, 0.66 in the joint fit of
  `rule_r2.py` (18 widths). With a linear W-trend, eps_W = 0.94 (cap - hL) - 1.38 W/10^4 + 0.40, R^2 = 0.68 (16
  widths). Reading: about one unit of vertical-mode amplitude per cell of cap offset, plus a slow drift that the
  "W-independent corrector" assumption does not capture. [measured; no derivation]

## 6. Defect lines (`defects.py`, `defect_fill.py`, `localsolve.py`, `jumps.py`)

* Locality principle [proved]. U* is the least integer function with Lap U <= 3 and U = 0 off the grid. For any finite
  region R, take w the least such function on R with w = U* outside R. Then min(U*, w) is admissible (lowering values
  only lowers the neighbours' Laplacians), so U*|R = w. `localsolve.least_fill` computes w = m - v, with v the largest
  integer function vanishing off R and satisfying 4 v(x) <= sum v(y) + 3 - Lap m(x), by monotone iteration from above.
* Defect-line law [certified]. For adjacent same-Hessian patches (sub-pieces) i, j: beta_j - beta_i lies in M_A in
  every case. On the strip between them, U = min(F_i, F_j) except on crease cells along F_i = F_j, where U is lower
  (by 1 on every other cell of the line in the cases inspected by eye; up to several units elsewhere). The least fill of min(F_i, F_j) reproduces the strip
  exactly at 14 widths:

  | W | pairs | strip cells | crease cells (U < min) |
  |---|---|---|---|
  | 3001 | 138 | 135,987 | 376 |
  | 4800 | 248 | 285,287 | 1,320 |
  | 4801 | 230 | 311,116 | 778 |
  | 4802 | 226 | 264,671 | 1,278 |
  | 4803 | 260 | 338,290 | 939 |
  | 4804 | 214 | 244,036 | 1,028 |
  | 6000 | 330 | 356,334 | 6,535 |
  | 7801 | 347 | 465,363 | 11,735 |
  | 8400 | 492 | 644,894 | 6,653 |
  | 9001 | 461 | 717,708 | 8,129 |
  | 9600 | 613 | 926,558 | 15,146 |
  | 10800 | 663 (+1 skipped) | 1,294,453 | 6,211 |
  | 12000 | 786 | 1,235,750 | 13,056 |
  | 16800 | 1066 of 1071 (5 not cut back; 14 wrong cells there) | 2,484,011 of 2,484,025 | 37,151 |

  The strip is cut back near the ends of each line (where a third piece enters) until min(F_i, F_j) is exact on its
  outer boundary; about 85% of the raw strip remains.
* Geometry. The crease lies on {F_i = F_j} = {dbeta.x + dgamma + dp(x) = 0}, a lattice line perpendicular to dbeta,
  one cell wide since |dp| is bounded. Its position is set by dgamma, which is part of the unpredicted integer data.
  The jump dbeta is a shortest vector of M_A in 2001/7584 pairs (19 widths), otherwise |dbeta|^2/min^2 in
  {4, 2, 5/4, 10/9, 13/9, 17/16, 25/16, 5, ...}.
* Continuum reading [conjecture]. Sub-pieces exist because the ideal slope L g + grad phi(x) varies across a continuum
  piece by more than one M_A step. Defect lines sit where its rounding to the coset changes. This is consistent with R3's
  gain from local data, but it is not exact.
* Boundaries between different Hessians: min(F_i, F_j) is the right boundary data on only 24% of the raw strip
  (W = 4800). Where it is, the least fill is exact (964/964 pairs), but that is the easy part. No rule for these
  boundaries yet.

## 7. Task 4: cells described / predicted, as a function of W and s (`task4.py`, `failures.py`; `results/task4.csv`)

E = fraction of the quarter in patches with >= s quarter cells (exact given each patch's integer data; includes the
band). E+D adds the certified crease cells (+0.0001 to +0.0005; in `results/task4.csv`; n/a at 16800, where the
defect JSON was lost to a broken pipe). R3 = cells of patches whose beta R3 predicts (band counted as predicted).
Cells predicted exactly from the continuum alone: 0, since gamma is never predicted.

| W | E (s=1e2) | E (1e3) | E (1e4) | E (1e5) | R3 beta-right (s=1e3) |
|---|---|---|---|---|---|
| 3001 | 0.757 | 0.749 | 0.548 | 0.263 | 0.473 |
| 3600 | 0.763 | 0.759 | 0.563 | 0.301 | 0.495 |
| 4201 | 0.762 | 0.759 | 0.586 | 0.335 | 0.481 |
| 4800 | 0.784 | 0.782 | 0.626 | 0.427 | 0.503 |
| 4801 | 0.779 | 0.777 | 0.631 | 0.357 | 0.428 |
| 4802 | 0.778 | 0.774 | 0.640 | 0.422 | 0.522 |
| 4803 | 0.783 | 0.779 | 0.644 | 0.378 | 0.491 |
| 4804 | 0.783 | 0.779 | 0.641 | 0.419 | 0.496 |
| 5000 | 0.776 | 0.772 | 0.611 | 0.422 | 0.554 |
| 5401 | 0.775 | 0.772 | 0.610 | 0.440 | 0.509 |
| 6000 | 0.776 | 0.774 | 0.630 | 0.455 | 0.495 |
| 6601 | 0.778 | 0.776 | 0.674 | 0.440 | 0.467 |
| 7801 | 0.779 | 0.778 | 0.661 | 0.488 | 0.506 |
| 8400 | 0.777 | 0.776 | 0.680 | 0.496 | 0.494 |
| 9001 | 0.775 | 0.774 | 0.698 | 0.493 | 0.518 |
| 9600 | 0.773 | 0.772 | 0.692 | 0.528 | 0.295 |
| 10800 | 0.772 | 0.771 | 0.698 | 0.555 | 0.523 |
| 12000 | 0.772 | 0.771 | 0.705 | 0.565 | 0.521 |
| 16800 | 0.772 | 0.772 | 0.733 | 0.573 | 0.398 |

E is a union: cells on a line where two patch functions agree are counted once. The per-patch sums overcount
by about 2% (e.g. 0.802 vs 0.784 at W = 4800).

Failures (cells not in any patch with >= 1000 cells), W = 4800 / 7801 / 16800, by Chebyshev distance to the nearest
covered cell: d = 1: 2.3% / 2.0% / 1.2% (patch boundaries and creases); d = 2-3: 3.3% / 2.6% / 1.6%;
d = 4-10: 8.0% / 6.5% / 4.3%; d > 10: 8.2% / 11.1% / 15.7%. The total stays at 22-23%; with W the uncovered cells
shift from the boundary layer into bulk gap regions (up to 237k cells at 16800, e.g. eta 0.375-0.442, xi 0.389-0.443). The largest gap regions are 26k (W = 4800) to 80k (W = 7801) cells, e.g. at 4800
eta 0.357-0.401, xi 0.361-0.405. A wider scan (periods up to 30, 21 x 21 windows) finds only 23% of such a region
doubly periodic, so the gaps are mostly aperiodic fractal residue (L18), not patterns missed by the |v| <= 12 limit.
The R3 failures can be listed per sub-piece with `task4.r3_hits`. 9600 is the worst width (R3 share 0.38), and 16800
is next (0.52). The 9600 misses include the large Wtop[-1/2], Wleft[-1/3] and Wleft[-2/3] sub-pieces (> 100k cells each).

## 8. Scripts and result files

* `common.py` (load quarter identity + exact U), `segment.py` (segmentation), `summarize.py` (results/patches.csv.gz:
  every patch >= 1000 cells at every width, exact A, lattice, beta, gamma, bounding box), `inspect_patches.py`.
* `packing.py` (exact band packing, Hessian classes), `patterns.py` (results/patterns.json.gz: catalogue of canonical
  patterns), `lps_match.py` (results/lps_match_W.json).
* `continuum.py` (L10 closed-form pieces by Hessian), `integer_data.py` (results/integer_data.csv.gz), `rule_r2.py`,
  `corrector.py`, `contacts.py` (results/contacts.csv.gz), `walllaw.py`.
* `localsolve.py`, `defects.py`, `defect_fill.py` (results/defect_fill_W*.json), `jumps.py`.
* `task4.py` (results/task4.csv), `failures.py`.
Runtime: segmentation 10 s (W = 4800, lattice scan cached) to about 13 min (W = 12000, including the 10-min lattice
scan). The first W = 16800 attempt ran out of memory (15 GB box, run alongside others); dtypes were narrowed.

## 9. W = 16800

* Segmentation: 1851 patches, 77.25% of the quarter (lattice scan 26 min; seeding + growth 4 min after the memory
  diet).
* LPS: 172/172 Ford/diamond Hessians match. Contacts, gap law and coset law hold as in the totals above (they include
  16800).
* Defect lines: 1071 adjacent same-Hessian pairs. 1066 cut back to exact boundary data are reproduced exactly; 37,151
  crease cells.
* E (s = 1e3) = 0.772. R3 gets beta right on 52% of the covered cells, below the 0.62-0.72 typical of other widths.
  Fewer nearby widths are available for the local corrector, since the nearest is 12000.

## 10. Open items

* Derive the gap law from the two LPS patterns. Then the integer data are provably equivalent to the set of contact
  points.
* A rule for the contact points: they are the finite-W unknowns. The data say the rule is not a rounding of the scaled
  continuum. It involves at least one global degree of freedom (the vertical mode, tied to the cap; L16) and an O(1)
  local field.
* Boundaries between different Hessians (4-5% of cells): characterise U there.
* LPS sec. 5 (general Apollonian circles): implement and compare the remaining circle patterns.

## 11. Follow-up tests from the literature (orchestrator requests after the final report; `lit_tests.py`, `recurrence.py`)

Widths 4800..4804 and 9600 for T1-T3; 4800 and 9600 for T4.
* **T1, DSC eq. (3) (rank-one jumps at straight interfaces)** [measured]. Of the adjacent different-Hessian pairs with
  >= 20 boundary edges, 540 have rank(A_i - A_j) = 1 and 3431 rank 2. For rank 1, the boundary's principal direction lies
  within 5 deg of ker(A_i - A_j) in 345/540, but only 55/540 boundaries are straight to within one cell. Rank-2 pairs
  meet at the half-integer contact points of sec. 4. So rank one goes with interface orientation, but straight
  interfaces are the exception at these widths. The junction balancing test was not done.
* **T2, strings vs multi-strings** [certified]: dbeta of adjacent sub-pieces is primitive in M_A in 1508/1724 pairs
  and exactly twice a primitive vector in 216 (no higher multiples). Crease width vs multiplicity was not measured.
* **T3, CPS kink direction** [certified]: the measured crease lies within 5 deg of the line perpendicular to dbeta in
  1721/1724 pairs. That direction is rational, so its primitive vector k of L_A always exists. It is the primitive Z^2
  vector itself in 1222/1724 cases, otherwise m times it with m = 2..16. Note the CPS statement about the *minimal* period
  lattice: our lattices are minimal by construction (successive minima of the observed periods), and they equal L_C
  for circle Hessians.
* **T4, recurrence of the periodic extension (Bou-Rabee p.5)** [certified per box]: tile the pattern on N x N boxes
  with sink boundary (N = 150, 300) and run the burning test.
  - recurrent: circle 30/30 (controls), band 1/1, tangency points 144/145;
  - "other" Hessians: 41/51 NOT recurrent.
  So most "other" patches are not self-sustaining patterns: they exist only inside their surroundings, consistent
  with Bou-Rabee's statement that recurrent periodic-growth functions have A on the boundary of Gamma. Examples:
  (0, 287/144, -19/12), (0, 241/121, -19/11), (23/13, 35/156, -15/26).
* **L16's centre-column target**: the rules here give the defect rows on the axis only *given* the P0/Y0 sub-pieces'
  integer data (beta, gamma). Those are exactly the unpredicted contact-point data, so this line does not deliver c(W).
  The defect-fill law does say that, given the two neighbouring sub-pieces, the crease cells on the axis follow exactly.
