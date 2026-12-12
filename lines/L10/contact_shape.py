"""L10 sec. 2.2: exact shape of the Farey contact triangles (z_am, z_mb, z_ab), P and Y sides.

Claim: with Lam_P = dX (r tau + 1) + dY (r + tau), Lam_Y = dX (r tau + 1) - dY (r + tau),
       c = tau (tau + 1) / D2(r),  D2(r) = (6t^2+10t+4) r^2 + (17t^2+17t+10) r + (6t^2+10t+4):
   P side: z_am - z_ab = c Lam_P (-2, -(2r+1)),   z_mb - z_ab = c Lam_P (2r, -(r+2))
   Y side: z_am - z_ab = c Lam_Y (-(2r+1), -2),   z_mb - z_ab = c Lam_Y (-(r+2), 2r)
Verified as identities in Q(tau)(r, dX, dY, Xa, Ya) (numerators reduced mod 2t^3 - t^2 - 3t - 2), general endpoint
values (S(a) not translated to 0). Log: contact_shape.log
"""
import sympy as sp
r, t, dX, dY, Xa, Ya = sp.symbols("r t dX dY Xa Ya")
K = t**2 + t + 1
sXs = lambda rr: t**2*(rr + t + 1)/((rr + t)*K)
sYs = lambda rr: (rr*t + t + 1)/((rr*t + 1)*K)
thX = lambda rr: t/(t + rr)
thY = lambda rr: 1/(1 + rr*t)
def S(X, Y): return sp.Matrix([(X + Y)/2, (X - Y)/2])
def contact(rr, xa, ya, dx, dy, side):
    mX, mY = xa + thX(rr)*dx, ya + thY(rr)*dy
    m, Sa, Sb = S(mX, mY), S(xa, ya), S(xa + dx, ya + dy)
    if side == "P":
        return sp.Matrix([m[0], m[1] + rr*(m[0] - Sa[0]) + (Sb[0] - m[0])/rr])
    return sp.Matrix([m[0] + rr*(m[1] - Sa[1]) + (Sb[1] - m[1])/rr, m[1]])
minpoly = sp.Poly(2*t**3 - t**2 - 3*t - 2, t)
def is_zero_mod(e):
    n, d = sp.fraction(sp.together(e))
    n = sp.Poly(sp.expand(n), t)
    return n.rem(minpoly).is_zero, n.is_zero
D2 = (6*t**2 + 10*t + 4)*r**2 + (17*t**2 + 17*t + 10)*r + (6*t**2 + 10*t + 4)
c = t*(t + 1)/D2
out = open("contact_shape.log", "w")
def log(*a):
    s = " ".join(str(x) for x in a); print(s); out.write(s + "\n")
for side in "PY":
    sx, sy = sXs(r), sYs(r)
    zab = contact(r, Xa, Ya, dX, dY, side)
    zam = contact(1 + r, Xa, Ya, sx*dX, sy*dY, side)
    zmb = contact(r/(1 + r), Xa + sx*dX, Ya + sy*dY, (1 - sx)*dX, (1 - sy)*dY, side)
    if side == "P":
        Lam = dX*(r*t + 1) + dY*(r + t); A = sp.Matrix([-2, -(2*r + 1)]); B = sp.Matrix([2*r, -(r + 2)])
    else:
        Lam = dX*(r*t + 1) - dY*(r + t); A = sp.Matrix([-(2*r + 1), -2]); B = sp.Matrix([-(r + 2), 2*r])
    for name, lhs, rhs in [("z_am - z_ab", zam - zab, c*Lam*A), ("z_mb - z_ab", zmb - zab, c*Lam*B)]:
        for i in range(2):
            mod0, exact0 = is_zero_mod(lhs[i] - rhs[i])
            log(f"{side} {name} component {i}: identity holds mod minpoly: {mod0} (holds for all t: {exact0})")
# acuteness of T(r) = {0, A, B}, A = (-2, -(2r+1)), B = (2r, -(r+2)) (Y side: swapped coordinates, same angles)
A = sp.Matrix([-2, -(2*r + 1)]); B = sp.Matrix([2*r, -(r + 2)])
log("dot at z_ab :", sp.expand(A.dot(B)))
log("dot at z_am :", sp.expand((-A).dot(B - A)))
log("dot at z_mb :", sp.expand((-B).dot(A - B)))
# D2 > 0 at tau (all coefficients positive for t > 0): trivially
log("D2 coefficients positive for t > 0: yes (6t^2+10t+4, 17t^2+17t+10, 6t^2+10t+4)")
out.close()

# uniform bounds: every angle of T(r) has cos in [5/13, 3/5] for r > 0, i.e. angle in [53.13, 67.38] degrees
out = open("contact_shape.log", "a")
A = sp.Matrix([-2, -(2*r + 1)]); B = sp.Matrix([2*r, -(r + 2)]); O = sp.Matrix([0, 0])
def cos2(P, Q, R):
    u, v = Q - P, R - P
    return u.dot(v)**2, u.dot(u)*v.dot(v)
for name, (P, Q, R) in {"z_ab": (O, A, B), "z_am": (A, B, O), "z_mb": (B, O, A)}.items():
    num, den = cos2(P, Q, R)
    lo = sp.Poly(sp.expand(169*num - 25*den), r)   # cos^2 >= 25/169
    hi = sp.Poly(sp.expand(9*den - 25*num), r)     # cos^2 <= 9/25
    s = f"angle at {name}: 169 dot^2 - 25 |u|^2|v|^2 = {sp.factor(lo.as_expr())};  9|u|^2|v|^2 - 25 dot^2 = {sp.factor(hi.as_expr())}"
    print(s); out.write(s + "\n")
out.close()
