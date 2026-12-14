from lib import *
import collections
d = np.load('base.npz'); Ws, s, t, phi, psi, err, yd, pd, c, b, R, MY, delta = [d[k] for k in 'Ws s t phi psi err yd pd c b R MY delta'.split()]
d2 = np.load('base2.npz'); Sig = d2['Sig']
par = Ws % 2; L = Ws + 1
a = np.where(par == 0, 0.20, 0.01)
x = ((h * L - a + 0.5) % 1) - 0.5     # signed P1 phase: x<0 just before the P1 step, x>=0 just after
print('exceptions:', (err != 0).sum(), 'of', len(Ws), ' +1:', (err == 1).sum(), ' -1:', (err == -1).sum())
print('x range of err=+1: [%.4f, %.4f]   err=-1: [%.4f, %.4f]' % (x[err == 1].min(), x[err == 1].max(), x[err == -1].min(), x[err == -1].max()))
for p in (0, 1):
    print('parity', p, ' x-bin: n, n_exc, frac')
    for lo in np.arange(-0.14, 0.28, 0.02):
        m = (par == p) & (x >= lo) & (x < lo + 0.02)
        print(f'   [{lo:+.2f},{lo+0.02:+.2f}) {m.sum():3d} {(err[m] != 0).sum():3d} {(err[m] != 0).mean():.2f}')
# runs and gaps
E = Ws[err != 0]
gaps = np.diff(E)
print('gap counter (top):', collections.Counter(gaps.tolist()).most_common(25))
print('min gap', gaps.min(), 'consecutive pairs (gap 1):', (gaps == 1).sum(), 'gap 2:', (gaps == 2).sum(), 'gap 3', (gaps == 3).sum())
print('mean gap', gaps.mean(), 'max', gaps.max())
# same-sign runs along the sequence of P1 steps? list exceptions by sign
print('sign sequence runs:', ''.join('+' if e > 0 else '-' for e in err[err != 0]))
# per 400-wide block
for lo in range(200, 3800, 400):
    m = (Ws >= lo) & (Ws < lo + 400)
    print(f'  W {lo}-{lo+399}: +1 {(err[m]==1).sum()}  -1 {(err[m]==-1).sum()}')
# delta of the exceptions
for p in (0, 1):
    for e in (1, -1):
        m = (par == p) & (err == e)
        print(f'par {p} err {e:+d}: n {m.sum()} delta [{delta[m].min():.3f},{delta[m].max():.3f}]  |x| mean {np.abs(x[m]).mean():.3f} max {np.abs(x[m]).max():.3f}  yd>0 frac {(yd[m]>0).mean():.2f}  pd/(c+1) [{(pd[m]/(c[m]+1)).min():.3f},{(pd[m]/(c[m]+1)).max():.3f}]  psi mean {psi[m].mean():.2f}')
np.save('x.npy', x)
