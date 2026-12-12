"""L11: (G2) P side for the LPS fill HEXAGONS Z = z_ab + c Lam_P H(r) (L10 Thm 5), c = tau(tau+1)/D2(r).
Exits nonzero on failure. Log: pside_hex_proof.log.  Engine: certify.py (exact mod the cubic + Bernstein + arb).

Pure modes in the shear frames of pside_proof.py (X: (2xi, 2(eta - xi)), Y: (2xi, 2(eta + xi))): seam (0,0)-(1,0),
children A_L p = sigma p, A_R p = (sigma, 0) + (1 - sigma) p. Container Pi_Z = conv{(0,0), (1,0), B, c_b, z_ab, c_a, A}
with A = line(z_am, c_a) at x = 0, B = line(c_b, z_mb) at x = 1 (as for the wall, sec. 1.5).
Common normals: Z_X and Z_Y are positive homothets in real coordinates (both c Lam_P H(r), Lam_P > 0 in both modes),
so the separating side lines of Z have the same real direction in both modes; the shears preserve orientation and
vertical lines.
"""
import os, sys
import sympy as sp
from certify import Cert, s, t, reduce_t

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "pside_hex_proof.log"), "w")
FAIL = []
def log(*a):
    x = " ".join(str(v) for v in a); print(x); out.write(x + "\n"); out.flush()
def check(cond, msg):
    log(("  ok   " if cond else "  FAIL ") + msg)
    if not cond: FAIL.append(msg)
def is_zero(e): return reduce_t(sp.numer(sp.together(e))) == 0

r = sp.symbols("r", positive=True)
K = t**2 + t + 1
sX = t**2 * (r + t + 1) / ((r + t) * K); sY = (r * t + t + 1) / ((r * t + 1) * K)
thX = t / (t + r); thY = 1 / (1 + r * t)
D2 = (6 * t**2 + 10 * t + 4) * r**2 + (17 * t**2 + 17 * t + 10) * r + (6 * t**2 + 10 * t + 4)
cc = t * (t + 1) / D2
M = sp.Matrix
def Hvec(rr): return [M([0, 0]), M([-1, -rr]), M([-2, -(2 * rr + 1)]), M([rr - 1, -2 * (rr + 1)]), M([2 * rr, -(rr + 2)]), M([rr, -1])]
shear = {"X": lambda p: M([2 * p[0], 2 * (p[1] - p[0])]), "Y": lambda p: M([2 * p[0], 2 * (p[1] + p[0])])}
zab_f = {"X": lambda rr: M([t / (t + rr), (rr * t + 1) / (t + rr)]), "Y": lambda rr: M([1 / (1 + rr * t), (rr + t) / (1 + rr * t)])}
LamP = {"X": lambda rr: rr * t + 1, "Y": lambda rr: rr + t}
sig = {"X": sX, "Y": sY}
def hexagon(mode, rr):
    z = zab_f[mode](rr); sc = cc.subs(r, rr) * LamP[mode](rr)
    return [(z + shear[mode](sc * h)).applyfunc(sp.together) for h in Hvec(rr)]
def line_at_x(p, q, x): return sp.together(p[1] + (q[1] - p[1]) / (q[0] - p[0]) * (x - p[0]))
def container(mode, rr):
    zab, ca, zam, cm, zmb, cb = hexagon(mode, rr)
    return [M([0, 0]), M([1, 0]), M([1, line_at_x(cb, zmb, 1)]), cb, zab, ca, M([0, line_at_x(zam, ca, 0)])]
def cross(u, v): return u[0] * v[1] - u[1] * v[0]
def orient(p, q, x): return sp.together(cross(q - p, x - p))
rs = s / (1 - s)
C = Cert(maxdepth=14)
def nn(e):
    ok, txt = C.nonneg(sp.together(e.subs(r, rs))); return ok, txt
def strict(e):
    ok, txt = nn(e); return ok and "exact" not in txt, txt

