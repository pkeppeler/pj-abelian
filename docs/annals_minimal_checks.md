# Minimal hand-checkable versions of the Annals proof issues

Status: checked by one more AI session (2026-12-13), this time reading only the arXiv LaTeX source and writing
fresh code that imports nothing from the rest of the repository. **Not reviewed by a human expert. The authors
have not been contacted yet.** Everything below is about intermediate statements and proof steps. Nothing here
suggests that a theorem of the paper is false; the repository's own computations agree with the paper's
conclusions on every circle tested.

Source: Levine, Pegden, Smart, *The Apollonian structure of integer superharmonic matrices*, arXiv:1309.3267v4
(17 Jul 2017, the latest version; arXiv comment "Typo in T1.1 corrected (2 -> 0)"). Numbering below is the arXiv v4
numbering (one counter per section for all theorem-like environments). The Prop. 4.3 Claim, Lemma 10.2, Def. 9.3
base value and Sec. 5 base vectors read the same in v2 (2014). The published Annals text was not compared. No
erratum was found on arXiv or by a web search.

Scripts: `analysis/annals_minimal_checks/` (plain Python 3, no dependencies, each runs in under a second).

## A. Claim in the proof of Prop. 4.3 (Ford maximality): false as stated at q = 3

Claim (paper): if Y in [0,q]^2 is simply connected, Y meets [1,q-1]^2, Y \ [1,q-1]^2 is connected and meets at
most one E_i, then some x in Y n [1,q-1]^2 has Lap g_pq(x) - Lap 1_Y(x) > 1.

Take p/q = 1/3. Ford parents (1,2) and (0,1), so E_1 = [0,2]^2, E_2 = [1,3]^2, E_3 = [2,3]x[0,1],
E_4 = [0,1]x[2,3]. By Lemma 4.1, g(x) = ceil(x_1 x_2 / 3) on all of [0,3]^2:

    x_2 = 3:  0 1 2 3
    x_2 = 2:  0 1 2 2
    x_2 = 1:  0 1 1 1
    x_2 = 0:  0 0 0 0

Let Y = {(2,2), (3,2), (3,3), (2,3)}.
- Complement connected; Y n [1,2]^2 = {(2,2)}; Y \ [1,2]^2 = {(3,2), (3,3), (2,3)} is connected and lies in E_2
  only ((3,2) is not in E_3 because x_2 = 2 > 1; (2,3) is not in E_4 because x_1 = 2 > 1).
- The only candidate is x = (2,2): Lap g = 1 + 2 + 1 + 2 - 4*2 = -2, Lap 1_Y = 2 - 4 = -2, difference 0.

So the Claim fails. In the proof, this Y goes to Case 4 ("apply the induction hypothesis to Y n E_2"), but
Y n E_2 seen inside the q = 2 tile meets three of that tile's E_i, so the induction hypothesis does not apply.
What Prop. 4.3 actually needs (no nonempty Y inside [1,q-1]^2 with Lap(g - 1_Y) <= 1 on Y) holds for every
q <= 40 in the same script. Lemma 10.5 uses the same scheme and cites this proof for its base case.

Script: `prop43_claim_q3.py`.

## B. Lemma 10.2: the "0" clause is false as stated at the diamond circle of curvature 12

Lemma (paper): h^1, h^2 compatible tile odometers, x in T(h^1) n T(h^2), Nbar(x) in T(h^1) u T(h^2). If they are
right- or subtile-lattice adjacent, then Lap h(x) = 0 if x lies in a square s_y not contained in
T(h^1) u T(h^2), and 1 otherwise.

Take the diamond circle k = 2 in the coordinates of Sec. 4. By Lemma 4.5,
g(x) = |x_1|(|x_1| - 1)/2 - floor((x_1 - x_2)^2 / 4) on T_2.
- h^1 = g on the block [-1,1]x[0,2]. It equals the Ford odometer g_{1,2} shifted by (1,0), minus x_2, so it is a
  tile odometer for D = (4, 1+4i).
- h^2 = g on the unit square [1,2]x[1,2], a tile of the unit circle (1,1), which is a parent of D.
- Centroids differ by (3/2, 1/2), slopes by (1/2, 1/2). With v(C_2, D) = -2 + i and a(C_2, D) = -i from
  Prop. 5.4, and v_0i = i v_i0, a_0i = -i a_i0, these are i^2 (v_i0 + v_0i)/2 and (-i)^2 (a_i0 + a_0i)/2.
  So h^2 is subtile-lattice adjacent to h^1 (s = 2).
