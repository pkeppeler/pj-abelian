# Orchestrator independent check of L12 task 1 (lines/L12/NOTES.md sec. 1): exact rationals, own code.
# Orchestrator's independent check of L12's claims (own code).
from fractions import Fraction as F
def lps(p1,c,p2,d):
    if d==0: return [p1]
    s=tuple((p1[i]+c[i]+p2[i])/3 for i in range(2))
    c1=tuple(p1[i]+(c[i]-p1[i])/3 for i in range(2)); c2=tuple(p2[i]+(c[i]-p2[i])/3 for i in range(2))
    return lps(p1,c1,s,d-1)+lps(s,c2,p2,d-1)
def lps_tan(p1,c,p2,d):   # tangent direction at each returned point = direction p1->c of the sub-triangle
    if d==0: return [(c[0]-p1[0],c[1]-p1[1])]
    s=tuple((p1[i]+c[i]+p2[i])/3 for i in range(2))
    c1=tuple(p1[i]+(c[i]-p1[i])/3 for i in range(2)); c2=tuple(p2[i]+(c[i]-p2[i])/3 for i in range(2))
    return lps_tan(p1,c1,s,d-1)+lps_tan(s,c2,p2,d-1)
def stern(N):
    s=[0,1]+[0]*(N)
    for m in range(2,N+1): s[m]= s[m//2] if m%2==0 else s[m//2]+s[m//2+1]
    return s
def qmark(x):  # Minkowski ? of a rational in [0,1]
    x=F(x); 
    if x in (0,1): return x
    a=[]; y=x
    while True:
        q=y.numerator//y.denominator; a.append(q); r=y-q
        if r==0: break
        y=1/r
    a=a[1:]  # x=[0;a1,a2,...]
    tot=F(0); S=0
    for k,ak in enumerate(a):
        S+=ak; tot+= (-1)**k * F(2,2**S)
    return 2*tot/2 if False else tot*1  # ?(x)=2*sum (-1)^(k+1) 2^{-(a1+..+ak)}, k from 1
def qmark2(x):
    x=F(x)
    if x in (0,1): return x
    a=[]; y=x
    while True:
        q=y.numerator//y.denominator; a.append(q); r=y-q
        if r==0: break
        y=1/r
    a=a[1:]; tot=F(0); S=0
    for k,ak in enumerate(a,1):
        S+=ak; tot+=(-1)**(k+1)*F(1,2**S)
    return 2*tot
ok=True
for n in (4,8,11):
    e1=(F(1),F(0)); c=(F(0),F(0)); e2=(F(0),F(1))
    pts=lps(e1,c,e2,n)+[e2]; tans=lps_tan(e1,c,e2,n)
    s=stern(2**n+1); N=2**n
    v=[(-s[N-j], s[j]) for j in range(N+1)]
    acc=[F(1),F(0)]; okB=True
    for k in range(N+1):
        if (acc[0],acc[1])!=pts[k]: okB=False
        if k<N: acc=[acc[0]+F(v[k][0]+v[k+1][0],3**n), acc[1]+F(v[k][1]+v[k+1][1],3**n)]
    okC=True
    for k in range(N):
        dx,dy=tans[k]; u=F(dy)/(dy-dx)
        if qmark2(u)!=F(k,N): okC=False; bad=(k,u,qmark2(u)); break
    print(f"n={n}: Stern formula {okB}; ?(u)=k/2^n at all {N} dyadic points {okC}")
    ok&=okB and okC
print("PASS" if ok else "FAIL")
