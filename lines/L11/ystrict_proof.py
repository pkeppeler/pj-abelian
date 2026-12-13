"""L11: (II) for the Y side: contact points of distinct Farey pairs are distinct (point-level strict facts S1-S4,
on the REAL parameter set: Q = rho (r+tau)/(r tau+1) in {rho_0 tau^(2j)} (L10 Thm 4), covered by the 2D region
j <= -3 (Q <= rho_0 tau^-6, which is exactly band 0), the curves j = -2, ..., 3 (j = -2, -1 coincide exactly with the
transition curves P4, L4) and the 2D region j >= 4 (Q >= rho_0 tau^8); split per L10 NOTES 12.2). Fan validity: the
three-arc winding test (referee 3b) plus a STRICT check on each real piece that every fan-triangle orientation and
the exterior-wedge orientation is > 0 (referee 3b, degenerate-fan audit). Also re-certifies Lemma Y (ii)/(iii) on the
real pieces with these fans (adopted from referee 3b's degenerate_fix.py), so interior-disjointness on the real set
does not depend on yside_hex_proof.py's band boundaries or on any continuity argument. With the interior-disjointness of
yside_hex_proof.py and the fill reduction (fills meet dZ only at contacts), this gives fill-level (1a)/(1b).
Log: ystrict_proof.log.  Base (containers, bands) copied from yside_hex_proof.py:

L11: (G2) Y side for the LPS fill HEXAGONS Z = z_ab + c Lam_Y swap(H(r)) (L10 Thm 5), adapted from
yside_proof.py (which treats the contact triangles). Log: ystrict_proof.log. Differences: containers are octagons
S(a), A, c_a, z_ab, c_b, B, S(b), Ap (A on the line through c_a with direction (r+1, 1) at eta = S_eta(a), B on the
line through c_b with direction (r+1, -r) at eta = S_eta(b): the side lines of Z at z_am and z_mb); the fan centre of
each octagon is chosen per band (any vertex for which the fan is certified valid); the piece T is replaced by Z.

Original description (triangle version):
L11 task 3: (G2) on the Y side, by non-convex (star-shaped hexagon) containers over the 2-parameter family.
Exits nonzero on failure.  Log: ystrict_proof.log.  Engines: bern2.py (2D), certify.py (1D).

Normalisation: Farey neighbours a < b, r = k_b/k_a = s/(1-s), increments dX = 1 - q, dY = q (q = dY/(dX+dY) in
[0,1]), S(a) = 0, real coordinates (xi, eta). Every subtree point is affine in (dX, dY) (L10 sec. 5), so with
dX + dY = 1 every point below is affine in q for fixed s, and the child configurations are the same construction
with (r', dX', dY', origin) = (1+r, sX dX, sY dY, 0) and (r/(1+r), (1-sX) dX, (1-sY) dY, S(m)).

Container of a node (hexagon, CCW): Sa = S(a), A, Z = z^Y_ab, B, Sb = S(b), Ap, with
  A = Z + lambda u1 on the horizontal eta = S_eta(a),  u1 = (2r+1, 2)   (direction of z_am - z_ab, L10 Thm 2)
  B = Z + mu u2     on the horizontal eta = S_eta(b),  u2 = (r+2, -2r)  (direction of z_mb - z_ab)
  Ap = apex of the 1-Lipschitz box over the seam (slope +1 line through Sa, slope -1 line through Sb).
The hexagon has exactly one reflex vertex v, which moves Sb -> B -> Z -> A -> Sa as q increases; the container is
U = union of the 4 fan triangles (v, V_i, V_{i+1}) (V_1..V_5 the other vertices in CCW order).

The (s, q) square is cut by 11 curves q = g(s) (transitions of the reflex vertex of the node and of both children,
and Lam_Y = 0) into 12 bands; in band k, q = g_k(s) + w (g_{k+1}(s) - g_k(s)), w in [0,1], and every test below is
a polynomial in (s, w) over Q(tau), certified >= 0 on [0,1]^2 by bern2.py.

Lemma Y (every band, all (s, w)): (i) each of U_P, U_L, U_R is a valid fan (4 fan triangles nonnegatively oriented,
exterior wedge at v convex, total fan angle <= 360 deg), so it is a simple star-shaped polygon and its complement is
the union of 5 convex regions (exterior wedge W, and for each fan triangle the part of its cone beyond its outer
edge); (ii) every fan triangle of U_L, U_R and T avoids the interior of each of the 5 complement regions of U_P
(separating line certificates) => U_L, U_R, T subset U_P; (iii) T, U_L, U_R pairwise interior-disjoint (separating
line between every pair of their pieces). All conditions are closed (>= 0), so they extend to band boundaries.
"""
import os, sys, time
import numpy as np
import sympy as sp
import flint
from fractions import Fraction as F
from bern2 import Cert2, CTX, t_, s_, w_, reduce as red
from certify import Cert, TAU

HERE = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(HERE, "ystrict_proof.log"), "w")
FAIL = []
def log(*a):
    x = " ".join(str(v) for v in a); print(x); out.write(x + "\n"); out.flush()
