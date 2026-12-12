import sys, json, numpy as np, time
from fractions import Fraction as Fr
sys.argv = [sys.argv[0], "7200", "1", "0"]
exec(open("ford8.py").read().split("rows = []")[0])
need = [Fr(-1, 1)]
def sb(a, b, D):
    if D == 0: return [a]
    mu = Fr(a.numerator+b.numerator, a.denominator+b.denominator)
    return sb(a, mu, D-1) + sb(mu, b, D-1)
have = {Fr(x["p"], x["q"]) for x in json.load(open("ford8_7200_q12.json"))}
targets = [t for t in sb(Fr(-1), Fr(0), 6) if t not in have]
rows = json.load(open("ford8_7200_q12.json"))
for c in targets:
    q = c.denominator; cf = float(c); got = None
    for k in (q, 2*q):
        Pq = fit(1 + 1/q**2, 1.0, cf, k, max(20, k*k)); Yq = fit(1.0, 1 + 1/q**2, cf, k, max(20, k*k))
        if Pq and Yq: got = (k, Pq, Yq); break
    if not got: print(f"  c={str(c):>7}: not found", flush=True); continue
    k, Pq, Yq = got
    A = Pq["A"] - Yq["A"]; g = Pq["g"] - Yq["g"]; S = np.linalg.solve(A, -g)
    gap = 0.5*S@A@S + g@S + Pq["r"] - Yq["r"]; v = Pq["A"]@S + Pq["g"]; u0 = 0.5*S@Pq["A"]@S + Pq["g"]@S + Pq["r"]
    rows.append(dict(c=cf, p=c.numerator, q=q, S=S.tolist(), v=v.tolist(), u=u0, gap=gap, k=k, cells=[Pq["cells"], Yq["cells"]], amp=[Pq["amp"], Yq["amp"]],
                     P=dict(g=Pq["g"].tolist(), r=Pq["r"]), Y=dict(g=Yq["g"].tolist(), r=Yq["r"])))
    print(f"  c={str(c):>7} k={k:2d}: S ({S[0]:.5f}, {S[1]:.5f}) gap {gap:+.1e} cells {Pq['cells']}/{Yq['cells']} amp {Pq['amp']:.1f}/{Yq['amp']:.1f}", flush=True)
json.dump(rows, open("ford_all_7200.json", "w"))
