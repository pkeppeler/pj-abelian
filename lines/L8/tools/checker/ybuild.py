"""Simulate RE.norm (no cancellation) with sympy Polys in (s, q) over Q[sig] (sig = 2 tau), sig^3 = sig^2+6 sig+8."""
import sympy as sp, time
s,q,g=sp.symbols('s q g')
def red(P):
    e=sp.expand(P.as_expr())
    e=sp.rem(e, g**3-g**2-6*g-8, g)
    return sp.Poly(e, s, q, g)
class F:
    def __init__(self,n,d): self.n=n; self.d=d
    def __add__(a,b): b=lift(b); return F(red(a.n*b.d+b.n*a.d), red(a.d*b.d))
    def __radd__(a,b): return lift(b)+a
    def __sub__(a,b): b=lift(b); return F(red(a.n*b.d-b.n*a.d), red(a.d*b.d))
    def __rsub__(a,b): return lift(b)-a
    def __mul__(a,b): b=lift(b); return F(red(a.n*b.n), red(a.d*b.d))
    def __rmul__(a,b): return lift(b)*a
    def __truediv__(a,b): b=lift(b); return F(red(a.n*b.d), red(a.d*b.n))
    def __rtruediv__(a,b): return lift(b)/a
    def __neg__(a): return F(-a.n, a.d)
    def __pow__(a,k): return F(red(a.n**k), red(a.d**k))
def P(e): return sp.Poly(e, s, q, g)
def lift(x):
    if isinstance(x,F): return x
    return F(P(x), P(1))
def lit(n,d): return F(P(n),P(d))
T=F(P(g),P(2))
def sz(f):
    return (f.n.degree(s), f.n.degree(q), len(f.n.terms()), f.d.degree(s), len(f.d.terms()))
def Kt(t): return t**2+t+1
def sXR(r,t): return t**2*(r+t+1)/((r+t)*Kt(t))
def sYR(r,t): return (r*t+t+1)/((r*t+1)*Kt(t))
def D2R(t,r): return (6*t**2+10*t+4)*r**2+(17*t**2+17*t+10)*r+(6*t**2+10*t+4)
def zYR(t,r,dX,dY,o):
    return (o[0]+(t/(t+r)*dX+1/(1+r*t)*dY)/2 + r*((t/(t+r)*dX-1/(1+r*t)*dY)/2) + ((dX-dY)/2-(t/(t+r)*dX-1/(1+r*t)*dY)/2)/r,
            o[1]+(t/(t+r)*dX-1/(1+r*t)*dY)/2)
def scYR(t,r,dX,dY): return t*(t+1)/D2R(t,r)*(dX*(r*t+1)-dY*(r+t))

def can(f):
    """cancel f -> lit with reduced forms (sympy cancel over Q[s,q,g], then reduce mod sigma cubic)."""
    e=sp.cancel(f.n.as_expr()/f.d.as_expr())
    n,d=sp.fraction(sp.together(e))
    return lit(sp.rem(sp.expand(n),g**3-g**2-6*g-8,g), sp.rem(sp.expand(d),g**3-g**2-6*g-8,g))
Hv=lambda r: [(0,0),(-1,-r),(-2,-(2*r+1)),(r-1,-2*(r+1)),(2*r,-(r+2)),(r,-1)]
def hexYR(t,r,dX,dY,o,i):
    Z=zYR(t,r,dX,dY,o); c=scYR(t,r,dX,dY); H=Hv(r)[i]
    return (Z[0]+c*H[1], Z[1]+c*H[0])
def contYR(t,r,dX,dY,o,i):
    Sa=o; Sb=(o[0]+(dX+dY)/2, o[1]+(dX-dY)/2)
    h=lambda k: hexYR(t,r,dX,dY,o,k)
    if i==0: return Sa
    if i==1: h1=h(1); return (h1[0]+(Sa[1]-h1[1])*(r+1), h1[1]+(Sa[1]-h1[1]))
    if i==2: return h(1)
    if i==3: return h(0)
    if i==4: return h(5)
    if i==5: h5=h(5); return (h5[0]+(Sb[1]-h5[1])/(-r)*(r+1), h5[1]+(Sb[1]-h5[1])/(-r)*(-r))
    if i==6: return Sb
    if i==7: ax=(Sb[1]+Sb[0]-Sa[1]+Sa[0])/2; return (ax, Sa[1]+ax-Sa[0])
