"""Referee 4: independent numerical check of Theorem E (C^{1,1} of the filled function) in lines/L13/C11_extension.md.

Own implementation (no import from lines/). For a level-0 gap (circle triple at its ACTUAL position in the circle plane,
level-0 quadratics = standard normal form transported by a random similarity x -> sigma x + tau, sigma possibly < 0,
plus a random common affine function), run the recursion to depth D:
  * at each gap: B by a least-squares Lemma 7.5 solver applied to the gap's three quadratics at its three contacts;
    n_s, a_s, Q by A3; phi_0 by A4; new contacts y_s computed as the critical point of phi_0 - phi_s (not A4's formula);
  * new arcs: apexes from the TANGENT RULE of the circles (not from K3/Prop. K); checked against (2x_u + c_s)/3 and X0;
  * Lemma B: every Hessian used has norm <= L = 1 + rho/2.
Then the level-D extension U_D (pieces + fillers f_g = Q + sum a_s (d_s^+)^2 / 2) is sampled densely along random
chords of cl R, and checked:  |G(x) - G(y)| <= L |x - y|  and  |U(y) - U(x) - G(x).(y - x)| <= (L/2)|y - x|^2
for all sampled pairs on each chord (subsampled), plus consecutive pairs (local).
Mutations (each must FAIL): nofillplus (filler without the positive part), Lsmall (L := 0.97 * max Hessian norm),
gradjump (perturb one outer quadratic's gradient by 1e-3 in U only), valjump (perturb its value by 1e-4 in U only).
Usage: python3 -I fill_lipschitz.py [D] [--mutate NAME]
"""
import sys, numpy as np
from matplotlib.path import Path
D = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 5
MUT = sys.argv[sys.argv.index("--mutate") + 1] if "--mutate" in sys.argv else None
FAIL = []
def check(c, w):
    if not c:
        FAIL.append(w)
        if len(FAIL) <= 5: print("FAIL", w)
def M(a, b, c): return 0.5 * np.array([[c + a, b], [b, c - a]])
def m_of(o, r): return M(o[0], o[1], r + 2)
def minus(A): return A - (np.trace(A) - 2) * np.eye(2)
def csq(w): z = np.sqrt(complex(*w)); return np.array([z.real, z.imag])
def unit(v): return v / np.linalg.norm(v)
def cross(u, v): return u[0] * v[1] - u[1] * v[0]
def perp(v): return np.array([-v[1], v[0]])
def inter(p, d, q, e): t = np.linalg.solve(np.array([d, -e]).T, q - p); return p + t[0] * d
def opn(A): return np.linalg.norm(A, 2)
def successor(C):
    k = [1 / r for _, r in C]; z = [complex(*o) for o, _ in C]
    k0 = sum(k) + 2 * np.sqrt(k[0] * k[1] + k[1] * k[2] + k[2] * k[0])
    t = k[0] * k[1] * z[0] * z[1] + k[1] * k[2] * z[1] * z[2] + k[2] * k[0] * z[2] * z[0]
    best = None
    for sg in (1, -1):
        z0 = (k[0] * z[0] + k[1] * z[1] + k[2] * z[2] + sg * 2 * np.sqrt(t)) / k0
        res = max(abs(abs(z0 - zz) - (1 / k0 + 1 / kk)) * kk for zz, kk in zip(z, k))
        if best is None or res < best[0]: best = (res, np.array([z0.real, z0.imag]), 1 / k0)
    return best[1], best[2]
