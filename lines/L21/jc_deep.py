"""jc_deep.py: JC.md sec. 2.17. (JC) and the (EF) shape at junctions/centres of DEEPER pieces X of T0's hierarchy (X at depth <= MAXD), all in the C0 world. Base: L21 independent certificate of (JC), the junction chain statement of L24 (lines/L24/LAP.md sec. 8.8), written
without L23's or L24's code. ref8 tiles, referee 10 odometer, own hierarchy (T0, its six neighbours, down to units).
At every junction x (k = 3 point of W of T0) and at the centre when c4 = 0: A = the level-1 subtile owning two squares
at x (at the centre: each subtile through x), y = a neighbour of x outside T(A), e = y - x. JC: some piece P strictly
below A on A's tower at x with x - e in T(P) and y not in T(P), and some piece Q containing x and y, have identical
global extensions (same circle, shifts congruent mod Lambda, equal extensions at three points).
Records: min depth of P below A; where the shallowest witness Q lies (under B or C, in a neighbour tile, ...);
whether (P, Q) is a single left-lattice step.
Usage: python3 jc_check.py K [--log]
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

MAXD = 2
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
        def related(p, q):
            out = set()
            dc = gs(q["cen2"], p["cen2"]); ds = (2 * (q["slope"][0] - p["slope"][0]), 2 * (q["slope"][1] - p["slope"][1]))
            if p["P"] == q["P"]:
                tag = "1" if p["P"][0] == 1 else ""
                for v, a, _ in vecs(p["P"]):
                    for e in (1, -1):
                        if dc == gk(2 * e, v) and ds == (2 * e * a[0], 2 * e * a[1]): out.add("L" + tag)
                        v0 = gm(I, v); a0 = (a[1], -a[0])          # -i * a
                        if dc == gk(2 * e, v0) and ds == (2 * e * a0[0], 2 * e * a0[1]): out.add("R" + tag)
            for h, h0 in ((p, q), (q, p)):
                if h0["P"][0] <= 1: continue
                for v, a, Q in vecs(h0["P"]):
                    if Q != h["P"]: continue
                    vv = ga(v, gm(I, v)); aa = (a[0] + a[1], a[1] - a[0])      # a + (-i) a
                    dcc = gs(h["cen2"], h0["cen2"])
                    dss = (2 * (h["slope"][0] - h0["slope"][0]), 2 * (h["slope"][1] - h0["slope"][1]))
                    for s in range(4):
                        w1 = gm(IPOW[s], vv); w2 = (MIPOW[s][0] * aa[0] - MIPOW[s][1] * aa[1], MIPOW[s][0] * aa[1] + MIPOW[s][1] * aa[0])
                        if dcc == w1 and dss == w2: out.add("S")
            return out
        def same_chain(P1, P2):
            if P1["P"] != P2["P"]: return False
            Q_ = P1["P"]
            if Q_[0] > 1:
                v1, v2, _ = R8.lattice_of(tiles[Q_]); det = v1[0] * v2[1] - v1[1] * v2[0]
                dt = gs(P1["sh"], P2["sh"])
                if (dt[0] * v2[1] - dt[1] * v2[0]) % det or (v1[0] * dt[1] - v1[1] * dt[0]) % det: return False
            return all(P1["ext"](z) == P2["ext"](z) for z in ((0, 0), (1, 0), (0, 1)))
        def path_of(anc):
            return tuple(a["P"][0] for a in anc)

        def ctype(Cx):
            if Cx[0] <= 1: return "unit"
            qcs = sorted(Q[0] for Q in tiles[Cx].quad[1:4])
            return "Ford" if qcs[0] == 0 else ("Diamond" if qcs[1] == 1 else "generic")
        allX = []; fr = [(tops[0], 0)]
        while fr:
            X, dX = fr.pop(); allX.append((X, dX))
            if dX < MAXD: fr.extend((ch, dX + 1) for ch, sg in kids(X))
        for X, dX in allX:
            if X["P"][0] <= 1: continue
            subsX = [ch for ch, sg in kids(X)]
            if not subsX: continue
            fIX = R8.inner(X["S"])
            W0X = [x for x in fIX if not any(x in r["inner"] for r in subsX)]
            kkX = {x: sum(1 for r in subsX if x in r["V"]) for x in W0X}
            c4X = 2 * sum(p[0] for p in tiles[X["P"]].quad[1:4]) - X["P"][0]
            p2c = X["cen2"]; cenX = (p2c[0] // 2, p2c[1] // 2) if p2c[0] % 2 == 0 and p2c[1] % 2 == 0 else None
            juncX = {x for x in W0X if kkX[x] >= 3} | ({cenX} if (c4X == 0 and cenX in W0X) else set())
            lvl = ("T0" if dX == 0 else "depth %d" % dX) + ", X " + ctype(X["P"])
            for x in sorted(juncX):
                sq = sqat(x); tw = towers(x)
                if x != cenX and any(kkX[x] > 3 for _ in [0]): st[f"[{lvl}] k>3 point"] += 1
                Aset = [A for A in subsX if sum(q in A["S"] for q in sq) == 2] if x != cenX else [A for A in subsX if any(q in A["S"] for q in sq)]
                kind_x = "centre" if x == cenX else "junction"
                for A in Aset:
                    sqA = [q for q in sq if q in A["S"]]
                    outs = [ga(x, e) for e in N4 if ga(x, e) not in A["V"]]
                    for y in outs:
                        e = gs(y, x); xm = gs(x, e)
                        below = [(p, anc) for p, anc in tw if A in anc and p is not A and xm in p["V"] and y not in p["V"]]
                        Qs = [(q, anc) for q, anc in tw if y in q["V"]]
                        found = [(p, q) for p, ap in below for q, aq in Qs if same_chain(p, q)]
                        if not found:
                            if ctype(X["P"]) == "generic": fails.append(("JC(X): no chain", C, X["P"], dX, x, y, kind_x))
                            st[f"[{lvl}] {kind_x}: NO chain"] += 1; continue
                        st[f"[{lvl}] {kind_x}: JC holds"] += 1
                        if len(sqA) != 2: continue
                        split = [(p, anc) for p, anc in below if sum(q in p["S"] for q in sqA) == 1 and sum(q in anc[-2]["S"] for q in sqA) == 2]
                        if not split:
                            st[f"[{lvl}] {kind_x}: no split below A"] += 1; continue
                        Ap = split[0][1][-2]
                        sgs = [sg for ch, sg in kids(Ap) if any(q in ch["S"] for q in sqA)]
                        wit = [p for p, anc in split if any(f[0] is p for f in found)]
                        allsplit = all(any(f[0] is p for p, _ in split) for f in found)
                        st[f"[{lvl}] {kind_x}: split piece A' {ctype(Ap['P'])}; same-sign {len(set(sgs)) == 1}; split children that are witnesses {len(wit)}/{len(split)}; every witness a split child {allsplit}"] += 1

    out = [f"jc_deep.py: K = {K}, generic circles, junctions of pieces X down to depth {MAXD} below T0"]
    for k_, v in sorted(st.items(), key=str): out.append(f"  {k_}: {v}")
    for k_, v in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k_}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    first: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"jc_deep_{K}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), 1))