- x = (1,1) lies in both tiles; its neighbours (0,1), (2,1), (1,0), (1,2) all lie in the union.
- The square with lower-left corner (1,0) contains x and is not contained in the union ((2,0) is missing).
  The lemma predicts Lap h(x) = 0.
- g(1,1) = 0 and the neighbours are 0, 1, 0, 0, so Lap h(x) = 1. (Lemma 4.6 says the same: x is on the boundary
  of T_2.)

The proof of Lemma 10.3 (case k = 3) applies this clause. The repository's larger claims about that proof
(`lines/L23/REPORT.md` sec. 4.2: counts at c = 28, 33, 52) come from the repository's own implementation of
Secs. 7 to 9. I reran that script and it reproduces, but I did not re-derive those cases independently.

Script: `lemma102_diamond2.py`.

## C. Lemma 6.1: needs footprints built from square edges, not induced subgraphs

The paper defines the footprint as the subgraph of Z^2 *induced* by the vertices of the tile's squares. With
that reading, take the U-pentomino T = {(0,0), (0,1), (1,0), (2,0), (2,1)} (squares by lower-left corner),
L = <(-1,-2), (-2,1)> (|det| = 5), edges +-e_1, +-e_2, +-(e_1 + e_2), rho = (0,0) on the faces {0, e_1, e_1+e_2}
and (0,1) on {0, e_2, e_1+e_2}. All four hypotheses hold, but T and T + (2,-1) share the square (2,0), so T + L
is not a tiling. The path for the pair (T, T + e_1) uses the edge (0,0)-(1,0), which is an edge of a square of T
but only an induced edge across the notch of T + e_1. If paths must run along edges of squares of both tiles, the
hypothesis fails for this configuration, as it should. This is a convention fix, not a problem with how the
lemma is used.

Script: `lemma61_u_pentomino.py`.

## D. Smaller items, checked by hand

- **Def. 9.3, unit-circle base value.** For C = (1, 1+2z) the lattice is Z^2, so an odometer is a quadratic with
  Hessian A_C plus an affine function, and h(1+i) - h(1) - h(i) + h(0) = (A_C)_12 = Im(z). The paper prints
  Im(z)/2, which is not an integer for (1, 1+2i). The Ford formula g_{p,1} = x_1(x_1-1)/2 + p x_1 x_2 also gives
  Im(z).
- **Sec. 5, base a-vectors.** The printed a(C_2,C_1) = z, a(C_1,C_3) = -1-z do not satisfy Lemma 5.1(d)
  (2va = sum of the two circles' second coordinates), which forces 1+z+i and -z-i, hence a(C_3,C_2) = -1. The
  printed values also disagree with Prop. 5.4 at q = 1 and with themselves across the successor rule
  (z + i from the rule, z - i from the base case one level down). The corrected values are consistent.
- **Lemma 8.1 with a unit parent.** The lemma allows c_i = 1. For C_0 = (4, 1+4i) and C_i = (1,1) the two end
  tiles differ by +-(1,2) in the unit-square tiling. With "touch" meaning a shared edge, no string exists: an
  interior tile P needs 0 <= y - 2x and an edge-neighbour with y - 2x < 0, so y - 2x is 0 or 1; from (0,0) only
  (0,1) qualifies, and neither it nor any qualifying neighbour reaches (1,2).
- **Lemma 8.1, proof.** "Fails only if the triangle contains another tile centre" is not true for strings in a
  triangular lattice in general: with edges +-(1,0), +-(0,1), +-(1,1), take A = (0,0), B = (-1,1), M = (0,-1).
  The triangle has area 1/2, M is strictly left of AB, and the string from A to B is (A, (-1,0), B), which does
  not pass through M. The conclusion needs "M lies on the string", which holds in every instance the repository
  tested.
- **Lemma 9.6 at Ford circles.** For C_0 = (4, 1+4i), T_0 = [-1,1]x[0,2] and its right-lattice neighbour
  T_0 + v_01 = T_0 + (-1,2), the neighbour's unit subtile centred at (-3/2, 5/2) meets T_0 in the single vertex
  (-1,2). Its centroid offset (-3/2, 3/2) has squared length 9/2; subtile-lattice adjacency needs 5/2. The
  statement does not exclude Ford circles or corner contacts; its proof uses the generic picture.

## How these should be described

- A and B: an intermediate statement is false as written, so the published argument has a gap at that step.
- C, the two items on base values, and the unit and Ford cases of 8.1 and 9.6: conventions, misprints and
  degenerate cases.
- Lemma 7.3 (T6) being stated for c_1 >= c_2 > 1 is the paper's stated scope, not an error.
