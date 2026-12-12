import sys, json, numpy as np, time
from fractions import Fraction as Fr
from scipy.ndimage import uniform_filter, label, binary_erosion
W = int(sys.argv[1]); Qmax = int(sys.argv[2]); cmin = float(sys.argv[3]); L = W + 1
d = np.load(f"d2_{W}.npz") if False else None
U = np.load(f"U_top_{W}.npy")
R, C = int(0.45*L), int(0.62*L)
U = U[:R+2, :C+2].astype(np.float64)
P = np.pad(U, 1)
D3 = [(P[1:-1, 2:] - 2*P[1:-1, 1:-1] + P[1:-1, :-2])[:R, :C].astype(np.float32), (P[2:, 1:-1] - 2*P[1:-1, 1:-1] + P[:-2, 1:-1])[:R, :C].astype(np.float32),
      (P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1])[:R, :C].astype(np.float32)]
Fcache = {}
def filt(k):
    if k not in Fcache: Fcache[k] = [uniform_filter(v, k, mode="nearest") for v in D3]
    return Fcache[k]
def fit(a, b, c, k, minsize):
    F = filt(k)
    m = (np.abs(F[0]-a) < 1.5e-3) & (np.abs(F[1]-b) < 1.5e-3) & (np.abs(F[2]-c) < 1.5e-3)
    lab, n = label(m)
    if n == 0: return None
    sizes = np.bincount(lab.ravel()); i = int(np.argmax(sizes[1:])) + 1
    if sizes[i] < minsize: return None
    best = None
    for it in (k//2, max(k//4,1), 1, 0):
        mm = binary_erosion(lab == i, iterations=it) if it else (lab == i)
        if mm.sum() >= 3*k*k or it == 0: best = mm; break
    ys, xs = np.nonzero(best); X = xs + 1.0; Y = ys + 1.0
    rest = U[ys, xs] - (a/2*X**2 + c*X*Y + b/2*Y**2)
    Am = np.c_[X, Y, np.ones(len(X))]
    sol, *_ = np.linalg.lstsq(Am, rest, rcond=None); res = rest - Am@sol
    return dict(A=np.array([[a, c], [c, b]]), g=sol[:2]/L, r=sol[2]/L**2, cells=int(sizes[i]), used=int(best.sum()), amp=float(res.max()-res.min()))
rows = []; t0 = time.time()
fracs = sorted({Fr(p, q) for q in range(1, Qmax+1) for p in range(int(np.floor(cmin*q)), 1) if Fr(p, q) >= cmin})
for c in fracs:
    q = c.denominator; cf = float(c); got = None
    for k in sorted({2*q, q, 4*q} - {1}) if q > 1 else (2, 4):
        Pq = fit(1 + 1/q**2, 1.0, cf, k, max(40, 2*k*k)); Yq = fit(1.0, 1 + 1/q**2, cf, k, max(40, 2*k*k))
        if Pq and Yq: got = (k, Pq, Yq); break
    if not got: print(f"  c={str(c):>6}: not found", flush=True); continue
    k, Pq, Yq = got
    A = Pq["A"] - Yq["A"]; g = Pq["g"] - Yq["g"]; S = np.linalg.solve(A, -g)
    gap = 0.5*S@A@S + g@S + Pq["r"] - Yq["r"]
    v = Pq["A"]@S + Pq["g"]; u0 = 0.5*S@Pq["A"]@S + Pq["g"]@S + Pq["r"]
    rows.append(dict(c=cf, p=c.numerator, q=q, S=S.tolist(), v=v.tolist(), u=u0, gap=gap, k=k, cells=[Pq["cells"], Yq["cells"]], amp=[Pq["amp"], Yq["amp"]],
                     P=dict(g=Pq["g"].tolist(), r=Pq["r"]), Y=dict(g=Yq["g"].tolist(), r=Yq["r"])))
    print(f"  c={str(c):>6} k={k:2d}: S ({S[0]:.5f}, {S[1]:.5f}) gap {gap:+.1e} cells {Pq['cells']}/{Yq['cells']} amp {Pq['amp']:.1f}/{Yq['amp']:.1f}", flush=True)
json.dump(rows, open(f"ford8_{W}.json", "w"))
print("time", time.time()-t0)
