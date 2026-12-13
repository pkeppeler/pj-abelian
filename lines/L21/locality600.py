"""L21: the c <= 600 locality run (orchestrator, 18:14): streaming version of unit_locality.py's orientation
table. Bottom-d keys (d = 4..7) of (same root tile?, last d tower labels of U and V below lca, their order types and
orientation flags, local square pattern), hashed. Reports (a) conflicts per d, (b) saturation: the fraction of records
with 300 < c <= K whose bottom-5 key was already seen at c <= 300, (c) keys with >= 2 records, (d) the alphabet of
single orientation-decorated labels (label, type, orientation) at c <= 300 and at c <= K.
Usage: python3 locality600.py K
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
                        PROCESS(C, same_tile, su, sv, loc, D, tu[ku:], tv[ku:], cu[ku:], cv[ku:])
    return None


# ---- streaming statistics (orchestrator's (a)-(d))
DS = (4, 5, 6, 7)
TAB = {d: {} for d in DS}          # hash(key) -> [Dmask, count, first_seen_le300]
ALPHA = {"le300": set(), "le600": set()}
SAT = {"new_records_gt300": 0, "seen_records_gt300": 0}
CUT = int(os.environ.get("CUT", "300"))
def ori(P): return (P[1][0] > P[0], P[1][1] > P[0])
def PROCESS(C, same, su, sv, loc, D, tu, tv, cu, cv):
    ou = tuple(ori(P) for P in cu); ov = tuple(ori(P) for P in cv)
    # alphabet: single orientation-decorated labels (label, type, orientation) along both paths
    lab_u = list(zip(su[-len(tu):] if tu else (), tu, ou)); lab_v = list(zip(sv[-len(tv):] if tv else (), tv, ov))
    for a in lab_u + lab_v:
        ALPHA["le600"].add(a)
        if C[0] <= CUT: ALPHA["le300"].add(a)
    for d in DS:
        cut = lambda t: t[-d:]
        h = hash((same, cut(su), cut(sv), cut(tu), cut(tv), cut(ou), cut(ov), loc))
        rec = TAB[d].get(h)
        if rec is None:
            TAB[d][h] = [1 << (D + 1), 1, C[0] <= CUT]
            if d == 5 and C[0] > CUT: SAT["new_records_gt300"] += 1
        else:
            rec[0] |= 1 << (D + 1); rec[1] += 1
            if d == 5 and C[0] > CUT:
                if rec[2]: SAT["seen_records_gt300"] += 1
                else: SAT["new_records_gt300"] += 1

if __name__ == "__main__":
    import time
    K = int(sys.argv[1]); t0 = time.time()
    main(K, 1)
    out = [f"locality600.py: K = {K} (streamed; keys hashed to 64 bits), bottom-d keys with orientation flags, {time.time() - t0:.0f} s"]
    for d in DS:
        tab = TAB[d]
        conf = sum(1 for v in tab.values() if bin(v[0]).count("1") > 1)
        multi = sum(1 for v in tab.values() if v[1] >= 2)
        le = sum(1 for v in tab.values() if v[2])
        out.append(f"  (a)/(c) bottom-{d}: {len(tab)} keys ({le} first seen at c <= {CUT}), {conf} conflicting, {multi} with >= 2 records")
    tot = SAT["new_records_gt300"] + SAT["seen_records_gt300"]
    out.append(f"  (b) records with {CUT} < c <= {K}: {tot}; bottom-5 key already seen at c <= {CUT}: {SAT['seen_records_gt300']} ({(SAT['seen_records_gt300'] / tot if tot else 0):.4f})")
    out.append(f"  (d) alphabet of orientation-decorated labels: {len(ALPHA['le300'])} at c <= {CUT}, {len(ALPHA['le600'])} at c <= {K}")
    print("\n".join(out))
    open(os.path.join(HERE, f"locality600_{K}.log"), "w").write("\n".join(out) + "\n")
