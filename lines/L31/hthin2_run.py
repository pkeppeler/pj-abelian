"""L31: stronger H_thin test (PREREG_HTHIN.md, part 2). Walks logs/hthin2_order.txt in order; per width:
v_inf by hs.c `scale` from the certified W = 1000 seed (timed: this is the budgeted hs.c time), then the band test
(bandtest.minh) for each yd = 0 candidate; a thin case (h <= 3) is then segmented (piececount.py, PIECE_BAND=1) for the
one-patch verdict. Stops at 5 independent thin events (one per width) or when hs.c time reaches 4 h.
usage: HTHIN_DIR=<dir with hs and v1000.bin> python3 lines/L31/hthin2_run.py"""
import os, sys, time, subprocess, tempfile, re
import numpy as np
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import bandtest
D=os.environ.get('HTHIN_DIR') or tempfile.mkdtemp()
hs=os.path.join(D,'hs')
if not os.path.exists(hs): subprocess.run(['gcc','-O3','-march=native','-o',hs,os.path.join(here,'../L16/hs.c'),'-lm'],check=True)
seed=os.path.join(D,'v1000.bin')
if not os.path.exists(seed):
    subprocess.run([hs,'scan','1','1000','0.75',os.path.join(D,'seed.tsv'),D],check=True,env=dict(os.environ,HS_DUMP='1000'),stdout=subprocess.DEVNULL)
BUDGET=4*3600; used=0.0; events=[]
for line in open(os.path.join(here,'logs','hthin2_order.txt')):
    p=list(map(int,line.split())); W=p[0]; cands=[tuple(p[i:i+3]) for i in range(1,len(p),3)]
    f=os.path.join(D,f'v{W}.bin')
    t0=time.time()
    if not os.path.exists(f):
        subprocess.run([hs,'scale','1000',seed,str(W),'0.75','60','0.002',os.path.join(D,f's{W}.tsv'),D],check=True,
                       env=dict(os.environ,HS_DUMP=str(W)),stdout=subprocess.DEVNULL)
    used+=time.time()-t0
    wd=tempfile.mkdtemp()
    subprocess.run([sys.executable,os.path.join(here,'axisfill.py'),str(W),f]+[str(t) for c in cands for t in c],check=True,
                   capture_output=True,env=dict(os.environ,AXISFILL_QUICK='1',AXISFILL_DUMP=wd))
    thin=[]
    for c in cands:
        z=np.load(os.path.join(wd,f'cand_{W}_{c[0]}_{c[1]}_{c[2]}.npz')); U,V=z['U'],z['V']; Dd=U-V
        if Dd.min()<0 or Dd.max()==0: print(f'W={W} {c}: not above the truth; skipped',flush=True); continue
        r=bandtest.minh(U,c[0],U.shape[0]); h=r[0] if r else None
        print(f'W={W} {c}: h = {h}',flush=True)
        if h is not None and h<=3: thin.append(c)
    for c in thin:
        out=subprocess.run([sys.executable,os.path.join(here,'piececount.py'),str(W),f]+[str(t) for t in c],capture_output=True,text=True,check=True,
                           env=dict(os.environ,PIECE_BAND='1',PIECE_NOR='1')).stdout
        rec=[l for l in out.splitlines() if 'H_thin record' in l or 'band removable' in l or 'largest component of the band' in l or 'patches of v_inf' in l]
        print('\n'.join(f'   {l.strip()}' for l in rec),flush=True)
    if thin: events.append(W)
    print(f'   [hs.c time used {used/3600:.2f} h; independent thin events (widths) so far {len(events)}: {events}]',flush=True)
    if len(events)>=5 or used>=BUDGET: break
print(f'STOP: {len(events)} independent thin events {events}; hs.c time {used/3600:.2f} h; '+('target reached' if len(events)>=5 else 'SHORT of the target 5'))
