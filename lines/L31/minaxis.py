"""L31: the least-axis-column rule among top_step.py survivors, scored over the table.
Motivation (axisfill.py, W = 1000): the wrong survivors there complete to genuine supersolutions lying above v_inf, so
v_inf's axis column is pointwise <= theirs. If every survivor completes to a supersolution and the truth survives, the
truth is the pointwise-least axis column. Rule: build each survivor's axis column from L16's pattern (n_j = 2 on rows
1..b except n_yd = 1, n_j = 1 on b+1..c' except n_pd = 0, v(xc, c') = 1), keep the pointwise-least one if it exists.
No completion is checked here: the score measures how often the rule picks the truth anyway.
usage: python3 lines/L31/minaxis.py   (both Y0 modes: extracted centre cell, and the blind Y0-Y1 chain)"""
import json, gzip, os, sys
from collections import Counter
here=os.path.dirname(os.path.abspath(__file__)); sys.argv=[sys.argv[0]]
src=open(os.path.join(here,'top_step.py')).read().split("args=[a for")[0]
T=lambda n:n*(n+1)//2
F=[d for d in (json.loads(l) for l in gzip.open(os.path.join(here,'data','feats.jsonl.gz'),'rt')) if d['W']<=int(os.environ.get('L31_WMAX','99999'))]  # L31_WMAX=1479 restricts to the earlier table
def column(W,b,yd,cp):
    xc=W//2+1; R=xc*(W+1-xc)-(T(b)-yd); pd=T(cp+1)-R
    col=[0]*(cp+2); col[cp]=1
    for j in range(cp,0,-1):
        n=(2 if j<=b else 1)-(1 if j==yd and yd>0 else 0)-(1 if j==pd and pd>0 else 0)
        col[j-1]=2*col[j]-col[j+1]+n
    return col, col[0]==xc*(W+1-xc)
for CHAIN in (False,True):
    SUMID=True; g={'SUMID':SUMID,'CHAIN':CHAIN}; exec(src,g)
    C=Counter(); ex=[]
    for d in F:
        s=g['run'](d)
        if not s: continue
        W=d['W']; C['n']+=1
        true=[x for x in s if x[0]==d['b'] and x[1]==d['yd']]
        cols={x:column(W,*x) for x in s}
        ok=[x for x in s if cols[x][1]]           # pattern reproduces g(xc) at row 0
        C['all survivors consistent at row 0']+= len(ok)==len(s)
        def le(p,q):
            P,Q=cols[p][0],cols[q][0]; m=max(len(P),len(Q)); P=P+[0]*(m-len(P)); Q=Q+[0]*(m-len(Q))
            return all(a<=b for a,b in zip(P,Q))
        mins=[x for x in ok if all(le(x,y) for y in ok)]
        C['true survives']+=bool(true)
        if true: C['true is pointwise <= every other survivor']+= all(le(true[0],y) for y in ok)
        C['pointwise min exists']+=bool(mins)
        pick=set(x[2] for x in mins)
        hit= pick=={d['c']}
        C['c unique & correct (least-column rule)']+=hit
        C['c unique & correct (no rule)']+= set(x[2] for x in s)=={d['c']}
        if not hit and true and len(ex)<6: ex.append((W,d['c'],d['b'],d['yd'],s))
    print('Y0 from', 'Y0-Y1 chain (blind)' if CHAIN else 'extraction', dict(C))
    for e in ex: print('   miss: W',e[0],'true (c,b,yd)',e[1:4],'survivors',e[4])
