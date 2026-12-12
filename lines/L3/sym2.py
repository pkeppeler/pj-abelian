import sympy as sp
r,t,tL,tR,sx,rho=sp.symbols('r t tL tR sx rho',positive=True)
def th(r,t,s):
    if s>0: T=t/(t+r); v=r*(t*t-1)/(2*(t+r)**2)
    else: T=1/(1+r*t); v=r*(t*t-1)/(2*(1+r*t)**2)
    return T, v+T**2
res={}
for s in (1,-1):
    rL,rR=1+r,r/(1+r); wL,wR=r/(1+r),1/(1+r)
    T,Q=th(r,t,s); TL,QL=th(rL,tL,s); TR,QR=th(rR,tR,s)
    e1=wL*sx*TL+wR*(sx+(1-sx)*TR)-T
    sig=sp.solve(e1,sx)[0]
    e2=(wL*sx**2*QL+wR*(sx**2+2*sx*(1-sx)*TR+(1-sx)**2*QR)-Q).subs(sx,sig)
    res[s]=e2
tau=sp.Symbol('tau')
for s in (1,-1):
    e2=res[s]
    a=sp.diff(e2,t); b=sp.diff(e2,tL); c=sp.diff(e2,tR)
    sub={t:tau,tL:tau,tR:tau}
    lam=sp.simplify(-(b/a).subs(sub)); mu=sp.simplify(-(c/a).subs(sub))
    P=2*tau**3-tau**2-3*tau-2
    lam=sp.simplify(sp.rem(sp.numer(sp.together(lam)),P,tau)/sp.denom(sp.together(lam)))
    print(s,'lam=',sp.factor(lam),' mu=',sp.factor(sp.simplify(mu)))
    tv=sp.nsolve(2*tau**3-tau**2-3*tau-2,tau,1.7)
    print('  numeric', [sp.N(x.subs(tau,tv).subs(r,rv)) for rv in (0.3,1,5) for x in (lam,mu)])