for mode in "XY":
    log(f"=== {mode} mode ===")
    g = sig[mode]
    AL = lambda p: (g * p).applyfunc(sp.together)
    AR = lambda p: (M([g, 0]) + (1 - g) * p).applyfunc(sp.together)
    Zh = hexagon(mode, r); zab, ca, zam, cm, zmb, cb = Zh
    hL = hexagon(mode, 1 + r); hR = hexagon(mode, r / (1 + r))
    check(all(is_zero(e) for e in AL(hL[0]) - zam) and all(is_zero(e) for e in AR(hR[0]) - zmb),
          "hexagon contacts z_am, z_mb = children's z_ab (L10 Thm 2 contact formulas reproduced exactly mod the cubic)")
    ok1, _ = nn(g - zam[0]); ok2, _ = nn(zmb[0] - g)
    check(ok1 and ok2, "z_am.x <= sigma <= z_mb.x: the vertical through S(m) crosses Z (used for the side region (2))")
    V = container(mode, r); n = len(V)
    for i in range(n):
        ok, txt = nn(orient(V[i], V[(i + 1) % n], V[(i + 2) % n])); check(ok, f"(i) Pi_Z convex at vertex {(i + 1) % n}: {txt}")
    groups = [("Z", Zh), ("L", [AL(p) for p in container(mode, 1 + r)]), ("R", [AR(p) for p in container(mode, r / (1 + r))])]
    for name, pts in groups:
        for j, p in enumerate(pts):
            res = [nn(orient(V[i], V[(i + 1) % n], p)) for i in range(n)]
            check(all(o for o, _ in res), f"(ii) {name}{j} inside Pi_Z")
    for (name, pts, a, on) in (("L", groups[1][1], zam, (3, 4)), ("R", groups[2][1], zmb, (4, 5))):
        sg = -1 if name == "L" else 1
        for j, p in enumerate(Zh):
            ok, txt = nn(-sg * orient(a, cm, p)); check(ok, f"(iii) Z{j} on the closed Z-side of line {'z_am' if name == 'L' else 'z_mb'} c_m")
        for j, p in enumerate(pts):
            e = sg * orient(a, cm, p)
            if j in on: check(is_zero(e), f"(iii') {name}{j} exactly on the line")
            else:
                ok, txt = strict(e); check(ok, f"(iii') {name}{j} strictly beyond the line")
    for j, p in enumerate(groups[1][1]):
        ok, _ = nn(g - p[0]); check(ok, f"(iv) L{j}: x <= sigma")
    for j, p in enumerate(groups[2][1]):
        ok, _ = nn(p[0] - g); check(ok, f"(iv) R{j}: x >= sigma")
    for j, p in enumerate(Zh):
        ok1, _ = strict(p[0]); ok2, _ = strict(1 - p[0]); ok3, _ = strict(p[1])
        check(ok1 and ok2 and ok3, f"(v) Z{j}: 0 < x < 1 and y > 0 strictly")

log("common normals: z_am - c_m and z_mb - c_m are parallel with the same orientation in both modes (real coords)")
def real(mode, p): return M([p[0] / 2, (p[1] + p[0]) / 2]) if mode == "X" else M([p[0] / 2, (p[1] - p[0]) / 2])
for (i, j, nm) in ((2, 3, "z_am - c_m"), (4, 3, "z_mb - c_m")):
    dx_ = real("X", hexagon("X", r)[i] - hexagon("X", r)[j]); dy_ = real("Y", hexagon("Y", r)[i] - hexagon("Y", r)[j])
    check(is_zero(cross(dx_, dy_)), f"{nm}: parallel in X and Y modes")
    ok, _ = nn(dx_.dot(dy_)); check(ok, f"{nm}: same orientation")
log(f"cover: {C.cells} Bernstein cells; smallest certified coefficient {C.minpos:.3e}")
log(f"RESULT: {'ALL CHECKS PASSED' if not FAIL else str(len(FAIL)) + ' FAILED'}")
out.close()
sys.exit(1 if FAIL else 0)