# quadratic q = (H, g, c): x.H.x/2 + g.x + c
def qv(q, z): return 0.5 * np.einsum('...i,ij,...j->...', z, q[0], z) + z @ q[1] + q[2]
def qg(q, z): return z @ q[0].T + q[1]
def lemma75(As, pts):
    q = [pts[(i + 2) % 3] - pts[(i + 1) % 3] for i in range(3)]
    mq = [np.outer(perp(v), perp(v)) for v in q]
    vec = lambda S: np.array([S[0, 0], S[1, 1], S[0, 1]])
    Mx = np.zeros((6, 3)); R = np.zeros(6)
    Mx[:3, 0] = vec(mq[0]); Mx[:3, 1] = -vec(mq[1]); R[:3] = vec(As[0] - As[1])
    Mx[3:, 0] = vec(mq[0]); Mx[3:, 2] = -vec(mq[2]); R[3:] = vec(As[0] - As[2])
    al = np.linalg.lstsq(Mx, R, rcond=None)[0]
    return As[0] - al[0] * mq[0], np.linalg.norm(Mx @ al - R) / (1 + np.abs(R).max())
def derham(p1, c, p2, depth):
    if depth == 0: return [p1]
    s = (p1 + c + p2) / 3
    return derham(p1, (2 * p1 + c) / 3, s, depth - 1) + derham(s, (2 * p2 + c) / 3, p2, depth - 1)

def level0(C, rng):
    o0, r0 = successor(C); B = minus(m_of(o0, r0))
    n = [unit(csq(C[s][0] - o0)) for s in range(3)]
    for cand in [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]:
        Nn = [cand[i] * n[i] for i in range(3)]
        lam = np.linalg.solve(np.array([Nn[0], Nn[1]]).T, -Nn[2])
        if (lam > 0).all(): n = Nn
    x = [np.linalg.solve(np.array([n[(s + 1) % 3], n[(s + 2) % 3]]), np.ones(2)) for s in range(3)]
    a = [n[s] @ (m_of(*C[s]) - B) @ n[s] for s in range(3)]
    # transport: x -> sig x + tau
    sig = rng.choice([-1, 1]) * 10 ** rng.uniform(-0.5, 0.5); tau = rng.uniform(-2, 2, 2)
    X = [sig * xx + tau for xx in x]
    ga = rng.uniform(-1, 1, 2); ca = rng.uniform(-1, 1)
    phis = []
    for s in range(3):
        p = X[(s + 1) % 3]; ns = n[s]       # d_s = ns.(x - p) up to sign (squared)
        H = B + a[s] * np.outer(ns, ns)
        phis.append((H, -a[s] * (ns @ p) * ns + ga, 0.5 * a[s] * (ns @ p) ** 2 + ca))
    for s in range(3): check(np.abs(phis[s][0] - m_of(*C[s])).max() < 1e-9 * (1 + opn(phis[s][0])), "level-0 Hessian = m(C_s)")
    return X, phis

def tangent_apex(C, x, s):
    t, u = (s + 1) % 3, (s + 2) % 3
    return inter(x[t], csq(C[u][0] - C[s][0]), x[u], csq(C[t][0] - C[s][0]))

