"""L31 sec. 2.8c: can an above-truth candidate be refuted by a removable set that is a union of whole piece domains?
Test fixed in RECURSION.md 2.8c (commit 3090a20) before this script was run.
Candidates: W = 1000: (188, 0, 681), (187, 0, 682). W = 600: (b, 0, c') for b = 111, 110, 109 (c' by top_step's rule),
kept iff the completion passes (axis Lap <= 1, mirror identity) and is >= v_inf.
Domain models: 'L29' (W = 600 only; data/l29_w600_owner.npz + data/l29_w600_pieces.json, copied from the L29 branch at
210cada) and 'seg' (piececount.segment of v_inf's strip). Each at record grain and at 4-connected-component grain.
usage: HTHIN_DIR=<dir with v1000.bin [v600.bin]> python3 lines/L31/piecerefute.py   (v600 is computed with hs.c if absent)"""
import os,sys,subprocess,tempfile,json,re,numpy as np
from fractions import Fraction as Fr
from scipy import ndimage
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here); os.chdir(here)
import piececount as P
HD=os.environ.get('HTHIN_DIR','')
T=lambda n:n*(n+1)//2
def cprime(W,b,yd):
    xc=W//2+1; R=xc*(W+1-xc)-(T(b)-yd); n=0
    while T(n)<R: n+=1
    return n-1
def vbin(W):
    f=os.path.join(HD,f'v{W}.bin')
    if os.path.exists(f): return f
    wd=tempfile.mkdtemp(); hs=os.path.join(wd,'hs'); subprocess.run(['gcc','-O3','-march=native','-o',hs,'../L16/hs.c','-lm'],check=True)
    subprocess.run([hs,'scan','1',str(W),'0.75',os.path.join(wd,'s.tsv'),wd],check=True,env=dict(os.environ,HS_DUMP=str(W)),stdout=subprocess.DEVNULL)
    return os.path.join(wd,f'v{W}.bin')
def complete(W,f,cand):
    wd=tempfile.mkdtemp()
    out=subprocess.run([sys.executable,'axisfill.py',str(W),f]+[str(t) for t in cand],check=True,capture_output=True,text=True,env=dict(os.environ,AXISFILL_QUICK='1',AXISFILL_DUMP=wd)).stdout
    m=re.search(r'axis rows with Lap > 1: (\d+).*mirror breaks: (\d+)',out); mm=re.search(r'fill - true: min (-?\d+)',out)
    z=np.load(f'{wd}/cand_{W}_{cand[0]}_{cand[1]}_{cand[2]}.npz')
    return z['U'].astype(np.int64),z['V'].astype(np.int64),int(m.group(1))==0 and int(m.group(2))==0,int(mm.group(1))
def l29_owner(W,V):
    o=np.load('data/l29_w600_owner.npz')['owner'].astype(np.int64); recs=json.load(open('data/l29_w600_pieces.json'))['pieces']
    H=V.shape[0]; ow=-np.ones(V.shape,np.int64); n=len(recs); L=W+1; bad=0; checked=0
    for r in range(min(o.shape[0],H-1)):
        for cq in range(o.shape[1]):
            k=o[r,cq]
            if k<0: continue
            y,x=r+1,cq+1; ow[y,x]=k; ow[y,W+1-x]=k+n
            rec=recs[k]; a,b,c=(Fr(t) for t in rec['A']); bx,by=(Fr(t) for t in rec['beta']); ga=Fr(rec['gamma'])
            la,lb,ld=rec['lattice_hnf']; i=r%la; kk=(r-i)//la; j=(cq-kk*lb)%ld
            U=a*x*x/2+c*x*y+b*y*y/2+bx*x+by*y+ga+Fr(rec['p'][f'{i},{j}'])
            checked+=1; bad+=(U!=x*(x-L)+V[y,x])
    assert bad==0, f'L29 mapping check failed on {bad}/{checked} cells'
    return ow,2*n,checked
def seg_owner(V):
    ow,n=P.segment(V); return ow.astype(np.int64),n
def components(ow):
    out=-np.ones_like(ow); nxt=0
    for k in np.unique(ow[ow>=0]):
        lab,m=ndimage.label(ow==k); out[lab>0]=lab[lab>0]-1+nxt; nxt+=m
    return out,nxt
def slack(U):
    lap=np.zeros_like(U); lap[1:-1,1:-1]=U[:-2,1:-1]+U[2:,1:-1]+U[1:-1,:-2]+U[1:-1,2:]-4*U[1:-1,1:-1]; return 1-lap
def prune_domains(U,ow):
    sl=slack(U); inner=np.zeros(U.shape,bool); inner[1:-1,1:-1]=True
    alive=set(np.unique(ow[(ow>=0)&inner]).tolist()); dead=set(np.unique(ow[(ow>=0)&~inner]).tolist())
    alive-=dead
    while True:
        A=np.isin(ow,list(alive)) if alive else np.zeros(U.shape,bool)
        out=4-(np.roll(A,1,0).astype(int)+np.roll(A,-1,0)+np.roll(A,1,1)+np.roll(A,-1,1))
        bad=A&((U<1)|(sl<out))
        if not bad.any(): return A,alive
        alive-=set(np.unique(ow[bad]).tolist())
def box(A):
    ys,xs=np.nonzero(A); return f'rows {ys.min()}..{ys.max()}, cols {xs.min()}..{xs.max()}' if len(ys) else 'empty'
summary=[]
for W,cands in ((600,[(111,0),(110,0),(109,0)]),(1000,[(188,0),(187,0)])):
    f=vbin(W)
    for (b,yd) in cands:
        cand=(b,yd,cprime(W,b,yd)) if W==600 else {(188,0):(188,0,681),(187,0):(187,0,682)}[(b,yd)]
        U,V,passes,dmin=complete(W,f,cand)
        above=dmin>=0
        print(f'W={W} candidate {cand}: completion passes {passes}; u - v_inf min {dmin} (above the truth: {above})',flush=True)
        if not (passes and above): print('   not included (fails the inclusion rule)'); continue
        R=P.prune(U,np.ones(U.shape,bool)); print(f'   cell-level largest removable set R: {int(R.sum())} cells, {box(R)}')
        models=[]
        if W==600:
            ow,n,chk=l29_owner(W,V); print(f'   L29 records: mapping checked exactly on {chk} quarter cells'); models.append(('L29',ow,n))
        ow,n=seg_owner(V); models.append(('seg',ow,n))
        for name,ow,n in models:
            for grain,(o2,n2) in (('record',(ow,n)),('component',components(ow))):
                A,alive=prune_domains(U,o2)
                inR=o2[R]; full=sum(1 for k in np.unique(inR[inR>=0]) if R[o2==k].all()); part=len(np.unique(inR[inR>=0]))-full
                res='PASS' if A.any() else 'FAIL'
                print(f'   model {name}, {grain} grain ({n2} domains): largest removable union of domains {int(A.sum())} cells in {len(alive)} domains, {box(A)} -> {res}; '
                      f'R covers {full} domains fully, {part} partly, and uses {int((R&(o2<0)).sum())} unowned cells',flush=True)
                summary.append((W,cand,name,grain,res,int(R.sum())))
print('summary:')
for s in summary: print('  ',s)
for name in ('L29','seg'):
    for W in (600,1000):
        rs=[s for s in summary if s[0]==W and s[2]==name and s[3]=='component']
        if rs: print(f'  W={W} model {name} (component grain): {"YES" if all(s[4]=="PASS" for s in rs) else "NO"} ({sum(s[4]=="PASS" for s in rs)}/{len(rs)} candidates pass)')
