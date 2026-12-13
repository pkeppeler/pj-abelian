"""L21 K3, task 1: independent check of L24's pair lemma F and covering claim (J) (lines/L24/LAP.md sec. 6.2),
written without L24's code. Tiles: analysis/referee_8/ref8_tiles.py; odometer: referee 10's toppling odometer
(analysis/referee_10/ref10_web.py, function odometer only). Adjacency (Annals sec. 9) written here:
  v_i0 = v(C_i, C_0) from ref8's lattice_of, a_i0 = A_{C_0} v_i0, v_0i = i v_i0, a_0i = -i a_i0 (Lemma 5.1 flip rules);
  L: same circle C', cent' - cent = e v_i0, slope' - slope = e a_i0 (e = +-1, same e);
  R: same with v_0i, a_0i;
  S: one piece h on a parent C_i of the other piece's circle C_0: cent(h) - cent(h0) = i^s (v_i0 + v_0i)/2,
     slope(h) - slope(h0) = (-i)^s (a_i0 + a_0i)/2, same s.
  Unit circles (c = 1) get L/R only through the semi-proper base vectors {-1-i, 1, i}; reported separately (L1/R1).
Pieces: the tiles T0 + lambda (lambda in {0, +-v_10, +-v_20, +-v_30}) and their iterated non-degenerate subtiles,
depth <= DEPTH; G_p = global extension (g_P shifted plus the affine part fitted on foot(p)).
Checks, for every generic circle 1 < c <= K:
  F   for every related pair (p1, p2) and every x in foot(p1) cap foot(p2) cap foot(T0), y in N(x):
      |G_p2(y) - G_p1(y)| <= 1, and = 0 when both squares of the edge xy lie in p1 or p2;
  J   at every k >= 3 point of W and at the centre when c4 = 0: some related pair (p1, p2) with x in dT(p1),
      Nbar(x) in foot(p1) u foot(p2), and at most one y in N(x) - foot(p1) whose edge has a square outside p1 u p2;
  ID  at those x, for the pair found: Lap G_p1(x) = 1, the neighbours outside foot(p1) lie in foot(p2), and
      Lap g(x) = 1 + sum of D(y) over them (the identity of LAP.md Lemma 1);
  K4  number of W points with k >= 4 other than the centre.
Usage: python3 k3_pairs.py K DEPTH [--log]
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
        subs0 = [r for r in children(tops[0])]
        W = [x for x in fI if not any(x in r["inner"] for r in subs0)]
        kk = {x: sum(1 for r in subs0 if x in r["V"]) for x in W}
        c4 = 2 * sum(p[0] for p in T.quad[1:4]) - C[0]
        p2c = tops[0]["cen2"]; cen = (p2c[0] // 2, p2c[1] // 2) if p2c[0] % 2 == 0 and p2c[1] % 2 == 0 else None
        for x in W:
            if kk[x] >= 4 and x != cen: fails.append(("K4 point off the centre", C, x)); st["K4 off centre"] += 1
        targets = [x for x in W if kk[x] >= 3] + ([cen] if (c4 == 0 and cen in W) else [])
        # F at every vertex of foot(T0), and J at the targets
        for x in fT:
            pcs = pieces_at(x)
            is_t = x in targets
            foundJ = None
            for i in range(len(pcs)):
                for j in range(len(pcs)):
                    if i == j: continue
                    p1, d1 = pcs[i]; p2, d2 = pcs[j]
                    if j > i or is_t:
                        rel = related(p1, p2)
                        if not rel: continue
                        if j > i:
                            for e in N4:
                                y = ga(x, e); a, b = esq(x, y)
                                D = p2["ext"](y) - p1["ext"](y)
                                cov = (a in p1["S"] or a in p2["S"]) and (b in p1["S"] or b in p2["S"])
                                st["F tested (pair, x, y)"] += 1
                                if abs(D) > 1: fails.append(("F |D| > 1", C, x, y, sorted(rel))); 
                                if cov and D != 0: fails.append(("F D != 0 on a covered edge", C, x, y, sorted(rel)))
                        if is_t and foundJ is None:
                            if x in p1["inner"]: continue
                            nb = [ga(x, e) for e in N4]
                            if not all(z in p1["V"] or z in p2["V"] for z in nb + [x]): continue
                            outs = [z for z in nb if z not in p1["V"]]
                            unc = []
                            for z in outs:
                                a, b = esq(x, z)
                                if not ((a in p1["S"] or a in p2["S"]) and (b in p1["S"] or b in p2["S"])): unc.append(z)
                            if len(unc) <= 1: foundJ = (p1, p2, d1, d2, outs, rel)
            if is_t:
                kind = "centre" if x == cen else f"k={kk[x]}"
                if foundJ is None:
                    fails.append(("J no pair", C, x, kind)); st[f"J {kind}: no pair"] += 1
                else:
                    p1, p2, d1, d2, outs, rel = foundJ
                    st[f"J {kind}: pair found, max depth {max(d1, d2)}, {'/'.join(sorted(rel))}"] += 1
                    LG = sum(p1["ext"](ga(x, e)) for e in N4) - 4 * p1["ext"](x)
                    Lg = sum(g(ga(x, e)) for e in N4) - 4 * g(x)
                    rhs = LG + sum(p2["ext"](z) - p1["ext"](z) for z in outs)
                    if LG != 1: fails.append(("ID Lap G_p1(x) != 1", C, x))
                    if not all(z in p2["V"] for z in outs): fails.append(("ID outside neighbour not in p2", C, x))
                    if rhs != Lg: fails.append(("ID identity fails", C, x))
                    if Lg < 0: fails.append(("Lap g < 0 at a junction (!)", C, x))
    out = [f"k3_pairs.py: K = {K}, depth <= {DEPTH}, generic circles only"]
    for k_, v in sorted(st.items()): out.append(f"  {k_}: {v}")
    for k_, v in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k_}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    first: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"k3_pairs_{K}_d{DEPTH}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), int(sys.argv[2])))
