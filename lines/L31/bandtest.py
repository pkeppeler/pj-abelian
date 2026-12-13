"""L31: is the top-step refutation local in height? (orchestrator item 2)
For each wrong top_step survivor whose completion u passes (a supersolution above v_inf), find the smallest h such that
the band of rows [b - h, b + h] (b = the candidate's own b, so no knowledge of the truth is used; all columns) contains a
nonempty removable set of u. Removable sets inside a band: largest one by pruning (axisfill.py), restricted to the band.
Truth control: the true completion v_inf has no removable set in any band [proved: v_inf is least], checked at h = hmax.
usage: python3 lines/L31/bandtest.py W [vW.bin] b yd c' [...]      (explicit cases)
       python3 lines/L31/bandtest.py --table Wmin Wmax             (even W with above-truth survivors, extracted Y0;
                                                                    v_inf computed per W with hs.c, slow beyond ~800)"""
import os, sys, subprocess, tempfile, json, gzip
import numpy as np
here=os.path.dirname(os.path.abspath(__file__))
def prune(U,A):
    lapU=np.zeros_like(U); lapU[1:-1,1:-1]=U[:-2,1:-1]+U[2:,1:-1]+U[1:-1,:-2]+U[1:-1,2:]-4*U[1:-1,1:-1]
    sl=1-lapU; A=A.copy(); A[0,:]=False; A[-1,:]=False; A[:,0]=False; A[:,-1]=False; A&=(U>=1)
    while True:
        out=4-(np.roll(A,1,0).astype(int)+np.roll(A,-1,0)+np.roll(A,1,1)+np.roll(A,-1,1))
        bad=A&(sl<out)
        if not bad.any(): return A
        A&=~bad
def minh(U,b,hmax):
    def ok(h):
        A=np.zeros(U.shape,bool); A[max(1,b-h):b+h+1,:]=True; return prune(U,A).any()
    if not ok(hmax): return None
    lo,hi=-1,hmax          # removable sets are closed under union, so ok(h) is monotone in h: bisect
    while hi-lo>1:
        m=(lo+hi)//2
        if ok(m): hi=m
        else: lo=m
    A=np.zeros(U.shape,bool); A[max(1,b-hi):b+hi+1,:]=True; R=prune(U,A); ys,xs=np.nonzero(R)
    return hi,int(R.sum()),(int(ys.min()),int(ys.max()),int(xs.min()),int(xs.max()))
def run(W,f,cands,truth=None):
    wd=tempfile.mkdtemp(); args=[str(W)]+([f] if f else [])+[str(t) for x in cands for t in x]
    subprocess.run([sys.executable,os.path.join(here,'axisfill.py')]+args,check=True,capture_output=True,
                   env=dict(os.environ,AXISFILL_QUICK='1',AXISFILL_DUMP=wd))
    res=[]
    for cand in cands:
        z=np.load(os.path.join(wd,f'cand_{W}_{cand[0]}_{cand[1]}_{cand[2]}.npz')); U,V=z['U'],z['V']; D=U-V
        if (D==0).all():
            ctrl=prune(U,np.ones(U.shape,bool)).any(); print(f'W={W} {cand}: truth; removable set anywhere: {ctrl}'); continue
        if D.min()<0: print(f'W={W} {cand}: below the truth (fails on the axis); not a band case'); continue
        r=minh(U,cand[0],U.shape[0])
        print(f'W={W} {cand}: above the truth, max excess {int(D.max())}; smallest band half-height h = {r[0] if r else None}'
              +(f' (removable set {r[1]} cells, rows {r[2][0]}..{r[2][1]}, columns {r[2][2]}..{r[2][3]}; h/W {r[0]/W:.4f}, h/log2 W {r[0]/np.log2(W):.2f})' if r else ''),flush=True)
        res.append((W,cand,r))
    return res
if __name__=='__main__':
    a=sys.argv[1:]
    if a and a[0]=='--table':
        Wmin,Wmax=int(a[1]),int(a[2]); sys.argv=[sys.argv[0]]
        g={'SUMID':True,'CHAIN':False}; exec(open(os.path.join(here,'top_step.py')).read().split("args=[a for")[0],g)
        for l in gzip.open(os.path.join(here,'data','feats.jsonl.gz'),'rt'):
            d=json.loads(l); W=d['W']
            if W%2 or not Wmin<=W<=Wmax: continue
            s=g['run'](d)
            if not s or len(s)<2: continue
            run(W,None,s)
    else:
        W=int(a[0]); f=a[1] if a[1].endswith('.bin') else None; r=a[2:] if f else a[1:]
        run(W,f,[tuple(map(int,r[i:i+3])) for i in range(0,len(r),3)])
