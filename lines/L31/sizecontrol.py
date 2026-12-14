"""L31: size-matched control for H_thin' (PREREG_HTHIN.md part 4). See the pre-registration for the window rule.
usage: HTHIN_DIR=<dir with v<W>.bin> python3 lines/L31/sizecontrol.py"""
import os, sys, subprocess, tempfile
import numpy as np
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import bandtest, piececount as P
_src=open(os.path.join(here,'axischeck.py')).read(); _g={'__file__':os.path.join(here,'axischeck.py')}
exec(_src[:_src.index('# 1. the W = 1036 cells')],_g); segment_full,fits=_g['segment_full'],_g['fits']
D=os.environ.get('HTHIN_DIR','')
tot=[0,0]
for W,c in ((1716,(323,0,1169)),(1892,(356,0,1289)),(1930,(363,0,1315))):
    f=os.path.join(D,f'v{W}.bin'); wd=tempfile.mkdtemp()
    if not os.path.exists(f):
        hs=os.path.join(wd,'hs'); subprocess.run(['gcc','-O3','-march=native','-o',hs,os.path.join(here,'../L16/hs.c'),'-lm'],check=True)
        subprocess.run([hs,'scan','1',str(W),'0.75',os.path.join(wd,'s.tsv'),wd],check=True,env=dict(os.environ,HS_DUMP=str(W)),stdout=subprocess.DEVNULL); f=os.path.join(wd,f'v{W}.bin')
    subprocess.run([sys.executable,os.path.join(here,'axisfill.py'),str(W),f]+[str(t) for t in c],check=True,capture_output=True,
                   env=dict(os.environ,AXISFILL_QUICK='1',AXISFILL_DUMP=wd))
    z=np.load(os.path.join(wd,f'cand_{W}_{c[0]}_{c[1]}_{c[2]}.npz')); U,V=z['U'],z['V']
    h=bandtest.minh(U,c[0],U.shape[0])[0]
    A=np.zeros(U.shape,bool); A[max(1,c[0]-h):c[0]+h+1,:]=True; B=P.prune(U,A)
    lab,nb=P.ndimage.label(B); sz=np.bincount(lab.ravel()); sz[0]=0; B=lab==np.argmax(sz)
    ow,PAT=segment_full(V); ys,xs=np.nonzero(B); x0,x1=xs.min(),xs.max(); wdt=x1-x0+1
    def test(yy,xx):
        ids=ow[yy,xx]; met=[int(k) for k in np.unique(ids[ids>=0])]
        fit=[k for k in met if all(fits(V,PAT[k],yy,xx))]
        return met,fit,int((ids<0).sum())
    met,fit,un=test(ys,xs)
    print(f'W={W} {c}: h = {h}; B = {len(ys)} cells, rows {ys.min()}..{ys.max()}, columns {x0}..{x1}; single formula: {bool(fit)}'
          +(f' (Hessian {tuple(str(t) for t in PAT[fit[0]][0])})' if fit else ''))
    n=[0,0]
    for sgn in (-1,1):
        k=1
        while True:
            s=sgn*k*wdt; xx=xs+s
            if xx.min()<1 or xx.max()>W: break
            met,fit,un=test(ys,xx); one=bool(fit); n[0 if one else 1]+=1
            hs_=sorted(set(tuple(str(t) for t in PAT[m][0]) for m in met))
            print(f'  window s = {s:+d} (columns {xx.min()}..{xx.max()}): patches {len(met)} {hs_}, unsegmented {un}; single formula: {one}')
            k+=1
    print(f'  W={W}: windows single-formula {n[0]} / {sum(n)}')
    tot[0]+=n[0]; tot[1]+=n[1]
print(f'OVERALL: windows single-formula {tot[0]} / {sum(tot)} ({100*tot[0]/max(1,sum(tot)):.0f}%)')
