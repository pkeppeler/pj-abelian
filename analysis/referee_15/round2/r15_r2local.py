"""L23 M46: (R2) successor existence, structure of the source triples in Q's world (REPORT 11.18).

For every generic circle q (both orientations, one unit parent allowed: --unit) and every face of G(q) whose centre
quadruple Q is generic, take the source triple (X, Y, Z) (a T4/T5 instance for Q; X = the centre, a translate of T_Q)
in Q's frame (translation by -t_X) and classify each member against Q's L-cell complex (the tilde tiling of Claim 7.7
at level Q; cells = tilde pieces of Q translated by L_Q):
  - a parent tile: is it EXACTLY an L-cell (a Q-piece translated by an L_Q vector)?
  - a same-circle copy Y = T_Q + w: is w in L_Q (then Y is a union of L-cells)? If not: is Y a union of L-cells, and
    which L-cell holds Y's squares at the triple point x, and is it inside Y / inside one of Y's own pieces?
The instance rotation s is recorded. Exit 1 if any parent tile is not an L-cell, or if the cell at x is ever not
inside Y.
Usage: python3 annals_r2.py K"""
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
st=Counter(); ST2=Counter()
for q in quads.values():
    if not (S.generic(q) or S.mirror(q)): continue
    T,META=S.config(q,quads)
    def piece(n): C,P,t=META[n]; return (C,(P.D[0]+2*t[0],P.D[1]+2*t[1]))
    for face,src in S.faces(q):
        common=set.intersection(*[AO.verts_of(T[n]) for n in src]); (x,)=tuple(common)
        ins=S.instance([piece(n) for n in src],quads)
        kind,ix,D0,s_=ins; Q=quads[D0]
        if any(p[0]==0 for p in Q.P) or sum(1 for p in Q.P if p[0]==1)>=2: continue
        vq,_=AO.vi0(Q); L1,L2=AO.gi(vq[0]),AO.gi(vq[1]); det=L1[0]*L2[1]-L1[1]*L2[0]
        def inL(u): return (u[0]*L2[1]-u[1]*L2[0])%det==0 and (L1[0]*u[1]-L1[1]*u[0])%det==0
        tX=META[src[ix]][2]
        TQ,MQ=S.config(Q,quads)
        cells={}   # Q's L-cells near: T pieces (and R) as square sets keyed by (name)
        res=[]
        for n in src:
            if n==src[ix]: res.append("X"); continue
            Sq={(a-tX[0],b-tX[1]) for (a,b) in T[n]}
            C_=META[n][0]
            if C_==D0:
                # same-circle member: a translate of T_Q; is the offset in L_Q?
                off=(min(Sq)[0]-min(Q.sq)[0], min(Sq)[1]-min(Q.sq)[1])
                if inL(off): res.append("D0copy offset in L"); continue
                # is Y a union of tilde L-cells? cells: tilde pieces of Q translated by L vectors
                til={}
                for m in ("T1+","T1-","T2+","T2-","T3+","T3-"):
                    U=set(TQ[m])
                    if m=="T1+" and "Q4-" in TQ: U-=set(TQ["Q4-"])
                    til[m]=U
                # lattice vectors near: combinations of L1,L2 with small coeffs
                own={}; ownname={}
                for a in range(-4,5):
                    for b in range(-4,5):
                        lam=(a*L1[0]+b*L2[0],a*L1[1]+b*L2[1])
                        for m,U in til.items():
                            cell=frozenset((x+lam[0],y+lam[1]) for (x,y) in U)
                            for sq_ in cell:
                                if sq_ in Sq:
                                    own.setdefault(sq_,cell); ownname.setdefault(sq_,(m,lam))
                covered=all(sq_ in own for sq_ in Sq)
                union=covered and all(own[sq_]<=Sq for sq_ in Sq)
                # the L-cell at x owning Y's squares there: is it one of Y's OWN Def. 7.1 pieces?
                xq=(x[0]-tX[0],x[1]-tX[1])
                atx=[(xq[0],xq[1]),(xq[0]-1,xq[1]),(xq[0]-1,xq[1]-1),(xq[0],xq[1]-1)]
                ysq=[sq_ for sq_ in atx if sq_ in Sq]
                cs={own.get(sq_) for sq_ in ysq}
                offY=off
                Ypieces=[frozenset((a+offY[0],b+offY[1]) for (a,b) in TQ[m]) for m in ("T1+","T1-","T2+","T2-","T3+","T3-")]
                tag=[]
                for c in cs:
                    if c is None: tag.append("no cell"); continue
                    nm=[ownname[sq_] for sq_ in ysq][0]
                    inside=[mm for mm,Pc in zip(("T1+","T1-","T2+","T2-","T3+","T3-"),Ypieces) if c<=Pc]
                    lamY=(nm[1][0]-offY[0],nm[1][1]-offY[1])
                    tag.append("cell %s%s, inside Y-piece %s; (mu - w) in L: %s"%(nm[0],"~" if nm[0]=="T1+" else "",inside,inL(lamY)))
                res.append("D0copy NOT in L: Y-squares at x in %d cell(s): %s"%(len(cs),sorted(set(tag))))
            else:
                # parent tile: does it equal an L-cell (a Q T-piece translated by an L vector)?
                hit=False
                for m,U in TQ.items():
                    if m[0]!="T" or MQ[m][0]!=C_: continue
                    off=(min(Sq)[0]-min(U)[0], min(Sq)[1]-min(U)[1])
                    if {(a+off[0],b+off[1]) for (a,b) in U}==Sq and inL(off): hit=True
                lab="parent tile = L-cell" if hit else "parent tile NOT an L-cell"
                # tilde subtlety: a T1+-placed C1 tile contains Q4^- + mu, which belongs to the T1^- + mu cell
                if hit and "Q4-" in TQ and C_==Q.P[0]:
                    for m,U in TQ.items():
                        if m!="T1+": continue
                        off=(min(Sq)[0]-min(U)[0], min(Sq)[1]-min(U)[1])
                        if {(a+off[0],b+off[1]) for (a,b) in U}==Sq:
                            q4={(a+off[0],b+off[1]) for (a,b) in TQ["Q4-"]}
                            xq=(x[0]-tX[0],x[1]-tX[1])
                            lab+=" [T1+-placed C1 tile; x on its Q4^- part: %s]"%(xq in AO.verts_of(q4))
                res.append(lab)
        st[(kind,"s=%d"%s_,tuple(sorted(res)))]+=1
        # R15: Proposition A's local hypothesis, checked directly for EVERY member (X, Y, Z): each member square at x
        # lies in a tilde L-cell (Q piece, T1+ minus Q4-, translated by L_Q) contained in the member.
        tilR={}
        for m in ("T1+","T1-","T2+","T2-","T3+","T3-"):
            U=set(TQ[m])
            if m=="T1+" and "Q4-" in TQ: U-=set(TQ["Q4-"])
            tilR[m]=U
        xq=(x[0]-tX[0],x[1]-tX[1]); atx=[(xq[0],xq[1]),(xq[0]-1,xq[1]),(xq[0]-1,xq[1]-1),(xq[0],xq[1]-1)]
        okA=True; cellsA=set()
        for n in src:
            Sq={(a-tX[0],b-tX[1]) for (a,b) in T[n]}
            for sq_ in atx:
                if sq_ not in Sq: continue
                found=None
                for a in range(-4,5):
                    for b in range(-4,5):
                        lam=(a*L1[0]+b*L2[0],a*L1[1]+b*L2[1])
                        for m,U in tilR.items():
                            if (sq_[0]-lam[0],sq_[1]-lam[1]) in U: found=frozenset((u+lam[0],v+lam[1]) for (u,v) in U)
                if found is None or not found<=Sq: okA=False
                if found is not None: cellsA.add(found)
        flag="overlap-flagged" if any("x on its Q4^- part: True" in r for r in res) else "unflagged"
        fam="T5" if kind=="T5" else ("T4 odd s" if s_%2 else "T4 even s")
        ST2[(fam,flag,"Prop A local hypothesis holds",okA,"cells at x",len(cellsA))]+=1
for k,v in sorted(st.items(),key=str): print(v,k)
for k,v in sorted(ST2.items(),key=str): print('R15',v,k)
bad=sum(v for k,v in st.items() if "NOT an L-cell" in str(k) or "NOT inside" in str(k) or "no cell" in str(k))
print("# RESULT","PASS" if not bad else "FAIL"); sys.exit(1 if bad else 0)
