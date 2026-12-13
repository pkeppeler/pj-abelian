"""L13: scan of the standard configuration K(omega) over the parameter space Omega of circle triples (radii r1:r2:r3).
Cross-checks (float) of the facts proved for all omega in C11_extension.md sec. 3 by connectedness + one exact point:
  (ii) apex sign conditions; right angles at contacts; (E) at each corner u: (x_u, y_s, y_t) non-collinear and the
  Lemma 7.5 matrix B'_u equals m(C'_u)^- (C'_u = successor of (C_s, C_t, C_0)), not m(C_u)^-; [Y] y_s = centroid of
  the control triangle of arc s. Also records, for task 2: contact-triangle angles, kappa = area(V0)/area(gap),
  area(gap)/area(T), area(V0)/area(T).   Exits nonzero on failure.  Log: omega_scan.log
"""
import os, sys, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lpsgap import *

out = open(os.path.join(HERE, "omega_scan.log"), "w")
def log(*a):
    t = " ".join(str(v) for v in a); print(t); out.write(t + "\n")
FAIL = []
def check(c, w):
    if not c:
        FAIL.append(w)
        if len(FAIL) < 10: log("FAIL", w)

E = np.linspace(-5, 5, 41)           # log10 radius ratios
stats = dict(sel=np.inf, collin=np.inf, Y=0.0, ra=0.0, sgn=np.inf, kmin=np.inf, kmax=0, Amin=90, Amax=0,
             gT=0.0, vTmin=np.inf, vTmax=0.0)
worst = {}
n = 0
for e2, e3 in itertools.product(E, E):
    r = (1.0, 10 ** e2, 10 ** e3)
    C = place(*r)
    g = standard(C)
    if g["soddy_res"] > 1e-4: check(False, f"soddy {r} {g['soddy_res']}"); continue
    x, n_, cap = g["x"], g["n"], g["cap"]
    diam = max(np.linalg.norm(x[i] - x[j]) for i in range(3) for j in range(3))
    # (ii) sign conditions, scaled
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        ds = (cap[s] - x[t]) @ n_[s]; dt = (cap[s] - x[u]) @ n_[t]; du = (cap[s] - x[t]) @ n_[u]
        m = min(ds, -dt, -du) / diam
        stats["sgn"] = min(stats["sgn"], m); check(m > 0, f"(ii) at {r}")
        # right angle at x[s] between arcs t and u
        ra = abs(unit(cap[t] - x[s]) @ unit(cap[u] - x[s])); stats["ra"] = max(stats["ra"], ra)
    # contact triangle angles
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        ang = np.degrees(np.arccos(unit(x[t] - x[s]) @ unit(x[u] - x[s])))
        if ang < stats["Amin"]: stats["Amin"] = ang; worst["Amin"] = r
        stats["Amax"] = max(stats["Amax"], ang)
    X0, y, K, h = lps_step(g)
    C0 = g["C0"]
    A = [m_of(*C[s]) for s in range(3)]; A0 = m_of(*C0)
    for u in range(3):
        s, t = (u + 1) % 3, (u + 2) % 3
        pts = [x[u], y[s], y[t]]          # opposite: piece 0 (x[u]? no) -- order pieces (0, s, t) <-> opposite points
        # pieces (phi_0, phi_s, phi_t): phi_0 opposite x_u, phi_s opposite y_t, phi_t opposite y_s
        P = [x[u], y[t], y[s]]
        col = abs(cross2(P[1] - P[0], P[2] - P[0])) / diam ** 2
        stats["collin"] = min(stats["collin"], col); check(col > 1e-12, f"collinear at {r}")
        Bp, res = lemma75_B([A0, A[s], A[t]], P)
        Cn = soddy_inner([C[s], C[t], C0])
        # recover the circle of B' = M(c, 2 - r): c = (B11 - B22, 2 B12), r = 2 - tr B'; compare scale-free
        cB = np.array([Bp[0, 0] - Bp[1, 1], 2 * Bp[0, 1]]); rB = 2 - np.trace(Bp)
        sc = Cn[1]
        e_good = (np.linalg.norm(cB - Cn[0]) + abs(rB - Cn[1])) / sc
        e_bad = (np.linalg.norm(cB - C[u][0]) + abs(rB - C[u][1])) / sc
        stats["sel"] = min(stats["sel"], e_bad)
        check(e_good < 1e-4 and e_bad > 1e-1, f"selection at {r}: {e_good} {e_bad}")
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        cen = (x[t] + cap[s] + x[u]) / 3
        stats["Y"] = max(stats["Y"], np.linalg.norm(y[s] - cen) / diam)
    AT = tri_area(*x)
    kk = [1 / C[s][1] for s in range(3)]; k0 = 1 / C0[1]
    for s in range(3):
        e = abs(tri_area(x[(s + 1) % 3], cap[s], x[(s + 2) % 3]) / AT - kk[s] / k0)
        stats["id1"] = max(stats.get("id1", 0), e)
    stats["id2"] = max(stats.get("id2", 0), abs(tri_area(*y) / AT - 1 / 3))
    for s in range(3):
        t, u = (s + 1) % 3, (s + 2) % 3
        ang = np.arccos(unit(x[t] - x[s]) @ unit(x[u] - x[s]))
        th = np.arccos(unit(C[t][0] - C0[0]) @ unit(C[u][0] - C0[0]))
        stats["id3"] = max(stats.get("id3", 0), abs(ang - th / 2))
    Agap = AT + 3 / 7 * sum(tri_area(x[(s + 1) % 3], cap[s], x[(s + 2) % 3]) for s in range(3))
    AV = 4 / 7 * tri_area(*y)
    k = AV / Agap
    stats["id4"] = max(stats.get("id4", 0), abs(k - 4 * k0 / (3 * (7 * k0 + 3 * sum(kk)))))
    if k < stats["kmin"]: stats["kmin"] = k; worst["kmin"] = r
    stats["kmax"] = max(stats["kmax"], k); stats["gT"] = max(stats["gT"], Agap / AT)
    stats["vTmin"] = min(stats["vTmin"], AV / AT); stats["vTmax"] = max(stats["vTmax"], AV / AT)
    n += 1
