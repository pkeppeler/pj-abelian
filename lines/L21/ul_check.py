r"""L21: independent certificate of L24's Unit Lemma UL1, UL2 (lines/L24/LAP.md sec. 8.6), written without L23's or
L24's code. ref8 tiles, referee 10 odometer, own piece hierarchy (T0, its six left-lattice neighbours, all iterated
non-degenerate subtiles down to unit pieces), global extensions fitted on footprints.
N_{T->U}(x, y): number of levels L on the chain T = T^0 ⊃ ... ⊃ T^m = U (L != U) such that L is a Ford tile (a line
parent) and L's squares at x lie in exactly two of its subtiles, of the same sign.
  UL1: for every piece T with x on dT, y in N(x) outside T, and every unit U below T containing x:
       G_T(y) - G_U(y) = N_{T->U}(x, y).
  UL2: at every seam end (P, B, C, x, y, A) (edge squares in B \ C and C \ B), every unit U below A owning one of A's
       squares at x, every unit V owning a square of the edge xy: G_U(y) - G_V(y) + N_{A->U}(x, y) in {0, 1}; also
       checked equal to dev(A) = G_A(y) - g(y). Reported separately at the junctions (k = 3 points of T0) and the
       c4 = 0 centre.
x ranges over foot(T0). Generic circles only.
Usage: python3 ul_check.py K [--log]
"""

import sys, os
from fractions import Fraction as Fr
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r2_dom as RD
R8 = RD.R8; R10 = RD.R10
ga, gs = RD.ga, RD.gs
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def gm(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def gk(k, a): return (k * a[0], k * a[1])
I = (0, 1); MI = (0, -1)
IPOW = [(1, 0), (0, 1), (-1, 0), (0, -1)]; MIPOW = [(1, 0), (0, -1), (-1, 0), (0, 1)]

def Amat(C):
    c, w = C
    return ((Fr(1 + w[0], 2 * c), Fr(w[1], 2 * c)), (Fr(w[1], 2 * c), Fr(1 - w[0], 2 * c)))
def Av(A, v): return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])

