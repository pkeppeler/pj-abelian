"""R29 (doc referee_30): independent check of the Trellis definitions behind the L8 bridge, on our tiles.

Trellis = wpegden/superharmonic @ 45094b2 (package `tablet`). The definitions below are re-implemented by hand
from the Lean source of these nodes (read, not copied): FootprintVertices, BoundaryFootprintEdges,
BoundaryFootprintVertices, TileCentroid, GaussianRealPoint, BandSubtileOccurrence (centroid clause),
RecursiveVectorSystem (base values + successor rule + rotation), and the value table of
BandOdometerInteriorTable / the bound of L8Bridge.interior_lower_bound_all.

Our tiles and odometers come from lines/L23/annals_odo.py (enumerate_quads, build, global_check).
Nothing of annals_odo's own k, interior set, centre or vectors is used for the Trellis side; they are only
compared against.

Checks per circle C0 (1 < c0 <= K, one vertical period):
  DOM   footprint(T0) (Trellis) = domain of our h0.
  INT   Trellis interior (footprint minus boundary footprint vertices) = our interior (4 incident squares).
  K     Trellis k(x) = #{(i,s) in Fin 3 x Bool : x in BoundaryFootprintVertices(S i s)} (line pieces as
        empty tiles anchored at their point) equals our k (non-degenerate subtiles only) at every interior x.
  CEN   GaussianRealPoint x = TileCentroid T0  <=>  x = our centre.
  SLOPE TileOdometer.decompose slope clause (hslope) with Trellis's own a-vectors and PartialOdometerSlope.
  OCC   BandSubtileOccurrence centroid clause with Trellis's own vectors (recursion run from Trellis's base),
        under the dictionary S i true <-> our (i+1, '-'), S i false <-> our (i+1, '+'); footprint inclusion.
  CELL  T0.cells = union of the subtile cells.
  K4    k <= 4 at every interior vertex (interior_count_le_four).
  TAB   Lap g at interior x: k=2 -> 1 (0 at centre), k=3 -> 0, k=4 -> -1 (-2 at centre)
        (BandOdometerInteriorTable), hence the bound 3 - k - 1[cent] for every k >= 2.
  MORE  k not in {2,3,4}: x is interior to some positive-curvature occurrence (the table's last clause).
  WEB   Lap g = 1 at every Trellis boundary footprint vertex of T0 (PeriodicBoundaryWebLaplacian, v = 0).
Mutants (each must FAIL): --mut edge (boundary edge = both cells in T), --mut cent (centroid without +1/2),
  --mut dict (S i true <-> our (i+1,'+')), --mut fin3 (count each index i once), --mut tab3 (k=3 -> -1),
  --mut slopesign (x-slope sign flipped).
  --mut noanchor (line pieces contribute nothing) is an EQUIVALENT mutant at interior points and must PASS.
Usage: python3 -I trellis_k_check.py K [--mut NAME]
"""
import sys, os
from fractions import Fraction as Fr
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "lines", "L23"))
import annals_odo as AO

MUT = sys.argv[sys.argv.index("--mut") + 1] if "--mut" in sys.argv else None

# ---------------- Trellis definitions, re-implemented ----------------
def footprint(cells, anchor):
    if cells:
        out = set()
        for (a, b) in cells:
            out |= {(a, b), (a + 1, b), (a, b + 1), (a + 1, b + 1)}
        return out
    return {anchor}

def boundary_edges(cells):
    """{z, z+1} with exactly one of cells z, z-i in T; {z, z+i} with exactly one of z, z-1 in T."""
    cand = set()
    for (a, b) in cells:
        for z in ((a, b), (a, b + 1), (a + 1, b)):
            cand.add(z)
    E = set()
    for z in cand:
        zh = (z[0], z[1] - 1)   # z - i
        zv = (z[0] - 1, z[1])   # z - 1
        if MUT == "edge":
            hor = (z in cells) and (zh in cells)
            ver = (z in cells) and (zv in cells)
        else:
            hor = (z in cells) != (zh in cells)
            ver = (z in cells) != (zv in cells)
        if hor: E.add(frozenset({z, (z[0] + 1, z[1])}))
        if ver: E.add(frozenset({z, (z[0], z[1] + 1)}))
    return E

def boundary_vertices(cells, anchor):
    if cells:
        out = set()
        for e in boundary_edges(cells): out |= e
        return out
    return set() if MUT == "noanchor" else {anchor}

def centroid(cells, anchor):
    if cells:
        n = len(cells); half = Fr(0) if MUT == "cent" else Fr(1, 2)
        return (Fr(sum(c[0] for c in cells), n) + half, Fr(sum(c[1] for c in cells), n) + half)
    return (Fr(anchor[0]), Fr(anchor[1]))

def mul_i(v): return (-v[1], v[0])

