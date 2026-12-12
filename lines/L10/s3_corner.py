"""S3 corner (L11 sec. 3.8): right child's z_mb, i.e. the contact of (m', b), m' = m (+) b, of a Y-side node [a, b] with
r = k_b/k_a -> 0. Exact expansion of z - S(b) in r, in L11's normalisation dX = 1 - q, dY = q (q = dY/(dX + dY)), versus
the container edge directions at S(b): horizontal (S(b) -> B) and the edge B -> Z direction (r + 2, -2r) (T's edge at z_ab).
Log: s3_corner.log"""
import sympy as sp
r, q, t = sp.symbols("r q t", positive=True)
K = t**2 + t + 1
sX = lambda rr: t**2*(rr + t + 1)/((rr + t)*K)
sY = lambda rr: (rr*t + t + 1)/((rr*t + 1)*K)
dX, dY = 1 - q, q
rR = r/(1 + r); dXR, dYR = (1 - sX(r))*dX, (1 - sY(r))*dY
R = rR/(1 + rR); dx, dy = (1 - sX(rR))*dXR, (1 - sY(rR))*dYR          # interval [m', b]
E = dx/(t + R) - t*dy/(1 + R*t)
eta = -R*E/2
xi = -(R/2)*(dx/(t + R) + t*dy/(1 + R*t)) + R*(-R*E/2 + (dx - dy)/2) + E/2
TAU = sp.nsolve(2*t**3 - t**2 - 3*t - 2, t, 1.7)
out = open("s3_corner.log", "w")
def log(*a):
    s = " ".join(str(x) for x in a); print(s); out.write(s + "\n")
E0 = sp.simplify(E.subs(r, 0))
log("E at r = 0:", sp.factor(E0), "  (E < 0 iff the contact approaches S(b) from the left)")
log("E(r=0) = 0 at q* =", sp.solve(sp.Eq(E0, 0), q))
ratio = sp.simplify(eta/(-xi))
ser = sp.series(ratio, r, 0, 3).removeO()
c1 = sp.simplify(ser.coeff(r, 1)); c2 = sp.simplify(ser.coeff(r, 2))
log("eta/|xi| = c1 r + c2 r^2 + O(r^3) with c1 =", c1, ";  c2 =", sp.factor(c2))
edge = sp.series(2*r/(r + 2), r, 0, 3).removeO()
log("container edge B->Z slope ratio 2r/(r+2) =", edge)
for qq in [0.05, 0.2, 0.4, 0.6, 0.8, 0.95]:
    log(f"q = {qq}: c2 = {float(c2.subs({q: qq, t: TAU})):.6f} (edge: -0.5);  E(0) = {float(E0.subs({q: qq, t: TAU})):+.5f}")
out.close()
