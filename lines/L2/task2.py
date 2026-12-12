"""Task 2: seam_points.json (S at W=7200 and 4800, error estimates) + checks of Farey contact law, wall laws, centre."""
import json, numpy as np
from fractions import Fraction as Fr
from test3 import load, interval, neighbours
Ws = [2400, 2880, 4800, 7200]
D = {W: load(f"data/seam_W{W}.json") for W in Ws}
raw = {W: {Fr(r["p"], r["q"]): r for r in json.load(open(f"data/seam_W{W}.json"))["rows"]} for W in Ws}
pts = []
for c in sorted(D[7200]):
    e = dict(c=str(c), cf=float(c), q=c.denominator, S7200=D[7200][c]["S"].tolist(), w7200=D[7200][c]["w"].tolist(), rho7200=D[7200][c]["rho"],
             cells7200=raw[7200][c]["cells"])
    if c in D[4800]:
        e["S4800"] = D[4800][c]["S"].tolist(); e["err"] = float(np.abs(D[7200][c]["S"] - D[4800][c]["S"]).max())
    others = [D[W][c]["S"] for W in Ws if c in D[W]]
    e["nW"] = len(others); e["spread"] = float(np.ptp(np.array(others), axis=0).max()) if len(others) > 1 else None
    pts.append(e)
json.dump(dict(note="S in units of W+1 from the left / top wall; err = max |S(7200) - S(4800)| (finite-size + lattice quantisation); "
               "spread = max-min over W in {2400,2880,4800,7200} where found. w = linear part of q_c (= -J int S), rho = constant of q_c (= int S_xi S_eta).",
               points=pts), open("seam_points.json", "w"), indent=1)
print(f"seam_points.json: {len(pts)} points at 7200, {sum('S4800' in p for p in pts)} also at 4800; median err {np.median([p['err'] for p in pts if 'err' in p]):.1e}, max {max(p['err'] for p in pts if 'err' in p):.1e}")
print("err by q:", {q: f"{np.median([p['err'] for p in pts if p['q']==q and 'err' in p]):.1e}" for q in range(1, 13)})
# Farey law: k_b^2 (m - S_a)^2 - k_a^2 (m - S_b)^2 = 2 k_a k_b Cov per coordinate; report (LHS - RHS)/(k_a k_b) in units of 1e-6
print("\nFarey law residual (LHS-RHS)/(ka kb) [1e-6], xi / eta, at W = 2400 2880 4800 7200; scale = |dS|^2")
for a, b in sorted(neighbours(sorted(D[7200])), key=lambda t: (t[0].denominator*t[1].denominator, t[0])):
    if a.denominator*b.denominator > 6: continue
    ka, kb = a.denominator, b.denominator; line = []
    for W in Ws:
        d = D[W]
        if a not in d or b not in d: line.append("   -   "); continue
        m, C = interval(d, a, b); Sa, Sb = d[a]["S"], d[b]["S"]
        r = [(kb**2*(m[j]-Sa[j])**2 - ka**2*(m[j]-Sb[j])**2 - 2*ka*kb*C)/(ka*kb)*1e6 for j in (0, 1)]
        line.append(f"{r[0]:+7.1f}/{r[1]:+7.1f}")
    sc = float(np.sum((D[7200][b]["S"]-D[7200][a]["S"])**2))*1e6
    print(f"  [{str(a):>5},{str(b):>5}] " + "  ".join(line) + f"   scale {sc:.0f}")
print("\nWall laws at integer c (int from the corner: int S = -J w, int S_xi S_eta = rho):")
print("  c   W     rho          1/2((I_xi)^2 - S_xi^2)   1/2((I_eta)^2 - S_eta^2)   [res1, res2] (1e-6)")
for c in (0, -1, -2):
    for W in Ws:
        d = D[W][Fr(c)]; S, w, rho = d["S"], d["w"], d["rho"]; Ixi, Ieta = -w[1], -w[0]
        A1 = 0.5*(Ixi**2 - S[0]**2); A2 = 0.5*(Ieta**2 - S[1]**2)
        print(f"  {c:2d} {W}  {rho:.7f}   {A1:.7f}   {A2:.7f}   [{(rho-A1)*1e6:+.1f}, {(rho-A2)*1e6:+.1f}]")
print("\nCentre: S_xi(0) = 1/2, int S_eta = 1/2 (= -w_xi(0)), h^2 + beta^2 = 1/2 with h = int S_xi = -w_eta(0)")
for W in Ws:
    d = D[W][Fr(0)]; S, w = d["S"], d["w"]
    print(f"  W={W}: S_xi {S[0]:.6f}  int S_eta {-w[0]:.6f}  beta {S[1]:.6f}  h {-w[1]:.6f}  h^2+beta^2 {w[1]**2+S[1]**2:.6f}  ratio 2h {-2*w[1]:.6f}")