def check(cond, msg):
    log(("  ok   " if cond else "  FAIL ") + msg)
    if not cond: FAIL.append(msg)
T0 = time.time()

# ------------------------------------------------------------------ symbolic points
r, q, t, s = sp.symbols("r q t s")
K = t**2 + t + 1
sXr = t**2 * (r + t + 1) / ((r + t) * K); sYr = (r * t + t + 1) / ((r * t + 1) * K)
def Spt(X, Y): return sp.Matrix([(X + Y) / 2, (X - Y) / 2])
def zY(rr, dX, dY):
    thX = t / (t + rr); thY = 1 / (1 + rr * t)
    m = Spt(thX * dX, thY * dY); Sb = Spt(dX, dY)
    return sp.Matrix([m[0] + rr * m[1] + (Sb[1] - m[1]) / rr, m[1]])
def hexY(rr, dX, dY, o):
    """[z_ab, c_a, z_am, c_m, z_mb, c_b] = z_ab + c Lam_Y swap(H(r))."""
    Z = o + zY(rr, dX, dY)
    D2 = (6 * t**2 + 10 * t + 4) * rr**2 + (17 * t**2 + 17 * t + 10) * rr + (6 * t**2 + 10 * t + 4)
    sc = t * (t + 1) / D2 * (dX * (rr * t + 1) - dY * (rr + t))
    H = [(0, 0), (-1, -rr), (-2, -(2 * rr + 1)), (rr - 1, -2 * (rr + 1)), (2 * rr, -(rr + 2)), (rr, -1)]
    return [Z + sc * sp.Matrix([h[1], h[0]]) for h in H]
def container(rr, dX, dY, o):
    Sa = o; Sb = o + Spt(dX, dY)
    Z, ca, zam, cm, zmb, cb = hexY(rr, dX, dY, o)
    A = ca + (Sa[1] - ca[1]) * sp.Matrix([rr + 1, 1])
    B = cb + (Sb[1] - cb[1]) / (-rr) * sp.Matrix([rr + 1, -rr])
    ax = (Sb[1] + Sb[0] - Sa[1] + Sa[0]) / 2
    Ap = sp.Matrix([ax, Sa[1] + ax - Sa[0]])
    return [Sa, A, ca, Z, cb, B, Sb, Ap]
dX, dY = 1 - q, q
o = sp.zeros(2, 1)
Sm = Spt(sXr * dX, sYr * dY)
HP = container(r, dX, dY, o)
HL = container(1 + r, sXr * dX, sYr * dY, o)
HR = container(r / (1 + r), (1 - sXr) * dX, (1 - sYr) * dY, Sm)
NAMES = {"P": ["Sa", "A", "ca", "Z", "cb", "B", "Sb", "Ap"], "L": ["Sa", "AL", "caL", "ZL", "cbL", "BL", "Sm", "ApL"],
         "R": ["Sm", "AR", "caR", "ZR", "cbR", "BR", "Sb", "ApR"]}
HEXP = hexY(r, dX, dY, o)
PTS = {}
for key, H in (("P", HP), ("L", HL), ("R", HR)):
    for nm, p in zip(NAMES[key], H):
        PTS.setdefault(nm, p)
PTS["cm"] = HEXP[3]
_HL = hexY(1 + r, sXr * dX, sYr * dY, o); _HR = hexY(r / (1 + r), (1 - sXr) * dX, (1 - sYr) * dY, Sm)
PTS["gLam"], PTS["gLmb"], PTS["gRam"], PTS["gRmb"] = _HL[2], _HL[4], _HR[2], _HR[4]
TRI_T = ["Z", "ca", "ZL", "cm", "ZR", "cb"]          # the hexagon Z (z_am = ZL, z_mb = ZR, checked in Part 0)

log("Part 0: exact identities")
def simp0(e): return sp.simplify(sp.together(e)) == 0
check(simp0((HL[0] - HP[0]).norm()) and all(simp0(e) for e in HL[6] - Sm) and all(simp0(e) for e in HR[6] - HP[6]),
      "child endpoints: S_a(L) = S(a), S_b(L) = S_a(R) = S(m), S_b(R) = S(b)")
# T: z_am - z_ab parallel to u1(r), z_mb - z_ab parallel to u2(r) (L10 Thm 2, Y side): exact mod the cubic
cubic = 2 * t**3 - t**2 - 3 * t - 2
def zero_mod_cubic(e):
    n = sp.numer(sp.together(e)); return sp.rem(sp.expand(n), cubic, t) == 0
check(all(zero_mod_cubic(e) for e in HEXP[2] - PTS["ZL"]) and all(zero_mod_cubic(e) for e in HEXP[4] - PTS["ZR"]),
      "hexagon contacts z_am, z_mb (from H(r)) = the children's z_ab (from L10 sec. 2.1), exact mod the cubic")
lam_s = t**2 / K; mu_s = 1 / K
check(zero_mod_cubic(7 * lam_s**3 - 10 * lam_s**2 + 11 * lam_s - 4), "lam = tau^2/(tau^2+tau+1), i.e. lam/mu = tau^2 (exact)")

