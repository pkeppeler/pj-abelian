import json, numpy as np
def load(W):
    D = json.load(open(f"big/patches_cap_{W}.json")); L = W + 1; best = {}
    for p in D["patches"]:
        k = tuple(p["H"])
        if k[2] <= 0 and (k not in best or p["cells"] > best[k]["cells"]): best[k] = p
    out = {}
    for k, p in best.items():
        a, b, c = k
        if (a, b) not in ((2, 1), (1, 2)): continue
        out[("P" if (a, b) == (2, 1) else "Y") + str(-c)] = (np.array([[a, c], [c, b]], float), np.array([p["p"], p["q"]])/L, p["r"]/L**2)
    return out
def gap(Q, i, j):
    A = Q[i][0]-Q[j][0]; g = Q[i][1]-Q[j][1]; r0 = Q[i][2]-Q[j][2]
    z = np.linalg.solve(A, -g); return 0.5*z@A@z + g@z + r0, z
Q2, Q4 = load(2400), load(4800)
print("pieces at 4800:", sorted(Q4, key=lambda s: (int(s[1:]), s)), " at 2400:", sorted(Q2, key=lambda s: (int(s[1:]), s)))
pairs = [("P0","Y0")] + [(f"P{n}", f"Y{n}") for n in range(1, 7)] + [(f"P{n}", f"P{n+1}") for n in range(0, 6)] + \
        [(f"Y{n}", f"Y{n+1}") for n in range(0, 6)] + [(f"P{n}", f"Y{n+1}") for n in range(0, 6)] + [(f"Y{n}", f"P{n+1}") for n in range(0, 6)]
print(f"{'pair':10s} {'gap@2400':>11s} {'gap@4800':>11s}  ratio   contact point at 4800")
for i, j in pairs:
    if i in Q4 and j in Q4 and i in Q2 and j in Q2:
        g2, _ = gap(Q2, i, j); g4, z = gap(Q4, i, j)
        print(f"{i+'-'+j:10s} {g2:+11.2e} {g4:+11.2e}  {g2/g4 if g4 else float('inf'):7.2f}   ({z[0]:.4f}, {z[1]:.4f})")
