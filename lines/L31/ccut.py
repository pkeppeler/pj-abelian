"""L31: vertical locality of c. Region = full width (columns 1..W, walls = 0), rows y_cut+1 .. c+6, with Dirichlet data:
row y_cut = true v_inf + delta where v_inf > 0 (delta in {-2,-1,+1,+2}), zero below. Exact least-action fill (cstrip.c).
c_fill = last row with v != 0 on the centre column. Reports, per y_cut, the c_fill values. Since P0 = T(c+1-y) is
x-independent, a cut inside P0 carries c directly; the question is how far above P0 the cut can sit.
usage: gcc -O2 -o lines/L31/cstrip lines/L31/cstrip.c; python3 lines/L31/ccut.py W path/to/vW.bin [cstrip binary]"""
import numpy as np, sys, subprocess, os, struct
W=int(sys.argv[1]); f=sys.argv[2]; exe=sys.argv[3] if len(sys.argv)>3 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'cstrip')
v=np.fromfile(f,dtype=np.int32); c=v.size//W; v=v.reshape(c,W).astype(np.int64)
Hh=c+7; V=np.zeros((Hh+1,W+2),dtype=np.int64); V[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; V[1:c+1,1:W+1]=v
xc=W//2+1; T=lambda n:n*(n+1)//2
p0top=int(min(y for y in range(1,c+1) if V[y,xc]==T(c+1-y)))
def fill(ycut,delta):
    B=V[ycut:Hh+1,:].copy()
    B[0,1:W+1]=np.where(B[0,1:W+1]>0,np.maximum(B[0,1:W+1]+delta,0),0)
    B[1:-1,1:-1]=np.maximum(B[1:-1,1:-1]-3,0)
    Hd=B.shape[0]-2; Wd=W
    out=subprocess.run([exe],input=struct.pack('ii',Wd,Hd)+B.astype(np.int64).tobytes(),capture_output=True,check=True).stdout
    S=np.frombuffer(out,dtype=np.int64).reshape(Hd,Wd); col=S[:,xc-1]; nz=np.nonzero(col)[0]
    return int(ycut+1+nz.max()) if len(nz) else ycut
print(f'W={W} c={c}; P0 top on the centre column = row {p0top}; beta L = {0.188939*(W+1):.0f}')
for ycut in sorted(set([c-20,c-60,p0top+40,p0top,p0top-20,p0top-60,int(0.12*(W+1)),int(0.06*(W+1)),1])):
    if ycut<1 or ycut>=c: continue
    cs={d:fill(ycut,d) for d in (-2,-1,1,2)}
    print(f'  y_cut={ycut} ({ycut/(W+1):.3f} L): c_fill {cs} -> {"c fixed" if all(x==c for x in cs.values()) else "c moves"}')