# ------------------------------------------------------------------ homogeneous flint polynomials in (t, s, q)
CQ = flint.fmpq_mpoly_ctx.get(("t", "s", "q"), "lex")
tq, sq, qq = CQ.gens()
def to_flint(expr, C, gens):
    P = sp.Poly(sp.expand(expr), t, s, q)
    res = C.from_dict({}) if hasattr(C, "from_dict") else 0 * gens[0]
    acc = 0 * gens[0]
    for (a, b, c), co in P.terms():
        co = sp.Rational(co)
        acc += flint.fmpq(int(co.p), int(co.q)) * gens[0]**a * gens[1]**b * gens[2]**c
    return acc
HOM = {}
for nm, p in PTS.items():
    x = sp.together(p[0].subs(r, s / (1 - s))); y = sp.together(p[1].subs(r, s / (1 - s)))
    nx, dx_ = sp.fraction(sp.factor(x)); ny, dy_ = sp.fraction(sp.factor(y))
    Wd = sp.lcm(dx_, dy_)
    X = sp.cancel(nx * Wd / dx_); Y = sp.cancel(ny * Wd / dy_)
    assert not Wd.has(q), nm
    HOM[nm] = (to_flint(X, CQ, (tq, sq, qq)), to_flint(Y, CQ, (tq, sq, qq)), to_flint(Wd, CQ, (tq, sq, qq)), Wd)
log(f"  {len(HOM)} named points, homogeneous (X, Y, W) with W free of q")

log("Part 1: signs of the homogeneous weights W on s in (0,1) (1D certificates)")
C1 = Cert(maxdepth=14)
WSIGN = {}
for nm, (_, _, _, Wd) in HOM.items():
    ok, txt = C1.nonneg(Wd.subs(t, t))
    if ok: WSIGN[nm] = 1
    else:
        ok, txt = C1.nonneg(-Wd); WSIGN[nm] = -1
    check(ok, f"W[{nm}] has constant sign {WSIGN[nm]:+d} on (0,1)")

# ------------------------------------------------------------------ tests as polynomials in (t, s, q)
_cache = {}
def crossdiff(a, b, c, d):
    """sign-normalised polynomial with the sign of cross(b - a, d - c) on (0,1); q-degree <= 2."""
    key = (a, b, c, d)
    if key in _cache: return _cache[key]
    Xa, Ya, Wa, _ = HOM[a]; Xb, Yb, Wb, _ = HOM[b]; Xc, Yc, Wc, _ = HOM[c]; Xd, Yd, Wd, _ = HOM[d]
    ux, uy = Xb * Wa - Xa * Wb, Yb * Wa - Ya * Wb
    vx, vy = Xd * Wc - Xc * Wd, Yd * Wc - Yc * Wd
    sg = WSIGN[a] * WSIGN[b] * WSIGN[c] * WSIGN[d]
    p = (ux * vy - uy * vx) * sg
    _cache[key] = p
    return p
def orient(a, b, x): return crossdiff(a, b, a, x)

# ------------------------------------------------------------------ bands
log("Part 2: band structure")
def trans_polys(H):
    Sa, A, Z, B, Sb, Ap = H
    return {"1": (A, Sa, 0), "2": (Z, Sa, 1), "3": (Z, Sb, 1), "4": (Sb, B, 0)}
def lin_coeffs(nm1, nm2, comp):
    """c0 + c1 q with sign of (coord(nm1) - coord(nm2)), comp 0 = xi, 1 = eta (times positive weights)."""
    X1, Y1, W1, _ = HOM[nm1]; X2, Y2, W2, _ = HOM[nm2]
    p = ((X1 * W2 - X2 * W1) if comp == 0 else (Y1 * W2 - Y2 * W1)) * (WSIGN[nm1] * WSIGN[nm2])
    d = {}
    for mon, c in zip(p.monoms(), p.coeffs()):
        d.setdefault(mon[2], {})[(mon[0], mon[1])] = c
    assert set(d) <= {0, 1}
    mk = lambda dd: sum((flint.fmpq(c) * tq**i * sq**j for (i, j), c in dd.items()), 0 * tq)
    return mk(d.get(0, {})), mk(d.get(1, {}))
CURVES = {}
for key in "PLR":
    nm = NAMES[key]
    CURVES[key + "1"] = lin_coeffs(nm[1], nm[0], 0)    # A_xi - Sa_xi
    CURVES[key + "2"] = lin_coeffs(nm[2], nm[0], 1)    # ca_eta - Sa_eta
    CURVES[key + "3"] = lin_coeffs(nm[4], nm[6], 1)    # cb_eta - Sb_eta
    CURVES[key + "4"] = lin_coeffs(nm[6], nm[5], 0)    # Sb_xi - B_xi
