"""Task 3 report: baseline interval-shape assumptions vs data at several W.
For each Farey interval [a,b] (both endpoints measured at all W): thX, thY, tauX, tauY, Cov, sigma; error = |W7200 - W4800|
and a 1/L extrapolation from (4800, 7200). Also hierarchical (law-of-total-variance) Var X, Var Y where the mediant
subtree is measured, with leaf variances bracketed [0, theta(1-theta) D^2] and the baseline value."""
import sys, json, numpy as np
from fractions import Fraction as Fr
import baseline as B
from test3 import load, interval, X, Y, neighbours
Ws = [int(w) for w in sys.argv[1].split(",")]
D = {W: load(f"data/seam_W{W}.json") for W in Ws}
common = sorted(set.intersection(*[set(d) for d in D.values()]))
def qty(d, a, b):
    ka, kb = a.denominator, b.denominator; r = kb/ka
    m, C = interval(d, a, b); Sa, Sb = d[a]["S"], d[b]["S"]; dS = Sb - Sa; dX, dY = X(dS), Y(dS)
    out = dict(dX=dX, dY=dY, mX=X(m)-X(Sa), mY=Y(m)-Y(Sa), C=C)
    out["thX"] = out["mX"]/dX; out["thY"] = out["mY"]/dY
    out["tX"] = B.t_from_theta(r, out["thX"], 1); out["tY"] = B.t_from_theta(r, out["thY"], -1)
    mu = Fr(a.numerator+b.numerator, ka+kb)
    if mu in d:
        Sm = d[mu]["S"]; out["sX"] = (X(Sm)-X(Sa))/dX; out["sY"] = (Y(Sm)-Y(Sa))/dY
        out["dXmu"] = X(Sm)-X(Sa); out["dYmu"] = Y(Sm)-Y(Sa)
    # exact Farey law residuals (absolute, in units of dS^2 scale)
    res = []
    for j in (0, 1):
        lhs = kb**2*(m[j]-Sa[j])**2 - ka**2*(m[j]-Sb[j])**2; rhs = 2*ka*kb*C
        res.append((lhs-rhs)/(ka*kb))
    out["law"] = res
    return out
W1, W2 = Ws[-1], Ws[-2]; L1, L2 = W1+1, W2+1
rows = []
for a, b in neighbours(common):
    ka, kb = a.denominator, b.denominator; r = kb/ka
    Q = {W: qty(D[W], a, b) for W in Ws}
    row = dict(a=str(a), b=str(b), ka=ka, kb=kb, r=r)
    for k in Q[W1]:
        if k == "law": continue
        v1, v2 = Q[W1][k], Q[W2].get(k)
        if v2 is None: continue
        row[k] = v1; row[k+"_err"] = abs(v1 - v2)
        row[k+"_ext"] = (L1*v1 - L2*v2)/(L1 - L2)       # assumes error ~ 1/L
        row[k+"_all"] = [Q[W].get(k) for W in Ws]
    row["law_xi"], row["law_eta"] = Q[W1]["law"]
    row["thX_mod"], row["thY_mod"] = B.theta(r, 1), B.theta(r, -1)
    row["sX_mod"], row["sY_mod"] = B.sigma(r, 1), B.sigma(r, -1)
    row["C_mod"] = (B.var(r, 1)*row["dX"]**2 - B.var(r, -1)*row["dY"]**2)/4
    rows.append(row)
json.dump(rows, open("data/task3_intervals.json", "w"), indent=0)
print(f"Ws {Ws}; {len(common)} common seam points; {len(rows)} Farey intervals; baseline tau {B.TAU:.6f}")
print("Columns: value at W=%d (+- |W%d - W%d|) ; model" % (W1, W1, W2))
def f(row, k, nd=4):
    return f"{row[k]:+.{nd}f}({row[k+'_err']:.{nd}f})" if k in row else "-"
print(" interval       ka kb    dX(err)          dY(err)         thX(err)  mod     thY(err)  mod      tauX    tauY    sX(err) mod     sY(err) mod")
for x in sorted(rows, key=lambda x: (x["ka"]*x["kb"], x["a"])):
    sx = f"{f(x,'sX')} {x['sX_mod']:.4f}  {f(x,'sY')} {x['sY_mod']:.4f}" if "sX" in x else ""
    print(f" [{x['a']:>5},{x['b']:>5}] {x['ka']:2d} {x['kb']:2d}  {f(x,'dX')} {f(x,'dY')}  {f(x,'thX')} {x['thX_mod']:.4f}  {f(x,'thY')} {x['thY_mod']:.4f}  {x['tX']:7.3f} {x['tY']:7.3f}  {sx}")
