"""L31: column-range prediction for thin events (PREREG_HTHIN.md part 5).
usage: HTHIN_DIR=<dir with hs and v1000.bin> python3 lines/L31/colpredict_run.py"""
import os, sys, time, subprocess, tempfile, json, gzip
import numpy as np
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import bandtest, piececount as P
_src=open(os.path.join(here,'axischeck.py')).read(); _g={'__file__':os.path.join(here,'axischeck.py')}
exec(_src[:_src.index('# 1. the W = 1036 cells')],_g); segment_full=_g['segment_full']
Fe={}
for l in gzip.open(os.path.join(here,'data','feats.jsonl.gz'),'rt'):
    d=json.loads(l); Fe[d['W']]=d
D=os.environ.get('HTHIN_DIR') or tempfile.mkdtemp()
hs=os.path.join(D,'hs'); seed=os.path.join(D,'v1000.bin')
if not os.path.exists(hs): subprocess.run(['gcc','-O3','-march=native','-o',hs,os.path.join(here,'../L16/hs.c'),'-lm'],check=True)
if not os.path.exists(seed):
    subprocess.run([hs,'scan','1','1000','0.75',os.path.join(D,'seed.tsv'),D],check=True,env=dict(os.environ,HS_DUMP='1000'),stdout=subprocess.DEVNULL)
T0=time.time(); thin=[]; score=[0,0]
for line in open(os.path.join(here,'logs','hthin2_order.txt')).read().split('\n')[42:]:
    if not line.strip(): continue
    p=list(map(int,line.split())); W=p[0]; cands=[tuple(p[i:i+3]) for i in range(1,len(p),3)]
    f=os.path.join(D,f'v{W}.bin')
    if not os.path.exists(f):
        subprocess.run([hs,'scale','1000',seed,str(W),'0.75','60','0.002',os.path.join(D,f's{W}.tsv'),D],check=True,
                       env=dict(os.environ,HS_DUMP=str(W)),stdout=subprocess.DEVNULL)
    wd=tempfile.mkdtemp()
    subprocess.run([sys.executable,os.path.join(here,'axisfill.py'),str(W),f]+[str(t) for c in cands for t in c],check=True,
                   capture_output=True,env=dict(os.environ,AXISFILL_QUICK='1',AXISFILL_DUMP=wd))
    here_thin=False; seg=None
    for c in cands:
        z=np.load(os.path.join(wd,f'cand_{W}_{c[0]}_{c[1]}_{c[2]}.npz')); U,V=z['U'],z['V']; Dd=U-V
        if Dd.min()<0 or Dd.max()==0: print(f'W={W} {c}: not above the truth; skipped',flush=True); continue
        r=bandtest.minh(U,c[0],U.shape[0])
        if r is None: print(f'W={W} {c}: no band refutation; skipped',flush=True); continue
        h=r[0]
        if h>3: print(f'W={W} {c}: h = {h} (fat)',flush=True); continue
        A=np.zeros(U.shape,bool); A[max(1,c[0]-h):c[0]+h+1,:]=True; B=P.prune(U,A)
        lab,nb=P.ndimage.label(B); sz=np.bincount(lab.ravel()); sz[0]=0; B=lab==np.argmax(sz)
        ys,xs=np.nonzero(B); bc=(int(xs.min()),int(xs.max()))
        if seg is None or seg[2]!=V.shape: seg=segment_full(V)+(V.shape,)
        ow,PAT=seg[0],seg[1]; tb=Fe[W]['b']; xc=W//2+1; k=int(ow[tb,xc])
        ok_c=(c[0]==tb-1 and c[1]==0)
        if k<0 or tuple(PAT[k][0])!=(-1,2,0):
            pred=None
        else:
            rng=[]
            for y in (tb,tb+1):
                xx=np.nonzero(ow[y]==k)[0]
                # contiguous run of that patch containing the axis column
                run=[x for x in range(xc,-1,-1) if ow[y,x]==k]; lo=min(run) if run else None
                run2=[x for x in range(xc,ow.shape[1]) if ow[y,x]==k]; hi=max(run2) if run2 else None
                rng.append((lo,hi))
            pred=(max(r_[0] for r_ in rng),min(r_[1] for r_ in rng)) if all(r_[0] is not None for r_ in rng) else None
        hit=(pred==bc)
        score[0 if hit else 1]+=1; here_thin=True
        print(f'W={W} {c}: h = {h} (thin); candidate is (b_true - 1, 0): {ok_c}; B rows {ys.min()}..{ys.max()}, columns {bc};'
              f' predicted central-Y0 columns {pred}; patch at (b_true, xc): {k} {tuple(str(t) for t in PAT[k][0]) if k>=0 else None}; MATCH {hit}',flush=True)
    if here_thin: thin.append(W)
    el=time.time()-T0
    print(f'   [wall {el/3600:.2f} h; thin widths {len(thin)}: {thin}; matches {score[0]}, mismatches {score[1]}]',flush=True)
    if len(thin)>=3 or el>=4*3600: break
print(f'STOP: thin widths {len(thin)} {thin}; matches {score[0]}, mismatches {score[1]}; wall {(time.time()-T0)/3600:.2f} h; '+('target reached' if len(thin)>=3 else 'SHORT of the target 3'))
