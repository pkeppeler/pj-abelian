"""WINDOW.md sec. 5: the fold barrier for W -> W+1, exact integer check.
w(x, y) = max(v_W(x, y-1), v_W(x-1, y-1)) (v_W shifted down one row with its centre column duplicated), row 0 := g_{W+1},
sides 0. If Lap w <= 1 everywhere, w is admissible for W+1, so v_{W+1} <= w and c(W+1) <= c(W) + 1.
usage: python3 fold_check.py DUMPDIR W1 W2   (dumps v<W>.bin from hs.c; no args: computes W = 3..150 itself)
"""
import numpy as np, sys, os, subprocess, tempfile
if len(sys.argv) > 3:
    D = sys.argv[1]; Wr = range(int(sys.argv[2]), int(sys.argv[3]))
else:
    here = os.path.dirname(os.path.abspath(__file__)); D = tempfile.mkdtemp(prefix='l30f_')
    subprocess.run(['gcc', '-O2', '-o', D + '/hs', here + '/../L16/hs.c', '-lm'], check=True)
    subprocess.run([D + '/hs', 'scan', '3', '150', '0.75', D + '/o.tsv', D], check=True, capture_output=True,
                   env=dict(os.environ, HS_DUMP='all'))
    Wr = range(3, 150)
def ld(W):
    a=np.fromfile(f'{D}/v{W}.bin',dtype=np.int32); c=a.size//W; return a.reshape(c,W).astype(np.int64)
def full(W,H):
    v=ld(W); c=v.shape[0]; F=np.zeros((H+2,W+2),dtype=np.int64); F[1:c+1,1:W+1]=v
    F[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; return F
nbad=0; locs={}
for W in Wr:
    Wn=W+1; c=ld(W).shape[0]; H=c+3
    F=full(W,H)
    A=np.zeros((H+2,Wn+2),dtype=np.int64); B=np.zeros_like(A)
    A[1:H+2,0:W+2]=F[0:H+1,:]; B[1:H+2,1:W+3]=F[0:H+1,:]
    w=np.maximum(A,B)
    w[0,:]=0; w[0,1:Wn+1]=[x*(Wn+1-x) for x in range(1,Wn+1)]; w[:,0]=0; w[:,Wn+1]=0
    lap=w[0:H,1:Wn+1]+w[2:H+2,1:Wn+1]+w[1:H+1,0:Wn]+w[1:H+1,2:Wn+2]-4*w[1:H+1,1:Wn+1]
    bad=[(int(y)+1,int(x)+1,int(lap[y,x])) for y,x in zip(*np.nonzero(lap>1))]
    if bad: nbad+=1; locs[W]=bad
print(f'W={Wr.start}..{Wr.stop-1}: fold barrier fails Lap<=1 at {nbad} widths; odd W failing: {[k for k in locs if k % 2]}')
print('every failure is on the centre column x = W/2+1 with Lap = 2 (even W):',
      all(k % 2 == 0 and all(x == k // 2 + 1 and l == 2 for _, x, l in locs[k]) for k in locs))
