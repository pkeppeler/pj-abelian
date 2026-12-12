"""Task 4: ?-function structure. (a) approach to simple fractions: D_n = S(0) - S(-1/n), E_n = S(-1+1/n) - S(-1); ratios vs baseline
(1 - sigma_Y(1/n) resp. sigma_X(n)) and vs Minkowski (1/2). (b) normalised coordinates vs Minkowski ?(c+1) on [-1,0].
(c) staircase: chord statistics in F_Q."""
import json, numpy as np
from fractions import Fraction as Fr
import baseline as B
P = json.load(open("seam_points.json"))["points"]
S = {Fr(p["c"]): np.array(p["S7200"]) for p in P}; S48 = {Fr(p["c"]): np.array(p["S4800"]) for p in P if "S4800" in p}
err = {Fr(p["c"]): p.get("err", np.nan) for p in P}
X = lambda s: s[0]+s[1]; Y = lambda s: s[0]-s[1]
print("(a) approach to c = 0 from the left: D_n = S(0) - S(-1/n) (pure Y motion expected: X component ~ 0)")
print("  n   D_X        D_Y      (err)   D_Y ratio meas(7200) meas(4800)  baseline 1-sigY(1/(n-1))  Minkowski")
prev = prev48 = None
for n in range(1, 13):
    c = Fr(-1, n)
    if c not in S: print(f"  {n:2d}  missing"); prev = None; continue
    d = S[0] - S[c]; d48 = S48[0] - S48[c] if c in S48 else None
    rat = Y(d)/Y(prev) if prev is not None else np.nan; rat48 = Y(d48)/Y(prev48) if (prev48 is not None and d48 is not None) else np.nan
    mod = 1 - B.sigma(1/(n-1), -1) if n > 1 else np.nan
    print(f"  {n:2d} {X(d):+.5f} {Y(d):+.5f} ({err[c]:.0e})  {rat:.4f}  {rat48:.4f}   {mod:.4f}   0.5")
    prev, prev48 = d, d48
print("\n(a') approach to c = -1 from the right: E_n = S(-1+1/n) - S(-1) (pure X motion expected)")
print("  n   E_X        E_Y      (err)   E_X ratio meas(7200) meas(4800)  baseline sigX(n-1)")
prev = prev48 = None
for n in range(1, 13):
    c = Fr(-n+1, n)
    if c not in S: print(f"  {n:2d}  missing"); prev = None; continue
    d = S[c] - S[-1]; d48 = S48[c] - S48[-1] if c in S48 else None
    rat = X(d)/X(prev) if prev is not None else np.nan; rat48 = X(d48)/X(prev48) if (prev48 is not None and d48 is not None) else np.nan
    mod = B.sigma(n-1, 1) if n > 1 else np.nan
    print(f"  {n:2d} {X(d):+.5f} {Y(d):+.5f} ({err[c]:.0e})  {rat:.4f}  {rat48:.4f}   {mod:.4f}")
    prev, prev48 = d, d48
# (b) Minkowski
def mink(x):   # ?(x) for x in [0,1] via continued fraction
    x = Fr(x); 
    if x in (0, 1): return float(x)
    a = []; y = x
    while True:
        i = y.numerator//y.denominator; a.append(i); fp = y - i
        if fp == 0: break
        y = 1/fp
    s = 0.0; sign = 1
    for k, ak in enumerate(a[1:]):
        s += sign*2.0**(1-sum(a[1:k+2])); sign = -sign
    return s
print("\n(b) normalised coordinates on [-1,0] vs Minkowski ?(c+1), and vs baseline-model splitting (sigma(r) recursion)")
XY = {Fr(-1): (0.0, 0.0), Fr(0): (1.0, 1.0)}
def fill(a, b, depth):
    if depth == 0: return
    mu = Fr(a.numerator+b.numerator, a.denominator+b.denominator); r = b.denominator/a.denominator
    (xa, ya), (xb, yb) = XY[a], XY[b]; XY[mu] = (xa + B.sigma(r, 1)*(xb-xa), ya + B.sigma(r, -1)*(yb-ya))
    fill(a, mu, depth-1); fill(mu, b, depth-1)
fill(Fr(-1), Fr(0), 12)
x0, x1, y0, y1 = X(S[-1]), X(S[0]), Y(S[-1]), Y(S[0])
rows = []
for c in sorted(S):
    if not (-1 <= c <= 0) or c.denominator > 12: continue
    xn = (X(S[c])-x0)/(x1-x0); yn = (Y(S[c])-y0)/(y1-y0); m = mink(c+1)
    bx, by = XY.get(c, (np.nan, np.nan)); rows.append((c, xn, yn, m, bx, by))
print("  c       Xhat     Yhat    ?(c+1)   base Xhat  base Yhat")
for c, xn, yn, m, bx, by in rows: print(f"  {str(c):>6} {xn:.4f}  {yn:.4f}  {m:.4f}   {bx:.4f}   {by:.4f}")
a = np.array([r[1:] for r in rows], float)
print(f"  rms(Xhat - ?) {np.sqrt(np.mean((a[:,0]-a[:,2])**2)):.4f}  rms(Yhat - ?) {np.sqrt(np.mean((a[:,1]-a[:,2])**2)):.4f}  "
      f"rms(Xhat - base) {np.sqrt(np.nanmean((a[:,0]-a[:,3])**2)):.4f}  rms(Yhat - base) {np.sqrt(np.nanmean((a[:,1]-a[:,4])**2)):.4f}")
print("\n(c) staircase: consecutive points of F_Q in [-1,0]; off-diagonal share min(|dX|,|dY|)/max; chords with min < 2 err counted as 'pure'")
for Q in range(2, 13):
    pts = [c for c in sorted(S) if -1 <= c <= 0 and c.denominator <= Q]
    full = all(Fr(p, q) in S for q in range(1, Q+1) for p in range(-q, 1))
    rr = []; pure = 0; Ls = []
    for a_, b_ in zip(pts, pts[1:]):
        d = S[b_]-S[a_]; dX, dY = X(d), Y(d); e = max(err[a_], err[b_]) if not np.isnan(max(err[a_], err[b_])) else 1e-3
        rr.append(min(abs(dX), abs(dY))/max(abs(dX), abs(dY))); Ls.append(np.hypot(*d)); pure += min(abs(dX), abs(dY)) < 2*e
    rr = np.array(rr); Ls = np.array(Ls)
    print(f"  Q={Q:2d} {len(pts):3d} pts {'(complete)' if full else '(gaps)':10s} length-weighted mean ratio {np.sum(rr*Ls)/np.sum(Ls):.3f}, median {np.median(rr):.3f}, pure-diagonal within 2 err: {pure}/{len(rr)}")
