"""L13 task 1: numerical check of the hypotheses and conclusion of Theorem E (lines/L13/C11_extension.md) on OUR gaps.

For each test gap (actual outer pieces from L10's construction: seam P side, seam Y side, top wall), run LPS's recursion
(sec. 7.1, the Claim with Lemma 7.4 corrected) to depth D and check, at every gap of every level:
  [N]  normal form (Lemma N): A_s - B_g is rank one, = a_s n_s n_s^T with n_s normal to the edge opposite contact s, and
       B_g = m(C0)^-, C0 the successor (inner Soddy circle); the three quadratics phi_s - a_s d_s^2/2 coincide.
  [Y]  the LPS touching points y_s (Lemma 7.4) are the splitting points (centroids of the arcs' control triangles).
  [M]  phi_0 matches phi_s to first order at y_s.
  [R]  right angle at every contact; the new piece's spline lines are the medians (tangent rule vs. centroid).
  [H]  half-plane containment (H3): arc s lies in {d_s >= 0, d_t <= 0, d_u <= 0} (arcs sampled by the de Rham
       recursion, L12 Thm 1).
  [L]  conclusion: on random pairs in the hexagon, |DU_k(x) - DU_k(y)| <= L |x - y|, U_k the level-k extension
       (pieces + fillers f_g = Q_g + sum a_s (d_s^+)^2 / 2), L = max Hessian norm (Theorem E constant).
  [K]  area ratio area(V_l)/area(R_l) per gap (feeds task 2).
Floats (numpy float64); tolerances are relative to the gap diameter. Exits nonzero on any failure.
Usage: python3 lines/L13/fill_c11_check.py [D]      log: lines/L13/fill_c11_check.log
"""
import os, sys
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "L10"))
import l10core as L10
from matplotlib.path import Path

D = int(sys.argv[1]) if len(sys.argv) > 1 else 6
out = open(os.path.join(HERE, "fill_c11_check.log"), "w")
def log(*a):
    t = " ".join(str(x) for x in a); print(t); out.write(t + "\n"); out.flush()
FAIL = []
def check(cond, what):
    if not cond:
        FAIL.append(what)
        if len(FAIL) < 20: log("FAIL:", what)

# ---------- matrices, circles ----------
def Mabc(a, b, c): return 0.5 * np.array([[c + a, b], [b, c - a]])
def m_of(cen, r): return Mabc(cen[0], cen[1], r + 2)
def circ_of(A): return np.array([A[0, 0] - A[1, 1], 2 * A[0, 1]]), np.trace(A) - 2
def minus(A): return A - (np.trace(A) - 2) * np.eye(2)          # corrected LPS A^- (sec. 2.2 prints a factor 2)
def csqrt(w):
    z = np.sqrt(complex(w[0], w[1])); return np.array([z.real, z.imag])
def opnorm(A): return np.linalg.norm(A, 2)
def unit(v): return v / np.linalg.norm(v)
def perp(v): return np.array([-v[1], v[0]])
def cross2(u, v): return u[0] * v[1] - u[1] * v[0]

def soddy_inner(C):
    """successor (inner Soddy circle, the smaller one) of three mutually externally tangent proper circles."""
    k = [1 / r for _, r in C]; z = [complex(*c) for c, _ in C]
    s = k[0] * k[1] + k[1] * k[2] + k[2] * k[0]
    k0 = k[0] + k[1] + k[2] + 2 * np.sqrt(s)
    t = k[0] * k[1] * z[0] * z[1] + k[1] * k[2] * z[1] * z[2] + k[2] * k[0] * z[2] * z[0]
    best = None
    for sg in (1, -1):
        z0 = (k[0] * z[0] + k[1] * z[1] + k[2] * z[2] + sg * 2 * np.sqrt(t)) / k0
        res = max(abs(abs(z0 - zz) - (1 / k0 + 1 / kk)) for zz, kk in zip(z, k))
        if best is None or res < best[0]: best = (res, np.array([z0.real, z0.imag]), 1 / k0)
    check(best[0] < 1e-9 * (1 + max(abs(zz) for zz in z)), f"soddy residual {best[0]}")
    return best[1], best[2]

# ---------- quadratics: (A, g, c): phi(x) = x.A.x/2 + g.x + c ----------
def qv(q, x): A, g, c = q; return 0.5 * x @ A @ x + g @ x + c
def qd(q, x): A, g, c = q; return A @ x + g
def from_l10(p):
    a, b, cc, gx, ge, r0 = p
    return (np.array([[a, cc], [cc, b]]), np.array([gx, ge]), r0)
