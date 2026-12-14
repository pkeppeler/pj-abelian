"""Part C (post hoc): near-return disagreements. Output: C_out.txt"""
from lib import *
import collections, json
out = open('C_out.txt', 'w')
def P(*a):
    print(*a); print(*a, file=out)
d = np.load('base.npz'); Ws, s, t, phi, psi, err, yd, pd, c, b, R, MY, delta, pred = [d[k] for k in 'Ws s t phi psi err yd pd c b R MY delta pred'.split()]
Sig = np.load('base2.npz')['Sig']; k = np.load('base2.npz')['k']; par = Ws % 2; L = Ws + 1; x = np.load('x.npy'); eps = np.load('eps.npy')
mu = np.where(par == 0, Sig[par == 0].mean(), Sig[par == 1].mean()); eta = Sig - mu
tor = lambda a: abs((a + 0.5) % 1 - 0.5)
N = len(Ws)
P('All pairs (W, W+s) of one shift s have the same torus offset (single rotation orbit). Equal parity needs s even.')
fam = sorted((math.hypot(tor(sft * h), tor(sft * beta)), sft) for sft in range(2, 3400, 2))
P('even shifts with Euclidean torus offset < 0.01 and W, W+s in 200..3800: ', [(sft, round(dd, 4)) for dd, sft in fam if dd < 0.01], ' -> none; the closest is s = 2784 (0.0116; sup-norm 0.0094).')
G = {'xiY1 0.291102': 0.291102, 'P1_a 0.497686': 0.497686, 'P1_b 0.323244': 0.323244, 'Y1_b 0.474734': 0.474734, 'h/2': h / 2, 'beta/2': beta / 2, '1/4': .25}
P('\nfamilies with offset < 0.05 (>= 500 pairs):  s, offset, pairs, k-disagree rate, rms dSigma, share |dSigma|<0.02, band-pairs, disagree|band, then ||s*gamma|| for ' + ', '.join(G))
rows = []
l31 = load_l31()
for dd, sft in fam:
    if dd >= 0.05 or N - sft < 500: continue
    I = np.arange(0, N - sft); J = I + sft
    dk = k[I] != k[J]; dS = Sig[J] - Sig[I]
    bandp = (np.abs(x[I]) < 0.15) | (np.abs(x[J]) < 0.15)
    row = (sft, dd, len(I), dk.mean(), math.sqrt((dS ** 2).mean()), (np.abs(dS) < 0.02).mean(), bandp.sum(), dk[bandp].mean(), [tor(sft * g) for g in G.values()])
    rows.append(row)
    P(f'   {sft:5d} {dd:.4f} {len(I):5d} {dk.mean():.4f} {row[4]:.4f} {row[5]:.3f} {bandp.sum():4d} {dk[bandp].mean():.3f}  ' + ' '.join(f'{v:.3f}' for v in row[8]))
rr = np.array([[r[1], r[3], r[4]] + r[8] for r in rows])
P('   across these %d families: corr(disagree rate, offset) = %.2f; corr(rms dSigma, offset) = %.2f' % (len(rows), np.corrcoef(rr[:, 0], rr[:, 1])[0, 1], np.corrcoef(rr[:, 0], rr[:, 2])[0, 1]))
for j, name in enumerate(G):
    A = np.vstack([rr[:, 0], np.ones(len(rr))]).T
    res1 = rr[:, 1] - A @ np.linalg.lstsq(A, rr[:, 1], rcond=None)[0]; res2 = rr[:, 2] - A @ np.linalg.lstsq(A, rr[:, 2], rcond=None)[0]
    P(f'      partial corr with ||s*gamma||, gamma = {name}: disagree rate {np.corrcoef(res1, rr[:, 3 + j])[0, 1]:+.2f}; rms dSigma {np.corrcoef(res2, rr[:, 3 + j])[0, 1]:+.2f}')
