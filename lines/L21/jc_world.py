"""jc_world.py: bridge test of L27 CH.md sec. 4: is the JC partner Q_i the C0-world image of an A-world piece owning s_i + e? (JC.md sec. 2.6)
Base: independent certificate of (JC), the junction chain statement of L24 (lines/L24/LAP.md sec. 8.8), written
without L23's or L24's code. ref8 tiles, referee 10 odometer, own hierarchy (T0, its six neighbours, down to units).
At every junction x (k = 3 point of W of T0) and at the centre when c4 = 0: A = the level-1 subtile owning two squares
at x (at the centre: each subtile through x), y = a neighbour of x outside T(A), e = y - x. JC: some piece P strictly
below A on A's tower at x with x - e in T(P) and y not in T(P), and some piece Q containing x and y, have identical
global extensions (same circle, shifts congruent mod Lambda, equal extensions at three points).
Records: min depth of P below A; where the shallowest witness Q lies (under B or C, in a neighbour tile, ...);
whether (P, Q) is a single left-lattice step.
Usage: python3 jc_struct.py K [--log]
jc_struct.py = jc_check.py plus structure statistics (JC.md sec. 2): split children of A's tower at x,
which of them are witnesses, whether Q owns the reflected square s_i + e, and the lowest related ancestor pair.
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

DUMPED=[]
WSTAT = []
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
        def piece(P, sh, base=None):
            key = (P, sh, id(base))
            if key in cache: return cache[key]
            g = base if base is not None else G[C]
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
            rec["base"] = base; cache[key] = rec; return rec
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
        for x in sorted(junctions):
            sq = sqat(x)
            tw = towers(x)
            lvl1 = [ch for ch, sg in kids(tops[0])]
            Aset = [A for A in lvl1 if sum(q in A["S"] for q in sq) == 2] if x != cen else [A for A in lvl1 if any(q in A["S"] for q in sq)]
            kind_x = "centre" if x == cen else "junction"
            for A in Aset:
                outs = [ga(x, e) for e in N4 if ga(x, e) not in A["V"]]
                for y in outs:
                    e = gs(y, x); xm = gs(x, e)
                    below = [(p, anc) for p, anc in tw if A in anc and p is not A and xm in p["V"] and y not in p["V"]]
                    Qs = [(q, anc) for q, anc in tw if y in q["V"]]
                    found = []
                    for p, ap in below:
                        for q, aq in Qs:
                            if same_chain(p, q):
                                found.append((len(ap) - ap.index(A) - 1, q, aq, p))
                    if not found:
                        fails.append(("JC: no chain", C, x, y, kind_x)); st[f"{kind_x}: NO chain"] += 1; continue
                    st[f"{kind_x} (x, y): JC holds"] += 1
                    dmin = min(f[0] for f in found)
                    st[f"{kind_x}: min depth of P below A = {dmin}"] += 1
                    # describe the best (shallowest) witness
                    d0, q, aq, p = min(found, key=lambda f: (f[0], len(f[2])))
                    if aq[0] is not tops[0]: rel = "Q in a neighbour tile"
                    else:
                        top1 = aq[1] if len(aq) > 1 else None
                        rel = "Q under B or C (the subtiles owning the other squares)" if top1 is not None and top1 is not A else ("Q under A" if top1 is A else "Q = T0")
                    st[f"{kind_x}: witness Q: {rel}"] += 1
                    r = related(p, q)
                    sqA=[q for q in sq if q in A["S"]]
                    splitkids=[(pp,ap_) for pp,ap_ in below if sum(q in pp["S"] for q in sqA)==1 and sum(q in ap_[-2]["S"] for q in sqA)==2]
                    wit=[(pp,ap_) for pp,ap_ in splitkids if any(f[3] is pp for f in found)]
                    st[f"{kind_x} split children {len(splitkids)} witnesses {len(wit)}"]+=1
                    sk=set(id(pp) for pp,_ in splitkids)
                    st[f"{kind_x} every witness P is a split child: {all(id(f[3]) in sk for f in found)}"]+=1
                    for pp,ap_ in wit:
                        Ap=ap_[-2]; s_i=[q for q in sqA if q in pp["S"]][0]; s_ref=ga(s_i,e)
                        for f in found:
                            if f[3] is not pp: continue
                            qq,aq_=f[1],f[2]
                            # A's world (orchestrator / L27 CH.md sec. 4): is Q the image of an A-world piece owning s_i + e?
                            if A["P"][0] > 1:
                                lat = R8.lattice_of(tiles[A["P"]])
                                lams = [gk(sg_, v) for v in lat for sg_ in (1, -1)]
                                Ns = [piece(A["P"], ga(A["sh"], lam), A["ext"]) for lam in lams]
                                Ns = [Nn for Nn in Ns if s_ref in Nn["S"]]
                                Ws = []; fr = list(Ns)
                                while fr:
                                    w = fr.pop(); Ws.append(w)
                                    if w["P"][0] > 1:
                                        for (Q2, sh2, pt) in tiles[w["P"]].subs:
                                            if sh2 is None: continue
                                            ch = piece(Q2, ga(w["sh"], sh2), A["ext"])
                                            if s_ref in ch["S"]: fr.append(ch)
                                exact = any(w["P"] == qq["P"] and w["sh"] == qq["sh"] and all(w["ext"](z) == qq["ext"](z) for z in ((0,0),(1,0),(0,1))) for w in Ws)
                                chain = any(same_chain(w, qq) for w in Ws)
                                setonly = any(w["P"] == qq["P"] and w["sh"] == qq["sh"] for w in Ws)
                                WSTAT.append((exact, chain, setonly, id(qq), id(pp)))
                                yv = [w["ext"](y) - qq["ext"](y) for w in Ws if y in w["V"]]
                                st[f"{kind_x} A-world pieces owning s_i+e: value at y minus G_Q(y) (= dev(A)): {sorted(set(yv))}"]+=1
                                st[f"{kind_x} dev(A) = G_A(y) - g(y) = {A['ext'](y) - g(y)}; G_P(y) - g(y) = {pp['ext'](y) - g(y)}"]+=1
                            else:
                                WSTAT.append(("unitA",)*5)
                            # lowest related ancestor pair
                            ancP=list(ap_[:-1])[::-1]; ancQ=list(aq_[:-1])[::-1]
                            best=None
                            for a_i,a1 in enumerate(ancP):
                                for b_i,b1 in enumerate(ancQ):
                                    if a1 is b1: rr="="
                                    else:
                                        rr="".join(sorted(related(a1,b1)))
                                        if not rr and same_chain(a1,b1): rr="SC"
                                    if rr:
                                        cand=(a_i+b_i,a_i,b_i,rr,a1["P"][0],b1["P"][0])
                                        if best is None or cand<best: best=cand
                                        break
                            st[f"{kind_x} witness Q owns s_i + e: {ga(s_i, e) in qq['S']}"]+=1
                            st[f"{kind_x} lowest related ancestors: up {best[1]} on P side, up {best[2]} on Q side, rel {best[3]}"]+=1
                            w_ = WSTAT[-1]
                            cat = "local: (A', parent Q) R/S" if (best[1] == 0 and best[2] == 0) else "non-local"
                            st[f"{kind_x} A-world [{cat}]: Q = A-world piece exactly (set+ext) {w_[0]}; Q in one chain with an A-world piece owning s_i+e {w_[1]}; same set only {w_[2]}"]+=1
                    st[f"{kind_x}: witness (P, Q) relation: {'L (one Lemma 0 step)' if ('L' in r or 'L1' in r) else 'same extension, not L-adjacent'}; circle c = {'unit' if p['P'][0] == 1 else 'c > 1'}"] += 1
    out = [f"jc_check.py: K = {K}, generic circles"]
    for k_, v in sorted(st.items(), key=str): out.append(f"  {k_}: {v}")
    for k_, v in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k_}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    first: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"jc_world_{K}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), 1))
