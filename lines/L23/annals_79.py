r"""L23 M35: Claim 7.9 ordering repair (R14, referee_16 main finding), the finite inputs.

REPORT 11.12 reduces Claim 7.9 to the induction hypothesis plus
  (R)  some square of T~1^+ = T1^+ \ Q4^- and some square of T~1^- = T1^- \ S4^+ share an edge e with an endpoint on
       dQ4^-,
and (R) follows from either touching triple (Q2^+, S3^-, S4^+) or (Q3^+, S2^-, S4^+): the pairwise path Qa n Sb ends
at the triple point, which lies on dQ4^- (S4^+ = Q4^-).
Checks [cert]: (TRI) both triples are touching triples (no common square, pairwise >= 2 common vertices, exactly one
common vertex); (R) directly. Every circle with c4 > 0 in both orientations (mirror via annals_succ.mren), with at most
one unit parent.
(SYM) [proved, exact, POLY degree 1 in v21, v32]: for each genealogy among C2, C3, C4 (child = larger curvature;
three cases per orientation = Annals' six tangency orders), with reverse vectors from Lemma 5.1(c)
v(child, parent) = i v(parent, child) and the known v(C2,C4) = v21 + i v32, v(C4,C3) = v13 - i v32 (inverse step,
VAL), v(C3,C2) = v32, both triples are EXACT T5 instances (up to the rotation i^s, T2) for the quadruple whose child
is the youngest of C2, C3, C4: C4 if c4 > c2, c3; else the younger of C2, C3. Ties (c3 = c4 = 1, Diamond Q1) use
only the centre's relations and are covered. (An earlier M35 run negated the reverse vectors instead of applying
5.1(c); its "mixed flips" were that artefact.)
M42 (referee_17 FIXes): SYM imposes the T5 ROTATION pair of the centre quadruple (successor rule l.847; see sym()); the
data loop counts the (R) centre quadruples that are Ford/Diamond, i.e. that use the sec. 4 base directly.
Usage: python3 annals_79.py K"""
import sys
K = int(sys.argv[1]); sys.argv = sys.argv[:1] + ['--unit']
import annals_succ as S, annals_odo as AO
from annals_odo import verts_of
from collections import Counter

import itertools
import annals_96sym as S96, annals_76sym as P2

def sym():
    pc = P2.pc; I = S96.I; H = S96.HALF
    sc = S96.vscale
    def sub(a, b): return S96.vadd(a, S96.vneg(b))
    def rot(s_, x):
        for _ in range(s_): x = sc(I, x)
        return x
    V = S96.v
    known = {(2, 4): S96.vadd(V[(2, 1)], sc(I, V[(3, 2)])), (4, 3): S96.vadd(V[(1, 3)], sc(S96.gq(0, -1), V[(3, 2)])), (3, 2): V[(3, 2)]}
    cases = {"A c4>c2>c3": {(4, 2), (4, 3), (2, 3)}, "A c2>c4>c3": {(2, 4), (4, 3), (2, 3)}, "A c2>c3>c4": {(2, 4), (3, 4), (2, 3)},
             "M c4>c3>c2": {(4, 2), (4, 3), (3, 2)}, "M c3>c4>c2": {(3, 4), (4, 2), (3, 2)}, "M c3>c2>c4": {(3, 4), (2, 4), (3, 2)}}
    # M42 (R16 FIX 4): T5 (l.1475) is stated for (i, j, k) a ROTATION of the centre quadruple's clockwise parent order.
    # The centre Y is the youngest of C2, C3, C4 (child = larger curvature, l.840). By the successor rule (l.847) Y's
    # parent order is Q1's (C4, C2, C3) with Y's third parent X in Y's slot, so the rotation pair (i, j) is:
    #   Y = C4: (C2, C3);   Y = C2: (C3, C4);   Y = C3: (C4, C2).   Only that ordered pair is accepted.
    ROTPAIR = {"A c4>c2>c3": (4, (2, 3)), "A c2>c4>c3": (2, (3, 4)), "A c2>c3>c4": (2, (3, 4)),
               "M c4>c3>c2": (4, (2, 3)), "M c3>c4>c2": (3, (4, 2)), "M c3>c2>c4": (3, (4, 2))}
    ok = True
    for name, cp in cases.items():
        centre, rpair = ROTPAIR[name]
        v = {}
        for (a, b), w in known.items():
            v[(a, b)] = w
            v[(b, a)] = sc(S96.gq(0, -1), w) if (a, b) in cp else sc(I, w)
        for t in (("Q2+", "S3-", "S4+"), ("Q3+", "S2-", "S4+")):
            hit = None
            for (X, Y, Z) in itertools.permutations(t):
                (cX, oX), (cY, oY), (cZ, oZ) = pc[X], pc[Y], pc[Z]; dY, dZ = sub(oY, oX), sub(oZ, oX); D0 = cX
                pars = [P for P in (2, 3, 4) if (D0, P) in cp] if D0 == centre else []
                for s_ in range(4):
                    for Di in pars:
                        for Dj in pars:
                            if (Di, Dj) != rpair or cY != Di or cZ != Dj: continue
                            if dY == rot(s_, sc(H, S96.vadd(v[(Di, D0)], v[(D0, Di)]))) and dZ == rot(s_, sc(H, sub(v[(Dj, D0)], v[(D0, Dj)]))):
                                hit = hit or ("T5 centre C%d, parents C%d, C%d, s=%d" % (D0, Di, Dj, s_))
            print("SYM %-12s %s -> %s" % (name, t, hit or "NO INSTANCE"))
            ok &= hit is not None
    return ok