def line_sq(n, p0, a):
    """a/2 (n.(x - p0))^2 as a quadratic."""
    return (a * np.outer(n, n), -a * (n @ p0) * n, 0.5 * a * (n @ p0) ** 2)
def qsub(q1, q2): return (q1[0] - q2[0], q1[1] - q2[1], q1[2] - q2[2])
def qadd(q1, q2): return (q1[0] + q2[0], q1[1] + q2[1], q1[2] + q2[2])

def line_inter(p, d, q, e):
    M = np.array([d, -e]).T; t = np.linalg.solve(M, q - p); return p + t[0] * d

def derham(P1, C, P2, depth):
    """points of the Apollonian (de Rham) curve with control triangle (P1, C, P2), in order (L12 Thm 1 / LPS sec. 6)."""
    if depth == 0: return [P1, P2]
    s = (P1 + C + P2) / 3; c1 = (2 * P1 + C) / 3; c2 = (2 * P2 + C) / 3
    a = derham(P1, c1, s, depth - 1); b = derham(s, c2, P2, depth - 1)
    return a + b[1:]

# ---------- gaps ----------
# gap = dict: pid[3] piece ids; x[3] contacts (x[s] = contact of the two pieces other than s);
#             cap[3] apex of the control triangle of arc s (arc s joins x[s+1], x[s+2]).
pieces = []   # (circle centre, radius, quadratic, level, polygon or None)
def tangent_dir(s_cen, other_cen):
    """tangent of piece s's arc at its contact with piece 'other' (LPS Thm 5.5): direction (c_other - c_s)^(1/2)."""
    return csqrt(other_cen - s_cen)

stats = dict(N=0.0, Y=0.0, M=0.0, R=0.0, H=0.0, Q=0.0, K=1.0, Kmax=0.0, ngaps=0)
def normal_form(g):
    """Lemma N on gap g: returns B, Q, n[3], a[3], C0."""
    P = [pieces[i] for i in g["pid"]]
    C0 = soddy_inner([(p[0], p[1]) for p in P])
    B = minus(m_of(*C0))
    x = g["x"]; diam = max(np.linalg.norm(x[i] - x[j]) for i in range(3) for j in range(3))
    n, a, Q = [], [], []
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        e = x[u] - x[t]; ns = unit(perp(e))
        if ns @ (x[s] - x[t]) > 0: ns = -ns                       # outward (away from x_s)
        Dm = P[s][2][0] - B
        a_s = ns @ Dm @ ns
        err = np.abs(Dm - a_s * np.outer(ns, ns)).max() / max(1.0, abs(a_s))
        stats["N"] = max(stats["N"], err); check(err < 1e-8, f"normal form rank-one/perp err {err}")
        check(abs(a_s - (P[s][1] + C0[1])) < 1e-8 * (1 + a_s), "a_s = r_s + r_0")
        n.append(ns); a.append(a_s)
        Q.append(qsub(P[s][2], line_sq(ns, x[t], a_s)))
    scale = 1 + max(abs(qv(Q[0], xx)) for xx in x)
    for s in (1, 2):
        dif = qsub(Q[s], Q[0])
        err = max(np.abs(dif[0]).max(), np.abs(dif[1]).max() * diam, abs(dif[2] + dif[1] @ x[0]) ) / scale
        # compare as functions on the gap: value and gradient at the contacts
        err = max(abs(qv(dif, xx)) / scale + np.linalg.norm(qd(dif, xx)) * diam / scale for xx in x)
        stats["Q"] = max(stats["Q"], err); check(err < 1e-8, f"common Q mismatch {err}")
    return B, Q[0], n, a, C0, diam

def poly_area(pts):
    p = np.array(pts); return 0.5 * abs(np.dot(p[:, 0], np.roll(p[:, 1], -1)) - np.dot(p[:, 1], np.roll(p[:, 0], -1)))

def arc_pts(g, s, depth=5):
    t, u = (s + 1) % 3, (s + 2) % 3
    return derham(g["x"][t], g["cap"][s], g["x"][u], depth)

def gap_polygon(g, depth=5):
    pts = []
    for s in range(3):
        pts += arc_pts(g, s, depth)[:-1]
    return pts

