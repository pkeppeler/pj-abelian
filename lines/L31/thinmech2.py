"""L31: off-axis profile of u - v near the ridge and u's own patch there (thin W=1716 vs fat W=1268).
usage: HTHIN_DIR=<dir with v<W>.bin> python3 lines/L31/thinmech2.py   (run from the repo root)"""
import os,sys,subprocess,tempfile,json,gzip,numpy as np
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here); os.chdir(here); import piececount as P
_src=open('axischeck.py').read(); _g={'__file__':os.path.abspath('axischeck.py')}; exec(_src[:_src.index('# 1. the W = 1036 cells')],_g)
segment_full,fits=_g['segment_full'],_g['fits']
F={json.loads(l)['W']:json.loads(l) for l in gzip.open('data/feats.jsonl.gz','rt')}
for W,c in ((1716,(323,0,1169)),(1268,(238,0,864))):
    f=os.path.join(os.environ.get('HTHIN_DIR',''),f'v{W}.bin'); wd=tempfile.mkdtemp()
    subprocess.run([sys.executable,'axisfill.py',str(W),f]+[str(t) for t in c],check=True,capture_output=True,env=dict(os.environ,AXISFILL_QUICK='1',AXISFILL_DUMP=wd))
    z=np.load(f'{wd}/cand_{W}_{c[0]}_{c[1]}_{c[2]}.npz'); U,V=z['U'],z['V']; D=U-V; xc=W//2+1; b=F[W]['b']; yd=F[W]['yd']; pd=F[W]['pd']
    T=lambda n:n*(n+1)//2; R=xc*(W+1-xc)-T(c[0]); pdc=T(c[2]+1)-R
    print(f'W={W}: truth b={b} yd={yd} pd={pd}; candidate pd={pdc}; axis plateau predicted rows {b}..{pdc} height {b-yd}; axis u-v max rows {np.nonzero(D[:,xc]==D[:,xc].max())[0][[0,-1]]}')
    owU,PU=segment_full(U); owV,PV=segment_full(V)
    for x in (xc, xc-20, xc-50, xc-80):
        prof=[int(D[y,x]) for y in range(b-3,b+6)]
        pu=owU[b,x]; pv=owV[b,x]
        hu=tuple(str(t) for t in PU[pu][0]) if pu>=0 else None; hv=tuple(str(t) for t in PV[pv][0]) if pv>=0 else None
        print(f'   x={x} (xc-{xc-x}): u-v rows {b-3}..{b+5}: {prof}; u patch at (b,x) Hessian {hu}; v patch {hv}')
