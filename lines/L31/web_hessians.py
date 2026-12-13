"""L31: exact average Hessians of the periodic web pieces between the ladder pieces (left half, rows < 0.45 W).
Recomputes the certified v_inf with lines/L16/hs.c (scan 1..W, about 2.5 min for W = 1000), then samples 4000 lattice
points (fixed seed). At each non-uniform sample it finds two independent periods of the sandpile configuration valid
on the 17x17 neighbourhood (period vectors of length <= 12) and averages (dxx v, dyy v, dxy v) exactly over a
det x det box, which is a union of fundamental domains. Boxes that cross a piece boundary give stray values with
rare counts; the families reported in RECURSION.md sec. 2.5 are the frequent ones.
usage: python3 lines/L31/web_hessians.py [W=1000] [workdir]"""
import sys, os, subprocess, tempfile, numpy as np
from fractions import Fraction as Fr
from collections import Counter
here=os.path.dirname(os.path.abspath(__file__))
W=int(sys.argv[1]) if len(sys.argv)>1 else 1000
wd=sys.argv[2] if len(sys.argv)>2 else tempfile.mkdtemp(); os.makedirs(wd,exist_ok=True)
hs=os.path.join(wd,'hs'); subprocess.run(['gcc','-O3','-march=native','-o',hs,os.path.join(here,'../L16/hs.c'),'-lm'],check=True)
if not os.path.exists(os.path.join(wd,f'v{W}.bin')):
    subprocess.run([hs,'scan','1',str(W),'0.75',os.path.join(wd,'scan.tsv'),wd],check=True,env=dict(os.environ,HS_DUMP=str(W)),stdout=subprocess.DEVNULL)
v=np.fromfile(os.path.join(wd,f'v{W}.bin'),dtype=np.int32); c=v.size//W; v=v.reshape(c,W).astype(np.int64)
V=np.zeros((c+3,W+2),dtype=np.int64); V[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; V[1:c+1,1:W+1]=v
S=V[:-2,1:-1]+V[2:,1:-1]+V[1:-1,:-2]+V[1:-1,2:]-4*V[1:-1,1:-1]
dxx=V[1:-1,:-2]+V[1:-1,2:]-2*V[1:-1,1:-1]; dyy=V[:-2,1:-1]+V[2:,1:-1]-2*V[1:-1,1:-1]
dxy=np.zeros_like(dxx); dxy[:-1,:]=V[2:-1,2:]-V[2:-1,1:-1]-V[1:-2,2:]+V[1:-2,1:-1]
vecs=sorted([(px,py) for py in range(0,13) for px in range(-12,13) if (py>0 or px>0) and px*px+py*py<=150],key=lambda t:t[0]**2+t[1]**2)
R=8; res=Counter(); ex={}
sel=[(y,x) for y in range(R+13,min(c,int(0.45*W))-R-13) for x in range(R+13,W//2-R-13)]
rng=np.random.default_rng(1)
for i in rng.choice(len(sel),4000,replace=False):
    y,x=sel[i]; blk=S[y-R:y+R+1,x-R:x+R+1]
    if (blk==blk[0,0]).all(): res['uniform (ladder piece interior)']+=1; continue
    per=[]
    for (px,py) in vecs:
        if (S[y-R+py:y+R+1+py,x-R+px:x+R+1+px]==blk).all() and (not per or per[0][0]*py-per[0][1]*px!=0):
            per.append((px,py))
            if len(per)==2: break
    if len(per)<2: res['no two periods of length <= 12']+=1; continue
    (ax,ay),(bx,by)=per; det=abs(ax*by-ay*bx); box=(slice(y,y+det),slice(x,x+det))
    key=(Fr(int(dxx[box].sum()),det*det),Fr(int(dyy[box].sum()),det*det),Fr(int(dxy[box].sum()),det*det),det)
    res[key]+=1; ex.setdefault(key,(x+1,y+1))
print(f'W={W}, c={c}: 4000 samples in rows < 0.45W, left half')
for k,n in res.most_common(16):
    if isinstance(k,str): print(f'  {k}: {n}'); continue
    hx,hy,hxy,det=k
    print(f'  Hessian (dxx,dyy,dxy) = ({hx}, {hy}, {hxy})  trace {hx+hy}  covolume {det}  samples {n}  e.g. (x,y)={ex[k]}')