LY = ((1 - qq) * (sq * tq + 1 - sq) - qq * (sq + tq * (1 - sq)))      # (1-s) Lam_Y, positive factor dropped
dLY = {}
for mon, c in zip(LY.monoms(), LY.coeffs()): dLY.setdefault(mon[2], {})[(mon[0], mon[1])] = c
mk = lambda dd: sum((flint.fmpq(c) * tq**i * sq**j for (i, j), c in dd.items()), 0 * tq)
CURVES["LamY"] = (mk(dLY.get(0, {})), mk(dLY.get(1, {})))
def lam_curve(dXf, dYf, rr):
    """Lam_Y of a child, (1-q) dXf (rr t + 1) - q dYf (rr + t), as c0 + c1 q in (t, s) (numerator, sign kept)."""
    e = sp.together(((1 - q) * dXf * (rr * t + 1) - q * dYf * (rr + t)).subs(r, s / (1 - s)))
    nmr, dnm = sp.fraction(sp.factor(e))
    okd, _ = C1.nonneg(dnm)
    if not okd:
        okd, _ = C1.nonneg(-dnm); nmr = -nmr
    check(okd, "child Lam_Y curve: denominator of constant sign on (0,1)")
    P_ = to_flint(sp.expand(nmr), CQ, (tq, sq, qq))
    d = {}
    for mon, c in zip(P_.monoms(), P_.coeffs()): d.setdefault(mon[2], {})[(mon[0], mon[1])] = c
    assert set(d) <= {0, 1}
    return (mk(d.get(0, {})), mk(d.get(1, {})))
CURVES["LamL"] = lam_curve(sXr, sYr, 1 + r)
rho0_ = (1 - t / (t**2 + t + 1) * t) if False else None
Kt_ = t**2 + t + 1; lam__ = t**2 / Kt_; mu__ = 1 / Kt_; X0__ = (t + 1) / (t**2 + 1); Y0__ = 1 - X0__
RHO0 = Y0__ * (1 - mu__) / (X0__ * (1 - lam__))       # rho of [-1, 0] (r = 1, so Q = rho there)
def q_curve(cQ):
    """Q = cQ  <=>  q (r + t) - cQ (1 - q)(r t + 1) = 0, linear in q (times (1-s) and the denominator of cQ)."""
    e = sp.together((q * (r + t) - cQ * (1 - q) * (r * t + 1)).subs(r, s / (1 - s)))
    nmr, dnm = sp.fraction(sp.factor(e))
    okd, _ = C1.nonneg(dnm)
    if not okd:
        okd, _ = C1.nonneg(-dnm); nmr = -nmr
    check(okd, "Q-curve: denominator of constant sign on (0,1)")
    P_ = to_flint(sp.expand(nmr), CQ, (tq, sq, qq))
    d = {}
    for mon, c in zip(P_.monoms(), P_.coeffs()): d.setdefault(mon[2], {})[(mon[0], mon[1])] = c
    return (mk(d.get(0, {})), mk(d.get(1, {})))
CURVES["LamR"] = lam_curve(1 - sXr, 1 - sYr, r / (1 + r))
CURVES["Qlo"] = q_curve(RHO0 / t**2); CURVES["Q0"] = q_curve(RHO0); CURVES["Q1"] = q_curve(RHO0 * t**2); CURVES["Qhi"] = q_curve(RHO0 * t**4)
CURVES["Qm2"] = q_curve(RHO0 / t**4); CURVES["Qm3"] = q_curve(RHO0 / t**6); CURVES["Q3"] = q_curve(RHO0 * t**6); CURVES["Q4"] = q_curve(RHO0 * t**8)
CUBQ = 2 * tq**3 - tq**2 - 3 * tq - 2
def tosym(p):
    return sum(sp.Rational(int(c.p), int(c.q)) * t**m[0] * s**m[1] * q**m[2] for m, c in zip(p.monoms(), p.coeffs()))
ORDER = ["R4", "P4", "R3", "Qlo", "L4", "LamR", "P3", "R2", "Q0", "LamY", "L3", "P2", "Q1", "LamL", "R1", "L2", "Qhi", "P1", "Q3", "L1", "Q4"]
for nm in ORDER:
    c0, c1 = CURVES[nm]
    ok, txt = C1.nonneg(tosym(c1)); sg = 1
    if not ok: ok, txt = C1.nonneg(-tosym(c1)); sg = -1
    check(ok, f"curve {nm}: q-coefficient has constant sign {sg:+d} on (0,1) (so g = -c0/c1 is well defined)")
    CURVES[nm] = (c0 * sg, c1 * sg)
# g = -c0/c1 with c1 > 0 now. Boundaries: q = 0 -> (0, 1); q = 1 -> (-1, 1)
BOUND = [(0 * tq, 1 + 0 * tq)] + [CURVES[nm] for nm in ORDER] + [(-1 + 0 * tq, 1 + 0 * tq)]
for k in range(len(BOUND) - 1):
    (a0, a1), (b0, b1) = BOUND[k], BOUND[k + 1]
    # g_{k+1} - g_k = (-b0 a1 + a0 b1)/(a1 b1) >= 0
    ok, txt = C1.nonneg(tosym(a0 * b1 - b0 * a1))
    check(ok, f"band {k}: lower boundary <= upper boundary on [0,1]")
NB = len(BOUND) - 1

