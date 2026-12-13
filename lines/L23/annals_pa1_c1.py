"""L23 M24: (PA_1) "interior string tiles are proper ancestors" for c_i = 1: every interior tile of the C_i boundary string of T0
is a unit piece of the circle C_i in the full decomposition hierarchy of T0. Compared for G1 (diagonal 1+i), G1' (1-i), per
circle. Expected: (1,1) needs 1+i, (1,1+2i) needs 1-i (= unit_diag, L27). Usage: python3 annals_pa1_c1.py K"""
import sys
from collections import Counter
import annals_odo as AO, annals_s81_c1 as S1
from annals_odo import ga, gs, gi, gk
K=int(sys.argv[1]); quads=AO.enumerate_quads(K); units={}
def get(C):
    if C[0]==0: return None
    if C[0]==1:
        if C not in units: units[C]=AO.unit_quad(C)
        return units[C]
    return quads[C]
for q in sorted(quads.values(), key=lambda q:q.C[0]): AO.build(q,get,Counter())
def unit_pieces(q, t=(0,0), acc=None):
    """all unit pieces (circle, square) in the full decomposition hierarchy of q's tile, translated by t"""
    if acc is None: acc=set()
    for u in q.subs:
        if u["deg"]: continue
        tt=ga(t,u["t"])
        if u["C"][0]==1:
            (sq,)=tuple(u["P"].sq); acc.add((u["C"], (sq[0]+tt[0], sq[1]+tt[1])))
        else: unit_pieces(u["P"], tt, acc)
    return acc
st=Counter(); ex={}
for q in quads.values():
    v21,v32,v13=q.v; vs,_=AO.vi0(q); off={0:v32,1:v13,2:v21}
    up=None
    for i,P in enumerate(q.P):
        if P[0]!=1: continue
        if up is None: up=unit_pieces(q)
        vi0=vs[i]
        sq_at=lambda D2:((D2[0]-1)//2,(D2[1]-1)//2)
        Rm=sq_at(ga(q.D,gs(vi0,gi(vi0)))); Rp=sq_at(ga(q.D,ga(vi0,gi(vi0))))
        zi=P[1][1]//2
        for name,diag in (("G1(1+i)",(1,1)),("G1'(1-i)",(1,-1))):
            NB=S1.N4+[diag,(-diag[0],-diag[1])]
            R=S1.strings(Rm,Rp,NB)
            if len(R)!=1: st[(P,name,"string not unique/exists")]+=1; continue
            inner=R[0][1:-1]
            ok=all((P,s) in up for s in inner)
            st[(P,name,"PA_1 ok" if ok else "PA_1 FAILS")]+=1
            if not ok: ex.setdefault((P,name),(q.C,[s for s in inner if (P,s) not in up][:3]))
for k in sorted(st,key=str): print(k,st[k])
for k,v in ex.items(): print("e.g.",k,v)
