r"""L23 M35: Claim 7.9 ordering repair (R14, referee_16 main finding), the finite inputs.

REPORT 11.12 reduces Claim 7.9 to the induction hypothesis plus
  (R)  some square of T~1^+ = T1^+ \ Q4^- and some square of T~1^- = T1^- \ S4^+ share an edge e with an endpoint on
       dQ4^-,
and (R) follows from either touching triple (Q2^+, S3^-, S4^+) or (Q3^+, S2^-, S4^+): the pairwise path Qa n Sb ends
at the triple point, which lies on dQ4^- (S4^+ = Q4^-).
Checks [cert]: (TRI) both triples are touching triples (no common square, pairwise >= 2 common vertices, exactly one
common vertex); (R) directly. Every circle with c4 > 0 in both orientations (mirror via annals_succ.mren), with at most
one unit parent.
(SYM) [proved, exact, POLY degree 1 in v21, v32]: both triples are T5 PATTERNS (offsets (1+i)/2 v and (1+i)/2 v') for
the vectors v(C2,C4), v(C4,C3), v(C3,C2), but only with MIXED child/parent flips. So they are not yet tied to a T5
statement of the induction hypothesis; that tie depends on the tangency order of C2, C3, C4 (Annals' Remark
r.topologyvscases). Open.
Usage: python3 annals_79.py K"""
import sys
K = int(sys.argv[1]); sys.argv = sys.argv[:1] + ['--unit']
import annals_succ as S, annals_odo as AO
from annals_odo import verts_of
from collections import Counter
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
bad = sum(v for k, v in st.items() if ("NOT" in str(k)) or k == ("(R) holds", False))
print("# RESULT", "PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
