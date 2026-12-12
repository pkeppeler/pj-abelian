"""Exact certificate for the K_L lower bound.

Lemma (proof in NOTES.md 5.1): let P be an integer function on the W x H grid plus sink, P = 0 on the sink,
K > 0 an integer, and suppose at every interior site with P(x) > K B(x):
      D1(x) + K * ceil(D2(x) / K) > 3K,   D1 = P(x+e1) + P(x-e1) - 2P(x), D2 likewise in y.
Then P <= K U_id everywhere.  (At a maximum point x0 of P - K U_id, if positive: P(x0) > K B(x0), and
D_i P(x0) <= K D_i U_id(x0) with D_i U_id integers summing to e(x0) <= 3, contradiction.)
Hence the identity's odometer is > 0 wherever P > K B.
Phi = max(B, U~ + eps chi) with U~ the numerical K_L solution, chi = (x-xc)^2 + (y-yc)^2 - C <= 0.
"""
import numpy as np, sys, json


def certify(W, u, L_rows, K=2**40, eps=1e-8):
    N = W + 1
    Mm, Nn = u.shape          # interior rows 1..Mm, cols 1..W
    H = 2 * L_rows + 2        # any H with the band in the middle works; we check the top part only
    x = np.arange(1, W + 1)
    Bx = x * (x - W - 1)
    U = u * N * N             # lattice units
    rows = Mm
    yy, xx = np.mgrid[1:rows + 1, 1:W + 1]
    xc, yc = (W + 1) / 2, 1.0
    chi = (xx - xc) ** 2 + (yy - yc) ** 2
    chi = chi - chi.max() - 1.0
    Phi = np.maximum(Bx[None, :].astype(float), U + eps * chi)
    # padded integer array: row 0 = top sink, cols 0 and W+1 = side sinks, extra rows below = band
    P = np.zeros((rows + 3, W + 2), dtype=np.int64)
    P[1:rows + 1, 1:W + 1] = np.floor(Phi * K).astype(np.int64)
    P[rows + 1:, 1:W + 1] = (Bx * K)[None, :]
    KB = (Bx * K)[None, :]
    C = P[1:rows + 1, 1:W + 1]
    D1 = P[1:rows + 1, 2:] + P[1:rows + 1, :-2] - 2 * C
    D2 = P[2:rows + 2, 1:W + 1] + P[0:rows, 1:W + 1] - 2 * C
    ceilD2 = -((-D2) // K)
    act = C > KB
    ok = bool(((D1 + K * ceilD2) > 3 * K)[act].all())
    nbad = int((~((D1 + K * ceilD2) > 3 * K) & act).sum())
    col = act[:, (W - 1) // 2] | act[:, W // 2]
    depth = int(np.where(act.any(1))[0].max()) + 1
    return ok, nbad, depth


if __name__ == "__main__":
    out = []
    for W in map(int, sys.argv[1:]):
        u = np.load(f"/tmp/claude-0/s/341368454067/scratchpad/kl_W{W}.npy")
        ok, nbad, depth = certify(W, u, u.shape[0])
        r = dict(W=W, certified=ok, n_violations=nbad, certified_depth_rows=depth)
        print(r, flush=True); out.append(r)
    json.dump(out, open("kl_cert_" + "_".join(sys.argv[1:]) + ".json", "w"), indent=1)
