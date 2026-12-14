from lib import *
d = np.load('base.npz'); Ws, c, err, pred, yd, pd, b = [d[k] for k in 'Ws c err pred yd pd b'.split()]
Sig = np.load('base2.npz')['Sig']; par = Ws % 2; phi, psi = d['phi'], d['psi']; L = Ws + 1
def tor(a): return np.abs((a + 0.5) % 1 - 0.5)
mu = np.where(par == 0, Sig[par == 0].mean(), Sig[par == 1].mean())
Sh = np.zeros(len(Ws))
for p in (0, 1):
    idx = np.where(par == p)[0]
    for i in idx:
        dd = np.hypot(tor(phi[idx] - phi[i]), tor(psi[idx] - psi[i])); dd[idx == i] = 9
        Sh[i] = Sig[idx[np.argsort(dd)[:12]]].mean()
eps = Sig - Sh
np.save('eps.npy', eps)
print('sd eta', np.std(Sig - mu), 'sd eps (12-NN torus residual)', eps.std())
# slopes of level-1 ladder integers (L31 table, W<=2964)
l31 = load_l31()
cand = {}
for key in ('P1_a', 'P1_b', 'Y1_a', 'Y1_b', 'P2_a', 'P2_b', 'Y2_a', 'Y2_b', 'Y0_a', 'Y0_b'):
    xs = np.array([W + 1 for W in range(400, 2965) if l31[W][key] is not None]); ys = np.array([l31[W][key] for W in range(400, 2965) if l31[W][key] is not None])
    A = np.vstack([xs, np.ones(len(xs))]).T; co, res = np.linalg.lstsq(A, ys, rcond=None)[:2]
    rr = ys - A @ co
    print(f'{key}: n {len(xs)} slope {co[0]:.6f} icpt {co[1]:.2f} resid sd {rr.std():.3f} range [{rr.min():.2f},{rr.max():.2f}]')
    cand['slope ' + key] = co[0]
cand.update({'h/2': h / 2, 'beta/2': beta / 2, '(h+beta)/2': (h + beta) / 2, '(h-beta)/2': (h - beta) / 2, '1/4': 0.25, 'h/2+1/4': h / 2 + .25, 'beta/2+1/4': beta / 2 + .25,
             'tau': tau_f, 'tau/2': tau_f / 2, 'h/3': h / 3, 'beta/3': beta / 3, 'lambda': tau_f ** 2 / (tau_f ** 2 + tau_f + 1), 'mu': 1 / (tau_f ** 2 + tau_f + 1),
             '1/3': 1 / 3, 'h (control)': h, 'h+beta+1/2 (control)': h + beta + .5, 'beta (control)': beta, 'sqrt2 (null)': math.sqrt(2), 'pi (null)': math.pi, 'e (null)': math.e})
def amp(v, g, nh=3):
    """R^2 of v on the first nh harmonics of {g L}"""
    X = [np.ones(len(L))]
    for m in range(1, nh + 1):
        X += [np.cos(2 * np.pi * m * g * L), np.sin(2 * np.pi * m * g * L)]
    X = np.array(X).T
    co = np.linalg.lstsq(X, v, rcond=None)[0]
    return 1 - np.var(v - X @ co) / np.var(v)
# null distribution of R^2 for random frequencies
rng = np.random.default_rng(1)
null = np.array([amp(eps, g) for g in rng.random(400)])
print('null R^2 (3 harmonics, random gamma) on eps: median %.4f  95%% %.4f  99%% %.4f max %.4f' % (np.median(null), np.quantile(null, .95), np.quantile(null, .99), null.max()))
print('candidate third coordinates gamma: R^2 of torus-residual eps | R^2 of eta')
for kname, g in cand.items():
    print(f'   {kname:24s} gamma {g % 1:.5f}  eps R2 {amp(eps, g):.4f}   eta R2 {amp(Sig - mu, g):.4f}')
# agnostic periodogram of eps (zero padded) and identification
N = 1 << 16; v = eps - eps.mean(); P = np.abs(np.fft.rfft(v, N)) ** 2 / len(v) / v.var(); f = np.fft.rfftfreq(N)
pk = [i for i in range(2, len(P) - 2) if P[i] > P[i - 1] and P[i] > P[i + 1]]
pk.sort(key=lambda i: -P[i])
def ident(fr, tol=1.5e-4, amax=8):
    out = []
    for den in (1, 2):
        for a_ in range(-amax, amax + 1):
            for b_ in range(-amax, amax + 1):
                if (a_, b_) == (0, 0): continue
                for e in (0, .5, .25, .75):
                    vv = (a_ * h + b_ * beta) / den + e
                    if min(abs((vv - fr + .5) % 1 - .5), abs((vv + fr + .5) % 1 - .5)) < tol: out.append((abs(a_) + abs(b_) + (0 if den == 1 else 100) + (50 if e in (.25, .75) else 0), f'({a_}h+{b_}b)/{den}+{e}'))
    return sorted(out)[:2]
print('top periodogram peaks of eps (power in units of variance; white-noise mean = 1):')
for i in pk[:14]: print(f'   f {f[i]:.5f} P {P[i]:.1f}  {ident(f[i])}')
v = (Sig - mu); v = v - v.mean(); P = np.abs(np.fft.rfft(v, N)) ** 2 / len(v) / v.var()
pk = [i for i in range(2, len(P) - 2) if P[i] > P[i - 1] and P[i] > P[i + 1]]; pk.sort(key=lambda i: -P[i])
print('top periodogram peaks of eta:')
for i in pk[:16]: print(f'   f {f[i]:.5f} P {P[i]:.1f}  {ident(f[i])}')
