"""Referee 4: independent high-precision check of the K(omega) facts and area identities of lines/L13/C11_extension.md.

Written from scratch (does not import lpsgap.py). mpmath, 50 digits. For each sampled triple of mutually externally
tangent circles (radii log-uniform over 10^-6..10^6, random position/rotation of the circle plane):
  * successor C0 by complex Descartes (checked by tangency residual);
  * contact triangle T: edge s perpendicular to (o_s - o0)^(1/2); outward normals chosen so 0 is the incentre;
  * apexes by the tangent rule; quadratics phi_s = x.B.x/2 + a_s d_s^2/2 with B = m(C0)^-, a_s = n_s.(m(C_s)-B).n_s;
  * the LPS step checked against the raw matching system rather than A4's derivation: unknowns (g, c) of
    phi_0 = x.m(C0).x/2 + g.x + c, y_s = critical point of phi_0 - phi_s, value 0 there (3 equations). A4's closed form
    (X0, y_s, K = -lambda^2/2) must solve it, and Newton from a 2% perturbation must return to it.
Checks: (ii) signs; corner orientation (interior angle at each contact is +pi/2 measured through T, beta = phi/2);
A5 angle formula; (E) via an independent least-squares Lemma 7.5 solver; [Y]; M1; M2; area(V0)/area(T) = 4/21 and
area(gap) via de Rham polygons (not via D3); kappa formula and kappa > 2/15; Lemma B containment for two recursion levels.
Usage: python3 -I indep_identities.py [N] [--mutate NAME]   (mutations listed in MUTATIONS; each must make a check fail)
"""
import sys, random
import mpmath as mp
mp.mp.dps = 50
N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 60
MUT = sys.argv[sys.argv.index("--mutate") + 1] if "--mutate" in sys.argv else None
DEBUG = "--debug" in sys.argv
MUTATIONS = ["M1", "M2", "V0", "kappa", "selection", "apex", "orientation", "LipB"]
FAIL = []
def check(c, w):
    if not c:
        FAIL.append(w)
        if len(FAIL) <= 5: print("FAIL", w)

def V(a, b): return mp.matrix([a, b])
def dot(u, v): return u[0] * v[0] + u[1] * v[1]
def cross(u, v): return u[0] * v[1] - u[1] * v[0]
def nrm(u): return mp.sqrt(dot(u, u))
def unit(u): return u / nrm(u)
def csq(w):                      # complex square root as a vector
    z = mp.sqrt(mp.mpc(w[0], w[1])); return V(z.real, z.imag)
def M(a, b, c): return mp.matrix([[c + a, b], [b, c - a]]) / 2
def m_of(o, r): return M(o[0], o[1], r + 2)
def minus(A): return A - (A[0, 0] + A[1, 1] - 2) * mp.eye(2)
def circ(A): return V(A[0, 0] - A[1, 1], 2 * A[0, 1]), A[0, 0] + A[1, 1] - 2      # A = M(o, r+2) -> (o, r)
def area(a, b, c): return abs(cross(b - a, c - a)) / 2
def parea(P):
    s = 0
    for i in range(len(P)): s += cross(P[i], P[(i + 1) % len(P)])
    return abs(s) / 2
def inter(p, d, q, e):           # p + t d = q + s e
    det = cross(d, -e); t = cross(q - p, -e) / det; return p + t * d
def matmax(A): return max(abs(A[i, j]) for i in range(2) for j in range(2))

def successor(C):
    k = [1 / r for _, r in C]; z = [mp.mpc(o[0], o[1]) for o, _ in C]
    k0 = sum(k) + 2 * mp.sqrt(k[0] * k[1] + k[1] * k[2] + k[2] * k[0])
    t = k[0] * k[1] * z[0] * z[1] + k[1] * k[2] * z[1] * z[2] + k[2] * k[0] * z[2] * z[0]
    best = None
    for sg in (1, -1):
        z0 = (k[0] * z[0] + k[1] * z[1] + k[2] * z[2] + sg * 2 * mp.sqrt(t)) / k0
        res = max(abs(abs(z0 - zz) - (1 / k0 + 1 / kk)) * kk for zz, kk in zip(z, k))
        if best is None or res < best[0]: best = (res, V(z0.real, z0.imag), 1 / k0)
    return best[1], best[2], best[0]

