"""Per-level corner observables from exact fits of P_n=(2,1,-n), Y_n=(1,2,-n), for all verified band-regime identities.
Seam-theory dictionary (brief sec. 6): P_n = q_c + (xi-S_xi)^2/2, Y_n = q_c + (eta-S_eta)^2/2 with linear part of q_c = -J int S.
Raw integer fit U = a/2 X^2 - n X Y + b/2 Y^2 + p X + q Y + r0 gives (L = W+1):
  S_xi = (p_Y - p_P)/L, S_eta = (q_P - q_Y)/L, I_xi = int S_xi = -q_P/L, I_eta = -p_Y/L.
X = S_xi + S_eta, Y = S_xi - S_eta, I_X = I_xi + I_eta, I_Y = I_xi - I_eta.
Wall check: r0_P = q_P^2/2, r0_Y = p_Y^2/2 (continuum wall law)."""
import sys, os, json, glob, numpy as np
from scipy.ndimage import label
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from sandpile.core import second_diffs, exact_U, load, REPO
SCR = "/tmp/claude-0/s/277333576667/scratchpad"

def quadrant(W, H):
    f = f"{SCR}/Uq_{W}.npy"
    if os.path.exists(f) and W in (4800, 7200): return np.load(f)
    e = load(f"{SCR}/small/w{W}_h{H}.raw", W, H)
    U = exact_U(e)
    return U[: int(0.8 * W), : W // 2 + 2]

def fit_level(U, n, a, b):
    dxx, dyy, dxy = second_diffs(U)
    dxx, dyy, dxy = dxx[:-2, :-2], dyy[:-2, :-2], dxy[:-2, :-2]
    m = (dxx == a) & (dyy == b) & (dxy == -n)
    lab, k = label(m)
    if k == 0: return None
    sz = np.bincount(lab.ravel()); sz[0] = 0; i = int(np.argmax(sz))
    ys, xs = np.nonzero(lab == i); X = xs + 1.0; Y = ys + 1.0
    rest = U[ys, xs] - (a / 2 * X**2 - n * X * Y + b / 2 * Y**2)
    A = np.c_[X, Y, np.ones_like(X)]
    sol, *_ = np.linalg.lstsq(A, rest, rcond=None)
    ex = np.abs(rest - A @ sol) < 1e-6
    if ex.mean() < 1:
        sol, *_ = np.linalg.lstsq(A[ex], rest[ex], rcond=None); ex = np.abs(rest - A @ sol) < 1e-6
    return dict(p=float(sol[0]), q=float(sol[1]), r0=float(sol[2]), cells=int(sz[i]), exact=float(ex.mean()))

def run(W, H, nmax=8):
    U = quadrant(W, H); L = W + 1; rows = []
    for n in range(nmax + 1):
        P = fit_level(U, n, 2, 1); Yp = fit_level(U, n, 1, 2)
        if P is None or Yp is None: break
        Sx, Se = (Yp["p"] - P["p"]) / L, (P["q"] - Yp["q"]) / L
        Ix, Ie = -P["q"] / L, -Yp["p"] / L
        rows.append(dict(n=n, Sxi=Sx, Seta=Se, Ixi=Ix, Ieta=Ie, X=Sx + Se, Y=Sx - Se, IX=Ix + Ie, IY=Ix - Ie,
                         wallP=(P["r0"] - P["q"]**2 / 2) / L**2, wallY=(Yp["r0"] - Yp["p"]**2 / 2) / L**2,
                         cells=[P["cells"], Yp["cells"]], exact=min(P["exact"], Yp["exact"]), raw=[P, Yp]))
    return rows

if __name__ == "__main__":
    grids = [(150, 225), (200, 300), (240, 360), (300, 450), (360, 540), (420, 630), (500, 750), (600, 900), (720, 1080),
             (840, 1260), (1000, 1500), (1200, 1800), (1440, 2160), (1680, 2520), (2000, 3000), (2400, 3600), (2880, 4320),
             (4800, 7200), (7200, 10800)]
    out = {}
    for W, H in grids:
        rows = run(W, H); out[W] = rows
        r0 = rows[0]
        print(f"W={W:5d} levels={len(rows)} beta={r0['Seta']:.6f} X0={r0['X']:.6f} lam01={rows[1]['X']/r0['X']:.5f} "
              f"G01={(rows[1]['IX']+rows[1]['X'])/(r0['IX']+r0['X']):.5f} tau0={r0['IX']/r0['X']:.5f} exact={min(r['exact'] for r in rows):.3f}", flush=True)
    json.dump(out, open("measure.json", "w"), indent=0)
