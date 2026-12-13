"""L31: number of PIECES met by the refutation of a wrong top-step candidate (orchestrator item 3).
Segmentation: L29's exact patch segmentation (lines/L29/seg29.py on branch claude/line-L29-pieces, a wrapper around
lines/L15/segment.py), reproduced here without the quarter extension: a patch is a maximal 4-connected region where the
function equals F = Q_A + beta.x + gamma + p exactly (p periodic for the lattice of A), learnt at a seed in exact
rational arithmetic. Applied to v_inf and to the candidate completion u on the full strip (rows 0..c'+7).
Sets measured: (i) T = top level set {u - v = max} (a removable set [proved]), its component; (ii) the largest removable
set R of u (pruning, see axisfill.py). For each: cells, bounding box, and the number of distinct patches of v_inf and of
u meeting it, with the share of its cells in unsegmented (unowned) positions.
needs scikit-image (imported by lines/L15/segment.py: pip install scikit-image).
env PIECE_BAND=1 adds the band refutation set (bandtest.py) and the H_thin record; PIECE_NOR=1 skips R.
usage: python3 lines/L31/piececount.py W [vW.bin] b yd c' [b yd c' ...]   (runs axisfill.py with AXISFILL_DUMP)"""
import os, sys, subprocess, tempfile
import numpy as np
from scipy import ndimage
here=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(here,'../L15'))
import segment as S

