# L31: looking for a recursion behind c(W)

Labels: [proved] short argument given here; [cert] exact computation by a committed script; [measured] observation on
the stated data; [conjecture]; [cited]. Data dependency: every [cert] on the table assumes hs.c's certified v_inf
(L16 NOTES sec. 2), which the scripts recompute on demand.

## 0. Status after milestone 1

* Table: certified v_inf for every W in a contiguous range (now 200..1210 committed; 200..2964 running), with the centre
  column data (c, MY, b, yd, pd, s0) and the integer data of the side-wall and top-wall ladder pieces P_k, Y_k.
* No recursion found yet. What is excluded so far, and what is not, is in sec. 3.
* Positive structure (sec. 2): the ladder pieces are integer quadratics (tropical minima of a few) linked by two EXACT
  local rules, tangency to the wall and a zero-saddle contact between neighbours. Consequence [proved from the two
  rules; hypotheses hold in 938/1011 widths, formula true in all 938]: **c(W) = 2W + 2 a1 + b1**, where (a1, b1) are
  the slopes of the first side-wall ladder piece P1 (it touches the side wall at y = -b1). So c is fixed by one piece
  one level down the ladder, and the contact rules leave about one free integer per level.
* An algebraic obstruction [cert + cited]: none of the natural bases (1/lambda, 1/mu, tau, tau^2, 2 tau) is a Pisot
  number, so a finite-transducer recursion "in base 1/lambda" of the standard kind cannot exist (sec. 3.5).

## 1. Pipeline (all under lines/L31/)

* `run_range.sh W1 W2 WORKDIR`: compiles lines/L16/hs.c, runs its certified scan W1..W2 (seeded by hs.c's `scale`
  mode from a certified W=1000 solution when W1 > 200; any guess gives the same certified answer), dumps each v_inf,
  runs `extract.py` on it and deletes it. Cost about 0.3 s per width at W=700, 3-5 s at 1700, 15-25 s at 2900
  (4 cores shared).
* `extract.py`: per W, the centre column (L16 definitions) and, for the left half, the ladder pieces
  Y_k (Hessian (dxx v, dyy v, dxy v) = (-1, 2, -k)) and P_k ((0, 1, -k)), k = 0..9. A "cell" is a connected set of
  cells whose 3x3 neighbourhood has that Hessian; on it rho = v - (W+1)x - Q_k is affine, rho = a x + b y + e
  (Q_Y = -x(x-1)/2 + y^2 - kxy, Q_P = y(y-1)/2 - kxy). Up to 8 cells per piece are stored with area and bounding box.
* `build_data.py`: merges work directories into data/feats.jsonl.gz and data/table.tsv; refuses uncertified widths.
* `contact_rules.py`: sec. 2.3. `recur_tests.py`, `ladder_tests.py`, `corner_cert.py`, `algebra.py`: sec. 3.

## 2. Structure found

### 2.1 Ladder pieces are integer quadratics with the renormalisation shift built in [measured]
At W = 1000 (left half) the large uniform regions along the top wall have Hessian (-1, 2, -k) for k = 0..5 (Y_0 is
the centre piece) and along the side wall (0, 1, -k) for k = 0..5 (P_0 is the bottom piece). So consecutive ladder
pieces differ by exactly the integer form -xy, the discrete counterpart of u -> lambda^-2 u(lambda x) - xi eta.
Positions: the Y_k contacts (below) are at x = 501, 292, 157, 83, 44, 23; successive ratios 0.583, 0.538, 0.529, 0.530,
0.523, tending to lambda = 0.51996 only deep in the corner. The top pieces are not in the self-similar regime.

### 2.2 Tangency: two free integers per piece [proved identity; measured frequency]
* Identity: if a Y-cell has e = T(-a-1) (T(n) = n(n+1)/2), then on row 0 its quadratic equals g(x) + T(x+a), so it
  touches the top data exactly at x = -a, -a-1 and lies above it elsewhere. If a P-cell has e = T(-b), its quadratic
  on column 0 is T(y+b-1): it touches 0 exactly at y = -b, 1-b. (Expand: T(x+a) = T(x) + ax + T(a).)
* Most ladder pieces have such a tangent cell, so their integer data are just the slope pair (a, b): a contact point
  and one transverse slope. Examples at W = 1000: Y1 (-292, -474), Y3 (-83, -130), Y4 (-44, -67), Y5 (-23, -34);
  P0 (-1001, -682), P1 (-497, -325), P2 (-254, -162), P4 (-67, -43), P5 (-34, -22). Exceptions exist: Y2's largest
  cell (-157, -250, 12275) is 29 above tangency, and P3 has no tangent cell.
* P0's tangent cell is (-(W+1), -(c+1)) for 679/685 widths [measured, 200..884]: P0 touches the side wall at y = c+1,
  which is the switch row. Y0's tangent cell has b = s0 - 1 in every width where it exists (627) and a = -xc in 436.
* Deep pieces are nearly x<->y symmetric: Y_k(a, b) is close to P_k(b, a) (Y4 (-44, -67) vs P4 (-67, -43)).

