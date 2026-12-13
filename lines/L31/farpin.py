"""L31: where are the wrong P1 candidates pinned? (answer to L29/orchestrator, RECURSION.md 2.7)
Domain D = all lattice points owned by the true P1 sub-patches (P1 Hessian, locally affine rho, cells of >= 100 points).
For each candidate slope (a, b) in a window around the main sub-patch, its least admissible constant on D is
e* = max_D (rho - a x - b y); the binding cells are the argmax. Printed next to P1s contacts: P0-P1 cross points,
P1-P2 cross points, P1 wall contacts, P1-Y1 rung contact points (exact zero saddles).
usage: python3 lines/L31/farpin.py W path/to/vW.bin [feats.json]   (feats.json: extract.py output for W; default data/feats.jsonl.gz)"""
import numpy as np, sys, json, gzip
from fractions import Fraction as Fr
from collections import Counter
T=lambda n:n*(n+1)//2
W=int(sys.argv[1]); f=sys.argv[2]
v=np.fromfile(f,dtype=np.int32); c=v.size//W; v=v.reshape(c,W).astype(np.int64)
V=np.zeros((c+3,W+2),dtype=np.int64); V[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; V[1:c+1,1:W+1]=v
Y,X=np.mgrid[0:V.shape[0],0:V.shape[1]]
def rho(fam,k):
    q=(-(X*(X-1))//2+Y*Y) if fam=='Y' else ((Y*(Y-1))//2)
    return V-(W+1)*X-q+k*X*Y
def cellmap(fam,k):
    R=rho(fam,k)
    a=np.zeros_like(R); b=np.zeros_like(R); ok=np.zeros(R.shape,bool)
    a[1:-1,1:-1]=R[1:-1,2:]-R[1:-1,1:-1]; b[1:-1,1:-1]=R[2:,1:-1]-R[1:-1,1:-1]
    hx=R[1:-1,2:]+R[1:-1,:-2]-2*R[1:-1,1:-1]; hy=R[2:,1:-1]+R[:-2,1:-1]-2*R[1:-1,1:-1]; hxy=R[2:,2:]-R[2:,1:-1]-R[1:-1,2:]+R[1:-1,1:-1]
    ok[1:-1,1:-1]=(hx==0)&(hy==0)&(hxy==0)
    ok[:,W//2+1:]=False; ok[c+1:,:]=False
    e=R-a*X-b*Y
    return R,a,b,e,ok
R1,a1,b1,e1,ok1=cellmap('P',1)
keys=Counter(zip(a1[ok1].tolist(),b1[ok1].tolist(),e1[ok1].tolist()))
true=[k for k,n in keys.items() if n>=100]
D=np.zeros(R1.shape,bool)
for (aa,bb,ee) in true: D|=ok1&(a1==aa)&(b1==bb)&(e1==ee)
ys,xs=np.nonzero(D)
print('W',W,'c',c,'true P1 sub-patches (a,b,e,cells):',[(k,keys[k]) for k in true],'domain cells',len(ys))
d=(json.load(open(sys.argv[3])) if len(sys.argv)>3 else json.loads([l for l in gzip.open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'data','feats.jsonl.gz'),'rt') if json.loads(l)['W']==W][0]))
P0=(-(W+1),-(c+1),T(c+1))
zs=lambda A,B: A[2]-B[2]==(A[0]-B[0])*(A[1]-B[1])
P1c=[k for k in true if zs(P0,k)]
z0=[(B[1]-P0[1],B[0]-P0[0]) for B in P1c]  # cross point (b_B-b_A, a_B-a_A) for chain P0->P1
P2=[tuple(cc[:3]) for cc in d['P2']['cells']]
z2=sorted(set((q[1]-p[1],q[0]-p[0]) for p in true for q in P2 if zs(p,q)))
print(' P0-P1 cross points',z0,' P1-P2 cross points',z2,' P1 wall contacts y =',sorted(set(-k[1]+Fr(1,2) for k in true if k[2]==T(-k[1]))))
Rv=R1[ys,xs]
cands=[]
for da in range(-2,3):
  for db in range(-3,4):
    A=true[0][0]+da; B=true[0][1]+db
    Fv=A*xs+B*ys
    cv=int(np.max(Rv-Fv)); t=np.nonzero(Rv-Fv==cv)[0]
    istrue=any((A,B)==k[:2] for k in true)
    tx,ty=xs[t],ys[t]
    cands.append(((A,B),istrue,int(np.median(tx)),int(np.median(ty)),len(t)))
    print(f'  cand ({A},{B}) {"TRUE" if istrue else "    "} e*={cv} touch {len(t)} X {tx.min()}..{tx.max()} Y {ty.min()}..{ty.max()}  (median {int(np.median(tx))},{int(np.median(ty))})')
# rung contacts P1-Y1 (exact saddle point of the difference of quadratics, v convention)
def quad(fam,k,cell):
    a,b,e=cell
    return (Fr(-1,2),Fr(-k),Fr(1),Fr(1,2)+a,Fr(b),Fr(e)) if fam=='Y' else (Fr(0),Fr(-k),Fr(1,2),Fr(a),Fr(-1,2)+b,Fr(e))
def sad(q1,q2):
    A,B,C,Dd,E,G=[p-q for p,q in zip(q1,q2)]; det=4*A*C-B*B
    if det==0: return None
    x=(-2*C*Dd+B*E)/det; y=(-2*A*E+B*Dd)/det
    return A*x*x+B*x*y+C*y*y+Dd*x+E*y+G,(x,y)
Y1=[tuple(cc[:3]) for cc in d['Y1']['cells']]
rung=sorted(set((float(s[1][0]),float(s[1][1])) for p in true for q in Y1 for s in [sad(quad('P',1,p),quad('Y',1,q))] if s and s[0]==0))
print(' P1-Y1 rung contact points:',rung)

contacts=[('P0 cusp',p) for p in z0]+[('Y1 rung',p) for p in rung]+[('wall',(0,float(y))) for y in sorted(set(-k[1]+Fr(1,2) for k in true if k[2]==T(-k[1])))]+[('P2 cusp',p) for p in z2]
summ=Counter(); far=[]
for (ab,istrue,mx,my,n) in cands:
    if istrue: continue
    lab,dist=min(((l,((mx-p[0])**2+(my-p[1])**2)**0.5) for l,p in contacts),key=lambda t:t[1])
    if dist<=3: summ[lab]+=1
    else: far.append((ab,mx,my,n,lab,round(dist,1)))
print('wrong candidates pinned within 3 cells of a P1 contact:',dict(summ),'| others (cand, median cell, #touch, nearest contact, dist):',far)