def run(name, C, rng):
    X, phis = level0(C, rng)
    pieces = [dict(o=C[s][0], r=C[s][1], q=phis[s], poly=None) for s in range(3)]
    caps0 = [tangent_apex(C, X, s) for s in range(3)]
    g0 = dict(pid=[0, 1, 2], x=X, cap=caps0)
    diam0 = max(np.linalg.norm(X[i] - X[j]) for i in range(3) for j in range(3))
    rho = max(np.linalg.norm(o) + r for o, r in C); L = 1 + rho / 2
    Hn = []
    gaps = [g0]; allgaps = []
    for lev in range(D + 1):
        new = []
        for g in gaps:
            P = [pieces[i] for i in g["pid"]]; x = g["x"]
            diam = max(np.linalg.norm(x[i] - x[j]) for i in range(3) for j in range(3))
            # C^1 at contacts (all levels)
            for u in range(3):
                s, t = (u + 1) % 3, (u + 2) % 3
                sc = 1 + abs(qv(P[s]["q"], x[u]))
                check(abs(qv(P[s]["q"], x[u]) - qv(P[t]["q"], x[u])) / sc < 1e-8 and
                      np.linalg.norm(qg(P[s]["q"], x[u]) - qg(P[t]["q"], x[u])) * diam / sc < 1e-8, f"{name} C1 at contact")
            # tangent-rule apexes must equal the stored (Prop. K) apexes
            Cc = [(p["o"], p["r"]) for p in P]
            for s in range(3):
                e = np.linalg.norm(tangent_apex(Cc, x, s) - g["cap"][s]) / diam
                check(e < 1e-7, f"{name} lev {lev}: tangent-rule apex != recursion apex ({e:.1e})")
            Bm, res = lemma75([p["q"][0] for p in P], x)
            check(res < 1e-8, f"{name} Lemma 7.5 residual {res}")
            o0, r0 = successor(Cc)
            check(np.abs(Bm - minus(m_of(o0, r0))).max() < 1e-7 * (1 + opn(Bm)), f"{name} lev {lev}: B != m(C0)^-")
            n, a = [], []
            for s in range(3):
                t, u = (s + 1) % 3, (s + 2) % 3
                ns = unit(perp(x[u] - x[t]))
                if ns @ (x[s] - x[t]) > 0: ns = -ns
                n.append(ns); a.append(ns @ (P[s]["q"][0] - Bm) @ ns)
            Qs = []
            for s in range(3):
                p = x[(s + 1) % 3]; H, gg, cc = P[s]["q"]
                Qs.append((H - a[s] * np.outer(n[s], n[s]), gg + a[s] * (n[s] @ p) * n[s], cc - 0.5 * a[s] * (n[s] @ p) ** 2))
            Q = Qs[0]
            for s in (1, 2):
                check(max(abs(qv(Qs[s], z) - qv(Q, z)) for z in x) / (1 + abs(qv(Q, x[0]))) < 1e-8, f"{name} A3 common Q")
            g.update(n=n, a=a, Q=Q, B=Bm); Hn += [opn(Bm)] + [opn(p["q"][0]) for p in P]
            allgaps.append((lev, g))
            if lev == D: continue
            # A4
            k = [1 / p["r"] for p in P]; k0 = 1 / r0
            w = [k0 / np.sqrt(k0 + k[s]) for s in range(3)]
            el = [np.linalg.norm(x[(s + 1) % 3] - x[(s + 2) % 3]) for s in range(3)]
            AT = 0.5 * abs(cross(x[1] - x[0], x[2] - x[0]))
            lam = 2 * AT / sum(el[s] * w[s] for s in range(3))
            X0 = sum(el[s] * lam * w[s] / (2 * AT) * x[s] for s in range(3))
            phi0 = (Q[0] + r0 * np.eye(2), Q[1] - r0 * X0, Q[2] + 0.5 * r0 * X0 @ X0 - 0.5 * lam ** 2)
            check(np.abs(phi0[0] - m_of(o0, r0)).max() < 1e-8 * (1 + opn(phi0[0])), f"{name} Hess phi0")
            y = []
            for s in range(3):
                Dq = (phi0[0] - P[s]["q"][0], phi0[1] - P[s]["q"][1], phi0[2] - P[s]["q"][2])
                ys = np.linalg.solve(Dq[0], -Dq[1]); y.append(ys)
                check(abs(qv(Dq, ys)) / (1 + abs(qv(phi0, ys))) < 1e-8, f"{name} value match at y_s")
                t, u = (s + 1) % 3, (s + 2) % 3
                check(np.linalg.norm(ys - (x[t] + g["cap"][s] + x[u]) / 3) / diam < 1e-7, f"{name} [Y]")
            pid0 = len(pieces)
            poly = []
            for u in (0, 2, 1):
                s, t = (u + 1) % 3, (u + 2) % 3
                poly += derham(y[t], X0, y[s], 5)
            pieces.append(dict(o=o0, r=r0, q=phi0, poly=np.array(poly)))
            for u in range(3):
                s, t = (u + 1) % 3, (u + 2) % 3
                nx = [y[t], y[s], x[u]]                          # pieces [s, t, 0]
                ncap = [(2 * x[u] + g["cap"][s]) / 3, (2 * x[u] + g["cap"][t]) / 3, X0]
                new.append(dict(pid=[g["pid"][s], g["pid"][t], pid0], x=nx, cap=ncap))
        gaps = new if lev < D else gaps
    Lmax = max(Hn)
    check(Lmax <= L * (1 + 1e-12), f"{name} Lemma B: max Hessian norm {Lmax} > L {L}")
    Ltest = 0.97 * Lmax if MUT == "Lsmall" else L
    # region location
    regs = []
    for i, p in enumerate(pieces):
        if p["poly"] is not None: regs.append((Path(p["poly"]), ("piece", i)))
    for lev, g in allgaps:
        if lev != D: continue
        poly = []
        for s in range(3):
            t, u = (s + 1) % 3, (s + 2) % 3
            poly += derham(g["x"][t], g["cap"][s], g["x"][u], 5)
        regs.append((Path(np.array(poly)), ("gap", g)))
    R0 = []
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        R0 += derham(X[t], caps0[s], X[u], 8)
    R0 = Path(np.array(R0))
    pert = dict(gradjump=(np.zeros((2, 2)), np.array([1e-3, 0]), 0.0), valjump=(np.zeros((2, 2)), np.zeros(2), 1e-4)).get(MUT)
    def UG(z):
        own = np.full(len(z), -1); tags = {}
        for j, (path, tag) in enumerate(regs):
            ins = path.contains_points(z) & (own < 0); own[ins] = j
        U = np.full(len(z), np.nan); G = np.full((len(z), 2), np.nan)
        for j in np.unique(own[own >= 0]):
            sel = own == j; tag = regs[j][1]; zz = z[sel]
            if tag[0] == "piece":
                q = pieces[tag[1]]["q"]; U[sel] = qv(q, zz); G[sel] = qg(q, zz)
            else:
                g = tag[1]; u_ = qv(g["Q"], zz); gr = qg(g["Q"], zz)
                for s in range(3):
                    ds = (zz - g["x"][(s + 1) % 3]) @ g["n"][s]
                    dp = ds if MUT == "nofillplus" else np.maximum(ds, 0)
                    u_ = u_ + 0.5 * g["a"][s] * dp ** 2; gr = gr + (g["a"][s] * dp)[:, None] * g["n"][s]
                    if pert is not None and g["pid"][s] == 0 and MUT in ("gradjump", "valjump"):
                        on = ds > 0
                        u_ = u_ + on * (zz @ pert[1] + pert[2]); gr = gr + on[:, None] * pert[1]
                U[sel] = u_; G[sel] = gr
        return U, G
    worstL = worstT = worstLoc = 0.0; nl = 0
    # probe chords: inside the cap of a last-level gap along a root arc, in the top eigen-direction of m(C_s)
    probes = []; quota = [0, 0, 0]
    for lev, g in allgaps:
        if lev != D: continue
        for s in range(3):
            if g["pid"][s] < 3 and quota[g["pid"][s]] < 14:
                quota[g["pid"][s]] += 1
                t, u = (s + 1) % 3, (s + 2) % 3
                mid = 0.5 * (x_ := g["x"])[t] + 0.5 * x_[u]; spl = (x_[t] + g["cap"][s] + x_[u]) / 3
                cen = 0.6 * spl + 0.4 * mid
                ev, evec = np.linalg.eigh(pieces[g["pid"][s]]["q"][0]); e = evec[:, np.argmax(np.abs(ev))]
                hl = 0.1 * np.linalg.norm(x_[t] - x_[u]); probes.append((cen - hl * e, cen + hl * e))
    for it in range(25 + len(probes)):
        if it < 25:   # random chord of cl R: two random points of R0
            lo = np.min(R0.vertices, 0); hi = np.max(R0.vertices, 0)
            pts = rng.uniform(lo, hi, (4000, 2)); pts = pts[R0.contains_points(pts)][:2]
        else:
            pts = probes[it - 25]
        z = pts[0] + np.linspace(0, 1, 6000)[:, None] * (pts[1] - pts[0])
        U, G = UG(z); ok = ~np.isnan(U); z, U, G = z[ok], U[ok], G[ok]
        if len(z) < 100: continue
        nl += 1
        idx = rng.integers(0, len(z), (60000, 2)); idx = idx[idx[:, 0] != idx[:, 1]]
        dz = np.linalg.norm(z[idx[:, 1]] - z[idx[:, 0]], axis=1)
        rl = np.linalg.norm(G[idx[:, 1]] - G[idx[:, 0]], axis=1) / dz
        tay = np.abs(U[idx[:, 1]] - U[idx[:, 0]] - np.einsum('ij,ij->i', G[idx[:, 0]], z[idx[:, 1]] - z[idx[:, 0]])) / dz ** 2
        # float cancellation: the Taylor remainder is only resolvable for |dx| >> sqrt(eps |U|) ; keep pairs with
        # |dx| >= 2% of the chord (remainder >= 4e-4 |chord|^2 L/2, far above eps |U|)
        tay = tay[dz >= 0.02 * np.linalg.norm(pts[1] - pts[0])]
        dzc = np.linalg.norm(np.diff(z, axis=0), axis=1)
        rlc = np.linalg.norm(np.diff(G, axis=0), axis=1) / dzc
        worstL = max(worstL, rl.max() / Ltest); worstT = max(worstT, tay.max() / (Ltest / 2)); worstLoc = max(worstLoc, rlc.max() / Ltest)
    print(f"  {name}: depth {D}, pieces {len(pieces) - 3}, gaps {len(allgaps)}; L = 1 + rho/2 = {L:.6f}, max Hessian norm used "
          f"{Lmax:.6f}; on {nl} chords (25 random + cap probes): max |dG|/(L|dx|) = {worstL:.6f} (pairs), {worstLoc:.6f} (consecutive); "
          f"max |U(y)-U(x)-G(x)(y-x)|/((L/2)|dx|^2) = {worstT:.6f}")
    check(worstL <= 1 + 1e-6 and worstLoc <= 1 + 1e-6 and worstT <= 1 + 1e-6, f"{name}: C^{{1,1}} inequality violated (test L = {Ltest:.6f})")

