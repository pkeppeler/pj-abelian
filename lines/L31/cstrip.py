"""L31: sideways locality of c (cstrip.c does the exact least-action fill).
Region: the strip x in [xc - r, xc + r] (or [xc - r, W] clipped), rows 1..c+6, of the half-strip of width W.
Frame data: row 0 = g (true), rows below c+6 = 0, side columns = true v_inf + delta on rows 1..YL-1 (above P0's top on the centre column; argv[4] overrides) where v_inf > 0 (delta = -2, -1, +1, +2; kept >= 0), and 0 where v_inf = 0.
The fill is the least v >= 0 with Lap v <= 1 inside, exact (topple + burning peel; initial guess = true v - 3, clipped).
c_fill = last row with v != 0 on the centre column. Reports, per r, whether c_fill = c for every delta.
usage: gcc -O2 -o lines/L31/cstrip lines/L31/cstrip.c; python3 lines/L31/cstrip.py W path/to/vW.bin [cstrip binary] [YL]"""
import numpy as np, sys, subprocess, os, struct
W=int(sys.argv[1]); f=sys.argv[2]; exe=sys.argv[3] if len(sys.argv)>3 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'cstrip')
v=np.fromfile(f,dtype=np.int32); c=v.size//W; v=v.reshape(c,W).astype(np.int64)
Hh=c+7; V=np.zeros((Hh+1,W+2),dtype=np.int64); V[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; V[1:c+1,1:W+1]=v
xc=W//2+1
T=lambda n:n*(n+1)//2
YL=int(min(y for y in range(1,c+1) if V[y,xc]==T(c+1-y)))   # top row of P0 on the centre column
YL=int(sys.argv[4]) if len(sys.argv)>4 else YL
def fill(r,delta):
    x0=max(1,xc-r); x1=min(W,xc+r)
    B=V[0:Hh+1, x0-1:x1+2].copy()            # rows 0..Hh, cols x0-1..x1+1
    side=[0,-1]
    for j in side:
        if (x0-1+ (0 if j==0 else B.shape[1]-1)) not in (0,W+1):
            col=B[1:YL,j]; B[1:YL,j]=np.where(col>0,np.maximum(col+delta,0),0)
    B[1:Hh,1:-1]=np.maximum(B[1:Hh,1:-1]-3,0)
    Hd=Hh-1; Wd=B.shape[1]-2
    inp=struct.pack('ii',Wd,Hd)+B.astype(np.int64).tobytes()
    out=subprocess.run([exe],input=inp,capture_output=True,check=True).stdout
    S=np.frombuffer(out,dtype=np.int64).reshape(Hd,Wd)
    col=S[:,xc-x0]; nz=np.nonzero(col)[0]
    return int(nz.max()+1) if len(nz) else 0
print(f'W={W} c={c}; side perturbation only on rows 1..{YL-1} (above P0 on the centre column)')
for r in (8,16,32,64,96,128,192,256,384,W//2):
    cs={d:fill(r,d) for d in (-2,-1,1,2)}
    print(f'  r={r} ({r/(W+1):.3f} L): c_fill by side delta {cs}  -> {"c fixed" if all(x==c for x in cs.values()) else "c NOT fixed"}')