def band_poly(p, k):
    """substitute q = g_k (1-w) + g_{k+1} w into p (q-degree <= 2), times Qd^2 > 0; result in CTX (t, s, w)."""
    (a0, a1), (b0, b1) = BOUND[k], BOUND[k + 1]
    emb = lambda f: f.compose(t_, s_, 0 * t_, ctx=CTX) if False else None
    # convert (t,s) polys to CTX
    def conv(f):
        g = 0 * t_
        for m, c in zip(f.monoms(), f.coeffs()):
            g += flint.fmpq(c) * t_**m[0] * s_**m[1] * w_**m[2]
        return g
    A0, A1, B0, B1 = conv(a0), conv(a1), conv(b0), conv(b1)
    Qn = -A0 * B1 * (1 - w_) - B0 * A1 * w_
    Qd = A1 * B1
    parts = {}
    for m, c in zip(p.monoms(), p.coeffs()):
        parts.setdefault(m[2], 0 * t_)
        parts[m[2]] += flint.fmpq(c) * t_**m[0] * s_**m[1]
    res = 0 * t_
    for e, f in parts.items():
        assert e <= 2
        res += f * Qn**e * Qd**(2 - e)
    return res

# ------------------------------------------------------------------ relations and certificates
NV = 8
CUR = {}          # per real piece: the vertex list of each container (a coincident vertex dropped on its curve)
def verts(key): return CUR.get(key, NAMES[key])
def fan(key, k):
    nm = verts(key); n_ = len(nm)
    v = nm[k]; Vs = [nm[(k + i) % n_] for i in range(1, n_)]
    return v, Vs
def splits(nang): return [(a, b) for a in range(1, nang) for b in range(a + 1, nang)]
SPLITS = splits(6)
def tests_valid(v, Vs, pair):
    """fan triangles >= 0, exterior wedge convex, and the fan angles split into three consecutive arcs each of total
    angle <= 180 deg (cross(V_p - v, V_j - v) >= 0 for all j in the arc): total angle in [180, 360], winding 1
    (referee 3b, B2). Works for any number of vertices."""
    nang = len(Vs) - 1
    T = [("o", v, Vs[i], Vs[i + 1], 1) for i in range(nang)]
    T.append(("o", v, Vs[-1], Vs[0], 1))                # exterior wedge at v convex
    a, b = splits(nang)[pair]
    for (p, q) in ((0, a), (a, b), (b, nang)):            # each arc of consecutive fan angles <= 180 deg
        for j in range(p + 2, q + 1):
            T.append(("o", v, Vs[p], Vs[j], 1))
    return T
def dist2(a, b):
    """positive multiple of |b - a|^2 (homogeneous weights cleared)."""
    Xa, Ya, Wa, _ = HOM[a]; Xb, Yb, Wb, _ = HOM[b]
    return (Xb * Wa - Xa * Wb)**2 + (Yb * Wa - Ya * Wb)**2
def poly_of(test):
    if test[0] == "n":
        return dist2(test[1], test[2]) if test[1] != test[2] else None
    if test[0] == "o":
        _, a, b, x, sg = test
        if x in (a, b) or a == b: return None
        return orient(a, b, x) * sg
    _, a, b, c, d, sg = test
    return crossdiff(a, b, c, d) * sg
def region_list(v, Vs):
    regs = [("E", v, Vs[i], Vs[i + 1]) for i in range(len(Vs) - 1)] + [("W", v, Vs[-1], Vs[0])]
    return regs
def cands_region(tau, reg):
    kind, v, P1, P2 = reg
    hs = [(v, P1, 1), (v, P2, -1), (P1, P2, -1)] if kind == "E" else [(v, P1, 1), (v, P2, -1)]
    C = []
    for (a, b, sg) in hs:
        C.append([("o", a, b, x, -sg) for x in tau])
    verts = [P1, P2] if kind == "E" else [v]
    k_ = len(tau)
    for i in range(k_):
        a, b = tau[i], tau[(i + 1) % k_]
        for sg in (1, -1):
            C.append([("o", a, b, c, sg) for c in tau] + [("o", a, b, x, -sg) for x in verts] +
                     [("d", a, b, v, P1, -sg), ("d", a, b, v, P2, -sg)])
    return C
def cands_tri(t1, t2):
    C = []
    for tri in (t1, t2):
        for i in range(len(tri)):
            a, b = tri[i], tri[(i + 1) % len(tri)]
            for sg in (1, -1):
                C.append([("o", a, b, x, sg) for x in t1] + [("o", a, b, y, -sg) for y in t2])
    return C

def cands_region_lines(tau, reg):
    """fallback: line through two named points with tau on one closed side, region vertices and recession
    directions on the other."""
    kind, v, P1, P2 = reg
    verts = [P1, P2] if kind == "E" else [v]
    pool = sorted(HOM); C = []
    for i in range(len(pool)):
        for j in range(i + 1, len(pool)):
            a, b = pool[i], pool[j]
            for sg in (1, -1):
                C.append([("o", a, b, x, sg) for x in tau] + [("o", a, b, x, -sg) for x in verts] +
                         [("d", a, b, v, P1, -sg), ("d", a, b, v, P2, -sg)])
    return C

