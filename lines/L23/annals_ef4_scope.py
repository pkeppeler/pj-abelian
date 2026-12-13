"""L23 M58: SCOPE record for (EF-4) (REPORT 11.21). A copy of annals_ef4.py (M54) WITHOUT the restriction to Ford/Diamond
centre quadruples: same-sign Ford splits at faces of G(q) with a GENERIC centre Q, and whether the M54 partner identity
(partner = the owner of s_i' or that owner's Def. 9.3 subtile) holds there. Expected and recorded: it does NOT always
hold; generic-centre faces are not terminal states of (P) traces (L21 JC 2.27/2.37: terminal = Ford/Diamond Q), so
(EF-4) does not claim them. RESULT reports the counts; exit 0.

Original M54 docstring follows.


For every generic circle q (both orientations, one unit parent allowed) and every face of G(q) whose centre
quadruple Q is Ford or Diamond: let U be the two-square member at x = rho(F). If U is a Ford tile whose two squares at
x lie in two different Def. 9.3 subtiles S_1, S_2 of the SAME sign (a same-sign Ford split), then for each i, with
s_i' the outside square at x edge-adjacent to s_i, e_i = s_i' - s_i and r_i the side of S_i, the tile S_i + r_i e_i
(the partner) equals either the member owning s_i' itself or that member's Def. 9.3 subtile owning s_i'.
(L21 JC 2.27's (EF-4) restricted to the tile part; slopes not checked here.) This is stronger than (EF-4): it is
checked at every same-sign Ford split face, not only at terminal states of (P) traces.
Usage: python3 annals_ef4.py K"""
import sys
K=int(sys.argv[1]); sys.argv=['x','--unit']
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
def ford(C): return C in quads and any(p[0]==0 for p in quads[C].P)
st2=Counter()
def subsq(n,T,META):
    C,P,t=META[n]
    out=[]
    if C[0]==1 or not getattr(P,"subs",None): return [((C,(0,0)), T[n])]
    for u in P.subs:
        if u["deg"]: continue
        out.append(((u["C"],u["lab"]), {(a+u["t"][0]+t[0],b+u["t"][1]+t[1]) for (a,b) in u["P"].sq}))
    return out
for q in quads.values():
    if not (S.generic(q) or S.mirror(q)): continue
    T,META=S.config(q,quads)
    def piece(n): C,P,t=META[n]; return (C,(P.D[0]+2*t[0],P.D[1]+2*t[1]))
    for face,src in S.faces(q):
        common=set.intersection(*[verts_of(T[n]) for n in src]); (x,)=tuple(common)
        kind,ix,D0,s_=S.instance([piece(n) for n in src],quads); Q=quads[D0]
        isF=any(p[0]==0 for p in Q.P); isD=(not isF) and sum(1 for p in Q.P if p[0]==1)>=2
        cls="Ford Q" if isF else ("Diamond Q" if isD else "GENERIC Q")
        sqs=[(x[0],x[1]),(x[0]-1,x[1]),(x[0]-1,x[1]-1),(x[0],x[1]-1)]
        two=[n for n in src if sum(s in T[n] for s in sqs)==2][0]
        if not ford(META[two][0]): continue
        kids=[(lab,Sset) for lab,Sset in subsq(two,T,META) if any(s in Sset for s in sqs)]
        s_two=[s for s in sqs if s in T[two]]
        own={s:[lab for lab,Sset in kids if s in Sset] for s in s_two}
        if len({tuple(v) for v in own.values()})<2: continue
        if len({l[1][1] for v in own.values() for l in v})!=1: continue   # same-sign split only
        ok=[]
        for s in s_two:
            lab,Sset=[(l,Ss) for l,Ss in kids if s in Ss][0]
            # outside square edge-adjacent to s at x
            sp=[s2 for s2 in sqs if s2 not in T[two] and abs(s2[0]-s[0])+abs(s2[1]-s[1])==1]
            if len(sp)!=1: ok.append("no unique s'"); continue
            sp=sp[0]; e=(sp[0]-s[0],sp[1]-s[1]); r=int(round(len(Sset)**0.5))
            target={(a+r*e[0],b+r*e[1]) for (a,b) in Sset}
            owner=[n for n in src if sp in T[n]][0]
            sub=[Ss for l,Ss in subsq(owner,T,META) if sp in Ss]
            ok.append("partner = canonical subtile of the owner" if target in sub else ("owner itself = partner" if T[owner]==target else "NOT"))
        st2[(cls, kind, tuple(sorted(ok)))]+=1
for k,v in sorted(st2.items(),key=str): print(v,k)
badT=sum(v for k,v in st2.items() if k[0]!="GENERIC Q" and ("NOT" in str(k) or "no unique" in str(k)))
badG=sum(v for k,v in st2.items() if k[0]=="GENERIC Q" and ("NOT" in str(k) or "no unique" in str(k)))
totG=sum(v for k,v in st2.items() if k[0]=="GENERIC Q")
print("# terminal (Ford/Diamond Q) faces with a failing partner: %d (must be 0)" % badT)
print("# generic-Q faces with a same-sign Ford split: %d, of which the partner identity fails at %d (recorded negative)" % (totG, badG))
print("# RESULT", "PASS (scope record)" if badT==0 else "FAIL"); sys.exit(1 if badT else 0)
