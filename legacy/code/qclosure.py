import numpy as np
# Moments of a Minkowski-type profile phi on a Farey interval whose endpoint denominators have ratio r = k_b/k_a:
# phi(mediant)=1/2 recursively. A1 = mean of phi, A2 = mean of phi^2 (w.r.t. dc). Depends on r only.
u = np.linspace(-40, 40, 4001)
def build(iters=400):
    r = np.exp(u); A1 = np.full_like(u, 0.5); A2 = np.full_like(u, 1/3)
    for _ in range(iters):
        i1 = lambda x, A: np.interp(np.log(x), u, A)
        rl, rr = 1 + r, r/(1 + r); w1, w2 = r/(1 + r), 1/(1 + r)
        a1l, a1r, a2l, a2r = i1(rl, A1), i1(rr, A1), i1(rl, A2), i1(rr, A2)
        nA1 = w1*0.5*a1l + w2*(0.5 + 0.5*a1r)
        nA2 = w1*0.25*a2l + w2*(0.25 + 0.5*a1r + 0.25*a2r)
        if max(abs(nA1-A1).max(), abs(nA2-A2).max()) < 1e-15: break
        A1, A2 = nA1, nA2
    return A1, A2
A1g, A2g = build()
def moments(r):
    x = np.log(r); return np.interp(x, u, A1g), np.interp(x, u, A2g)
if __name__ == "__main__":
    for r in (0.25, 0.5, 1, 2, 4):
        print(r, [round(float(v), 5) for v in moments(r)])
