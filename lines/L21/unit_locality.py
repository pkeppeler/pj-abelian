"""L21: locality test for the unit-level gap (orchestrator task after SG milestone 1).
For a generic tile T0 (ref8 tiles, referee 10 odometer, own piece hierarchy of T0 and its six neighbours, down to
unit pieces), every vertex x of foot(T0), every unit piece U at x, every exit y of U (neighbour of x outside U), and
every unit piece V owning a square of the edge xy: D = G_U(y) - G_V(y) = G_U(y) - g(y). Key: (same root tile?, the
labels of both towers below their lowest common ancestor truncated to d levels from the TOP or the BOTTOM, local
square pattern at x). Counts keys and conflicting keys (two values of D) as d grows.
Usage: python3 unit_locality.py K d1,d2,... [--log]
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
    global REC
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
        # labelled tower descent: every piece containing x, with its label path from its root tile
        def towers(x):
            out = []
            labs = ["T0", "+v10", "+v20", "+v30", "-v10", "-v20", "-v30"]
            fr = [(t, (labs[i],), (), ()) for i, t in enumerate(tops) if x in t["V"]]
            while fr:
                p, path, typ, circ = fr.pop(); out.append((p, path, typ, circ))
                if p["P"][0] > 1:
                    for j, (Q, sh2, pt) in enumerate(tiles[p["P"]].subs):
                        if sh2 is None: continue
                        ch = piece(Q, ga(p["sh"], sh2))
                        if x in ch["V"]: fr.append((ch, path + ((j // 2 + 1, "+-"[j % 2]),), typ + (ptype(Q),), circ + (Q,)))
            return out
        def esq(x, y):
            if x[0] == y[0]:
                m = min(x[1], y[1]); return (x[0] - 1, m), (x[0], m)
            m = min(x[0], y[0]); return (m, x[1] - 1), (m, x[1])
        def ptype(P):
            if P[0] <= 1: return "u"
            qd = tiles[P].quad[1:4]; cs_ = [q[0] for q in qd]
            if min(cs_) == 0 or sorted(cs_)[1] == 1: return "FD"
            order = tuple(sorted(range(3), key=lambda i: cs_[i]))
            c4 = 2 * sum(cs_) - P[0]
            return ("g", order, c4 == 0)
        def kind(P):
            if P[0] <= 1: return "u"
            cs_ = sorted(q[0] for q in tiles[P].quad[1:4])
            return "FD" if (cs_[0] == 0 or cs_[1] == 1) else "g"
        fT = R8.foot(T.S)
        for x in fT:
            tw = towers(x)
            units = [(p, path, typ, circ) for p, path, typ, circ in tw if p["P"][0] == 1]
            for (U, pu, tu, cu) in units:
                for e in N4:
                    y = ga(x, e)
                    if y in U["V"]: continue
                    a, b = esq(x, y)
                    for (V, pv, tv, cv) in units:
                        if V is U or not (a in V["S"] or b in V["S"]): continue
                        D = U["ext"](y) - g(y)
                        # lca
                        k = 0
                        while k < min(len(pu), len(pv)) and pu[k] == pv[k]: k += 1
                        su, sv = pu[k:], pv[k:]
                        same_tile = (pu[0] == pv[0])
                        # local ownership pattern at x relative to the edge direction: which of the 4 squares are U, V
                        sqx = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
                        loc = (e, tuple("U" if q in U["S"] else "V" if q in V["S"] else "." for q in sqx))
                        ku = max(k - 1, 0)
                        REC.append((C, x, y, same_tile, k, su, sv, loc, D, tu[ku:], tv[ku:], cu[ku:], cv[ku:]))
    return REC

REC = []
if __name__ == "__main__":
    K = int(sys.argv[1]); DS = [int(a) for a in sys.argv[2].split(",")]
    main(K, 1)
    from collections import defaultdict
    out = [f"unit_locality.py: K = {K}, generic circles, {len(REC)} (U, V, x, y) records"]
    out.append(f"  D values: {dict(Counter(r[8] for r in REC))}")
    out.append(f"  by same root tile: {dict(Counter((r[3], r[8]) for r in REC))}")
    for mode in ("top", "bottom", "top+types", "bottom+types", "full circles"):
        for d in (DS if mode != "full circles" else [0]):
            m = defaultdict(set)
            for (C, x, y, same, k, su, sv, loc, D, tu, tv, cu, cv) in REC:
                if mode == "top": key = (same, su[:d], sv[:d], loc)
                elif mode == "bottom": key = (same, su[-d:] if d else (), sv[-d:] if d else (), loc)
                elif mode == "top+types": key = (same, su[:d], sv[:d], tu[:d], tv[:d], loc)
                elif mode == "bottom+types": key = (same, su[-d:] if d else (), sv[-d:] if d else (), tu[-d:] if d else (), tv[-d:] if d else (), loc)
                else: key = (same, su, sv, cu, cv, loc)
                m[key].add(D)
            conf = sum(1 for v in m.values() if len(v) > 1)
            out.append(f"  key = (same tile, {mode}-{d} labels of both towers below lca, local pattern): {len(m)} keys, {conf} conflicting")
    # twin test (L26): C0 = (28, 49+20i), x = (3, 0)
    tw = [r for r in REC if r[0] == (28, (49, 20)) and r[1] == (3, 0)]
    for r in tw[:6]: out.append(f"  twin record: same tile {r[3]}, lca depth {r[4]}, U path {r[5]}, V path {r[6]}, local {r[7]}, D = {r[8]}")
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"unit_locality_{K}.log"), "w").write("\n".join(out) + "\n")

def orientation_table(K, ds):
    """keys with per-level orientation flags (w_1 > c, w_2 > c for each circle in both towers); bottom truncation"""
    from collections import defaultdict
    REC.clear(); main(K, 1)
    def ori(P): return (P[1][0] > P[0], P[1][1] > P[0])
    rows = []
    for mode in ("top", "bottom"):
        for d in ds:
            m = defaultdict(set)
            for (C, x, y, same, k, su, sv, loc, D, tu, tv, cu, cv) in REC:
                ou = tuple(ori(P) for P in cu); ov = tuple(ori(P) for P in cv)
                if mode == "top": key = (same, su[:d], sv[:d], tu[:d], tv[:d], ou[:d], ov[:d], loc)
                else:
                    cut = (lambda t: t[-d:] if d else ())
                    key = (same, cut(su), cut(sv), cut(tu), cut(tv), cut(ou), cut(ov), loc)
                m[key].add(D)
            rows.append(f"  orientation key ({mode}-{d}): {len(m)} keys, {sum(1 for v in m.values() if len(v) > 1)} conflicting")
    return rows