def tslope(h):
    """PartialOdometerSlope: average over PartialOdometerSquares (x with x, x+1, x+i, x+1+i in the domain)."""
    D = set(h)
    S = [x for x in D if (x[0] + 1, x[1]) in D and (x[0], x[1] + 1) in D and (x[0] + 1, x[1] + 1) in D]
    if not S: return None
    sx = sum(h[(a + 1, b)] - h[(a, b)] + h[(a + 1, b + 1)] - h[(a, b + 1)] for (a, b) in S)
    sy = sum(h[(a, b + 1)] - h[(a, b)] + h[(a + 1, b + 1)] - h[(a + 1, b)] for (a, b) in S)
    if MUT == "slopesign": sx = -sx
    return (Fr(sx, 2 * len(S)), Fr(sy, 2 * len(S)))

# ---------------- Trellis vectors, from Trellis's own base and rules ----------------
def trellis_vectors(K):
    """map (q0, (q1,q2,q3)) -> (v(q3,q2), v(q2,q1), v(q1,q3)) by RecursiveVectorSystem: base z = 0
    q = ((1,1),(1,1+2i),(0,1),(0,-1)): v(q3,q2)=0, v(q2,q1)=-1, v(q1,q3)=1;
    successor (2q0+2q2+2q3-q1, q0, q2, q3): v(q2,q0) = v(q2,q1) - i v(q3,q2), v(q0,q3) = v(q1,q3) + i v(q3,q2);
    rotate (q0, q2, q3, q1)."""
    # a-vectors (base z = 0): a(q3,q2) = 1, a(q2,q1) = -1-z-i, a(q1,q3) = z+i;
    # successor: a(q2,q0) = a(q2,q1) + i a(q3,q2), a(q0,q3) = a(q1,q3) - i a(q3,q2)
    base = ((1, (1, 0)), ((1, (1, 2)), (0, (1, 0)), (0, (-1, 0))), ((0, 0), (-1, 0), (1, 0)),
            ((1, 0), (-1, -1), (0, 1)))
    out = {}; seen = set(); todo = [base]
    while todo:
        q0, (q1, q2, q3), (v32, v21, v13), (a32, a21, a13) = todo.pop()
        # the three rotations of the parents, then the successor replacing q1
        rots = [((q1, q2, q3), (v32, v21, v13), (a32, a21, a13)),
                ((q2, q3, q1), (v13, v32, v21), (a13, a32, a21)),
                ((q3, q1, q2), (v21, v13, v32), (a21, a13, a32))]
        for (p1, p2, p3), (w32, w21, w13), (b32, b21, b13) in rots:
            N = (2 * (q0[0] + p2[0] + p3[0]) - p1[0],
                 (2 * (q0[1][0] + p2[1][0] + p3[1][0]) - p1[1][0], 2 * (q0[1][1] + p2[1][1] + p3[1][1]) - p1[1][1]))
            if N[0] <= 1 or N[0] > K: continue
            iv = mul_i(w32)
            n21 = (w21[0] - iv[0], w21[1] - iv[1])     # v(q2,q0)
            n13 = (w13[0] + iv[0], w13[1] + iv[1])     # v(q0,q3)
            # new quadruple (N; q0, p2, p3): v(q'3,q'2) = v(p3,p2) = w32, v(q'2,q'1) = v(p2,q0), v(q'1,q'3) = v(q0,p3)
            key = (N, (q0, p2, p3))
            if N in seen: raise RuntimeError(("circle twice", N))
            seen.add(N)
            ib_ = mul_i(b32)
            m21 = (b21[0] + ib_[0], b21[1] + ib_[1])   # a(q2,q0)
            m13 = (b13[0] - ib_[0], b13[1] - ib_[1])   # a(q0,q3)
            out[key] = ((w32, n21, n13), (b32, m21, m13))
            todo.append((N, (q0, p2, p3), (w32, n21, n13), (b32, m21, m13)))
    return out

