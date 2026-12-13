"""First-order corrector test: phi_W(xi) = (U(x) - L^2 u(x/L)) / L at fixed continuum points xi, for every width.
u = the closed-form continuum piece whose Hessian equals the patch's Hessian at that cell (Ford/wall/band pieces only).
If U = L^2 u + L phi + O(1) with phi independent of W, phi_W(xi) agrees across W up to O(1/L).
Sample points: centroids of the 4800 patches with >= 20000 quarter cells (continuum pieces only)."""
import os, sys, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_patches import load
from continuum import lookup
from common import load_q
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../L10"))
from l10core import ev

def main():
    Ws = [int(x) for x in sys.argv[1].split(",")]
    Z0 = load(4800); L0 = 4801
    pts = []
    for P in Z0["patches"]:
        nq = int(((P.ys < Z0["Hq"]) & (P.xs < Z0["Wq"])).sum())
        lk = lookup(P.A)
        if nq >= 20000 and lk and P.A != (2, 0, 0):
            j = len(P.ys) // 2
            # use the medoid-ish cell: the cell closest to the centroid
            cy, cx = P.ys.mean(), P.xs.mean()
            k = np.argmin((P.ys - cy) ** 2 + (P.xs - cx) ** 2)
            pts.append((lk[0][0], P.A, (P.xs[k] + 1) / L0, (P.ys[k] + 1) / L0))
    table = collections.defaultdict(dict)
    for W in Ws:
        Z = load(W); L = W + 1; owner = Z["owner"]; ps = Z["patches"]
        eq, Uq, H = load_q(W); Uq = np.asarray(Uq); Hq, Wq = Uq.shape
        for name, A, xi, eta in pts:
            X = int(round(xi * L)); Y = int(round(eta * L)); r, c = Y - 1, X - 1
            if r >= owner.shape[0] or c >= owner.shape[1]: continue
            o = owner[r, c]
            if o < 0 or ps[o].A != A: continue
            uu = ev(lookup(A)[0][1], X / L, Y / L)
            rr = r if r < Hq else H - 1 - r; cc = c if c < Wq else W - 1 - c
            table[(name, round(xi, 3), round(eta, 3))][W] = (int(Uq[rr, cc]) - L * L * uu) / L
    print("phi_W at fixed points (blank: the cell is not in a patch with that Hessian at that W)")
    print("%-28s" % "point" + "".join("%9d" % W for W in Ws))
    for k, v in table.items():
        print("%-28s" % str(k) + "".join(("%9.4f" % v[W]) if W in v else "%9s" % "" for W in Ws))

if __name__ == "__main__" and len(sys.argv) == 2:
    main()


def mode_fit(Ws):
    """Fit phi_W(pt) = phi0(pt) + eps_W * psi(pt) for candidate modes psi; report residual RMS vs raw W-spread."""
    from l10core import grad
    Z0 = load(4800); L0 = 4801
    pts = []
    for P in Z0["patches"]:
        nq = int(((P.ys < Z0["Hq"]) & (P.xs < Z0["Wq"])).sum())
        lk = lookup(P.A)
        if nq >= 20000 and lk and P.A != (2, 0, 0):
            cy, cx = P.ys.mean(), P.xs.mean()
            k = np.argmin((P.ys - cy) ** 2 + (P.xs - cx) ** 2)
            pts.append((lk[0][1], P.A, (P.xs[k] + 1) / L0, (P.ys[k] + 1) / L0))
    data = {}
    for W in Ws:
        Z = load(W); L = W + 1; owner = Z["owner"]; ps = Z["patches"]
        eq, Uq, H = load_q(W); Uq = np.asarray(Uq); Hq, Wq = Uq.shape
        for n, (pc, A, xi, eta) in enumerate(pts):
            X = int(round(xi * L)); Y = int(round(eta * L)); r, c = Y - 1, X - 1
            o = owner[r, c] if r < owner.shape[0] and c < owner.shape[1] else -1
            if o < 0 or ps[o].A != A: continue
            rr = r if r < Hq else H - 1 - r; cc = c if c < Wq else W - 1 - c
            data[(W, n)] = (int(Uq[rr, cc]) - L * L * ev(pc, X / L, Y / L)) / L
    full = [n for n in range(len(pts)) if all((W, n) in data for W in Ws)]
    Phi = np.array([[data[(W, n)] for n in full] for W in Ws])   # W x pts
    dev = Phi - Phi.mean(0)
    print("points present at all widths:", len(full), " raw RMS of W-deviations: %.4f" % np.sqrt((dev ** 2).mean()))
    modes = {}
    for n in full:
        pc, A, xi, eta = pts[n]
        gx, ge = grad(pc, xi, eta)
        u = ev(pc, xi, eta)
        modes.setdefault("vertical -eta u_eta", []).append(-eta * ge)
        modes.setdefault("horizontal -xi u_xi", []).append(-xi * gx)
        modes.setdefault("scale 2u - xi.grad u", []).append(2 * u - xi * gx - eta * ge)
        modes.setdefault("shift eta: -u_eta", []).append(-ge)
    U_, S_, Vt = np.linalg.svd(dev, full_matrices=False)
    print("SVD of W-deviations: singular values", np.round(S_[:5], 4), " first mode share %.3f" % (S_[0] ** 2 / (S_ ** 2).sum()))
    v1 = Vt[0]
    for name, m in modes.items():
        m = np.array(m)
        eps = dev @ m / (m @ m)
        res = dev - np.outer(eps, m)
        corr = abs(v1 @ m) / np.linalg.norm(m)
        print("  mode %-24s residual RMS %.4f  |cos(first SVD mode, psi)| %.3f" % (name, np.sqrt((res ** 2).mean()), corr))
    return full, Phi, pts


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] == "modes":
    mode_fit([int(x) for x in sys.argv[1].split(",")])


def eps_vs_cap(Ws):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../L1"))
    from measure import cap_rows_q
    from l10core import grad
    full, Phi, pts = mode_fit(Ws)
    m = []
    for n in full:
        pc, A, xi, eta = pts[n]
        m.append(-eta * grad(pc, xi, eta)[1])
    m = np.array(m)
    eps = (Phi - Phi.mean(0)) @ m / (m @ m)
    h = 0.6813970699330243   # cap / L limit (L1: model h = ratio/2)
    print("W, eps_W (vertical mode amplitude, relative), cap, cap - h L")
    rows = []
    for W, e in zip(Ws, eps):
        eq, Uq, H = load_q(W)
        cap = cap_rows_q(eq); off = cap - h * (W + 1)
        rows.append((W, e, cap, off)); print("%6d %8.4f %6d %7.3f" % (W, e, cap, off))
    E = np.array([r[1] for r in rows]); O = np.array([r[3] for r in rows])
    print("corr(eps, cap offset) = %.3f; slope %.3f" % (np.corrcoef(E, O)[0, 1], np.polyfit(O, E, 1)[0]))


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] == "cap":
    eps_vs_cap([int(x) for x in sys.argv[1].split(",")])
