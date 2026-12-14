from lib import *
import collections
d = np.load('base.npz'); Ws, c, err, pred, yd, pd, b, phi, psi = [d[k] for k in 'Ws c err pred yd pd b phi psi'.split()]
Sig = np.load('base2.npz')['Sig']; sig = np.load('base2.npz')['sig']; par = Ws % 2; L = Ws + 1
fr = ((h + beta) * L) % 1
# best floor rule for the integer top slope sigma = -1 - s0 = b + c - [yd>0] - [pd>0]
for p in (0, 1):
    m = par == p
    best = min(((np.sum(sig[m] != np.floor((h + beta) * L[m] - kap)), kap) for kap in np.arange(2.0, 5.0, 0.005)))
    print(f'parity {p}: best sigma = floor((h+beta)L - {best[1]:.3f}): wrong {best[0]} / {m.sum()} = {best[0]/m.sum():.4f}')
    bc = b + c
    best = min(((np.sum(bc[m] != np.floor((h + beta) * L[m] - kap)), kap) for kap in np.arange(0.0, 5.0, 0.005)))
    print(f'parity {p}: best b+c = floor((h+beta)L - {best[1]:.3f}): wrong {best[0]} / {m.sum()} = {best[0]/m.sum():.4f}')
    best = min(((np.sum(b[m] != np.floor(beta * L[m] - kap)), kap) for kap in np.arange(-1.0, 4.0, 0.005)))
    print(f'parity {p}: best b = floor(beta L - {best[1]:.3f}): wrong {best[0]} / {m.sum()} = {best[0]/m.sum():.4f}')
    for y in (0, 1):
        mm = m & ((yd > 0) == y)
        print(f'   yd>0={y}: sigma-floor((h+beta)L) counts {dict(collections.Counter((sig[mm]-np.floor((h+beta)*L[mm])).astype(int).tolist()))};  fr hist(10 bins) {np.histogram(fr[mm], bins=10, range=(0,1))[0]}')
# Y-defect position vs fr: yd/b against fr for yd>0
for p in (0, 1):
    mm = (par == p) & (yd > 0)
    q = 1 - yd[mm] / b[mm]
    z = (q - (Sig[mm].mean() - (sig[mm] + 1.5 - (h + beta) * L[mm])))
    print(f'parity {p}: for yd>0, Sigma - (sigma + 3/2 - (h+beta)L) - (1 - yd/b): mean {np.mean(Sig[mm] - (sig[mm] + 1.5 - (h+beta)*L[mm]) - q):.4f} sd {np.std(Sig[mm] - (sig[mm] + 1.5 - (h+beta)*L[mm]) - q):.4f}')
# exactness for yd = 0, pd > 0
mm = (yd == 0) & (pd > 0)
print('yd=0,pd>0: max |Sigma - (b + c + 1/2 - (h+beta)L)| =', np.abs(Sig[mm] - (b[mm] + c[mm] + 0.5 - (h + beta) * L[mm])).max())
