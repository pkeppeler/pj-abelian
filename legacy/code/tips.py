import sys, json, numpy as np
sys.path.insert(0, "/home/claude")
from guess import exact_U
from scipy.ndimage import label
W, H = int(sys.argv[1]), int(sys.argv[2]); L = W + 1
N = int(0.55*W)                    # top-left window holds levels 1..5
e = np.fromfile(f"big/w{W}_h{H}.raw", dtype=np.uint8).reshape(H, W)
U = exact_U(e)[:N+2, :N+2]; del e
P = np.pad(U, 1)
dxx = (P[1:-1, 2:] - 2*P[1:-1, 1:-1] + P[1:-1, :-2])[:N, :N]
dyy = (P[2:, 1:-1] - 2*P[1:-1, 1:-1] + P[:-2, 1:-1])[:N, :N]
dxy = (P[2:, 2:] - P[2:, 1:-1] - P[1:-1, 2:] + P[1:-1, 1:-1])[:N, :N]
D = json.load(open(f"big/patches_cap_{W}.json"))
def quad(Hs):
    comps = [p for p in D["patches"] if tuple(p["H"]) == Hs]; big = max(comps, key=lambda p: p["cells"])
    a, b, c = Hs; return np.array([[a, c], [c, b]], float), np.array([big["p"], big["q"]])/L, big["r"]/L**2
def contact(Q1, Q2):
    A = Q1[0]-Q2[0]; g = Q1[1]-Q2[1]; return np.linalg.solve(A, -g)
def region(Hs):
    a, b, c = Hs; return (dxx == a) & (dyy == b) & (dxy == c)
def tip_dir(mask, v, R):
    # direction of the piece's sliver at point v (cells), from pixels within R of v
    ys, xs = np.nonzero(mask[max(0, int(v[1]-R)):int(v[1]+R), max(0, int(v[0]-R)):int(v[0]+R)])
    ys = ys + max(0, int(v[1]-R)); xs = xs + max(0, int(v[0]-R))
    d = np.c_[xs - v[0], ys - v[1]]; rr = np.hypot(d[:, 0], d[:, 1]); keep = (rr > 4) & (rr < R)
    if keep.sum() < 5: return None, 0
    u = d[keep]/rr[keep, None]; m = u.mean(0)
    return np.degrees(np.arctan2(m[1], m[0])), int(keep.sum())
R = max(12, W//120)
for n in range(1, 4):
    for kind, Hs, Hn, Ho, Hy in (("P", (2,1,-n), (2,1,-n-1), (2,1,-n+1), (1,2,-n)), ("Y", (1,2,-n), (1,2,-n-1), (1,2,-n+1), (2,1,-n))):
        Q, Qn, Qo, Qy = quad(Hs), quad(Hn), quad(Ho), quad(Hy)
        if kind == "P": w = np.array([0.0, -Q[1][1]/Q[0][1, 1]])
        else: w = np.array([-Q[1][0]/Q[0][0, 0], 0.0])
        rho, o, t = contact(Q, Qy), contact(Q, Qo), contact(Q, Qn)
        m = region(Hs); mn = region(Hn)
        out = []
        for nm, v, mk in (("wall", w, m), ("rung", rho, m), ("rail-out", o, m), ("tip of next", t, mn), ("side at tip", t, m)):
            ang, k = tip_dir(mk, v*L, R)
            out.append(f"{nm} {('%+6.1f' % ang) if ang is not None else '  n/a '}°")
        # centroid rule with MEASURED tangent directions at wall and rung
        a1 = np.radians(tip_dir(m, w*L, R)[0]); a2 = np.radians(tip_dir(m, rho*L, R)[0])
        M = np.array([[np.cos(a1), -np.cos(a2)], [np.sin(a1), -np.sin(a2)]])
        s = np.linalg.solve(M, rho - w); c = w + s[0]*np.array([np.cos(a1), np.sin(a1)])
        pred = (w + rho + c)/3
        print(f"W={W} {kind}{n}: " + ", ".join(out) + f" | tip measured ({t[0]:.4f},{t[1]:.4f}) centroid-rule ({pred[0]:.4f},{pred[1]:.4f})")
