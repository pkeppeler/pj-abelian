# L29 piece data (format)

`w600_pieces.json`, `w600_owner.npz`: written by `python emit.py 600`. The source is the least solution of the
non-oracle piece system at W = 600, H = 900. Domains are the continuum piece regions eroded by delta = 3 cells. The
window is K = 2 lattice units around the continuum slope. The system is solved from the proved lower bound u_R. The
result equals the brute-force identity on every quarter cell [cert].

Coordinates: quarter = rows 0..449, cols 0..299 of the 600 x 900 grid (top-left; the grid is reflection-symmetric).
X = col + 1, Y = row + 1, L = W + 1. U <= 0 convention, U = 0 on the sink, Lap U = e.

`meta` keys:
- `c_last_nonband_row_Y`: the last row Y where U* differs from the band X(X - L). Rows Y <= c form the half-strip
  part, U* = X(X - L) + v_inf (Lean band_row_iff, H >= 2c + 3).
- `cells_owned_by_records`: cells reproduced by a record.
- `cells_free_only`: cells outside every piece domain. These are the residue and boundary bands, computed cell by
  cell by the same least solution.

`pieces`: one record per piece version that owns at least one cell. Fields:
- `A`: [a, b, c] with U_XX = a, U_YY = b, U_XY = c (forward mixed difference).
- `circle_radius`, `circle_centre`: the Hessian's circle in L15's convention (radius a + b - 2, centre (a - b, 2c)).
- `lattice_hnf`: (a, b, d), the period lattice in (dy, dx) HNF.
- `beta`, `gamma`: exact rationals. On its owned cells
  U*(X, Y) = a X^2/2 + c X Y + b Y^2/2 + beta . (X, Y) + gamma + p[residue(row, col)].
- `p`: the periodic part, mean 0, keyed "i,j" with residue(r, c) = (r mod a, (c - k b) mod d), k = (r - (r mod a))/a.
  This is the same as lines/L15/segment.py.
- `cells_attained`: cells where this version attains the least solution.
- `cells_owned`: cells assigned to it. Each cell goes to the attaining version with the most attained cells.
- `bbox_rowcol`: bounding box of the owned cells.
- `continuum_piece`: the continuum quadratic whose region gave the domain, (a, b, c, gx, geta, r0) in continuum units
  (L14/L6 l10core convention).

`w600_owner.npz`: array `owner` (450 x 300, int16), the record id owning each cell, or -1.
Several records can share a Hessian. Those are sub-patches of one piece, separated by kink lines where their
formulas tie.

## w{W}_patches.json, w{W}_patch_owner.npz (`python emit_seg.py W`)

These are TRUE patch data read off U* by segmentation (L15's algorithm). They are not outputs of the piece system.
Every patch the segmentation finds is included, however small, but the segmentation itself only finds patches with
seeds of at least 40 cells and periods of at most 12. Only owned cells are listed: a cell goes to the first, i.e.
largest, patch whose formula holds there.
- Fields: as in w600_pieces.json, without `cells_attained` and `continuum_piece`.
- Every owned cell is checked against U* in exact integers.
- Owner map: -1 where no patch formula holds (residue, creases, small or long-period pieces).
- W = 3001 (L1 identity, H = 4502): 315 records, 2555884 of 3378751 quarter cells owned, c_last_nonband_row_Y = 2045.
- W = 4800 (L1 identity, H = 7200): 563 records, 6776582 of 8640000 quarter cells owned, c_last_nonband_row_Y = 3271.
- W = 7801 (L1 identity, H = 11702): 939 records, 17778402 of 22824751 quarter cells owned, c_last_nonband_row_Y = 5316. This is the patch set behind the 7801 catalogue (gen_catalog, gencat).
