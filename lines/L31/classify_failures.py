"""L31: classify the widths where contact_rules.py finds no P0-P1 contact among the stored cells (W >= 60, table 3..1479:
52 widths; the 40 with W <= 805 are recomputed here).
"Loose" cells: every lattice point where rho = v - (W+1)x - Q_P1 has zero second differences, grouped by its affine
data (a, b, e) without the 3x3-uniform requirement of extract.py, so thin (1-2 cell wide) cells are seen.
A P0-P1 contact counts only if the two cells satisfy the zero-saddle equation AND both come within 3 lattice steps of
the cross point (b_B - b_A, a_B - a_A). Control: the same test with P0's constant e shifted by +-1, +-2, +3.
usage: python3 lines/L31/classify_failures.py [workdir]     (about 3 min: hs.c scan 1..810)"""
import subprocess, tempfile
import sys, os, numpy as np
from collections import Counter
T=lambda n:n*(n+1)//2
def load(W,f):
    v=np.fromfile(f,dtype=np.int32); c=v.size//W; v=v.reshape(c,W).astype(np.int64)
    V=np.zeros((c+3,W+2),dtype=np.int64); V[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; V[1:c+1,1:W+1]=v
    return c,V
def cellpts(W,V,fam,k):
    Y,X=np.mgrid[0:V.shape[0],0:V.shape[1]]
    q=(-(X*(X-1))//2+Y*Y) if fam=='Y' else ((Y*(Y-1))//2)
    R=V-(W+1)*X-q+k*X*Y
    a=R[1:-2,2:]-R[1:-2,1:-1]; b=R[2:-1,1:-1]-R[1:-2,1:-1]
    hx=R[1:-2,2:]+R[1:-2,:-2]-2*R[1:-2,1:-1]; hy=R[2:-1,1:-1]+R[:-3,1:-1]-2*R[1:-2,1:-1]
    hxy=R[2:-1,2:]-R[2:-1,1:-1]-R[1:-2,2:]+R[1:-2,1:-1]
    m=(hx==0)&(hy==0)&(hxy==0); m[:,W//2+1:]=False
    ys,xs=np.nonzero(m); ys=ys+1; xs=xs+1
    A=a[ys-1,xs-1]; B=b[ys-1,xs-1]; E=R[ys,xs]-A*xs-B*ys
    d={}
    for key,x,y in zip(zip(A.tolist(),B.tolist(),E.tolist()),xs.tolist(),ys.tolist()): d.setdefault(key,[]).append((x,y))
    return d
zs=lambda A,B,sh=0: A[2]+sh-B[2]==(A[0]-B[0])*(A[1]-B[1])
def near(pts,p,r=3): return any(abs(x-p[0])<=r and abs(y-p[1])<=r for x,y in pts)
here=os.path.dirname(os.path.abspath(__file__))
wd=sys.argv[1] if len(sys.argv)>1 else tempfile.mkdtemp(); os.makedirs(wd,exist_ok=True)
L=[60,62,66,72,78,90,94,96,112,118,124,146,149,152,158,171,177,183,223,233,235,239,245,263,269,275,325,430,436,446,452,458,557,585,588,619,659,675,699,805]
hs=os.path.join(wd,'hs'); subprocess.run(['gcc','-O3','-march=native','-o',hs,os.path.join(here,'../L16/hs.c'),'-lm'],check=True)
if not all(os.path.exists(os.path.join(wd,f'v{W}.bin')) for W in L):
    subprocess.run([hs,'scan','1',str(max(L)),'0.75',os.path.join(wd,'scan.tsv'),wd],check=True,env=dict(os.environ,HS_DUMP=','.join(map(str,L))),stdout=subprocess.DEVNULL)
res=Counter(); kinds=Counter()
for W in L:
    f=os.path.join(wd,f'v{W}.bin')
    c,V=load(W,f); C0=cellpts(W,V,'P',0); C1=cellpts(W,V,'P',1)
    m1=max(C1,key=lambda k:len(C1[k]))
    P0=[k for k in C0 if len(C0[k])>=30 and k[0] in (-(W+1),-W)]
    P1=[k for k in C1 if len(C1[k])>=3 and abs(k[0]-m1[0])<=4 and abs(k[1]-m1[1])<=4]
    for sh in (0,1,-1,2,-2,3):
        hit=False
        for p in P0:
            for q in P1:
                if zs(p,q,sh):
                    X=(q[1]-p[1],q[0]-p[0])   # cross point (b_B - b_A, a_B - a_A)
                    if near(C0[p],X) and near(C1[q],X):
                        hit=True
                        if sh==0: kinds[(p[0]+W+1,p[1]+c+1)]+=1
        res[(sh,hit)]+=1
for sh in (0,1,-1,2,-2,3): print('shift',sh,'widths with a geometric contact:',res[(sh,True)],'/',res[(sh,True)]+res[(sh,False)])
print('P0 cell used (offset (da, db) from the tangent cell (-(W+1), -(c+1))), counted over all contacts found:',dict(kinds))
