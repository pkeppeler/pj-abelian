"""L31: off-axis n_j comparison of u (least fill of the candidate (b-1, 0, c')) and v_inf, thin vs fat;
and v's Y/P transition row at the ends of B (exploratory, no prediction).
usage: HTHIN_DIR=<dir with v<W>.bin> python3 lines/L31/offaxis_nj.py   (run from the repo root; about 10 min)"""
import os,sys,subprocess,tempfile,gzip,json,numpy as np
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here); HD=os.environ.get('HTHIN_DIR','')
F={json.loads(l)['W']:json.loads(l) for l in gzip.open('data/feats.jsonl.gz','rt')}
s=lambda L:''.join(str(t) if t>=0 else '-' for t in L)
print('1. dyy (= n_j) of v and u on rows b-3..b+14 at columns xc-k (digit per row; - means negative)')
for W,cand,kind in ((1716,(323,0,1169),'thin'),(2254,(424,0,1536),'thin'),(1268,(238,0,864),'fat')):
    wd=tempfile.mkdtemp()
    subprocess.run([sys.executable,'axisfill.py',str(W),os.path.join(HD,f'v{W}.bin')]+[str(t) for t in cand],check=True,capture_output=True,env=dict(os.environ,AXISFILL_QUICK='1',AXISFILL_DUMP=wd))
    z=np.load(f'{wd}/cand_{W}_{cand[0]}_{cand[1]}_{cand[2]}.npz'); U,V=z['U'].astype(np.int64),z['V'].astype(np.int64); xc=W//2+1; b=F[W]['b']
    print(f'W={W} ({kind}) candidate {cand}, b={b}')
    for k in (0,1,5,20,60,100):
        x=xc-k; dv=[int(V[y-1,x]-2*V[y,x]+V[y+1,x]) for y in range(b-3,b+15)]; du=[int(U[y-1,x]-2*U[y,x]+U[y+1,x]) for y in range(b-3,b+15)]
        D=U[:,x]-V[:,x]; top=np.nonzero(D==D.max())[0]
        print(f'  xc-{k:3d}: dyy v {s(dv)}  dyy u {s(du)}  rows with u-v = column max: {top[0]}..{top[-1]}')
print('2. v only: r(k) - b, r(k) = first row >= b with dyy v < 2 at column xc-k; value at B\'s end column')
B={2254:(1015,1240),2448:(1087,1362)}   # the two widths whose B columns are logged (logs/colpredict.log)
for W,(x0,x1) in B.items():
    v=np.fromfile(os.path.join(HD,f'v{W}.bin'),dtype=np.int32).reshape(-1,W).astype(np.int64)
    V=np.zeros((v.shape[0]+2,W+2),np.int64); V[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; V[1:v.shape[0]+1,1:W+1]=v
    b=F[W]['b']; xc=W//2+1
    def r(x): return next(y for y in range(b,b+400) if V[y-1,x]-2*V[y,x]+V[y+1,x]<2)-b
    print(f'  W={W}: b={b}, B columns {x0}..{x1} (xc={xc}); r-b at x0: {r(x0)}, at x0-1: {r(x0-1)}; half-width/b = {(x1-x0+1)/2/b:.3f}')
