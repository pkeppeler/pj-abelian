"""L21 K2: descent at the 2+2 k = 2 points (lines/L21/K2.md). Starting from the two level-1 subtiles (A, B) at x,
repeatedly replace a side by its unique child owning that side's two squares at x, until (A, B) is a left-lattice
adjacent pair (then A, B lie in one chain, Lemma 0, and cover Nbar(x)), or no side can descend (both sides split, or
units). Reports the outcomes. Infrastructure as in k3_pairs.py (own adjacency code; ref8 tiles; R10 odometer).
Usage: python3 k2_descent.py K DEPTH [--log]   (DEPTH unused except for the piece cache)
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
        def pieces_at(x):
            out = []; frontier = [(p, 0) for p in tops if x in p["V"]]
            while frontier:
                p, dp = frontier.pop(); out.append((p, dp))
                if dp < DEPTH:
                    for ch in children(p):
                        if x in ch["V"]: frontier.append((ch, dp + 1))
            return out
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
        def esq(x, y):
            if x[0] == y[0]:
                m = min(x[1], y[1]); return (x[0] - 1, m), (x[0], m)
            m = min(x[0], y[0]); return (m, x[1] - 1), (m, x[1])
        fI = R8.inner(T.S)
        subs0 = children(tops[0])
        W = [x for x in fI if not any(x in r["inner"] for r in subs0)]
        p2c = tops[0]["cen2"]; cen = (p2c[0] // 2, p2c[1] // 2) if p2c[0] % 2 == 0 and p2c[1] % 2 == 0 else None
        for x in W:
            sx = [r for r in subs0 if x in r["V"]]
            if len(sx) != 2 or x == cen: continue
            sqx = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
            def own(p): return [q for q in sqx if q in p["S"]]
            if any(len(own(r)) >= 3 for r in sx): st["trivial (one subtile owns >= 3 squares)"] += 1; continue
            A, B = sx
            # 2+2: descend
            steps = 0; outcome = None
            while True:
                rel = related(A, B)
                if "L" in rel or "L1" in rel: outcome = f"L-pair reached after {steps} steps"; break
                # try to descend a side whose 2 squares lie in one child
                moved = False
                for side in (0, 1):
                    Y = (A, B)[side]
                    if Y["P"][0] <= 1: continue
                    oy = own(Y)
                    ch = [z for z in children(Y) if any(q in z["S"] for q in oy)]
                    if len(ch) == 1:
                        if side == 0: A = ch[0]
                        else: B = ch[0]
                        moved = True; steps += 1; break
                if moved: continue
                # classify stop
                kinds = []
                for Y in (A, B):
                    if Y["P"][0] <= 1: kinds.append("unit")
                    else:
                        oy = own(Y); ch = [z for z in children(Y) if any(q in z["S"] for q in oy)]
                        kinds.append(f"split into {len(ch)}")
                outcome = "stop: rel=" + ("/".join(sorted(rel)) or "-") + ", sides " + ", ".join(sorted(kinds))
                if all(k_.startswith("split into 2") for k_ in kinds):
                    owners = {}
                    for Y in (A, B):
                        for z in children(Y):
                            for q in sqx:
                                if q in z["S"] and q in own(Y): owners[q] = z
                    diag = [(sqx[0], sqx[2]), (sqx[1], sqx[3])]
                    dres = []
                    for (q1, q2) in diag:
                        r = related(owners[q1], owners[q2])
                        dres.append("/".join(sorted(r)) or "-")
                    adj = []
                    for i_ in range(4):
                        r = related(owners[sqx[i_]], owners[sqx[(i_ + 1) % 4]])
                        adj.append("/".join(sorted(r)) or "-")
                    outcome += " | diagonals: " + ",".join(sorted(dres)) + " | L among adjacent: " + str(sum("L" in a_ for a_ in adj))
                break
            st[outcome] += 1
    out = [f"k2_descent.py: K = {K}, depth <= {DEPTH}, generic circles only"]
    for k_, v in sorted(st.items(), key=str): out.append(f"  {k_}: {v}")
    for k_, v in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k_}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    first: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"k2_descent_{K}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), int(sys.argv[2])))