def check_H(g, n, depth=6):
    x = g["x"]; diam = max(np.linalg.norm(x[i] - x[j]) for i in range(3) for j in range(3))
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        P = np.array(arc_pts(g, s, depth))
        ds = (P - x[t]) @ n[s]; dt = (P - x[u]) @ n[t]; du = (P - x[t]) @ n[u]
        # n[t] is normal to line (x[u], x[s]); n[u] to (x[s], x[t])
        viol = max(-ds.min(), dt.max(), du.max()) / diam
        stats["H"] = max(stats["H"], viol); check(viol < 1e-9, f"H3 violation {viol}")
        # apex strictly outside edge s and strictly inside the other two half-planes
        cs = g["cap"][s]
        check((cs - x[t]) @ n[s] > 0 and (cs - x[u]) @ n[t] < 0 and (cs - x[t]) @ n[u] < 0, "apex position")

def check_right_angles(g):
    x, cap = g["x"], g["cap"]
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        # at x[s]: arcs t and u meet. arc t joins x[u], x[s]; arc u joins x[s], x[t]
        dt = unit(cap[t] - x[s]); du = unit(cap[u] - x[s])
        err = abs(dt @ du); stats["R"] = max(stats["R"], err); check(err < 1e-8, f"right angle err {err}")
        # tangent rule consistency: arc t at x[s] (contact of t with u) along (c_u - c_t)^(1/2)
        ct, cu = pieces[g["pid"][t]][0], pieces[g["pid"][u]][0]
        e = abs(cross2(dt, unit(tangent_dir(ct, cu)))); stats["R"] = max(stats["R"], e)
        check(e < 1e-8, f"tangent rule err {e}")

def split(g, level):
    """one LPS step on gap g: new piece (appended to pieces) and three subgaps."""
    B, Q, n, a, C0, diam = normal_form(g)
    check_H(g, n); check_right_angles(g)
    x = g["x"]; b = C0[1]
    w = [np.sqrt(1 / b - 1 / a[s]) for s in range(3)]
    beta = [w[s] * np.linalg.norm(x[(s + 1) % 3] - x[(s + 2) % 3]) for s in range(3)]
    X0 = sum(beta[s] * x[s] for s in range(3)) / sum(beta)
    h = [-(X0 - x[(s + 1) % 3]) @ n[s] for s in range(3)]
    check(min(h) > 0, "X0 inside")
    Ks = [-0.5 * h[s] ** 2 * a[s] * b / (a[s] - b) for s in range(3)]
    check(max(Ks) - min(Ks) < 1e-8 * (abs(Ks[0]) + 1e-300), "trilinear K consistency")
    K = Ks[0]
    phi0 = qadd(qadd(Q, (b * np.eye(2), -b * X0, 0.5 * b * X0 @ X0)), (np.zeros((2, 2)), np.zeros(2), K))
    check(np.abs(phi0[0] - m_of(*C0)).max() < 1e-9 * (1 + opnorm(phi0[0])), "phi0 Hessian = m(C0)")
    y = [X0 + a[s] * h[s] / (a[s] - b) * n[s] for s in range(3)]
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        cen = (x[t] + g["cap"][s] + x[u]) / 3
        e = np.linalg.norm(y[s] - cen) / diam; stats["Y"] = max(stats["Y"], e)
        check(e < 1e-8, f"touching point != splitting point {e}")
        ps = pieces[g["pid"][s]][2]
        sc = 1 + abs(qv(ps, y[s]))
        e2 = abs(qv(phi0, y[s]) - qv(ps, y[s])) / sc + np.linalg.norm(qd(phi0, y[s]) - qd(ps, y[s])) * diam / sc
        stats["M"] = max(stats["M"], e2); check(e2 < 1e-8, f"C1 match at y_s {e2}")
    q = y
    G = (q[0] + q[1] + q[2]) / 3
    for s in range(3):
        e = abs(cross2(unit(q[s] - G), n[s])); stats["R"] = max(stats["R"], e)
        check(e < 1e-8, f"median of V0 not normal to arc {e}")
        e = abs(cross2(unit(q[s] - G), unit(tangent_dir(C0[0], pieces[g["pid"][s]][0]))))
        check(e < 1e-8, f"V0 tangent rule err {e}")
    # new piece polygon (three sides with apex G); side opposite x[u] joins q[s], q[t]
    poly0 = []
    for u in range(3):
        s, t = (u + 1) % 3, (u + 2) % 3
        poly0 += derham(q[s], G, q[t], 5)[:-1]
    pid0 = len(pieces); pieces.append((C0[0], C0[1], phi0, level, poly0))
    # area ratio
    gp = gap_polygon(g); kap = poly_area(poly0) / poly_area(gp)
    stats["K"] = min(stats["K"], kap); stats["Kmax"] = max(stats["Kmax"], kap)
    subs = []
    for u in range(3):
        s, t = (u + 1) % 3, (u + 2) % 3
        # pieces at corner x[u]: s and t (both contain x[u]); new piece 0.
        # new gap ordering: pid = [s, t, 0]; x'[s] = q[t], x'[t] = q[s], x'[0] = x[u]
        # arc of s in new gap joins x'[t-index], x'[0-index] -> must be (x'[1], x'[2]) for index 0
        nx = [q[t], q[s], x[u]]
        # control apex of arc of piece s (index 0): joins nx[1]=q[s], nx[2]=x[u]: sub-arc of old arc s from q_s to x_u
        ca_s = (2 * x[u] + g["cap"][s]) / 3
        # arc of piece t (index 1): joins nx[2]=x[u], nx[0]=q[t]: sub-arc of old arc t from x_u to q_t
        ca_t = (2 * x[u] + g["cap"][t]) / 3
        ca_0 = G                                   # arc of piece 0 (index 2): joins q[t], q[s]
        subs.append(dict(pid=[g["pid"][s], g["pid"][t], pid0], x=nx, cap=[ca_s, ca_t, ca_0], B=None))
    return subs, (B, Q, n, a)

