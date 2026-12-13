"""Search for exclusion certificates for K1, K2, K4, K8 on data/c_W.tsv; writes certs/k1k2k4k8.json.
Floats/numpy are used only to FIND candidates; every entry is re-verified in exact arithmetic by check_k1k2k4k8.py.

For each class the search maximises the start W0 of the excluded range [W0, Wmax] (so the exclusion also rules
out "eventually in K from W0 on" for every W0 up to the reported value).
usage: python3 gen_k1k2k4k8.py [Mmax=60] [Pmax=1000]
"""
import sys, json, os
import numpy as np
from common import load_c, H_ENC, HERE

c = load_c()
Ws = sorted(c)
W1, Wmax = Ws[0], Ws[-1]
assert Ws == list(range(W1, Wmax + 1)), 'table must be contiguous'
C = np.zeros(Wmax + 1, dtype=np.int64)
for W in Ws: C[W] = c[W]
Mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 60
Pmax = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
h = float(H_ENC[0])
out = {'table': 'data/c_W.tsv', 'W_range': [W1, Wmax]}

# ---- K1 (m = 1) and K2 (m >= 2): balanced-word violations inside one residue class -----------------------------
# entry (m, Wa, Wb, n): Wa = Wb mod m, n = 0 mod m, |(c(Wa+n)-c(Wa)) - (c(Wb+n)-c(Wb))| >= 2, W0 = min(Wa, Wb).
def best_balanced(m, nmax):
    best = None
    for n in range(m, min(nmax, Wmax - W1) + 1, m):
        Wlo, Whi = W1, Wmax - n
        D = C[Wlo + n:Whi + n + 1] - C[Wlo:Whi + 1]          # D[i] = c(W+n)-c(W), W = Wlo + i
        for r in range(m):
            # indices with W = r mod m
            i0 = (r - Wlo) % m
            d = D[i0::m]
            if len(d) < 2: continue
            # scan from the top: running max/min of suffix; largest index j with max(d[j:]) - min(d[j:]) >= 2
            sufmax = np.maximum.accumulate(d[::-1])[::-1]
            sufmin = np.minimum.accumulate(d[::-1])[::-1]
            ok = np.nonzero(sufmax - sufmin >= 2)[0]
            if len(ok) == 0: continue
            j = ok[-1]
            Wa = Wlo + i0 + j * m
            # partner: an index k > j with |d[k] - d[j]| >= 2 (exists since d[j] is the new extreme)
            ks = np.nonzero(np.abs(d[j + 1:] - d[j]) >= 2)[0]
            Wb = Wa + (ks[0] + 1) * m
            if best is None or Wa > best[1]:
                best = (m, int(Wa), int(Wb), int(n))
    return best

out['K12'] = []
for m in range(1, Mmax + 1):
    b = best_balanced(m, nmax=max(40 * m, 400))
    out['K12'].append(b)
    print('K1/K2 m=%d:' % m, b if b else 'NO VIOLATION FOUND', flush=True)

# ---- K4: c(W) - floor(hW + b) periodic with period P on [W0, Wmax] ---------------------------------------------
# entry (P, Wa, Wb): Wa = Wb mod P, |(c(Wa) - c(Wb)) - h (Wa - Wb)| > 1, W0 = min(Wa, Wb).
dl = C.astype(float) - h * np.arange(Wmax + 1)
out['K4'] = []
for P in range(1, Pmax + 1):
    best = None
    for r in range(P):
        i0 = W1 + (r - W1) % P
        d = dl[i0::P]
        if len(d) < 2: continue
        sufmax = np.maximum.accumulate(d[::-1])[::-1]
        sufmin = np.minimum.accumulate(d[::-1])[::-1]
        ok = np.nonzero(sufmax - sufmin > 1 + 1e-9)[0]
        if len(ok) == 0: continue
        j = ok[-1]
        ks = np.nonzero(np.abs(d[j + 1:] - d[j]) > 1 + 1e-9)[0]
        Wa = i0 + j * P; Wb = Wa + (ks[0] + 1) * P
        if best is None or Wa > best[1]:
            best = (P, int(Wa), int(Wb))
    out['K4'].append(best)
print('K4: P with no violation:', [P for P, b in zip(range(1, Pmax + 1), out['K4']) if b is None][:20])
print('K4: min over P of W0 =', min((b[1] for b in out['K4'] if b), default=None))

# ---- K8 on increments: u(W) = c(W) - c(W-1) = F(u(W-r..W-1), W mod m) --------------------------------------
# entry (m, r, Wa, Wb): Wa = Wb mod m, same r previous increments, different u. Largest r per m, then largest W0.
u = {W: c[W] - c[W - 1] for W in Ws if W - 1 in c}
uW = sorted(u)
out['K8'] = []
for m in range(1, 13):
    found = []
    r = 1
    while True:
        seen = {}
        best = None
        for W in reversed(uW):
            if W - r - 1 < uW[0] - 1 or W - r not in u: continue
            key = (W % m, tuple(u[W - k] for k in range(1, r + 1)))
            if key in seen and seen[key][0] != u[W]:
                best = (m, r, W, seen[key][1])     # W is the smaller one (we scan downwards); keep latest W0 per key
                break
            if key not in seen: seen[key] = (u[W], W)
        # the downward scan with first-seen = latest W finds a collision whose smaller member is as large as possible
        if best is None: break
        found.append(best)
        r += 1
    out['K8'].append({'m': m, 'r_excluded_max': len(found), 'certs': found})
    print('K8 m=%d: every r <= %d excluded' % (m, len(found)), flush=True)

json.dump(out, open(os.path.join(HERE, 'certs', 'k1k2k4k8.json'), 'w'), indent=0)