def place(r, rng):
    r1, r2, r3 = r
    c1 = V(0, 0); c2 = V(r1 + r2, 0)
    d13, d23, d12 = r1 + r3, r2 + r3, r1 + r2
    x = (d13 ** 2 - d23 ** 2 + d12 ** 2) / (2 * d12); y = mp.sqrt(d13 ** 2 - x * x)
    cs = [c1, c2, V(x, y)]
    if rng.random() < 0.5: cs = [V(c[0], -c[1]) for c in cs]          # reflection
    th = mp.mpf(rng.uniform(0, 6.283)); sc = mp.mpf(10) ** rng.uniform(-1, 1); sh = V(rng.uniform(-3, 3), rng.uniform(-3, 3))
    R = mp.matrix([[mp.cos(th), -mp.sin(th)], [mp.sin(th), mp.cos(th)]])
    return [(R * c * sc + sh, rr * sc) for c, rr in zip(cs, r)]

def lemma75(As, pts):            # least squares: A_i - al_i m_i equal for i = 0, 1, 2
    q = [pts[(i + 2) % 3] - pts[(i + 1) % 3] for i in range(3)]
    mq = [V(-qq[1], qq[0]) * V(-qq[1], qq[0]).T for qq in q]
    vec = lambda S: [S[0, 0], S[1, 1], S[0, 1]]
    rows, rhs = [], []
    for j, (i1, i2) in enumerate([(0, 1), (0, 2)]):
        for e in range(3):
            row = [0, 0, 0]; row[i1] = vec(mq[i1])[e]; row[i2] = -vec(mq[i2])[e]
            rows.append(row); rhs.append(vec(As[i1] - As[i2])[e])
    A = mp.matrix(rows); b = mp.matrix(rhs)
    al = mp.lu_solve(A.T * A, A.T * b)
    res = mp.norm(A * al - b)
    return As[0] - al[0] * mq[0], res

def derham(p1, c, p2, depth):
    if depth == 0: return [p1]
    s = (p1 + c + p2) / 3
    return derham(p1, (2 * p1 + c) / 3, s, depth - 1) + derham(s, (2 * p2 + c) / 3, p2, depth - 1)

def config(C):
    o0, r0, res = successor(C)
    check(res < mp.mpf(10) ** -30, f"descartes residual {res}")
    n = [unit(csq(C[s][0] - o0)) for s in range(3)]
    sg = None
    for cand in [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]:
        Nn = [cand[i] * n[i] for i in range(3)]
        det = cross(Nn[0], Nn[1]); l0 = cross(-Nn[2], Nn[1]) / det; l1 = cross(Nn[0], -Nn[2]) / det
        if l0 > 0 and l1 > 0: sg = cand
    n = [sg[i] * n[i] for i in range(3)]
    x = []
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3     # x_s = edge t ∩ edge u ; edges n.x = 1
        det = cross(n[t], n[u]); x.append(V(cross(V(1, 1), V(n[t][1], n[u][1])) / det, cross(V(n[t][0], n[u][0]), V(1, 1)) / det))
    cap = []
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        dt = csq(C[u][0] - C[s][0]); du = csq(C[t][0] - C[s][0])
        if MUT == "apex":
            ang = mp.mpf("0.02"); du = V(mp.cos(ang) * du[0] - mp.sin(ang) * du[1], mp.sin(ang) * du[0] + mp.cos(ang) * du[1])
        cap.append(inter(x[t], dt, x[u], du))
    return o0, r0, n, x, cap

def d(n, x, s, z): return dot(n[s], z - x[(s + 1) % 3])

