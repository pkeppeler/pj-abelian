"""L31: exact top-step selection by completion, scored on even widths with several top_step.py survivors.
Rule [proved]: complete each survivor (b, yd, c') by its axis column and the least fill of the half strip
(axisfill.py). A completion passes iff Lap <= 1 on the axis and the mirror identity holds (the fill is least, so the
open half already satisfies Lap <= 1). A passing completion is a supersolution, hence >= v_inf pointwise; the true
survivor's completion is v_inf. So if the truth survives, it is the survivor with the pointwise-least axis column among
those that pass. Cost Theta(W^2) per survivor: this is an exact check, not a polylog step.
usage: python3 lines/L31/selectfill.py [Wmax=400]   (Y0 from the extraction; about 10 min at the default)"""
import json, gzip, os, sys, subprocess, re
here=os.path.dirname(os.path.abspath(__file__)); Wmax=int(sys.argv[1]) if len(sys.argv)>1 else 400; sys.argv=[sys.argv[0]]
g={'SUMID':True,'CHAIN':False}; exec(open(os.path.join(here,'top_step.py')).read().split("args=[a for")[0],g)
T=lambda n:n*(n+1)//2
def column(W,b,yd,cp):
    xc=W//2+1; R=xc*(W+1-xc)-(T(b)-yd); pd=T(cp+1)-R
    col=[0]*(cp+2); col[cp]=1
    for j in range(cp,0,-1):
        n=(2 if j<=b else 1)-(1 if j==yd and yd>0 else 0)-(1 if j==pd and pd>0 else 0)
        col[j-1]=2*col[j]-col[j+1]+n
    return col
def le(P,Q):
    m=max(len(P),len(Q)); P=P+[0]*(m-len(P)); Q=Q+[0]*(m-len(Q)); return all(a<=b for a,b in zip(P,Q))
from collections import Counter
C=Counter(); bad=[]
for d in (json.loads(l) for l in gzip.open(os.path.join(here,'data','feats.jsonl.gz'),'rt')):
    W=d['W']
    if W%2 or W<60 or W>Wmax: continue
    s=g['run'](d)
    if not s or len(s)<2: continue
    args=[str(W)]+[str(t) for x in s for t in x]
    out=subprocess.run([sys.executable,os.path.join(here,'axisfill.py')]+args,capture_output=True,text=True,check=True,
                       env=dict(os.environ,AXISFILL_QUICK='1')).stdout
    ok={}
    for line in out.splitlines():
        m=re.match(r"W=\d+ candidate \(b=(-?\d+), yd=(-?\d+), c'=(-?\d+).*Lap > 1: (\d+) .*mirror breaks: (\d+)",line)
        if m:
            b,yd,cp,nl,nm=map(int,m.groups()); ok[(b,yd,cp)]=(nl==0 and nm==0)
    passing=[x for x in s if ok[x]]
    cols={x:column(W,*x) for x in passing}
    least=[x for x in passing if all(le(cols[x],cols[y]) for y in passing)]
    C['widths']+=1; C['survivors']+=len(s); C['passing']+=len(passing)
    true=(d['b'],d['yd'])
    C['true survives']+= any(x[:2]==true for x in s)
    hit= bool(least) and set(x[2] for x in least)=={d['c']}
    C['least passing gives the true c']+=hit
    C['least passing unique up to identical columns']+= len(set(tuple(cols[x]) for x in least))==1
    C['true survives and rule misses (would refute the proof)']+= (not hit) and any(x[:2]==true for x in s)
    C['exactly one distinct passing column']+= len(set(tuple(cols[x]) for x in passing))==1
    if not hit and len(bad)<8: bad.append((W,d['c'],true,s,passing))
print(dict(C))
for x in bad: print('  miss: W',x[0],'true c',x[1],'(b,yd)',x[2],'survivors',x[3],'passing',x[4])
