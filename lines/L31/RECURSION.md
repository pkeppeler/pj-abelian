# L31: looking for a recursion behind c(W)

Labels: [proved] short argument given here; [cert] exact computation by a committed script; [measured] observation on
the stated data; [conjecture]; [cited]. Data dependency: every [cert] on the table assumes hs.c's certified v_inf
(L16 NOTES sec. 2) and, where it says so, the completeness of extract.py's cell list (cells of area >= 8, at most 8 per
piece).

## 0. Status (milestone 4)

* Table: certified v_inf for every W in 3..2964, contiguous (data/feats.jsonl.gz, data/table.tsv; 2962 widths). Each row holds the centre column data (c, MY, b, yd, pd, s0) and the integer cells of the side-wall and
  top-wall ladder pieces P_k, Y_k.
* **Positive structure (sec. 2).**
  - Every ladder piece is a tropical minimum of a few integer quadratics. Consecutive pieces differ by exactly -xy.
  - The pieces are linked by two exact local rules: tangency to the wall, and a zero-saddle contact (the difference of
    two neighbouring quadratics factors into two lattice lines).
  - The contact graph is exactly a ladder: chain edges Y_k-Y_{k+1} and P_k-P_{k+1}, rungs P_k-Y_k. No other pair of
    pieces ever has such a contact [cert on the extracted cells, 3..1479].
  - Consequence [proved from the rules]: c(W) = 2W + 2 a1 + b1, with (a1, b1) the slopes of the first side-wall
    ladder piece P1. The hypotheses hold in 2704/2962 widths (3..2964) and the formula holds in all 2704, no
    exception [cert, given the table]. (On 3..1479: 1298/1477, all hold.) Most of the other
    widths are explained by the P defect line, which moves the contact to P0's upper cell (sec. 2.3).
* **What the rules do not fix.** Per level, the contact equations leave a one-parameter family of integer
  solutions [cert: explicit enumeration]. So there is one free integer per level, plus the defect offsets between the
  cells of a piece, which take a handful of values.
  - The top-down map (level k cells -> level k+1 cells) is consistent on every repeat [measured].
  - At depth >= 3 the top-down map is the same map at every depth: 1056 cross-depth coincidences, 0 disagreements
    [measured].
* **No recursion found that computes c from W.**
  - The literal conjecture form fails: one partner W' reproducing the ladder of W at all levels >= 3 exists for
    0/880 widths on full cells and 2/880 on tangent cells, with W' searched over [0.42W, 0.68W] [cert, given the
    extraction].
  - Collision certificates exclude every low-information class tried (sec. 3.2).
  - There is no Pisot base among the natural candidates (sec. 3.5). That excludes only finite-transducer normalisation
    of greedy beta-expansions, not the nested ladder recursion.
