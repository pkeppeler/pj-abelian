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