def run_one(C, tag):
    o0, r0, n, x, cap = config(C)
    k = [1 / r for _, r in C]; k0 = 1 / r0
    B = minus(m_of(o0, r0)); A = [m_of(*C[s]) for s in range(3)]; A0 = m_of(o0, r0)
    diam = max(nrm(x[i] - x[j]) for i in range(3) for j in range(3))
    tol = mp.mpf(10) ** -30
    # (ii) signs
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        check(d(n, x, s, cap[s]) > 0 and d(n, x, t, cap[s]) < 0 and d(n, x, u, cap[s]) < 0, f"{tag} (ii) s={s}")
    # corner orientation: at x_u, oriented angle c_t -> x_s -> x_t -> c_s (all through T) must total pi/2
    for u in range(3):
        s, t = (u + 1) % 3, (u + 2) % 3
        def ang(p, q):   # unsigned angle between rays x_u->p, x_u->q
            a = unit(p - x[u]); b = unit(q - x[u]); return mp.acos(max(-1, min(1, dot(a, b))))
        # rays: c_t (apex of arc t, tangent at x_u), x_s (edge t), x_t (edge s), c_s
        tot = ang(cap[t], x[s]) + ang(x[s], x[t]) + ang(x[t], cap[s])
        if MUT == "orientation": tot = tot + mp.pi
        check(abs(tot - mp.pi / 2) < tol, f"{tag} corner orientation at x_{u}: {tot}")
        # beta = phi/2 with phi = angle o_t o_s o_0 (beta = angle at x_u of Delta_s)
        phi = mp.acos(dot(unit(C[t][0] - C[s][0]), unit(o0 - C[s][0])))
        check(abs(ang(x[t], cap[s]) - phi / 2) < tol, f"{tag} beta = phi/2")
        # A5
        th = mp.acos(dot(unit(C[s][0] - o0), unit(C[t][0] - o0)))
        check(abs(ang(x[s], x[t]) - th / 2) < tol, f"{tag} A5 angle")
        check(abs(mp.sin(th / 2) ** 2 - k0 ** 2 / ((k0 + k[s]) * (k0 + k[t]))) < tol, f"{tag} A5 formula")
        check(th / 2 > mp.pi / 4, f"{tag} > 45 deg")
    # normal form at level 0
    a = []
    for s in range(3):
        a_s = dot(n[s], A[s] * n[s]) - dot(n[s], B * n[s]); a.append(a_s)
        check(matmax(A[s] - B - a_s * n[s] * n[s].T) < tol * (1 + a_s), f"{tag} normal form")
        check(abs(a_s - (C[s][1] + r0)) < tol * (1 + a_s), f"{tag} a_s = r_s + r_0")
    # phi_s as (H, g, c): x.H.x/2 + g.x + c
    def phis(s):
        xs = x[(s + 1) % 3]; return (A[s], -a[s] * dot(n[s], xs) * n[s], a[s] * dot(n[s], xs) ** 2 / 2)
    def qval(q, z): return dot(z, q[0] * z) / 2 + dot(q[1], z) + q[2]
    def qgrad(q, z): return q[0] * z + q[1]
    P = [phis(s) for s in range(3)]
    # first-order matching at contacts (level-0 hypothesis)
    for u in range(3):
        s, t = (u + 1) % 3, (u + 2) % 3
        check(abs(qval(P[s], x[u]) - qval(P[t], x[u])) < tol and nrm(qgrad(P[s], x[u]) - qgrad(P[t], x[u])) < tol, f"{tag} C1 at contacts")
    # independent LPS step: unknowns g (2), c (1) for phi_0 = x.A0.x/2 + g.x + c
    def ycrit(g, s):  # critical point of phi_0 - phi_s
        H = A0 - P[s][0]; return mp.lu_solve(H, -(g - P[s][1]))
    def F(g0, g1, c):
        g = V(g0, g1); out = []
        for s in range(3):
            y = ycrit(g, s); out.append(qval((A0, g, c), y) - qval(P[s], y))
        return out
    # closed form A4 (the text's formula)
    w = [k0 / mp.sqrt(k0 + k[s]) for s in range(3)]
    el = [nrm(x[(s + 1) % 3] - x[(s + 2) % 3]) for s in range(3)]
    AT = area(*x)
    lam = 2 * AT / sum(el[s] * w[s] for s in range(3))
    h = [lam * w[s] for s in range(3)]
    X0 = sum((el[s] * h[s] / (2 * AT) * x[s] for s in range(3)), V(0, 0))
    ts = [lam * mp.sqrt(k0 + k[s]) for s in range(3)]
    ycf = [X0 + ts[s] * n[s] for s in range(3)]
    gcf = B * V(0, 0) - r0 * X0; ccf = r0 * dot(X0, X0) / 2 - lam ** 2 / 2       # phi0 = x.B.x/2 + r0|x-X0|^2/2 - lam^2/2
    for s in range(3): check(abs(d(n, x, s, X0) + h[s]) < tol, f"{tag} X0 distances")
    # (1) the closed form solves the 9 matching equations (value + gradient at y_s): residual of F and y_crit = y_cf
    scl = 1 + nrm(gcf) + abs(ccf)
    Fr = F(gcf[0], gcf[1], ccf)
    check(max(abs(v) for v in Fr) / scl < mp.mpf(10) ** -30, f"{tag} A4 closed form solves the matching system")
    for s in range(3): check(nrm(ycrit(gcf, s) - ycf[s]) / diam < mp.mpf(10) ** -30, f"{tag} y_s = critical point")
    # (2) Newton from a 2% componentwise perturbation returns to it (isolated root). The system has other roots
    #     (observed with larger perturbations); A4 asserts existence only, which is all that is used.
    start = [gcf[0] * mp.mpf("1.02"), gcf[1] * mp.mpf("0.98"), ccf * mp.mpf("1.02")]
    sol = None
    try:
        sol = mp.findroot(F, start, tol=mp.mpf(10) ** -40, maxsteps=200)
        check(nrm(V(sol[0], sol[1]) - gcf) / scl < mp.mpf(10) ** -25 and abs(sol[2] - ccf) / scl < mp.mpf(10) ** -25, f"{tag} Newton returns to A4 root")
    except Exception as e:
        check(False, f"{tag} Newton failed {e}")
    if DEBUG and sol is not None: print(tag, 'newton', [float(v) for v in sol], 'cf', float(gcf[0]), float(gcf[1]), float(ccf))
    y = ycf
    # [Y]
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        check(nrm(y[s] - (x[t] + cap[s] + x[u]) / 3) / diam < tol, f"{tag} [Y] s={s}")
    # (E) at each corner
    for u in range(3):
        s, t = (u + 1) % 3, (u + 2) % 3
        pts = [x[u], y[t], y[s]]
        check(abs(cross(pts[1] - pts[0], pts[2] - pts[0])) / diam ** 2 > mp.mpf(10) ** -20, f"{tag} (E) non-collinear")
        Bp, res = lemma75([A0, A[s], A[t]], pts)
        check(res < tol * (1 + matmax(A0)), f"{tag} (E) Lemma 7.5 residual {res}")
        on, rn, _ = successor([C[s], C[t], (o0, r0)])
        good = minus(m_of(on, rn)); bad = minus(m_of(*C[u]))
        target = bad if MUT == "selection" else good
        check(matmax(Bp - target) / rn < mp.mpf(10) ** -25, f"{tag} (E) selection at corner {u}")
        check(matmax(Bp - bad) / rn > mp.mpf("0.1"), f"{tag} (E) != wrong root")
    # areas
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        target = k[s] / (k0 + k[s]) if MUT == "M1" else k[s] / k0
        check(abs(area(x[t], cap[s], x[u]) / AT - target) < tol, f"{tag} M1 s={s}")
    AY = area(*y)
    check(abs(AY / AT - (mp.mpf(1) / 3 if MUT != "M2" else mp.mpf(1) / 4)) < tol, f"{tag} M2")
    # V0 and gap from de Rham polygons (depth DP): polygon error ~ (2/9)^DP relative
    DP = 13
    V0 = []
    for u in (0, 2, 1):              # consecutive: y_2 -> y_1 -> y_0 -> y_2
        s, t = (u + 1) % 3, (u + 2) % 3
        V0 += derham(y[t], X0, y[s], DP)
    gap = []
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        gap += derham(x[t], cap[s], x[u], DP)
    aV0 = parea(V0); agap = parea(gap)
    tolp = mp.mpf(10) ** -7
    tgt = mp.mpf(4) / (20 if MUT == "V0" else 21)
    check(abs(aV0 / AT - tgt) < tolp, f"{tag} area(V0)/area(T) = 4/21: {aV0 / AT}")
    check(abs(agap / AT - (1 + mp.mpf(3) / 7 * sum(k) / k0)) < tolp, f"{tag} M3 gap area")
    kap = aV0 / agap
    kf = 4 * k0 / (3 * (7 * k0 + 3 * sum(k))) if MUT != "kappa" else 4 * k0 / (3 * (7 * k0 + 2 * sum(k)))
    check(abs(kap - kf) < tolp, f"{tag} M4 kappa formula {kap} vs {kf}")
    check(kf > mp.mpf(2) / 15, f"{tag} kappa > 2/15")
    # Lemma B: circles of two more levels lie in the disc |o| + r <= rho
    rho = max(nrm(o) + r for o, r in C)
    circles = [(o0, r0)]; trip = [[C[0], C[1], (o0, r0)], [C[1], C[2], (o0, r0)], [C[0], C[2], (o0, r0)]]
    for lev in range(3):
        nt = []
        for T3 in trip:
            on, rn, _ = successor(T3); circles.append((on, rn))
            nt += [[T3[0], T3[1], (on, rn)], [T3[1], T3[2], (on, rn)], [T3[0], T3[2], (on, rn)]]
        trip = nt
    Lb = 1 + rho / 2
    if MUT == "LipB": Lb = max(max(abs(e) for e in mp.eig(m_of(*c))[0]) for c in C) * mp.mpf("0.99")
    for o, r in circles:
        check(nrm(o) + r <= rho + tol, f"{tag} Lemma B containment")
        for Mx in (m_of(o, r), minus(m_of(o, r))):
            ev = mp.eig(Mx)[0]; check(max(abs(e) for e in ev) <= Lb + tol, f"{tag} Lemma B norm")
    return float(kf), float(min(mp.asin(mp.sqrt(k0 ** 2 / ((k0 + k[s]) * (k0 + k[t])))) for s, t in [(0, 1), (1, 2), (0, 2)]) * 180 / mp.pi)

