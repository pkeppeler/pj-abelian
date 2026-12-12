"""S3 corner, j <= -3 piece: leading-order sign of the grandchild contact g against L11's container edge cb -> B, as r -> 0
at fixed q (q = dY/(dX + dY) of the node). Exact symbolic formulas (L11 octagon; L10 contact formula). Log: s3_asym.log"""
import sympy as sp
r, q, t = sp.symbols("r q t", positive=True)
K = t**2 + t + 1
sX = lambda rr: t**2*(rr + t + 1)/((rr + t)*K)
sY = lambda rr: (rr*t + t + 1)/((rr*t + 1)*K)
def Spt(X, Y): return sp.Matrix([(X + Y)/2, (X - Y)/2])
def zY(rr, dX, dY, o):
    thX = t/(t + rr); thY = 1/(1 + rr*t)
    m = Spt(thX*dX, thY*dY); Sb = Spt(dX, dY)
    return o + sp.Matrix([m[0] + rr*m[1] + (Sb[1] - m[1])/rr, m[1]])
dX, dY = 1 - q, q
o = sp.zeros(2, 1); Sb = Spt(dX, dY)
# container pieces: c_b and B of the node
D2 = (6*t**2 + 10*t + 4)*r**2 + (17*t**2 + 17*t + 10)*r + (6*t**2 + 10*t + 4)
sc = t*(t + 1)/D2*(dX*(r*t + 1) - dY*(r + t))
Z = zY(r, dX, dY, o)
cb = Z + sc*sp.Matrix([-1, r])                 # swap of H's c_b = (r, -1)
B = cb + (Sb[1] - cb[1])/(-r)*sp.Matrix([r + 1, -r])
u = sp.Matrix([r + 1, -r])                      # edge direction cb -> B
# grandchild: [m', b]
rR = r/(1 + r); dXR, dYR = (1 - sX(r))*dX, (1 - sY(r))*dY; SmR = Spt(sX(r)*dX, sY(r)*dY)
rRR = rR/(1 + rR); dXRR, dYRR = (1 - sX(rR))*dXR, (1 - sY(rR))*dYR; Smp = SmR + Spt(sX(rR)*dXR, sY(rR)*dYR)
g = zY(rRR, dXRR, dYRR, Smp)
# orientation: cross(u, g - B); compare with an interior reference point of the container (Z itself is a vertex;
# use S(b) side). Report the series of cross(u, g - B) and cross(u, Sb - B) (Sb is a container vertex adjacent to B).
cr = lambda v: u[0]*v[1] - u[1]*v[0]
TAU = sp.nsolve(2*t**3 - t**2 - 3*t - 2, t, 1.7)
out = open("s3_asym.log", "w")
def log(*a):
    s = " ".join(str(x) for x in a); print(s); out.write(s + "\n")
for name, v in (("g - B", g - B), ("Sb - B", Sb - B), ("g - Sb", g - Sb)):
    e = sp.simplify(cr(v))
    ser = sp.series(e, r, 0, 4).removeO()
    terms = [sp.factor(sp.simplify(ser.coeff(r, k))) for k in range(0, 4)]
    log(f"cross(u, {name}) = sum_k a_k r^k: ", terms)
    for qq in (0.005, 0.01, 0.0174, 0.03):
        log(f"   q = {qq}: a_k =", [float(tk.subs({q: qq, t: TAU})) for tk in terms])
out.close()
