from lib import *
import collections
cw = load_cw()
Ws = np.arange(200, 3801)
def arr(k): return np.array([cw[W][k] for W in Ws])
c, MY, R, yd, pd = map(arr, ['c', 'MY', 'R', 'ydef', 'pdef'])
L = Ws + 1
b = np.array([(math.isqrt(8 * (m + y) + 1) - 1) // 2 for m, y in zip(MY, yd)])
ct = np.sqrt(2 * R + 0.25) - 0.5; bt = np.sqrt(2 * MY + 0.25) - 0.5
s = ct + 0.5 - h * L; t = bt + 0.5 - beta * L
delta = c - h * L
par = Ws % 2
phi = (h * L) % 1; psi = (beta * L) % 1
print('check circle:', np.abs((ct + .5) ** 2 + (bt + .5) ** 2 - (L * L / 2 + 0.5 * par)).max())
for p in (0, 1):
    m = par == p
    print(f'parity {p}: n={m.sum()} s: min {s[m].min():.4f} max {s[m].max():.4f} mean {s[m].mean():.4f} sd {s[m].std():.4f}  quantiles', np.round(np.quantile(s[m], [.01, .05, .25, .5, .75, .95, .99]), 3))
    print(f'           t: min {t[m].min():.4f} max {t[m].max():.4f} mean {t[m].mean():.4f} sd {t[m].std():.4f}')
    print('   s + (beta/h) t :', (s[m] + beta / h * t[m]).min(), (s[m] + beta / h * t[m]).max())
    hist, edges = np.histogram(s[m], bins=np.arange(-0.2, 0.85, 0.05))
    print('   hist s:', ' '.join(f'{e:.2f}:{n}' for e, n in zip(edges, hist)))
# P1
a = np.where(par == 0, 0.20, 0.01)
pred = np.floor(h * L - a).astype(int)
err = c - pred
print('P1 errors:', collections.Counter(err.tolist()), 'rate', (err != 0).mean())
for p in (0, 1):
    m = par == p
    print(' parity', p, collections.Counter(err[m].tolist()))
# s by ydef>0
for p in (0, 1):
    for y in (0, 1):
        m = (par == p) & ((yd > 0) == y)
        print(f'parity {p} yd>0={y}: n={m.sum()} s mean {s[m].mean():.3f} sd {s[m].std():.3f} range [{s[m].min():.3f},{s[m].max():.3f}]  err rate {(err[m] != 0).mean():.3f}  b-betaL mean {(b[m] - beta * L[m]).mean():.3f} range [{(b[m] - beta * L[m]).min():.3f},{(b[m] - beta * L[m]).max():.3f}]')
np.savez('base.npz', Ws=Ws, c=c, MY=MY, R=R, yd=yd, pd=pd, b=b, s=s, t=t, delta=delta, phi=phi, psi=psi, err=err, pred=pred)
