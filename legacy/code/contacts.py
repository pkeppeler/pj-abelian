import json, numpy as np, itertools
D = json.load(open("big/patches_cap_4800.json")); W = D["W"]; L = W + 1
best = {}
for p in D["patches"]:
    k = tuple(p["H"])
    if k not in best or p["cells"] > best[k]["cells"]: best[k] = p
def cont(p):
    a, b, c = p["H"]
    A = np.array([[a, c], [c, b]], float); g = np.array([p["p"], p["q"]])/L; r0 = p["r"]/L**2
    return A, g, r0
pieces = {k: cont(v) for k, v in best.items() if v["cells"] >= 8000 and k[2] <= 0}
names = {k: (("P" if k[:2] == (2, 1) else "Y" if k[:2] == (1, 2) else "B") + (str(k[2]) if k[2] else "0")) for k in pieces}
print("continuum pieces (left half):", ", ".join(f"{names[k]}={list(k)}" for k in sorted(pieces, key=lambda k: (-k[2], k))))
def u(k, xi, eta):
    A, g, r0 = pieces[k]; return 0.5*(A[0,0]*xi**2 + 2*A[0,1]*xi*eta + A[1,1]*eta**2) + g[0]*xi + g[1]*eta + r0
print("\npairwise contacts (difference has a critical point with value ~0):")
for k1, k2 in itertools.combinations(pieces, 2):
    A = pieces[k1][0] - pieces[k2][0]; g = pieces[k1][1] - pieces[k2][1]; r0 = pieces[k1][2] - pieces[k2][2]
    if abs(np.linalg.det(A)) < 1e-9: continue
    z = np.linalg.solve(A, -g); val = 0.5*z@A@z + g@z + r0
    if abs(val) < 2e-4 and -0.01 <= z[0] <= 0.51 and -0.01 <= z[1] <= 0.7:
        print(f"  {names[k1]:>4} - {names[k2]:<4} touch at (xi, eta) = ({z[0]:.5f}, {z[1]:.5f}), gap {val:+.1e}")
print("\nboundary touches (minimum of the piece along an edge is ~0):")
for k in pieces:
    A, g, r0 = pieces[k]
    # top edge eta=0: 0.5 a xi^2 + g0 xi + r0
    xi = -g[0]/A[0,0]; v = u(k, xi, 0.0)
    if abs(v) < 2e-4 and -0.01 <= xi <= 0.51: print(f"  {names[k]:>4} touches top edge  at xi  = {xi:.5f}  (value {v:+.1e})")
    eta = -g[1]/A[1,1]; v = u(k, 0.0, eta)
    if abs(v) < 2e-4 and -0.01 <= eta <= 0.7: print(f"  {names[k]:>4} touches left edge at eta = {eta:.5f}  (value {v:+.1e})")
