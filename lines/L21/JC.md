# (JC) junction chain: L21 independent certificate and structure

Statement (L24 LAP.md sec. 8.8). At a junction x (k = 3 point of W of T0), and at the centre when c4 = 0,
let A be the level-1 subtile owning two squares at x (at the centre: each subtile through x), y a neighbour
of x outside T(A), e = y - x. Then some piece P strictly below A on A's tower at x, with x - e in T(P) and
y not in T(P), lies in one chain with a piece Q containing x and y (identical global extensions).

## 1. Certificate to c <= 300 [cert]

Script `jc_check.py`, log `jc_check_300.log` (18 s). Own code: ref8 tiles, referee-10 odometer, own piece
hierarchy (T0 plus its six neighbours, down to units), own L/R/S adjacency test copied from `k3_pairs.py`.
No L23/L24/L25 code used. "Same chain" is tested directly: same circle, shifts congruent mod the lattice
of that circle (R8.lattice_of), global extensions equal at three points (so equal as affine-corrected
odometers on Z^2, since the difference is affine).

Scope: generic circles only (all three quad curvatures nonzero and not two units), same filter as
`ul_check.py`. Depth of P below A: 1 = a subtile of A.

| case | (x, y) pairs | JC holds | min depth of P below A | witness Q | (P, Q) relation |
|---|---|---|---|---|---|
| centre (c4 = 0) | 104 | 104 | 1: 104 | under B or C: 104 | one L step: 104 (c>1: 48, unit: 56) |
| junction (k = 3) | 1152 | 1152 | 1: 416, 2: 536, 3: 144, 4: 32, 5: 16, 6: 8 | under B or C: 1152 | one L step: 1152 (c>1: 248, unit: 904) |

RESULT: PASS. At c <= 100: 32/32 centre, 208/208 junction, same pattern.

Findings.
1. The witness never needs a neighbour tile and never lies under A: Q always sits under B or C, the
   level-1 subtiles owning the other two squares at x.
2. The chain needed is always of length 2: the shallowest witness (P, Q) is a single left-lattice
   (Lemma 0) step, P and Q pieces of the same circle with Q = P shifted by +-v_i, slope +-a_i.
   So JC at these points is "a Lemma 0 neighbour of a piece below A crosses the junction".
3. The depth of P is unbounded in the data (up to 6 at c <= 300), so a proof cannot stop at a fixed
   level below A. It has to locate the circle of P by a descent along A's tower.
4. Most witnesses are units (unit pairs: 960 of 1256).

Caveat: the relation column describes the shallowest witness only (ties broken by depth of Q).
Non-generic circles (a zero or two unit quad curvatures) are not covered.

## 2. Structural reason [open; in progress]
