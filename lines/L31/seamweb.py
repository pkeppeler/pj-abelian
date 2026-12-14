"""L31 route 2, step 1: check conjecture S-web (RECURSION.md 2.8b, stated at fadeea8 before this check).
For W in (606, 1000, 1500): segment v_inf exactly (axischeck.segment_full) on the corner block rows/cols 0..N+30,
N = min(xc-1, c); label every patch by its v-Hessian as Y-Ford / P-Ford / side-wall Farey p/q (or 'other'); along
(i, i) find the maximal off-pattern runs of Delta^2 (not of the form 1 - 2k) and test each against the claim.
usage: HTHIN_DIR=<dir with v<W>.bin> python3 lines/L31/seamweb.py"""
import os,sys,numpy as np
from fractions import Fraction as Fr
from math import gcd, isqrt
from collections import Counter
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here); os.chdir(here)
_src=open('axischeck.py').read(); _g={'__file__':os.path.abspath('axischeck.py')}; exec(_src[:_src.index('# 1. the W = 1036 cells')],_g)
segment_full=_g['segment_full']
HD=os.environ.get('HTHIN_DIR','')
def inv_sq(f):
    # f = 1/q^2 -> q, else None
    f=Fr(f)
    if f<=0 or f.numerator!=1: return None
    q=isqrt(f.denominator); return q if q*q==f.denominator else None
def label(A):
    xx,yy,xy=(Fr(str(t)) for t in A); pq=-xy
    for name,base,yyv in (('Y',-2,2),('P',-1,1)):
        if yy==yyv:
            q=inv_sq(xx-base)
            if q and pq.denominator in (1,q) and (pq*q).denominator==1: return (name,int(pq*q),q)
    if xx==0:
        q=inv_sq(yy)
        if q and (pq*q).denominator==1: return ('S',int(pq*q),q)
    return None
def nb(l1,l2):
    (n1,p1,q1),(n2,p2,q2)=l1,l2
    return abs(p1*q2-p2*q1)==1
tot=Counter()
for W in (606,1000,1500):
    v=np.fromfile(os.path.join(HD,f'v{W}.bin'),dtype=np.int32).reshape(-1,W).astype(np.int64); c=v.shape[0]
    xc=W//2+1; N=min(xc-1,c); M=N+31
    V=np.zeros((min(c+2,M+1),min(W+2,M+1)),np.int64); V[0,1:]=[x*(W+1-x) for x in range(1,V.shape[1])]
    V[1:V.shape[0],1:V.shape[1]]=v[:V.shape[0]-1,:V.shape[1]-1]
    ow,PAT=segment_full(V)
    L=[label(P[0]) for P in PAT]
    f=[int(V[i,i]) for i in range(N+1)]; d2={i:f[i-1]-2*f[i]+f[i+1] for i in range(1,N)}
    off=[i for i in range(1,N) if not (d2[i]<=1 and d2[i]%2==1)]
    runs=[]; 
    for i in off:
        if runs and runs[-1][-1]==i-1: runs[-1].append(i)
        else: runs.append([i])
    C=Counter(); ex=Counter()
    for r in runs:
        cells=range(r[0]-1,r[-1]+2); owners=[int(ow[i,i]) for i in cells]
        if any(o<0 for o in owners): C['fail: unsegmented cell']+=1; continue
        labs=[L[o] for o in owners]
        if any(l is None for l in labs):
            C['fail: patch of another form']+=1; ex[tuple(str(t) for t in PAT[next(o for o in owners if L[o] is None)][0])]+=1; continue
        ds=sorted(set(labs))
        if len(ds)==1: C['ok: one Ford/Farey piece']+=1
        elif len(ds)==2 and nb(*ds): C['ok: Farey-neighbour junction']+=1
        else: C[f'fail: {len(ds)} labels, not one neighbour pair']+=1
    ok=sum(v for k,v in C.items() if k.startswith('ok')); tot.update(C)
    unseg=sum(1 for i in range(1,N) if ow[i,i]<0)
    print(f'W={W}: N={N}; off-pattern positions {len(off)} in {len(runs)} runs; claim holds for {ok}/{len(runs)} = {ok/len(runs):.1%}; {dict(C)}')
    print(f'   diagonal cells unsegmented: {unseg}/{N-1}; labels met on the diagonal: {Counter(L[int(ow[i,i])] if ow[i,i]>=0 else "unseg" for i in range(1,N)).most_common(12)}')
    if ex: print(f'   other-form Hessians met (v_xx, v_yy, v_xy): {ex.most_common(8)}')
print('total:',dict(tot))
