"""Part D (post hoc): the catch-up at 3118/3119 and its analogues. Output: D_out.txt"""
from lib import *
import collections
out = open('D_out.txt', 'w')
def P(*a):
    print(*a); print(*a, file=out)
d = np.load('base.npz'); Ws, s, t, phi, psi, err, yd, pd, c, b, R, MY, delta, pred = [d[k] for k in 'Ws s t phi psi err yd pd c b R MY delta pred'.split()]
Sig = np.load('base2.npz')['Sig']; par = Ws % 2; L = Ws + 1; x = np.load('x.npy')
mu = np.where(par == 0, Sig[par == 0].mean(), Sig[par == 1].mean()); eta = Sig - mu
ct = np.sqrt(2 * R + 0.25) - 0.5; bt = np.sqrt(2 * MY + 0.25) - 0.5
sig = b + c - (yd > 0) - (pd > 0)
def row(i):
    return (f'{Ws[i]} {c[i]} {c[i]-c[i-1]} {delta[i]:+.3f} {b[i]} {yd[i]:4d} {pd[i]:4d} {MY[i]} {R[i]} {R[i]-T(int(c[i])):5d} {pd[i]:5d} '
            f'{ct[i]:.3f} {ct[i]-ct[i-1]:+.3f} {bt[i]-beta*L[i]:+.3f} {sig[i]-sig[i-1]} {Sig[i]:+.3f} {eta[i]:+.3f} {x[i]:+.3f} {err[i]:+d}')
hdr = 'W c u delta b ydef pdef MY R R-T(c) T(c+1)-R triroot(R) d_triroot triroot(MY)-betaL d_sigma Sigma eta x P1err'
P(hdr)
for i in range(3100 - 200, 3131 - 200): P(row(i))
P('\nladder table (L31) ends at W = 2964: no ladder integers exist for 3100..3130 in the repo.')
# jump condition
dct = ct[1:] - ct[:-1]; fr = ct[:-1] - c[:-1]
P('\nu(W) = ceil(triroot R(W)) - ceil(triroot R(W-1)); u = 2 needs d_triroot > 2 - {triroot R(W-1)} >= 1 + b/(c+1) ~ 1.277.')
P('d_triroot = triroot R(W) - triroot R(W-1) on 201..3800: mean %.4f; by parity of W: even %.3f sd %.3f, odd %.3f sd %.3f; max %.3f' % (dct.mean(), dct[par[1:] == 0].mean(), dct[par[1:] == 0].std(), dct[par[1:] == 1].mean(), dct[par[1:] == 1].std(), dct.max()))
top = np.argsort(dct)[::-1][:12]
P('largest d_triroot:  W, d_triroot, {triroot R(W-1)}, shortfall = (2 - frac) - d_triroot (u = 2 iff shortfall < 0), u(W), delta(W-1)')
for j in top: P(f'   {Ws[j+1]} {dct[j]:.3f} {fr[j]:.3f} {2 - fr[j] - dct[j]:+.3f} {c[j+1]-c[j]} {delta[j]:+.3f}')
P('count d_triroot > 1.0: %d; > 1.1: %d; > 1.2: %d; > 1.277: %d' % ((dct > 1).sum(), (dct > 1.1).sum(), (dct > 1.2).sum(), (dct > 1.277).sum()))
# analogues: delta < -1.2
low = np.where(delta < -1.2)[0]
P(f'\nanalogues: delta < -1.2 at {len(low)} widths (200..3800). For each: W, delta, parity, pdef-b, {{triroot R}}, eta; then the next width: d_triroot, needed (2 - frac), u(W+1), u(W+2), eta(W+1), ydef(W)->ydef(W+1), b(W)->b(W+1)')
for i in low:
    if i + 2 >= len(Ws): continue
    P(f'   {Ws[i]} {delta[i]:+.4f} par {par[i]} pd-b {pd[i]-b[i]:4d} frac {ct[i]-c[i]:.3f} eta {eta[i]:+.3f} | next: d_triroot {ct[i+1]-ct[i]:.3f} needed {2-(ct[i]-c[i]):.3f} u {c[i+1]-c[i]} {c[i+2]-c[i+1]} eta+1 {eta[i+1]:+.3f} yd {yd[i]}->{yd[i+1]} b {b[i]}->{b[i+1]} dMY {MY[i+1]-MY[i]} d(bt-betaL) {(bt[i+1]-beta*L[i+1])-(bt[i]-beta*L[i]):+.3f}')
i0 = 3118 - 200
P('\n3118 -> 3119: triroot(MY) - beta L moves %+.3f (b %d -> %d, ydef %d -> %d, MY %d -> %d: the Y block LOSES %d although W grew); typical odd-W step of triroot(MY)-beta L: mean %+.3f sd %.3f, min %+.3f' % (
    (bt[i0+1]-beta*L[i0+1])-(bt[i0]-beta*L[i0]), b[i0], b[i0+1], yd[i0], yd[i0+1], MY[i0], MY[i0+1], MY[i0]-MY[i0+1],
    np.mean(((bt - beta * L)[1:] - (bt - beta * L)[:-1])[par[1:] == 1]), np.std(((bt - beta * L)[1:] - (bt - beta * L)[:-1])[par[1:] == 1]), np.min(((bt - beta * L)[1:] - (bt - beta * L)[:-1])[par[1:] == 1])))
dMY = MY[1:] - MY[:-1]
P('MY(W) - MY(W-1) < 0 occurs at %d of 3600 steps (even W: %d, odd W: %d); most negative: %s' % ((dMY < 0).sum(), ((dMY < 0) & (par[1:] == 0)).sum(), ((dMY < 0) & (par[1:] == 1)).sum(), sorted([(int(v), int(w)) for v, w in zip(dMY, Ws[1:])])[:6]))
dbt = (bt - beta * L)[1:] - (bt - beta * L)[:-1]
j = np.argsort(dbt)[:8]
P('most negative steps of triroot(MY) - beta L: ' + ', '.join(f'W={Ws[q+1]}:{dbt[q]:+.3f}(u={c[q+1]-c[q]})' for q in j))
out.close()