# what differs inside pairs: pooled families with offset < 0.03
P('\npooled pairs, offset < 0.03 (shifts %s):' % [sft for dd, sft in fam if dd < 0.03 and N - sft >= 500])
I = np.concatenate([np.arange(0, N - sft) for dd, sft in fam if dd < 0.03 and N - sft >= 500]); J = np.concatenate([np.arange(0, N - sft) + sft for dd, sft in fam if dd < 0.03 and N - sft >= 500])
dk = k[I] != k[J]; dS = Sig[J] - Sig[I]
P(f'   pairs {len(I)}, k differs in {dk.sum()} ({dk.mean():.4f})')
fl = 1 - pd / (c + 1)
nearthr = np.minimum(np.abs(x[I]), np.abs(x[J]))
P('   disagreeing pairs: max over pairs of min(|x_W|, |x_W\'|) = %.3f (all straddle a P1 threshold zone); share with one member in E: %.3f, both in E: %.3f, neither: %.3f' % (
    nearthr[dk].max(), ((err[I][dk] != 0) ^ (err[J][dk] != 0)).mean(), ((err[I][dk] != 0) & (err[J][dk] != 0)).mean(), ((err[I][dk] == 0) & (err[J][dk] == 0)).mean()))
ctrl = ~dk & (np.abs(x[I]) < 0.1) & (np.abs(x[J]) < 0.1)
for name, m in (('k differs', dk), ('k equal, both |x|<0.1 (control)', ctrl), ('k equal, all', ~dk)):
    a = np.abs(dS[m]); cl = (yd[I][m] > 0) != (yd[J][m] > 0)
    P(f'   {name}: n {m.sum()}; |dSigma| median {np.median(a):.3f}, mean {a.mean():.3f}, share < 0.05: {(a < 0.05).mean():.3f}, share > 0.2: {(a > 0.2).mean():.3f}; ydef>0 class differs {cl.mean():.3f}; both ydef = 0: {((yd[I][m] == 0) & (yd[J][m] == 0)).mean():.3f}; |d(ydef/b)| median {np.median(np.abs(yd[I][m] / b[I][m] - yd[J][m] / b[J][m])):.3f}; |d fl| median {np.median(np.abs(fl[I][m] - fl[J][m])):.3f}')
P('   signed dSigma for disagreeing pairs, oriented (member with larger k) - (smaller k): mean %.3f, sd %.3f, share > 0: %.3f' % ((np.sign(k[J][dk] - k[I][dk]) * dS[dk]).mean(), (np.sign(k[J][dk] - k[I][dk]) * dS[dk]).std(), ((np.sign(k[J][dk] - k[I][dk]) * dS[dk]) > 0).mean()))
# predicted disagreement from Sigma alone: use sum-rule inversion with the partner's Sigma
from sumrule import c_from_sigma
sw = np.array([c_from_sigma(int(Ws[i]), float(Sig[j] + mu[i] - mu[j]), int(pred[i]))[0] != c[i] for i, j in zip(I[dk], J[dk])])
sw2 = np.array([c_from_sigma(int(Ws[i]), float(Sig[j]), int(pred[i]))[0] != c[i] for i, j in zip(I[ctrl], J[ctrl])])
P(f'   giving W the partner\'s Sigma and inverting the sum rule changes c(W) in {sw.sum()} of {dk.sum()} disagreeing pairs and in {sw2.sum()} of {ctrl.sum()} control pairs')
# ladder integers (pairs with both members <= 2964)
mm = (Ws[J] <= 2964)
P(f'   ladder residuals (pairs with both W <= 2964: {mm.sum()}, of which k differs {(dk & mm).sum()}):')
for key in ('P1_a', 'P1_b', 'Y1_a', 'Y1_b', 'P2_a', 'P2_b', 'Y2_a', 'Y2_b', 'Y0_b'):
    v = np.array([l31[int(W)][key] if (int(W) in l31 and l31[int(W)][key] is not None) else np.nan for W in Ws]).astype(float)
    ok = ~np.isnan(v); A = np.vstack([L[ok], np.ones(ok.sum())]).T; co = np.linalg.lstsq(A, v[ok], rcond=None)[0]; rres = v - (co[0] * L + co[1])
    dd_ = np.abs(rres[J] - rres[I]); g1 = mm & dk & ~np.isnan(dd_); g0 = mm & ctrl & ~np.isnan(dd_)
    P(f'      {key}: |d resid| mean, k differs {dd_[g1].mean():.3f} (n {g1.sum()}) vs control {dd_[g0].mean():.3f} (n {g0.sum()}); signed (larger k - smaller k) mean {np.nanmean((np.sign(k[J] - k[I]) * (rres[J] - rres[I]))[g1]):+.3f}')
