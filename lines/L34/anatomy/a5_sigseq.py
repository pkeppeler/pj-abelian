from lib import *
import collections, sys
d = np.load('base.npz'); Ws, s, t, phi, psi, err, yd, pd, c, b, R, MY, delta = [d[k] for k in 'Ws s t phi psi err yd pd c b R MY delta'.split()]
d2 = np.load('base2.npz'); Sig = d2['Sig']; sig = d2['sig']
par = Ws % 2; L = Ws + 1
eta = Sig - np.where(par == 0, Sig[par == 0].mean(), Sig[par == 1].mean())
# autocorrelation of eta at lags
def ac(v, lag): return np.corrcoef(v[:-lag], v[lag:])[0, 1]
print('autocorr eta lags 1..12:', ' '.join(f'{ac(eta, l):+.2f}' for l in range(1, 13)))
for lag in (15, 22, 44, 47, 69, 91, 113, 135, 204, 248):
    print(f'  lag {lag}: {ac(eta, lag):+.3f}')
best = sorted(((abs(ac(eta, l)), l) for l in range(1, 1200)), reverse=True)[:15]
print('largest |autocorr| lags <1200:', [(l, round(ac(eta, l), 3)) for _, l in best])
# step distribution
for lag in (1, 2):
    dd = eta[lag:] - eta[:-lag]
    print(f'lag-{lag} step: sd {dd.std():.3f}; hist', np.histogram(dd, bins=np.linspace(-1, 1, 21))[0])
# spectrum of eta: top peaks
N = len(eta); f = np.fft.rfftfreq(N); P = np.abs(np.fft.rfft(eta - eta.mean())) ** 2 / N
idx = np.argsort(P)[::-1][:12]
print('top periodogram peaks (freq, power/mean):', [(round(f[i], 5), round(P[i] / P.mean(), 1)) for i in idx])
def near(fr):
    out = []
    for a_ in range(-6, 7):
        for b_ in range(-6, 7):
            for e in (0, 0.5):
                v = (a_ * h + b_ * beta + e) % 1; v = min(v, 1 - v)
                if abs(v - fr) < 6e-4 and (a_, b_) != (0, 0): out.append((abs(a_) + abs(b_), a_, b_, e))
    return sorted(out)[:2]
for i in idx: print('   ', round(f[i], 5), near(f[i]))
lo = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
print('W par Sig eta  yd/b  1-{(h+b)L}  x')
x = np.load('x.npy')
for i in range(lo - 200, lo - 200 + 40):
    print(f'{Ws[i]} {par[i]} {Sig[i]:+.3f} {eta[i]:+.3f} yd/b {yd[i]/b[i]:.3f} fr {((h+beta)*L[i])%1:.3f} sig-fl {int(sig[i]-math.floor((h+beta)*L[i]))} pd/c {pd[i]/(c[i]+1):.3f} x {x[i]:+.3f} err {err[i]:+d}')
np.save('eta.npy', eta)
