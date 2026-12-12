import sympy as sp
r,t,g=sp.symbols('r t sigma',positive=True)
def th(r,t,s):
    if s>0: T=t/(t+r); v=r*(t*t-1)/(2*(t+r)**2)
    else: T=1/(1+r*t); v=r*(t*t-1)/(2*(1+r*t)**2)
    return T, v+T**2
for s in (1,-1):
    rL,rR=1+r,r/(1+r); wL,wR=r/(1+r),1/(1+r)
    T,Q=th(r,t,s); TL,QL=th(rL,t,s); TR,QR=th(rR,t,s)
    e1=wL*g*TL+wR*(g+(1-g)*TR)-T
    sig=sp.solve(sp.Eq(e1,0),g)[0]; print('sigma',s,sp.factor(sp.simplify(sig)))
    e2=wL*g**2*QL+wR*(g**2+2*g*(1-g)*TR+(1-g)**2*QR)-Q
    print('e2 factored:',sp.factor(sp.simplify(e2.subs(g,sig))))
