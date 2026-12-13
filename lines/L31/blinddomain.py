"""L31: semi-blind domain test (RECURSION.md 2.7). The P1 domain is rebuilt from three points only:
the P0-P1 cusp z (cross point), the P1-Y1 rung point r, and the wall touch w = (0, y_w), i.e. the triangle z-r-w,
shrunk towards its centroid by `shrink` cells (default 3), optionally with each vertex jittered by up to `jit` cells.
On the lattice points inside, every candidate slope (a, b) in a 5 x 7 window is placed at its least admissible constant
e* = max_D(rho - a x - b y). The selected set is the candidates whose touch set contains >= TH2 full 3x3 blocks (env TH2, default 1):
an area touch, not a tie along a kink line.
It is compared with the true P1 sub-patches (cells of >= 100 points). The contact points still come from the true
pieces, so this is semi-blind: it tests whether three points suffice, not how to find them.
usage: python3 lines/L31/blinddomain.py W path/to/vW.bin [feats.json] [shrink] [jit]"""
import numpy as np, sys, json, gzip, os, itertools
from fractions import Fraction as Fr
from collections import Counter
T=lambda n:n*(n+1)//2
W=int(sys.argv[1]); f=sys.argv[2]
d=(json.load(open(sys.argv[3])) if len(sys.argv)>3 and sys.argv[3]!='-' else json.loads([l for l in gzip.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','feats.jsonl.gz'),'rt') if json.loads(l)['W']==W][0]))
shrink=float(sys.argv[4]) if len(sys.argv)>4 else 3.0; jit=int(sys.argv[5]) if len(sys.argv)>5 else 0
v=np.fromfile(f,dtype=np.int32); c=v.size//W; v=v.reshape(c,W).astype(np.int64)
V=np.zeros((c+3,W+2),dtype=np.int64); V[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; V[1:c+1,1:W+1]=v
Y,X=np.mgrid[0:V.shape[0],0:V.shape[1]]
R=V-(W+1)*X-(Y*(Y-1))//2+X*Y          # rho for P1 (k = 1)
a=np.zeros_like(R); b=np.zeros_like(R); ok=np.zeros(R.shape,bool)
a[1:-1,1:-1]=R[1:-1,2:]-R[1:-1,1:-1]; b[1:-1,1:-1]=R[2:,1:-1]-R[1:-1,1:-1]
hx=R[1:-1,2:]+R[1:-1,:-2]-2*R[1:-1,1:-1]; hy=R[2:,1:-1]+R[:-2,1:-1]-2*R[1:-1,1:-1]; hxy=R[2:,2:]-R[2:,1:-1]-R[1:-1,2:]+R[1:-1,1:-1]
ok[1:-1,1:-1]=(hx==0)&(hy==0)&(hxy==0); ok[:,W//2+1:]=False; ok[c+1:,:]=False
e=R-a*X-b*Y
keys=Counter(zip(a[ok].tolist(),b[ok].tolist(),e[ok].tolist()))
true=[k for k,n in keys.items() if n>=100]
P0=(-(W+1),-(c+1),T(c+1))
zs=lambda A,B: A[2]-B[2]==(A[0]-B[0])*(A[1]-B[1])
def quad(fam,k,cell):
    aa,bb,ee=cell
    return (Fr(-1,2),Fr(-k),Fr(1),Fr(1,2)+aa,Fr(bb),Fr(ee)) if fam=='Y' else (Fr(0),Fr(-k),Fr(1,2),Fr(aa),Fr(-1,2)+bb,Fr(ee))
def sad(q1,q2):
    A,B,C,D,E,G=[p-q for p,q in zip(q1,q2)]; det=4*A*C-B*B
    if det==0: return None
    x=(-2*C*D+B*E)/det; y=(-2*A*E+B*D)/det
    return A*x*x+B*x*y+C*y*y+D*x+E*y+G,(x,y)
zc=[(float(B[1]-P0[1]),float(B[0]-P0[0])) for B in true if zs(P0,B)]
Y1=[tuple(cc[:3]) for cc in d['Y1']['cells']]
rc=[(float(s[1][0]),float(s[1][1])) for p in true for q in Y1 for s in [sad(quad('P',1,p),quad('Y',1,q))] if s and s[0]==0]
wc=[float(-k[1]+Fr(1,2)) for k in true if k[2]==T(-k[1])]
z=np.mean(zc,0); r=np.mean(rc,0); w=np.array([0.0,np.mean(wc)])
print(f'W={W} c={c}: true P1 slopes {sorted(set(k[:2] for k in true))}; cusp {tuple(z)}, rung {tuple(r)}, wall {tuple(w)}; shrink {shrink}, jitter {jit}')
def run(zz,rr,ww):
    cen=(zz+rr+ww)/3
    V3=[p+(cen-p)*shrink/max(np.linalg.norm(cen-p),1e-9) for p in (zz,rr,ww)]
    def inside(px,py):
        s=[]
        for (x1,y1),(x2,y2) in zip(V3,V3[1:]+V3[:1]): s.append((x2-x1)*(py-y1)-(y2-y1)*(px-x1))
        s=np.array(s); return (s>=0).all(0)|(s<=0).all(0)
    m=inside(X.astype(float),Y.astype(float)); m[:,0]=False; m[0,:]=False; m[c+1:,:]=False
    ys,xs=np.nonzero(m); Rv=R[ys,xs]; n=len(ys)
    sel=[]; TH2=int(os.environ.get('TH2','1'))
    for A0 in range(true[0][0]-2,true[0][0]+3):
        for B0 in range(true[0][1]-3,true[0][1]+4):
            F=A0*xs+B0*ys; cv=np.max(Rv-F); hit=(Rv-F==cv)
            G=np.zeros(m.shape,bool); G[ys[hit],xs[hit]]=True
            from scipy.ndimage import binary_erosion
            if binary_erosion(G,structure=np.ones((3,3))).sum()>=TH2: sel.append((A0,B0))
    return n,sorted(sel)
truth=sorted(set(k[:2] for k in true))
n,sel=run(z,r,w); print(f'  domain points {n}; selected {sel}; equals true set: {sel==truth}')
if jit:
    rng=np.random.default_rng(0); res=Counter()
    for _ in range(20):
        jj=[p+rng.integers(-jit,jit+1,2) for p in (z,r,w)]; jj[2][0]=0
        n,sel=run(*jj); res[(tuple(sel)==tuple(truth), tuple(sel)) if sel!=truth else (True,)]+=1
    print('  jittered runs:',dict(res))