rng = np.random.default_rng(4)
cases = [("P side (-1,-1/2,0)", [(np.array([1.0, -2.0]), 1.0), (np.array([0.25, -1.0]), 0.25), (np.array([1.0, 0.0]), 1.0)]),
         ("Y side (-1,-1/2,0)", [(np.array([-1.0, -2.0]), 1.0), (np.array([-0.25, -1.0]), 0.25), (np.array([-1.0, 0.0]), 1.0)]),
         ("P side (-2/3,-3/5,-1/2)", [(np.array([1 / 9, -4 / 3]), 1 / 9), (np.array([1 / 25, -6 / 5]), 1 / 25), (np.array([0.25, -1.0]), 0.25)])]
# a generic triple at a random place
r = 10 ** rng.uniform(-1, 1, 3); c1 = np.zeros(2); c2 = np.array([r[0] + r[1], 0])
d13, d23, d12 = r[0] + r[2], r[1] + r[2], r[0] + r[1]; xx = (d13 ** 2 - d23 ** 2 + d12 ** 2) / (2 * d12)
c3 = np.array([xx, np.sqrt(d13 ** 2 - xx * xx)]); sh = rng.uniform(-3, 3, 2)
cases.append((f"generic radii {np.round(r, 3).tolist()}", [(c1 + sh, r[0]), (c2 + sh, r[1]), (c3 + sh, r[2])]))
print(f"fill_lipschitz.py: depth {D}, mutation = {MUT}")
for name, C in cases:
    for i in range(3):
        for j in range(i + 1, 3):
            assert abs(np.linalg.norm(C[i][0] - C[j][0]) - C[i][1] - C[j][1]) < 1e-12
    run(name, C, rng)
print("RESULT:", "PASS" if not FAIL else f"FAIL ({len(FAIL)})")
sys.exit(1 if FAIL else 0)
