"""L23 M49: (R2) for the even-s T4 family via the ROTATED cell complex K' (REPORT 11.18).

K' = Q's L-cell complex (tilde tiling of Claim 7.7 at level Q) rotated by +90 degrees about cent(T_Q). (M55: an
earlier remark that -90 gives the same complex was false at Q4^-, since sigma swaps which of T1+- is trimmed; it was
unused and is removed. This script uses +90 only.) Facts used (proved): X = T_Q is
90-degree symmetric (T2), so it is a union of K'-cells; for even s, Y = T_Q + i^s v_i0 with i^s v_i0 in Lambda = i L,
so Y is a union of K'-cells; Z: the placement at s rotated back is the placement at s-1, an L-cell by
annals_r2_sym.py, so Z is a K'-cell; K' is a rotated copy of a dual cell complex, so (F2) holds in K'.
Proposition A in K' then gives x = rho'(f') for a face f' of the rotated figure, whose triple is a T4/T5 triple (by T2).
This script checks, on the data, that X, Y, Z are unions of K'-cells (tilde) and that exactly 3 K'-cells meet x, and
records the rows where the tilde (Q4^-) part breaks "union of cells" (the overlap-adjacent family).
Usage: python3 annals_r2_rot.py K"""
import sys
K=int(sys.argv[1]); sys.argv=['x','--unit']
import annals_succ as S, annals_odo as AO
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
    T,META=S.config(q,quads)
    def piece(n): C,P,t=META[n]; return (C,(P.D[0]+2*t[0],P.D[1]+2*t[1]))
    for face,src in S.faces(q):
        common=set.intersection(*[AO.verts_of(T[n]) for n in src]); (x,)=tuple(common)
        kind,ix,D0,s_=S.instance([piece(n) for n in src],quads)
        if kind!="T4" or s_%2: continue
        Q=quads[D0]
        if any(p[0]==0 for p in Q.P) or sum(1 for p in Q.P if p[0]==1)>=2: continue
        vq,_=AO.vi0(Q); L1,L2=AO.gi(vq[0]),AO.gi(vq[1])
        tX=META[src[ix]][2]; TQ,MQ=S.config(Q,quads)
        D=Q.D   # doubled centroid of T_Q in Q's frame
        # rotation by 90 deg about cent: square (a,b) -> centre (a+.5,b+.5); rotate: (cx - (y - cy), cy + (x - cx))
        def rotsq(s_):
            a,b=s_; X2,Y2=2*a+1-D[0],2*b+1-D[1]; X3,Y3=-Y2,X2; return ((X3+D[0]-1)//2,(Y3+D[1]-1)//2)
        til={m:set(TQ[m]) for m in ("T1+","T1-","T2+","T2-","T3+","T3-")}
        if "Q4-" in TQ: til["T1+"]-=set(TQ["Q4-"])
        own={}
        for a in range(-5,6):
            for b in range(-5,6):
                lam=(a*L1[0]+b*L2[0],a*L1[1]+b*L2[1])
                for m,U in til.items():
                    cell=frozenset(rotsq((x_+lam[0],y_+lam[1])) for (x_,y_) in U)
                    for s__ in cell: own.setdefault(s__,cell)
        res=[]
        for n in src:
            Sq={(a-tX[0],b-tX[1]) for (a,b) in T[n]}
            cov=all(s__ in own for s__ in Sq)
            union=cov and all(own[s__]<=Sq for s__ in Sq)
            res.append((n==src[ix], "union of K'-cells" if union else ("NOT a union" if cov else "lookup incomplete")))
        xq=(x[0]-tX[0],x[1]-tX[1]); atx=[(xq[0],xq[1]),(xq[0]-1,xq[1]),(xq[0]-1,xq[1]-1),(xq[0],xq[1]-1)]
        cells={own.get(s__) for s__ in atx}
        st[("s=%d"%s_, tuple(sorted(r[1] for r in res)), "K'-cells at x: %d"%len(cells))]+=1
for k,v in sorted(st.items(),key=str): print(v,k)
bad=sum(v for k,v in st.items() if "lookup incomplete" in str(k) or "at x: 3" not in str(k))
print("# RESULT","PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
