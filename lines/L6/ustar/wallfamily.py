"""Top-wall Ford family between consecutive Y_n wall contacts.
Piece W_c, c = p/k in (n, n+1) (here c <= 0), Hessian (1/k^2, 2, c): the Ford circle tangent to the line x = -2.
Unknowns: linear part (gx, ge) and constant r0. Equations: gap(W_c, parent_a) = 0, gap(W_c, parent_b) = 0, and
min of W_c on the wall eta = 0 equals 0 (r0 = gx^2 / (2a)).  Parents of c are its Farey parents in the wall family
(level 0 parents are Y_n, Y_{n+1}).  Recursive; checks: real solution exists, contact points ordered along the wall
and inside the parent triangle, eta of contacts > 0, triangles acute."""
import numpy as np, json, sys
from fractions import Fraction
from scipy.optimize import fsolve
from pieces import piece_table
kinds, T, A, h = piece_table(N=30, depth=8)
idx = {(k, round(c, 12)): i for i, (k, c) in enumerate(zip(kinds, T[:, 0]))}

def Yq(n):
    c, k, a, b, cc, gx, ge, r0 = T[idx[("Y", float(n))]]
    return dict(H=np.array([[a, cc], [cc, b]]), g=np.array([gx, ge]), r=r0, c=Fraction(n), k=1)

def gapz(f1, f2):
    dA = f1["H"] - f2["H"]; dg = f1["g"] - f2["g"]; dr = f1["r"] - f2["r"]
    z = np.linalg.solve(dA, -dg)
    return 0.5 * z @ dA @ z + dg @ z + dr, z

def wall_contact(f):
    return -f["g"][0] / f["H"][0, 0]

def solve_child(fa, fb, c, k):
    Hc = np.array([[1 / k ** 2, float(c)], [float(c), 2.0]])
    def eqs(v):
        gx, ge = v
        f = dict(H=Hc, g=np.array([gx, ge]), r=gx * gx / (2 * Hc[0, 0]))
        return [gapz(f, fa)[0] * 1e3, gapz(f, fb)[0] * 1e3]
    sols = []
    xa, xb = wall_contact(fa), wall_contact(fb)
    for t0 in np.linspace(0.05, 0.95, 7):
        xw = xa + t0 * (xb - xa)
        for ge0 in (fa["g"][1], fb["g"][1], 0.5 * (fa["g"][1] + fb["g"][1])):
            v, info, ier, msg = fsolve(eqs, [-xw * Hc[0, 0], ge0], full_output=True, xtol=1e-14)
            if ier == 1 and np.max(np.abs(eqs(v))) < 1e-9:
                sols.append(tuple(np.round(v, 10)))
    sols = sorted(set(sols))
    out = []
    for s in sols:
        f = dict(H=Hc, g=np.array(s), r=s[0] ** 2 / (2 * Hc[0, 0]), c=c, k=k)
        out.append(f)
    return out

def angles(z1, z2, z3):
    a = []
    for (p, q, r) in ((z1, z2, z3), (z2, z3, z1), (z3, z1, z2)):
        u, w = q - p, r - p
        a.append(np.degrees(np.arccos(np.clip(u @ w / np.linalg.norm(u) / np.linalg.norm(w), -1, 1))))
    return a

if __name__ == "__main__":
    report = dict(levels=[], problems=[])
    depth = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    for n in (-1, -2):
        fa, fb = Yq(n), Yq(n + 1)
        print("interval [%d, %d]: Y wall contacts xi = %.6f, %.6f; Y/Y contact z = %s" % (n, n + 1, wall_contact(fa), wall_contact(fb), gapz(fa, fb)[1].round(6)))
        stack = [(fa, fb, 0)]
        nsol = []; nodes = 0
        while stack:
            fa, fb, d = stack.pop()
            if d >= depth: continue
            c = Fraction(fa["c"].numerator + fb["c"].numerator, fa["c"].denominator + fb["c"].denominator)
            k = fa["k"] + fb["k"]
            sols = solve_child(fa, fb, c, k)
            xa, xb = wall_contact(fa), wall_contact(fb)
            za, zb, zab = gapz(fa, fb)[1], None, None
            good = []
            for f in sols:
                xw = wall_contact(f)
                z1 = gapz(f, fa)[1]; z2 = gapz(f, fb)[1]
                between = min(xa, xb) < xw < max(xa, xb)
                below = z1[1] > 0 and z2[1] > 0
                good.append((between and below, f, xw, z1, z2))
            ok = [g for g in good if g[0]]
            nsol.append(len(ok)); nodes += 1
            if len(ok) != 1:
                report["problems"].append(dict(c=str(c), n_solutions=len(sols), n_valid=len(ok),
                                               sols=[(round(g[2], 6), g[3].round(6).tolist(), g[4].round(6).tolist()) for g in good]))
                if not ok: continue
            _, f, xw, z1, z2 = ok[0]
            # triangle: parent-parent contact, and the two child-parent contacts
            zab = gapz(fa, fb)[1]
            ang = angles(z1, z2, zab)
            report["levels"].append(dict(c=str(c), k=k, xi_wall=xw, z_a=z1.tolist(), z_b=z2.tolist(), angles=ang))
            stack.append((fa, f, d + 1)); stack.append((f, fb, d + 1))
        print("  nodes %d, unique valid solution at %d, none at %d, several at %d" % (nodes, sum(1 for s in nsol if s == 1), sum(1 for s in nsol if s == 0), sum(1 for s in nsol if s > 1)))
    L_ = report["levels"]
    angs = np.array([l["angles"] for l in L_])
    print("triangles (parent contact + two child contacts): min angle %.2f, max angle %.2f" % (angs.min(), angs.max()))
    print("problems:", len(report["problems"]))
    for p in report["problems"][:8]: print("  ", p)
    for l in sorted(L_, key=lambda l: float(Fraction(l["c"])))[:12]:
        print("  c=%s k=%d wall xi=%.6f z_a=%s z_b=%s" % (l["c"], l["k"], l["xi_wall"], np.round(l["z_a"], 5), np.round(l["z_b"], 5)))
    json.dump(report, open("wallfamily.json", "w"), indent=1, default=float)
