"""L31: what distinguishes the top-step candidates (orchestrator request).
For a candidate (b, yd, c') at width W (even W: v(x) = v(W+1-x), so column xc = W/2 + 1 mirrors column xc - 1 and xc + 1 mirrors xc - 2),
build its centre column from L16's pattern: n_j = 2 on rows 1..b except n_yd = 1, n_j = 1 on rows b+1..c' except
n_pd = 0, v(xc, c'+1) = 0, v(xc, c') = 1 (summing upward). Fill the left part (columns 1..xc-1, rows 1..c'+6) by exact
least action (cstrip.c) with Dirichlet data: row 0 = g, column 0 = 0, column xc = the candidate column.
Then check the candidate's axis: Lap at (xc, y) = v(xc, y-1) + v(xc, y+1) + v(xc-1, y) + v(xc-2, y) - 4 v(xc, y) must be <= 1,
and the mirror identity v(xc-1, y) = v(xc, y) must hold, and the
column must be least (no removable set is checked here). Report the axis rows where Lap > 1, and the first cell
(by distance from the axis) where the fill differs from the true v_inf.
usage: python3 lines/L31/axisfill.py [W [path/to/vW.bin] [b yd c' ...]]
default: W = 1000 with the three top_step survivors (189,145,681) (true), (188,0,681), (187,0,682); about 3 min.
Set AXISFILL_QUICK=1 to skip the removable-set scan. Builds cstrip (from cstrip.c) and, without a .bin, computes v_inf with L16's hs.c in a temporary directory."""
import numpy as np, sys, os, subprocess, struct, tempfile
T=lambda n:n*(n+1)//2
here=os.path.dirname(os.path.abspath(__file__)); a=sys.argv[1:]
W=int(a.pop(0)) if a else 1000
f=a.pop(0) if a and a[0].endswith('.bin') else None
cands=[tuple(map(int,a[i:i+3])) for i in range(0,len(a),3)] or [(189,145,681),(188,0,681),(187,0,682)]
wd=tempfile.mkdtemp()
exe=os.path.join(wd,'cstrip'); subprocess.run(['gcc','-O2','-o',exe,os.path.join(here,'cstrip.c')],check=True)
if f is None:
    hs=os.path.join(wd,'hs'); subprocess.run(['gcc','-O3','-march=native','-o',hs,os.path.join(here,'../L16/hs.c'),'-lm'],check=True)
    subprocess.run([hs,'scan','1',str(W),'0.75',os.path.join(wd,'scan.tsv'),wd],check=True,env=dict(os.environ,HS_DUMP=str(W)),stdout=subprocess.DEVNULL)
    f=os.path.join(wd,f'v{W}.bin')