log(f"omega_scan: {n} configurations, radii (1, 10^e2, 10^e3), e2, e3 in [-5, 5] step 0.25")
log(f"  (ii) apex sign margin (min, /diam): {stats['sgn']:.3e}; right-angle |cos| max {stats['ra']:.2e}")
log(f"  (E) min |det|/diam^2 of new contact triangles {stats['collin']:.3e}; min distance of B'_u's circle to the wrong "
    f"option C_u (relative to r') {stats['sel']:.3e}; [Y] max |y_s - centroid|/diam {stats['Y']:.2e}")
log(f"  contact-triangle angles in [{stats['Amin']:.4f}, {stats['Amax']:.4f}] deg (min at radii {worst['Amin']})")
log(f"  kappa = area(V0)/area(gap) in [{stats['kmin']:.6f}, {stats['kmax']:.6f}] (min at {worst['kmin']}); "
    f"area(gap)/area(T) <= {stats['gT']:.6f}; area(V0)/area(T) in [{stats['vTmin']:.6f}, {stats['vTmax']:.6f}]")
log(f"  identities: max |area(Delta_s)/area(T) - k_s/k_0| {stats['id1']:.2e}; max |area(y-triangle)/area(T) - 1/3| "
    f"{stats['id2']:.2e}; max |angle_T(x_u) - theta_u/2| {stats['id3']:.2e} rad; max |kappa - 4k0/(3(7k0+3 sum k))| {stats['id4']:.2e}")
for key in ("id1", "id2", "id3", "id4"): check(stats[key] < 1e-6, key)
check(stats["kmin"] > 2 / 15, "kappa > 2/15")
log("RESULT:", "PASS" if not FAIL else f"FAIL ({len(FAIL)})")
out.close(); sys.exit(1 if FAIL else 0)
