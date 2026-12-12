import sys, json, numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, "/home/claude")
from guess import exact_U
from scipy.ndimage import uniform_filter, label, binary_erosion
W, H = 4800, 7200; L = W + 1; N = int(0.62*W)
e = np.fromfile(f"big/w{W}_h{H}.raw", dtype=np.uint8).reshape(H, W)
U = exact_U(e)[:N+2, :N+2].astype(np.float64); del e
P = np.pad(U, 1)
D3 = [(P[1:-1, 2:] - 2*P[1:-1, 1:-1] + P[1:-1, :-2])[:N, :N], (P[2:, 1:-1] - 2*P[1:-1, 1:-1] + P[:-2, 1:-1])[:N, :N],
      (P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1])[:N, :N]]
k = 12
F = [uniform_filter(v.astype(np.float32), k, mode="nearest") for v in D3]
def fit(a, b, c):
    m = (np.abs(F[0]-a) < 2e-3) & (np.abs(F[1]-b) < 2e-3) & (np.abs(F[2]-c) < 2e-3)
    lab, n = label(m)
    if n == 0: return None
    sizes = np.bincount(lab.ravel()); i = int(np.argmax(sizes[1:])) + 1
    if sizes[i] < 60: return None
    for it in (k//2, 2, 0):
        mm = binary_erosion(lab == i, iterations=it) if it else (lab == i)
        if mm.sum() >= 40: break
    ys, xs = np.nonzero(mm); X = xs + 1.0; Y = ys + 1.0
    rest = U[ys, xs] - (a/2*X**2 + c*X*Y + b/2*Y**2)
    sol, *_ = np.linalg.lstsq(np.c_[X, Y, np.ones(len(X))], rest, rcond=None)
    return dict(A=np.array([[a, c], [c, b]]), g=sol[:2]/L, r=sol[2]/L**2, cells=int(sizes[i]))
rows = []
fracs = sorted({Fr(-p, q) for q in range(1, 5) for p in range(0, 2*q+1) if Fr(-p, q) >= -2})
for c in fracs:
    q = c.denominator; cf = float(c)
    Pq = fit(1 + 1/q**2, 1.0, cf); Yq = fit(1.0, 1 + 1/q**2, cf)
    if not (Pq and Yq): print(f"  c={str(c):>5}: missing ({'P' if not Pq else ''}{'Y' if not Yq else ''})"); continue
    A = Pq["A"] - Yq["A"]; g = Pq["g"] - Yq["g"]; S = np.linalg.solve(A, -g)
    gap = 0.5*S@A@S + g@S + Pq["r"] - Yq["r"]
    v = Pq["A"]@S + Pq["g"]; u0 = 0.5*S@Pq["A"]@S + Pq["g"]@S + Pq["r"]
    rows.append((cf, S, v, u0)); print(f"  c={str(c):>5}: seam ({S[0]:.5f}, {S[1]:.5f})  grad ({v[0]:+.5f}, {v[1]:+.5f})  u {u0:+.6f}  gap {gap:+.1e}  cells {Pq['cells']}/{Yq['cells']}")
json.dump([(c, S.tolist(), v.tolist(), u0) for c, S, v, u0 in rows], open("big/ford_seam.json", "w"))
