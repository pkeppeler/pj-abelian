"""jc_t7all.py: JC.md sec. 2.34. jc_t7canon.py plus the triple-step test at NON-generic levels above the split (Diamond, and Ford one-owner A), covering the depth-2 string-tile cases.
Base: jc_t7canon.py: JC.md sec. 2.33. Overlap junction faces (two T1 members): does a pairwise touching successor triple exist with NO C1-circle member (A refined to its child, the other T1 member refined), i.e. the shape of L23's canonical P2 successor (Q2+, S3-, T2+)? Also the sec. 2.29 map.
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
                            Ap0=ap_[-2]
                            def ctype(Cx):
                                if Cx[0]<=1: return "unit"
                                qcs=sorted(Q[0] for Q in tiles[Cx].quad[1:4])
                                return "Ford" if qcs[0]==0 else ("Diamond(two unit parents)" if qcs[1]==1 else ("generic, one unit parent" if qcs[0]==1 else "generic, parents c>1"))
                            cat_=("local "+"".join(sorted(best[3]))) if (best[1]==0 and best[2]==0) else "non-local"
                            sgs=[sg for ch,sg in kids(Ap0) if any(q_ in ch["S"] for q_ in sqA)]
                            tq=gs(qq["sh"],pp["sh"]); import math
                            cch=pp["P"][0]; rq=math.isqrt(cch)
                            para = (tq[0]*e[1]-tq[1]*e[0]==0) and (tq[0]*e[0]+tq[1]*e[1]>0)
                            acr=[q_ for q_,aq2 in Qs if aq2[0] is tops[0] and s_ref in q_["S"]]
                            rels=set()
                            for q_ in acr:
                                r_=related(Ap0,q_)
                                if r_: rels |= {"S" if "S" in r_ else "".join(sorted(r_))}
                            ancS=[a_ for a_ in aq_[1:-1] if "S" in related(Ap0,a_)]
                            Qisch = any(qq in [ch for ch,sg in kids(a_)] for a_ in ancS)
                            def ct2(Cx):
                                if Cx[0]<=1: return "U"
                                qcs=sorted(Q[0] for Q in tiles[Cx].quad[1:4])
                                return "F" if qcs[0]==0 else ("D" if qcs[1]==1 else "g")
                            segA=ap_[ap_.index(A):-1]          # A ... A'
                            fd=[Y for Y in segA if ct2(Y["P"]) in "FD"]
                            firstFD=fd[0] if fd else None
                            def wtype(Y):
                                lat=R8.lattice_of(tiles[Y["P"]])
                                n=sum(1 for v in lat for sg_ in (1,-1) if any(q_ in R8.shift(Y["S"], gk(sg_,v)) for q_ in sq if q_ not in Y["S"]))
                                return n+1
                            for Y in segA:
                                if ct2(Y["P"])!="g":
                                    idxY = ap_.index(Y); Up2 = ap_[idxY+1] if idxY+1 < len(ap_) else None
                                    if Up2 is not None and kind_x == "junction" and all(q_ in Up2["S"] for q_ in sqA):
                                        BCs2 = [r for r in lvl1 if r is not A and any(q_ in r["S"] for q_ in sq)]
                                        def towr2(R0):
                                            sR = [q_ for q_ in sq if q_ in R0["S"]][0]
                                            return [p_ for p_, an in tw if R0 in an and sR in p_["S"]]
                                        def touch2(P1, P2): return not (P1["S"] & P2["S"]) and len(P1["V"] & P2["V"]) >= 2
                                        def crel2(c1, c2):
                                            if c1 == c2: return "same"
                                            if c1[0] > 1 and c2 in tiles[c1].quad[1:4]: return "par"
                                            if c2[0] > 1 and c1 in tiles[c2].quad[1:4]: return "par"
                                            return "-"
                                        f3 = [1 for b_ in towr2(BCs2[0]) for c_ in towr2(BCs2[1]) if touch2(Up2, b_) and touch2(Up2, c_) and touch2(b_, c_)
                                              and "-" not in (crel2(Up2["P"], b_["P"]), crel2(Up2["P"], c_["P"]), crel2(b_["P"], c_["P"]))]
                                        st[f"T7STEP-ALL: Y type {ct2(Y['P'])} (non-generic level above the split): next-level touching triple exists {bool(f3)}; U' type {ct2(Up2['P'])}"] += 1
                                    continue
                                latY=R8.lattice_of(tiles[Y["P"]]); qsY=tiles[Y["P"]].quad[1:4]
                                dj=[jv for jv,v in enumerate(latY) for sg_ in (1,-1) if any(q_ in R8.shift(Y["S"], gk(sg_,v)) for q_ in sq if q_ not in Y["S"])]
                                Ci=qsY[dj[0]]
                                # pieces of Y's hierarchy of circle Ci owning A's squares
                                fr2=[Y]; ci_both=False; ci_any=0
                                while fr2:
                                    Z=fr2.pop()
                                    if Z is not Y and Z["P"]==Ci and any(q_ in Z["S"] for q_ in sqA):
                                        ci_any+=1
                                        if all(q_ in Z["S"] for q_ in sqA): ci_both=True
                                    fr2.extend(ch for ch,sg in kids(Z) if any(q_ in ch["S"] for q_ in sqA))
                                onTower = any(Z["P"]==Ci for Z in ap_[ap_.index(Y)+1:])
                                # triple test at the next level: U' = next tower piece below Y (owning both squares)
                                idxY = ap_.index(Y); Up = ap_[idxY+1] if idxY+1 < len(ap_) else None
                                if Up is not None and kind_x == "junction":
                                    BCs = [r for r in lvl1 if r is not A and any(q_ in r["S"] for q_ in sq)]
                                    def towr(R0):
                                        sR = [q_ for q_ in sq if q_ in R0["S"]][0]
                                        return [p_ for p_, an in tw if R0 in an and sR in p_["S"]]
                                    def touch(P1, P2):
                                        return not (P1["S"] & P2["S"]) and len(P1["V"] & P2["V"]) >= 2
                                    def crel(c1, c2):
                                        if c1 == c2: return "same"
                                        if c1[0] > 1 and c2 in tiles[c1].quad[1:4]: return "par"
                                        if c2[0] > 1 and c1 in tiles[c2].quad[1:4]: return "par"
                                        return "-"
                                    found3 = []
                                    for b_ in towr(BCs[0]):
                                        for c_ in towr(BCs[1]):
                                            if touch(Up, b_) and touch(Up, c_) and touch(b_, c_):
                                                rels = [crel(Up["P"], b_["P"]), crel(Up["P"], c_["P"]), crel(b_["P"], c_["P"])]
                                                if "-" not in rels: found3.append((b_, c_, rels))
                                    def labof(par, ch):
                                        for j_, (Q2, sh2, pt) in enumerate(tiles[par["P"]].subs):
                                            if sh2 is not None and Q2 == ch["P"] and ga(par["sh"], sh2) == ch["sh"]:
                                                qX = list(tiles[C].quad[1:4])
                                                def parents(c_): return set(tiles[c_].quad[1:4]) if c_[0] > 1 and c_ in tiles else set()
                                                role = {}
                                                for c_ in qX:
                                                    npar = sum(o in parents(c_) for o in qX if o != c_)
                                                    role[c_] = {2: "C1", 1: "C2", 0: "C3"}[npar]
                                                nm = role.get(Q2, "C4")
                                                return f"{nm}{'+-'[j_%2]}"
                                        return "?"
                                    def path(top_, p_):
                                        # label path from top_ down to p_ along towers at x
                                        anc_ = [an for pp_, an in tw if pp_ is p_][0]
                                        k_ = anc_.index(top_); seg_ = anc_[k_:]
                                        return ".".join(labof(seg_[i], seg_[i+1]) for i in range(len(seg_)-1)) or "="
                                    if Y is A:
                                        qX = list(tiles[C].quad[1:4])
                                        def parents_(c_): return set(tiles[c_].quad[1:4]) if c_[0] > 1 and c_ in tiles else set()
                                        rl = {c_: {2: "C1", 1: "C2", 0: "C3"}[sum(o in parents_(c_) for o in qX if o != c_)] for c_ in qX}
                                        roles = [rl.get(A["P"]), rl.get(BCs[0]["P"]), rl.get(BCs[1]["P"])]
                                        overlap = roles.count("C1") == 2
                                        if overlap:
                                            ok = [ (b_, c_) for b_, c_, rr in found3 if rl.get(b_["P"], "x") != "C1" and rl.get(c_["P"], "x") != "C1" and rl.get(Up["P"], "x") != "C1"]
                                            st[f"R2-overlap: canonical successor (all three refined off C1: U'=A-child, the other T1 refined) exists {bool(ok)}"] += 1
                                    if Y is A and found3:
                                        b_, c_, rels = found3[0]
                                        labA = labof(tops[0], A); labB = labof(tops[0], BCs[0]); labC = labof(tops[0], BCs[1])
                                        st[f"T7MAP: junction triple (A,B,C) = (T{labA}, T{labB}, T{labC}) -> next (A.{path(A, Up)}, B.{path(BCs[0], b_)}, C.{path(BCs[1], c_)}); circle rel {rels}"] += 1
                                    unitpar = any(Q_[0] == 1 for Q_ in tiles[Y["P"]].quad[1:4])
                                    st[f"T7STEP-UNITPARENT: generic Y has a unit parent {unitpar}; touching T4/T5-shaped successor exists {bool(found3)}"] += 1
                                    st[f"T7STEP: next-level triple (U', B', C') touching, T4/T5-type circles exists: {bool(found3)}; U' type {ct2(Up['P'])}"] += 1
                                st[f"F1 {kind_x}: generic Y above split: c_i {'1' if Ci[0]==1 else '>1'}; one C_i piece owns both {ci_both}; #C_i pieces touching {min(ci_any,3)}; C_i piece on A's tower below Y {onTower}"]+=1
                            st[f"FIRSTFD {kind_x}: tower A..A' types {''.join(ct2(Y['P']) for Y in segA)}; first FD is A' {firstFD is Ap0}; world tiles at x for first FD {wtype(firstFD) if firstFD else None}; for each generic Y above: {sorted(set(wtype(Y) for Y in segA if ct2(Y['P'])=='g'))}"]+=1
                            st[f"CJ2 {kind_x}: an ancestor of Q_i is an S-partner of A' {bool(ancS)}; Q_i is a child of it {Qisch}; Q_i itself S-related to A' {'S' in related(Ap0,qq)}"]+=1
                            st[f"CJ {kind_x}: pieces across owning s_i+e related to A' by: {sorted(rels) or 'nothing'}"]+=1
                            st[f"FORDSTEP {kind_x}: child c is a square {rq*rq==cch}; Q - P translation parallel to e and pointing out {para}; length = sqrt(c_child) {para and abs(tq[0])+abs(tq[1])==rq}"]+=1
                            st[f"FORDEND {kind_x}: split children signs {sorted(sgs)} -> {'same-sign' if len(set(sgs))==1 else 'opposite-sign'}; split child circle c {'unit' if pp['P'][0]==1 else '>1'}"]+=1
                            st[f"ATYPE {kind_x} [{cat_}]: split piece A' is {ctype(Ap0['P'])}; A' is A itself {Ap0 is A}"]+=1
                            if best[1]==0 and best[2]==0:
                                Ap_=ap_[-2]; Qp=aq_[-2]
                                dpar=gs(Qp["sh"],Ap_["sh"]); dch=gs(qq["sh"],pp["sh"])
                                def slot(par,ch):
                                    for j_,(Q2,sh2,pt) in enumerate(tiles[par["P"]].subs):
                                        if sh2 is not None and Q2==ch["P"] and ga(par["sh"],sh2)==ch["sh"]: return j_
                                    return None
                                sp,sq_=slot(Ap_,pp),slot(Qp,qq)
                                rr="".join(sorted(related(Ap_,Qp)))
                                lab=lambda j_: None if j_ is None else f"T{j_//2+1}{'+-'[j_%2]}"
                                def rvec(X,Y):
                                    dc=gs(Y["cen2"],X["cen2"])
                                    for jj,(v,a,_) in enumerate(vecs(X["P"])):
                                        for e_ in (1,-1):
                                            if dc==gk(2*e_,v): return f"{'+' if e_>0 else '-'}v{jj}"
                                            v0=gm(I,v)
                                            if dc==gk(2*e_,v0): return f"{'+' if e_>0 else '-'}iv{jj}"
                                    return "?"
                                st[f"local {rr} pattern: P slot {lab(sp)} Q slot {lab(sq_)}; parents {rvec(Ap_,Qp)}; children {rvec(pp,qq)}; child circle = which quad of parent {[q for q in tiles[Ap_['P']].quad[1:4]].index(pp['P']) if pp['P'] in tiles[Ap_['P']].quad[1:4] else 'x'}"]+=1
                                if rr=="R":
                                    Cp=Ap_["P"]; qs=list(tiles[Cp].quad[1:4]); jq=qs.index(pp["P"]) if pp["P"] in qs else None
                                    dc=gs(Qp["cen2"],Ap_["cen2"]); hit=None
                                    for kk,(v,a,_) in enumerate(vecs(Cp)):
                                        for e_ in (1,-1):
                                            v0=gm(I,v); a0=(a[1],-a[0])
                                            if dc==gk(2*e_,v0): hit=(kk,e_,v0,a0)
                                    kk,e_,v0,a0=hit
                                    Aj=Amat(pp["P"])
                                    tpar=gk(e_,v0); apar=(e_*a0[0],e_*a0[1])
                                    D1=gs(apar,Av(Aj,tpar))
                                    tch=(Fr(qq["cen2"][0]-pp["cen2"][0],2),Fr(qq["cen2"][1]-pp["cen2"][1],2))
                                    ach=gs(qq["slope"],pp["slope"])
                                    doff=gs(tch,tpar); dsl=gs(ach,apar)
                                    D2=gs(dsl,Av(Aj,doff))
                                    # express doff in C' vectors
                                    cand={}
                                    for k2,(v,a,_) in enumerate(vecs(Cp)):
                                        for nm,vv in ((f"v{k2}0",v),(f"v0{k2}",gm(I,v))):
                                            for e2 in (1,-1): cand[(f"{'+' if e2>0 else '-'}{nm}")]=gk(e2,vv)
                                    nmo=[n for n,vv in cand.items() if vv==doff]
                                    V3=[v for (v,a,_) in vecs(Cp)]
                                    def coords(z):
                                        a1,b1=V3[0]; a2,b2=V3[1]; det=a1*b2-a2*b1
                                        return (Fr(z[0]*b2-z[1]*a2,det), Fr(a1*z[1]-b1*z[0],det))
                                    # child step in C_j's lattice
                                    Vj=[v for (v,a,_) in vecs(pp["P"])]
                                    mj=[f"{'+' if e3>0 else '-'}v{m}" for m,vv in enumerate(Vj) for e3 in (1,-1) if gk(e3,vv)==tch]
                                    sgnP=[sg for ch,sg in kids(Ap_) if ch is pp]
                                    vj=V3[jq]; n2=vj[0]**2+vj[1]**2; ivj=gm(I,vj)
                                    al=Fr(doff[0]*vj[0]+doff[1]*vj[1],n2); be=Fr(doff[0]*ivj[0]+doff[1]*ivj[1],n2)
                                    vk=V3[kk]; n2k=vk[0]**2+vk[1]**2; ivk=gm(I,vk)
                                    alk=Fr(doff[0]*vk[0]+doff[1]*vk[1],n2k); bek=Fr(doff[0]*ivk[0]+doff[1]*ivk[1],n2k)
                                    st[f"R-step doff = a v_j0 + b v_0j (C'): (a,b)=({al},{be}); in (v_k0,v_0k): ({alk},{bek}); e*slotsign {e_ * (1 if sgnP==['+'] else -1)}"]+=1
                                    st[f"R-step detail: j={jq} k={kk} e={e_} slotsign(P)={sgnP} | doff in (v0,v1) of C': {coords(doff)} | tpar coords {coords(tpar)} | child step {mj}"]+=1
                                    st[f"R-step: k==j {kk==jq}; D1=a_par-A_Cj t_par zero {D1==(0,0)}; D2 zero {D2==(0,0)}; D1+D2 zero {gs(D1,gk(-1,D2))==(0,0) or (D1[0]+D2[0]==0 and D1[1]+D2[1]==0)}; doff = {nmo[:2] if nmo else 'not a +-v_k0/v_0k of parent'}"]+=1
                                st[f"local {rr}: same parent circle {Ap_['P']==Qp['P']}; same child slot {sp==sq_ and sp is not None}; child offset = parent offset {dch==dpar}"]+=1
                            st[f"{kind_x} lowest related ancestors: up {best[1]} on P side, up {best[2]} on Q side, rel {best[3]}"]+=1
                    st[f"{kind_x}: witness (P, Q) relation: {'L (one Lemma 0 step)' if ('L' in r or 'L1' in r) else 'same extension, not L-adjacent'}; circle c = {'unit' if p['P'][0] == 1 else 'c > 1'}"] += 1
    out = [f"jc_check.py: K = {K}, generic circles"]
    for k_, v in sorted(st.items(), key=str): out.append(f"  {k_}: {v}")
    for k_, v in Counter(f[0] for f in fails).items(): out.append(f"  FAIL {k_}: {v}")
    shown = set()
    for f in fails:
        if f[0] not in shown: shown.add(f[0]); out.append(f"    first: {f}")
    out.append("RESULT: " + ("PASS" if not fails else "FAIL"))
    print("\n".join(out))
    if "--log" in sys.argv: open(os.path.join(HERE, f"jc_t7all_{K}.log"), "w").write("\n".join(out) + "\n")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), 1))
