from lib import *
import collections
d = np.load('base.npz'); Ws, s, t, phi, psi, err, yd, pd, c, b, R, MY, delta = [d[k] for k in 'Ws s t phi psi err yd pd c b R MY delta'.split()]
d2 = np.load('base2.npz'); Sig = d2['Sig']; k = d2['k']
par = Ws % 2; L = Ws + 1
def tor(a): return np.abs((a + 0.5) % 1 - 0.5)
pairs = []
for p in (0, 1):
    idx = np.where(par == p)[0]
    P, Q = phi[idx], psi[idx]
    for ii, i in enumerate(idx):
        dd = np.hypot(tor(P[ii + 1:] - P[ii]), tor(Q[ii + 1:] - Q[ii]))
        for jj in np.where(dd < 0.03)[0]:
            pairs.append((i, idx[ii + 1 + jj], dd[jj]))
pairs = np.array(pairs)
I = pairs[:, 0].astype(int); J = pairs[:, 1].astype(int); D = pairs[:, 2]
np.savez('pairs.npz', I=I, J=J, D=D)
print('pairs <0.03:', len(D), ' <0.01:', (D < 0.01).sum(), ' <0.005:', (D < 0.005).sum())
dS = Sig[J] - Sig[I]; dk = k[J] - k[I]
for lo, hi in ((0, 0.0025), (0.0025, 0.005), (0.005, 0.0075), (0.0075, 0.01), (0.01, 0.015), (0.015, 0.02), (0.02, 0.03)):
    m = (D >= lo) & (D < hi)
    a = np.abs(dS[m])
    print(f'd in [{lo},{hi}): n {m.sum()}  k-disagree {(dk[m] != 0).mean():.4f}  |dSigma| median {np.median(a):.4f} mean {a.mean():.4f}  frac<0.02 {(a < 0.02).mean():.3f} frac<0.05 {(a < 0.05).mean():.3f} frac>0.2 {(a > 0.2).mean():.3f}  yd>0-class disagree {((yd[I[m]] > 0) != (yd[J[m]] > 0)).mean():.3f}')
m = D < 0.01
print('hist |dSigma| (d<0.01):', np.histogram(np.abs(dS[m]), bins=[0, .005, .01, .02, .03, .05, .075, .1, .15, .2, .3, .4, .6, 1, 2])[0])
print('hist signed dSigma (d<0.01), bins of 0.05 from -0.6:', np.histogram(dS[m], bins=np.arange(-0.6, 0.601, 0.05))[0])
# does |dSigma| scale with |dW| (drift in W) ?
dW = np.abs(Ws[J] - Ws[I])
for lo, hi in ((0, 500), (500, 1000), (1000, 2000), (2000, 3700)):
    mm = m & (dW >= lo) & (dW < hi)
    print(f'  |dW| in [{lo},{hi}): n {mm.sum()} |dSigma| median {np.median(np.abs(dS[mm])):.4f} k-disagree {(dk[mm] != 0).mean():.4f}')
print('smallest |dW| among d<0.01 pairs:', sorted(set(dW[m].tolist()))[:15])
