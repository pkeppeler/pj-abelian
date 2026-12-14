"""Part E (post hoc calibration of the proposed pre-registrations, W <= 3800 only). Output: E_out.txt
Each statistic is computed exactly as it would be on an unseen 500-wide block [A, A+499] using only widths <= A - 501 for anything fitted
(the real test has block 4301..4800 and training data <= 3800: gap 500)."""
from lib import *
from sumrule import c_from_sigma
import collections
out = open('E_out.txt', 'w')
def P(*a):
    print(*a); print(*a, file=out)
cw = load_cw()
Wall = np.arange(200, 3801); L = Wall + 1; par = Wall % 2
c = np.array([cw[W]['c'] for W in Wall]); MY = np.array([cw[W]['MY'] for W in Wall]); R = np.array([cw[W]['R'] for W in Wall]); yd = np.array([cw[W]['ydef'] for W in Wall])
bt = np.sqrt(2 * MY + 0.25) - 0.5
Sig = bt + c + 0.5 - (h + beta) * L
phi = (h * L) % 1; psi = (beta * L) % 1
p1 = np.floor(h * L - np.where(par == 0, 0.20, 0.01)).astype(int)
b = np.array([(math.isqrt(8 * (m + y) + 1) - 1) // 2 for m, y in zip(MY, yd)])
tor = lambda a: np.abs((a + 0.5) % 1 - 0.5)
XI = 0.291102
def block_stats(A, train_max):
    blk = (Wall >= A) & (Wall < A + 500); tr = Wall <= train_max
    o = {}
    # H1 sum rule
    for p in (0, 1):
        v = Sig[blk & (par == p)]
        o[f'mean{p}'] = v.mean(); o[f'sd{p}'] = v.std()
    cen = Sig + 0.5 * par + 1.52          # centred with FIXED constants (-1.52 even, -2.02 odd)
    o['out045'] = int((np.abs(cen[blk]) > 0.45).sum()); o['out06'] = int((np.abs(cen[blk]) > 0.60).sum())
    o['sd_fixed'] = math.sqrt((cen[blk] ** 2).mean())
    # H2 torus-Sigma predictor vs P1 (causal 4-NN from training widths, same parity)
    wrongT = 0; wrongP = int((p1[blk] != c[blk]).sum()); eps = np.zeros(blk.sum()); Sh_all = []
    for n_, i in enumerate(np.where(blk)[0]):
        cand = np.where(tr & (par == par[i]))[0]
        dd = np.hypot(tor(phi[cand] - phi[i]), tor(psi[cand] - psi[i]))
        o4 = cand[np.argsort(dd)[:4]]; o12 = cand[np.argsort(dd)[:12]]
        Sh = Sig[o4].mean(); eps[n_] = Sig[i] - Sig[o12].mean()
        wrongT += c_from_sigma(int(Wall[i]), float(Sh), int(p1[i]))[0] != c[i]
    o['wrongP1'] = wrongP; o['wrongT'] = int(wrongT)
    # H3 spectral line at XI in the torus residual eps (12-NN), normalised power; null = same statistic at 200 random frequencies
    Wb = Wall[blk]; v = eps - eps.mean()
    pw = lambda f: abs(np.sum(v * np.exp(-2j * np.pi * f * Wb))) ** 2 / len(v) / v.var()
    o['P_xi'] = pw(XI); rng = np.random.default_rng(A); nl = np.array([pw(f) for f in rng.random(300)])
    o['null95'] = np.quantile(nl, .95); o['null99'] = np.quantile(nl, .99); o['nullmax'] = nl.max()
    eta_b = Sig[blk] - np.where(par[blk] == 0, o['mean0'], o['mean1']); v2 = eta_b - eta_b.mean()
    o['P_xi_eta'] = abs(np.sum(v2 * np.exp(-2j * np.pi * XI * Wb))) ** 2 / len(v2) / v2.var()
    o['P_p1a'] = pw(0.497686)
    # step alphabet
    i = np.where(blk)[0]; db = b[i] - b[i - 1]; u = c[i] - c[i - 1]
    o['db_out'] = int(((par[i] == 0) & ~np.isin(db, (0, 1, 2))).sum() + ((par[i] == 1) & ~np.isin(db, (-1, 0, 1))).sum())
    o['u2'] = int((u == 2).sum()); o['u2_iff'] = bool(np.all((u == 2) == (db == -2)))
    return o
P('calibration blocks [A, A+499], training <= A-501:')
keys = ['mean0', 'sd0', 'mean1', 'sd1', 'sd_fixed', 'out045', 'out06', 'wrongP1', 'wrongT', 'P_xi', 'P_xi_eta', 'P_p1a', 'null95', 'null99', 'nullmax', 'db_out', 'u2']
P('A      ' + ' '.join(f'{k:>8s}' for k in keys))
res = []
for A in range(1301, 3302, 250):
    o = block_stats(A, A - 501); res.append(o)
    P(f'{A:5d}  ' + ' '.join(f'{o[k]:8.3f}' if isinstance(o[k], float) else f'{o[k]:8d}' for k in keys))
P('summary over %d (overlapping) blocks:' % len(res))
for k in keys:
    v = np.array([o[k] for o in res], float); P(f'   {k}: min {v.min():.3f} median {np.median(v):.3f} max {v.max():.3f}')
P('   wrongP1 - wrongT: ' + ' '.join(str(o['wrongP1'] - o['wrongT']) for o in res))
# nulls for H1
rng = np.random.default_rng(3)
t = bt + 0.5 - beta * L; delta = c - h * L
sds = []
for _ in range(200):
    v = []
    for p in (0, 1):
        m = np.where(par == p)[0]; v.append((t[rng.permutation(m)] + delta[m]).std())
    sds.append(np.mean(v))
P('\nH1 null (b~ and c drawn independently from their own same-parity marginals, i.e. no sum rule): sd of Sigma = %.3f (range over 200 shuffles %.3f..%.3f); observed 0.165' % (np.mean(sds), min(sds), max(sds)))
# null where c = P1 exactly and MY kept: (what Sigma would look like if c ignored MY)
SigP = bt + p1 + 0.5 - (h + beta) * L
P('   Sigma with c replaced by P1 (same MY): sd even %.3f odd %.3f; |centred| > 0.45: %d of 3601 (true: %d)' % (SigP[par == 0].std(), SigP[par == 1].std(), (np.abs(SigP + 0.5 * par + 1.52) > 0.45).sum(), (np.abs(Sig + 0.5 * par + 1.52) > 0.45).sum()))
m = Wall >= 1300
P('   on W >= 1300: centred Sigma (Sigma + [W odd]/2 + 1.52): mean %.4f sd %.4f; |.| > 0.45: %d (%.4f); > 0.60: %d; extremes %.3f, %.3f at W = %d, %d' % (
    (Sig + 0.5 * par + 1.52)[m].mean(), (Sig + 0.5 * par + 1.52)[m].std(), (np.abs(Sig + 0.5 * par + 1.52)[m] > 0.45).sum(), (np.abs(Sig + 0.5 * par + 1.52)[m] > 0.45).mean(), (np.abs(Sig + 0.5 * par + 1.52)[m] > 0.6).sum(),
    (Sig + 0.5 * par + 1.52)[m].min(), (Sig + 0.5 * par + 1.52)[m].max(), Wall[m][np.argmin((Sig + 0.5 * par + 1.52)[m])], Wall[m][np.argmax((Sig + 0.5 * par + 1.52)[m])]))
P('   by parity on W >= 1300: even mean %.4f, odd mean %.4f' % (Sig[m & (par == 0)].mean(), Sig[m & (par == 1)].mean()))
out.close()
