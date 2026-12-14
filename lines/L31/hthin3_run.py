"""L31: exact-fit re-test H_thin' with a fat-case control (PREREG_HTHIN.md, part 3).
Walks logs/hthin2_order.txt from position 10 on (1-based; positions 1..9 were used in part 2). Per width: v_inf by hs.c
`scale` from the certified W = 1000 seed; band h (bandtest.minh) for every yd = 0 candidate whose completion lies above
the truth; B_h = largest component of the largest removable set in rows [b - h, b + h]. For EVERY such case (thin and
fat): segment v_inf (piececount.segment, exact patch data kept, as axischeck.py) and test, for each patch meeting B_h,
whether its exact formula holds on every cell of B_h. "single-formula" = at least one patch does.
Stop: 8 independent thin widths (h <= 3; one per width), or 4 h of wall time.
usage: HTHIN_DIR=<dir with hs and v1000.bin> python3 lines/L31/hthin3_run.py"""
import os, sys, time, subprocess, tempfile
import numpy as np
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import bandtest, piececount as P
_src=open(os.path.join(here,'axischeck.py')).read(); _g={'__file__':os.path.join(here,'axischeck.py')}
exec(_src[:_src.index('# 1. the W = 1036 cells')],_g)        # function definitions only (segment_full, fits)
segment_full,fits=_g['segment_full'],_g['fits']
D=os.environ.get('HTHIN_DIR') or tempfile.mkdtemp()
hs=os.path.join(D,'hs')
if not os.path.exists(hs): subprocess.run(['gcc','-O3','-march=native','-o',hs,os.path.join(here,'../L16/hs.c'),'-lm'],check=True)
seed=os.path.join(D,'v1000.bin')
if not os.path.exists(seed):
    subprocess.run([hs,'scan','1','1000','0.75',os.path.join(D,'seed.tsv'),D],check=True,env=dict(os.environ,HS_DUMP='1000'),stdout=subprocess.DEVNULL)
T0=time.time()-float(os.environ.get('HTHIN_WALL_OFFSET','0')); WALL=4*3600; thin_widths=[]; tally={'thin':[0,0],'fat':[0,0]}   # [single-formula, not]
order=open(os.path.join(here,'logs','hthin2_order.txt')).read().split('\n')
for line in order[9:]:
    if not line.strip(): continue
    p=list(map(int,line.split())); W=p[0]; cands=[tuple(p[i:i+3]) for i in range(1,len(p),3)]
    f=os.path.join(D,f'v{W}.bin')
    if not os.path.exists(f):
        subprocess.run([hs,'scale','1000',seed,str(W),'0.75','60','0.002',os.path.join(D,f's{W}.tsv'),D],check=True,
                       env=dict(os.environ,HS_DUMP=str(W)),stdout=subprocess.DEVNULL)
    wd=tempfile.mkdtemp()
    subprocess.run([sys.executable,os.path.join(here,'axisfill.py'),str(W),f]+[str(t) for c in cands for t in c],check=True,
                   capture_output=True,env=dict(os.environ,AXISFILL_QUICK='1',AXISFILL_DUMP=wd))
    seg=None; thin_here=False
    for c in cands:
        z=np.load(os.path.join(wd,f'cand_{W}_{c[0]}_{c[1]}_{c[2]}.npz')); U,V=z['U'],z['V']; Dd=U-V
        if Dd.min()<0 or Dd.max()==0: print(f'W={W} {c}: not above the truth; skipped',flush=True); continue
        r=bandtest.minh(U,c[0],U.shape[0])
        if r is None: print(f'W={W} {c}: no band refutation found; skipped',flush=True); continue
        h=r[0]; A=np.zeros(U.shape,bool); A[max(1,c[0]-h):c[0]+h+1,:]=True; B=P.prune(U,A)
        lab,nb=P.ndimage.label(B); sz=np.bincount(lab.ravel()); sz[0]=0; B=lab==np.argmax(sz)
        if seg is None or seg[2]!=V.shape: seg=segment_full(V)+(V.shape,)
        ow,PAT=seg[0],seg[1]; ys,xs=np.nonzero(B); ids=ow[B]; met=[int(k) for k in np.unique(ids[ids>=0])]
        fit=[k for k in met if all(fits(V,PAT[k],ys,xs))]
        kind='thin' if h<=3 else 'fat'; one=bool(fit)
        tally[kind][0 if one else 1]+=1
        if kind=='thin': thin_here=True
        print(f'W={W} {c}: h = {h} ({kind}); B = {int(B.sum())} cells, rows {ys.min()}..{ys.max()}; patches meeting B {len(met)},'
              f' unsegmented cells {int((ids<0).sum())}; single formula fits all of B: {one}'+(f' (patch {fit[0]}, Hessian {tuple(str(t) for t in PAT[fit[0]][0])})' if fit else ''),flush=True)
    if thin_here: thin_widths.append(W)
    el=time.time()-T0
    print(f'   [wall {el/3600:.2f} h; thin widths {len(thin_widths)}: {thin_widths}; tally thin (fit, no) {tally["thin"]}, fat (fit, no) {tally["fat"]}]',flush=True)
    if len(thin_widths)>=8 or el>=WALL: break
print(f"STOP: thin widths {len(thin_widths)} {thin_widths}; wall {(time.time()-T0)/3600:.2f} h; "
      f"thin single-formula {tally['thin'][0]}, not {tally['thin'][1]}; fat single-formula {tally['fat'][0]}, not {tally['fat'][1]}; "
      + ('target reached' if len(thin_widths)>=8 else 'SHORT of the target 8'))
