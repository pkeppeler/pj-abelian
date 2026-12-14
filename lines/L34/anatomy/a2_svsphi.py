from lib import *
d = np.load('base.npz'); Ws, s, t, phi, psi, err, yd, pd, c, b = [d[k] for k in 'Ws s t phi psi err yd pd c b'.split()]
par = Ws % 2
for p in (0, 1):
    print('parity', p, ' phi-bin: n, s mean, sd, min, max, errs')
    for i in range(20):
        m = (par == p) & (phi >= i / 20) & (phi < (i + 1) / 20)
        print(f'  {i/20:.2f} {m.sum():4d} {s[m].mean():.3f} {s[m].std():.3f} {s[m].min():.3f} {s[m].max():.3f}  err+ {(err[m]==1).sum()} err- {(err[m]==-1).sum()}')
    print('parity', p, ' psi-bin')
    for i in range(20):
        m = (par == p) & (psi >= i / 20) & (psi < (i + 1) / 20)
        print(f'  {i/20:.2f} {m.sum():4d} {s[m].mean():.3f} {s[m].std():.3f} {s[m].min():.3f} {s[m].max():.3f}  err+ {(err[m]==1).sum()} err- {(err[m]==-1).sum()}  yd>0 {(yd[m]>0).mean():.2f}')
# fractional position of pdef: q = pd/(c+1); fractional part of ct
q = pd / (c + 1)
for p in (0, 1):
    m = par == p
    print('parity', p, 'hist pd/(c+1):', np.histogram(q[m], bins=np.linspace(0, 1, 21))[0])
    print('parity', p, 'hist yd/b (yd>0):', np.histogram((yd / b)[m & (yd > 0)], bins=np.linspace(0, 1, 21))[0])
