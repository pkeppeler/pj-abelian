"""Per-W features from a dumped v_inf (int32 rows 1..c, W columns).
Centre column (xc = W//2+1): c, b, yd, pd, MY, s0 as in L16 build_table.py.
Ladder pieces, left half: Y_k = Hessian (dxx v, dyy v, dxy v) = (-1, 2, -k), P_k = (0, 1, -k), k = 0..9.
Cells: connected components (8-conn) of cells whose 3x3 neighbourhood has the same Hessian; on each component
rho = v - (W+1)x - Q is affine: rho = a x + b y + e, with Q_Y = -x(x-1)/2 + y^2 - k x y, Q_P = y(y-1)/2 - k x y.
Tangent cell: Y: e = T(-a-1) (then v = g + T(x+a) on row 0: touches the top data at x = -a, -a-1);
              P: e = T(-b)   (then v(0,y) = T(y+b-1): touches 0 on the side wall at y = -b, 1-b)."""
import numpy as np, sys, json
from scipy import ndimage
T=lambda n: n*(n+1)//2
def load(W, f):
    v=np.fromfile(f,dtype=np.int32); c=v.size//W; v=v.reshape(c,W).astype(np.int64)
    g=np.array([x*(W+1-x) for x in range(1,W+1)],dtype=np.int64)
    V=np.zeros((c+3,W+2),dtype=np.int64); V[0,1:W+1]=g; V[1:c+1,1:W+1]=v
    return c,V
def feats(W, f, K=10):
    c,V=load(W,f); xc=W//2+1
    dyy=V[:-2,1:-1]+V[2:,1:-1]-2*V[1:-1,1:-1]           # [y-1, x-1]
    dxx=V[1:-1,:-2]+V[1:-1,2:]-2*V[1:-1,1:-1]
    dxy=np.zeros_like(dxx); dxy[:-1,:]=V[2:-1,2:]-V[2:-1,1:-1]-V[1:-2,2:]+V[1:-2,1:-1]
    out=dict(W=W,c=c)
    n=[int(dyy[j-1,xc-1]) for j in range(1,c+1)]
    two=[j for j in range(1,c+1) if n[j-1]==2]; b=max(two,default=0)
    yd=[j for j in range(1,b+1) if n[j-1]!=2]; pd=[j for j in range(b+1,c+1) if n[j-1]==0]
    out.update(b=b,yd=yd[0] if yd else 0,pd=pd[0] if pd else 0,MY=sum(two),s0=int(V[1,xc]-V[0,xc]),dxxc=int(dxx[0,xc-1]))
    code=(dxx+8)*256+(dyy+8)*16+(dxy+8)
    u=np.ones_like(code,dtype=bool)
    for dy in (-1,0,1):
        for dx in (-1,0,1):
            u&=(np.roll(np.roll(code,dy,0),dx,1)==code)
    u[0,:]=u[-1,:]=u[:,0]=u[:,-1]=False
    u[:,xc:]=False
    Y,X=np.mgrid[0:V.shape[0],0:V.shape[1]]
    w=V-(W+1)*X
    for fam,(hx,hy) in (('Y',(-1,2)),('P',(0,1))):
        q=(-(X*(X-1))//2+Y*Y) if fam=='Y' else ((Y*(Y-1))//2)
        for k in range(0,K):
            m=u&(code==(hx+8)*256+(hy+8)*16+(-k+8))
            if not m.any(): continue
            lab,nl=ndimage.label(m,structure=np.ones((3,3)))
            R=w-q+k*X*Y
            yy,xx=np.nonzero(m); ys=yy+1; xs=xx+1
            a=R[ys,xs+1]-R[ys,xs]; bb=R[ys+1,xs]-R[ys,xs]; e=R[ys,xs]-a*xs-bb*ys
            keys,inv,cnt=np.unique(np.stack([a,bb,e],1),axis=0,return_inverse=True,return_counts=True)
            inv=inv.ravel(); nk=len(keys)
            x0=np.full(nk,10**9); x1=np.full(nk,-1); y0=np.full(nk,10**9); y1=np.full(nk,-1)
            np.minimum.at(x0,inv,xs); np.maximum.at(x1,inv,xs); np.minimum.at(y0,inv,ys); np.maximum.at(y1,inv,ys)
            cells={tuple(int(t) for t in keys[j]):[int(cnt[j]),int(x0[j]),int(x1[j]),int(y0[j]),int(y1[j])] for j in range(nk)}
            lst=sorted(cells.items(),key=lambda kv:-kv[1][0])
            lst=[[*k_,*v_] for k_,v_ in lst if v_[0]>=8]
            if not lst: continue
            tang=[r for r in lst if (r[2]==T(-r[0]-1) if fam=='Y' else r[2]==T(-r[1]))]
            out[f'{fam}{k}']=dict(t=tang[0][:2]+[tang[0][3]] if tang else None, cells=lst[:8])
    return out
if __name__=='__main__':
    for a in sys.argv[1:]:
        W=int(a.split('/v')[-1].split('.')[0]); print(json.dumps(feats(W,a)))
