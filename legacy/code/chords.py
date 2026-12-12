import json, numpy as np
def load(W):
    D = json.load(open(f"big/patches_cap_{W}.json")); L = W + 1; Q = {}
    for nm, ab in (("P", (2, 1)), ("Y", (1, 2))):
        for n in range(0, 7):
            comps = [p for p in D["patches"] if tuple(p["H"]) == (*ab, -n)]
            if not comps: continue
            big = max(comps, key=lambda p: p["cells"])
            A = np.array([[ab[0], -n], [-n, ab[1]]], float)
            Q[f"{nm}{n}"] = (A, np.array([big["p"], big["q"]])/L, big["r"]/L**2)
    return Q
def contact(Q, i, j):
    A = Q[i][0]-Q[j][0]; g = Q[i][1]-Q[j][1]; return np.linalg.solve(A, -g)
def wall(Q, i):
    A, g, r = Q[i]
    return np.array([0.0, -g[1]/A[1, 1]]) if i[0] == "P" else np.array([-g[0]/A[0, 0], 0.0])
def slope(a, b): return (b[1]-a[1])/(b[0]-a[0])
for W in (2400, 4800):
    Q = load(W); print(f"W={W}")
    for n in range(0, 5):
        for s in "PY":
            i, out, inn = f"{s}{n}", f"{s}{n-1}", f"{s}{n+1}"
            if i not in Q or inn not in Q: continue
            w = wall(Q, i); row = f"  {i}: wall->inner-rail slope {slope(w, contact(Q, i, inn)):+.4f}"
            if out in Q: row += f"   wall->outer-rail slope {slope(w, contact(Q, i, out)):+.4f}"
            print(row)
