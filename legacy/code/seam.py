import sys, json, numpy as np
sys.path.insert(0, "/home/claude")
from guess import exact_U
from scipy.ndimage import uniform_filter, label, find_objects, binary_erosion
W, H = int(sys.argv[1]), int(sys.argv[2]); L = W + 1; N = int(0.62*W)
e = np.fromfile(f"big/w{W}_h{H}.raw", dtype=np.uint8).reshape(H, W)
U = exact_U(e)[:N+2, :N+2].astype(np.float64); del e
P = np.pad(U, 1)
dxx = (P[1:-1, 2:] - 2*P[1:-1, 1:-1] + P[1:-1, :-2])[:N, :N].astype(np.float32)
dyy = (P[2:, 1:-1] - 2*P[1:-1, 1:-1] + P[:-2, 1:-1])[:N, :N].astype(np.float32)
dxy = (P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1])[:N, :N].astype(np.float32)
k = 8
F = [uniform_filter(v, k, mode="nearest") for v in (dxx, dyy, dxy)]
def fit(Hs, minsize):
    a, b, c = Hs
    m = (np.abs(F[0]-a) < 1e-3) & (np.abs(F[1]-b) < 1e-3) & (np.abs(F[2]-c) < 1e-3)
    lab, n = label(m)
    if n == 0: return None
    sizes = np.bincount(lab.ravel()); i = int(np.argmax(sizes[1:])) + 1
    if sizes[i] < minsize: return None
    for it in (k//2, 2, 0):
        mm = binary_erosion(lab == i, iterations=it) if it else (lab == i)
        if mm.sum() >= 30: break
    ys, xs = np.nonzero(mm); X = xs + 1.0; Y = ys + 1.0
    rest = U[ys, xs] - (a/2*X**2 + c*X*Y + b/2*Y**2)
    Am = np.c_[X, Y, np.ones(len(X))]
    sol, *_ = np.linalg.lstsq(Am, rest, rcond=None)
    res = rest - Am@sol
    A = np.array([[a, c], [c, b]]); g = sol[:2]/L; r0 = sol[2]/L**2
    return dict(A=A, g=g, r=r0, cells=int(sizes[i]), periodic_amp=float(res.max()-res.min()))
def contact(q1, q2):
    A = q1["A"]-q2["A"]; g = q1["g"]-q2["g"]; r0 = q1["r"]-q2["r"]
    z = np.linalg.solve(A, -g); return z, 0.5*z@A@z + g@z + r0
out = {}
for n in range(0, 5):
    for nm, Hs in ((f"P{n}", (2, 1, -n)), (f"Y{n}", (1, 2, -n)), (f"Z+{n}", (1.25, 1, -n-0.5)), (f"Z-{n}", (1, 1.25, -n-0.5))):
        q = fit(Hs, 40 if nm[0] == "Z" else 400)
        if q: out[nm] = q
print("found:", {k_: (v["cells"], round(v["periodic_amp"], 2)) for k_, v in out.items()})
seam = []
for n in range(0, 5):
    for i, j, lab_ in ((f"P{n}", f"Y{n}", f"rung {n}   (c = {-n})"), (f"Z+{n}", f"Z-{n}", f"half {n}   (c = {-n-0.5})")):
        if i in out and j in out:
            z, gap = contact(out[i], out[j]); seam.append((-n if "rung" in lab_ else -n-0.5, z))
            print(f"  {lab_:22s} seam point ({z[0]:.5f}, {z[1]:.5f})  gap {gap:+.1e}")
    for i, j in ((f"Z+{n}", f"P{n}"), (f"Z+{n}", f"P{n+1}"), (f"Z-{n}", f"Y{n}"), (f"Z-{n}", f"Y{n+1}")):
        if i in out and j in out:
            z, gap = contact(out[i], out[j]); print(f"      check {i}-{j}: gap {gap:+.1e}")
json.dump({k_: dict(A=v["A"].tolist(), g=v["g"].tolist(), r=v["r"]) for k_, v in out.items()}, open(f"big/seam_{W}.json", "w"))