# third coordinates: variance of the torus residual eps explained by 3 harmonics of {gamma L}
def amp(v, g, nh=3):
    X = [np.ones(len(L))]
    for m in range(1, nh + 1): X += [np.cos(2 * np.pi * m * g * L), np.sin(2 * np.pi * m * g * L)]
    X = np.array(X).T; co = np.linalg.lstsq(X, v, rcond=None)[0]
    return 1 - np.var(v - X @ co) / np.var(v)
rng = np.random.default_rng(7); null = np.array([amp(eps, g) for g in rng.random(1000)])
P('\nthird coordinate {gamma L}: R^2 of eps = Sigma - (12-NN torus fit) on 3 harmonics; null (1000 random gamma): median %.4f, 99%% %.4f, max %.4f' % (np.median(null), np.quantile(null, .99), null.max()))
tau = tau_f
cands = collections.OrderedDict([('h/2', h / 2), ('beta/2', beta / 2), ('(h+beta)/2', (h + beta) / 2), ('(h-beta)/2', (h - beta) / 2), ('1/4', .25), ('h/2+1/4', h / 2 + .25), ('beta/2+1/4', beta / 2 + .25),
    ('h/3', h / 3), ('beta/3', beta / 3), ('1/3', 1 / 3), ('tau = h+3beta/2+3/4', tau), ('tau/2', tau / 2), ('tau^2', tau * tau), ('1/tau', 1 / tau), ('lambda', tau ** 2 / (tau ** 2 + tau + 1)), ('mu', 1 / (tau ** 2 + tau + 1)), ('lambda/2', tau ** 2 / (tau ** 2 + tau + 1) / 2),
    ('xi_Y1 = 0.291102 (L2/L6 continuum touch of Y_-1)', 0.291102), ('0.323177 (L2 continuum, P_-1 wall touch)', 0.323177), ('fit slope P1_a 0.497686', 0.497686), ('fit slope Y1_b 0.474734', 0.474734), ('fit slope P2_a 0.254800', 0.2548), ('fit slope Y2_a 0.156926', 0.156926), ('xi_Y2 0.15686 (L6)', 0.15686)])
for name, g in cands.items():
    P(f'   {name:52s} R2(eps) {amp(eps, g):.4f}   R2(eta) {amp(eta, g):.4f}')
# does the best third coordinate help c? torus 4-NN vs 3-torus 4-NN with xi_Y1 (LOO)
def knn_c(coords, kn=4, wts=None):
    Sh = np.zeros(N)
    for p in (0, 1):
        idx = np.where(par == p)[0]; X = np.array([cc[idx] for cc in coords]).T
        for ii, i in enumerate(idx):
            dd = np.sqrt(sum((np.abs((X[:, j] - X[ii, j] + .5) % 1 - .5) * (1 if wts is None else wts[j])) ** 2 for j in range(X.shape[1]))); dd[ii] = 9
            Sh[i] = Sig[idx[np.argsort(dd)[:kn]]].mean()
    o = np.array([c_from_sigma(int(W), float(S), int(p_))[0] for W, S, p_ in zip(Ws, Sh, pred)])
    return (o != c).sum(), np.std(Sig - Sh)
P('\nc from a leave-one-out k-NN estimate of Sigma, then the sum rule (in-sample 200..3800; P1 has %d wrong):' % (err != 0).sum())
P('   2-torus (phi,psi), 4-NN: wrong %d, resid sd %.4f' % knn_c([phi, psi]))
for name, g in (('xi_Y1 0.291102', 0.291102), ('P1_a slope 0.497686', 0.497686), ('h/2', h / 2), ('sqrt2 (null)', math.sqrt(2))):
    for w3 in (0.25, 0.5):
        P(f'   3-torus (phi, psi, {{{name} L}} weight {w3}), 4-NN: wrong %d, resid sd %.4f' % knn_c([phi, psi, (g * L) % 1], wts=[1, 1, w3]))
out.close()