def cands_lines(t1, t2):
    """fallback: separating lines through any two named points (not only edges of t1, t2)."""
    pool = sorted(HOM)
    C = []
    for i in range(len(pool)):
        for j in range(i + 1, len(pool)):
            a, b = pool[i], pool[j]
            for sg in (1, -1):
                C.append([("o", a, b, x, sg) for x in t1] + [("o", a, b, y, -sg) for y in t2])
    return C

# numeric evaluation (for choosing a certificate only; the proof is the exact certificate)
tauf = float(TAU.mid())
def num_eval(p, S, Wv):
    ds = max((int(m[1]) for m in p.monoms()), default=0); dw = max((int(m[2]) for m in p.monoms()), default=0)
    Cf = np.zeros((ds + 1, dw + 1))
    for m, c in zip(p.monoms(), p.coeffs()):
        Cf[int(m[1]), int(m[2])] += float(c) * tauf ** int(m[0])
    return np.polynomial.polynomial.polyval2d(S, Wv, Cf)
GRID_S = np.concatenate([np.linspace(0, 1, 41), [1e-3, 1 - 1e-3]]); GRID_W = np.linspace(0, 1, 11)
SS, WW = np.meshgrid(GRID_S, GRID_W)

C2 = Cert2(maxdepth=8)
_bp = {}
def bpoly(test, k):
    p = poly_of(test)
    if p is None: return None
    key = (test, k)
    if key not in _bp: _bp[key] = band_poly(p, k)
    return _bp[key]
def margin(cert, k, Smask=None):
    m = np.inf
    for test in cert:
        bp = bpoly(test, k)
        if bp is None: continue
        v = num_eval(red(bp), SS, WW)
        if Smask is not None: v = v[:, Smask]
        sc = np.abs(v).max() + 1e-300
        m = min(m, (v / sc).min())
    return m
def certify_relation(cands, k, s0=F(0), s1=F(1), w0=F(0), w1=F(1), depth=0):
    """try candidates (best numeric margin first) on band k, box [s0,s1] x [w0,w1]; quad-split if needed."""
    mask = (GRID_S >= float(s0) - 1e-12) & (GRID_S <= float(s1) + 1e-12)
    wl = (GRID_W >= float(w0) - 1e-12) & (GRID_W <= float(w1) + 1e-12)
    def marg(c):
        m = np.inf
        for test in c:
            bp = bpoly(test, k)
            if bp is None: continue
            Sg = np.linspace(float(s0), float(s1), 9); Wg = np.linspace(float(w0), float(w1), 9)
            S2, W2 = np.meshgrid(Sg, Wg)
            v = num_eval(red(bp), S2, W2); m = min(m, (v / (np.abs(v).max() + 1e-300)).min())
        return m
    scored = sorted(cands, key=lambda c: -marg(c))
    for cert in scored[:3]:
        if all(C2.nonneg(bpoly(test, k), s0, s1, w0, w1) for test in cert if bpoly(test, k) is not None):
            return [(s0, s1, w0, w1, cert)]
    if depth >= 8: return None
    ms, mw = (s0 + s1) / 2, (w0 + w1) / 2
    res = []
    for (a, b, c, d) in ((s0, ms, w0, mw), (ms, s1, w0, mw), (s0, ms, mw, w1), (ms, s1, mw, w1)):
        x = certify_relation(cands, k, a, b, c, d, depth + 1)
        if x is None: return None
        res += x
    return res

check(((CURVES["Qlo"][0] * CURVES["L4"][1] - CURVES["L4"][0] * CURVES["Qlo"][1]) % CUBQ).is_zero(),
      "curve Q = rho_0/tau^2 coincides exactly with curve L4 (B of the left child = S(m))  [observation]")
for a_, b_ in (("Qm3", "R4"), ("Qm2", "P4")):
    check(((CURVES[a_][0] * CURVES[b_][1] - CURVES[b_][0] * CURVES[a_][1]) % CUBQ).is_zero(),
          f"curve {a_} (Q = rho_0 tau^(2j)) coincides exactly with transition curve {b_}  [observation]")
# real parameter set (L10 Thm 4 and L10 NOTES 12.2): Q in {rho_0 tau^(2j)}. Pieces:
#   j <= -3: the region Q <= rho_0 tau^-6 = band 0 (its top boundary is R4 = Qm3);
#   j = -2, -1, 0, 1, 2, 3: the curves P4 (= Qm2), L4 (= Qlo), Q0, Q1, Qhi, Q3 (zero-width bands);
#   j >= 4: the region Q >= rho_0 tau^8 = the last band [Q4, 1].
# The excluded open pieces contain the non-real degenerate points (Lam_Y = 0 and the S3 corner Q = tau^(+-5)).
ORD_IDX = {nm: i + 1 for i, nm in enumerate(ORDER)}
ACTIVE = [(0, "2D region j < -3 (its top edge j = -3 is the next piece)"), (NB - 1, "2D region j >= 4")]
DROP = {}         # zero-width band index -> (container key, dropped vertex, the vertex it coincides with)
for nm, j, drop in (("R4", -3, ("R", "BR", "Sb")), ("P4", -2, ("P", "B", "Sb")), ("L4", -1, ("L", "BL", "Sm")),
                    ("Q0", 0, None), ("Q1", 1, None), ("Qhi", 2, None), ("Q3", 3, None)):
    i_ = len(BOUND); BOUND += [CURVES[nm], CURVES[nm]]; ACTIVE.append((i_, f"curve j = {j}"))
    if drop: DROP[i_] = drop