def main():
    rng = random.Random(20261213)
    samples = []
    samples.append([(V(1, -2), mp.mpf(1)), (V(mp.mpf(1) / 4, -1), mp.mpf(1) / 4), (V(1, 0), mp.mpf(1))])  # our anchor, actual coordinates
    extremes = [(1, 1, 1), (1, 1e-6, 1), (1, 1e6, 1e6), (1, 1e-6, 1e6), (1, 1e-6, 1e-6), (1, 2, 3)]
    for r in extremes: samples.append(place([mp.mpf(v) for v in r], rng))
    while len(samples) < N: samples.append(place([mp.mpf(10) ** rng.uniform(-6, 6) for _ in range(3)], rng))
    ks, angs = [], []
    for i, C in enumerate(samples):
        kf, am = run_one(C, f"#{i}"); ks.append(kf); angs.append(am)
    print(f"indep_identities: {len(samples)} triples (anchor + {len(extremes)} extremes + random log-uniform radii 1e-6..1e6, "
          f"random similarity/reflection of the circle plane), mp.dps = {mp.mp.dps}, mutation = {MUT}")
    print(f"  kappa (formula, matched by de Rham polygons to 1e-7) in [{min(ks):.6f}, {max(ks):.6f}]; 2/15 = {2/15:.6f}")
    print(f"  min contact-triangle angle {min(angs):.4f} deg")
    print("RESULT:", "PASS" if not FAIL else f"FAIL ({len(FAIL)})")
    sys.exit(1 if FAIL else 0)
main()
