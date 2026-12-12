import json, numpy as np
from fractions import Fraction as Fr
R = json.load(open("ford8_7200.json"))
def H(t): return np.array([[1, t], [t, 1.]])
d = {}
for x in R:
    t = Fr(x["p"], x["q"]); S = np.array(x["S"]); v = np.array(x["v"]); u = x["u"]; c = float(t)
    w = v - H(c)@S; rho = u - v@S + 0.5*S@H(c)@S
    small = min(x["cells"]) < 300
    d[t] = dict(S=S, w=w, rho=rho, small=small, Pg=np.array(x["P"]["g"]), Yg=np.array(x["Y"]["g"]), Pr=x["P"]["r"], Yr=x["Y"]["r"])
ts = sorted(d)
# explicit piece formula check: P.g = w - (S_xi/q^2, 0), P.r = rho + S_xi^2/(2q^2)
e1 = []
for t in ts:
    q = t.denominator; D = d[t]
    gp = D["w"] - np.array([D["S"][0]/q**2, 0]); gy = D["w"] - np.array([0, D["S"][1]/q**2])
    e1.append(max(np.abs(gp - D["Pg"]).max(), np.abs(gy - D["Yg"]).max()))
print(f"explicit piece formula: max |g_fit - g_formula| over {len(ts)} fractions = {max(e1):.1e}  (trivially consistent by construction of S,v from the two fits)")
print("\n(a) Farey contact law on all Farey-neighbour pairs available, both coordinates")
rows = []
for a in ts:
    for b in ts:
        if not (a < b and b.numerator*a.denominator - a.numerator*b.denominator == 1): continue
        A, B = d[a], d[b]; D = float(b - a); ka, kb = a.denominator, b.denominator
        I = np.array([-(B["w"]-A["w"])[1], -(B["w"]-A["w"])[0]]); m = I/D
        C = (B["rho"]-A["rho"])/D - m[0]*m[1]
        res = []
        for j in (0, 1):
            lhs = kb**2*(m[j]-A["S"][j])**2 - ka**2*(m[j]-B["S"][j])**2; rhs = 2*ka*kb*C
            sc = kb**2*(m[j]-A["S"][j])**2 + ka**2*(m[j]-B["S"][j])**2 + abs(rhs)
            res.append((lhs - rhs)/sc)
        # also direct gap between fitted P pieces and Y pieces (scaled by Delta*|dS|^2)
        rows.append((a, b, ka, kb, res[0], res[1], A["small"] or B["small"]))
res = np.array([[r[4], r[5]] for r in rows]); flag = np.array([r[6] for r in rows])
print(f"  edges: {len(rows)}; relative residual |LHS-RHS|/scale: median {np.median(np.abs(res)):.1e}, 90th pct {np.percentile(np.abs(res),90):.1e}, max {np.abs(res).max():.1e}")
print(f"  excluding edges touching tiny patches: max {np.abs(res[~flag]).max():.1e}")
worst = sorted(rows, key=lambda r: -max(abs(r[4]), abs(r[5])))[:6]
for r in worst: print(f"   worst: [{r[0]},{r[1]}] k={r[2]},{r[3]} rel res xi {r[4]:+.1e} eta {r[5]:+.1e} {'(tiny patch)' if r[6] else ''}")
print("\n(b) Minkowski-like approach to simple fractions")
S0, Sm1 = d[Fr(0)]["S"], d[Fr(-1)]["S"]
print("  n   S(0)-S(-1/n) [xi, eta]      ratio_xi    | S(-1+1/n)-S(-1) [xi, eta]   ratio_xi")
prev1 = prev2 = None
for n in range(1, 13):
    l1 = (S0 - d[Fr(-1, n)]["S"]) if Fr(-1, n) in d else None
    l2 = (d[Fr(-n+1, n)]["S"] - Sm1) if (n > 1 and Fr(-n+1, n) in d) else None
    s1 = f"{l1[0]:+.5f} {l1[1]:+.5f}  {l1[0]/prev1[0]:.3f}" if (l1 is not None and prev1 is not None) else (f"{l1[0]:+.5f} {l1[1]:+.5f}" if l1 is not None else "   -")
    s2 = f"{l2[0]:+.5f} {l2[1]:+.5f}  {l2[0]/prev2[0]:.3f}" if (l2 is not None and prev2 is not None) else (f"{l2[0]:+.5f} {l2[1]:+.5f}" if l2 is not None else "   -")
    print(f"  {n:2d}  {s1:34s} | {s2}")
    if l1 is not None: prev1 = l1
    if l2 is not None: prev2 = l2
print("\n(c) X = xi+eta, Y = xi-eta at all available fractions (c in [-1,0])")
for t in ts:
    if t >= -1:
        S = d[t]["S"]; print(f"  {str(t):>6}  S ({S[0]:.5f}, {S[1]:.5f})   X {S[0]+S[1]:.5f}  Y {S[0]-S[1]:.5f}{'  (tiny patch)' if d[t]['small'] else ''}")
print("\n(d) staircase test: for consecutive points of F_Q in [-1,0], share of motion off the dominant diagonal, min(|dX|,|dY|)/max(|dX|,|dY|)")
for Q in (2, 3, 4, 5, 6, 7, 8):
    pts = [t for t in ts if t >= -1 and t.denominator <= Q]
    if any(Fr(p, q) not in d for q in range(1, Q+1) for p in range(-q, 1) if Fr(p, q).denominator == q): pass
    r = []; Ls = []
    for a, b in zip(pts, pts[1:]):
        dS = d[b]["S"] - d[a]["S"]; dX, dY = dS[0]+dS[1], dS[0]-dS[1]
        r.append(min(abs(dX), abs(dY))/max(abs(dX), abs(dY))); Ls.append(np.hypot(*dS))
    r = np.array(r); Ls = np.array(Ls)
    print(f"  Q={Q}: {len(pts)} pts, length-weighted mean ratio {np.sum(r*Ls)/np.sum(Ls):.3f}, median {np.median(r):.3f}, share of chords with ratio<0.1: {np.mean(r<0.1):.2f}, with dX<0 or dY<0: {np.mean([(d[b]['S']-d[a]['S'])[0]+(d[b]['S']-d[a]['S'])[1] < 0 or (d[b]['S']-d[a]['S'])[0]-(d[b]['S']-d[a]['S'])[1] < 0 for a,b in zip(pts,pts[1:])]):.2f}")