def main(K, DEPTH):
    quads, tiles, get = R8.build(K)
    order = sorted(tiles, key=lambda C: (C[0], C[1])); G = {}
    for C in order:
        T = tiles[C]; T.lap = R8.lap_pattern(T, get); fI = R8.inner(T.S); fT = R8.foot(T.S)
        G[C] = R10.odometer(T, {x: (T.lap[x] if x in fI else 1) for x in fT})
    VEC = {}
    def vecs(P):
        if P in VEC: return VEC[P]
        A = Amat(P)
        if P[0] == 1:
            out = [(v, Av(A, v), None) for v in ((-1, -1), (1, 0), (0, 1))]
        else:
            T = tiles[P]; out = [(v, Av(A, v), Q) for v, Q in zip(R8.lattice_of(T), T.quad[1:4])]
        VEC[P] = out; return out
    st = Counter(); fails = []
    for C in order:
        T = tiles[C]; cs = sorted(p[0] for p in T.quad[1:4])
        if cs[0] == 0 or cs[1] == 1: continue          # generic only
        g = G[C]
        cache = {}
        def piece(P, sh):
            key = (P, sh)
            if key in cache: return cache[key]
            S = frozenset(R8.shift(get(P).S, sh)); V = frozenset(R8.foot(S))
            gp = RD.unit_odo(P) if P[0] == 1 else G[P]
            d = {y: g(y) - gp(gs(y, sh)) for y in V}; y0 = min(V); ex = ey = None
            for y in V:
                if ex is None and ga(y, (1, 0)) in d: ex = d[ga(y, (1, 0))] - d[y]
                if ey is None and ga(y, (0, 1)) in d: ey = d[ga(y, (0, 1))] - d[y]
            ext = lambda z, gp=gp, sh=sh, d0=d[y0], ex=ex, ey=ey, y0=y0: gp(gs(z, sh)) + d0 + ex * (z[0] - y0[0]) + ey * (z[1] - y0[1])
            sx = Fr(0); sy = Fr(0)
            for q in S:
                a, b, c_, e = g(q), g(ga(q, (1, 0))), g(ga(q, (0, 1))), g(ga(q, (1, 1)))
                sx += Fr(b - a + e - c_, 2); sy += Fr(c_ - a + e - b, 2)
            cen2 = ga(get(P).cen2, gk(2, sh)) if P[0] > 1 else (2 * sh[0] + 1, 2 * sh[1] + 1)
            rec = dict(P=P, sh=sh, S=S, V=V, inner=frozenset(R8.inner(S)), ext=ext, slope=(sx / len(S), sy / len(S)), cen2=cen2)
            cache[key] = rec; return rec
        def children(rec):
            P = rec["P"]
            if P[0] <= 1: return []
            return [piece(Q, ga(rec["sh"], sh2)) for (Q, sh2, pt) in tiles[P].subs if sh2 is not None]
        v10, v20, v30 = R8.lattice_of(T)
        tops = [piece(C, lam) for lam in [(0, 0), v10, v20, v30, gk(-1, v10), gk(-1, v20), gk(-1, v30)]]
        def esq(x, y):
            if x[0] == y[0]:
                m = min(x[1], y[1]); return (x[0] - 1, m), (x[0], m)
            m = min(x[0], y[0]); return (m, x[1] - 1), (m, x[1])
        kid_cache = {}
        def kids(p):
            k_ = (p["P"], p["sh"])
            if k_ not in kid_cache:
                out = []
                if p["P"][0] > 1:
                    for j, (Q, sh2, pt) in enumerate(tiles[p["P"]].subs):
                        if sh2 is None: continue
                        out.append((piece(Q, ga(p["sh"], sh2)), "+-"[j % 2]))
                kid_cache[k_] = out
            return kid_cache[k_]
        def is_ford(P):
            return P[0] > 1 and min(q[0] for q in tiles[P].quad[1:4]) == 0
        def towers(x):
            out = []
            fr = [(t, (t,)) for t in tops if x in t["V"]]
            while fr:
                p, anc = fr.pop(); out.append((p, anc))
                for ch, sg in kids(p):
                    if x in ch["V"]: fr.append((ch, anc + (ch,)))
            return out
        def sqat(x): return [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
        def Ncount(chain, x):
            n = 0
            for L in chain[:-1]:
                if not is_ford(L["P"]): continue
                mine = [q for q in sqat(x) if q in L["S"]]
                owners = [(ch, sg) for ch, sg in kids(L) if any(q in ch["S"] for q in mine)]
                if len(owners) == 2 and owners[0][1] == owners[1][1]: n += 1
            return n
        fT = R8.foot(T.S); fI = R8.inner(T.S)
        subs0 = [ch for ch, sg in kids(tops[0])]
        W0 = [x for x in fI if not any(x in r["inner"] for r in subs0)]
        kk = {x: sum(1 for r in subs0 if x in r["V"]) for x in W0}
        c4 = 2 * sum(p[0] for p in T.quad[1:4]) - C[0]
        p2c = tops[0]["cen2"]; cen = (p2c[0] // 2, p2c[1] // 2) if p2c[0] % 2 == 0 and p2c[1] % 2 == 0 else None
        junctions = {x for x in W0 if kk[x] >= 3} | ({cen} if (c4 == 0 and cen in W0) else set())
        for x in fT:
            tw = towers(x)
            units = [(p, anc) for p, anc in tw if p["P"][0] == 1]
            # UL1
            for Tp, ancT in tw:
                if x in Tp["inner"]: continue
                for e in N4:
                    y = ga(x, e)
                    if y in Tp["V"]: continue
                    for U, ancU in units:
                        if Tp not in ancU: continue
                        chain = ancU[ancU.index(Tp):]
                        N = Ncount(chain, x)
                        lhs = Tp["ext"](y) - U["ext"](y)
                        st[f"UL1: N = {N}"] += 1
                        if lhs != N: fails.append(("UL1", C, x, y, Tp["P"], lhs, N))
            # UL2 at seam ends
            for P, ancP in tw:
                ks = [ch for ch, sg in kids(P) if x in ch["V"]]
                for B in ks:
                    for Cc in ks:
                        if B is Cc: continue
                        for e in N4:
                            y = ga(x, e); a, b = esq(x, y)
                            if not (a in B["S"] and a not in Cc["S"] and b in Cc["S"] and b not in B["S"]): continue
                            R = [q for q in sqat(x) if q not in B["S"] and q not in Cc["S"]]
                            if not R: continue
                            inBC = [q for q in sqat(x) if q in B["S"] or q in Cc["S"]]
                            for A, ancA in tw:
                                if y in A["V"]: continue
                                if not all(q in A["S"] for q in R) or any(q in A["S"] for q in inBC): continue
                                devA = A["ext"](y) - g(y)
                                for U, ancU in units:
                                    if A not in ancU or not any(q in U["S"] for q in R): continue
                                    N = Ncount(ancU[ancU.index(A):], x)
                                    for V, ancV in units:
                                        if not (a in V["S"] or b in V["S"]): continue
                                        val = U["ext"](y) - V["ext"](y) + N
                                        tag = "junction/centre" if x in junctions else "other"
                                        st[f"UL2 ({tag}): value {val}"] += 1
                                        if val not in (0, 1): fails.append(("UL2 value not in {0,1}", C, x, y, tag, val))
                                        if val != devA: fails.append(("UL2 value != dev(A)", C, x, y, tag, val, devA))
    out = [f"ul_check.py: K = {K}, generic circles"]
    for k_, v in sorted(st.items(), key=str): out.append(f"  {k_}: {v}")
    for k_, v in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k_}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    first: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"ul_check_{K}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), 1))
