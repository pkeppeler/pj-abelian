"""Part A (post hoc): the centre-column integer R. Output: A_out.txt"""
from lib import *
import collections, sys
out = open('A_out.txt', 'w')
def P(*a):
    print(*a); print(*a, file=out)
cw = load_cw()
# --- exact relations on 1..3800 -------------------------------------------------------------------------------
viol = collections.Counter(); minpb = None
for W, r in cw.items():
    c, MY, R, yd, pd = r['c'], r['MY'], r['R'], r['ydef'], r['pdef']
    b = (math.isqrt(8 * (MY + yd) + 1) - 1) // 2; r['b'] = b
    viol['T(c) < R <= T(c+1)'] += not (T(c) < R <= T(c + 1))
    viol['R = T(c+1) - pdef'] += R != T(c + 1) - pd
    viol['MY = T(b) - ydef (b integer)'] += T(b) != MY + yd
    viol['R + MY = g(xc)'] += R + MY != gxc(W)
    viol['0 <= ydef < b or (b=0)'] += not (0 <= yd < max(b, 1))
    viol['pdef = 0 or b < pdef <= c'] += not (pd == 0 or b < pd <= c)
    n = (math.isqrt(8 * R + 1) - 1) // 2; n += T(n) < R
    viol['c = min{n: T(n) >= R} - 1'] += n - 1 != c
P('exact relations, violations on W = 1..3800:'); [P(f'   {k}: {v}') for k, v in viol.items()]
P('pdef = 0 (R = T(c+1) exactly) at W =', [W for W in cw if cw[W]['pdef'] == 0])
P('pdef - b minimum over W>=3 with pdef>0:', min(cw[W]['pdef'] - cw[W]['b'] for W in cw if W >= 3 and cw[W]['pdef'] > 0),
  ' count pdef = b+1:', sum(1 for W in cw if W >= 200 and cw[W]['pdef'] == cw[W]['b'] + 1), '(W>=200)')
P('increments of c on 2..3800:', dict(collections.Counter(cw[W]['c'] - cw[W - 1]['c'] for W in range(2, 3801))))
d = np.load('base.npz'); Ws, s, t, phi, psi, err, yd, pd, c, b, R, MY, delta = [d[k] for k in 'Ws s t phi psi err yd pd c b R MY delta'.split()]
Sig = np.load('base2.npz')['Sig']; par = Ws % 2; L = Ws + 1; x = np.load('x.npy')
# --- margins ------------------------------------------------------------------------------------------------------
lowm = R - np.array([T(int(v)) for v in c]); upm = pd                      # R - T(c) = c+1-pd ; T(c+1) - R = pd
fl = lowm / (c + 1)
P('\nmargins on 200..3800: R - T(c) = c + 1 - pdef; as a fraction of c+1 (= fractional part of triroot(R), to O(1/c)):')
P('   hist of (R - T(c))/(c+1), 20 bins on [0,1]:', np.histogram(fl, bins=20, range=(0, 1.0000001))[0].tolist())
P('   max over pdef>0: %.4f  (1 - beta/h = %.4f);  values in (0.74, 1): %d;  exactly 1 (pdef = 0): %d' % (fl[pd > 0].max(), 1 - beta / h, ((fl > 0.74) & (fl < 1)).sum(), (pd == 0).sum()))
# --- R: smooth part and differences ------------------------------------------------------------------------------
r = R - (h * L) ** 2 / 2
P('\nR = (hL)^2/2 + r(W);  exactly 2R + 1/4 = (hL + s)^2 so r = hL*s + s^2/2 - 1/8, s = triroot(R) + 1/2 - hL')
for p in (0, 1):
    m = par == p
    A = np.vstack([L[m], np.ones(m.sum())]).T; co = np.linalg.lstsq(A, r[m], rcond=None)[0]
    res = r[m] - A @ co
    P(f'   parity {p}: r = {co[0]:.4f} L + {co[1]:.1f} + resid; resid/L sd {np.std(res / L[m]):.4f}, range [{(res / L[m]).min():.3f},{(res / L[m]).max():.3f}];  s mean {s[m].mean():.4f} sd {s[m].std():.4f} range [{s[m].min():.3f},{s[m].max():.3f}]')
def vs(name, v, Lv):
    P(f'   {name}: {len(set(v.tolist()))} distinct values in {len(v)} terms; value/L in [{(v / Lv).min():.3f},{(v / Lv).max():.3f}], sd {np.std(v / Lv):.3f}')
