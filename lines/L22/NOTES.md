# L22 notes (running log)

Brief: docs/lines.md, L22. Goal: finite-type, computer-assisted proof of G1-G5 for every cluster of Theorem R's
recursion (lines/L20/general_repair.md sec. 2), or a clear negative answer.

Labels: [proved], [cert] (script, range, log), [cited], [conj].

## 2026-12-13, session start (base 26446c7)

### Normalisation N1: contract every label-boundary arc

`clmap.py`. For a cluster, label each square by the set of sub-pieces containing it (OUT = {} outside D).
A vertex is *ordinary* if its four squares carry exactly two labels, each on a contiguous arc, and it is not a copy
centroid; *special* otherwise (3-4 labels, diagonal pattern, centroid). Arcs = maximal paths through ordinary
vertices along label boundaries. The map M(K) = special vertices (with 4-square label pattern, centroid flags),
arcs (rotation system, the two labels), and for each sub-piece its owners (copy, parent index i, sign).
Canonical form: least BFS dart code over start darts, invariant under translation, 90-degree rotation, renaming.
Arc lengths are discarded.

Why this is the natural normalisation: along an arc, every ordinary vertex has the same Z-membership,
F-membership, separating-edge count s, k_j (number of subtile boundaries of copy j through it, = |(A xor B) cap
subs(j)|), hence the same deficit d. So Sigma restricted to an arc is all-or-nothing, and G3/G4/G5 only see the arc
as one unit. (G2 needs more care, see below.)

`ntypes.py K` counts types over all clusters of all circles 1 < c <= K.
