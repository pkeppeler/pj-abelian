import json, numpy as np
from fractions import Fraction as Fr
F = sorted(json.load(open("/home/user/pj-abelian/legacy/data/ford_seam.json")), key=lambda t: t[0])
def H(t): return np.array([[1, t], [t, 1.]])
d = {}
for c, S, v, u in F:
    S = np.array(S); v = np.array(v); w = v - H(c)@S; rho = u - v@S + 0.5*S@H(c)@S
    d[Fr(c).limit_denominator(10)] = (S, w, rho)
def stats(a, b):
    Sa, wa, ra = d[a]; Sb, wb, rb = d[b]; D = float(b - a)
    m = np.array([-(wb-wa)[1], -(wb-wa)[0]])/D
    ka, kb = a.denominator, b.denominator
    X = lambda s: s[0]+s[1]; Y = lambda s: s[0]-s[1]
    mX, mY = X(m), Y(m)
    VX = (kb**2*(mX-X(Sa))**2 - ka**2*(mX-X(Sb))**2)/(2*ka*kb)   # separation: E_X = 0
    VY = -(kb**2*(mY-Y(Sa))**2 - ka**2*(mY-Y(Sb))**2)/(2*ka*kb)  # separation: E_Y = 0
    return D, mX, mY, VX, VY
pairs = [((-1,1),(0,1)), ((-1,1),(-1,2)), ((-1,2),(0,1)), ((-1,1),(-2,3)), ((-1,3),(0,1)), ((-2,1),(-1,1)), ((-2,1),(-3,2)), ((-2,1),(-5,3))]
print("parent        VarX law   VarX from children    VarY law   VarY from children   (scale dX^2, dY^2)")
for (pa, qa), (pb, qb) in pairs:
    a, b = Fr(pa, qa), Fr(pb, qb); mu = Fr(pa+pb, qa+qb)
    if mu not in d: continue
    D, mX, mY, VX, VY = stats(a, b); D1, mX1, mY1, VX1, VY1 = stats(a, mu); D2, mX2, mY2, VX2, VY2 = stats(mu, b)
    cX = (D1*(VX1 + (mX1-mX)**2) + D2*(VX2 + (mX2-mX)**2))/D
    cY = (D1*(VY1 + (mY1-mY)**2) + D2*(VY2 + (mY2-mY)**2))/D
    Sa, Sb = d[a][0], d[b][0]
    print(f"[{str(a):>4},{str(b):>4}]  {VX:.3e}  {cX:.3e}        {VY:+.3e}  {cY:+.3e}      ({(Sb-Sa).sum()**2:.1e}, {((Sb-Sa)[0]-(Sb-Sa)[1])**2:.1e})")
