"""L31: extract the side-wall Farey piece Q(1/2) (U* Hessian (2, 1/4, -1/2), period lattice <(1,2),(2,0)> in (dx,dy))
from a dumped v_inf, in L29's convention U* = X(X-L) + v = X^2 + Y^2/8 - XY/2 + beta.(X,Y) + gamma + p, p mean 0.
Region: left half, zero second differences of 8U - 8q along both lattice vectors, eroded 5x5. Prints the 6 largest
components: beta, gamma, min p and p on the fundamental domain. At W = 600 it reproduces L29's records #9, #10, #11
exactly.
usage: python3 lines/L31/q2_extract.py W path/to/vW.bin"""
import numpy as np, sys, json
from fractions import Fraction as F
from scipy import ndimage
W=int(sys.argv[1]); f=sys.argv[2]
v=np.fromfile(f,dtype=np.int32); c=v.size//W; v=v.reshape(c,W).astype(np.int64)
V=np.zeros((c+3,W+2),dtype=np.int64); V[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; V[1:c+1,1:W+1]=v
L=W+1
X=np.arange(V.shape[1])[None,:]; Y=np.arange(V.shape[0])[:,None]
U=V+X*(X-L)                       # L29 convention U* = X(X-L) + v
# candidate region: side-wall Q(1/2), U Hessian (2, 1/4, -1/2): quadratic part q = X^2 + Y^2/8 - XY/2 (times rational)
# residual r = 8*U - 8*q must be affine + 8p periodic with lattice (dx,dy) in <(1,2),(2,0)>
q8=8*X*X + Y*Y - 4*X*Y
r8=8*U - q8
# periodicity test: second differences of r8 along lattice vectors vanish (affine+periodic => r8(z+2a)-2r8(z+a)+r8(z)=0)
def d2(arr,dx,dy):
    out=np.full(arr.shape,1,dtype=np.int64)
    out[2*dy:-2*dy or None, 2*dx:]= arr[2*dy:,2*dx:]-2*arr[dy:-dy,dx:-dx]+arr[:-2*dy,:-2*dx] if dy>0 else 0
    return out
A=r8[4:,2:]-2*r8[2:-2,1:-1]+r8[:-4,:-2]     # along (1,2) in (dx,dy): index [y,x]
B=r8[:,4:]-2*r8[:,2:-2]+r8[:,:-4]            # along (2,0)
m=np.zeros(r8.shape,bool)
m[:-4,:-2] = (A==0)
mB=np.zeros(r8.shape,bool); mB[:,:-4]=(B==0)
m&=mB
m[:, W//2:]=False; m[:2,:]=False; m[c-2:,:]=False; m[:,0]=False
m=ndimage.binary_erosion(m,structure=np.ones((5,5)))
lab,n=ndimage.label(m)
sz=np.bincount(lab.ravel()); sz[0]=0
out=[]
for i in np.argsort(sz)[::-1][:6]:
    if sz[i]<30: break
    ys,xs=np.nonzero(lab==i)
    y0,x0=ys[0],xs[0]
    # beta from first differences along lattice vectors (exact, in eighths)
    dA=int(r8[y0+2,x0+1]-r8[y0,x0]); dB=int(r8[y0,x0+2]-r8[y0,x0])   # = 8 beta.(1,2) + const, 8 beta.(2,0)
    # careful: quadratic part fully in q8, so r8 differences along lattice are exactly 8*beta.vec (periodic part cancels)
    bx=F(dB,16); by=(F(dA,8)-bx)/2
    # gamma + p over a fundamental domain {(0,0),(1,0),(0,1),(1,1)}: residues
    vals=[F(int(r8[y0+dy,x0+dx]),8)-bx*(x0+dx)-by*(y0+dy) for dx in (0,1) for dy in (0,1)]
    gam=sum(vals)/4; p=[v_-gam for v_ in vals]
    out.append(dict(size=int(sz[i]),X=[int(xs.min()),int(xs.max())],Y=[int(ys.min()),int(ys.max())],beta=[str(bx),str(by)],gamma=str(gam),pmin=str(min(p)),p=[str(t) for t in p]))
for o in out: print(o)
