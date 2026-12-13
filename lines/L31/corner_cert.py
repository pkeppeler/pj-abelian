"""L31 certificate: no cell-level discrete self-similarity of the corner configuration at ratio ~lambda.
For W0 = 1000 and every W' in [450, 700] (which contains round(lambda W0) = 520 with a wide margin) compute
r(W0, W') = largest r such that Lap v_inf(W0) = Lap v_inf(W') on the corner square {1..r} x {1..r}
(Lap v is the sandpile configuration minus 2; adding a harmonic integer function such as xy or a x does not change it,
so this tests every renormalisation of the form v_W' = v_W0 + (affine) + k*x*y on that square).
Also r(W0, W0 + j) for j = 1..12, for contrast. Exact integer computation from hs.c's certified v_inf.
usage: python3 lines/L31/corner_cert.py [workdir]      (about 3-4 min)"""
import subprocess, sys, os, numpy as np, tempfile
here=os.path.dirname(os.path.abspath(__file__))
wd=sys.argv[1] if len(sys.argv)>1 else tempfile.mkdtemp()
os.makedirs(wd,exist_ok=True)
hs=os.path.join(wd,'hs')
subprocess.run(['gcc','-O3','-march=native','-o',hs,os.path.join(here,'../L16/hs.c'),'-lm'],check=True)
W0=1000; Ws=list(range(450,701))+list(range(W0,W0+13))
env=dict(os.environ,HS_DUMP=','.join(map(str,Ws)))
subprocess.run([hs,'scan','1',str(W0+12),'0.75',os.path.join(wd,'scan.tsv'),wd],check=True,env=env,stdout=subprocess.DEVNULL)
R=160
def cfg(W):
    v=np.fromfile(os.path.join(wd,f'v{W}.bin'),dtype=np.int32); c=v.size//W; v=v.reshape(c,W).astype(np.int64)
    V=np.zeros((c+2,W+2),dtype=np.int64); V[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; V[1:c+1,1:W+1]=v
    S=V[:-2,1:-1]+V[2:,1:-1]+V[1:-1,:-2]+V[1:-1,2:]-4*V[1:-1,1:-1]
    return S[:R,:R]
def radius(A,B):
    r=0
    while r<R and (A[r,:r+1]==B[r,:r+1]).all() and (A[:r+1,r]==B[:r+1,r]).all(): r+=1
    return r
A=cfg(W0)
res=[(radius(A,cfg(W)),W) for W in range(450,701)]
best=max(res); arg=[W for r,W in res if r==best[0]]
print(f"W0={W0}: max over W' in [450,700] of r(W0,W') = {best[0]} (attained at W' = {arg}); round(lambda*W0) = 520")
r_at=dict((W,r) for r,W in res); print('  r at W\' = 515..525:', [r_at[W] for W in range(515,526)])
print('  contrast r(W0, W0+j), j=1..12:', [radius(A,cfg(W0+j)) for j in range(1,13)])
# explicit mismatch witness for the best W'
W=arg[0]; B=cfg(W); r=best[0]
bad=[(y+1,x+1) for y in range(r+1) for x in range(r+1) if A[y,x]!=B[y,x]]
print(f'  witness: first mismatches (y,x) inside the square of side {r+1}:', bad[:4], 'values', [(int(A[y-1,x-1]),int(B[y-1,x-1])) for y,x in bad[:4]])
