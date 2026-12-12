"""Symbolic: shape of the Farey contact triangle (z_am, z_mb, z_ab) on the P and Y sides; acuteness for all r > 0."""
import sympy as sp
r, t, dX, dY = sp.symbols("r t dX dY", positive=True)
K = t**2 + t + 1
sXs = lambda rr: t**2*(rr + t + 1)/((rr + t)*K)
sYs = lambda rr: (rr*t + t + 1)/((rr*t + 1)*K)
thX = lambda rr: t/(t + rr)
thY = lambda rr: 1/(1 + rr*t)
def S(X, Y): return sp.Matrix([(X + Y)/2, (X - Y)/2])
def contact(rr, Xa, Ya, dx, dy, side):
    mX, mY = Xa + thX(rr)*dx, Ya + thY(rr)*dy
    m, Sa, Sb = S(mX, mY), S(Xa, Ya), S(Xa + dx, Ya + dy)
    if side == "P":
        return sp.Matrix([m[0], m[1] + rr*(m[0] - Sa[0]) + (Sb[0] - m[0])/rr])
    return sp.Matrix([m[0] + rr*(m[1] - Sa[1]) + (Sb[1] - m[1])/rr, m[1]])
res = {}
for side in "PY":
    sx, sy = sXs(r), sYs(r)
    zab = contact(r, 0, 0, dX, dY, side)
    zam = contact(1 + r, 0, 0, sx*dX, sy*dY, side)
    zmb = contact(r/(1 + r), sx*dX, sy*dY, (1 - sx)*dX, (1 - sy)*dY, side)
    u, v = sp.simplify(zam - zab), sp.simplify(zmb - zab)
    print(side, "z_am - z_ab =", [sp.factor(e) for e in u])
    print(side, "z_mb - z_ab =", [sp.factor(e) for e in v])
    res[side] = (zab, zam, zmb)

minpoly = sp.Poly(2*t**3 - t**2 - 3*t - 2, t)
def red(e):
    n, d = sp.fraction(sp.together(e))
    n = sp.Poly(sp.expand(n), t).rem(minpoly).as_expr()
    d = sp.Poly(sp.expand(d), t).rem(minpoly).as_expr()
    return sp.factor(n)/sp.factor(d)
print("\n--- reduced mod 2t^3 - t^2 - 3t - 2 ---")
shapes = {}
for side in "PY":
    zab, zam, zmb = res[side]
    lin = dX*(r*t + 1) + (dY*(r + t) if side == "P" else -dY*(r + t))
    W = []
    for vec in (zam - zab, zmb - zab):
        w = [sp.simplify(red(sp.cancel(e/lin))) for e in vec]
        W.append(w)
        print(side, "(z - z_ab)/(dX(rt+1) %s dY(r+t)) =" % ("+" if side == "P" else "-"), w,
              " free of dX, dY:", all(not (e.has(dX) or e.has(dY)) for e in w))
    shapes[side] = W
# acuteness: dot products at the three vertices, for the P side (Y side is checked to be the mirror)
u = sp.Matrix(shapes["P"][0]); v = sp.Matrix(shapes["P"][1])
dots = {"at z_ab": u.dot(v), "at z_am": (-u).dot(v - u), "at z_mb": (-v).dot(u - v)}
TAU = sp.nsolve(2*t**3 - t**2 - 3*t - 2, t, 1.7)
for k, e in dots.items():
    n, d = sp.fraction(sp.factor(sp.together(e)))
    print("dot", k, ": numerator", sp.factor(n), "| denominator", sp.factor(d))
print("Y shape == mirror of P shape (swap coords):",
      [sp.simplify(red(shapes["Y"][i][j] - shapes["P"][i][1 - j])) for i in range(2) for j in range(2)])
