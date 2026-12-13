"""L31: how local is the exclusion of a wrong c? (orchestrator request after L29's blind-envelope test)
Take the true v_inf (hs.c). Replace P0's tangent sub-patch, i.e. the cells where v = T(c+1-y) exactly and
locally (rho-affine with P0's tangent data), by the candidate T(c'+1-y), for c' = c-2..c+2. Call the result F.
 c' < c: F < v on that patch. Report where F breaks admissibility (Lap F > 1, or F < 0), as distance from P0's
         contacts: the P0-P1 cusp z, and the rung point on the centre column (Y0-P0 meeting, row b).
 c' > c: F >= v. F stays admissible if Lap F <= 1. Then F is not least, so a removable set exists (Lemma P).
         The burning test restricted to a disc of radius rho around a point p asks whether a removable set lies inside
         the disc. Report the smallest rho (over p = cusp, rung point, the bottom point (xc, c'+1)) at which one appears.
usage: python3 lines/L31/cprobe.py W path/to/vW.bin"""
import numpy as np, sys
from collections import deque
W=int(sys.argv[1]); f=sys.argv[2]
v=np.fromfile(f,dtype=np.int32); c=v.size//W; v=v.reshape(c,W).astype(np.int64)
H=c+8; V=np.zeros((H,W+2),dtype=np.int64); V[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; V[1:c+1,1:W+1]=v
Y,X=np.mgrid[0:H,0:W+2]
T=lambda n:(n*(n+1))//2
xc=W//2+1
P0=T(np.maximum(c+1-Y,0)); P0=((c+1-Y)*(c+2-Y))//2
patch=(V==((c+1-Y)*(c+2-Y))//2)&(Y>=1)&(Y<=c+1)&(X>=1)&(X<=W)
# keep the connected component touching the bottom row c (P0's tangent sub-patch)
from scipy.ndimage import label
lab,_=label(patch); keep=set(lab[c, 1:W+1].tolist())-{0}; patch=np.isin(lab,list(keep))
ys,xs=np.nonzero(patch)
print(f'W={W} c={c}: P0 tangent patch {len(ys)} cells, rows {ys.min()}..{ys.max()}')
# P0-P1 cusp approx: topmost-left extent of patch; centre-column top of patch
top_centre=(xc, int(ys[xs==xc].min())) if (xs==xc).any() else None
cusp=(int(xs[ys==ys.min()].min()), int(ys.min()))
def lap(F):
    L=np.zeros_like(F); L[1:-1,1:-1]=F[:-2,1:-1]+F[2:,1:-1]+F[1:-1,:-2]+F[1:-1,2:]-4*F[1:-1,1:-1]; return L
def removable_in(F, mask):
    # largest A inside mask (and inside F>=1) with deg_A(p) >= 3 + Lap F(p); burning from the complement
    Lp=lap(F); A=mask&(F>=1); A[0,:]=False; A[:,0]=False; A[:,W+1:]=False
    deg=np.zeros_like(F)
    for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)): deg+=np.roll(np.roll(A,dy,0),dx,1)
    q=deque(zip(*np.nonzero(A&(deg<3+Lp))))
    inA=A.copy()
    while q:
        y,x=q.popleft()
        if not inA[y,x]: continue
        inA[y,x]=False
        for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
            yy,xx=y+dy,x+dx
            if inA[yy,xx]:
                d=inA[yy-1,xx]+inA[yy+1,xx]+inA[yy,xx-1]+inA[yy,xx+1]
                if d<3+Lp[yy,xx]: q.append((yy,xx))
    return inA.sum()
for cp in range(c-2,c+3):
    if cp==c: continue
    F=V.copy(); F[patch]=((cp+1-Y[patch])*(cp+2-Y[patch]))//2
    if cp>c:
        # extend below: rows c+1..cp+1 under the patch's bottom columns get T(cp+1-y) too where positive
        colmask=np.zeros(W+2,bool); colmask[np.unique(xs[ys==c])]=True
        for yy in range(c+1,cp+1): F[yy,colmask]=np.maximum(F[yy,colmask],((cp+1-yy)*(cp+2-yy))//2)
    Lp=lap(F); bad=np.zeros_like(F,bool); bad[1:cp+2 if cp>c else c+2,1:W+1]=True
    viol=bad&((Lp>1)|(F<0))
    vy,vx=np.nonzero(viol)
    if len(vy):
        dist=lambda p: np.min(np.hypot(vx-p[0],vy-p[1]))
        print(f"  c'={cp}: admissibility FAILS at {len(vy)} cells; nearest to cusp {cusp}: {dist(cusp):.1f}, to centre-top of patch {top_centre}: {dist(top_centre):.1f}; extent X {vx.min()}..{vx.max()} Y {vy.min()}..{vy.max()}")
        continue
    res={}
    for name,p in (('cusp',cusp),('centre-top',top_centre),('bottom-centre',(xc,cp+1))):
        found=None
        for rho in (3,5,8,12,20,30,50,80,120,200,400,800):
            disc=np.hypot(X-p[0],Y-p[1])<=rho
            if removable_in(F,disc)>0: found=rho; break
        res[name]=found
    print(f"  c'={cp}: F admissible; smallest disc radius containing a removable set: {res}")
