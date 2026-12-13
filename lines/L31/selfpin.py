"""L31: per-level self-pin test, bottom-up (orchestrator request after L24's LAP 13.9).
Cells as in extract.py: Y_k cell (a, b, e) with tangency (wall touch) e = T(-a-1); P_k cell (A, B, E) with E = T(-B).
Given level k+1 exactly (tangent cells (a1, b1) of Y_{k+1}, (A1, B1) of P_{k+1}), the level-k unknowns are the two
tangent cells (a, b), (A, B). Local laws used (all exact identities on tangent cells, sec. 2.3-2.4):
  - wall touch of all four records (built into tangency: it fixes each constant);
  - chain zero saddles Y_k-Y_{k+1}, P_k-P_{k+1}: with both records touching, these are equivalent to
      b = b1 + (a + a1 + 1)/2,   A = A1 + (B + B1 - 1)/2
    [proved: R2 with e = T(.) on both sides]. This is L24's (M_k) midpoint form; the remaining free datum per family is
    the wall-contact abscissa (a for Y, B for P);
  - the rung zero saddle P_k-Y_k: 4(a(a+1) - B(B-1)) + (2(a-A)+1)^2 - (2(b-B)+1)^2 = 0.
After substitution the rung is 7a^2 - 7B^2 + p a + q B + r = 0 [proved, sympy below], i.e.
  (14a + p)^2 - (14B - q)^2 = N := p^2 - q^2 - 28 r,
so the level-k solutions are the factorisations of N (finite iff N != 0) with parity conditions a + a1, B + B1 odd.
Counts survivors per level: full range -W <= a < a1, -W-1 <= B < B1, and a scale window a/a1, B/B1 in [1.1, 2.5].
Also checks the identification of L24's cross row Y_c with the level data: for P_k-P_{k+1} the zero saddle sits at
(x, y) = (B1 - B, A1 - A) in cell coordinates, i.e. Y_c = A1 - A = -(B + B1 - 1)/2 (midpoint of the wall rows -B, -B1
shifted by 1/2) and X_c = B1 - B.
usage: python3 lines/L31/selfpin.py   (full table; prints per-level counts and W = 600, 1000, 3001 detail if present)"""
import json, gzip, os, math
import sympy as sp
from collections import defaultdict
here=os.path.dirname(os.path.abspath(__file__))
T=lambda n:n*(n+1)//2
a_,B_,a1_,b1_,A1_,B1_=sp.symbols('a B a1 b1 A1 B1')
rung=sp.expand(4*(a_*(a_+1)-B_*(B_-1))+(2*(a_-(A1_+(B_+B1_-1)/2))+1)**2-(2*(b1_+(a_+a1_+1)/2-B_)+1)**2)
P=sp.Poly(rung,a_,B_)
assert P.coeff_monomial(a_**2)==7 and P.coeff_monomial(B_**2)==-7 and P.coeff_monomial(a_*B_)==0
pf=sp.lambdify((a1_,b1_,A1_,B1_),P.coeff_monomial(a_)); qf=sp.lambdify((a1_,b1_,A1_,B1_),P.coeff_monomial(B_))
rf=sp.lambdify((a1_,b1_,A1_,B1_),P.coeff_monomial(1))
print('[proved] rung after the chain substitutions: 7a^2 - 7B^2 + p a + q B + r, p =',P.coeff_monomial(a_),', q =',P.coeff_monomial(B_))
def rungv(a,b,A,B): return 4*(a*(a+1)-B*(B-1))+(2*(a-A)+1)**2-(2*(b-B)+1)**2
def tcells(d,f,k):
    p=d.get(f'{f}{k}')
    if not p: return []
    out=set()
    for c in p['cells']:
        a,b,e=c[:3]
        if (f=='Y' and e==T(-a-1)) or (f=='P' and e==T(-b)): out.add((a,b))
    return sorted(out)
