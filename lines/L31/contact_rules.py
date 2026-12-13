"""L31: exact contact rules of the ladder pieces, checked on data/feats.jsonl.gz.
Cells (a, b, e) of pieces Y_k / P_k as in extract.py (rho = v - (W+1)x - Q_k = a x + b y + e).
(R1) tangency: Y cell with e = T(-a-1) touches the top data at x = -a; P cell with e = T(-b) touches the side wall at y = -b.
(R2) zero-saddle contact: cells A (level k) and B (level k+1) of the same ladder with e_A - e_B = (a_A - a_B)(b_A - b_B).
     Then (quadratic of A) - (quadratic of B) = (x + b_A - b_B)(y + a_A - a_B) exactly (Q_k - Q_{k+1} = x y): the two pieces
     meet in a cross of two lattice lines through the integer point (b_B - b_A, a_B - a_A).
(C)  [proved from R1 + R2] if P0's tangent cell is (-(W+1), -(c+1)) (i.e. P0 = T(c+1-y)) and it has a zero-saddle contact
     with a TANGENT P1 cell (a1, b1), then c = 2W + 2 a1 + b1.
     Proof: T(-b0) - T(-b1) = (b0 - b1)(b0 + b1 - 1)/2 = (a0 - a1)(b0 - b1) gives a1 = a0 - (b0 + b1 - 1)/2; insert a0 = -(W+1), b0 = -(c+1).
     (b0 != b1 because P1 touches the side wall far above y = c+1.)
Prints hit counts per level and checks (C) on every width where its hypotheses hold.
usage: python3 lines/L31/contact_rules.py"""
import json, gzip, os
from collections import Counter
here=os.path.dirname(os.path.abspath(__file__))
T=lambda n:n*(n+1)//2
F=[json.loads(l) for l in gzip.open(os.path.join(here,'data/feats.jsonl.gz'),'rt')]
def cells(d,f,k):
    p=d.get(f'{f}{k}'); return [tuple(c[:3]) for c in p['cells']] if p else []
tan=lambda f,c: c[2]==(T(-c[0]-1) if f=='Y' else T(-c[1]))
zs=lambda A,B: A[2]-B[2]==(A[0]-B[0])*(A[1]-B[1])
C=Counter(); hyp=ok=0; bad=[]
for d in F:
    W=d['W']
    for f in 'YP':
        for k in range(0,7):
            A=cells(d,f,k); B=cells(d,f,k+1)
            if not A or not B: continue
            C[(f,k,'both pieces')]+=1
            C[(f,k,'some zero-saddle pair')]+=any(zs(a,b) for a in A for b in B)
            C[(f,k,'some zero-saddle pair, both tangent')]+=any(zs(a,b) and tan(f,a) and tan(f,b) for a in A for b in B)
    P0=[c for c in cells(d,'P',0) if c[:2]==(-(W+1),-(d['c']+1)) and tan('P',c)]
    P1=[c for c in cells(d,'P',1) if tan('P',c) and P0 and zs(P0[0],c)]
    C['P0 tangent cell = (-(W+1),-(c+1))']+=bool(P0)
    if P0 and P1:
        hyp+=1; good=all(d['c']==2*W+2*c[0]+c[1] for c in P1); ok+=good
        if not good: bad.append(W)
Ws=[d['W'] for d in F]
print(f'table: {len(F)} widths {min(Ws)}..{max(Ws)}')
for key in sorted([k for k in C if isinstance(k,tuple)]):
    if key[2]=='both pieces':
        f,k,_=key; n=C[key]
        print(f'  {f}{k}-{f}{k+1}: pieces {n}, zero-saddle pair {C[(f,k,"some zero-saddle pair")]}, with both cells tangent {C[(f,k,"some zero-saddle pair, both tangent")]}')
print(f"  P0 tangent cell = (-(W+1), -(c+1)): {C['P0 tangent cell = (-(W+1),-(c+1))']}/{len(F)}")
print(f'  (C) c = 2W + 2a1 + b1: hypotheses hold in {hyp} widths; formula true in {ok}; failures {bad[:10]}')

# ---------------------------------------------------------------------------------------------------------------
# (G) contact graph: which piece pairs ever have an exact zero-saddle contact (any cells, any Hessian difference with
#     nonzero determinant; saddle value computed exactly with Fractions; extract.py's quadratic conventions).
from fractions import Fraction as Fr
def quadf(fam,k,c):
    a,b,e=c[:3]
    return (Fr(-1,2),Fr(-k),Fr(1),Fr(1,2)+a,Fr(b),Fr(e)) if fam=='Y' else (Fr(0),Fr(-k),Fr(1,2),Fr(a),Fr(-1,2)+b,Fr(e))
