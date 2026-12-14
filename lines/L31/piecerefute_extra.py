"""L31 sec. 2.8c, exploratory follow-up (NOT part of the fixed test): (1) the variant where every unowned cell may join
freely as its own singleton domain; (2) the smallest failing case's cut domains (W = 600, (111, 0, 409), L29 records):
their Hessians and how many of their cells lie in R.
usage: HTHIN_DIR=<dir with v1000.bin [v600.bin]> python3 lines/L31/piecerefute_extra.py"""
import os,sys,json,numpy as np
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here); os.chdir(here)
src=open('piecerefute.py').read(); g={'__file__':os.path.abspath('piecerefute.py')}; exec(src[:src.index('summary=[]')],g)
P=g['P']
def singletons(ow):
    o=ow.copy(); m=int(o.max())+1; idx=np.nonzero(o<0); o[idx]=m+np.arange(len(idx[0])); return o
recs=json.load(open('data/l29_w600_pieces.json'))['pieces']
for W,cand in ((600,(111,0,409)),(1000,(188,0,681)),(1000,(187,0,682))):
    U,V,ok,dmin=g['complete'](W,g['vbin'](W),cand); R=P.prune(U,np.ones(U.shape,bool))
    models=[('L29',)+g['l29_owner'](W,V)[:2]] if W==600 else []
    models.append(('seg',)+g['seg_owner'](V))
    for name,ow,n in models:
        A,alive=g['prune_domains'](U,singletons(ow))
        cut=[k for k in np.unique(ow[R&(ow>=0)]) if not R[ow==k].all()]
        print(f'W={W} {cand} model {name}: unowned cells free -> largest removable union {int(A.sum())} cells (R has {int(R.sum())}); '
              f'equal to R: {bool((A==R).all())}; of it in owned domains {int((A&(ow>=0)).sum())} cells, {g["box"](A)}; domains R cuts: {len(cut)}')
        if W==600 and name=='L29':
            for k in cut:
                kk=k%len(recs); print(f'   cut record {kk}{" (mirror)" if k>=len(recs) else ""}: Hessian U (a,b,c) {recs[kk]["A"]}, {int((R&(ow==k)).sum())} of {int((ow==k).sum())} cells in R')
