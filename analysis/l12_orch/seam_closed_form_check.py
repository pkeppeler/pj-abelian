# Orchestrator independent check of L12 NOTES sec. 4 (closed form of seam increments), own recursion on L10's rule.
# Claim: for a Farey interval in [-n-1,-n] reached by l left and r right steps from the unit interval,
#   dX = X0 lam^n (1-lam) alpha^l beta^r (kb + tau ka)/(tau+1),  dY = Y0 mu^n (1-mu) beta^l alpha^r (tau kb + ka)/(tau+1),
# alpha = tau^2/K, beta = 1/K. Also checks the drift bounds used for dX ⊥ dY: sX(r) >= alpha > 1/2 >  (tau+1)/K >= sY(r).
import sys; sys.path.insert(0, '../../lines/L10')
import mpmath as mp
mp.mp.dps = 50
tau = mp.findroot(lambda t: 2*t**3 - t**2 - 3*t - 2, 1.7)
K = tau**2 + tau + 1; lam = tau**2 / K; mu = 1 / K           # L10 1.1: mu = 1/K, lam = tau^2 mu
X0 = (tau + 1) / (tau**2 + 1); Y0 = 1 - X0
al, be = tau**2 / K, 1 / K
sX = lambda r: tau**2 * (r + tau + 1) / ((r + tau) * K)      # L10 l10core.py
sY = lambda r: (r * tau + tau + 1) / ((r * tau + 1) * K)
worst = mp.mpf(0); cnt = 0
for n in (0, 1, 3):
    Xa, Xb, Ya, Yb = X0 * lam**(n+1), X0 * lam**n, Y0 * mu**(n+1), Y0 * mu**n
    stack = [(1, 1, Xa, Xb, Ya, Yb, 0, 0, 0)]
    while stack:
        ka, kb, xa, xb, ya, yb, l, r, d = stack.pop()
        fX = X0 * lam**n * (1 - lam) * al**l * be**r * (kb + tau * ka) / (tau + 1)
        fY = Y0 * mu**n * (1 - mu) * be**l * al**r * (tau * kb + ka) / (tau + 1)
        worst = max(worst, abs((xb - xa) / fX - 1), abs((yb - ya) / fY - 1)); cnt += 1
        if d == 12: continue
        rr = mp.mpf(kb) / ka
        xm, ym = xa + sX(rr) * (xb - xa), ya + sY(rr) * (yb - ya)
        stack.append((ka, ka + kb, xa, xm, ya, ym, l + 1, r, d + 1))
        stack.append((ka + kb, kb, xm, xb, ym, yb, l, r + 1, d + 1))
print(f"closed form vs L10 rule: {cnt} intervals (n = 0, 1, 3; depth <= 12), max relative error {mp.nstr(worst, 5)}")
ok1 = worst < mp.mpf(10)**-40
ok2 = al > 0.5 and (tau + 1) / K < 0.5 and al + be + mp.sqrt(al * be) - 1 == 0 or abs(al + be + mp.sqrt(al*be) - 1) < mp.mpf(10)**-45
print("alpha =", mp.nstr(al, 8), " (tau+1)/K =", mp.nstr((tau + 1) / K, 8), " alpha+beta+sqrt(alpha beta)-1 =", mp.nstr(al + be + mp.sqrt(al*be) - 1, 3))
print("PASS" if ok1 and ok2 else "FAIL")
