"""L21 K2: test of L25's DIAG process (lines/L25 CHAINS.md, milestone-1 plan) at the 2+2 k = 2 points, in particular at
L21's double junctions (lines/L21/K2.md). For each 2+2 non-centre k = 2 point x of a generic tile: list all pairs of
pieces (depth <= DEPTH) owning diagonally opposite squares at x that are L, R or S related (own adjacency code, as in
k3_pairs.py); from each, run DIAG: decompose the larger piece (more squares) into its child keeping its square at x,
until the pair is left-lattice adjacent or has identical global extensions ("chain reached"; checked on a 5x5
window of points around x, sufficient since both are a global odometer plus affine), loses its relation, or gets stuck. Reports outcomes split by
whether x is a double junction (descent of K2.md sec. 4 stops with both sides split).
Usage: python3 k2_diag.py K DEPTH [--log]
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
            if any(len(own(r)) >= 3 for r in sx): continue
            # double junction? (descent with chain keys replaced by L-relation, as in k2_descent)
            A, B = sx; dj = False
            while True:
                rel = related(A, B)
                if "L" in rel or "L1" in rel: break
                mv = False
                for side in (0, 1):
                    Y = (A, B)[side]
                    if Y["P"][0] <= 1: continue
                    ch = [z for z in children(Y) if any(q in z["S"] for q in own(Y))]
                    if len(ch) == 1:
                        if side == 0: A = ch[0]
                        else: B = ch[0]
                        mv = True; break
                if not mv: dj = True; break
            where = "double junction" if dj else "descent ends at L-pair"
            pcs = [p for p, d in pieces_at(x)]
            # all related diagonal pairs among pieces of depth <= DEPTH
            dpairs = []
            for (q1, q2) in ((sqx[0], sqx[2]), (sqx[1], sqx[3])):
                o1 = [p for p in pcs if q1 in p["S"]]; o2 = [p for p in pcs if q2 in p["S"]]
                for p in o1:
                    for q in o2:
                        if p is q: continue
                        r = related(p, q)
                        if r: dpairs.append((p, q, q1, q2, r))
            if not dpairs:
                st[f"{where}: no L/R/S-related diagonal pair within depth {DEPTH}"] += 1
                fails.append(("no related diagonal pair", C, x, where)); continue
            # DIAG process from each related pair: decompose the larger piece (more squares) keeping its square
            okany = False; trail = None
            for (p, q, q1, q2, r) in dpairs:
                P_, Q_ = p, q; ok = None; types = []
                for it in range(30):
                    rr = related(P_, Q_)
                    types.append("/".join(sorted(rr)) or "-")
                    samechain = all(P_["ext"](z) == Q_["ext"](z) for z in [(x[0] + a_, x[1] + b_) for a_ in (-2, 0, 2) for b_ in (-2, 0, 2)])
                    if "L" in rr or "L1" in rr or samechain: ok = "chain reached (L, or identical extensions)"; break
                    if not rr: ok = "lost relation, not a chain"; break
                    big = P_ if len(P_["S"]) >= len(Q_["S"]) else Q_
                    if big["P"][0] <= 1: ok = "stuck at units"; break
                    sq = q1 if big is P_ else q2
                    ch = [z for z in children(big) if sq in z["S"]]
                    if not ch: ok = "depth cap"; break
                    if big is P_: P_ = ch[0]
                    else: Q_ = ch[0]
                st[f"{where}: DIAG from a related diagonal pair: {ok}"] += 1
                if ok.startswith("chain reached"): okany = True
                if ok == "lost relation" and trail is None: trail = types
            st[f"{where}: some DIAG run reaches L: {okany}"] += 1
            if not okany: fails.append(("DIAG never reaches L", C, x, where, trail))
    out = [f"k2_diag.py: K = {K}, depth <= {DEPTH}, generic circles only"]
    for k_, v in sorted(st.items(), key=str): out.append(f"  {k_}: {v}")
    for k_, v in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k_}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    first: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"k2_diag_{K}_d{DEPTH}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), int(sys.argv[2])))