assert W%2==0, 'even W only (mirror axis at xc)'
v=np.fromfile(f,dtype=np.int32); c=v.size//W; v=v.reshape(c,W).astype(np.int64)
xc=W//2+1; g=lambda x: x*(W+1-x)
for (b,yd,cp) in cands:
    R=g(xc)-(T(b)-yd); pd=T(cp+1)-R
    n={}
    for j in range(1,cp+1):
        n[j]=(2 if j<=b else 1)-(1 if j==yd and yd>0 else 0)-(1 if j==pd and pd>0 else 0)
    col=np.zeros(cp+8,dtype=np.int64); col[cp]=1
    for j in range(cp,0,-1): col[j-1]=2*col[j]-col[j+1]+n[j]
    Hh=cp+7
    B=np.zeros((Hh+1,xc+1),dtype=np.int64)
    B[0,1:xc]=[g(x) for x in range(1,xc)]; B[0,xc]=g(xc)
    B[1:Hh,xc]=col[1:Hh]
    TV=np.zeros((Hh+1,W+2),dtype=np.int64); TV[0,1:W+1]=[g(x) for x in range(1,W+1)]; TV[1:min(c,Hh)+1,1:W+1]=v[:min(c,Hh)]
    B[1:Hh,1:xc]=np.maximum(TV[1:Hh,1:xc]-3,0)
    out=subprocess.run([exe],input=struct.pack('ii',xc-1,Hh-1)+B.tobytes(),capture_output=True,check=True).stdout
    S=np.frombuffer(out,dtype=np.int64).reshape(Hh-1,xc-1)
    full=np.zeros((Hh+1,xc+2),dtype=np.int64); full[0,1:xc+1]=B[0,1:xc+1]; full[1:Hh,1:xc]=S; full[1:Hh,xc]=col[1:Hh];     lapaxis=[int(full[y-1,xc]+full[y+1,xc]+full[y,xc-1]+full[y,xc-2]-4*full[y,xc]) for y in range(1,Hh-1)]
    mir=[y for y in range(1,Hh) if full[y,xc-1]!=full[y,xc]]
    bad=[y for y,l in zip(range(1,Hh-1),lapaxis) if l>1]
    diff=(S!=TV[1:Hh,1:xc]); ys,xs=np.nonzero(diff)
    first=None
    if len(ys):
        k=np.argmin(xc-(xs+1)); first=(int(xs[k]+1),int(ys[k]+1),int(xc-(xs[k]+1)))
    print(f'W={W} candidate (b={b}, yd={yd}, c\'={cp}, pd\'={pd}): axis rows with Lap > 1: {len(bad)} {bad[:6]}; mirror breaks: {len(mir)} first {mir[:3]}; cells differing from true v: {int(diff.sum())}; nearest to axis (x, y, distance): {first}')
    # sign of the difference and a full supersolution check on the left half (rows 1..Hh-1, zero above)
    D=S-TV[1:Hh,1:xc]
    G=np.zeros((Hh+2,xc+1),dtype=np.int64); G[0,1:xc+1]=B[0,1:xc+1]; G[1:Hh,1:xc]=S; G[1:Hh,xc]=col[1:Hh]
    L=G[0:Hh,1:xc]+G[2:Hh+2,1:xc]+G[1:Hh+1,0:xc-1]+G[1:Hh+1,2:xc+1]-4*G[1:Hh+1,1:xc]
    viol=int((L[:Hh-1]>1).sum()); neg=int((S<0).sum())
    colt=np.array([TV[y,xc] for y in range(1,Hh)]); cold=[y for y in range(1,Hh) if col[y]!=colt[y-1]]
    print(f'   fill - true: min {int(D.min())} max {int(D.max())}; supersolution violations {viol}, negatives {neg}; axis column differs from true at rows {cold[:1]}..{cold[-1:]} ({len(cold)} rows), diff at row 1: {int(col[1]-colt[0])}')
    if D.max()>0:
        from scipy import ndimage
        ys,xs=np.nonzero(D>0); print(f'   support of fill - true: rows {ys.min()+1}..{ys.max()+1}, columns {xs.min()+1}..{xs.max()+1} (distance from axis up to {xc-1-xs.min()})')
        lab,nl=ndimage.label(D==D.max()); sizes=ndimage.sum(np.ones_like(D),lab,range(1,nl+1))
        k=int(np.argmin(sizes))+1; ys,xs=np.nonzero(lab==k)
        print(f'   top level set (= removable set, max excess {int(D.max())}): {nl} components; smallest has {int(sizes.min())} cells, rows {ys.min()+1}..{ys.max()+1}, columns {xs.min()+1}..{xs.max()+1}')
        for t in (1,2):
            ys,xs=np.nonzero(D>=t)
            if len(ys): print(f'   excess >= {t}: {len(ys)} cells, rows {ys.min()+1}..{ys.max()+1}, columns {xs.min()+1}..{xs.max()+1}')
    if os.environ.get('AXISFILL_QUICK')!='1':
        # locality of the refutation. A set A is removable from u (u - 1_A still >= 0 with Lap <= 1) iff every x in A has
        # u(x) >= 1 and slack(x) = 1 - Lap u(x) >= number of neighbours of x outside A. Removable sets are closed under union,
        # so the largest removable subset of a window is found by pruning. The left fill is least given the axis column, so any
        # removable set must cross the mirror line between columns W/2 and W/2 + 1. Scan square windows centred on that line.
        U=np.zeros((Hh+2,W+2),dtype=np.int64); U[:,:xc+1]=G[:,:xc+1]; U[:,xc+1:W+1]=G[:,1:W//2][:,::-1]
        U[0,1:W+1]=[g(x) for x in range(1,W+1)]
        assert (U[1:Hh,W//2]==U[1:Hh,W//2+1]).all()
        lapU=np.zeros_like(U); lapU[1:-1,1:-1]=U[:-2,1:-1]+U[2:,1:-1]+U[1:-1,:-2]+U[1:-1,2:]-4*U[1:-1,1:-1]
        slack=1-lapU
        def largest(y0,y1,x0,x1):
            A=np.zeros_like(U,dtype=bool); A[y0:y1,x0:x1]=True; A&=(U>=1); A[0,:]=False; A[:,0]=False; A[:,W+1:]=False
            while True:
                out=4-(np.roll(A,1,0).astype(int)+np.roll(A,-1,0)+np.roll(A,1,1)+np.roll(A,-1,1))
                bad=A&(slack<out)
                if not bad.any(): return int(A.sum())
                A&=~bad
        found=None
        for r in (2,4,8,16,32,64,128,192,256):
            for yc in range(1,Hh,max(1,r)):
                n=largest(max(1,yc-r),yc+r+1,max(1,W//2-r+1),min(W+1,W//2+r+1))
                if n: found=(r,yc,n); break
            if found: break
        print(f'   smallest scanned window holding a removable set: half-size {found[0]} at axis row {found[1]} (largest removable subset {found[2]} cells)' if found else '   no removable set in windows up to half-size 256')
    if os.environ.get('AXISFILL_PIECES')=='1':
        # Piece count of the candidate on its LARGEST removable set (pruning over the whole computed domain), against the
        # same count for v_inf on the same set. Proxy for "pieces": connected components of constant local Hessian
        # (dxx, dyy, dxy) of the function; ladder pieces are large components, Ford/Farey pieces (non-integer Hessian)
        # appear as periodic mosaics of small components, so components of area >= 8 are reported separately.
        from scipy import ndimage
        U=np.zeros((Hh+2,W+2),dtype=np.int64); U[:,:xc+1]=G[:,:xc+1]; U[:,xc+1:W+1]=G[:,1:W//2][:,::-1]
        U[0,1:W+1]=[g(x) for x in range(1,W+1)]
        V=np.zeros_like(U); V[0,1:W+1]=U[0,1:W+1]; m=min(c,Hh+1); V[1:m+1,1:W+1]=v[:m]
        lapU=np.zeros_like(U); lapU[1:-1,1:-1]=U[:-2,1:-1]+U[2:,1:-1]+U[1:-1,:-2]+U[1:-1,2:]-4*U[1:-1,1:-1]
        A=(U>=1); A[0,:]=False; A[:,0]=False; A[:,W+1:]=False; A[-1,:]=False; sl=1-lapU
        while True:
            out=4-(np.roll(A,1,0).astype(int)+np.roll(A,-1,0)+np.roll(A,1,1)+np.roll(A,-1,1))
            bad=A&(sl<out)
            if not bad.any(): break
            A&=~bad
        def hess(Z):
            H=np.zeros(Z.shape+(3,),dtype=np.int64)
            H[1:-1,1:-1,0]=Z[1:-1,:-2]+Z[1:-1,2:]-2*Z[1:-1,1:-1]; H[1:-1,1:-1,1]=Z[:-2,1:-1]+Z[2:,1:-1]-2*Z[1:-1,1:-1]
            H[1:-1,1:-1,2]=Z[2:,2:]-Z[2:,1:-1]-Z[1:-1,2:]+Z[1:-1,1:-1]
            return H
        def pieces(Z,mask):
            H=hess(Z); key=(H[...,0]+8)*10000+(H[...,1]+8)*100+(H[...,2]+50)
            n=0; big=0; bigarea=0
            for kv in np.unique(key[mask]):
                lab,nl=ndimage.label(mask&(key==kv)); n+=nl
                if nl:
                    sz=np.bincount(lab.ravel())[1:]; big+=int((sz>=8).sum()); bigarea+=int(sz[sz>=8].sum())
            return n,big,bigarea
        ys,xs=np.nonzero(A)
        if len(ys)==0: print('   largest removable set: empty (candidate is least)')
        else:
            print(f'   largest removable set: {int(A.sum())} cells, rows {ys.min()}..{ys.max()}, columns {xs.min()}..{xs.max()}, components {ndimage.label(A)[1]}')
            for name,Z in (('candidate',U),('v_inf',V)):
                n,big,ba=pieces(Z,A); print(f'   constant-Hessian components of {name} on it: {n} (area >= 8: {big}, covering {ba} cells)')
            n,big,ba=pieces(V,np.ones_like(A)&(V>0)); print(f'   for scale, v_inf on its whole support: {n} components (area >= 8: {big}, covering {ba})')
    if os.environ.get('AXISFILL_DUMP'):
        # full-strip arrays (rows 0..Hh+1, columns 0..W+1) of the candidate completion and of v_inf, for piececount.py
        U=np.zeros((Hh+2,W+2),dtype=np.int64); U[:,:xc+1]=G[:,:xc+1]; U[:,xc+1:W+1]=G[:,1:W//2][:,::-1]
        U[0,1:W+1]=[g(x) for x in range(1,W+1)]
        V=np.zeros_like(U); V[0,1:W+1]=U[0,1:W+1]; m=min(c,Hh+1); V[1:m+1,1:W+1]=v[:m]
        np.savez_compressed(os.path.join(os.environ['AXISFILL_DUMP'],f'cand_{W}_{b}_{yd}_{cp}.npz'),U=U,V=V)
