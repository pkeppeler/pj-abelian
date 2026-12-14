from lib import *
d = np.load('base.npz'); Ws, s, t, phi, psi, err, yd, pd, c, b, R, MY, delta = [d[k] for k in 'Ws s t phi psi err yd pd c b R MY delta'.split()]
par = Ws % 2; L = Ws + 1
Sig = t + delta      # = b~ + 1/2 + c - (h+beta) L
k = c - np.floor(h * L).astype(int)
import collections
print('k values', collections.Counter(zip(par.tolist(), k.tolist())))
for p in (0, 1):
    for kk in (-2, -1, 0):
        m = (par == p) & (k == kk)
        if m.sum() == 0: continue
        print(f'par {p} k {kk}: n {m.sum()} Sigma mean {Sig[m].mean():.3f} sd {Sig[m].std():.3f} [{Sig[m].min():.3f},{Sig[m].max():.3f}]  phi range [{phi[m].min():.3f},{phi[m].max():.3f}]')
    m = par == p
    print(f'par {p}: Sigma mean {Sig[m].mean():.3f} sd {Sig[m].std():.3f}; corr(Sigma,phi) {np.corrcoef(Sig[m], phi[m])[0,1]:.3f}')
    for i in range(10):
        mm = m & (psi >= i / 10) & (psi < (i + 1) / 10)
        print(f'   psi {i/10:.1f}: Sigma mean {Sig[mm].mean():.3f} sd {Sig[mm].std():.3f}', end='')
        mm = m & (phi >= i / 10) & (phi < (i + 1) / 10)
        print(f'   | phi {i/10:.1f}: Sigma mean {Sig[mm].mean():.3f} sd {Sig[mm].std():.3f} min {Sig[mm].min():.3f} max {Sig[mm].max():.3f}')
    for y in (0, 1):
        mm = m & ((yd > 0) == y)
        print(f'   yd>0={y}: Sigma mean {Sig[mm].mean():.3f} sd {Sig[mm].std():.3f}')
# integer version: sigma = b + c - [yd>0] - [pd>0]
sig = b + c - (yd > 0) - (pd > 0)
x = sig - (h + beta) * L
for p in (0, 1):
    m = par == p
    print(f'par {p}: integer sigma-(h+beta)L mean {x[m].mean():.3f} sd {x[m].std():.3f} [{x[m].min():.3f},{x[m].max():.3f}]')
    # is sigma = floor((h+beta) L + const)?  check spread of frac
    fl = sig[m] - np.floor((h + beta) * L[m])
    print('   sigma - floor((h+beta)L):', collections.Counter(fl.tolist()))
np.savez('base2.npz', Sig=Sig, k=k, sig=sig)
