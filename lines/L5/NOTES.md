# L5 one-page summary (final)

Reference values (closed form from L3c, NOT used in any fit here): tau = 1.7148059167,
x0 = 1/(2 tau) = 0.2915782, rho* = 1.3627941, side 1 - 1/tau = 0.4168436, rates 1.148981 / 1.565825.

**Measured** (verified identities, exact integer piece fits)
* Centre pieces: pillar Q0 (1,1,0). P0 (2,1,0) is pinned at the side-wall midpoints and Y0 (1,2,0) at the
  end-wall midpoints. Both are C^1-tangent to Q0, and the P0/Y0 crease is the 45-degree ray from the
  pillar corner. Holds for W = 300..4800, rho in [1, 1.36], to ~1 cell.
* x0 = (XL+YT)/(W1+H1) does not depend on rho at fixed W: at W = 4800 the 7 values for rho in [1, 1.35]
  lie in 0.291502..0.291579 (one cell = 9e-5).
* x0 from 57 squares, W = 250..8000, parity-aware LSQ: **0.291591 +- 0.000031** (W >= 1000),
  0.291599 +- 0.000040 (W >= 2400). Pull vs 1/(2 tau): **+0.42**. So tau = 1.71473 +- 0.0002 (pull -0.4).
  Square side 1 - 2 x0 = 0.416818 +- 0.00006 (pull -0.4).
* Mode ratios per level (sections 5 and 8): S_+/int S_+ = 0.582-0.583 (1/tau = 0.58316) at c = 0..-3, for
  every rho. S_-/int S_- = 1.71 (tau) at c = -1. Per level the ratios are lambda = 0.520 and mu = 0.175-0.178.
* Finite-W slopes (corner fits; error floored at the half-cell quantisation):
  - W = 2400: width -1.14987 +- 0.0005 (pull -1.7), height 1.56639 +- 0.0006 (pull +0.9).
  - W = 4800: width -1.15000 +- 0.0003 (pull -3.1), height 1.56659 +- 0.0004 (pull +2.1).
  The 4800 deviations are ~1e-3, i.e. a ~1.5-cell drift over the sweep. The errors are optimistic:
  cell-level offsets vary with H. Not a sign of nonlinearity, since x0 itself is flat in rho there.
* Pinch:
  - W = 2400: pillar w = 2 at H = 3270, 'none' at 3272, band from 3274. So death = birth at 3272.
  - W = 4800: pillar w = 2 at 6540 (XL, YT within 0.7 cell of the law), 'none' at 6542 and 6544. Death
    ratio (H1/W1) is in (1.36242, 1.36284], which contains 1.36279. The 6546 run was not finished
    (stopped to close the line), so birth at 4800 is only known to be >= 6546.
  - The frozen band cap is the last 'none' state (y0 = ec(H_none) exactly at 2400 and 4800).
  - Pillar top just before death vs band beta: 0.18888 vs 0.18846 (2400) and 0.18881 vs 0.18840 (4800),
    one cell apart.

**Derived** (stated assumptions)
* Exact, from pins + tangency: XL^2 - YT^2 = (H1^2 - W1^2)/4. This is the seam wall law at c = 0 with
  int S = (rho/2, 1/2) and S(0) = pillar corner, so the pillar regime is the band's seam family with a
  different centre condition.
