"""L21 SG: independent check of ghost inheritance (LAP.md sec. 8) and of the case split behind the induction route of
lines/L21/SG.md. For a generic tile T = T_{C} (canonical; G_T = g_C), x on dT, y in N(x) outside T, and a subtile S
of T owning at least one of T's squares at x: dev = G_S(y) - g(y) (SG: dev = 0). Case I: one subtile S' of the
neighbour tile owns both squares of the edge xy; then also report the L/R/S relation of (S, S'). Case II: the two
squares lie in two different subtiles of the neighbour (x is a seam end of the neighbour's decomposition).
ref8 tiles, referee 10 odometer, own adjacency code (k3_pairs.py). Generic circles only.
Usage: python3 sg_check.py K 1 [--log]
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
        fT = R8.foot(T.S); fI = R8.inner(T.S)
        T0 = tops[0]; subsT = children(T0)
        nbrs = tops[1:]
        for x in fT - fI:
            sqx = [(x[0], x[1]), (x[0] - 1, x[1]), (x[0] - 1, x[1] - 1), (x[0], x[1] - 1)]
            for e in N4:
                y = ga(x, e)
                if y in T0["V"]: continue
                a, b = esq(x, y)
                # the neighbour tile owning the squares along xy, and its subtiles owning them
                Tn = [t for t in nbrs if a in t["S"] or b in t["S"]]
                if len(Tn) != 1 or not (a in Tn[0]["S"] and b in Tn[0]["S"]):
                    st["edge squares in two different neighbour tiles (skipped)"] += 1; continue
                Tn = Tn[0]
                own_e = [z for z in children(Tn) if a in z["S"] or b in z["S"]]
                case = "I (one neighbour subtile owns both edge squares)" if any(a in z["S"] and b in z["S"] for z in own_e) else "II (edge squares in two neighbour subtiles: seam end of the neighbour)"
                for S in subsT:
                    if not any(q in S["S"] for q in sqx): continue
                    dev = S["ext"](y) - g(y)
                    # also the SG-with-T0 form: G_T0 = g globally, so dev is G_S - G_T0
                    split = sum(1 for z in subsT if any(q in z["S"] and q in T0["S"] for q in sqx)) > 1
                    key = f"SG {case}; T's squares at x split among subtiles: {split}: dev = {dev}"
                    st[key] += 1
                    if dev != 0: fails.append(("SG dev != 0", C, x, y, case, split))
                    # tower of S at x: follow every branch down to unit pieces; record dev changes and the kind of piece
                    def kind(P):
                        if P[0] <= 1: return "unit"
                        cs_ = sorted(q[0] for q in tiles[P].quad[1:4])
                        return "FD" if (cs_[0] == 0 or cs_[1] == 1) else "gen"
                    stack = [(S, dev, [])]
                    while stack:
                        Pc, dv, path = stack.pop()
                        if Pc["P"][0] <= 1:
                            st[f"tower to unit: dev changes {tuple(path) if path else 'never'}"] += 1
                            continue
                        mine = [q for q in sqx if q in Pc["S"]]
                        kids = [z for z in children(Pc) if any(q in z["S"] for q in mine)]
                        split = len(kids) > 1
                        for z in kids:
                            dz = z["ext"](y) - g(y)
                            npath = path + ([f"{kind(Pc['P'])}{'-split' if split else ''}:{dv}->{dz}"] if dz != dv else [])
                            st[f"tower step at a {kind(Pc['P'])} piece, {'split' if split else 'single owner'}: dev {dv}->{dz}"] += 1
                            stack.append((z, dz, npath))
                    if case.startswith("I "):
                        Sp = [z for z in own_e if a in z["S"] and b in z["S"]][0]
                        r = related(S, Sp)
                        st[f"case I: relation of (S, S') = {'/'.join(sorted(r)) or '-'}"] += 1
    out = [f"sg_check.py: K = {K}, depth <= {DEPTH}, generic circles only"]
    for k_, v in sorted(st.items(), key=str): out.append(f"  {k_}: {v}")
    for k_, v in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k_}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    first: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"sg_check_{K}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), int(sys.argv[2])))