# ---------- level-0 gaps from L10 ----------
seam = L10.Seam(12)
def hess_circle(q): return circ_of(q[0])

def make_gap(qa, qm, qb):
    """outer pieces a, m, b (quadratics). Contacts by critical points of differences (L10 gap())."""
    global pieces
    pieces = []
    for qq in (qa, qm, qb):
        c, r = hess_circle(qq); pieces.append((c, r, qq, 0, None))
    def contact(i, j):
        Dq = qsub(pieces[i][2], pieces[j][2]); z = np.linalg.solve(Dq[0], -Dq[1])
        val = qv(Dq, z); check(abs(val) < 1e-10, f"level-0 C1 contact value {val}"); return z
    x = [contact(1, 2), contact(2, 0), contact(0, 1)]
    cap = []
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        # arc s joins x[t] (contact of s with u) and x[u] (contact of s with t)
        dt_ = tangent_dir(pieces[s][0], pieces[u][0]); du_ = tangent_dir(pieces[s][0], pieces[t][0])
        cap.append(line_inter(x[t], dt_, x[u], du_))
    return dict(pid=[0, 1, 2], x=x, cap=cap)

def run(name, qa, qm, qb, D):
    g0 = make_gap(qa, qm, qb)
    levels = [[g0]]
    fillers = {}
    for lev in range(1, D + 1):
        nxt = []
        for g in levels[-1]:
            subs, nf = split(g, lev); g["nf"] = nf; nxt += subs
        levels.append(nxt)
    for g in levels[-1]:
        B, Q, n, a, C0, diam = normal_form(g); g["nf"] = (B, Q, n, a); check_H(g, n); check_right_angles(g)
    stats["ngaps"] += sum(len(l) for l in levels)
    # ----- Lipschitz test of the level-D extension U_D on the hexagon -----
    x = g0["x"]; cap = g0["cap"]
    hexa = [x[1], cap[2], x[0], cap[0]] if False else None
    # hexagon vertices in order: x[1], cap[0]?  build: arc s from x[t] to x[u]; boundary of Z = x[t] -> cap[s] -> x[u]
    hz = []
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        hz += [x[t], cap[s]]
    # Hessian bound L
    Ls = [opnorm(p[2][0]) for p in pieces]
    for lev in levels:
        for g in lev:
            Ls.append(opnorm(g["nf"][0]))
    Lc = max(Ls)
    # explicit bound of Theorem E: 1 + rho/2, rho = max_s(|c_s| + r_s) over the outer circles
    rho = max(np.linalg.norm(pieces[s][0]) + pieces[s][1] for s in range(3))
    check(Lc <= 1 + rho / 2 + 1e-12, f"Hessian bound exceeds 1 + rho/2: {Lc} vs {1 + rho / 2}")
    # point location: outer triangles, level-<=D pieces, level-D gaps
    regions = []
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        poly = derham(x[t], cap[s], x[u], 6) + [cap[s]]
        regions.append((Path(np.array(poly)), ("piece", s)))
    for i, p in enumerate(pieces):
        if p[4] is not None: regions.append((Path(np.array(p[4])), ("piece", i)))
    for g in levels[-1]:
        regions.append((Path(np.array(gap_polygon(g, 4))), ("gap", g)))
    rng = np.random.default_rng(1)
    hzp = Path(np.array(hz)); lo = np.min(hz, axis=0); hi = np.max(hz, axis=0)
    pts = rng.uniform(lo, hi, size=(40000, 2)); pts = pts[hzp.contains_points(pts)]
    owner = [None] * len(pts)
    for path, tag in regions:
        inside = path.contains_points(pts)
        for i in np.nonzero(inside)[0]:
            if owner[i] is None: owner[i] = tag
    def DU(tag, z):
        if tag[0] == "piece": return qd(pieces[tag[1]][2], z)
        B, Q, n, a = tag[1]["nf"]; x_ = tag[1]["x"]
        gr = qd(Q, z)
        for s in range(3):
            ds = n[s] @ (z - x_[(s + 1) % 3])
            if ds > 0: gr = gr + a[s] * ds * n[s]
        return gr
    good = [i for i in range(len(pts)) if owner[i] is not None]
    G = np.array([DU(owner[i], pts[i]) for i in good]); Pp = pts[good]
    unl = len(pts) - len(good)
    idx = rng.integers(0, len(good), size=(200000, 2)); idx = idx[idx[:, 0] != idx[:, 1]]
    num = np.linalg.norm(G[idx[:, 0]] - G[idx[:, 1]], axis=1); den = np.linalg.norm(Pp[idx[:, 0]] - Pp[idx[:, 1]], axis=1)
    ratio = (num / den).max()
    # close pairs (local test across interfaces)
    from scipy.spatial import cKDTree
    tr = cKDTree(Pp); pairs = np.array(list(tr.query_pairs(r=0.01 * np.linalg.norm(hi - lo))))
    if len(pairs):
        rl = (np.linalg.norm(G[pairs[:, 0]] - G[pairs[:, 1]], axis=1) /
              np.linalg.norm(Pp[pairs[:, 0]] - Pp[pairs[:, 1]], axis=1)).max()
    else: rl = 0.0
    log(f"  {name}: depth {D}, gaps {sum(len(l) for l in levels)}, pieces {len(pieces)}; L = max Hessian norm = {Lc:.6f} "
        f"(bound 1 + rho/2 = {1 + rho / 2:.6f}); max |DU(x)-DU(y)|/|x-y| = {ratio:.6f} (random pairs), {rl:.6f} "
        f"({len(pairs)} close pairs); sample pts {len(pts)}, unlocated (boundary-polygon slivers) {unl}")
    check(ratio <= Lc * (1 + 1e-6) and rl <= Lc * (1 + 1e-6), f"{name}: Lipschitz ratio exceeds L")

