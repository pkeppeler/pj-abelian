"""L31: is the thin/fat choice (double vs single deficit row at (b, b+1) off the axis) local? (orchestrator's route)
Window: columns xc-R..xc-1 by rows b-R..b+R, solved exactly (cstrip: least integer w with Lap w <= 1, given the frame).
Frame: axis column xc = the candidate's column (known from n_j, without u). Other three sides:
  A = v_inf;  B = v_inf + the axis trapezoid extended sideways (u - v on the axis, copied along each row);
  C = u itself (control only: uses u; must reproduce u).
Read: dyy of the window fill on rows (b, b+1) at column xc-5; (1, 1) = double = thin, (1, 2) = single = fat.
usage: HTHIN_DIR=<dir with v<W>.bin> python3 lines/L31/localwindow.py   (run from the repo root; about 15 min)"""
import os,sys,subprocess,tempfile,struct,gzip,json,numpy as np
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here); HD=os.environ.get('HTHIN_DIR','')
F={json.loads(l)['W']:json.loads(l) for l in gzip.open('data/feats.jsonl.gz','rt')}
wd=tempfile.mkdtemp(); exe=os.path.join(wd,'cstrip'); subprocess.run(['gcc','-O2','-o',exe,'cstrip.c'],check=True)
def solve(B):
    H2,W2=B.shape; out=subprocess.run([exe],input=struct.pack('ii',W2-2,H2-2)+B.astype(np.int64).tobytes(),capture_output=True,check=True).stdout
    S=B.copy(); S[1:-1,1:-1]=np.frombuffer(out,dtype=np.int64).reshape(H2-2,W2-2); return S
cases=((1716,(323,0,1169),'thin',(8,16,32,64,128,192,256)),(2254,(424,0,1536),'thin',(8,16,32,64,128,192,256,320,400)),(1268,(238,0,864),'fat',(8,16,32,64,128,200)))
tally={'A':[],'B':[]}
for W,cand,kind,RS in cases:
    subprocess.run([sys.executable,'axisfill.py',str(W),os.path.join(HD,f'v{W}.bin')]+[str(t) for t in cand],check=True,capture_output=True,env=dict(os.environ,AXISFILL_QUICK='1',AXISFILL_DUMP=wd))
    z=np.load(f'{wd}/cand_{W}_{cand[0]}_{cand[1]}_{cand[2]}.npz'); U,V=z['U'].astype(np.int64),z['V'].astype(np.int64); xc=W//2+1; b=F[W]['b']
    Dax=U[:,xc]-V[:,xc]; want=(1,1) if kind=='thin' else (1,2)
    for R in RS:
        y0,y1,x0=b-R-1,b+R+1,xc-R-1; r={}
        for mode in 'ABC':
            Vw=V[y0:y1+1,x0:xc+1]
            Bd={'A':Vw.copy(),'B':Vw+Dax[y0:y1+1,None],'C':U[y0:y1+1,x0:xc+1].copy()}[mode]
            Bd[:,-1]=U[y0:y1+1,xc]; Bd[1:-1,1:-1]=np.maximum(Vw[1:-1,1:-1]-3,0)
            S=solve(Bd); x=xc-5-x0; yb=b-y0
            d=tuple(int(S[yy-1,x]-2*S[yy,x]+S[yy+1,x]) for yy in (yb,yb+1))
            r[mode]=(d,bool((S[1:-1,1:-1]==U[y0+1:y1,x0+1:xc]).all()))
        for m in 'AB': tally[m].append((W,R,r[m][0]==want))
        print(f'W={W} ({kind}, want {want}) R={R:3d}: A {r["A"][0]} {"ok" if r["A"][0]==want else "WRONG"}; B {r["B"][0]} {"ok" if r["B"][0]==want else "WRONG"}; control C {r["C"][0]} reproduces u: {r["C"][1]}',flush=True)
for m in 'AB':
    bad=sorted({W for W,R,ok in tally[m] if not ok and R==max(RR for WW,RR,_ in tally[m] if WW==W)})
    print(f'frame {m}: wrong at the largest R tried for W in {bad}' if bad else f'frame {m}: right at the largest R for all three')