P('differences of R (200..3800):')
vs('R(W)-R(W-1)', R[1:] - R[:-1], L[1:]); vs('R(W)-R(W-2)', R[2:] - R[:-2], L[2:]); vs('R(W)-2R(W-1)+R(W-2)', R[2:] - 2 * R[1:-1] + R[:-2], L[2:]); vs('R(W)-2R(W-2)+R(W-4)', R[4:] - 2 * R[2:-2] + R[:-4], L[4:])
vs('MY(W)-MY(W-2)', MY[2:] - MY[:-2], L[2:])
P('   for comparison: c(W)-c(W-1) takes', len(set((c[1:] - c[:-1]).tolist())), 'values; c(W)-c(W-2):', len(set((c[2:] - c[:-2]).tolist())), 'values')
ds1 = s[1:] - s[:-1]; ds2 = s[2:] - s[:-2]
P('   s(W)-s(W-1): sd %.3f range [%.3f,%.3f];  s(W)-s(W-2): sd %.3f range [%.3f,%.3f]' % (ds1.std(), ds1.min(), ds1.max(), ds2.std(), ds2.min(), ds2.max()))
# --- s as a function of phi: sawtooth with slope -beta/h ------------------------------------------------------------
P('\ns against the P1 phase x = ((hL - a_par + 1/2) mod 1) - 1/2  (a = 0.20 even, 0.01 odd):')
for p in (0, 1):
    m = (par == p) & (err == 0)
    xx = np.where(x[m] < 0, x[m] + 1, x[m])            # position in [0,1) after the P1 step
    A = np.vstack([xx, np.ones(m.sum())]).T; co = np.linalg.lstsq(A, s[m], rcond=None)[0]; res = s[m] - A @ co
    P(f'   parity {p}, P1-correct widths: s = {co[1]:.4f} + ({co[0]:.4f}) * x_after_step, resid sd {res.std():.4f}  (-beta/h = {-beta/h:.4f})')
# --- sum rule ------------------------------------------------------------------------------------------------------
P('\nsum rule: Sigma = triroot(MY) + c + 1/2 - (h+beta)L   [exactly: s = triroot(R)+1/2-hL and t = triroot(MY)+1/2-beta L lie on the circle (hL+s)^2 + (beta L+t)^2 = L^2/2 + [W odd]/2; Sigma = t + delta]')
for p in (0, 1):
    m = par == p
    q = np.quantile(Sig[m], [0, .005, .025, .5, .975, .995, 1])
    P(f'   parity {p}: mean {Sig[m].mean():.4f} sd {Sig[m].std():.4f}; quantiles 0/0.5/2.5/50/97.5/99.5/100%: ' + ' '.join(f'{v:.3f}' for v in q))
    for lo in range(200, 3800, 900):
        mm = m & (Ws >= lo) & (Ws < lo + 900)
        P(f'        W {lo}..{lo+899}: mean {Sig[mm].mean():.4f} sd {Sig[mm].std():.4f} min {Sig[mm].min():.3f} max {Sig[mm].max():.3f}')
mu = np.where(par == 0, Sig[par == 0].mean(), Sig[par == 1].mean()); eta = Sig - mu
def r2(groups):
    tot = np.var(eta); res = 0
    for g in set(groups.tolist()):
        mm = groups == g; res += ((eta[mm] - eta[mm].mean()) ** 2).sum()
    return 1 - res / len(eta) / tot
P('   variance of Sigma (parity means removed) explained by: [ydef>0] x parity: %.3f;  20 phi-bins x parity: %.3f;  20 psi-bins x parity: %.3f;  20 bins of {(h+beta)L} x parity: %.3f; 12x12 (phi,psi) bins x parity: %.3f (in-sample, 288 cells)' % (
    r2((yd > 0) * 2 + par), r2((phi * 20).astype(int) * 2 + par), r2((psi * 20).astype(int) * 2 + par), r2(((phi + psi) % 1 * 20).astype(int) * 2 + par), r2(((phi * 12).astype(int) * 12 + (psi * 12).astype(int)) * 2 + par)))
eps = np.load('eps.npy')
P('   leave-one-out 12-NN on the (phi,psi) torus, same parity: residual sd %.4f vs %.4f  -> explained %.3f' % (eps.std(), eta.std(), 1 - eps.var() / eta.var()))
fr = ((h + beta) * L) % 1
for p in (0, 1):
    m = par == p
    P(f'   parity {p}: share with ydef > 0 by {{(h+beta)L}} in 10 bins: ' + ' '.join(f'{(yd[m & (fr >= i/10) & (fr < (i+1)/10)] > 0).mean():.2f}' for i in range(10)))
m = (yd == 0) & (pd > 0)
P('   ydef = 0 and pdef > 0 (%d widths): Sigma = (b + c) + 1/2 - (h+beta)L exactly, b + c - floor((h+beta)L) in %s' % (m.sum(), dict(collections.Counter(zip(par[m].tolist(), (b[m] + c[m] - np.floor((h + beta) * L[m])).astype(int).tolist())))))
out.close()
