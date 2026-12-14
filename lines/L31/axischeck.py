"""L31: are the 2 centre-column cells of the W = 1036 thin event (row 196, columns 518..519) really in a different v_inf
patch, or did the segmentation split one patch at the mirror axis? (orchestrator check after H_thin part 2)
For the strip function v_inf (rows 0..c'+7, columns 0..W+1, as in piececount.py): segment with exact patch data kept;
report the Hessian and formula of each patch at the given cells; test v_inf at those cells against the other patch's
exact formula (F = Q_A + beta.x + gamma + p, L15 segment.eval_F); and at other widths, measure how often the two centre
columns are owned by a patch different from the adjacent columns' patch while the adjacent patch's formula still fits.
usage: python3 lines/L31/axischeck.py   (uses $HTHIN_DIR/v<W>.bin, else computes v_inf with hs.c)"""
import os, sys, subprocess, tempfile
import numpy as np
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import piececount as P
S=P.S
def segment_full(U,R=12,w=9,minseed=40):
    # identical to piececount.segment, but keeps each patch's exact data
    import types
    src=open(os.path.join(here,'piececount.py')).read()
    body=src[src.index('def segment('):src.index('def prune(')]
    body=body.replace('def segment(','def _seg(').replace("        free=owner[ys,xs]<0; owner[ys[free],xs[free]]=npat; npat+=1",
        "        free=owner[ys,xs]<0; owner[ys[free],xs[free]]=npat; npat+=1; PAT.append((A,beta,gamma,p,(ka,kb,kd)))")
    g={'np':np,'S':S,'ndimage':P.ndimage,'PAT':[]}; exec(body,g)
    ow,n=g['_seg'](U,R,w,minseed); return ow,g['PAT']
def fits(U,pat,ys,xs):
    A,beta,gamma,p,(a,b,d)=pat; out=[]
    for y,x in zip(ys,xs):
        F,Dn=S.eval_F(slice(y,y+1),slice(x,x+1),A,beta,gamma,p,a,b,d); out.append(int(F[0,0])==int(U[y,x])*Dn)
    return out
D=os.environ.get('HTHIN_DIR','')
def strip(W,c):
    f=os.path.join(D,f'v{W}.bin') if D else None
    if not (f and os.path.exists(f)):
        wd=tempfile.mkdtemp(); hs=os.path.join(wd,'hs'); subprocess.run(['gcc','-O3','-march=native','-o',hs,os.path.join(here,'../L16/hs.c'),'-lm'],check=True)
        subprocess.run([hs,'scan','1',str(W),'0.75',os.path.join(wd,'s.tsv'),wd],check=True,env=dict(os.environ,HS_DUMP=str(W)),stdout=subprocess.DEVNULL); f=os.path.join(wd,f'v{W}.bin')
    v=np.fromfile(f,dtype=np.int32); cc=v.size//W; v=v.reshape(cc,W).astype(np.int64)
    H=c+9; V=np.zeros((H,W+2),np.int64); V[0,1:W+1]=[x*(W+1-x) for x in range(1,W+1)]; m=min(cc,H-1); V[1:m+1,1:W+1]=v[:m]
    return V
# 1. the W = 1036 cells
W=1036; V=strip(W,706); ow,PAT=segment_full(V)
cells=[(196,518),(196,519)]; ys=[y for y,x in cells]; xs=[x for y,x in cells]
own=[int(ow[y,x]) for y,x in cells]; main=int(ow[195,540])
print(f'W={W}: owner of the 2 cells {own}; owner of the 200-cell part (e.g. (195,540)) {main}')
for k in sorted(set(own+[main])):
    A,beta,gamma,p,lat=PAT[k]; print(f'  patch {k}: Hessian (U_xx, U_yy, U_xy) = {tuple(str(t) for t in A)}, beta = {tuple(str(t) for t in beta)}, gamma = {gamma}, lattice {lat}, |p| = {len(p)}')
print(f'  v_inf at the 2 cells fits patch {main} exactly: {fits(V,PAT[main],ys,xs)}')
for k in set(own):
    print(f'  v_inf at the 2 cells fits patch {k} exactly: {fits(V,PAT[k],ys,xs)}')
# where does patch `main` stop near the axis on row 196, and does its formula hold across?
row=196; xsr=list(range(500,540)); f=fits(V,PAT[main],[row]*len(xsr),xsr)
print(f'  row {row}, columns 500..539: owner {[int(ow[row,x]) for x in xsr]}')
print(f'  row {row}, columns 500..539: patch {main} formula holds {["1" if t else "0" for t in f]}')
# 2. other widths: centre columns owned differently from their neighbours although the neighbour's formula fits there
for W2,c2 in ((1000,681),(1060,723),(1500,1022),(2008,1368)):
    V2=strip(W2,c2); ow2,PAT2=segment_full(V2); a,b2=W2//2,W2//2+1
    rows=[y for y in range(1,c2) if ow2[y,a-1]>=0 and ow2[y,a-1]==ow2[y,b2+1]]
    split=[y for y in rows if ow2[y,a]!=ow2[y,a-1] or ow2[y,b2]!=ow2[y,a-1]]
    refit=[y for y in split if all(fits(V2,PAT2[ow2[y,a-1]],[y,y],[a,b2]))]
    print(f'W={W2}: rows where columns W/2-1 and W/2+2 share a patch: {len(rows)}; of these, centre columns owned by another'
          f' label: {len(split)}; and there the neighbours\' formula fits the centre cells exactly: {len(refit)}')
# 3. For each multi-patch thin event: does ONE patch's exact formula hold on every cell of the band set B?
#    (the segmenter assigns a cell where several formulas hold to the first, i.e. largest, patch: tie cells on kink lines)
import bandtest
for W3,c3 in ((1036,(194,0,706)),(1190,(223,0,811))):
    f=os.path.join(D,f'v{W3}.bin'); wd=tempfile.mkdtemp()
    subprocess.run([sys.executable,os.path.join(here,'axisfill.py'),str(W3),f]+[str(t) for t in c3],check=True,capture_output=True,
                   env=dict(os.environ,AXISFILL_QUICK='1',AXISFILL_DUMP=wd))
    z=np.load(os.path.join(wd,f'cand_{W3}_{c3[0]}_{c3[1]}_{c3[2]}.npz')); U3,V3=z['U'],z['V']
    h=bandtest.minh(U3,c3[0],U3.shape[0])[0]
    A=np.zeros(U3.shape,bool); A[c3[0]-h:c3[0]+h+1,:]=True; B=P.prune(U3,A)
    lab,nb=P.ndimage.label(B); sz=np.bincount(lab.ravel()); sz[0]=0; B=lab==np.argmax(sz)
    ow3,PAT3=segment_full(V3); ys,xs=np.nonzero(B); ids=ow3[B]
    print(f'W={W3} {c3}: h = {h}, B = {int(B.sum())} cells; owners {dict(zip(*[t.tolist() for t in np.unique(ids,return_counts=True)]))}')
    for k in np.unique(ids[ids>=0]):
        ok=fits(V3,PAT3[k],ys,xs); A_,beta,gamma,p,lat=PAT3[k]
        bad=[(int(y),int(x)) for y,x,t in zip(ys,xs,ok) if not t]
        print(f'  patch {k} Hessian {tuple(str(t) for t in A_)}: its formula holds on {sum(ok)}/{len(ok)} cells of B'+(f'; fails at e.g. {bad[:4]}' if bad else ' (ALL)'))