* **Exact local laws for all pieces (sec. 2.7)** [cert on L29's exact records at W = 600 (45) and W = 4800 (563); Farey generation also at W = 1000].
  - Every piece version has an envelope E = quadratic + affine + o, with o a constant per Hessian family (min p for
    Ford-type pieces).
  - Touching versions have zero saddle of E_i - E_j (44 pairs at W = 600).
  - Wall-touching side-wall versions have min_Y E(0, Y) = -1/8.
  - The gap webs contain Ford-type Farey pieces (sec. 2.5); the ladder pieces are their q = 1 members.
  - Farey pieces are generated from their two parents and the wall by these laws, with a geometric branch rule.
* **The remaining wall, stated precisely.** What fixes the one free integer per ladder level? The local laws
  generate the Farey web from the ladder, but they do not fix the ladder's free integer.
  - Integrality does not fix it either [cert, W = 600 and 1000]. When the free integer has the "wrong" residue, an
    extra sub-patch (defect line) appears and gives an integral parent.
  - With L29's Theorem 3 and binding cells, the free integer is fixed by global minimality: each version lies weakly
    above U* on its whole domain, an inequality system, not an equation.
  - [conjecture, counting] If the full contact graph triangulates, the equation system is globally rigid (circle
    packing type) although every local solve is free.
  - So a polylog recursion for c(W) needs global admissibility to be decidable along the chain P0 -> P1 -> ... with
    O(1) work per level. Open. The test is whether the cells that rule out the wrong family members lie within O(1) of
    the contact points (asked of L29).
* **The top step at W = 1000, resolved as a mechanism** [cert at W = 1000; rule proved] (sec. 2.7, `axisfill.py`).
  - The two wrong survivors (188, 0) and (187, 0) complete to genuine integer supersolutions above v_inf
    (excess up to 24 and 43). So no local datum, on or off the axis, distinguishes them: every Lap <= 1 holds.
  - They first differ from the truth on the axis itself, at row 146 = true yd + 1. The difference covers
    ~10^5 cells, and the smallest removable set that refutes them does not fit in a 128 x 128 box.
  - So the exclusion is global minimality. The exact rule (least passing column among the completed survivors) is
    proved and costs Theta(W^2).
  - Candidate (ii), the side-cell / vertical-edge datum, fails as a hard constraint (c unique and correct falls from
    1160 to 578 of 1851).
* **No predictions pre-registered**, including W = 28800: no candidate fits the table yet.

## 1. Pipeline (all under lines/L31/)

* `run_range.sh W1 W2 WORKDIR`
  - Compiles lines/L16/hs.c and runs its certified scan W1..W2.
  - When W1 > 200 the scan is seeded by hs.c's `scale` mode from a certified W = 1000 solution. Any guess gives the
    same certified answer.
  - Dumps each v_inf, runs `extract.py` on it, then deletes it.
  - Cost per width: about 0.3 s at W = 700, 3-7 s at 1700-1900, 15-25 s at 2300-2900 (4 cores shared). 3..199 takes
    2 s in total.
* `extract.py`, per W:
  - the centre column (L16 definitions);
  - for the left half, the ladder pieces Y_k (Hessian (dxx v, dyy v, dxy v) = (-1, 2, -k)) and P_k ((0, 1, -k)),
    for k = 0..9.
  - A "cell" is a connected set of lattice points whose 3x3 neighbourhood has that Hessian. On a cell,
    rho = v - (W+1)x - Q_k is affine: rho = a x + b y + e, with Q_Y = -x(x-1)/2 + y^2 - kxy and
    Q_P = y(y-1)/2 - kxy.
  - Up to 8 cells of area >= 8 are stored per piece, with area and bounding box.
* `build_data.py`: merges work directories into data/; refuses any width whose hs.c row is not certified.
* **data/table.tsv columns (kept stable for L28):**
  - W, c, MY, b, yd, pd, s0: as in L16's cW.tsv (yd = ydef, pd = pdef);
  - dxxc: dxx v at (xc, 1);
  - Y{k}_a, Y{k}_b and P{k}_a, P{k}_b for k = 0..5: slopes (a, b) of the tangent cell of piece Y_k / P_k. If a piece
    has several tangent cells, this is the one of largest area. "-" means no tangent cell was found.
  - The constant is fixed by tangency: e = T(-a-1) for Y, e = T(-b) for P.
  - Contact points: x = -a on the top wall (Y), y = -b on the side wall (P).
  - All cells, with constants, areas and bounding boxes, are in data/feats.jsonl.gz (keys Y0..Y9, P0..P9; 't' =
    tangent slopes and area; 'cells' = [a, b, e, area, xmin, xmax, ymin, ymax]).
  - P1 in the table is the largest tangent cell. For (C), use the tangent cell that touches P0 (contact_rules.py
    does this).
* Sec. 2 checks: `contact_rules.py` (R1, R2, C, C', G, D, A), `classify_failures.py` (3 min), `web_hessians.py` (3 min),
  `w600_contacts.py` and `w600_overdet.py` (read L29's lines/L29/data/w600_pieces.json; 5 min), `q2_extract.py`,
  `big_check.py` (W = 4800, 15 min).
* Top-step checks (sec. 2.7): `top_step.py` [--extracted], `top_rules.py`, `combine.py`, `sidecell.py`, `minaxis.py`
  (each a few minutes on the full table); `axisfill.py` (W = 1000 survivors, 3 min); `selectfill.py [Wmax]`;
  `selfpin.py` (2 s). Logs of each run are in `logs/` (`*_full.log` on 3..2964; `*_1479.log` with `L31_WMAX=1479`,
  which restricts any of these scripts to the earlier table 3..1479).
* Sec. 3 checks: `recur_tests.py`, `ladder_tests.py`, `corner_cert.py`, `algebra.py`, `units.py` (needs `pip install cypari2`).
* Rerun all checks: `for s in contact_rules recur_tests ladder_tests algebra; do python3 lines/L31/$s.py; done`
  (about 2 min); `python3 lines/L31/corner_cert.py` (3 min).

## 2. Structure found

### 2.1 Ladder pieces are integer quadratics with the renormalisation shift built in [measured]
* At W = 1000 (left half), the large uniform regions along the top wall have Hessian (-1, 2, -k) for k = 0..5. Y_0 is
  the centre piece.
* Along the side wall they have Hessian (0, 1, -k) for k = 0..5. P_0 is the bottom piece, P_0 = T(c+1-y).
* Consecutive ladder pieces therefore differ by exactly the integer form -xy. This is the discrete counterpart of
  u -> lambda^-2 u(lambda x) - xi eta.
* The Y_k contacts with the top wall are at x = 501, 292, 157, 83, 44, 23. Successive ratios are 0.583, 0.538, 0.529,
  0.530, 0.523, approaching lambda = 0.51996 only deep in the corner. The top pieces are not in the self-similar
  regime.
* All ladder pieces have Lap v = 1 exactly (trace of the Hessian = 1), i.e. sandpile value 3 throughout. The webs
  between them are the textured, partly fractal regions.

### 2.2 Tangency (R1) [proved identity; measured frequency]
* Identity for Y: if a Y-cell has e = T(-a-1), with T(n) = n(n+1)/2, then on row 0 its quadratic equals g(x) + T(x+a).
  It touches the top data exactly at x = -a, -a-1 and lies above it elsewhere. (Expand: T(x+a) = T(x) + ax + T(a).)
* Identity for P: if a P-cell has e = T(-b), its quadratic on column 0 is T(y+b-1). It touches 0 exactly at
  y = -b, 1-b.
* Most ladder pieces have such a tangent cell, so their main integer data are just the slope pair (a, b).
* Examples at W = 1000: Y1 (-292, -474), Y3 (-83, -130), Y4 (-44, -67), Y5 (-23, -34), P0 (-1001, -682),
  P1 (-497, -325), P2 (-254, -162), P4 (-67, -43), P5 (-34, -22).
* P0's tangent cell is (-(W+1), -(c+1)) in 2930/2962 widths (3..2964; 1446/1477 on 3..1479): P0 = T(c+1-y) touches the side wall at y = c + 1.
* Deep pieces are nearly x<->y mirror images: Y_k(a, b) is close to P_k(b, a).

### 2.3 Zero-saddle contacts (R2) and the formula for c [proved identity; cert given the table] (`contact_rules.py`)
* Since Q_k - Q_{k+1} = xy, two cells A (level k) and B (level k+1) of one ladder satisfy
  (quadratic A) - (quadratic B) = (x + b_A - b_B)(y + a_A - a_B) + s, with s = e_A - e_B - (a_A - a_B)(b_A - b_B).
  - s is the saddle value.
  - s = 0 means the two pieces meet in a cross of two axis-parallel lattice lines through the integer point
    (b_B - b_A, a_B - a_A). This is the discrete form of two pieces touching at a point.
* For a rung (P_k, Y_k), the quadratic part of the difference is (y^2 - x^2)/2. With s defined as the value of the
  difference at its critical point (computed exactly), s = 0 means a cross of two diagonal lattice lines.
* **Contact graph (G) [cert on extracted cells, 3..1479].** Exact zero-saddle contacts occur for these piece pairs
  (number of widths):
  - P0-P1 1379, Y0-Y1 1355, P1-P2 1303, Y1-Y2 1275, P0-Y0 1242, Y2-Y3 1163, P1-Y1 1149, P2-P3 1124, ...;
  - **for no other pair of pieces, in any width.** So the contact graph is the ladder graph: chains plus rungs.
* Contact points at W = 1000:
  - Y chain: (396, 209), (225, 133), (119, 73), (63, 39), (33, 21).
  - P chain: (357, 504), (161, 243), ..., (40, 63), (21, 33).
  - Rungs: Y0-P0 (497.5, 189.5). This is at row b = 189 on the centre column: the bottom of Y0's block, which is
    where the centre column switches from Y0 to P0. Further rungs: Y1-P1 (206.5, 151.5) and Y4-P4 (23.5, 23.5).
* Within one piece, the cell touching the shallower neighbour and the cell touching the deeper neighbour can differ.
  Example, W = 601: P1's cell (-298, -196, 19306) touches P0, and its cell (-299, -194, 18963) touches P2.
  - The cells of a piece differ by unit slopes, so they are separated by the one-row defect lines.
  - Offset types relative to the tangent cell: (0,0), (-1,1), (-2,2), (0,1), (0,2), (1,0), ... Five or six types
    cover most widths at each level [measured].
* **(C) [proved from R1 + R2].** Suppose P0's tangent cell (-(W+1), -(c+1), T(c+1)) has a zero saddle with a tangent
  P1 cell (a1, b1). Then T(-b0) - T(-b1) = (b0 - b1)(b0 + b1 - 1)/2 = (a0 - a1)(b0 - b1), so
  a1 = a0 - (b0 + b1 - 1)/2, which gives
  **c = 2W + 2 a1 + b1**.
  - Check at W = 1000: P1 = (-497, -325) gives 2000 - 994 - 325 = 681.
  - Over 3..1479 the hypotheses hold in 1298 widths, and the formula holds in all 1298 [cert, given the table].
    Over the full table 3..2964: 2704 widths, all hold, no failure (`contact_rules.py` (C)).
  - Larger widths:
    - 1700..2705, partial run: 358/358.
    - W = 4800 (outside the table; c = 3271 from hs.c's certified scale run, matching the verified identity): P1's
      tangent cell (-2388, -1553) has a zero saddle with P0's tangent cell (-4801, -3272), and
      2W + 2a1 + b1 = 9600 - 4776 - 1553 = 3271 = c [cert].
  - The Y side gives s0 the same way: s0 = b1(Y) + (a1(Y) - xc + 1)/2 + 1. At W = 1000: -474 - 396 + 1 = -869.
* **(C') where (C) does not apply.** P0 carries the P-defect line, at row pd on the centre column. P0's cell above it
  is (-(W+1), -c, T(c+1) - pd). Example, W = 400: 37675 - 37425 = 250 = pd.
  - P1 touches only the tangent cell in 1030 widths, only the upper cell in 70, both in 279, neither in 98. The
    "neither" cases are mostly W < 60, where the pieces do not exist yet; the rest are probably extraction limits.
  - Through the upper cell, the contact equation links c, pd and P1's cell. With L16's centre-column identities
    (T(c+1) = R + pd), this still determines c from local integer data.
* **Classification of the widths without (C) or (C')** (W >= 60 in 3..1479; `classify_failures.py`). Of 1420
  widths:
  - (C) applies in 1293;
  - P1 touches only P0's upper cell in 69;
  - P1 touches P0's tangent cell through a non-tangent P1 cell in 6;
  - no contact is found among the stored cells in 52.
  The 40 of these 52 with W <= 805 were recomputed with "loose" cells (no 3x3-uniform requirement, so thin cells
  1-2 lattice steps wide are kept). A contact counts if the zero-saddle equation holds AND both cells come within 3
  steps of the cross point.
  - Result: a contact exists in 40/40 widths. The P0 side uses the tangent cell (offset (0,0)), the upper cell
    ((0,1), the P defect) or the (1,1) cell (across a vertical and a horizontal defect line).
  - Control, with P0's constant shifted by -1, +2, -2, +3: 3, 3, 4, 0 out of 40. Shift +1 gives 21/40, a
    near-degeneracy next to the cross point.
  - So these failures are extraction limits (thin P1 cells), not missing contacts [measured]. In them the P1 contact
    cell is thin and not tangent, so c comes from the general contact equation below, not from (C).
* General contact equation, for a P1 cell (a, b, e) touching P0's tangent cell: m = c + 1 solves
  m^2 + m - 2Am - 2(Ab + e) = 0 with A = W + 1 + a. For a tangent cell the discriminant is a square, and the root
  gives (C).

### 2.4 One free integer per level [cert: enumeration] and the top-down map [measured]
* Unknowns per level: two tangent slope pairs, (a, b) for Y_k and (A, B) for P_k. Equations per level:
  - Y chain: b_k - b_{k+1} = (a_k + a_{k+1} + 1)/2;
  - P chain: A_k - A_{k+1} = (B_k + B_{k+1} - 1)/2;
  - the rung (quadratic): 4(a(a+1) - B(B-1)) + (2(a - A) + 1)^2 - (2(b - B) + 1)^2 = 0.
* That leaves one parameter per level. Integrality does not remove it: from W = 1000's (Y4, P4) = ((-44, -67),
  (-67, -43)) there are 21 integer solutions for level 5 with contact abscissa in [-43, -5], including the true one
  (-23, -34), (-34, -22). From (Y5, P5) there are 17. The mirror-symmetric family always solves the rung.
* (D) Top-down determinism. Level k+1 (all stored cells of Y_{k+1} and P_{k+1}) as a function of level k:
  - consistent on every repeat (nontrivial repeats 219, 505, 489, 140 for k = 2..5);
  - partly forced by resolution: shallower data change more often.
* (A) Autonomy. Whenever the level-k data at W equal the level-k' data at W' (k != k', both ladders present), the
  next levels also agree: 1056 cases, 0 disagreements, at depth pairs (2,3), (3,4), (3,5), (4,5). So at depth >= 3
  the top-down map is one map applied at every level.
* What this means:
  - Going down the ladder, information is lost (the integers shrink by about lambda per level).
  - Going up, each level needs a "digit". The data say the digit is several rounding phases plus a defect state, not
    one Sturmian digit: the change events of level 2 come at gaps 1-3, of level 3 at gaps 1-6, of level 4 at gaps
    1-12, and each level-(k+1) value has 1-6 preimages.

* Mirror relation [measured, table 3..1479]. delta_k = tangent(Y_k) - swap(tangent(P_k)), where swap maps (a, b) to
  (b, a):
  - k = 6: (-1, 0) in 157/157;
  - k = 5: (-1, 0) in 488/523, plus (0, 0) and (-2, 0);
  - k = 4: (-1, 0) 419, (0, 0) 196, (-2, 0) 73, ... out of 744;
  - k = 3: spread over about +-2 in each coordinate;
  - k = 2: 2..7;
  - k = 1: 10..45.
  So deep in the corner the mirror symmetry supplies the missing equation up to a finite digit. At the top it is
  broken by an amount proportional to the scale. Same picture as sec. 3.3b.
* Why [proved for the boundary data; measured for the pieces]. In L29's coordinates U* = X(X - L) + v, both walls
  carry zero data: U* = 0 on X = 0, and U* = X(X - L) + g = 0 on Y = 0. So near the corner the problem is X<->Y
  symmetric; only the far boundary (centre line, band) breaks the symmetry.
  - Under the swap, P_k = (2, 1, -k) and Y_k = (1, 2, -k) (U Hessians) map to each other.
  - The W = 4800 families pair up: side-wall Farey (2, 1/q^2, -p/q) <-> Y-Ford (1/q^2, 2, -p/q);
    P-Ford (1 + 1/q^2, 1, -p/q) <-> (1, 1 + 1/q^2, -p/q); and so on.
  - Self-symmetric seam pieces occur, e.g. (1, 1, -1/8), (37/36, 1, -1/6) and (1, 50/49, -1/7).
  - So delta_k measures the far-field asymmetry, which decays with depth. The seam closure (b) is the meeting of
    the two mirror Farey trees on the diagonal.

### 2.4b Bottom-up self-pin test: wall touch + chains + rung do NOT pin a level [proved mechanism; cert on table] (`selfpin.py`, 2 s)
* Setting (orchestrator, after L24 LAP 13.9). Given level k+1 exactly (tangent cells (a1, b1) of Y_{k+1},
  (A1, B1) of P_{k+1}), solve for level k's tangent cells (a, b), (A, B) under every local law: wall touch of all four
  records (tangency fixes each constant), the two chain zero saddles, and the P_k-Y_k rung zero saddle.
* Identification with L24 13.9 [proved; checked]. With both records touching, a chain zero saddle is equivalent to
  b = b1 + (a + a1 + 1)/2 (Y) and A = A1 + (B + B1 - 1)/2 (P), and its cross point is the midpoint of the two wall
  contacts. That is L24's (M_k), exactly, in 2647/2647 level pairs on the table. So in the integer cell model, (M_k) is
  automatic from (T_k) + (T_{k+1}) + (Z_k), and L24's Y_c is fixed by the two wall contacts. The free datum per family
  is the wall-contact abscissa itself (a for Y, B for P).
* After the chain substitutions the rung is 7a^2 - 7B^2 + p a + q B + r = 0 [proved, sympy], i.e.
  (14a + p)^2 - (14B - q)^2 = N. Two unknowns, one equation: not overdetermined.
* [proved] If level k+1 is an exact mirror pair (A1 = b1, B1 = a1 + 1), then N = 0 and the rung vanishes identically
  on the mirror line B = a + 1 (which forces A = b). So the rung is vacuous on the mirror family and a is free.
* Table (all widths and levels where the true level-k cells satisfy all the laws with level k+1):
  - k >= 3: N = 0 in every tested pair (142, 1188, 920, 342 for k = 3..6); the truth lies on the mirror line in all of
    them. Survivors in -W <= a < a1: mean 356-1245, max 1474; in the scale window a/a1, B/B1 in [1.1, 2.5]:
    mean 11-33. Never unique. Example W = 1000, k = 4: 489 survivors, 16 in the window, truth (-44, -67, -67, -43).
  - k = 0..2: N != 0, so the survivors are finitely many factorisations of N. Mean 4.3-4.7, max 9, truth always
    among them, never unique. Only 6, 23, 26 widths tested at these levels (the top levels mostly involve defect
    cells, so the plain tangent hypotheses fail).
  - The counts do not shrink with k; at depth they grow like W (one free integer per level).
* Per-family check at W = 600 and 1000 (chain contacts only, no rung; logs/selfpin.log): all 15 exact chain zero
  saddles between tangent cells (Y0-Y1 .. Y4-Y5, P0-P1 .. P4-P5) have their cross point at the midpoint form. In L24's
  terms Y_c = a_{k+1} - a_k (P cells' x-slopes) = -(b_k + b_{k+1} - 1)/2 (their wall rows). So Y_c ties a_k to the
  wall rows; given level k+1, a_k and b_k carry the same single free integer.
* Verdict [cert]: the self-pin is not overdetermined. Wall touching (taken as a law, L24's [cert 91/91]) plus all
  zero-saddle contacts leaves exactly the one free integer per level of sec. 2.4. In particular, the claim that wall
  touching at level k+1 pins a_k given the levels below is false in the integer model: at W = 1000, k = 4, 489
  integer level-k pairs satisfy every wall touch and every contact. Whatever pins a_k is not a wall-touch or contact
  law; on the W = 1000 top-step evidence (sec. 2.7, axisfill) it is global minimality.

### 2.4c Theorem: the local laws leave a free integer at every mirror level, for all W and k [proved, sympy] (`lawfamily_proof.py`, logs/lawfamily_proof.log)
* Statement. Let level k+1 be a mirror pair: Y_{k+1} = (a1, b1, T(-a1-1)), P_{k+1} = (b1, a1+1, T(-a1-1)). For every
  integer a with a + a1 odd, put b = b1 + (a + a1 + 1)/2, Y_k = (a, b, T(-a-1)), P_k = (b, a+1, T(-a-1)). Then all
  four records touch their walls, and the full piece differences (with Q_Y(k), Q_P(k), k and W symbolic) Y_k - Y_{k+1},
  P_k - P_{k+1}, P_k - Y_k are indefinite quadratics (Hessian determinant -1) with critical value exactly 0. Level k is
  again a mirror pair, so the family propagates to every shallower mirror level.
* Range. The laws impose no bound on a. With the contact conditions we can justify (contacts inside the half strip and
  ordered: 0 < -a1 < -a <= W/2 + 1, 0 < -(a1+1) < -(a+1)) about (W/2 + 1 + a1)/2 values remain: Theta(W).
* Rules out: any rule that decides level k, or c through c = 2W + 2a1 + b1, from wall touch (T) and zero-saddle
  contacts (Z) on the ladder pieces, integrality, parity and contact ordering. With the blind no-go (sec. 2.7: no
  contact-set Lap test selects c) no rule built from these local laws determines c.
* Does not rule out: global minimality (the completion test, which does decide, sec. 2.7); the inequality system
  (pieces weakly above U*, L29 Thm 3); consistency of the Ford/Farey web generated from a candidate ladder;
  piece-level completions; cross-level scaling laws (tested in sec. 3.6, negative on the table).
* On the table the deep levels (k >= 3) are exact mirror pairs whenever the laws hold (sec. 2.4b), so the theorem
  applies to them; the top levels (k <= 2) are not mirror pairs and have finitely many survivors (4-5 on average).

### 2.5 The gap webs contain Ford-type LPS pieces at Farey fractions [measured] (`web_hessians.py`, about 3 min)
* Sampling the textured regions at W = 1000 and 1100 (left half, rows < 0.45 W), exact averages over full period
  cells give the following frequent periodic pieces.
* P side: Hessian (dxx v, dyy v, dxy v) = (-1 + 1/q^2, 1, -p/q).
  - Examples: (-3/4, 1, -1/2), (-8/9, 1, -1/3), (-8/9, 1, -2/3), (-3/4, 1, -3/2). Period covolume q^2.
* Y side: (-2 + 1/q^2, 2, -p/q).
  - Examples: (-7/4, 2, -1/2), (-17/9, 2, -1/3), (-17/9, 2, -2/3).
* A third family (0, 1/q^2, -p/q): (0, 1/4, -1/2), (0, 1/9, -2/3) at W = 1150 (20000 samples). Also q = 4 on the
  P side: (-15/16, 1, -3/4). And a deeper gap: (-3/4, 1, -3/2), (-7/4, 2, -3/2).
* A fourth family with trace 1/12 and covolume 12: (-2/3, 3/4, -1/2), (-5/3, 7/4, -1/2), (-1/4, 1/3, -3/2).
  Probably the pieces between the P and Y families (seam proper); not identified yet.
* The ladder pieces are exactly the q = 1 members of the first two families: P_k = (0, 1, -k), Y_k = (-1, 2, -k).
  The trace of the Hessian is 1/q^2.
* So the web in the gap between ladder levels k and k+1 contains Ford-type pieces at Farey fractions
  p/q in (k, k+1). This is the discrete version of L10/L12's Farey seam, and these are LPS circle pieces whose
  odometers the Annals construction gives (L20/L23 code).
* Caveat: 85% of non-uniform samples have no two periods of length <= 12. Those are smaller pieces, boundaries and
  defects, so this identifies only the largest web pieces.
* Consequence for the wall: the missing equation per level should be the integer adjacency rule between a Ford web
  piece and its two Farey parents (for q = 2, the ladder pieces themselves), applied down the Stern-Brocot tree. That
  is the Annals Lemma 9.6 / (UA) / (E) circle of statements that L21-L27 are proving. [conjecture]

### 2.7 Exact local laws for ALL pieces, on L29's exact records at W = 600 and 4800 [cert on L29's data] (`w600_contacts.py`, `w600_overdet.py`)
* Setting: L29's records give each piece version as U = quadratic + beta.(X,Y) + gamma + p, with p periodic, mean 0.
* Envelope: E = quadratic + beta.(X,Y) + gamma + o, with one constant o per Hessian family:
  - o = min p for the Ford-type families: -3/16 for q = 2, -8/27 for q = 3;
  - o = min p + 1/24 = -41/144 for the trace-1/12 family;
  - o = 0 for the ladder pieces.
* (R1') Side-wall tangency: for every side-wall version that touches the wall, min over Y of E(0, Y) = -1/8 exactly.
  This holds for P0, P1, P2, P3 and the Farey pieces (0, 1/4, -1/2) and (0, 1/9, -1/3). For q = 1 it is R1.
* (R2') Contacts: touching versions have exactly zero saddle of E_i - E_j. This covers 44 pairs: chain, rung,
  ladder-Farey, Farey-Farey (e.g. (0,1/4,-1/2)-(0,1/9,-1/3)), and P-Ford-ladder. For q = 1 it is R2.
  - Each non-ladder record has a single o_eff fitting all its contacts, except two versions (#29, #33) that are off by
    an integer.
* **Second scale, W = 4800** [cert on L29 de4b58b's true-patch data lines/L29/data/w4800_patches.json: 563 records,
  every owned cell checked against the verified identity]. `w600_contacts.py <path>` gives:
  - (R1') all 90 side-wall records reaching X <= 30 have min_Y E(0, Y) = -1/8;
  - (R2') with one offset per Hessian family, 1139 zero-saddle pairs.
  - Offset per family: o = min p + shift(family). shift = 0 for the Ford-type families (trace 1/q^2). Otherwise
    shift = 1/24 (trace 1/12), 1/16 (trace 1/24), 3/40 (trace 1/40), 9/128 (trace 1/64), 2/33, 1/19, 1/26, 1/28,
    6/73, 7/88, 7/144, ...; a few families have an integer-sized shift.
  - Only 2 of these families have a record that disagrees, by exactly 1.
  - 335 pairs have 0 < |saddle| < 1; these are presumably non-touching neighbours.
  - At W = 600: 58 zero-saddle pairs with per-family offsets; one family with a record off by 1 or 7/8.
* **Offset table for hand-over** (`shift_table.py`, full table in `shift_table.md`; contact window (-3/2, 1), widened
  after L24 pointed out that (-3/2, 1/2) misses Diamond k = 5, s = 389/720).
  - shift = o - min p, by trace of the v-Hessian. At W = 4800 the shift is the same for every family with that trace:

    | trace | 1/q^2 (q = 2..7) | 1/12 | 1/24 | 1/28 | 1/33 | 1/40 | 1/52 | 1/57 | 1/60 (Diamond k = 5) | 1/64 | 1/72 | 1/73 | 1/84 | 1/88 |
    |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
    | shift | 0 | 1/24 | 1/16 | 1/28 | 2/33 | 3/40 | 1/26 | 1/19 | 1/12 | 9/128 | 7/144 | 6/73 | 1/24 | 7/88 |

  - The earlier odd values (7/8 at trace 1/36, 17/8 at trace 1/49) were window artifacts; both are 0 now.
  - Remaining oddities: two trace-0 families (1 and 13/11), and one single-record row (10/9, 73/81, -44/27) at shift
    -571/11745, probably a non-touching near pair.
  - Disagreeing records:
    - W = 4800: none;
    - W = 600: family (5/4, 1, -1/2), shift 0 over 6 records, has #29 at 1 and #33 at 7/8.
* Generator for L29 (`rgen.py`): generate_versions(child_A, parents, child_o, walls) returns all rational
  (beta, gamma) from three conditions, and branch_rule() applies the geometric + integrality rule. The self-test
  reproduces L29's record #11 at W = 600 as the unique kept branch.
* Generation [cert]: solving (R1') plus zero saddles with P0 (record #0) and P1 (record #3 or #6) for the Q(1/2)
  piece gives 4 rational solutions. One is exactly L29's record #11, (-827/2, -76, 92415/8). So the side-wall
  Farey pieces are generated from their two parents and the wall, up to a finite branch choice. This is an
  Apollonian/Descartes-type recursion down the Stern-Brocot tree.
* Branch rule, tested at two widths [cert] (`q2_extract.py`; the W = 1000 piece extracted from hs.c's v_inf).
  - Among the 4 rational solutions, the realised one is the unique solution whose wall contact lies strictly between
    the two parents' wall contacts, whose two parent contacts have x > 0, and whose beta has denominators <= 2
    (x) and <= 4 (y).
  - W = 600 (L29 #11): (-827/2, -76, 92415/8).
  - W = 1000: (-1379/2, -126, g = 254015/8), generated from (wall, P0 tangent, P1 tangent (-497, -325)).
* Integrality does NOT pin the free ladder integer [cert, two widths].
  - Let the tangent P1 cell run over its family B1 (A1 from the P0-P1 zero saddle) and generate Q(1/2) with the
    branch rule. beta_x has denominator 6, 1, 6, 3, 2, 3, 6, 1, 6 as B1 steps by 2, a period of 6 in B1.
  - W = 1000: admissible denominators occur for B1 in {-331, -325, -319}. The true B1 = -325 is one of them.
  - W = 600: the true c-cell (B1 = -195) generates a NON-integral Q(1/2), beta_x = -1241/3. The realised Q(1/2) (#11)
    is the child of a different P1 sub-patch, #6 = (-298, -194), which does not touch P0's tangent cell.
  - So when the residue of B1 is "wrong", an extra P1 sub-patch (a defect line) appears and supplies an integral
    parent. The web adapts through sub-patch multiplicity instead of constraining B1.
  - This matches L29 (Theorem 3, binding cells): the free integer is fixed by global minimality (an inequality
    system), not by a local equation.
* Does a 4-contact gap piece over-determine the ladder? Example: the trace-1/12 piece T touching P0, P1, Q(1/2) and
  Q(1/3). Inconclusive (see w600_overdet.py): branch ambiguity, and T touches a different Q(1/2) version than the one
  generated from (wall, P0, P1). Deciding it needs the version/defect combinatorics, which L29's system has.
* **Where the wrong P1 members are pinned** [cert at W = 600 and 1000] (`farpin.py`; answers L29/orchestrator).
  - Domain: the lattice points owned by the true P1 sub-patches.
  - Each candidate slope in a window (5 x 7 around the main sub-patch) is placed at its least admissible constant
    e* = max_D(rho - a x - b y).
  - Every wrong candidate binds within 3 cells of one of P1's OWN contacts: the P0-P1 cusp, the P1-Y1 rung, or the
    wall touch.
    - W = 600: cusp 6, rung 14, wall 9.
    - W = 1000: cusp 10, rung 14, wall 5.
  - Exceptions are candidates tying along a kink line between two true sub-patches:
    - W = 600: two candidates touch a 44-cell segment X ~ 125, Y 92..136 that starts at the rung point;
    - W = 1000: (-497, -324) touches the 301-cell kink line between (-497, -325) and (-497, -323).
  - The P1-P2 cusp never binds.
  - Reading: L29's "far end" pin is the rung contact with Y1 (or the wall touch), i.e. the piece's next contacts.
    So each level's members are cut off by its own contacts: cusp with the shallower piece, rung, wall. That is local
    in the ladder index.
  - Caveat: this domain (union of true sub-patches) already encodes the answer. The test shows where the wrong
    members fail, not that the domain can be built without knowing the answer.
  - W = 3001 (hs.c scale run, not in the table): cusp 6, rung 12, wall 10; two kink-line ties on 236-237-cell
    segments.
* **Semi-blind domain test** [cert at W = 600, 1000, 3001] (`blinddomain.py`).
  - P1's domain is rebuilt from three points only: cusp z, rung r and wall touch w. The domain is the triangle z-r-w,
    shrunk by 3 cells.
  - A candidate slope is selected if, at its least admissible constant, its touch set contains a full 3x3 block (an
    area touch, not a tie along a kink line).
  - Selected sets:
    - W = 600: {(-299, -194), (-298, -195), (-298, -194), (-298, -193)};
    - W = 1000: {(-499, -323), (-498, -323), (-497, -325), (-497, -323)};
    - W = 3001: {(-1494, -970), (-1493, -971), (-1493, -970), (-1493, -969)}.
  - No wrong member is ever selected: precision 100% at all three widths, and in 20 runs per width with each vertex
    jittered by up to 5 cells.
  - Recall: every selected member is true. The ones missed are small true sub-patches lying outside the triangle,
    e.g. (-301, -193) with 310 points at 600, (-498, -324) with 149 points at 1000, and (-1496, -969) and
    (-1492, -968) at 3001.
  - The c-setting cell (tangent, touching P0) is selected in the unjittered run at every width:
    (-298, -195), (-497, -325), (-1493, -971); at 3001, 2*3001 + 2(-1493) - 971 = 2045 = c.
  - Under jitter: in 2 of the 20 runs at each width one true member drops out, and in one of those it is the c-cell.
  - Still semi-blind: z, r, w come from the true pieces.
* **Proposed level recursion** [conjecture; for L29's R-generated mode].
  - State at level k: the cell sets of P_k and Y_k (integer quadratics, plus the Farey web generated between them by
    rgen.py).
  - Candidates for P_{k+1}: the slopes (a, b) within a window, each with constant e = T(-b) (tangency). Same for
    Y_{k+1}, with e = T(-a-1).
  - For each candidate pair (P_{k+1}, Y_{k+1}), compute exactly:
    - z = cross point of P_k and P_{k+1} (zero saddle required);
    - r = rung point of P_{k+1} and Y_{k+1} (zero saddle required);
    - w = wall touch (-b + 1/2).
  - Keep the pair iff, on the triangle z-r-w (shrunk by 3 cells), the candidate has an area touch at its least
    admissible constant, measured against U* restricted to that triangle.
  - The U* values needed are exactly those on the triangle. This is the step that is not yet local: it needs U* there.
  - Interval form: as shown above, the lower ends are cut by the cusp and the upper ends by the rung and the wall.
* **recursion.py** (W as the only input; the solution enters only through `ustar_hook`, hs.c's v_inf for now).
  - Joint level-0/1 step:
    - P0 = tangent (-(W+1), b0), with b0 within 3 of the continuum value;
    - P1 from the P0-P1 zero-saddle chain, with b1 in a window;
    - rung point r from the nearest-saddle Y1 tangent cell in a window;
    - triangle area-touch test for P1, and a strip test for P0.
  - Results: a unique survivor with the correct c and the correct c-cell at every width tried.
    - W = 600: c = 409, P1 (-298, -195);
    - W = 1000: c = 681, P1 (-497, -325);
    - W = 3001: c = 2045, P1 (-1493, -971).
    - Each run takes 1-11 s given v_inf. Level 0 -> c-cell is one level.
  - HONEST READING: with the true U* in the hook, the P0 test alone already pins c, since it reads U* down to row c.
    The P1 triangle test alone leaves two c values (409/410, 681/683, 2045/2046). It does select the right P1 member
    among the 5-6 pairs that pass the P0 test.
  - So this run validates the per-level selection rule, not an independent computation of c. The c-determining
    content only appears in L29's blind mode, where the hook is replaced by the envelope minimum of the generated
    pieces.
  - The Y1 cell used for the rung is only approximate (the nearest-saddle tangent cell, e.g. (-175, -282) vs the true
    (-176, -284) at 600). The true rung joins non-tangent cells.
* **Blind contact-local test: cannot select c** [proved, short argument].
  - The minimum of admissible pieces is admissible, so a check of Lap <= 1 along P1's contact set (cusp, rung, wall
    touch) passes for every candidate assembled from exact pieces.
  - P0 = T(c' + 1 - y) is an exact Lap = 1 piece for every c'.
  - So excluding a wrong c' needs minimality (a removable set, Lemma P) or a global admissibility failure, not a local
    admissibility check. This matches L29's blind-envelope result (45/45 survivors).
* **How non-local c is: smallest robust fill region** [cert at W = 600, 1000] (`ccut.py`, `cstrip.c`).
  - Side cuts are useless inside P0. P0 does not depend on x, so side Dirichlet data on P0's rows carries c directly
    (`cstrip.py`: a +1 on such data moves c at every strip half-width r). Side data above P0 can be perturbed by +-2
    at any r >= 8 without moving c, but that is circular.
  - So the region's sides must be the walls. Region = full width x rows y_cut+1 .. c+6, data on row y_cut = true
    v_inf + delta (delta = +-1, +-2):

    | y_cut range | W = 600 | W = 1000 |
    |---|---|---|
    | c fixed for all delta | <= 133 (0.22 L) | <= 193 (0.19 L) |
    | c moves for delta = +1, +2 | >= 349 (0.58 L) | >= 213 (0.21 L) |

  - The switch is at the Y0/P0 junction on the centre column (block bottom b, about beta L): noise above it is
    absorbed by the fill, noise inside P0 shifts c.
  - So the smallest region found whose least-action fill fixes c robustly is the full width times rows from about
    beta L down to c, about (h - beta) L x W = 0.49 W^2 cells.
  - Upper bound on the non-locality: Theta(W^2) cells, the whole P0 piece below the seam point S(0) (consistent with
    L30's localisation to S(0)).
  - A polylog method has to replace this fill by the ladder recursion: P0 is pinned by its contacts (cusp with P1,
    rung with Y0 at S(0)), as P1 is.
* **Upward pin of P0 by its contacts** [cert at W = 600, 1000, 3001] (`uppin.py`; orchestrator request; the rung zero
  saddle is used in L24's equivalent form, Thm 13.2).
  - Inputs: the extracted P1 and Y0 cells. Candidates c' = c-6..c+6.
  - Cusp condition: the tangent P0(c') has a zero saddle with some P1 cell. Survivors:
    - W = 600: {409, 410};
    - W = 1000: {681, 683};
    - W = 3001: {2045, 2046}.
    The extra values come from P1's second tangent sub-patch. So P1's own pin depends on c: the cusp chooses among
    P1's tangent members only once c is known.
  - Rung condition: some P0(c') defect variant (slope offset (0,1), constant offset de free in 0..c'+1) has a zero
    saddle with some Y0 cell. Survivors:
    - W = 600: {408, 409};
    - W = 1000: {680, 681, 682};
    - W = 3001: {2044, 2045, 2046}.
    For the true c the rung uses P0's upper cell, with de equal to the P-defect row pd (283, 213, 982).
  - Both together: {409} at 600 and {681} at 1000 (unique and correct), but {2045, 2046} at 3001.
  - First extra datum that resolves it: tie the rung's defect constant to L16's centre-column identity
    pd = T(c'+1) - g(xc) + MY, with 0 <= pd <= c'. That gives {2045} at 3001, and also at 600 and 1000.
  - But this uses MY = T(b) - yd, which by L16's rule determines c on its own (T(c) < g - MY <= T(c+1)). So the upward
    pin reduces to pinning Y0's data (block end b and Y-defect yd) by Y0's contacts: the Y0-Y1 chain and the Y0-P0 rung
    at S(0). That is the same seam point L30 isolates.
* **Y0's Y-defect row from the Y0-Y1 chain alone** [cert on the table 3..1479] (`ydpin.py`).
  - The below-defect cell of Y0 has slopes (a0, b0 - 1). A zero saddle with a Y1 cell q fixes its constant, which gives
    yd_cand(q) = e_B - T(-a0-1).
  - Widths where Y0's centre-symmetric tangent cell (a0 = -xc) is in the extraction (291 widths with yd > 0):
    - the true yd is a candidate in 262 (90%);
    - the candidate set has 1, 2, 3, 4 elements in 146, 101, 32, 3 widths;
    - it is exactly {yd} in 130 (45%).
  - The other 386 widths fail only because the centre cells are missing from the extraction (a crease, dxx v = -2,
    fails the 3x3-uniform criterion).
  - Verdict: the chain pins yd up to a finite choice, namely which Y1 cell the below-cell touches (extra candidates
    lie within a few rows). Choosing it needs a second contact. The natural one is the Y0-P0 rung at S(0), which also
    sets the block end b. That is the shared target with L30.
* **Top step: (b, yd) from Y1 plus the S(0) rung** [cert on the table and at 3001] (`top_step.py`).
  - yd candidates: 0 and the chain values (ydpin.py). b candidates: round(beta L) +- 8.
  - For each (b, yd), L16's identities give MY, R, c', pd'.
  - Keep (b, yd) iff P0's rung cell (tangent if pd' = 0, else the upper cell (-(W+1), -c', T(c'+1) - pd')) and Y0's
    centre cell (the below-cell if yd > 0, else the top cell) have a zero saddle at row b +- 1.
  - Results:
    - W = 600: unique survivor (112, 0), c = 409, correct.
    - W = 1000: survivors (187, 0), (188, 0), (189, 145), giving c in {682, 681, 681}; the true one is (189, 145).
    - W = 3001: survivors (565, 0) and (566, 559), both with c = 2045, correct.
  - Table, 890 widths with Y0's centre cell extracted:
    - the true (b, yd) survives in 861 (97%);
    - it is the unique survivor in 346;
    - c is unique and correct in 569 (64%).
  - The extra survivors are mostly "no Y defect, b - 1" alternatives. These are near-degenerate: T(b) - yd and
    T(b-1) differ by b - yd, a few rows when yd is close to b.
  - L30's rung lemma (183acf9, WINDOW.md sec. 8) [proved there]: given the axis pattern, the Y0-P0 rung zero saddle
    holds automatically at row b + 1/2. So the rung adds no information beyond the pattern and L16's identity; all the
    pinning here comes from the Y0-Y1 chain (s0 and the yd candidates). L30 finds the same residual ambiguity with s0
    only: c unique at 600 and 3001, {681, 682} at 1000. It finds (b, c, pd) unique when the true yd is added.
  - Missing-datum search, scored over the table (`top_step.py`, `top_rules.py`):
    - Candidate (i), the below-cell's contact with P0's defect cell, is the rung condition itself. Per L30 it is
      automatic, so it adds nothing.
    - L16's slope identity b + c - [yd > 0] - [pd > 0] = -1 - s0 is also automatic: the survivors are identical.
    - Preference rules among survivors (prefer yd > 0; then the largest Y1 contact area; or the largest b) raise c
      unique-and-correct only from 569 to 599-603 of 890.
    - The residual cases (e.g. (187, 0), (188, 0), (189, 145) at 1000) satisfy every axis identity.
    - Candidate (ii) as a HARD constraint fails [cert on the table] (`sidecell.py`). Rule: the vertical edge of the
      Y defect (sec. 2.6) is present, i.e. some Y1 cell has a zero saddle with the side cell S = (a0 + 1, b0, e_S) at
      x_V = eT - e_S in the window, iff yd > 0. Full table 3..2964:
      - extracted: the rule matches the true [yd > 0] in only 637/1851; c unique and correct drops from 1160 to 578;
        the true (b, yd) survives the rule in 593.
      - blind: 941/2125 match; c unique and correct drops from 1098 to 685; true survives in 744.
      - (3..1479: 297/890 match, 569 -> 247; blind 410/983, 522 -> 298.) Same with the window 0.0-0.2.
      So the side cell's contact is not what decides the Y defect.
    - **What distinguishes the W = 1000 residuals from the truth** [cert at W = 1000] (`axisfill.py`, about 3 min).
      For each candidate (b, yd, c'), build its axis column from L16's pattern and fill the left half
      (columns 1..W/2) by the exact least fill with that column as Dirichlet data (cstrip.c); mirror to the right.
      - The true (189, 145, 681) reproduces v_inf exactly (0 cells differ).
      - (188, 0, 681) and (187, 0, 682) give integer functions that are >= 0, have Lap <= 1 at EVERY cell
        (axis included, mirror identity exact) and the right boundary data. So they are genuine supersolutions, and
        lie pointwise above v_inf: fill - true is in [0, 24] and [0, 43].
      - Their axis columns agree with the truth up to row 145 (= the true yd) and first differ at row 146, so the
        first disagreeing cell is ON the axis at distance 0, right above the true Y defect. The difference is not
        local: its support is rows 90..501 x columns 100..W-99 (95094 cells per half) for (188, 0), and rows
        90..682 x all columns (249593 per half) for (187, 0).
      - Hence no local datum (axis or off-axis) rules them out: every local Lap <= 1 constraint holds. They are
        excluded only by MINIMALITY of v_inf. The refutation is a removable set A (u - 1_A still a supersolution;
        A is removable iff every x in A has u >= 1 and 1 - Lap u(x) >= #neighbours of x outside A; such sets are
        closed under union, so the largest one in a window is found by pruning). The fill is least given the axis, so
        A must cross the mirror line. Square windows centred on it (half-sizes 2, 4, ..., 128, 192, 256, centres
        every half-size along the axis): for (188, 0) none up to half-size 192 contains a removable set, 256 does
        (23166 cells); for (187, 0) none up to 128, 192 does (26560 cells). The true v gives none up to 256
        (control). Since the window centres step by the half-size, no removable set fits in a box of about
        r x r crossing the mirror line, r = 192 resp. 128: the smallest refutation spans >= ~0.13-0.19 W in both
        directions, i.e. Theta(W^2) cells at this width, matching the Theta(W^2) fill region of the blind no-go.
      - Which level: on the centre column rows 1..b = 189 belong to Y0 (n_j = 2 block), rows b+1..c to P0. Row 146
        = true yd + 1 lies in Y0's block, between its two cells (top cell and below-cell). So the top step is the
        choice of Y0's cell structure, level 0 of the Y ladder. All three candidates satisfy T_0, T_1, the Y0-Y1
        chain saddle (hence M_0, sec. 2.4b) and the Y0-P0 rung. So the minimality that decides them is NOT L24's
        (M_0): (M_0) holds for all three.
      - Consequence [cert at W = 1000]: the "missing datum" asked for is not a piece at a cell. It is the global
        least-ness of the fill, and it is visible only through a removable set of diameter >= ~W/7.
    - **Selection by completion: the least passing axis column** [proved; checked on the table] (`minaxis.py`,
      `selectfill.py`).
      - Rule: complete every survivor (axis column from the pattern + least fill of the half strip). It passes iff
        Lap <= 1 on the axis and the mirror identity holds (the open half is fine by least-ness of the fill).
        Choose the survivor whose axis column is pointwise least among those that pass.
      - Proof: a passing completion is an integer supersolution with the right data, so it is >= v_inf; the true
        survivor's completion is v_inf itself (cert: 0 cells differ). Hence, whenever the truth survives, it is the
        pointwise-least passing column. Exact; cost Theta(W^2) per survivor, so this is a check, not a polylog step.
      - The wrong survivors come in two kinds. ABOVE the truth (W = 1000's (188, 0), (187, 0)): they pass, and only
        minimality excludes them. BELOW the truth (e.g. W = 70 (13, 0, 47), 92 (17, 0, 62), 120 (23, 0, 81)): their
        fill fails on the axis (Lap > 1 on 41, 56, 63 axis rows, starting at row 8-20), so they are excluded by a
        local test on the axis, but only after the Theta(W^2) fill.
      - Without the fill (`minaxis.py`: just take the pointwise-least column; the survivors' columns turned out to be
        totally ordered in every width): c unique and correct rises from 1160 to 1245/1851 (extracted) and from 1098
        to 1450/2125 (blind). The truth is the least column in only 919/1806 and 1006/1921, because the
        below-truth survivors are common. That is a preference rule and is not counted as progress; it is listed
        to show the direction of the errors.
      - Table check of the exact rule [cert] (`selectfill.py 600`, logs/selectfill_600.log): 95 even widths in 60..600
        with >= 2 survivors (229 survivors, 155 passing). The least passing column gives the true c in 95/95 and is
        unique up to identical columns in 95/95; the truth survives in 88, and in 0 of those does the rule miss (no
        counterexample to the proof). In the 7 widths where the truth did not survive, the least passing column still
        has the true c.
      - **Shape of the refutation across W** [cert per width] (`certshape.py`, logs/certshape.log). Wrong survivors
        whose axis column lies above the truth; T = top level set of u - v (removable, one component each), full strip:

        | W | truth (b, yd) | wrong | max excess | T cells | rows x cols | scaled rows | scaled cols | area/W^2 |
        |---|---|---|---|---|---|---|---|---|
        | 606 | (114, 92) | (113, 0) | 22 | 6506 | 123 x 176 | 0.185-0.386 | 0.356-0.645 | 0.0177 |
        | 1000 | (189, 145) | (188, 0) | 24 | 13222 | 154 x 406 | 0.163-0.316 | 0.298-0.703 | 0.0132 |
        | 1000 | (189, 145) | (187, 0) | 43 | 7108 | 130 x 286 | 0.186-0.315 | 0.358-0.643 | 0.0071 |
        | 1500 | (283, 282) | (282, 0) | 1 | 43816 | 208 x 416 | 0.171-0.309 | 0.362-0.639 | 0.0195 |
        | 1994 | (376, 344) | (375, 0) | 32 | 211038 | 601 x 562 | 0.188-0.488 | 0.360-0.641 | 0.0531 |
        | 2008 | (379, 250) | (378, 0) | 126 | 580 | 4 x 148 | 0.187-0.189 | 0.464-0.537 | 0.0001 |
        | 2008 | (379, 250) | (377, 0) | 128 | 294 | 2 x 148 | 0.188-0.189 | 0.464-0.537 | 0.0001 |
        | 2502 | (472, 341) | (471, 0) | 131 | 73390 | 504 x 550 | 0.189-0.390 | 0.390-0.610 | 0.0117 |
        | 2950 | (557, 394) | (556, 0) | 163 | 30940 | 292 x 488 | 0.189-0.287 | 0.418-0.583 | 0.0036 |

        - Width Theta(W) in every case (0.07-0.41 W); height from 2 rows (2008) to 0.3 W; area not uniformly Theta(W^2).
        - Position fixed in scaled coordinates: T starts at row ~ b (0.163-0.189 W, the end of Y0's block on the axis)
          and is centred on the axis.
        - Max excess = b - yd of the truth in 6 of 9 (22, 1, 32, 131, 163 exactly; 126 and 128 vs 129; 24 and 43 vs 44
          at 1000).
        - T is only the top level set; smaller removable sets may exist (a removable subset of T need not be all of T).
      - **Height locality: band test** [cert per case] (`bandtest.py`; logs/bandtest_big.log,
        logs/bandtest_table_600.log). h = smallest half-height such that rows [b - h, b + h] (b = the candidate's OWN
        b, so no knowledge of the truth; all columns) contain a removable set of the wrong completion. Bisection is valid
        because removable sets are closed under union. Truth control: no removable set anywhere, every case.
        - Large widths: 606: 22; 1000: 56, 57; 1500: 48; 1994: 58; 2008: 2, 2; 2502: 65; 2950: 36. For W >= 1000, h
          stays in 36..65 (h/log2 W = 3.1..5.8), with no growth on these points; the band set is still Theta(W) wide
          (e.g. columns 218..783 at 1000).
        - Table, even W in 60..600 (65 above-truth cases): h ranges over 2..144, median 11. Over all 74 cases (table +
          large widths) thin strips (h <= 3) occur in 11 (W = 84, 150, 188, 204, 228 x2, 282, 320, 390, and 2008 x2),
          all of them the "no Y defect" alternative (b - 1 or b - 2, yd = 0).
        - Thin strips need a large true defect gap, (b - yd)/b in 0.21..0.37, but that is not sufficient: among the 33
          cases with (b - yd)/b >= 0.2, 11 are thin and 22 are not (h from 4 to 65). W mod 4, s0 mod 2, a1 mod 2, the
          number of Y0 cells and the candidate's pd do not separate them. No predictor yet [measured].
        - Verdict [measured]: on this sample the top step is local in height (h = O(log W) is consistent, but 7 large
          widths cannot distinguish it from O(1) or slow growth) and Theta(W) in width.
      - **Piece count of T with L29's exact segmentation** (`piececount.py`, logs/piececount.log; seg29 / L15
        segment.py, run on the strip without the quarter extension). Patches of v_inf meeting T (of all patches in the
        strip), and those covering >= 1% of T:

        | W | wrong | T cells | patches meeting T | >= 1% of T | patches in strip | unsegmented share of T |
        |---|---|---|---|---|---|---|
        | 606 | (113, 0) | 6506 | 4 | 4 | 49 | 38% |
        | 1000 | (188, 0) | 13222 | 15 | 15 | 133 | 14% |
        | 1000 | (187, 0) | 7108 | 15 | 11 | 133 | 19% |
        | 1500 | (282, 0) | 43816 | 16 | 14 | 296 | 49% |
        | 1994 | (375, 0) | 211038 | 33 | 6 | 420 | 22% |
        | 2008 | (378, 0) | 580 | 1 | 1 | 454 | 0% |
        | 2008 | (377, 0) | 294 | 1 | 1 | 454 | 0% |
        | 2502 | (471, 0) | 73390 | 18 | 4 | 481 | 12% |
        | 2950 | (556, 0) | 30940 | 16 | 5 | 602 | 22% |

        - For W >= 1000 the number of v_inf patches meeting T stays at 15-33 (1 for the thin strips) while the strip's
          own patch count grows from 133 to 602. The substantial ones (>= 1% of T) number 4-15. On these 9 cases the
          refutation meets a bounded-looking number of pieces [measured], not a growing share.
        - Caveat: segmented patches only (minseed 40, period <= 12); 0-49% of T is unsegmented, in up to ~90 small
          components. So the counts are lower bounds on the pieces involved, and 9 cases cannot distinguish O(1) from
          O(log W).
        - The W = 2008 thin strips lie in exactly ONE patch with no unsegmented cells: a single-piece event.
      - **Pre-registered test H_thin** (PREREG_HTHIN.md, logs/hthin.log): band refutation B_h in one patch iff h <= 3,
        on 27 yd = 0 cases with W in 1000..2950. Result: thin & one-patch 2, thin & multi 0, fat & one-patch 0,
        fat & multi 25. Supported by the stated criterion, but both thin cases are at W = 2008 (one independent event).
        Fat h: 10..208, median 48.
      - **Mechanism of thin refutations** [proved lemma + measured profile] (`thinmech.py`, logs/thinmech.log; 8
        cases: 4 thin, 4 fat).
        - Lemma [proved, from the removability criterion]: a two-row strip S (rows r, r + 1) is removable from u iff
          every cell has u >= 1, every interior cell has Lap u <= 0 (one neighbour outside S), and every end cell has
          Lap u <= -1 (two neighbours outside).
        - Axis profile [measured, 8/8]: on the axis u - v = 0 for y <= yd(true), then rises by exactly +1 per row from
          yd. When the rise is uninterrupted up to b (6/8), max(u - v) = b - yd: this is the observed "max excess =
          b - yd" law. At W = 1000 and 2008 the rise stops short (24 of 44, 126 of 129).
        - Thin (W = 1716, 1892, 1930): at rows b(true), b(true) + 1 the excess is maximal on a contiguous run of
          columns, and on that run Lap v = 1 (the central Y0 piece, Hessian (-1, 2, 0)) while Lap u = 0. So the
          interior slack 1 - Lap u is exactly 1 everywhere and the ends have slack 2: by the lemma the strip is
          removable, giving h = 2 and a single formula (Y0's) on all of B.
        - Fat (W = 1268, 1386, 1324, 1000): the same two-row run contains interior cells with slack 0 (Lap u = 1),
          i.e. u is not in the dyy-deficient state there; another piece crosses the ridge, the two-row strip is not
          removable, and the refutation needs more rows. (W = 2008 is thin but also has some slack-0 cells; its B is a
          shorter run inside the ridge.)
        - Size-matched control (PREREG_HTHIN.md part 4): 0/20 same-shape windows beside B are single-formula; B is the
          two-row slice of the central Y0 piece.
        - Axis profile [proved identity]: the axis columns are built from n_j = dyy on the axis, so u - v on the axis
          has second difference n_j(cand) - n_j(true): +1 at yd, -1 at b, -1 at pd_cand, +1 at pd_true, where
          pd_cand = pd_true - (b - yd) is an identity. With u - v = 0 at both ends this forces a trapezoid: 0 up to
          yd, +1 per row on [yd, b], flat on [b, pd_cand], -1 per row on [pd_cand, pd_true]. The "dyy deficit" at row b
          is exactly the candidate's Y0 block ending one row early (n_b = 1 vs 2). Checked: W = 1716 predicted plateau
          rows 324..339 at height 114 = computed; W = 1268 rows 239..396 at 94 = computed.
        - Off the axis (`thinmech2.py`, logs/thinmech2.log) [measured]: u's own patch at the ridge has the SAME
          Hessian (-1, 2, 0) as v's: u = v + (affine in y) on each side, and the ridge is a kink of u - v, not a new
          piece. Thin (W = 1716, columns xc - 20, - 50, - 80): u - v is a roof, +1 per row up to b, flat on b and
          b + 1, then -1 per row; so d^2(u - v)/dy^2 = -1 on both ridge rows, Lap u = Lap v - 1 = 0, slack 1, and the
          strip is removable by the lemma. Fat (W = 1268, same offsets): above b, u - v stays on the axis plateau
          (94, 94, ...): dyy(u - v) = 0 at b + 1, slack 0, not removable.
        - So the thin/fat split is whether, next to the axis, the least fill turns u - v down immediately above
          b + 1 (roof) or carries the axis plateau sideways. A two-row ridge is what an integer roof with slopes +1
          and -1 has. Not derived: which one the fill chooses, i.e. why the roof forms at 1716 and not at 1268.
        - In n_j terms (`offaxis_nj.py`, logs/offaxis_nj.log) [measured, 3 widths x 3 off-axis columns]: inside v's
          Y0 region off the axis, v has dyy = 2 on rows b..b+5 or more. There, u has dyy = (1, 1) on rows (b, b + 1)
          in the thin cases (W = 1716, 2254, at xc - 20 and xc - 60) and (1, 2) in the fat case (W = 1268, same
          columns). So thin = u carries a DOUBLE deficit line (two rows with n = 1 where v has 2) off the axis; fat =
          a SINGLE one. Bookkeeping [proved identity]: where v has no defect in the window, dyy(u - v) = n_u - n_v, so a
          double line turns the +1 slope of u - v into -1 (roof), a single one into 0 (plateau). Next to the axis
          (xc - 5) the thin u still copies the candidate's axis column (2 2 2 1 1 1 ...), while the fat u already
          has the second 2 at b + 1. So the split is set within a few columns of the axis. The axis plateau length
          pd_cand - b does not decide it (2254 is thin with plateau 373 rows; 1268 fat with 158).
          Still not derived: why the least fill puts one or two deficit rows there.
        - Is the choice local? (`localwindow.py`, logs/localwindow.log; orchestrator's route) [cert, exact window
          solves]: the window is columns xc-R..xc-1 by rows b-R..b+R. Its axis side is the candidate's column (known
          from n_j). The other three sides use one of two u-free frames: A = v_inf, or B = v_inf + the axis trapezoid
          copied sideways along each row. The window is solved exactly with cstrip, and the deficit rows are read at
          (b, b+1) in column xc-5. A control frame C = u reproduces u exactly at every R, so the solver and the window
          set-up are right.
          - Frame A (u - v forced to 0 at distance R) gives the double row. It is right for 1716 (R >= 32) and 2254
            (R >= 192), but wrong for the fat 1268 at every R up to 200, which is the largest R allowed by b = 239.
          - Frame B (the plateau forced sideways at distance R) gives the single row. It is right for 1268 at every
            R, and for 1716 at R >= 32, but wrong for 2254 at every R up to 400.
          - Reading: within these windows each frame imposes its own answer, so the choice is not decided by any
            u-free local data tested, up to R of order b. What decides it is u - v on the window frame, i.e. how far
            off the axis the candidate's excess survives. That is set by the whole fill. Nothing was pre-registered,
            because the step-1 match never happened.
        - B's horizontal extent: part 5 of PREREG_HTHIN.md (B = central Y0's column range) FAILED, 0/2: B is a
          centred proper sub-interval. Exploratory, from v alone: the first row above b where v's dyy drops below 2
          is a smooth function of the column offset with no feature at B's ends (r - b = 21 at W = 2254, 25 at
          2448), and B's half-width / b is 0.266 and 0.299. No v-only candidate for B's ends yet; nothing
          pre-registered.
      - Piece count of the refutation, first proxy (logs/axisfill_1000_pieces.log): the LARGEST removable set (whole
        domain) is 346532 cells for (187, 0) and 47560 for (188, 0). Constant-Hessian components on it: 172k and 31k,
        almost all tiny (the Ford mosaics), 238 and 102 of area >= 8. This proxy does not count L29 pieces (a Ford
        piece is a periodic mosaic, not one component) and is not evidence either way; a real piece count needs L29's
        piece segmentation.
  - Extraction-free coverage: Y0's top cell from the Y0-Y1 chain instead of the extraction (default mode now;
    a0 in {-xc, -xc+1}, b0 = b1 + (a0 + a1 + 1)/2):
    - the true s0 is among 1-2 chain candidates in 1273/1414 widths (W >= 60);
    - over 1298 widths (W >= 60 with a tangent Y1 cell), the true (b, yd) survives in 903 (70%) and c is unique and
      correct in 522 (40%);
    - W = 3001 picks up a spurious (562, 0, 2046) from the second top-cell candidate.
    So the blind version is weaker than the extracted-cell version (861/890 and 569/890).
  - L30 (second message) [proved there]:
    - The Y defect is a tie between two cells of the same piece, so it has no saddle and is not a contact. No second
      axis contact exists.
    - (b, yd = b) and (b - 1, no defect) are the same centre-column sequence. Only distinct MY values matter.
  - **Both sides combined** [cert on the table] (`combine.py`). Intersect the P-side cusp candidates (c' whose tangent
    P0(c') has a zero saddle with a stored P1 cell) with the Y-side top-step candidates:

    | Y0 top cell from | widths | Y side alone | P side alone | intersection = {c} | intersection empty |
    |---|---|---|---|---|---|
    | extraction | 890 | 569 | 318 | 800 (90%) | 65 |
    | Y0-Y1 chain (blind) | 983 | 522 | 346 | 834 (85%) | 73 |
    | extraction, full table 3..2964 | 1851 | 1160 | 639 | 1699 (92%) | 82 |
    | Y0-Y1 chain (blind), full table | 2125 | 1098 | 721 | 1833 (86%) | 103 |

    The first two rows are on 3..1479. Full table, `top_step.py` alone: extracted mode, true (b, yd) survives in
    1806/1851 and c is unique and correct in 1160; blind mode, 1921/2751 and 1098/2751 (154 widths skipped, no
    usable Y0/Y1 input).

    - The empty intersections are P-side misses: the c-cell of P1 is thin and not extracted (classify_failures.py).
    - So only about 25 widths stay genuinely ambiguous: two c values on both sides, e.g. W = 109 with {74, 75}.
    - W = 1000: Y side {681, 682}, P side {681, 683}; intersection {681}.
  - **s0 down the Y ladder** [proved from R1 + R2 wherever the contacts join tangent cells; checked on the table].
    - Y-chain formula: b_k - b_{k+1} = (a_k + a_{k+1} + 1)/2, with a_0 = -xc (or -xc + 1 at the odd-W crease) and
      b_0 = s0 - 1.
    - Hence s0 = b_K + sum_{k=0}^{K-1} (a_k + a_{k+1} + 1)/2 + 1.
    - So s0 is a fixed function of the Y ladder's wall-contact abscissae a_1..a_K plus the deepest transverse slope b_K.
      It is the mirror of the P-side formula for c (sec. 2.3).
    - Table (W >= 60): the formula reproduces the true s0 in 871/1298 widths along the longest tangent zero-saddle
      chain. That chain reaches depth K = 1..6 below Y0 (224, 469, 304, 207, 78, 16 widths). The failures are widths
      where some contact runs through defect (non-tangent) cells.
    - At what depth only corner data is needed: never, on this evidence. Each level contributes its own free
      contact abscissa a_k, which is the per-level free integer of sec. 2.4. Corner data fixes only the deepest terms.
      The a_k for small k (the top levels, where the integers are O(L)) carry the information. Their pin is the
      cusp/rung/wall selection of sec. 2.7 (farpin, blinddomain), which needs U* on a triangle.
  - Verdict: Y1 data plus the S(0) rung nearly closes the top step but not always. A residual binary-ish choice (defect
    present or not) remains, and it needs one more datum, e.g. a contact of the below-cell with P0's defect line or a
    side-cell contact.
* Remaining candidates for the missing equation per level:
  - integrality of the generated Farey pieces (rational solutions with denominators q^2 must be compatible with the
    periodic part's residues);
  - the closure where the P-side and Y-side Farey trees meet at the seam. This is the discrete analogue of L10's
    corner closure, the step that produces tau's cubic.

* Counting heuristic for where the missing equation lives [conjecture]. Each piece version carries 3 unknowns
  (beta, gamma); each contact or wall tangency gives 1 equation. If the full contact graph triangulates the region
  (each gap a triangle once the Farey pieces are included), then E is about 3V - 6. The system is then globally
  determined, like circle-packing rigidity (Koebe-Andreev-Thurston), even though every local 3-contact solve is
  free. On this reading the free integer per ladder level is fixed by the rigidity of the whole gap filling with its
  Farey combinatorics, i.e. by the seam closure (b). That is not a single local equation. A polylog algorithm then
  needs the gap filling to be computable along O(log W) Stern-Brocot levels without visiting all its pieces. Open.

### 2.6 The Y defect on the centre column is a tropical edge [measured on W = 1000..1019]
* Inside Y_0, v - Q is the minimum of a few integer affine functions. At W = 1000 its cells are:
  - (-501, -870, 125250) above row 145;
  - (-501, -871, 125395) below row 145;
  - side cells with x-slope one higher.
* The defect row is the difference of the constants: yd = 125395 - 125250 = 145.
* Geometry: the edge runs horizontally across the centre and turns at a vertex (x_V, yd) into a 45-degree edge down
  to a junction J. A vertical edge leaves the vertex upwards (tropical balancing).
* On W = 1000..1019, yd = y_J - (x_V - x_J) in every width with a Y defect.
* The below-cell is the cell that makes the Y0-Y1 and Y0-P0 contacts (sec. 2.3). So yd, like everything else, is set
  by the contact network.

### 2.8 The top step, consolidated: why wrong survivors fail, and what decides thin vs fat

This section collects the material spread across 2.7 into one argument, labelled as it goes. Notation:
- v = v_inf, the truth, with (b, yd, pd, c), and xc = W/2 + 1 (W even).
- A wrong survivor has candidate (b - 1, 0, c'), i.e. no Y defect, and u is its completion: the candidate's axis
  column (from L16's n_j pattern) plus the least fill of the half strip.
- D = u - v. A set A is removable from u iff u >= 1 on A and slack = 1 - Lap u >= the number of neighbours outside A
  at every cell of A.

1. Why u must be refuted globally [proved + cert].
   - Every passing completion is >= v. The least passing axis column is the truth (proved). It is checked
     95/95 on even W in 60..600 [cert].
   - A wrong survivor that passes is excluded only because it is not least, i.e. by a removable set of u. The top
     level set of D is always removable [proved].
   - Local laws cannot do this. The all-W theorem (2.4c) [proved, sympy] leaves one free integer per mirror level.
2. The axis trapezoid [proved identity].
   - On the axis both columns are built from n_j, so dyy D = n_j(cand) - n_j(true): +1 at yd, -1 at b, -1 at
     pd_cand, +1 at pd_true. The identity pd_cand = pd_true - (b - yd) holds.
   - So D on the axis is 0 up to yd, rises +1 per row to b, is flat on [b, pd_cand], then falls -1 per row. Its
     maximum is b - yd when pd_cand >= b.
   - Checked at W = 1716 and 1268 (plateau rows and height equal to the computed ones).
3. Bookkeeping off the axis [proved identity].
   - Where v has no defect row in a window of a column, dyy D = n_u - n_v row by row.
   - Inside v's central Y0 piece v has n = 2. So each row where u has n = 1 (a deficit row) lowers the vertical
     slope of D by 1.
   - Starting from slope +1 below b: two deficit rows at (b, b + 1) give a roof (slope -1 above); one gives a
     plateau (slope 0).
4. The strip lemma [proved].
   - A two-row strip S is removable iff u >= 1 on S, Lap u <= 0 at its interior cells and Lap u <= -1 at its two
     end cells.
5. The conditional thin theorem [proved, given its hypothesis].
   - Hypothesis: on rows b, b + 1 over a run of columns x0..x1, v is in the central Y0 piece (Lap v = 1), u has
     a double deficit row (Lap u = 0), u >= 1, and the end cells have Lap u <= -1.
   - Then by 4 the strip is removable. So the band test (rows [b' - h, b' + h], b' = b - 1 the candidate's own b)
     refutes u at h = 2, and the refutation lies inside one piece, Y0, by construction.
   - What is not proved is the hypothesis itself. That is the open "why" below.
6. Measured: double vs single deficit row [measured, `offaxis_nj.py`, 3 widths x columns xc-20, xc-60].
   - Thin (W = 1716, 2254): u has n = (1, 1) on (b, b + 1).
   - Fat (W = 1268): u has n = (1, 2).
   - The split is already present 5 columns from the axis. The axis plateau length pd_cand - b does not decide it
     (2254 thin with 373 rows, 1268 fat with 158).
   - Thin = the hypothesis of 5 holds on the run. Fat = some interior cell has slack 0 and the refutation needs
     more rows (h from 4 to 251 on the table).
7. Pre-registered outcomes (PREREG_HTHIN.md).
   - H_thin (part 1): supported, 2/0/0/25, but both thin cases are one event (W = 2008).
   - H_thin by patch labels (part 2): FAIL as scored. Both failures were tie-cell artefacts (axischeck); the
     score stands as recorded.
   - H_thin' exact formula (part 3): SHORT. 3 of the 8 target thin widths in the 4 h wall (1716, 1892, 1930).
     All 3 are single-formula, against 0/39 fat.
   - Size control (part 4): 0/20 same-shape windows beside B are single-formula. So B is the two-row slice of
     central Y0, not a generic small strip.
   - Column prediction (part 5): FAIL 0/2 (W = 2254, 2448). B is a centred proper sub-interval of central Y0,
     not its full column range. The run was stopped by hand once the result was decided.
8. Negative: the choice is not local for u-free frames [cert window solves, measured reading; `localwindow.py`].
   - Window: columns xc-R..xc-1 by rows b-R..b+R, with the candidate's axis column on its axis side.
   - Frame v_inf gives the double row at every large R and is wrong for 1268 at every R <= 200. Frame "v +
     trapezoid sideways" gives the single row and is wrong for 2254 at every R <= 400. The control frame u
     reproduces u exactly.
   - So what decides it is D on the frame, i.e. how far off the axis the excess survives. That is a property of
     the whole fill. This is evidence of non-locality for these frames, not a proof that no local rule exists.

What the c(W) recursion can and cannot take from this.
- Can:
  - At the top step the survivors are decided by global minimality. The exact selector "least passing axis
    column" [proved] costs Theta(W^2).
  - Thin refutations are single-piece events (5) whose cause is a double deficit row in Y0. When they happen,
    the decision is visible in two rows.
  - c = 2W + 2a1 + b1 [proved from R1 + R2] holds at every level, so only the free integers matter.
- Cannot:
  - Nothing here computes the free integer at the top step in polylog time.
  - Thin vs fat, and B's extent, depend on D on a frame of size of order b.
  - The fat refutations meet 4-15 substantial pieces at band height up to about 0.1 W.
  - So a polylog recursion would need a cheap surrogate for the fill's off-axis decay of D, and none has been
    found. Every u-free proxy tried so far fails on 1 of 2 or 3 widths: the Y0 column range, v's Y/P transition
    row, the plateau length, and the two local frames.
- Follow-up, the c-only route (PREREG_CSEP.md, `ctable.py`, `csep.py`):
  - The ambiguity in c at the top step is always two consecutive values: {c - 1, c} in 606 widths, {c, c + 1} in
    85, out of 691 [cert, ctable].
  - A P0-P1 zero-saddle separator was fixed before any evaluation. Calibration: 237 right, 0 wrong of 321.
    Pre-registered holdout: 278 right, 0 wrong of 370, 92 undecided. PASS.
  - With the widths where c is already pinned, c is decided in 1675 of 1851 tested widths with none wrong. This
    uses level-1 cells extracted from v_inf, so it is a level-1 -> level-0 step, not a from-scratch value.
  - Why level 0 is decidable and level 1 is not, by the same means [proved/cert by citation]:
    - The P1-P2 (and Y1-Y2) chain zero saddle is one of the laws in 2.4b. With wall touch, both chains and the rung,
      level k given level k+1 still has 4-5 survivors on average at k = 1, never one [cert], and Theta(W) at
      mirror levels for every W [proved, 2.4c]. So "P1 from P2 by chain laws" cannot pin P1, and it was not tested
      again.
    - Level 0's candidates come from somewhere else: the centre column. L16's n_j pattern sums to g(xc) (c' from
      R = g(xc) - MY, and the slope identity b + c' - [yd > 0] - [pd' > 0] = -1 - s0). That is a global
      axis-sum identity, and one chain law (P0-P1) then cuts the finite set.
    - So what decides c is the axis-sum identity plus one chain law. A recursion one level down needs a level-1
      sum identity. The conjecture for that is stated before testing (below).
  - Conjecture L1-sum [conjecture; stated before any test; to be checked on existing widths as a CONSISTENCY
    CHECK, not a prediction]:
    - Setting. At level 0, the P0-Y0 rung saddle lies on the centre column, at row b + 1/2 (top_step). That column
      meets only Y0 (n_j = dyy = 2) and P0 (n_j = 1), apart from the defect rows yd and pd. And
      g(xc) = v(xc, 0) = sum_j j n_j, which is the axis-sum identity.
    - Conjecture. Let x1 be the column of the P1-Y1 rung saddle (exact rational saddle of the stored tangent
      cells, rounded to the nearest column). Then column x1 of v_inf, from row 1 to the top of the support,
      meets only Y1 and P1:
      - dyy = 2 on rows 1..b1 and dyy = 1 on rows b1 + 1..c1;
      - except at most 2 defect rows (one in each block), where c1 is the last nonzero row of the column and b1
        the last row of the 2-block.
    - If true, g(x1) = sum_j j n_j(x1) is a level-1 axis-sum identity, i.e. one global equation in (b1, yd1, pd1,
      c1) of the same form as level 0's. It would be the extra equation that 2.4b/2.4c say the local laws lack.
    - Ways it can fail (each would be reported as such):
      - the column crosses other pieces, i.e. dyy outside {1, 2} on more than 2 rows: Ford webs between Y1 and P1,
        or Y0/P0 near the top;
      - the 2-block and 1-block are not contiguous.
    - Check: `l1sum.py`, on every width whose v_inf dump is in hand, reporting per width the dyy multiset along
      column x1 and the count of rows outside the pattern.
    - Result: FALSE as stated [measured consistency check, `l1sum.py`, logs/l1sum.log, 85 widths with dumps,
      W 606..2950].
      - Level 1, 430 saddle columns: rows with dyy outside {1, 2} number 82..401, median 242, about 20% of the
        column. The column runs up to the top row of the whole support (e.g. 681 at W = 1000) and crosses many
        pieces, not just Y1 and P1.
      - Level-0 control, 166 columns: the rung saddle sits 3.5 columns off the axis (e.g. x = 497.5 at W = 1000).
        Off-pattern rows there number 1..6, median 1. My strict pattern test also rejects these columns, because
        of a few alternating rows next to row 0, but the contrast with level 1 (1 vs 242) is the point.
      - Reading: the centre column is special because the mirror symmetry puts the Y0-P0 rung on it, and no
        other piece reaches it. Off the axis every column crosses the deeper ladder and the webs, so the axis-sum
        identity has no column analogue at level 1. A level-1 sum identity would have to run along a curve that
        stays inside Y1 and P1 (if one exists), not along a grid column. Not attempted.
  - Conjecture S-sum (the seam analogue) [conjecture; stated before any check; checked as a CONSISTENCY CHECK on
    the dumps in hand, not a prediction; time-boxed]:
    - Transport of the level-0 proof. Level 0 is the line fixed by the mirror x -> W + 1 - x (the axis). Along it
      dyy takes one value per piece (Y0: 2, P0: 1) with isolated defect rows, and the telescoping identity
      f(0) = sum_{i=1}^{N-1} i Delta^2 f(i) - (N - 1) f(N) + N f(N - 1) turns the boundary data into one global
      equation. At level k, the mirror is the swap of L29's corner coordinates. U = X(X - L) + v has Hessians
      Y_k = (1, 2, -k) and P_k = (2, 1, -k), which the swap exchanges, and its fixed line is the seam through the
      corner.
    - Along the lattice diagonal z_i = (x, y) = (i, i) from the corner (v = 0 there), the second difference of v is
      Delta^2 = d^T H d - (X(X - L) part) = 1 - 2k on BOTH Y_k and P_k: -1 at level 1, -3 at level 2, ..., and 1 at
      level 0. So along the seam the pieces of a level cannot be told apart, but the levels can.
    - Conjecture: for i from 1 up to min(xc - 1, c), the sequence Delta^2 v(i, i) consists of contiguous blocks with
      values 1 - 2k, with k decreasing outward (deep levels near the corner, level 0 last). Apart from the blocks
      there are at most 2 defect positions per block boundary (the analogue of yd and pd) and possibly a web zone
      at the corner end.
    - If true, the telescoping identity on this path is one global equation in the block boundaries i_k (the
      seam crossings of the levels) and the defect positions. That is the level-transported axis-sum identity.
    - Fails if the diagonal sees values outside {1 - 2k} on long stretches (webs or Ford pieces on the seam), or if
      blocks of different k interleave.
    - Check: `seamsum.py` (run-lengths of Delta^2 v along (i, i), counts of off-pattern positions, and a numerical
      check of the telescoping identity as a sanity test).
    - Result: FALSE as stated [measured consistency check, `seamsum.py`, logs/seamsum.log, 86 widths with dumps].
      - The telescoping identity holds on every width (sanity check: it is an identity).
      - Off-pattern positions (values not of the form 1 - 2k): median 49.3% of the path, range 46.5-52.3%.
      - The path has about 500 runs, most of length 1 to 3. Near the corner the values alternate between
        neighbouring integers (-18, -15, -16, -13, ...). That is the signature of the Ford/Farey web pieces with
        fractional Hessians that sit on the seam (2.5), not of a few integer ladder blocks.
      - Long 1 - 2k blocks do exist and are ordered (-7, -3, -1, ..., 1 at W = 2950), but they cover only part of
        the path.
      - Reading: the seam is where the two mirror Farey trees meet (2.4). The integer ladder pieces do not reach
        it. The lattice diagonal crosses the webs on about half its length, so the transported identity carries
        about N/2 unknown web terms instead of 2 defect rows, and gives no usable equation.

### 2.8b Route 2: closed-form web terms along the seam (orchestrator's push, time-boxed about 4 h)

Step 1 conjecture S-web [conjecture; stated before any check]:
- Widths fixed in advance: W = 606, 1000, 1500.
- Data: v's exact segmentation (piececount.segment with patch data, as axischeck.segment_full).
- Labelling a patch with v-Hessian (v_xx, v_yy, v_xy). These are the U-Hessians of 2.4 minus (2, 0, 0).
  - Y-Ford p/q: (1/q^2 - 2, 2, -p/q).
  - P-Ford p/q: (1/q^2 - 1, 1, -p/q).
  - Side-wall Farey p/q: (0, 1/q^2, -p/q).
  - Integer ladder pieces are the q = 1 cases: Y_k (-1, 2, -k) and P_k (0, 1, -k).
- Claim: on the diagonal path (i, i), i = 1..min(xc - 1, c), every maximal run of off-pattern positions (Delta^2
  not of the form 1 - 2k, as in seamsum.py) has each of its cells, and the cells i - 1 and i + 1 that Delta^2 uses,
  either inside one segmented patch of one of these forms (label p/q), or at a junction of two such patches whose
  labels are Farey neighbours (|p q' - p' q| = 1).
- Scoring: per width, the share of off-pattern runs that satisfy the claim. A run touching an unsegmented cell, a
  patch of another form, or non-neighbour labels counts against it. The claim holds if 100% of runs satisfy it.
  If the share is below 90% in any width, step 1 fails and the route stops (orchestrator's rule: stop early).
- Script `seamweb.py`, log logs/seamweb.log.
- Result: step 1 FAILS by its stated scoring, so the route stops here [measured, logs/seamweb.log].
  - The claim holds for 2/50 runs (606), 13/84 (1000) and 32/127 (1500), i.e. 4-25%, far below the 90% bar.
  - Main cause, a measurement limit: 45-75% of the diagonal cells are unsegmented (227/302, 294/499, 334/749).
    The exact segmentation (minseed 40, period <= 12) does not resolve the small, high-q pieces near the seam.
  - Not only a measurement limit: even among runs whose cells are all segmented, some meet patches outside the
    three Ford/Farey forms (12 runs). Examples of v-Hessians: (-2/3, 3/4, -1/2), (-8/9, 73/81, -17/27) and
    (-8/11, 25/33, -5/11); in U, add (2, 0, 0). These are seam pieces of the kind listed in 2.4 ((37/36, 1, -1/6)
    etc.), not Ford pieces. So "every off-pattern run is one Ford piece or a Farey-neighbour junction" is false
    on the segmented part.
  - Positive by-product: the labelled pieces on the diagonal are all P-Ford (p/q = 0/1, 1/2, 1/1, 2/3, 3/2, 5/3,
    3/4, ...). So the lattice diagonal runs on the P side of the seam at these widths.
  - Consequence: steps 2-3 (crossing sequence vs S(c), closed-form identity) were not run. A web-term closed form
    along the seam would first need (i) a segmentation that resolves high-q pieces, and (ii) a catalogue of the
    non-Ford seam pieces with their own quadratics. Both are outside this time box.


### 2.8c Piece-level refutation test (sec. 4 item 0; orchestrator's task). Test fixed here before any run.

Question: can the minimality refutation of every above-truth candidate be certified by a removable set that is a
union of whole piece domains?

Candidates (u = the candidate's completion, exactly as axisfill/selectfill: the candidate's axis column from L16's
pattern, the least fill of the left half by cstrip, mirrored):
- W = 1000: the two above-truth top_step survivors (188, 0, 681) and (187, 0, 682). The truth is (189, 145, 681).
- W = 600: top_step has a unique survivor there (the truth, (112, 0, 409)), so there is no above-truth survivor.
  To make W = 600 non-vacuous, test the natural above-truth alternatives of the same kind as every wrong survivor in
  the table: (b, 0, c') for b = 111, 110, 109, with c' = least n with T(n) >= R minus 1 (top_step's rule). A
  candidate is included only if its completion PASSES (Lap <= 1 on the axis, mirror identity) and is >= v_inf
  pointwise, i.e. it is above the truth and only minimality excludes it. Failing candidates are listed and
  skipped.

Piece domains (domains of v_inf's pieces, i.e. the truth's piece model, as in L29):
- W = 600, model L29: the records of lines/L29/data/w600_owner.npz (L29 branch, commit 210cada). Domain = the
  owned cells of one record. Quarter (row, col) maps to strip cell (y, x) = (row + 1, col + 1). The script asserts
  this mapping by checking every record's exact formula against X(X - L) + v_inf on its owned cells. The right half
  gets the mirror images as separate domains (x -> W + 1 - x).
- W = 600 and 1000, model seg: L15/L29's exact segmentation (piececount.segment, minseed 40, period <= 12) of
  v_inf's strip. Domain = one patch's owned cells, on the full strip.
- In both models a domain is also tested at the finer grain of its 4-connected components ("components" variant).
  Cells owned by no domain (residue, creases, small or long-period pieces) can never be in a union of domains.

Removable (same test as sec. 2.7): A is removable from u iff u >= 1 on A and, for every cell of A,
slack = 1 - Lap u >= the number of its 4-neighbours outside A. Removable sets are closed under union, so the
largest removable union of domains is found by pruning at domain granularity:
- start from all domains;
- repeatedly drop every domain that contains a violating cell (u < 1, or slack < neighbours outside the current
  union);
- the fixpoint is the largest removable union of domains (possibly empty).
- The cell-level largest removable set R (pruning by cells) is also reported, with how many domains it covers fully
  and partly, and how many unowned cells it uses.

Criterion, per candidate and model:
- PASS iff the largest removable union of domains is nonempty. The answer is YES for a width iff every included
  candidate passes in the stated model.
- On a NO, report the smallest failing case: the candidate with the smallest R, its R (cells, rows x cols), and the
  domains R cuts.
- Expected outputs are fixed by the committed log. Script `piecerefute.py`, log logs/piecerefute.log.
- Scope: two widths, these candidates, these two domain models. Neither answer proves a wall in general.

Result: NO at both widths, in every model and at both grains [cert: exact integer completions and pruning;
`piecerefute.py`, logs/piecerefute.log, about 1.5 min].
- Inclusion:
  - W = 600: (111, 0, 409) passes and is above the truth (it has the true c). (110, 0, 409) and (109, 0, 410) fail
    the axis test and are not included.
  - W = 1000: both survivors are included.
  - The L29 mapping was checked exactly on 48046 quarter cells.
- Largest removable union of whole domains: EMPTY for every included candidate, in model L29 (W = 600, 90 records
  / 212 components) and in model seg (W = 600, 54 / 55; W = 1000, 133 / 163).
- What the cell-level refutation R looks like:
  - W = 600 (111, 0, 409): 2734 cells, rows 112..184, columns 263..338. It uses 2486 unowned cells (L29) and
    cuts 2 domains (L29 record 2 and its mirror: U-Hessian (2, 1, 0), i.e. P0; 124 of its 3521 cells), with 0
    domains whole.
  - W = 1000 (188, 0, 681): 47560 cells, 21778 unowned, 3 domains whole, 26 cut.
  - W = 1000 (187, 0, 682): 346532 cells, 87004 unowned, 40 domains whole (50 components), 30 cut.
- Smallest failing case: W = 600, (111, 0, 409). Its refutation is mostly residue/crease cells that belong to no
  piece domain, plus a 124-cell slice of P0 (and its mirror). No piece is removed whole.
- Exploratory follow-up, not part of the fixed test (`piecerefute_extra.py`, logs/piecerefute_extra.log): even
  when every unowned cell may join freely as its own singleton, the largest removable union is empty in model seg
  at both widths. In model L29 at 600 it is 162 cells, all unowned (rows 112..171, columns 294..307 around the
  axis), with 0 domain cells. So the refuting sets cut through pieces. They are not unions of whole pieces even
  modulo the unowned residue.
- Scope and reading:
  - For these widths, candidates and v_inf piece models, minimality is not certified at piece granularity. The
    refutation lives on the residue/crease cells and on partial slices of pieces. So the piece-level algorithm of
    sec. 4 item 0, in this form (remove whole v_inf pieces), does not exist here.
  - Not tested: domains taken from the CANDIDATE's own piece model (u's segmentation), or certificates with
    lowered pieces (a piece replaced by a different quadratic rather than lowered by 1). Neither answer proves a
    wall in general.
  - No cost estimate is given, since the answer is no.


### 2.9 Closing summary of the L31 line (top step and recursion)

What is established:
- c = 2W + 2a1 + b1 at the top, from R1 (tangency) + R2 (zero saddle) [proved identity]. The full table
  W 3..2964 obeys (C) [cert].
- The local laws leave one free integer per mirror level for every W and k [proved, sympy, 2.4c]. The bottom-up
  self-pin with wall touch, chains and the rung never pins a level [cert, 2.4b]. Cross-level scaling is excluded by
  collision certificates [cert, 3.6].
- The top step is decided by global minimality. The least passing axis column is the truth [proved], checked 95/95
  [cert]. Wrong survivors are refuted by removable sets of width Theta(W) (certshape). The thin ones are two-row
  slices of central Y0, explained by the strip lemma, the axis trapezoid and the double deficit row (2.8: proved
  pieces, measured trigger). The trigger is not local for u-free frames (localwindow).
- c-only route: the c-ambiguity is always two consecutive values [cert]. A P0-P1 zero-saddle separator passed a
  pre-registered holdout, 278 right, 0 wrong of 370, and pins c in 1675/1851 tested widths. It uses level-1 cells
  extracted from v_inf, so it is a level-0/level-1 consistency step, not c from equations. Extending it to the
  pd' > 0 partner form failed calibration.
- Why level 0 is special: it carries an axis-sum identity (the centre column meets only Y0 and P0). Its two level-1
  transports both fail as consistency checks: the column through the P1-Y1 rung (median 242 off-pattern rows) and
  the seam diagonal (about 49% off-pattern positions, the Ford webs).

What this means for a polylog c(W):
- No recursion was found. Every equation that local or ladder-level data supply leaves a free integer per level.
  The only extra global equation identified, the axis sum, exists only at level 0.
- A polylog algorithm would need either a summation identity along a path that avoids the webs at every level, or
  a closed form for the web contributions along the seam (the README's tau seam theory is the natural input). Both
  are open.
- Nothing here is a machine proof that no recursion exists. The negative results are the theorem 2.4c and the
  certificates above, each scoped as stated.

## 3. Recursion tests

### 3.1 Linear correlation with W' = round(lambda W) [measured, W 300..1210]
* Observables: yd/L, pd/L, b - beta L, delta = c - hL, MY excess.
* Max |r| over the 5x5 matrix:
  - 0.055 for W' = round(lambda W) (n = 827);
  - 0.051 for round(lambda L) - 1;
  - 0.059 for round(W/lambda) (n = 330);
  - 0.095 for round(mu W) (n = 82).
* Controls: W-1 and W-2 give |r| up to 0.52.

### 3.2 Collision certificates [cert, given the table] (`recur_tests.py`)
Output at W from input at W' = round(lambda W). Each excluded class has an explicit witness pair.
* EXCLUDED:
  - c(W) - floor(hL) <- (c - floor(hL))(W'), W mod m, for m = 1, 2, 4, 12;
  - [yd(W) = 0] <- ([yd(W') = 0], [pd(W') = 0], W mod m), for m = 1, 2, 4, 12;
  - c(W) - c(W-1) <- (the two increments of c at W', W mod 2);
  - yd(W) <- (yd(W'), W mod 2);
  - MY(W) - T(round(beta L)) <- (the same at W', W mod 2).
* NOT excluded: MY(W) <- (MY, b, yd, pd, c)(W'), W mod 2. The inputs never repeat, so the test is vacuous.
* This is the limit of collision certificates: inputs carrying about log W bits never repeat. Such classes need a
  structural argument instead.
* Bottom-up with Beatty digits: level k <- (level k+1, floor(s L) for the fitted slopes s of level k), with offset 0.
  Excluded at k = 1..4, but only for those slopes and that offset, so this is a weak negative.

### 3.2b Residue-class Beatty exclusions by L28 [cert, L28 c55c35e, lines/L28/PREREG_L31.md, on this table at 34665c7]
* L28 scored formula classes on this table. a1, b1, the Y_k and P_k slopes, yd, MY and b are not residue-class
  Beatty sequences floor(alpha W + beta_r), r = W mod m, for any m <= 12.
* Also from L28: a1 + (W+1)/2 lies in [1, 4] on the table (W <= 1479). With (C), c = W - 1 + 2r + b1 exactly, where
  r = a1 + L/2. But r is not bounded: r = 12.5 at W = 4800 (sec. 2.3). a1 = -0.4976 L + O(1), so r grows like
  0.0024 L. Hence P1 touches the side wall at y = -b1 = W - c - 1 + 2r, about 0.3234 L. That is NOT (1 - h)L = 0.3186 L,
  so an earlier remark linking it to the 1 - h periodogram peak is withdrawn.

### 3.3 Cell-level self-similarity of the corner fails [cert] (`corner_cert.py`, about 3 min)
* Lap v is unchanged by adding any harmonic integer function (a x + b y + k xy). So
  "v_W' = v_W + affine + k xy on the corner square of side r" is exactly "Lap v_W' = Lap v_W there".
* W = 1000: the maximum over W' in [450, 700] of the agreement radius is 25, at W' = 518 and 519
  (round(lambda W) = 520). Witness: (y, x) = (9, 26), with values 0 vs 1.
* Neighbouring widths agree further: r(1000, 1001..1003) = 73.
* The webs look alike between W and lambda W. The difference is in the defect lines inside the uniform pieces.

### 3.3b Summary: the renormalisation is exact deep in the ladder and broken near the top
* Cell level: exact lambda-self-similarity of the corner configuration holds only on O(1) squares. Here: side <= 25 at
  W = 1000 (sec. 3.3). L30's corner_check (WINDOW.md 4.1): side 13, 3, 9, 22 at W = 100, 150, 200, 400, using
  f = v_W + x(W'-W) - xy with W'+1 ~ (W+1)/lambda.
* Piece level: tangent(fam_k)(W) = tangent(fam_{k-1})(W') holds for 57-100% of widths at k >= 3. It fails at k = 1
  (0-1%) and mostly at k = 2 (10-12%) (sec. 3.4).
* No single partner W' reproduces all levels >= 3 (sec. 3.4 (C)).
* So the renormalisation W -> lambda W is exact deep in the ladder and broken near the top. The window, i.e. c, lives
  at the top: c = 2W + 2a1 + b1 reads it from level 1.

### 3.4 Piece-level renormalisation [measured hit rates; cert for the exclusions] (`ladder_tests.py`, table 3..1479)
* (A) Hit rate of tangent(Y_k)(W) = tangent(Y_{k-1})(W') for some |W' - round(lambda W)| <= 12:

  | level k | Y | P |
  |---|---|---|
  | 1 | 0/1299 | 17/1347 |
  | 2 | 117/1173 | 152/1245 |
  | 3 | 621/1082 | 611/1020 |
  | 4 | 703/861 | 682/847 |
  | 5 | 536/542 | 556/556 |

  - Exact piece identity under W -> lambda W holds only deep in the corner, where the integers are small. A slowly
    varying small integer matches somewhere in a 25-wide window easily.
  - At level 1 exact identity is impossible for large W [proved, given the measured linear growth of the slopes]. It
    would force W'/W -> a_1/a_0 = 0.587 and W'/W -> b_1/b_0 = 0.545 at once.
* (B) Same-W maps.
  - "Shallower from deeper" (Y_k <- Y_{k+1}, P_k <- P_{k+1}, with or without W mod 2): EXCLUDED at every level.
  - "Deeper from shallower" using tangent cells only: EXCLUDED, including the joint (Y, P) map for k = 2..4.
  - With all cells it is consistent (sec. 2.4 D).
* (C) **Literal conjecture form.** For W >= 600, is there one W' in [0.42W, 0.68W] whose ladder at levels >= k0 - 1
  equals the ladder of W at levels >= k0?

  | k0 | tangent cells | all cells |
  |---|---|---|
  | 2 | 0/880 | 0/880 |
  | 3 | 2/880 | 0/880 |
  | 4 | 271/880 | 70/880 |
  | 5 | 687/712 | 606/712 |

  So "the deep ladder at W is the ladder at some smaller width" is false from level 3 up [cert on the extracted
  cells; the tangent-cell column is robust to extraction].
* Rounding offsets x_{k+1} - lambda x_k span 3-4 units at levels 1-3. There is no "x_{k+1} = round(lambda x_k + const)"
  rule at the levels that matter.

### 3.5 No Pisot base among the natural ones [cert: `algebra.py`; scoped consequence cited]
* Exact minimal polynomials:

  | number | minimal polynomial | note |
  |---|---|---|
  | lambda | 7x^3 - 10x^2 + 11x - 4 | |
  | 1/lambda | 4x^3 - 11x^2 + 10x - 7 | conjugates of modulus 0.9539 |
  | mu | 7x^3 - 26x^2 + 27x - 4 | |
  | 1/mu | 4x^3 - 27x^2 + 26x - 7 | |
  | tau | 2x^3 - x^2 - 3x - 2 | |
  | tau^2 | 4x^3 - 13x^2 + 5x - 4 | |
  | 2 tau | x^3 - x^2 - 6x - 8 | monic; conjugates of modulus 1.527 |

* So 1/lambda, 1/mu, tau and tau^2 are not algebraic integers, and 2 tau is an algebraic integer but not Pisot.
* [cited: Berend-Frougny 1994, Math. Systems Theory 27, 275-282, as restated in Frougny's survey; librarian
  WALLS.md sec. F5] If beta is not Pisot and the alphabet contains {0, ..., floor(beta) + 1}, normalisation in base
  beta is not computable by a finite transducer. The statement is about greedy real beta-expansions only.
* Scoped consequence: for beta = 1/lambda, 1/mu, tau, tau^2 or 2 tau, no finite transducer normalises greedy
  beta-expansions. So a recursion that works by normalising a greedy beta-expansion of W in one of these bases with a
  finite transducer is excluded.
* This says NOTHING about:
  - the nested ladder recursion of sec. 2.4 (one digit per ladder level with carried integer data);
  - recursions that iterate W -> round(lambda W) with carries;
  - non-greedy, Ostrowski-type or integer-lattice numerations;
  - Farey / Stern-Brocot-indexed recursions;
  - transducers with counters.
  None of those is excluded by anything in this section.
* Also relevant to L28's K7: Z[tau] is not a lattice, because tau is not integral.
* Arithmetic of Q(tau) [cert: `units.py`, PARI with bnfcertify, so unconditional]:
  - Q(tau) = Q(sigma), sigma = 2 tau. Discriminant -431, class number 1.
  - Fundamental unit eps = 21 sigma^2 + 51 sigma + 49 = 470.917..., minimal polynomial x^3 - 471x^2 + 39x - 1,
    conjugates of modulus 0.0461. So the only Pisot units > 1 of the field are eps^n, n >= 1. Any unit (substitution)
    inflation in this field has ratio >= 470.9.
  - Prime ideals: 2 = p_a p_b p_c (three primes of degree 1), and 7 = q_7 q_7' (degrees 1 and 2). Factorisations:
    tau = p_c / p_b; lambda = p_c^2 / q_7; mu = p_b^2 / q_7; tau^2 + tau + 1 = q_7 / p_b^2; h = p_47 / (2 p_13).
  - [proved, determinant trick] If lambda M is contained in M for a nonzero finitely generated Z-module M in Q(tau),
    then lambda is an algebraic integer. lambda has a pole at q_7 and 1/lambda a pole at p_c, so no lattice of Q(tau)
    is invariant under lambda or 1/lambda.
  - So an exact discrete lambda-renormalisation must carry rounding data: the denominators at q_7 and the 2-adic part.
    That matches what the ladder shows: one rounding digit per level (sec. 2.4).

### 3.6 Cross-level scaling a_k ~ a_{k+1}/lambda + bounded correction [cert: collisions] (`scaling_test.py`, logs/scaling_test.log)
* lambda = tau^2/(tau^2 + tau + 1) = 0.51996. Residual a_k - a_{k+1}/lambda on the tangent Y cells (5%..95%):
  k = 0: 18..171 (median 97); k = 1: 4..31; k = 2: 0..7.6; k = 3: -1.7..3.9; k = 4: -2.0..3.0; k = 5: -1.8..1.9;
  k = 6: -1.2..1.6. P side similar (k = 0 median -92). So the scaling is good to O(1) at depth and broken at the top
  (residual Theta(W) at k = 0, as in sec. 3.3b).
* A bounded correction does not give uniqueness even at depth: the residual spans about 4-6 integers at k = 3..5,
  i.e. 2-3 survivors per level after the parity condition of sec. 2.4c.
* Collision certificates: the true a_k is not a function of a_{k+1}, nor of (a_{k+1}, b_{k+1}), nor of
  (a_{k+1}, W mod 2), at any level k = 0..6 in either family (e.g. Y, k = 3: 223 inputs (a, b)_{k+1} with 2-4
  distinct true a_k). So no rule a_k = f(level k+1 tangent data), with any correction, is exact.
* Not excluded: rules that also read deeper levels, W itself beyond its parity, or the non-tangent cells.

## 4. Next steps
0. The top step is decided by minimality (sec. 2.7, axisfill). A polylog route must replace the Theta(W^2) completion
   by a piece-level one: complete a candidate in the L29 piece model (O(polylog) pieces) and test passing and
   minimality on pieces. The above-truth survivors need a removable set of diameter >= ~W/7, so a piece-level
   removable-set certificate (a union of piece domains) is the natural object. Untested.
1. With L29's binding cells (binding_600.jsonl): find which cells exclude the wrong members of the P1 family, and
   whether they lie within O(1) of the P0-P1 cross point. If they do, the free integer per level is decided by a local
   inequality test, and the ladder recursion (O(log W) levels, each with a Farey generation step of depth O(log W)) is
   a candidate polylog algorithm. Pre-register c(W) only then.
2. Seam closure (b): the P-side and Y-side Farey trees meet at the seam through the trace-1/12 family. Write its
   zero-saddle equations with o = min p + 1/24 and test them as a predictor of the realised branches at W = 600 and
   1000, as in sec. 2.7.
3. Proofs: R1, R2, (C) are identities given the rules. The rules themselves (tangency at -1/8, zero-saddle contact of
   envelopes) are [cert]/[measured] and need a proof, presumably from least action and the LPS odometer structure
   (L23, L27).
