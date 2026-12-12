"""Rigorous (exact-integer) certificate for the obstacle lower bound at a given W.

Theorem used (proof in NOTES.md): let D be a set of interior sites in the top part of the W x H grid,
psi an integer function on D u dD with psi <= 0 on dD minus the top sink, psi <= K g on the top sink
(g = x(W+1-x)), and Lap psi >= K on D.  Then K * v_id >= psi on D, where v_id = U_id - B is the
Le Borgne-Rossin odometer.  Hence v_id > 0 wherever psi > 0.
"""
import numpy as np, sys, json, os
import scipy.sparse.linalg as spla
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))
from obstacle import solve_chain, lap_matrix
from sandpile.core import load, exact_U

IDS = "/tmp/claude-0/s/341368454067/scratchpad/ids"


def certificate(W, v, K=10**6, delta=1e-5):
    Hh = v.shape[0]
    D = v > 0
    x = np.arange(1, W + 1)
    g = x * (W + 1 - x)
    L = lap_matrix(Hh, W)
    I = np.where(D.ravel())[0]
    bnd = np.zeros((Hh, W)); bnd[0] = g
    rhs = (1 + delta) - bnd.ravel()
    phi = np.zeros(Hh * W)
    phi[I] = spla.spsolve(L[I][:, I].tocsc(), rhs[I])
    # integer psi: floor(K phi) on D, boundary values exact (K g on top sink, 0 elsewhere)
    psi = np.zeros((Hh + 2, W + 2), dtype=np.int64)   # padded: row 0 = top sink, col 0/W+1 side sinks
    psi[0, 1:-1] = K * g
    inner = np.zeros(Hh * W, dtype=np.int64)
    inner[I] = np.floor(K * phi[I]).astype(np.int64)
    psi[1:-1, 1:-1] = inner.reshape(Hh, W)
    # exact checks
    P = psi
    lapP = P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:] - 4 * P[1:-1, 1:-1]
    ok_lap = bool((lapP[D] >= K).all())
    # boundary of D inside the grid: psi = 0 there by construction (outside D we set 0); side sinks 0
    ok_bnd = bool((psi[1:-1, 1:-1][~D] == 0).all()) and (psi[:, 0] == 0).all() and (psi[:, -1] == 0).all()
    assert not D[-1].any()
    pos = psi[1:-1, 1:-1] > 0
    depth = int(np.where(pos.any(1))[0].max()) + 1
    return ok_lap, ok_bnd, depth, int((lapP[D] - K).min())


def id_odometer_depth(W, H):
    a = load(f"{IDS}/w{W}_h{H}.raw", W, H)
    U = exact_U(a)
    x = np.arange(1, W + 1)
    B = x * (x - W - 1)
    v = U - B[None, :]
    assert v.min() >= 0
    rows = np.where((v[: H // 2] > 0).any(1))[0]
    from sandpile.core import cap_rows
    return int(rows.max()) + 1, cap_rows(a), int((v[: H // 2] > 0).sum(0)[W // 2])


if __name__ == "__main__":
    out = []
    Ws = [int(a) for a in sys.argv[1:]] or [150, 300, 600, 1200]
    res = solve_chain(Ws)
    for W in Ws:
        v = res[W][0]
        ok_lap, ok_bnd, depth, slack = certificate(W, v)
        H = W * 3 // 2
        try:
            od, cap, odc = id_odometer_depth(W, H)
        except FileNotFoundError:
            od = cap = odc = None
        r = dict(W=W, cert_lap_ok=ok_lap, cert_bnd_ok=bool(ok_bnd), certified_depth=depth,
                 obstacle_depth=int((v > 0).any(1).sum()), id_odometer_depth=od, id_cap_rows=cap,
                 id_odometer_depth_centre_col=odc, min_slack=slack)
        print(r, flush=True)
        out.append(r)
    json.dump(out, open("certificates.json", "w"), indent=1)