log("Part 3 (strict): real parameter set = " + "; ".join(k for _, k in ACTIVE))

def strict_ok(test, k, box, open_edges):
    bp = bpoly(test, k)
    if bp is None: return False
    return C2.positive(bp, *box, open_edges=open_edges)
def nonneg_ok(test, k, box):
    bp = bpoly(test, k)
    return True if bp is None else C2.nonneg(bp, *box)
def certify_strict(cands, k, open_edges, box=(F(0), F(1), F(0), F(1)), depth=0):
    """cands: list of (strict_tests, nonneg_tests). Quad-split boxes; returns number of boxes or None."""
    s0, s1, w0, w1 = box
    def marg(c):
        m = np.inf
        Sg = np.linspace(float(s0), float(s1), 7)[1:-1] if True else None; Wg = np.linspace(float(w0), float(w1), 5)
        S2, W2 = np.meshgrid(Sg, Wg)
        for tst in c[0] + c[1]:
            bp = bpoly(tst, k)
            if bp is None:
                if tst in c[0]: return -np.inf
                continue
            v = num_eval(red(bp), S2, W2); m = min(m, (v / (np.abs(v).max() + 1e-300)).min())
        return m
    for c in sorted(cands, key=lambda c: -marg(c))[:10]:
        if all(strict_ok(tst, k, box, open_edges) for tst in c[0]) and all(nonneg_ok(tst, k, box) for tst in c[1]):
            return 1
    if depth >= 10: return None
    ms, mw = (s0 + s1) / 2, (w0 + w1) / 2
    n = 0
    for b in ((s0, ms, w0, mw), (ms, s1, w0, mw), (s0, ms, mw, w1), (ms, s1, mw, w1)):
        x = certify_strict(cands, k, open_edges, b, depth + 1)
        if x is None: return None
        n += x
    return n

def outside_cands(p, v, Vs):
    """p strictly outside U = union of fan triangles (v; Vs): p strictly inside a complement region, or strictly
    beyond a line through two named points that has all vertices of U on its other closed side."""
    C = []
    for i in range(len(Vs) - 1):
        C.append(([("o", v, Vs[i], p, 1), ("o", v, Vs[i + 1], p, -1), ("o", Vs[i], Vs[i + 1], p, -1)], []))
    C.append(([("o", v, Vs[-1], p, 1), ("o", v, Vs[0], p, -1)], []))
    pool = sorted(HOM)
    for i in range(len(pool)):
        for j in range(i + 1, len(pool)):
            a, b = pool[i], pool[j]
            if p in (a, b): continue
            for sg in (1, -1):
                C.append(([("o", a, b, p, sg)], [("o", a, b, x, -sg) for x in [v] + Vs]))
    return C
def inside_cands(p, v, Vs):
    """p strictly inside U: strictly inside one fan triangle, or inside two adjacent ones across their diagonal."""
    C = []
    for i in range(len(Vs) - 1):
        C.append(([("o", v, Vs[i], p, 1), ("o", Vs[i], Vs[i + 1], p, 1), ("o", Vs[i + 1], v, p, 1)], []))
    for i in range(len(Vs) - 2):
        C.append(([("o", v, Vs[i], p, 1), ("o", v, Vs[i + 2], p, -1), ("o", Vs[i], Vs[i + 1], p, 1),
                   ("o", Vs[i + 1], Vs[i + 2], p, 1)], [("o", v, Vs[i], Vs[i + 2], 1)]))
    # near the fan centre: strictly inside every outer edge and strictly outside the exterior wedge W
    # (then p lies in some closed sector C_i and inside its edge, hence in int U; p != v)
    outer = [("o", Vs[i], Vs[i + 1], p, 1) for i in range(len(Vs) - 1)]
    C.append((outer + [("o", v, Vs[-1], p, -1)], []))
    C.append((outer + [("o", v, Vs[0], p, 1)], []))
    return C

