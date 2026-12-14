"""Breakdown of the two largest wrong-cell components of results/wrong4800.npz (from diag_wrong4800.py).
Needs the cached continuum (cont_4800_7200.pkl) and segmentation (seg_4800.pkl) in $L29_SCRATCH. Prints only."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seg29, pickle, numpy as np
from fractions import Fraction as Fr
from collections import Counter
from scipy.ndimage import label
from common29 import SCR as S
d=np.load("results/wrong4800.npz"); Hq,Wq=3600,2400
Wm=np.zeros(Hq*Wq,bool); Wm[d["idx"]]=True; Wm=Wm.reshape(Hq,Wq)
E=np.zeros(Hq*Wq,np.int64); E[d["idx"]]=d["excess"]; E=E.reshape(Hq,Wq)
Sm=np.zeros(Hq*Wq,bool); Sm[d["seeds"]]=True; Sm=Sm.reshape(Hq,Wq)
c=pickle.load(open(f"{S}/cont_4800_7200.pkl","rb")); PID=c["PID"]; pl=c["plist"]
cnt=np.bincount(PID[PID>=0].ravel(),minlength=len(pl))
sg=pickle.load(open(f"{S}/seg_4800.pkl","rb")); pats=sg["pats"]; own=sg["owner"][:Hq,:Wq]
lab,n=label(Wm); sz=np.bincount(lab.ravel()); top=np.argsort(-sz[1:])[:2]+1
for t in top:
    m=lab==t; ys,xs=np.nonzero(m)
    print(f"== comp size {m.sum()} bbox y{ys.min()}-{ys.max()} x{xs.min()}-{xs.max()} seeds {Sm[m].sum()}")
    pc=Counter(PID[m].tolist()).most_common(14)
    for pid,k in pc:
        A=tuple(Fr(x).limit_denominator(1000) for x in pl[pid][:3])
        print(f"  pid {pid} A=({A[0]},{A[1]},{A[2]}) cells {cnt[pid]} wrong {k} {'big' if cnt[pid]>=1600 else 'small'}")
    o=own[m]; print("  owner web frac", round((o<0).mean(),3), " true patches:", Counter([ (tuple(str(x) for x in pats[v].A), ) for v in o[o>=0].tolist()]).most_common(6))
    # true patch count & sizes in bbox
    box=own[ys.min():ys.max()+1, xs.min():xs.max()+1]; ids=[v for v in np.unique(box) if v>=0]
    print("  true patches intersecting bbox:", len(ids), "web frac in bbox", round((box<0).mean(),3))
    # continuum pieces in bbox
    pb=PID[ys.min():ys.max()+1, xs.min():xs.max()+1]; u,k=np.unique(pb,return_counts=True)
    print("  continuum pieces in bbox:", len(u), "of which >=1600 cells:", int((cnt[u]>=1600).sum()))
    print("  excess by radius-from-centroid quartile:", [int(E[ys[q],xs[q]].mean()*10)/10 for q in np.array_split(np.argsort((ys-ys.mean())**2+(xs-xs.mean())**2),4)])
    # seeds: owner web? and dist
    sy,sx=np.nonzero(Sm&m); print("  seed owners:", Counter(['web' if own[a,b]<0 else 'patch' for a,b in zip(sy,sx)]))
