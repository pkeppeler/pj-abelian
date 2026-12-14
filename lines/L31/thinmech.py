"""L31: mechanism of thin top-step refutations (orchestrator item 2 after H_thin').
For a wrong candidate (b, 0, c') whose completion u lies above v_inf: the axis profile of u - v around the true Y-defect
row yd and the true b, the vertical shape of u - v near its maximum (tent: +1 per row, plateau, -1 per row), Lap u and
Lap v on the plateau rows, and the slack at the plateau's horizontal ends. Thin and fat cases side by side.
usage: HTHIN_DIR=<dir with v<W>.bin> python3 lines/L31/thinmech.py"""
import os, sys, subprocess, tempfile, json, gzip
import numpy as np
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import bandtest, piececount as P
D=os.environ.get('HTHIN_DIR','')
F={}
for l in gzip.open(os.path.join(here,'data','feats.jsonl.gz'),'rt'):
    d=json.loads(l); F[d['W']]=d
CASES=[(1716,(323,0,1169)),(1892,(356,0,1289)),(1930,(363,0,1315)),(2008,(378,0,1368)),
       (1268,(238,0,864)),(1386,(260,0,945)),(1324,(249,0,902)),(1000,(188,0,681))]
lap=lambda Z: Z[:-2,1:-1]+Z[2:,1:-1]+Z[1:-1,:-2]+Z[1:-1,2:]-4*Z[1:-1,1:-1]
for W,c in CASES:
    f=os.path.join(D,f'v{W}.bin'); wd=tempfile.mkdtemp()
    subprocess.run([sys.executable,os.path.join(here,'axisfill.py'),str(W),f]+[str(t) for t in c],check=True,capture_output=True,
                   env=dict(os.environ,AXISFILL_QUICK='1',AXISFILL_DUMP=wd))
    z=np.load(os.path.join(wd,f'cand_{W}_{c[0]}_{c[1]}_{c[2]}.npz')); U,V=z['U'],z['V']; Dd=U-V
    LU=np.zeros_like(U); LU[1:-1,1:-1]=lap(U); LV=np.zeros_like(V); LV[1:-1,1:-1]=lap(V)
    xc=W//2+1; tb,tyd=F[W]['b'],F[W]['yd']; h=bandtest.minh(U,c[0],U.shape[0])[0]
    col=Dd[:,xc]; y1=int(np.argmax(col)); plateau=[y for y in range(1,len(col)) if col[y]==col.max()]
    rise=[int(col[y]-col[y-1]) for y in range(max(2,tyd-2),tb+3)]
    print(f'W={W} cand {c}: truth (b, yd) = ({tb}, {tyd}), b - yd = {tb-tyd}; band h = {h} ({"thin" if h<=3 else "fat"}); max(u - v) = {int(Dd.max())}')
    print(f'   axis u - v: 0 at y <= yd? {bool((col[1:tyd+1]==0).all())}; increments from y = {max(2,tyd-2)} to {tb+2}: {rise[:6]} ... {rise[-6:]}')
    print(f'   axis maximum {int(col.max())} on rows {plateau[0]}..{plateau[-1]} ({len(plateau)} rows); Lap v there {sorted(set(int(LV[y,xc]) for y in plateau))}, Lap u {sorted(set(int(LU[y,xc]) for y in plateau))}')
    # horizontal extent of the 2-row plateau at the axis maximum: columns where u - v stays at the max on both plateau rows
    if len(plateau)>=1:
        r0=plateau[0]; rows=plateau[:2]
        run=[x for x in range(1,W+1) if all(Dd[y,x]==col.max() for y in rows)]
        xs=[x for x in run if abs(x-xc)<=W//2]
        if xs:
            lo,hi=min(xs),max(xs)
            sl=[int(1-LU[y,x]) for y in rows for x in (lo,hi)]
            print(f'   rows {rows}: u - v = max on columns {lo}..{hi} ({hi-lo+1} wide, contiguous {hi-lo+1==len(xs)}); slack 1 - Lap u at the ends {sl}; interior slack {sorted(set(int(1-LU[y,x]) for y in rows for x in range(lo+1,hi)))}')
