import sys
from collections import Counter
from fractions import Fraction as Fr
from l25common import *
import l25common as LC
mi=lambda z:(z[1],-z[0])
def splace(W,q,i,s):
    vs,as_=AO.vi0(q); Ci=q.P[i]; Pi=W.get(Ci)
    sv=ga(vs[i],gi(vs[i])); sa=ga(as_[i],mi(as_[i])); dv,da=sv,sa
    for _ in range(s): dv=gi(dv); da=mi(da)
    tt=gs(ga(q.D,dv),Pi.D); t=(tt[0]//2,tt[1]//2)
    Sh=(q.S[0]+Fr(da[0],2),q.S[1]+Fr(da[1],2)); al=(Sh[0]-Pi.S[0],Sh[1]-Pi.S[1])
    return place(Pi,t,(int(al[0]),int(al[1])))
def is_(W,F,P):
    """(i,s) with P = S-placement (i,s) relative to F (translate F to canonical)"""
    q=W.quads[F[0]]; t=F[5]; al=F[6]
    for i in range(3):
        if q.P[i]!=P[0]: continue
        for s in range(4):
            h=splace(W,q,i,s)
            if ga(h[5],t)==P[5] and (h[6][0]+al[0],h[6][1]+al[1])==P[6]: return (i,s)
    return None
K=int(sys.argv[1])
W=World(K)
# per-circle failing (i,s) for Ford
fail=set()
for q in W.quads.values():
    if kind_of(W,q.C)!="ford": continue
    h0=place(q,(0,0),(0,0))
    for i in range(3):
        if q.P[i][0]==0: continue
        for s in range(4):
            h=splace(W,q,i,s); bad=False
            for x in h[4]&h0[4]:
                sq=sqs_at(x)
                for (a,b) in DIAGS:
                    if sq[a] in h0[3] and sq[b] in h[3]:
                        ks=[k for (k,lab) in subs_of(h0) if sq[a] in k[3]]
                        if not any(W.rel(k,h)&{"L*","R","S"} for k in ks): bad=True
            if bad: fail.add((q.C,i,s))
print("failing Ford (circle,i,s):",len(fail))
# hook diag to record Ford S-steps
seen=Counter()
orig=LC.diag
def hooked(W_,pA,pB,sA,sB,trace=None,depth=0):
    r=W_.rel(pA,pB)
    if "S" in r and "L*" not in r and "R" not in r:
        dec,oth=(pA,pB) if pA[0][0]>pB[0][0] else (pB,pA)
        if kind_of(W_,dec[0])=="ford":
            key=is_(W_,dec,oth)
            seen["met"]+=1
            if key and (dec[0],)+key in fail: seen["met a per-circle FAILING placement"]+=1
    return orig(W_,pA,pB,sA,sB,trace,depth)
LC.diag=hooked
import k2proof, mproof
k2proof.diag=hooked; mproof.diag=hooked
sys.argv=["x",str(K)]
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): k2proof.main(); mproof.main()
print(seen)