symok = sym()
quads=AO.enumerate_quads(K); units={}
def get(C):
    if C[0]==0: return None
    if C[0]==1:
        if C not in units: units[C]=AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q:q.C[0]): AO.build(q,get,Counter())
st=Counter()
for q in quads.values():
    if not (S.generic(q) or S.mirror(q)): continue
    T,_=S.config(q,quads); m=S.mren if S.mirror(q) else (lambda n:n)
    if "Q4-" not in T: st["no Q4 (c4 = 0 or degenerate)"]+=1; continue
    Q4=T["Q4-"]; V4=verts_of(Q4)
    # FIX 5: is the (R) centre quadruple (youngest Y of C2, C3, C4; child = larger curvature, l.840) Ford/Diamond?
    QA=quads[q.P[0]]; C4=[P for P in QA.P if P not in q.P][0]
    Y=max((q.P[1], q.P[2], C4), key=lambda P: P[0])
    QY=quads[Y]; fd=any(p[0]==0 for p in QY.P) or sum(1 for p in QY.P if p[0]==1)>=2
    st[("(R) centre quadruple", "orient M" if S.mirror(q) else "orient A", "Ford/Diamond (sec. 4 base)" if fd else "generic (IH)")]+=1
    for tri in (("Q2+","S3-","S4+"),("Q3+","S2-","S4+")):
        A,B,C=(T[m(n)] if n[1]!="4" else T[n] for n in tri)
        disj = not (A&B or A&C or B&C)
        pv=[len(verts_of(X)&verts_of(Y)) for X,Y in ((A,B),(A,C),(B,C))]
        com=verts_of(A)&verts_of(B)&verts_of(C)
        st[(tri,"orient M" if S.mirror(q) else "orient A","touching" if disj and min(pv)>=2 and len(com)==1 else "NOT touching %s %s %d"%(disj,pv,len(com)))]+=1
    # (R) directly: edge between T1+\Q4- square and T1-\S4+ square incident to dQ4-
    Tp=T["T1+"]-Q4; Tm=T["T1-"]-Q4
    ok=False
    for (x,y) in Tp:
        for d in ((1,0),(-1,0),(0,1),(0,-1)):
            if (x+d[0],y+d[1]) in Tm:
                # shared edge endpoints
                if d==(1,0): e={(x+1,y),(x+1,y+1)}
                elif d==(-1,0): e={(x,y),(x,y+1)}
                elif d==(0,1): e={(x,y+1),(x+1,y+1)}
                else: e={(x,y),(x+1,y)}
                if e&V4: ok=True
    st[("(R) holds", ok)]+=1
for k,v in sorted(st.items(),key=str): print(v,k)
bad = sum(v for k, v in st.items() if ("NOT" in str(k)) or k == ("(R) holds", False)) + (0 if symok else 1)
print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
