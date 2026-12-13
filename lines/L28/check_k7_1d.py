"""K7 with a ONE-dimensional internal space: exact exclusion (recomputed, integers + Fractions only).

Class K7_1(t, m, q): c(W) = floor(hW + b) + chi_{Omega_r}({tW + s}) for all W in [W0, Wmax], r = W mod m, with b, s real
and each Omega_r a union of at most q arcs of the circle R/Z.  t ranges over t = a h + b' beta, |a| + |b'| <= 3
(the module where the spectrum of delta sits, see PREREG_K7.md; h, beta in Q(tau) by check_beta_field.py).
Lemma [proved]: fix b. e(W) = c(W) - floor(hW + b) must be 0/1-valued, and on each residue class the cyclic sequence of
e listed in increasing order of {tW} (distinct: t irrational) must have at most q maximal runs of 1s (each arc of
Omega_r, shifted by s, contains a contiguous cyclic block of the sorted points). b matters only through which W have
{hW} >= 1 - {b}: all N+1 classes are enumerated. So q < min over b of max over r of runs(b, r) is excluded.
usage: python3 check_k7_1d.py [W0=200]
"""
import sys
from common import load_c, H_ENC, lin_enclosure, frac_order

c = load_c(); Wmax = max(c)
W0 = int(sys.argv[1]) if len(sys.argv) > 1 else 200
Ws = list(range(W0, Wmax + 1)); N = len(Ws)
horder, hfl = frac_order(Ws, H_ENC)                  # descending {hW} = order of bumps as b increases
bump_seq = horder[::-1]
base = {W: c[W] - hfl[W] for W in Ws}
print('W in [%d, %d], N = %d; base e = c - floor(hW) takes values %s' % (W0, Wmax, N, sorted(set(base.values()))))
ts = []
for a in range(-3, 4):
    for b in range(-3, 4):
        if (a, b) != (0, 0) and abs(a) + abs(b) <= 3 and (a > 0 or (a == 0 and b > 0)):
            ts.append((a, b))
results = []
for (a, b) in ts:
    order, _ = frac_order(Ws, lin_enclosure(a, b))
    for m in (1, 2):
        # cyclic neighbours within each residue class
        prv = {}
        for r in range(m):
            cl = [W for W in order if W % m == r]
            for i, W in enumerate(cl): prv[W] = cl[i - 1]
        e = dict(base)
        bad = sum(1 for W in Ws if e[W] not in (0, 1))
        starts = [0] * m      # runs of 1s per residue class = #W with e=1 and e(prev) != 1
        for W in Ws:
            if e[W] == 1 and e[prv[W]] != 1: starts[W % m] += 1
        nxt = {v: k for k, v in prv.items()}
        best = None
        for j in range(N + 1):
            if bad == 0:
                val = max(starts)
                if best is None or val < best[0]: best = (val, j)
            if j == N: break
            W = bump_seq[j]          # this W's floor(hW + b) increases by 1: e(W) -= 1
            p, n = prv[W], nxt[W]
            def contrib(X):
                return 1 if (e[X] == 1 and e[prv[X]] != 1) else 0
            aff = {W, n}
            before = sum(contrib(X) for X in aff)
            bad -= e[W] not in (0, 1)
            e[W] -= 1
            bad += e[W] not in (0, 1)
            after = sum(contrib(X) for X in aff)
            starts[W % m] += after - before
        results.append(((a, b), m, best))
        print('  t = %2d h %+d beta, m = %d: %s' % (a, b, m, 'every b gives e outside {0,1}: class empty' if best is None
              else 'min over b of max_r #runs = %d  => no window of <= %d arcs per class' % (best[0], best[0] - 1)))
q = min(r[2][0] for r in results if r[2] is not None)
print('RESULT: for every t = a h + b beta with |a|+|b| <= 3, m in {1,2}, every b, s: K7_1 needs >= %d arcs per class on [%d, %d]' % (q, W0, Wmax))