def solutions(W,a1,b1,A1,B1):
    p,q,r=int(pf(a1,b1,A1,B1)),int(qf(a1,b1,A1,B1)),int(rf(a1,b1,A1,B1))
    N=p*p-q*q-28*r; sols=[]
    if N==0:   # two lines 14a + p = +-(14B - q): enumerate a, tag the line
        for a in range(-W-1,a1):
            for sg in (1,-1):
                if (sg*(14*a+p)+q)%14: continue
                B=(sg*(14*a+p)+q)//14
                if (a+a1)%2==0 or (B+B1)%2==0: continue
                b=b1+(a+a1+1)//2; A=A1+(B+B1-1)//2
                assert rungv(a,b,A,B)==0
                sols.append((a,b,A,B))
        return sorted(set(sols)), N
    for d1 in range(1,int(math.isqrt(abs(N)))+1):
        if N%d1: continue
        for u,w in ((d1,N//d1),(N//d1,d1),(-d1,-N//d1),(-N//d1,-d1)):
            # u = X - Y', w = X + Y' with X = 14a + p, Y' = 14B - q
            if (u+w)%2: continue
            X=(u+w)//2; Y=(w-u)//2
            for Yp in (Y,-Y):
                if (X-p)%14 or (Yp+q)%14: continue
                a=(X-p)//14; B=(Yp+q)//14
                if (a+a1)%2==0 or (B+B1)%2==0: continue
                b=b1+(a+a1+1)//2; A=A1+(B+B1-1)//2
                assert rungv(a,b,A,B)==0
                sols.append((a,b,A,B))
    return sorted(set(sols)), N
F=[d for d in (json.loads(l) for l in gzip.open(os.path.join(here,'data','feats.jsonl.gz'),'rt')) if d['W']<=int(os.environ.get('L31_WMAX','99999'))]  # L31_WMAX=1479 restricts to the earlier table
stat=defaultdict(lambda: defaultdict(int)); detail={}
ident=defaultdict(int)
for d in F:
    W=d['W']
    for k in range(0,9):
        Y0,P0,Y1,P1=tcells(d,'Y',k),tcells(d,'P',k),tcells(d,'Y',k+1),tcells(d,'P',k+1)
        hit=None
        for (a1,b1) in Y1:
            for (A1,B1) in P1:
                for (a,b) in Y0:
                    if (a+a1)%2==0 or b!=b1+(a+a1+1)//2: continue
                    for (A,B) in P0:
                        if (B+B1)%2==0 or A!=A1+(B+B1-1)//2: continue
                        if rungv(a,b,A,B)==0: hit=((a,b,A,B),(a1,b1,A1,B1))
        if not hit: stat[k]['hypotheses fail']+=1; continue
        (a,b,A,B),(a1,b1,A1,B1)=hit
        # identification of the P chain's zero saddle (cross point) with L24's midpoint form
        ident['P chain cross row = midpoint of wall rows']+= (A1-A)*2 == -(B+B1-1)
        ident['Y chain cross column = midpoint of wall columns']+= (b1-b)*2 == -(a+a1+1)
        ident['n']+=1
        if W in (600,1000,3001): print(f'  W={W} k={k}: level k {(a,b,A,B)}, level k+1 {(a1,b1,A1,B1)}; P cross row A1-A = {A1-A} = -(B+B1-1)/2 = {-(B+B1-1)/2}; Y cross column b1-b = {b1-b} = -(a+a1+1)/2 = {-(a+a1+1)/2}')
        sols,N=solutions(W,a1,b1,A1,B1)
        st=stat[k]; st['tested']+=1
        if N==0:
            st['N = 0 (rung = two lines)']+=1; p_=int(pf(a1,b1,A1,B1)); q_=int(qf(a1,b1,A1,B1))
            st['true on line 14a+p = +(14B-q)']+= 14*a+p_==14*B-q_
            st['true on line 14a+p = -(14B-q)']+= 14*a+p_==-(14*B-q_)
            st['true on mirror line B = a + 1']+= B==a+1
        full=[s for s in sols if -W<=s[0]<a1 and -W-1<=s[2+1]<B1]
        win=[s for s in full if a1<0 and B1<0 and 1.1<=s[0]/a1<=2.5 and 1.1<=s[3]/B1<=2.5]
        st['true in full range']+= (a,b,A,B) in full
        st['unique in full range']+= full==[(a,b,A,B)]
        st['unique in scale window']+= win==[(a,b,A,B)]
        st['sum survivors full']+=len(full); st['sum survivors window']+=len(win)
        st['max survivors full']=max(st['max survivors full'],len(full))
        if W in (600,1000,3001): detail[(W,k)]=(N,len(full),len(win),(a,b,A,B),full[:12])
print('identification (L24 13.9 midpoint form <-> chain law on tangent cells):',dict(ident))
for k in sorted(stat):
    st=stat[k]; n=st['tested']
    if n: st['mean survivors full']=round(st['sum survivors full']/n,2); st['mean survivors window']=round(st['sum survivors window']/n,2)
    print(f'level k={k} (given k+1):',{x:y for x,y in st.items() if not x.startswith('sum')})
for (W,k),(N,nf,nw,tr,fl) in sorted(detail.items()):
    print(f'  W={W} k={k}: N={N}, survivors full {nf}, window {nw}, true {tr}, first survivors {fl}')
# [proved] the degeneracy: if level k+1 is an exact mirror pair (A1 = b1, B1 = a1 + 1), then N = 0 and the rung vanishes
# identically on the mirror line B = a + 1 (which forces A = b): the mirror pair propagates and leaves a free.
m={A1_:b1_,B1_:a1_+1}
print('[proved] N on a mirror level k+1:',sp.expand((P.coeff_monomial(a_)**2-P.coeff_monomial(B_)**2-28*P.coeff_monomial(1)).subs(m)),
      '; rung on B = a + 1:',sp.expand(rung.subs(m).subs(B_,a_+1)))
# Per-family check of the identification at W = 600, 1000 (chain zero saddle between tangent cells of levels k, k+1,
# without the rung): the cross point equals the midpoint of the two wall contacts, exactly.
print('per-family chain contacts at W = 600, 1000 (tangent cells, exact zero saddle e_k - e_{k+1} = da * db):')
for d in F:
    if d['W'] not in (600,1000): continue
    for f in 'YP':
        for k in range(0,9):
            for (a,b) in tcells(d,f,k):
                for (a1,b1) in tcells(d,f,k+1):
                    e=T(-a-1) if f=='Y' else T(-b); e1=T(-a1-1) if f=='Y' else T(-b1)
                    if e-e1!=(a-a1)*(b-b1): continue
                    X,Y=b1-b,a1-a     # cross point (x, y) of the zero saddle in cell coordinates
                    if f=='Y': print(f"  W={d['W']} Y{k}-Y{k+1}: cells {(a,b)} {(a1,b1)}; cross point {(X,Y)}; wall contacts x = {-a}, {-a1}; midpoint form X = -(a+a1+1)/2: {X==-(a+a1+1)/2}")
                    else: print(f"  W={d['W']} P{k}-P{k+1}: cells {(a,b)} {(a1,b1)}; cross point {(X,Y)}; wall contacts y = {-b}, {-b1}; midpoint form Y = -(b+b1-1)/2: {Y==-(b+b1-1)/2}")
