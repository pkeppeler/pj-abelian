"""L23 M52: agreement of L27 dgg_chain.py's overlap-adjacent flag with annals_r2's (corrected, M51) flag, on all faces with
generic Q at c <= 600 (both orientations, one unit parent allowed). L27's test = a non-centre member equal to T1+
shifted by SOME offset, with x on the shifted Q4^-; the corrected test also requires the offset to lie in L_Q.
Usage: python3 annals_r2_l27agree.py"""
import sys
sys.argv=['x','--unit']
import annals_succ as S, annals_odo as AO
from annals_odo import verts_of
from collections import Counter
K=600; quads=AO.enumerate_quads(K); units={}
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
    T,META=S.config(q,quads)
    def piece(n): C,P,t=META[n]; return (C,(P.D[0]+2*t[0],P.D[1]+2*t[1]))
    for face,src in S.faces(q):
        common=set.intersection(*[verts_of(T[n]) for n in src]); (x,)=tuple(common)
        kind,ix,D0,s_=S.instance([piece(n) for n in src],quads); Q=quads[D0]
        if any(p[0]==0 for p in Q.P) or sum(1 for p in Q.P if p[0]==1)>=2: continue
        TQ,_=S.config(Q,quads)
        if "Q4-" not in TQ: continue
        vq,_=AO.vi0(Q); L1,L2=AO.gi(vq[0]),AO.gi(vq[1]); det=L1[0]*L2[1]-L1[1]*L2[0]
        inL=lambda u:(u[0]*L2[1]-u[1]*L2[0])%det==0 and (L1[0]*u[1]-L1[1]*u[0])%det==0
        tX=META[src[ix]][2]; xq=(x[0]-tX[0],x[1]-tX[1])
        f27=fL23=False
        for n in src:
            if n==src[ix] or META[n][0]!=Q.P[0]: continue
            mS={(a-tX[0],b-tX[1]) for (a,b) in T[n]}; t1=TQ["T1+"]
            off=(min(a for a,b in mS)-min(a for a,b in t1), min(b for a,b in mS)-min(b for a,b in t1))
            if {(a+off[0],b+off[1]) for (a,b) in t1}==mS:
                q4={(a+off[0],b+off[1]) for (a,b) in TQ["Q4-"]}
                if xq in verts_of(q4):
                    f27=True
                    if inL(off): fL23=True
        st[("L27 flag",f27,"corrected annals_r2 flag",fL23)]+=1
for k,v in sorted(st.items(),key=str): print(v,k)