* With S_+(0) = int S_+(0)/tau (L3c's I_X/X = tau at integer levels):
  xiL = [(1+rho)/tau + tau(rho-1)]/4 and etaT = [(1+rho)/tau - tau(rho-1)]/4, exactly linear in rho.
  Death at rho* = (tau^2+2tau-1)/(tau^2+1), which is identical to the band side's 2 sqrt(1/2 - beta^2).
  This gives death = birth and top = beta in the limit.
* Square-side death estimate, conditional on linearity: **rho* = 1.36278 +- 0.00004** (statistical),
  pull -0.35 vs 1.362794.

**Open**
* No proof that the symmetric and antisymmetric modes stay decoupled (that is what makes x0 rho-independent).
  Data bound: x0(rho) = x0 (1 + kappa t^2), t = (rho-1)/(rho+1), with |kappa| < ~0.01, i.e. < ~6e-5 on rho*.
* Finite-size model of the square offsets: even/odd W differ by 0.7 cell, rms 0.3 cell. A slow drift below
  0.3 cell over W = 1000..8000 is not excluded, so the x0 error bar is statistical.
* Rejected along the way: x0 = 7/24. It holds exactly for W = 600, 1200, 2400 and 4800, but other widths
  break it.
* Correction to section 9/10: the cap-fit value 1.36294 quoted there is superseded by L1's
  h = 0.681394 +- 0.000023 (ratio 1.362788). The band-side 'tension' discussed there is only the 0-2 row
  death/birth gap plus a constant cell offset.

---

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

## 3. The corner law: x0 is the same for every rho (M)

Pillar corner (XL, YT) from the piece vertices (cells, half-integers). Define x0 = (XL + YT) / (W1 + H1).
`corner.py` over all verified pillar identities (`corner_all.json`, `corner_sq.json`):

| W | rho = 1 | rho in (1, 1.36]: values | mean |
|---|---|---|---|
| 600 | 0.290349 | .290808 .291091 .290611 .290883 .291013 .291076 .290960 .291255 | 0.29096 |
| 1200 | 0.291007 | .291435 .291314 .291573 .291455 .291577 .291283 .291519 .291461 | 0.29145 |
| 2400 | 0.291337 | .291353 .291426 .291309 .291380 .291325 .291386 .291446 .291387 | 0.29138 |
| 4800 | 0.291502 | .291510 (1.1) .291579 (1.1667) | |

Quantisation: one cell in XL + YT moves x0 by 1/(W1 + H1) (1.8e-4 at 2400, 9e-5 at 4800).
At fixed W, x0 does not depend on rho beyond that quantisation: no trend over rho in [1, 1.36].

D: x0 constant + the exact wall law XL^2 - YT^2 = (H1^2 - W1^2)/4 give, in cells,

    XL + YT = x0 (W1 + H1),    XL - YT = (H1 - W1) / (4 x0),

i.e. **both pillar edges are exactly linear in H** (and the law is symmetric under W <-> H, so it is
analytic through rho = 1). In units of W:
* half-width: 1/2 - xiL, rate d(width)/d rho = x0 + 1/(4 x0)      (= 1.1490 at x0 = 0.29155; measured 1.150)
* height: rho - 2 etaT, rate = 1 + 1/(4 x0) - x0                   (= 1.5659; measured 1.570 at 1200, 1.578 at 600)
* intercept at rho = 1: side = 1 - 2 x0                              (= 0.4169; measured 0.4170)
* pillar death (xiL = 1/2):  **rho* = (1 + 4 x0 - 4 x0^2) / (1 + 4 x0^2)**,
  pillar top at death etaT* = x0 (1 + rho*) - 1/2, and etaT*^2 + (rho*/2)^2 = 1/2.

So the whole pillar regime, including the death ratio, is fixed by ONE number: x0 = the corner of the
central square of the SQUARE grid. The rates 1.150 / 1.570 and the intercept are not independent data.

## 4. x0 from square grids (M)

Verified squares (brute 250, 350 then doubling; plus the 300/600/1200 set and 2400, 4800):

| W | 250 | 300 | 350 | 500 | 600 | 700 | 1000 | 1200 | 1400 | 2000 | 2400 | 2800 | 4800 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XL | 72.5 | 87.5 | 102.5 | 145.5 | 174.5 | 204.5 | 291.5 | 349.5 | 408.5 | 583.5 | 699.5 | 816.5 | 1399.5 |

Warning, checked and rejected: for W = 600, 1200, 2400, 4800 (multiples of 24) XL = 7W/24 - 1/2 exactly,
which suggests x0 = 7/24 (side 5/12). The other widths break it: no a, b fit XL = a W1 + b within the
+-0.25 rounding band; least squares give a = 0.291602 (W >= 500), 0.291577 (W >= 1000), 0.291509
(W >= 2000), residuals up to 0.47 cells. So 7/24 is NOT supported; x0 = 0.29155 +- 0.0001 (fit spread).
rho*(x0): 0.29151 -> 1.36287, 0.29155 -> 1.36282, 0.29160 -> 1.36277 (d rho*/d x0 = -1.12).
(7/24 would give rho* = 263/193 = 1.36269, which the direct measurement 1.3629 +- 1e-4 disfavours.)

More squares (4000: XL = 1166.5). `x0fit.py`: LSQ x0 = 0.291620 +- 0.000069 (W >= 500, 11 grids),
0.291601 +- 0.000079 (W >= 1000), 0.291544 +- 0.000119 (W >= 2000); residuals |r| <= 0.72 cells.
Exact-looking doubling chains (XL(2W) = 2 XL(W) +- 1/2) are just half-integer rounding: the 250-chain
breaks at 4000. => **x0 = 0.29160 +- 0.0001, rho* = 1.36277 +- 0.0001** (square-based, conditional on
linearity).

## 5. Why it is linear: the square-regime seam is the pure self-similar corner solution (M + model)

Seam data at integer c on the SQUARE (W = 4800, from the P_n fits; by symmetry S_xi = S_eta):

| c | S(c) | int S(c) | ratio S(c)/S(c+1) | ratio int | int/S |
|---|---|---|---|---|---|
| 0 | 0.291502 | 0.5 | | | 1.7153 |
| -1 | 0.151323 | 0.26005 | 0.5191 | 0.5201 | 1.7185 |
| -2 | 0.078421 | 0.135284 | 0.5182 | 0.5202 | 1.7251 |
| -3 | 0.040721 | 0.070298 | 0.5193 | 0.5196 | 1.7263 |

(one cell = 2e-4 in S; deeper levels have larger relative quantisation and finite-size error.)
So from the pillar corner (c = 0) down to the rectangle corner the symmetric seam is geometric with the
corner ratio lambda = 0.520 (brief: 0.519 +- 0.003 in the band corner). The corner self-similarity
reaches all the way up to the pillar.

Antisymmetric part y = S_xi - S_eta, per unit rho, from the W = 2400 sweep (linear fits):
y(0) = 1/(4 x0) = 0.858, y(-1) = 0.1528, y(-2) = 0.0268, y(-3) = 0.0052: ratios 0.178, 0.175, (0.19).

Baseline constant-tau model (`legacy/agentB_unfinished/shoot.py`), rerun with PILLAR centre data
(`model/shoot_pillar.py`: int S_eta(0) = 1/2, int S_xi(0) = rho/2, S(0) free). Its seam is exactly the two
corner modes: x = S_xi + S_eta = lambda^n, y = S_xi - S_eta = eps mu^n (the step solver returns exactly
X/lambda, Y/mu at every level), lambda = 0.5199592250, mu = 0.1768232388. Consequences in the model:
* the family is exactly linear in (int S_eta, int S_xi): x0 = (xiL + etaT)/(1 + rho) = 0.2915782 for
  every eps (checked to 1e-7 for rho in [1, 1.36]); wall law residual 1e-16;
* x0 = S_+(0) / (2 int S_+(0)) = **1 / (2 tau)**, tau = int_{-inf}^0 S_+ / S_+(0) = 1.7148059167;
* pillar death at the same point as band birth: rho* = 1.36279414, etaT* = beta = 0.18893923
  (identical to shoot.py's band-regime output).

Model vs square data (the model was built for the band cap; the square is an independent test):
* x0: model 0.2915782, measured 0.29160 +- 0.00008 (LSQ W >= 1000), 0.29154 +- 0.00012 (W >= 2000). Agrees.
* lambda: model 0.51996, measured 0.5200 (int S ratios), 0.519 (S ratios). Agrees.
* mu: model 0.1768, measured 0.178, 0.175. Agrees.

D (algebra, given: decoupled modes, i.e. S_+ depends only on int S_xi + int S_eta, plus the exact wall
law at c = 0): with tau := int S_+(0) / S_+(0),

    x0 = 1/(2 tau),   rho* = (tau^2 + 2 tau - 1)/(tau^2 + 1),   beta = (tau + 1)/(tau^2 + 1) - 1/2,
    width rate = x0 + 1/(4 x0) = (1 + tau^2)/(2 tau),  height rate = 1 + (tau^2 - 1)/(2 tau).

tau = 1.7148059: rho* = 1.3627941, beta = 0.1889392, rates 1.14898 / 1.56582, square side 1 - 1/tau = 0.41684.
So the switch is a function of ONE corner constant tau (= int/endpoint ratio of the self-similar
symmetric seam), measurable on square grids. Deriving tau itself is the remaining seam problem (it is
what the constant-tau ansatz fixes by the r = 1 mediant split; that ansatz is still unjustified).

### 5b. Compact form (D)

Write S_+- = S_xi +- S_eta and use the centre data int S_+(0) = (rho + 1)/2, int S_-(0) = (rho - 1)/2.
The c = 0 wall law in these variables reads int S_+ * int S_- = S_+ * S_- (exact, section 1). So if the
symmetric mode has S_+(0) = int S_+(0) / tau, the antisymmetric mode must have S_-(0) = tau * int S_-(0):

    xiL  = [ (1 + rho)/tau + tau (rho - 1) ] / 4
    etaT = [ (1 + rho)/tau - tau (rho - 1) ] / 4

Linear in rho with no further input. Death xiL = 1/2 gives rho* = (tau^2 + 2 tau - 1)/(tau^2 + 1).
What drives the motion: the centre condition int S_xi(0) = rho/2 feeds the two corner modes with amplitudes
(rho + 1)/2 (symmetric, lambda = 0.520 per level) and (rho - 1)/2 (antisymmetric, mu = 0.177 per level).
Everything is linear because the two modes do not feed back into each other (exact in the model; in the
data the symmetric ratio x0 is rho-independent to ~1e-4 relative, see the fig).

## 6. Pinch (M)

`pinch.py` (exact fits; band side: y0 = centre of P0 in eta, beta = Y0/P0 contact on the centre column).

W = 2400 (H = 3266 ... 3280):
| H | state | detail |
|---|---|---|
| 3266 | pillar w=6 | etaT 0.18930 |
| 3268 | pillar w=4 | etaT 0.18888 |
| 3270 | pillar w=2 | etaT 0.18888 |
| 3272 | none | P0 spans the centre, y0 = 0.68159 = ec exactly, beta 0.18846 |
| 3274.. | band h=2,4,8 | y0 = 0.68159 (frozen), beta = 0.18846 |

So at W = 2400 pillar death and band birth happen at the SAME H (3272): the "none" state is both the
dead pillar (xiL = 1/2, int S_xi = ec) and the zero-height band (y0 = ec). Pillar top before death 0.18888
vs beta 0.18846 (1 cell). Law prediction for death with the local x0 (0.29143): H1 = 3272.5. OK.
W = 1200: pillar w=4 at 1632, none at 1636 (y0 = ec = 0.68152, beta 0.18776), band from 1640 with frozen
y0 = 0.68235 (> ec(1636)): a ~2-row gap at 1200, 0 at 2400. => death = birth and top = beta in the limit
(continuum argument: the pillar family at xiL = 1/2 satisfies the band centre conditions S_xi(0) = 1/2,
int S_eta(0) = 1/2, so it IS the frozen cap if that is unique).

Band-side 2 y0 (frozen caps, H/W = 1.5, exact P0 fits): 1.36385 (840), 1.36364 (1000), 1.36470 (1200),
1.36364 (1440), 1.36407 (1680), 1.36382 (2000), 1.36318 (2400), 1.36307 (2880), 1.36326 (4800),
1.36301 (7200). y0^2 + beta^2 - 1/2 = O(1e-4) on all.

## 7. x0 with more squares (M)

31 verified squares (`corner_sq*.json`): doubling chains from brute 250..425, and 16 widths 2400..2431
generated from the 2400 identity (near-size guesses verify in 10-100 s). Odd W have integer XL and an
offset ~0.7 cell lower than even W (the centre defect cross), so fit XL = x0 W1 + b_parity:
* W >= 1000 (n = 30): x0 = 0.291546 +- 0.000056, rms 0.30 cell -> rho* = 1.36283 +- 0.00006
* W >= 2000 (n = 23): x0 = 0.291488 +- 0.000079 -> rho* = 1.36290 +- 0.00009
* single offset: 0.291555 +- 0.000089 (W >= 1000), 0.291661 +- 0.000123 (W >= 2000)
Model 1/(2 tau) = 0.2915782 is within 0.6 / 1.1 sigma. (Errors are LSQ statistical only; the residual
pattern is quasi-random at the 0.3-cell level, slow finite-size drifts are not excluded.)

## 8. The ratio is the same at every level and every rho (M)

`seam_vs_rho.py` (W = 2400 and 4800 sweeps), at each integer c the two mode ratios:

W = 4800, rho = 1.0, 1.1, 1.167, 1.233, 1.3, 1.333, 1.35:
* c = -1: S_+/int S_+ = 0.5819 0.5826 0.5819 0.5821 0.5824 0.5822 0.5821;  S_-/int S_- = 1.714 1.729 1.717 1.711 1.711 1.711
* c = -2: S_+/int S_+ = 0.5797 0.5811 0.5807 0.5825 0.5814 0.5826 0.5816;  S_-/int S_- = 1.62 1.83 1.72 1.77 1.72 1.77
* c = -3: S_+/int S_+ = 0.5793 0.5805 0.5800 0.5803 0.5799 0.5807 0.5821
* c = 0 (pillar corner): S_+/int S_+ = 2 x0 = 0.5830 (squares), all rho.
W = 2400 gives the same pattern (c = -1: 0.5808 - 0.5826).
Model: 1/tau = 0.583158 and tau = 1.714806. So at every wall level the symmetric ratio is 1/tau, independent
of rho (decoupling), and the antisymmetric ratio is tau (forced by the wall law int S_+ int S_- = S_+ S_-).
Deeper levels sit ~0.1-0.3% low (fewer cells per level: ~370 cells at c = -2, W = 4800).

## 9. x0 from 57 verified squares (M)

Added 16 widths 2401..2431 (from the 2400 identity), 13 widths 4801..4846 (from 4800), doubling chains
from brute 275/325/375/425/550../850.., and 5600, 8000. `x0fit2.py` (XL = x0 W1 + b_even/odd):

| cut | n | x0 | tau = 1/(2 x0) | rho* |
|---|---|---|---|---|
| W >= 1000 | 43 | 0.291591 +- 0.000031 | 1.71473 | 1.36278 +- 0.00003 |
| W >= 2000 | 36 | 0.291589 +- 0.000038 | 1.71474 | 1.36278 +- 0.00004 |
| W >= 2400 | 34 | 0.291599 +- 0.000040 | 1.71468 | 1.36277 +- 0.00004 |

rms residual 0.31 cell, offsets even -0.31 / odd -0.98 cell, stable across cuts (no visible drift from
1000 to 8000). Errors are statistical (LSQ); a residual finite-size drift below ~0.3 cell over the range
cannot be excluded. Model (constant tau): x0 = 0.2915782, tau = 1.7148059, rho* = 1.3627941, i.e. 0.4 sigma.

So, conditional on the linear law (x0 rho-independent), the SQUARE grids give rho* = 1.36278 +- 0.00004.
Tension: band-side 2 y0 at H/W = 1.5 is 1.36318 (2400), 1.36307 (2880), 1.36326 (4800), 1.36301 (7200),
and the cap fit gives 1.36294 +- 1e-4: 2-5e-4 higher, i.e. 1-2.5 rows at these W. Either the band side
converges slowly from above, or x0 picks up a small rho-dependence near death in the limit. The 4800 pinch
(running) tests this directly at one W.

## 10. Band-side numbers are upper bounds on death (M)

The frozen cap is the 'none' state at the last H before the band appears: its y0 equals ec(H_none)
exactly (2400: y0 = 0.68159 = ec(3272); 4800: y0 = 0.68163 = ec(6544), and 4800 x 6544 is verified 'none').
Hence band-side 2 y0 = H1_birth / W1 >= death ratio, with a 0-2 row 'none' gap (2 at 1200, 0 at 2400).
At 7200: band 2 y0 = 1.36301 (H1 = 9815.0) vs square-law death 1.36278 (H1 = 9813.4): 1.6 rows. The
2-5e-4 offset between band-side and square-side values is this O(1 row)/W gap, not a conflict.

W = 4800 pinch (verified, `pinch.py`):
| H | state | detail |
|---|---|---|
| 6480 | pillar w=70 | x0 0.291526 |
| 6540 | pillar w=2 | XL 2399.5 (law with x0 = 0.291535: 2399.3), YT 906.5 (law 907.2), etaT 0.18881 |
| 6542 | none | P0 spans, y0 = ec = 0.68142, beta 0.18861 |
| 6544 | none | y0 = ec = 0.68163 = frozen band y0 (4800 x 7200), beta 0.18840 |
So death at W = 4800 is in (H1/W1) (1.36242, 1.36284]; band birth >= 6546, i.e. >= 1.36326 (the 'none'
range is >= 2 rows here). The square-side limit 1.36278 and the model 1.362794 fall inside the death
interval; the band-side 2 y0 (and so the cap-fit ratio) measures birth, an upper bound.

## SUMMARY (answers to the L5 tasks)

1. Linearity (M). Corner positions from exact piece vertices, W = 300 ... 4800, rho in [1, 1.36]:
   XL + YT = x0 (W1 + H1) with x0 rho-independent to quantisation (W = 4800: 0.291502 ... 0.291579 over
   7 rho values), and XL^2 - YT^2 = (H1^2 - W1^2)/4. Intercept at rho = 1: side = 1 - 2 x0.
2. Pieces (M). Pillar Q0 (1,1,0); P0 (2,1,0) left/right pinned at the side-wall midpoints, Y0 (1,2,0)
   top/bottom pinned at the end-wall midpoints, both C^1-tangent to Q0 (pillar edges = tangency lines),
   P0/Y0 crease = 45-degree ray from the pillar corner. Further out P_n = (2,1,-n), Y_n = (1,2,-n), wall-
   touching. Every linear part is affine in rho (curvature consistent with 0 at W = 2400: e.g. xiL
   +0.0001 +- 0.0013). Driver: the centre datum int S_xi(0) = rho/2 sets the amplitudes of the two corner
   modes, (rho+1)/2 symmetric and (rho-1)/2 antisymmetric.
3. Rates (D, given the two-mode structure + the exact c = 0 wall law): tau := int S_+(0)/S_+(0),
   width rate (1 + tau^2)/(2 tau), height rate 1 + (tau^2 - 1)/(2 tau), side at rho = 1: 1 - 1/tau,
   death rho* = (tau^2 + 2 tau - 1)/(tau^2 + 1), top at death beta = (tau + 1)/(tau^2 + 1) - 1/2.
   tau from 57 squares: 1.71473 +- 0.0002 -> rates 1.14898 / 1.5658, side 0.4168, rho* 1.36278 +- 0.00004.
   (Measured rates 1.150 / 1.567 at W = 4800.) No closed form is proposed for tau.
4. Pinch (M + D). Death = birth and pillar top = beta in the limit: at W = 2400 both happen at H = 3272
   (y0 of the frozen cap = ec(3272)); the gap is 0-2 rows at finite W. Pillar top just before death is
   within 1 cell of the band's beta (0.18888 vs 0.18846 at 2400).

Key question. The square regime IS rigid in the sense asked: finitely many centre pieces (Q0, P0, Y0)
with exactly known pins/tangencies, and the rest of the quadrant is the self-similar corner seam with two
decoupled modes whose amplitudes are linear in rho. The death ratio is computable from it, given one
corner constant tau. What is NOT derived: (a) tau itself (the constant-tau ansatz fixes 1.7148059 and the
squares agree to 0.4 sigma, but the ansatz is unjustified); (b) exactness of the mode decoupling (exact in
the model, measured to ~1e-4 relative; no proof). If linearity fails anywhere, it is a feedback of the
antisymmetric mode into the symmetric one at O(((rho-1)/(rho+1))^2); data bound |kappa| < ~0.01 for
x0(rho) = x0 (1 + kappa t^2), t = (rho-1)/(rho+1), i.e. < ~5e-5 on rho*.