### 2.3 Zero-saddle contacts between neighbouring ladder pieces [proved identity; measured frequency] (`contact_rules.py`)
* Since Q_k - Q_{k+1} = xy, two cells A (level k) and B (level k+1) of one ladder satisfy
  (quadratic A) - (quadratic B) = (x + b_A - b_B)(y + a_A - a_B) + [e_A - e_B - (a_A - a_B)(b_A - b_B)].
  The bracket is the saddle value. Zero saddle means the two pieces meet in a cross of two lattice lines through the
  integer point (b_B - b_A, a_B - a_A), the discrete version of two pieces touching at a point.
* At W = 1000: Y0-Y1 (tangent cells) saddle 0 with cross point (396, 209), next to Y0's lower corner J; Y1-Y2, Y3-Y4,
  Y4-Y5 also 0. Over 200..1210: a zero-saddle pair of cells exists between consecutive pieces in 982/1011 (P0-P1),
  956 (P1-P2), 840/985 (P2-P3), 990/1011 (Y0-Y1), 950 (Y1-Y2), 879/980 (Y2-Y3) widths. Most misses are probably
  extraction limits (only cells of area >= 8, at most 8 per piece, are stored); not checked yet.
* Within one piece the cell that touches the shallower neighbour and the cell that touches the deeper neighbour can
  differ (W = 601: P1's cell (-298, -196, 19306) touches P0, its cell (-299, -194, 18963) touches P2). The cells of one
  piece differ by unit slopes, i.e. they are separated by the one-row defect lines. So the ladder data are: per piece,
  a tropical polynomial with a few cells, linked to its neighbours by tangency and zero-saddle equations.
* Tangent + zero saddle gives, for consecutive tangent cells (a, b), (a', b'):
  Y: b - b' = (a + a' + 1)/2;   P: a - a' = (b + b' - 1)/2.
  For P0 = (-(W+1), -(c+1)) (sec. 2.2) and a tangent P1 cell (a1, b1) this is **c = 2W + 2 a1 + b1** [proved given the
  rules]. Check at W = 1000: P1 = (-497, -325): 2000 - 994 - 325 = 681. Over 200..1210 the hypotheses hold in 938 widths
  and the formula holds in all 938 [cert, given the table]. Likewise s0 = b(Y0) + 1 is fixed by the Y contacts.
* What is NOT fixed by these rules: per level, one integer (e.g. the contact ordinate -b of the tangent P cell) and the
  defect offsets between cells of the same piece. That is where any recursion has to come from.

### 2.4 The Y defect on the centre column is a tropical edge [measured on W = 1000..1019]
Inside Y_0, v - Q is the minimum of a few integer affine functions (a tropical polynomial). At W = 1000 its cells are
(-501, -870, 125250) above row 145, (-501, -871, 125395) below, and side cells with x-slope one higher. The defect
row is the difference of the constants: yd = 125395 - 125250 = 145. Geometrically the edge runs horizontally across
the centre, turns at a vertex (x_V, yd) into a 45-degree edge down to a junction J, and a vertical edge leaves the
vertex upwards (tropical balancing). On W = 1000..1019, yd = y_J - (x_V - x_J) in every width with a Y defect.
So MY = T(b) - yd is set by the constants of Y_0's cells, i.e. by where tropical edges enter Y_0 from its neighbours.

## 3. Recursion tests

### 3.1 Linear correlation with W' = round(lambda W) [measured, W 300..1210]
Observables yd/L, pd/L, b - beta L, delta = c - hL, MY excess. Over W 300..1210, max |r| over the 5x5 matrix: 0.055 for
W' = round(lambda W) (n = 827), 0.051 for round(lambda L) - 1, 0.059 for round(W/lambda) (n = 330), 0.095 for
round(mu W) (n = 82); controls W-1, W-2 give |r| up to 0.52. So the top-level centre data at lambda W carry no linear information about those at W.