log(f"fill_c11_check.py, depth D = {D}")
cases = []
P = lambda c: from_l10(seam.P(Fr(c))); Y = lambda c: from_l10(seam.Yp(Fr(c)))
for (a, m, b) in [(-1, Fr(-1, 2), 0), (-1, Fr(-2, 3), Fr(-1, 2)), (Fr(-1, 2), Fr(-1, 3), 0), (Fr(-2, 3), Fr(-3, 5), Fr(-1, 2))]:
    cases.append((f"P side ({a}, {m}, {b})", P(a), P(m), P(b)))
    cases.append((f"Y side ({a}, {m}, {b})", Y(a), Y(m), Y(b)))
# top wall family (L10 wall.py closed form), interval [-1, 0]
sys.argv = sys.argv[:1]
import importlib.util
spec = importlib.util.spec_from_file_location("wallmod", os.path.join(HERE, "..", "L10", "wall.py"))
_cwd = os.getcwd()
try:
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        wallmod = importlib.util.module_from_spec(spec); spec.loader.exec_module(wallmod)
    fam = wallmod.build(-1, 4)
    W = lambda c: from_l10(wallmod.W_piece(c, *fam[Fr(c)]))
    cases.append(("top wall (-1, -1/2, 0)", W(-1), W(Fr(-1, 2)), W(0)))
    cases.append(("top wall (-1, -2/3, -1/2)", W(-1), W(Fr(-2, 3)), W(Fr(-1, 2))))
except Exception as e:
    log("wall family not loaded:", repr(e)); FAIL.append("wall load")
for name, qa, qm, qb in cases:
    run(name, qa, qm, qb, D)
log(f"max errors: normal form {stats['N']:.2e}, common Q {stats['Q']:.2e}, touching=splitting {stats['Y']:.2e}, "
    f"C1 at new contacts {stats['M']:.2e}, right angles/tangent rule {stats['R']:.2e}, H3 violation {stats['H']:.2e}")
log(f"area(V_l)/area(R_l) over all {stats['ngaps']} gaps split: min {stats['K']:.6f}, max {stats['Kmax']:.6f}")
log("RESULT:", "PASS" if not FAIL else f"FAIL ({len(FAIL)} failures)")
out.close()
sys.exit(1 if FAIL else 0)