def segment(U, R=12, w=9, minseed=40):
    Hn,Wn=U.shape
    P_=np.pad(U,1)
    dxx=(P_[1:-1,2:]-2*P_[1:-1,1:-1]+P_[1:-1,:-2]); dyy=(P_[2:,1:-1]-2*P_[1:-1,1:-1]+P_[:-2,1:-1])
    dxy=(P_[2:,2:]-P_[2:,1:-1]-P_[1:-1,2:]+P_[1:-1,1:-1])
    # same code as seg29 (second differences are small near the pieces; clip keeps the code injective there)
    cl=lambda z,lo,hi: np.clip(z,lo,hi).astype(np.int32)
    code=((cl(dxx,-8,55)+8)*64+(cl(dyy,-8,55)+8))*64+(cl(dxy,-32,31)+32)
    code[-1,:]=-1-np.arange(Wn); code[:,-1]=-10**6-np.arange(Hn)
    b1,b2,has2=S.lattice_scan(code,R,w)
    a,b,d=S.hnf(b1,b2)
    key=((a*1024+b)*1024+d).astype(np.int64); key[~has2]=0
    flat=np.flatnonzero(has2); kv=key.ravel()[flat]
    order=np.argsort(kv,kind='stable'); kv=kv[order]; flat=flat[order]
    starts=np.flatnonzero(np.r_[True,kv[1:]!=kv[:-1]]); ends=np.r_[starts[1:],len(kv)]
    keep=np.zeros(len(kv),bool)
    for s0,s1 in zip(starts,ends):
        if s1-s0>=minseed: keep[s0:s1]=True
    flat=flat[keep]; kv=kv[keep]
    ry,rx=np.divmod(flat,Wn)
    y1=np.minimum(ry+kv//1048576,Hn); x1=np.minimum(rx+kv%1024,Wn)
    bs=[]
    for x in (dxx,dyy,dxy):
        Sm=np.zeros((Hn+1,Wn+1),np.int64); Sm[1:,1:]=x.cumsum(0,dtype=np.int64).cumsum(1)
        bs.append(Sm[y1,x1]-Sm[ry,x1]-Sm[y1,rx]+Sm[ry,rx])
    h=((kv*1000003+bs[0])*1000003+bs[1])*1000003+bs[2]
    _,hid=np.unique(h,return_inverse=True)
    hsh=np.zeros((Hn,Wn),np.int64); hsh.ravel()[flat]=hid+1
    # 4-connected components of equal hash (scipy in place of skimage)
    lab=np.zeros((Hn,Wn),np.int64); nxt=0
    for hv in np.unique(hsh[hsh>0]):
        l,n=ndimage.label(hsh==hv); m=l>0; lab[m]=l[m]+nxt; nxt+=n
    sizes=np.bincount(lab.ravel()); sizes[0]=0
    objs=ndimage.find_objects(lab)
    seeds=[]
    for li in np.nonzero(sizes>=minseed)[0]:
        sl=objs[li-1]; ys,xs=np.nonzero(lab[sl]==li); j=len(ys)//2
        y0,x0=ys[j]+sl[0].start,xs[j]+sl[1].start; k=key[y0,x0]
        seeds.append((int(sizes[li]),int(y0),int(x0),int(k//1048576),int((k//1024)%1024),int(k%1024)))
    seeds.sort(reverse=True)
    owner=np.full((Hn,Wn),-1,np.int32); npat=0
    for (sz,y0,x0,ka,kb,kd) in seeds:
        if owner[y0,x0]>=0: continue
        if y0+ka+2>=Hn-1 or x0+kd+2>=Wn-1: continue
        try: A,beta,gamma,p=S.exact_data(U,y0,x0,ka,kb,kd)
        except (AssertionError,IndexError,ZeroDivisionError): continue
        g=S.grow(U,(y0,x0),A,beta,gamma,p,ka,kb,kd)
        if g is None: continue
        (r0,c0),cells,comp=g
        ys,xs=np.nonzero(cells); ys=ys+r0; xs=xs+c0
        free=owner[ys,xs]<0; owner[ys[free],xs[free]]=npat; npat+=1
    return owner,npat

def prune(U,A):
    lapU=np.zeros_like(U); lapU[1:-1,1:-1]=U[:-2,1:-1]+U[2:,1:-1]+U[1:-1,:-2]+U[1:-1,2:]-4*U[1:-1,1:-1]
    sl=1-lapU; A=A.copy(); A[0,:]=False; A[-1,:]=False; A[:,0]=False; A[:,-1]=False; A&=(U>=1)
    while True:
        out=4-(np.roll(A,1,0).astype(int)+np.roll(A,-1,0)+np.roll(A,1,1)+np.roll(A,-1,1))
        bad=A&(sl<out)
        if not bad.any(): return A
        A&=~bad

def describe(name,A,owners,W):
    ys,xs=np.nonzero(A)
    s=f'    {name}: {int(A.sum())} cells, rows {ys.min()}..{ys.max()}, columns {xs.min()}..{xs.max()} (scaled rows {ys.min()/W:.3f}..{ys.max()/W:.3f}, columns {xs.min()/W:.3f}..{xs.max()/W:.3f})'
    for on,(ow,npat) in owners.items():
        ids=ow[A]; met=np.unique(ids[ids>=0])
        cnt=np.bincount(ids[ids>=0]) if (ids>=0).any() else np.array([0])
        un=A&(ow<0); lab,nun=ndimage.label(un); usz=np.bincount(lab.ravel())[1:] if nun else np.array([0])
        s+=f'\n      patches of {on} meeting it: {len(met)} (of {npat} in the strip); patches with >= 1% of its cells: {int((cnt>=0.01*A.sum()).sum())}; unsegmented cells {int(un.sum())} in {nun} components (largest {int(usz.max())})'
    print(s)

if __name__=='__main__':
    W=int(sys.argv[1]); f=sys.argv[2] if sys.argv[2].endswith('.bin') else None; rest=sys.argv[3:] if f else sys.argv[2:]
    cands=[tuple(map(int,rest[i:i+3])) for i in range(0,len(rest),3)]
    wd=tempfile.mkdtemp()
    subprocess.run([sys.executable,os.path.join(here,'axisfill.py'),str(W)]+([f] if f else [])+rest,check=True,capture_output=True,
                   env=dict(os.environ,AXISFILL_QUICK='1',AXISFILL_DUMP=wd))
    segV=None
    for cand in cands:
        z=np.load(os.path.join(wd,f'cand_{W}_{cand[0]}_{cand[1]}_{cand[2]}.npz')); U,V=z['U'],z['V']
        D=U-V; print(f'W={W} candidate {cand}: max(u - v) = {int(D.max())}, min {int(D.min())}')
        if D.max()<=0 or D.min()<0: print('    not an above-truth candidate; skipped'); continue
        if segV is None or segV[2]!=V.shape:
            ow,n=segment(V); segV=(ow,n,V.shape)
        owners={'v_inf':(segV[0],segV[1])}
        if os.environ.get('PIECE_NOR')!='1': owU,nU=segment(U); owners['candidate u']=(owU,nU)
        top=(D==D.max()); lab,nl=ndimage.label(top)
        sz=np.bincount(lab.ravel()); sz[0]=0; T=lab==np.argmax(sz)
        Tr=prune(U,T)
        print(f'    top level set: {nl} component(s); largest component removable as a whole: {bool((Tr==T).all())}')
        describe('top level set component T',T,owners,W)
        if os.environ.get('PIECE_BAND')=='1':
            # band refutation B (bandtest.py): smallest h with a removable set in rows [b - h, b + h], b = candidate's b
            sys.path.insert(0,here); import bandtest
            r=bandtest.minh(U,cand[0],U.shape[0]); h=r[0]
            A=np.zeros(U.shape,bool); A[max(1,cand[0]-h):cand[0]+h+1,:]=True; B=prune(U,A)
            lab,nb=ndimage.label(B); sz=np.bincount(lab.ravel()); sz[0]=0; B1=lab==np.argmax(sz)
            print(f'    band h = {h}; band removable set: {int(B.sum())} cells in {nb} components')
            describe('largest component of the band removable set B',B1,{'v_inf':owners['v_inf']},W)
            ids=segV[0][B1]; ok=ids[ids>=0]
            one=(len(np.unique(ok))==1) and ((ids<0).mean()<0.1) if len(ok) else False
            print(f'    H_thin record: h = {h}, thin = {h<=3}, one-patch = {bool(one)}')
        if os.environ.get('PIECE_NOR')=='1': continue
        R=prune(U,U>=1)
        describe('largest removable set R',R,owners,W)