# ---------------- run ----------------
def main():
    K = int(sys.argv[1])
    quads = AO.enumerate_quads(K)
    units = {}
    def get(C):
        if C[0] == 0: return None
        if C[0] == 1:
            if C not in units: units[C] = AO.unit_quad(C)
            return units[C]
        return quads[C]
    TV = trellis_vectors(K)
    tv_by_child = {k[0]: (k[1], v) for k, v in TV.items()}
    st = Counter(); fails = Counter(); first = {}
    def need(c, tag, *info):
        if not c:
            fails[tag] += 1
            first.setdefault(tag, info)
    for q in sorted(quads.values(), key=lambda q: q.C[0]):
        AO.build(q, get, Counter())
        fd = any(p[0] == 0 for p in q.P) or sum(1 for p in q.P if p[0] == 1) >= 2
        lap, g = AO.global_check(q, Counter(), fd)
        st["circles"] += 1
        T0 = set(q.sq); anchorT = (0, 0)
        FV = footprint(T0, anchorT); BFV = boundary_vertices(T0, anchorT)
        need(FV == set(q.h), "DOM", q.C)
        ours_inn, ours_bd = AO.interior_boundary(q.sq)
        inn = FV - BFV
        need(inn == ours_inn, "INT", q.C)
        cT = centroid(T0, anchorT)
        D0 = q.D
        ours_cent = (D0[0] // 2, D0[1] // 2) if D0[0] % 2 == 0 and D0[1] % 2 == 0 else None
        # Trellis's vectors for this quadruple, matched by child and parent order
        need(q.C in tv_by_child, "OCC-missing", q.C)
        parents_T, ((t32, t21, t13), (s32, s21, s13)) = tv_by_child[q.C]
        need(tuple(parents_T) == tuple(q.P), "OCC-parents", q.C, parents_T, q.P)
        vprime = {0: t32, 1: t13, 2: t21}   # i -> BandVectors.1 (q (i+2).succ) (q (i+1).succ)
        aprime = {0: s32, 1: s13, 2: s21}   # i -> BandVectors.2 (same pair)
        p0 = tslope(q.h)
        # pieces: Trellis label (i, s) -> (cells, anchor, curvature)
        pieces = {}
        for u in q.subs:
            idx, sg = u["lab"]
            i = idx - 1
            if MUT == "dict": s = (sg == "+")
            else: s = (sg == "-")
            if u["deg"]: pieces[(i, s)] = (frozenset(), u["pt"], 0)
            else: pieces[(i, s)] = (frozenset(u["sq"]), (0, 0), u["C"][0])
        need(len(pieces) == 6, "OCC-six", q.C)
        U = set()
        for (i, s), (cells, anc, c) in pieces.items():
            U |= cells
            cS = centroid(cells, anc)
            v = vprime[i]; w = (v[0] - mul_i(v)[0], v[1] - mul_i(v)[1])
            sgn = 1 if s else -1
            exp = (cT[0] + sgn * Fr(w[0], 2), cT[1] + sgn * Fr(w[1], 2))
            need(cS == exp, "OCC", q.C, (i, s), cS, exp)
            need(footprint(cells, anc) <= FV, "OCC-foot", q.C, (i, s))
            if c > 0:   # hslope (TileOdometer.decompose), Trellis PartialOdometerSlope, hs = h on footprint(S)
                hs_ = {x: q.h[x] for x in footprint(cells, anc)}
                pi = tslope(hs_)
                A = aprime[i]
                expd = (sgn * Fr(A[0] - A[1], 2), sgn * Fr(A[1] + A[0], 2))
                need(pi is not None and p0 is not None and (pi[0] - p0[0], pi[1] - p0[1]) == expd,
                     "SLOPE", q.C, (i, s))
                st["slope_checked"] += 1
        need(U == T0, "CELL", q.C)
        pb = {lab: boundary_vertices(set(cells), anc) for lab, (cells, anc, c) in pieces.items()}
        pf = {lab: footprint(set(cells), anc) for lab, (cells, anc, c) in pieces.items()}
        nd = [u for u in q.subs if not u["deg"]]
        ib = [AO.interior_boundary(u["sq"]) for u in nd]
        for x in sorted(inn):
            if MUT == "fin3":
                kT = len({i for (i, s) in pb if x in pb[(i, s)]})
            else:
                kT = sum(1 for lab in pb if x in pb[lab])
            kO = sum(1 for (i_, b_) in ib if x in b_)
            need(kT == kO, "K", q.C, x, kT, kO)
            isc = (Fr(x[0]), Fr(x[1])) == cT
            need(isc == (x == ours_cent), "CEN", q.C, x)
            st["k%d" % kT] += 1
            need(kT <= 4, "K4", q.C, x, kT)
            L = lap[x]
            if kT == 2: need(L == (0 if isc else 1), "TAB", q.C, x, kT, isc, L)
            elif kT == 3: need(L == (-1 if MUT == "tab3" else 0), "TAB", q.C, x, kT, isc, L)
            elif kT == 4: need(L == (-2 if isc else -1), "TAB", q.C, x, kT, isc, L)
            if kT >= 2:
                need(3 - kT - (1 if isc else 0) <= L, "BOUND", q.C, x)
                if isc: st["cent_k%d" % kT] += 1
            else:
                host = [lab for lab, (cells, anc, c) in pieces.items()
                        if c > 0 and x in pf[lab] and x not in pb[lab]]
                need(len(host) >= 1, "MORE", q.C, x)
        for x in BFV:
            need(lap[x] == 1, "WEB", q.C, x)
            st["web_pts"] += 1
    print("K =", K, "mutant =", MUT, "circles:", st["circles"])
    print("Trellis-k histogram at interior vertices:", {k: st[k] for k in sorted(st) if k.startswith("k")})
    print("centre points by k:", {k: st[k] for k in sorted(st) if k.startswith("cent_")})
    print("web points (boundary footprint vertices of T0):", st["web_pts"])
    print("slope clauses checked (positive-curvature pieces):", st["slope_checked"])
    print("failures by check:", dict(fails))
    for t, info in first.items(): print("  first", t, info)
    ok = not fails
    print("RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