def saddle_value(q1,q2):
    A,B,Cc,D,E,G=[x-y for x,y in zip(q1,q2)]
    det=4*A*Cc-B*B
    if det==0: return None
    x=(-2*Cc*D+B*E)/det; y=(-2*A*E+B*D)/det
    return A*x*x+B*x*y+Cc*y*y+D*x+E*y+G
pairs=Counter()
for d in F:
    cs=[(f,k,tuple(c)) for f in 'YP' for k in range(10) if d.get(f'{f}{k}') for c in d[f'{f}{k}']['cells']]
    seen=set()
    for i in range(len(cs)):
        for j in range(i+1,len(cs)):
            (f1,k1,c1),(f2,k2,c2)=cs[i],cs[j]
            if (f1,k1)==(f2,k2): continue
            if saddle_value(quadf(f1,k1,c1),quadf(f2,k2,c2))==0: seen.add(tuple(sorted([f'{f1}{k1}',f'{f2}{k2}'])))
    for s in seen: pairs[s]+=1
print('(G) piece pairs with an exact zero-saddle contact (number of widths):')
print('   ', ', '.join(f'{a}-{b}: {n}' for (a,b),n in sorted(pairs.items(),key=lambda kv:-kv[1])))
other=[p for p in pairs if not ((p[0][0]==p[1][0] and abs(int(p[0][1:])-int(p[1][1:]))==1) or (p[0][0]!=p[1][0] and p[0][1:]==p[1][1:]))]
print('    pairs other than chain (fam_k, fam_k+1) and rung (P_k, Y_k):', other if other else 'none')

# (D) top-down determinism: level k+1 (all stored cells of Y_{k+1} and P_{k+1}) as a function of level k (all cells).
def lvl(d,k):
    return tuple(tuple(sorted(tuple(c[:3]) for c in d[f'{f}{k}']['cells'])) if d.get(f'{f}{k}') else () for f in 'YP')
print('(D) level k+1 <- level k (all stored cells), collision test; "nontrivial" = both levels present:')
for k in range(0,6):
    M={}; rep=nt=0; conf=None
    for d in F:
        i,o=lvl(d,k),lvl(d,k+1)
        if i in M:
            rep+=1; nt+= all(i) and all(o)
            if M[i][0]!=o and conf is None: conf=(M[i][1],d['W'])
        else: M[i]=(o,d['W'])
    print(f'    k={k}: inputs {len(M)}, repeats {rep} (nontrivial {nt}): '+('EXCLUDED, witness %s'%(conf,) if conf else ('consistent' if rep else 'vacuous')))

# (C') where (C) fails: P0 carries the P-defect line (row pd on the centre column). P0's cell above it is
#      (-(W+1), -c, T(c+1) - pd); test whether P1 touches P0's tangent cell or this upper cell (zero saddle).
cnt=Counter(); none=[]
for d in F:
    W,c,pd=d['W'],d['c'],d['pd']
    P0t=(-(W+1),-(c+1),T(c+1)); P0u=(-(W+1),-c,T(c+1)-pd)
    P1=cells(d,'P',1)
    ct=any(zs(P0t,x) for x in P1); cu=pd>0 and any(zs(P0u,x) for x in P1)
    cnt[(ct,cu)]+=1
    if not ct and not cu: none.append(W)
print("(C') P1 touches P0's tangent cell only %d, upper cell only %d, both %d, neither %d (first: %s)"%(
      cnt[(True,False)],cnt[(False,True)],cnt[(True,True)],cnt[(False,False)],none[:8]))

# (A) autonomy of the top-down map: whenever level k at W equals level k' at W' (all stored cells, k != k', both
#     ladders present), compare level k+1 at W with level k'+1 at W'.
def lv(d,k): return tuple(frozenset(tuple(c[:3]) for c in d[f'{f}{k}']['cells']) if d.get(f'{f}{k}') else None for f in 'YP')
byW={d['W']:d for d in F}; idx={}
for d in F:
    for k in range(10):
        L=lv(d,k)
        if L[0] and L[1]: idx.setdefault(L,[]).append((d['W'],k))
agree=disagree=0; wit=None; lev=Counter()
for L,occ in idx.items():
    for i in range(len(occ)):
        for j in range(i+1,len(occ)):
            (W1,k1),(W2,k2)=occ[i],occ[j]
            if k1==k2: continue
            n1,n2=lv(byW[W1],k1+1),lv(byW[W2],k2+1)
            if not any(n1) or not any(n2): continue
            if n1==n2: agree+=1; lev[(min(k1,k2),max(k1,k2))]+=1
            else:
                disagree+=1
                if wit is None: wit=((W1,k1),(W2,k2))
print(f'(A) same level data at different depths: next levels agree {agree}, disagree {disagree} (witness {wit}); depth pairs {dict(lev)}')