TOT = 0
NLY = 0
for (k, kind) in ACTIVE:
    tb = time.time()
    open_edges = {("s", 0), ("s", 1)}
    if k == 0: open_edges |= {("w", 0), ("w", 1)}   # q = 0 is not real; the top edge (j = -3) is its own piece
    CUR.clear()
    if k in DROP:
        key_, dv, cv = DROP[k]
        Xd = band_poly(HOM[dv][0] * HOM[cv][2] - HOM[cv][0] * HOM[dv][2], k)    # xi(dv) - xi(cv), weights cleared
        Yd = band_poly(HOM[dv][1] * HOM[cv][2] - HOM[cv][1] * HOM[dv][2], k)    # eta(dv) - eta(cv)
        check(red(Xd).is_zero() and red(Yd).is_zero(), f"[{kind} {k}] {dv} = {cv} exactly on this curve: container {key_} is a heptagon here")
        CUR[key_] = [x for x in NAMES[key_] if x != dv]
    if k == NB - 1: open_edges.add(("w", 1))     # q = 1 is not a real parameter
    open_edges = frozenset(open_edges)
    fans = {}
    for key in "PLR":
        nv_ = len(verts(key))
        opts = sorted([(margin(tests_valid(*fan(key, c), pair), k), c, pair) for c in range(nv_) for pair in range(len(splits(nv_ - 2)))], reverse=True)
        best = None
        for (mg, c, pair) in opts[:12]:
            if certify_relation([tests_valid(*fan(key, c), pair)], k) is None: continue
            v_, Vs_ = fan(key, c)
            # strict non-degeneracy on the real piece (referee 3b, degenerate-fan audit): every fan-triangle orientation
            # and the exterior-wedge orientation > 0. Hence no vertex at the centre, no collinear triple, every sector
            # and the exterior wedge strictly between 0 and 180 deg; with the three-arc test: winding 1, at every real node.
            strict = [("o", v_, Vs_[i], Vs_[i + 1], 1) for i in range(len(Vs_) - 1)] + [("o", v_, Vs_[-1], Vs_[0], 1)]
            if certify_strict([(strict, [])], k, open_edges) is not None:
                best = c; break
        check(best is not None, f"[{kind} {k}] {key}: fan from {verts(key)[best] if best is not None else '-'} valid: "
              f"three-arc winding test, every fan triangle and the exterior wedge strictly non-degenerate on the piece")
        if best is not None: fans[key] = fan(key, best)
    if len(fans) < 3: continue
    rels = [("S1", "Z", "L", "out"), ("S1", "Z", "R", "out"), ("S2", "ZL", "R", "out"), ("S2", "ZR", "L", "out"),
            ("S3", "gLam", "P", "in"), ("S3", "gLmb", "P", "in"), ("S3", "gRam", "P", "in"), ("S3", "gRmb", "P", "in"),
            ("S4", "gLam", "R", "out"), ("S4", "gLmb", "R", "out"), ("S4", "gRam", "L", "out"), ("S4", "gRmb", "L", "out")]
    allok = True
    for (lab, pnt, cont, how) in rels:
        v, Vs = fans[cont]
        cands = outside_cands(pnt, v, Vs) if how == "out" else inside_cands(pnt, v, Vs)
        n = certify_strict(cands, k, open_edges)
        TOT += 1
        if n is None:
            allok = False; check(False, f"[{kind} {k}] {lab}: {pnt} strictly {'outside' if how == 'out' else 'inside'} U_{cont}")
    if allok: log(f"  ok   [{kind} {k}] S1-S4 (12 strict point relations) certified [{time.time() - tb:.0f}s]")
    # Lemma Y (ii) containment and (iii) disjointness ON THIS REAL PIECE with these strictly non-degenerate fans
    # (adopted from referee 3b's degenerate_fix.py): makes the interior-disjointness (FI-Y) on the real parameter set
    # independent of yside_hex_proof.py's band boundaries and of any continuity argument.
    tb2 = time.time(); nf0 = len(FAIL)
    vP, VsP = fans["P"]; regs = region_list(vP, VsP)
    pieces = {"L": [(fans["L"][0], fans["L"][1][i], fans["L"][1][i + 1]) for i in range(len(fans["L"][1]) - 1)],
              "R": [(fans["R"][0], fans["R"][1][i], fans["R"][1][i + 1]) for i in range(len(fans["R"][1]) - 1)],
              "T": [tuple(TRI_T)]}
    for nm, tris in pieces.items():
        for i, tau in enumerate(tris):
            for j, reg in enumerate(regs):
                res = certify_relation(cands_region(tau, reg), k) or certify_relation(cands_region_lines(tau, reg), k)
                NLY += 1
                if res is None: check(False, f"[{kind} {k}] Lemma Y: {nm} piece {i} vs complement region {j} of U_P")
    for (n1, A1), (n2, A2) in ((("T", pieces["T"]), ("L", pieces["L"])), (("T", pieces["T"]), ("R", pieces["R"])),
                               (("L", pieces["L"]), ("R", pieces["R"]))):
        for i, x in enumerate(A1):
            for j, y in enumerate(A2):
                res = certify_relation(cands_tri(x, y), k) or certify_relation(cands_lines(x, y), k)
                NLY += 1
                if res is None: check(False, f"[{kind} {k}] Lemma Y: {n1}{i} vs {n2}{j} not separated")
    if len(FAIL) == nf0:
        log(f"  ok   [{kind} {k}] Lemma Y (ii) containment and (iii) disjointness re-certified with these fans [{time.time() - tb2:.0f}s]")

log(f"Lemma Y on the real pieces: {NLY} containment/disjointness relations certified with strictly non-degenerate fans")
log(f"Part 3 summary: {TOT} strict relations; 2D certifier {C2.polys} polynomials, {C2.cells} cells, "
    f"smallest certified coefficient {C2.minpos:.3e}")
log(f"RESULT: {'ALL CHECKS PASSED' if not FAIL else str(len(FAIL)) + ' FAILED'}  [{time.time() - T0:.0f}s]")
out.close()
sys.exit(1 if FAIL else 0)
