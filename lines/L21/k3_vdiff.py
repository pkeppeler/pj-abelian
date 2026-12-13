# L21 K3 sec. 8: values of g - G_S on the footprint of the virtual neighbour V = S + v at each k = 3 point (scratch-level
# exploration script; reads transport.py from the scratchpad in its original form, so it is kept for the record only).
# Usage (original): python3 vdiff.py K
import sys
exec(open('transport.py').read().split("st=Counter(); ex={}")[0].replace("K=int(sys.argv[1])","K=int(sys.argv[1])"))
from collections import Counter
def ext(g,P,sh):
    S=R8.shift(get(P).S,sh); V=R8.foot(S); gp=D.unit_odo(P) if P[0]==1 else G[P]
    d={y:g(y)-gp(D.gs(y,sh)) for y in V}; y0=min(V); exx=eyy=None
    for y in V:
        if exx is None and D.ga(y,(1,0)) in d: exx=d[D.ga(y,(1,0))]-d[y]
        if eyy is None and D.ga(y,(0,1)) in d: eyy=d[D.ga(y,(0,1))]-d[y]
    return (lambda y: gp(D.gs(y,sh))+d[y0]+exx*(y[0]-y0[0])+eyy*(y[1]-y0[1]))
st=Counter(); shown=0
for C in order:
    T=tiles[C]; g=G[C]; cs=sorted(p[0] for p in T.quad[1:4])
    if cs[0]==0 or cs[1]==1: continue
    subs=[]
    for i,(P,sh,pt) in enumerate(T.subs):
        if sh is None: continue
        S=set(R8.shift(get(P).S,sh)); subs.append(((i//2+1,'+-'[i%2]),P,sh,S,set(R8.foot(S)),R8.inner(S)))
    fI=R8.inner(T.S); fT=R8.foot(T.S)
    W=[x for x in fI if not any(x in s[5] for s in subs)]
    kk={x:sum(1 for s in subs if x in s[4]) for x in W}
    for x in W:
        if kk[x]!=3: continue
        sq=at(x)
        s=[s for s in subs if sum(q in s[3] for q in sq)==2][0]
        P=s[1]
        if P[0]==1: continue
        e=ext(g,P,s[2])
        vs=R8.lattice_of(tiles[P])
        for v in list(vs)+[D.gs((0,0),u) for u in vs]:
            Vsq=set(R8.shift(get(P).S,D.ga(s[2],v)))
            if not any(q in Vsq for q in sq): continue
            Vf=R8.foot(Vsq)
            inT=[z for z in Vf if z in fT]
            vals=Counter(g(z)-e(z) for z in inT)
            frac=len(inT)/len(Vf)
            st[('values of g - G_S on foot(V) cap foot(T0)',tuple(sorted(vals)))]+=1
            st[('foot(V) inside foot(T0)?', len(inT)==len(Vf))]+=1
            if shown<1 and C[0]>=40:
                shown+=1
                print(C,x,s[0],'P',P,'v',v)
                xs=[z[0] for z in Vf]; ys=[z[1] for z in Vf]
                for yy in range(max(ys),min(ys)-1,-1):
                    print(''.join(('%3d'%(g((xx,yy))-e((xx,yy))) if (xx,yy) in fT else '  .') if (xx,yy) in Vf else '   ' for xx in range(min(xs),max(xs)+1)))
for k,v in sorted(st.items(),key=str): print(v,k)
