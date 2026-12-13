"""L31: the recursion's top step, Y0's (b, yd) from Y1 data plus the S(0) rung (orchestrator request).
Inputs per W: Y0's centre tangent cell T0 = (a0, b0) with a0 = -xc (top slope from the Y chain), and Y1's stored cells.
 yd candidates: 0 (no Y defect) and every yd_cand from a zero saddle of the below-cell (a0, b0-1, e_B) with a Y1 cell
   (ydpin.py), kept if 0 < yd_cand.
 b candidates: round(beta L) - 8 .. + 8.
 For each (b, yd): MY = T(b) - yd, R = g(xc) - MY, c' = least n with T(n) >= R, minus 1 (L16), pd' = T(c'+1) - R.
   P0's cell at the rung: tangent (-(W+1), -(c'+1), T(c'+1)) if pd' = 0, else the upper cell (-(W+1), -c', T(c'+1) - pd').
   Y0's cell at the rung: the below-cell (a0, b0-1, eT + yd) if yd > 0, else T0.
   Keep (b, yd) iff these two have a zero saddle and the saddle point's row is within 1 of b (the rung is at S(0),
   the end of Y0's block on the centre column).
usage: python3 lines/L31/top_step.py [W ...]   (default: every table width with T0 extracted and yd known);
       python3 lines/L31/top_step.py --feats f.json   (one width outside the table)"""
import json, gzip, os, sys, math
from fractions import Fraction as Fr
from collections import Counter
T=lambda n:n*(n+1)//2
beta=0.188939231
def quad(fam,k,cell):
    a,b,e=cell
    return (Fr(-1,2),Fr(-k),Fr(1),Fr(1,2)+a,Fr(b),Fr(e)) if fam=='Y' else (Fr(0),Fr(-k),Fr(1,2),Fr(a),Fr(-1,2)+b,Fr(e))
def sad(q1,q2):
    A,B,C,D,E,G=[p-q for p,q in zip(q1,q2)]; det=4*A*C-B*B
    if det==0: return None
    x=(-2*C*D+B*E)/det; y=(-2*A*E+B*D)/det
    return A*x*x+B*x*y+C*y*y+D*x+E*y+G,(x,y)
def run(d):
    W=d['W']; xc=W//2+1; g=xc*(W+1-xc)
    if not d.get('Y0') or not d['Y0']['t'] or d['Y0']['t'][0]!=-xc or not d.get('Y1'): return None
    a0,b0=d['Y0']['t'][:2]; eT=T(-a0-1)
    yds={0}
    for q in d['Y1']['cells']:
        aq,bq,eq=q[:3]; y=eq+(a0-aq)*(b0-1-bq)-eT
        if y>0: yds.add(y)
    surv=[]
    bc=round(beta*(W+1))
    for b in range(bc-8,bc+9):
        for yd in yds:
            if yd>=b: continue
            MY=T(b)-yd; R=g-MY
            n=math.ceil(math.sqrt(2*R+0.25)-0.5)
            while T(n)<R: n+=1
            while n>0 and T(n-1)>=R: n-=1
            cp=n-1; pd=T(cp+1)-R
            p0=(-(W+1),-(cp+1),T(cp+1)) if pd==0 else (-(W+1),-cp,T(cp+1)-pd)
            y0=(a0,b0-1,eT+yd) if yd>0 else (a0,b0,eT)
            s=sad(quad('P',0,p0),quad('Y',0,y0))
            if s and s[0]==0 and abs(s[1][1]-b)<=1: surv.append((b,yd,cp))
    return surv
args=sys.argv[1:]
if args and args[0]=='--feats': Fs=[json.load(open(args[1]))]
else:
    Fall=[json.loads(l) for l in gzip.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','feats.jsonl.gz'),'rt')]
    Fs=[d for d in Fall if (not args or str(d['W']) in args)]
C=Counter(); ex=[]
for d in Fs:
    s=run(d)
    if s is None: continue
    cs=sorted(set(x[2] for x in s)); ok=(d['b'],d['yd'],d['c']) in s
    C['tested']+=1; C['true (b,yd) survives']+=ok; C['unique survivor = true']+=(len(s)==1 and ok); C['c unique & correct']+=(cs==[d['c']])
    if len(Fs)<=5 or (not ok and len(ex)<10): ex.append((d['W'],d['c'],d['b'],d['yd'],s))
print(dict(C))
for e in ex: print('  W',e[0],'true (c,b,yd)',e[1:4],'survivors (b,yd,c):',e[4])
