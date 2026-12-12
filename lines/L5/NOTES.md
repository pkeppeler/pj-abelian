# L5 notes: square regime and the pillar

Running log, newest at the bottom. M = measured, D = derived (argument given), C = conjectured.
Coordinates: X = x + 1, Y = y + 1 (cell distance from the left / top sink line), W1 = W + 1, H1 = H + 1,
xi = X / W1, eta = Y / W1, u = U / W1^2, ec = H1 / (2 W1) (centre row, = rho/2 in the limit).

Code: `pieces.py` (exact piece fits), `run_centre.py`, `quadrant.py`, `corner.py`, `gen.py` (identities
from coarse), `batch.sh`. Data: `centre_pieces.json`, `quadrant_1200.json`, `corner_all.json`.

## 1. The pieces bounding the pillar (M, exact fits)

On every pillar identity (W = 300 ... 2400, rho in [1, 1.36]) the pillar and its four neighbours are pure
quadratic pieces (second differences constant; exact integer fit, residual < 1e-6 in U units):

* Q0 (1,1,0) = pillar:     u = (xi - 1/2)^2/2 + (eta - ec)^2/2 + k0
* P0L (2,1,0) left:        u = xi^2 + l1 xi + (eta - ec)^2/2           (no constant: see pin)
* Y0T (1,2,0) top:         u = (xi - 1/2)^2/2 + eta^2 + l2 eta
* (P0R, Y0B by reflection.)

Measured relations (all hold to the cell-quantisation level, O(1/W)):
1. **Pins**: P0L vanishes at the left-wall midpoint (0, ec) and Y0T at the top-wall midpoint (1/2, 0)
   (u = 0 there, and those are their only wall contacts). Residual in u: <= 1e-3 (W=300), 4e-4 (1200),
   1e-4 (2400), i.e. ~1 cell of pillar position; ~0 in many cases.
2. **Tangency**: P0L - Q0 = (xi - xiL)^2/2 and Y0T - Q0 = (eta - etaT)^2/2 (rank-one differences,
   C^1 contact along the pillar edges). xiL = -(l1 + 1/2), etaT = -(l2 + ec) = pillar edges.
3. P0L - Y0T = (xi - xiL)^2/2 - (eta - etaT)^2/2: the P0/Y0 crease is the 45-degree ray from the pillar
   corner towards the rectangle corner.

D (from 1 + 2): k0 = -1/8 - xiL^2/2 = -(etaT^2 + ec^2)/2, hence the exact relation

    xiL^2 + 1/4 = etaT^2 + ec^2      (cells: XL^2 - YT^2 = (H1^2 - W1^2)/4).

This is the seam-theory wall law at c = 0 with int S_eta = 1/2, int S_xi = ec (Q0's linear part is
-J int S), S(0) = pillar corner. In the band regime the same law with S(0) = (1/2, beta) gives
y0^2 + beta^2 = 1/2. So the pillar regime is the same seam family; only the centre condition differs:
band: S_xi(0) = 1/2 (int S_xi free = y0); pillar: int S_xi = ec (S(0) free = pillar corner).

## 2. Neighbouring pieces (M, W = 1200)

In the top-left quadrant: P_n = (2,1,-n), Y_n = (1,2,-n), n = 1..3, all present for every rho.
P_n touches the left wall (min over xi = 0 is 0 to grid precision), Y_n the top wall.
Seam points from the fits (S_xi(-1) = -l1(P1) + l1(Y1), S_eta(-1) = -l2(Y1) + l2(P1)), W = 1200:

| rho | S_xi(-1) | S_eta(-1) | int S_xi(-1) | int S_eta(-1) |
|---|---|---|---|---|
| 1.0000 | 0.15112 | 0.15112 | 0.26020 | 0.26020 |
| 1.1000 | 0.16611 | 0.15112 | 0.27769 | 0.26853 |
| 1.1667 | 0.17611 | 0.15029 | 0.28934 | 0.27435 |
| 1.2333 | 0.18610 | 0.15029 | 0.30100 | 0.28018 |
| 1.3000 | 0.19609 | 0.15029 | 0.31266 | 0.28601 |
| 1.3600 | 0.20524 | 0.15029 | 0.32265 | 0.29101 |
| band (1.3633+) | 0.20608 | 0.15029 | 0.32348 | 0.29101 |

Grid unit = 1/1201 = 0.00083. Every column is linear in rho at grid precision
(S_xi(-1) slope 0.1499, S_eta(-1) slope ~0, int S_xi(-1) slope 0.1749, int S_eta(-1) slope 0.087).
At rho = 1 the seam point lies on the diagonal (transpose symmetry), as it must.