### 3.2 Collision certificates [cert, given the table] (`recur_tests.py`)
Output at W from input at W' = round(lambda W). Each excluded class has an explicit witness pair.
* c(W) - floor(hL) <- (c - floor(hL))(W'), W mod m, for m = 1, 2, 4, 12: EXCLUDED.
* [yd(W) = 0] <- ([yd(W') = 0], [pd(W') = 0], W mod m), m = 1, 2, 4, 12: EXCLUDED.
* c(W) - c(W-1) <- (the two increments of c at W', W mod 2): EXCLUDED.
* yd(W) <- (yd(W'), W mod 2): EXCLUDED. MY(W) - T(round(beta L)) <- (same at W', W mod 2): EXCLUDED.
* MY(W) <- (MY, b, yd, pd, c)(W'), W mod 2: NOT excluded. The inputs never repeat, so the test is vacuous.
That is the limit of collision certificates: any input carrying about log W bits never repeats. Classes with inputs
that carry W-scale information need a structural (not collision) argument.

### 3.3 Cell-level self-similarity of the corner fails [cert] (`corner_cert.py`)
Lap v is unchanged by adding any harmonic integer function (a x + b y + k xy), so "v_W' = v_W + affine + k xy on the
corner square of side r" is exactly "Lap v_W' = Lap v_W there". For W = 1000: max over W' in [450, 700] of the
agreement radius is 25 (at W' = 518, 519; round(lambda W) = 520). Neighbouring widths agree much further: r(1000,
1001..1003) = 73, r(1050, 1051) = 102, r(1150, 1149) = 113. So the corner configuration is NOT the same at W and
lambda W beyond 25 cells. The webs (fractal regions) look alike; the difference is in the defect lines inside the
uniform pieces, i.e. in the integer data of sec. 2.

### 3.4 Piece-level renormalisation [measured hit rates; cert for the excluded maps] (`ladder_tests.py`)
* W-renormalisation: tangent(Y_k)(W) = tangent(Y_{k-1})(W') for some |W' - round(lambda W)| <= 12:
  Y1 0/759, Y2 50/733, Y3 407/702, Y4 474/574, Y5 318/318; P1 0/777, P2 65/749, P3 381/635, P4 449/546, P5 333/333
  (table 200..1210).
  Exact piece identity under W -> lambda W holds only deep in the corner, where the integers are small. The high rate
  there is not strong evidence: a slowly varying small integer matches somewhere in a 25-wide window by chance.
  At level 1 an exact identity is impossible for large W anyway: it would force W'/W -> a_1/a_0 = 0.587 and
  W'/W -> b_1/b_0 = 0.545 at the same time [proved, given the measured linear growth of the slopes].
* Same-W ladder maps. "Shallower from deeper" (Y_k <- Y_{k+1}, P_k <- P_{k+1}, with or without W mod 2) is EXCLUDED at
  every level. "Deeper from shallower" (Y_{k+1} <- Y_k) is excluded at every level k <= 4, and so is the joint map
  (Y_{k+1}, P_{k+1}) <- (Y_k, P_k) for k = 2, 3, 4 (on 200..884 it had looked consistent for k = 2, 4; more data broke
  it). k = 0, 1: no repeats, not excluded. So the tangent-cell slopes of one level do not determine the next level's:
  the extra information is in the defect offsets between cells (sec. 2.3).
* Rounding offsets: x_{k+1} - lambda x_k for the slopes spans 3-4 units at levels 1-3 (Y contacts, P transverse
  slopes) and under 1.6 at level 4. So no "x_{k+1} = round(lambda x_k + const)" rule at the levels that matter.

### 3.5 No Pisot base among the natural ones [cert: `algebra.py`; consequence cited]
Exact minimal polynomials: lambda: 7x^3 - 10x^2 + 11x - 4; 1/lambda: 4x^3 - 11x^2 + 10x - 7 (conjugates of modulus
0.9539); mu: 7x^3 - 26x^2 + 27x - 4; 1/mu: 4x^3 - 27x^2 + 26x - 7; tau: 2x^3 - x^2 - 3x - 2; tau^2:
4x^3 - 13x^2 + 5x - 4; 2 tau: x^3 - x^2 - 6x - 8 (conjugates of modulus 1.527). So 1/lambda, 1/mu, tau, tau^2 are not
algebraic integers, and 2 tau is an algebraic integer but not Pisot. [cited, to be verified by the librarian:
Berend-Frougny 1994, normalisation in base beta is computable by a finite automaton iff beta is Pisot.] So a
recursion of the form "finite transducer reading the beta-expansion of W" does not exist for these bases.
This does not exclude recursions that iterate W -> round(lambda W) with carries, Ostrowski-type numerations, or
transducers with unbounded counters. Also relevant to L28's K7: Z[tau] is not a lattice (tau is not integral).

## 4. Reading of the data, and next steps

* Information flow: going down the ladder the integers shrink by about lambda per level and the deeper data look like
  a coarse function of the shallower data. Going up, each level needs about one "digit" of new information. The top
  level is (W, c, Y_0's transverse slope, ...) because P_0 touches the side wall at y = c + 1. So any recursion that
  computes c from W must find the closing constraint that fixes those top digits. That is the open problem in a
  sharper form.
* The contact rules turn the question into: what fixes the one free integer per level (and the defect offsets)?
  Candidates: contacts with the seam pieces between the P and Y ladders, and the x<->y near-symmetry of deep pieces.
  If those close the system, the ladder is a chain of O(log W) local integer problems, which is the polylog algorithm.
* Next: (0) find the remaining equations (contacts across the P/Y seam) and test whether they determine the free
  integer per level; (1) finish the contiguous table to 2964 (running) and add 1..199; (2) pin down the joint ladder map
  (Y_k, P_k) -> (Y_{k+1}, P_{k+1}) exactly where it is a function, and characterise the exceptions; (3) trace the
  tropical edges entering Y_0 (J and the vertical edge) back to the ladder pieces they come from, to see whether
  yd and b depend on a bounded chain of pieces; (4) pre-register predictions only once a candidate fits the whole
  table.
