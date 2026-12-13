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

## 2. Structural reason

Scripts: `jc_struct.py` (log `jc_struct_300.log`, PASS), plus the negative tests `jc_gcoh.py`, `jc_seam.py`,
`jc_bse.py` (logs `jc_gcoh_150.log`, `jc_seam_200.log`, `jc_bse_150.log`; their FAIL is the finding).

### 2.1 The witness is the split child [cert c <= 300]

At a junction x let s_1, s_2 be A's two squares at x (both have corner x - e, since y = x + e is outside T(A)).
Let A' be the deepest piece on A's tower at x that still owns both, and P_1 (owning s_1) and P_2 (owning s_2)
its children through x. Then, at all 1152 junction pairs (x, y) to c <= 300:
- both split children are witnesses, and every witness P is one of them (so the witness depth is unique: the
  split level; depths 1..6 in sec. 1 are just where A' sits);
- the partner Q_i of P_i owns s_i + e, the reflection of s_i across A's boundary edge. It is one L step
  (Lemma 0) from P_i. Since B and C each own one of the two squares on the y side, Q_1 and Q_2 sit one under
  B and one under C (2304/2304).

At the centre (c4 = 0) exactly one of the two split children is a witness (104/104), and witnesses also occur
one level deeper. The partner again owns s_i + e.

### 2.2 Reduction [proved, given Lemma 0 of P3_chains.md]

(JC) at a junction follows from

**(E)** the Lemma 0 translate of P_i that owns s_i + e is a piece of the hierarchy (on the tower of s_i + e).

Proof. Write Q_i for that piece. Lemma 0 gives Q_i and P_i identical global extensions. x and y are corners of
s_i + e, so x, y lie in T(Q_i). x - e is a corner of s_i, so it lies in T(P_i). T(P_i) is contained in T(A)
(owned squares are nested), so y lies outside T(P_i). P_i is strictly below A. []

So the whole content of (JC) at junctions is the existence statement (E). Data: (E) holds at every split
child at every junction to c <= 300.

### 2.3 (E) is local to junctions: the general versions fail [cert, negative]

- **Coherence by circle** (`jc_gcoh.py`, c <= 150). Two pieces of one circle whose feet touch are often
  not in one chain: 33,184 of 53,152 touching pairs. This includes 2,456 overlapping pairs with c > 1. Every
  L-step pair is in one chain (17,024/17,024), as Lemma 0 says. So "same circle and adjacent" proves nothing.
  (E) needs the translate to be an L step **and** to be a piece.
- **Seam crossing** (`jc_seam.py`, c <= 200). Of the 8,192 edges between two level-1 subtiles of T0, 1,800
  have no chain pair at all between the towers of their two squares.
- **Boundary seam ends at any level** (`jc_bse.py`, c <= 150). Take any piece A', a seam end of its children
  on the boundary of A', and the analogue of (E) there. It fails at 15,568 of 25,664 such points, including
  176 of 352 at T0's own seam ends with its neighbour tiles.

So (E) is true only because of what is special at a k = 3 junction: three level-1 subtiles meet, A owns two
squares, and B and C own one each. Any proof has to use that configuration, not a general adjacency principle.

### 2.4 Descent shape [cert c <= 300]

Take the lowest pair (ancestor of P_i, ancestor of Q_i) that is related (L/R/S, or the same piece):

| first related pair | junction witnesses |
|---|---|
| (A', parent Q_i) R-adjacent (same circle) | 736 |
| (A', parent Q_i) S-adjacent | 640 |
| (higher ancestor of A', parent Q_i) S-adjacent | 200 |
| only the common ancestor (T0), e.g. Q_i = B or C | 728 |

So a clean "facing pieces stay R/S-adjacent down to the split, then turn into an L pair" descent covers 60%
of cases (1376/2304). The rest enter from higher up, with Q_i often a level-1 subtile itself.

This is the mechanism of K2's DG/DIAG (facing pieces across a seam; adjacency descends; ends in a chain).
Relation to K2: no code is reused, but the mechanism is shared. A descent through R/S adjacency at Ford pieces is
exactly where Annals Lemma 9.6 would enter. It is not used here, and must not be used.

**Status.** (JC) at junctions is reduced to (E) [proved]. (E) is certified to c <= 300 and open.
The general analogues of (E) are false, so a proof must be junction-specific.
