"""L31: consistency check of conjecture L1-sum (RECURSION.md, stated at 92d0646 before this check).
For each width with a v_inf dump: the exact zero-saddle points of the stored P_k-Y_k cell pairs, k = 0 and 1, then for
the two columns floor(x) and ceil(x) of each saddle: the run-length pattern of dyy v along the column, from row 1 to the
top of the support, and the number of rows with dyy outside {1, 2}.
Level 0 is the control: its rung column should show the axis pattern (2-block, 1-block, defects only).
usage: HTHIN_DIR=<dir with v<W>.bin> python3 lines/L31/l1sum.py   (all dumps in that dir; seconds per width)"""
import os,sys,gzip,json,math,re,numpy as np
from collections import Counter
here=os.path.dirname(os.path.abspath(__file__)); src=open(os.path.join(here,'top_step.py')).read()
g={'__file__':os.path.join(here,'top_step.py')}; exec(src[:src.index("args=[a for a")],g); quad,sad=g['quad'],g['sad']
F={json.loads(l)['W']:json.loads(l) for l in gzip.open(os.path.join(here,'data','feats.jsonl.gz'),'rt')}
HD=os.environ.get('HTHIN_DIR','')
Ws=sorted(int(m.group(1)) for f in os.listdir(HD) if (m:=re.fullmatch(r'v(\d+)\.bin',f)))
def rle(a):
    out=[]
    for t in a:
        if out and out[-1][0]==t: out[-1][1]+=1
        else: out.append([t,1])
    return out
tally={0:Counter(),1:Counter()}
for W in Ws:
    d=F[W]; v=np.fromfile(os.path.join(HD,f'v{W}.bin'),dtype=np.int32).reshape(-1,W).astype(np.int64)
    V=np.zeros((v.shape[0]+2,W+2),np.int64); V[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; V[1:v.shape[0]+1,1:W+1]=v
    for k in (0,1):
        if not d.get(f'P{k}') or not d.get(f'Y{k}'): continue
        pts=set()
        for p in d[f'P{k}']['cells']:
            for y in d[f'Y{k}']['cells']:
                r=sad(quad('P',k,tuple(p[:3])),quad('Y',k,tuple(y[:3])))
                if r and r[0]==0: pts.add(r[1])
        for (sx,sy) in sorted(pts):
            for x in sorted({math.floor(sx),math.ceil(sx)}):
                if not 1<=x<=W: continue
                col=V[:,x]; top=int(np.nonzero(col)[0].max())
                dyy=[int(col[y-1]-2*col[y]+col[y+1]) for y in range(1,top+1)]
                bad=sum(1 for t in dyy if t not in (1,2)); R=rle(dyy)
                blocks=rle([2 if t==2 else 1 if t==1 else 0 for t in dyy])
                pat='ok' if bad<=2 and [b[0] for b in rle([t for t in dyy if t in (1,2)])]==[2,1] else 'no'
                tally[k][pat]+=1
                print(f'W={W} level {k} rung saddle ({float(sx)}, {float(sy)}) column {x}: top row {top}; rows with dyy not in {{1,2}}: {bad}; '
                      f'L1-sum pattern: {pat}; run-lengths {[(a,b) for a,b in R][:12]}{" ..." if len(R)>12 else ""} ({len(R)} runs)')
print('tally (level: pattern ok / no, per saddle column):',{k:dict(v) for k,v in tally.items()})
