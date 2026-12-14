"""c from a predicted sum-rule residual Sigma^ = b~ + c + 1/2 - (h+beta)L  (post hoc construction)."""
from lib import *
def c_from_sigma(W, Sg, p1):
    L = W + 1; best = None
    for cc in (p1 - 1, p1, p1 + 1, p1 + 2, p1 - 2):
        bt = Sg - cc - 0.5 + (h + beta) * L          # b~
        q = L * L / 2 + 0.5 * (W % 2) - (bt + 0.5) ** 2
        if q <= 0: continue
        ct = math.sqrt(q) - 0.5
        fr = ct - cc                                  # consistent iff 0 < fr <= 1 - b/(c+1) (pattern pd in (b, c])
        hi = 1 - (bt + 0.5) / (cc + 1.5)
        viol = 0.0 if 0 < fr <= hi else min(abs(fr), abs(fr - hi))
        if best is None or viol < best[0]: best = (viol, cc, ct)
    return best[1], best[0]
if __name__ == '__main__':
    d = np.load('base.npz'); Ws, c, err, pred, yd = [d[k] for k in 'Ws c err pred yd'.split()]
    Sig = np.load('base2.npz')['Sig']; par = Ws % 2
    phi, psi = d['phi'], d['psi']
    def score(Sh, name, mask=None):
        out = np.array([c_from_sigma(int(W), float(S), int(p))[0] for W, S, p in zip(Ws, Sh, pred)])
        m = np.ones(len(Ws), bool) if mask is None else mask
        wrong = (out != c) & m
        print(f'{name}: wrong {wrong.sum()} / {m.sum()} = {wrong.sum()/m.sum():.4f};  on P1-exceptions: fixed {((out == c) & (err != 0) & m).sum()} of {((err != 0) & m).sum()};  broke {((out != c) & (err == 0) & m).sum()}')
        return out
    score(Sig, 'true Sigma (sanity)')
    mu = np.where(par == 0, Sig[par == 0].mean(), Sig[par == 1].mean())
    score(mu, 'parity mean of Sigma')
    for off in (-0.10, -0.05, 0.05, 0.10):
        score(mu + off, f'parity mean {off:+.2f}')
    # torus kNN (leave-one-out, same parity), k neighbours, excluding |dW| < excl
    def tor(a): return np.abs((a + 0.5) % 1 - 0.5)
    for kn in (1, 2, 4, 8, 16):
        Sh = np.zeros(len(Ws)); 
        for p in (0, 1):
            idx = np.where(par == p)[0]
            for i in idx:
                dd = np.hypot(tor(phi[idx] - phi[i]), tor(psi[idx] - psi[i])); dd[idx == i] = 9
                nn = idx[np.argsort(dd)[:kn]]
                Sh[i] = Sig[nn].mean()
        o = score(Sh, f'torus {kn}-NN of Sigma (LOO, in-sample 200..3800)')
        print(f'      resid sd {np.std(Sig - Sh):.4f} vs sd about parity mean {np.std(Sig - mu):.4f}')
    # causal version: neighbours only from smaller W
    for kn in (1, 4):
        Sh = mu.copy(); m = Ws >= 2000
        for p in (0, 1):
            idx = np.where(par == p)[0]
            for i in idx:
                if Ws[i] < 2000: continue
                past = idx[idx < i]
                dd = np.hypot(tor(phi[past] - phi[i]), tor(psi[past] - psi[i]))
                Sh[i] = Sig[past[np.argsort(dd)[:kn]]].mean()
        score(Sh, f'causal torus {kn}-NN (W>=2000 from smaller W only)', m)
    score(mu, 'parity mean, W>=2000', Ws >= 2000)
