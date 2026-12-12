"""L11: unit-interval part of (II) on the Y side. Exits nonzero on failure. Log: yunit_contacts.log.

For I_n = [-n-1, -n] normalised as in yside_hex_proof.py Part 4 (dX + dY = 1, q = q_n in (0, q_0], S(-n-1) = 0,
r = 1), with C the open cone of directions (0, 135) deg: the three contacts of the root hexagon (z_ab, z_am, z_mb)
lie strictly inside 0 + C and strictly outside S(-n) + closure(C).
Use: Part 4 of yside_hex_proof.py gives U(I_m) subset S(-n-1) + C^c for m > n and U(I_m) subset S(-m-1) +
closure(C) subset S(-n) + closure(C) for m < n. So no root contact of I_n lies in another unit container. Deeper
contacts of I_n lie in the interior of a container inside U(I_n) (S3 of ystrict_proof.py), hence outside every other
unit container, whose interiors are disjoint from U(I_n).
Certificates: 1D Bernstein in s = q/q_0 on [0, 1] (exact mod the cubic) with exact endpoint signs (strict).
"""
import os, sys
import sympy as sp
from certify import Cert, s, t, TAU
from flint import arb

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "yunit_contacts.log"), "w")
FAIL = []
def log(*a):
    x = " ".join(str(v) for v in a); print(x); out.write(x + "\n"); out.flush()
def check(cond, msg):
    log(("  ok   " if cond else "  FAIL ") + msg)
    if not cond: FAIL.append(msg)
CUB = 2 * t**3 - t**2 - 3 * t - 2
def arbval(e):
    n, d = sp.fraction(sp.together(e))
    def ev(p):
        p = sp.Poly(sp.rem(sp.expand(p), CUB, t), t); v = arb(0)
        for (k,), c in p.terms():
            c = sp.Rational(c); v += arb(int(c.p)) / int(c.q) * TAU**k
        return v
    return ev(n) / ev(d)
K = t**2 + t + 1; lam = t**2 / K; mu = 1 / K; X0 = (t + 1) / (t**2 + 1); Y0 = 1 - X0
q0 = Y0 * (1 - mu) / (X0 * (1 - lam) + Y0 * (1 - mu))
q = q0 * s
dX, dY = 1 - q, q
r = sp.Integer(1)
def Spt(X, Y): return ((X + Y) / 2, (X - Y) / 2)
thX = t / (t + r); thY = 1 / (1 + r * t)
m = Spt(thX * dX, thY * dY); Sb = Spt(dX, dY)
z = (m[0] + r * m[1] + (Sb[1] - m[1]) / r, m[1])
D2 = (6 * t**2 + 10 * t + 4) * r**2 + (17 * t**2 + 17 * t + 10) * r + (6 * t**2 + 10 * t + 4)
sc = t * (t + 1) / D2 * (dX * (r * t + 1) - dY * (r + t))
H = [(0, 0), (-1, -r), (-2, -(2 * r + 1)), (r - 1, -2 * (r + 1)), (2 * r, -(r + 2)), (r, -1)]
hx = [(z[0] + sc * h[1], z[1] + sc * h[0]) for h in H]
C = Cert(maxdepth=14)
def strict_pos(ex):
    ex = sp.together(ex)
    ok, _ = C.nonneg(ex)
    return ok and bool(arbval(ex.subs(s, 0)) > 0) and bool(arbval(ex.subs(s, 1)) > 0)
from fractions import Fraction as Fr
def strict_pos_iv(ex, lo, hi):
    ex = sp.together(ex)
    ok, _ = C.nonneg(ex, Fr(int(sp.Rational(lo).p), int(sp.Rational(lo).q)), Fr(int(sp.Rational(hi).p), int(sp.Rational(hi).q)))
    return ok and bool(arbval(ex.subs(s, lo)) > 0) and bool(arbval(ex.subs(s, hi)) > 0)
for nm, p in (("z_ab", hx[0]), ("z_am", hx[2]), ("z_mb", hx[4])):
    check(strict_pos(p[1]), f"{nm}: eta > S_eta(-n-1) (strictly inside the open cone at S(-n-1), first side)")
    check(strict_pos(p[0] + p[1]), f"{nm}: xi + eta > 0 (second side)")
    ea = Sb[1] - p[1]; eb = (Sb[0] + Sb[1]) - (p[0] + p[1])
    a = strict_pos(ea); b = strict_pos(eb)
    if a or b:
        check(True, f"{nm}: strictly outside the closed cone at S(-n) ({'eta < S_eta(-n)' if a else 'xi + eta < X(-n)'})")
    else:
        done = None
        for sp_ in (sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(3, 5)):
            for (e1, e2, l1, l2) in ((ea, eb, "eta < S_eta(-n)", "xi + eta < X(-n)"), (eb, ea, "xi + eta < X(-n)", "eta < S_eta(-n)")):
                ok1 = strict_pos_iv(e1, 0, sp_); ok2 = strict_pos_iv(e2, sp_, 1)
                if ok1 and ok2: done = f"{l1} for q/q0 in [0, {sp_}], {l2} on [{sp_}, 1]"; break
            if done: break
        check(done is not None, f"{nm}: strictly outside the closed cone at S(-n) ({done})")
log(f"RESULT: {'ALL CHECKS PASSED' if not FAIL else str(len(FAIL)) + ' FAILED'}")
out.close()
sys.exit(1 if FAIL else 0)
