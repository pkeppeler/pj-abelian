"""Task D analysis [exploratory, post hoc]: profile of T(s) = S_diff - S_same, local z-scores, marks, calibration, power."""
import sys, os, math, csv
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from taskD_scan import marks, MS
suffix = sys.argv[1] if len(sys.argv) > 1 else ''
WORDS = [w for w in ['u', 'sturm', 'torusA', 'torusB', 'torusC', 'markov1', 'markov4', 'trib', 'trib_bin', 'subK', 'subK_bin'] if os.path.exists(f'{HERE}/scan_{w}{suffix}.npz')]
mk = marks()
lines = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)
MIN_SAME = 20   # T is used for profiles / z only where at least this many same-context pairs exist; raw values are still printed in the mark table

def load(nm):
    z = np.load(f'{HERE}/scan_{nm}{suffix}.npz')
    sv, ism, res = z['svals'], z['ismark'], z['res']
    T = res[..., 3] - res[..., 2]
    ns = res[..., 0]
    global TRAW
    TRAW = T.copy()
    T = np.where(ns >= MIN_SAME, T, np.nan)
    return sv, ism, res, T

def local_z(sv, ism, T):
    """z of every point against grid points with s' in [s/1.15, 1.15 s] (median, 1.4826 MAD), per m; combined Z = sum_m z / sqrt(#m)."""
    g = np.nonzero(~ism)[0]; gs = sv[g]; lg = np.log(gs)
    Z = np.full(T.shape, np.nan)
    for im in range(T.shape[0]):
        Tg = T[im, g]
        lo = np.searchsorted(lg, np.log(sv) - math.log(1.15)); hi = np.searchsorted(lg, np.log(sv) + math.log(1.15))
        for i in range(len(sv)):
            if np.isnan(T[im, i]): continue
            win = Tg[lo[i]:hi[i]]; win = win[~np.isnan(win)]
            if len(win) < 30: continue
            med = np.median(win); sd = 1.4826 * np.median(np.abs(win - med))
            if sd <= 0: continue
            Z[im, i] = (T[im, i] - med) / sd
    cnt = (~np.isnan(Z)).sum(0)
    comb = np.where(cnt > 0, np.nansum(Z, 0) / np.sqrt(np.maximum(cnt, 1)), np.nan)
    return Z, comb, cnt

def emp_p(comb, ism, sv, i):
    """empirical upper-tail rank of comb[i] among grid points in the local window [s/1.5, 1.5 s]."""
    g = (~ism) & (sv > sv[i] / 1.5) & (sv < sv[i] * 1.5) & ~np.isnan(comb)
    if g.sum() < 50 or np.isnan(comb[i]): return float('nan')
    return float(((comb[g] >= comb[i]).sum() + 1) / (g.sum() + 1))

def peaks(sv, ism, comb, k=12):
    g = np.nonzero((~ism) & ~np.isnan(comb))[0]
    order = g[np.argsort(-comb[g])]
    out = []
    for i in order:
        if all(abs(math.log(sv[i] / sv[j])) > 0.004 for j in out):
            out.append(i)
        if len(out) >= k: break
    return out

def nearest_mark(s, kinds=None):
    best = min(((abs(math.log(a / s)), a, lab) for a, lab, kd in mk if kinds is None or kd in kinds), key=lambda t: t[0])
    return best

data = {}
for nm in WORDS:
    sv, ism, res, T = load(nm)
    Z, comb, cnt = local_z(sv, ism, T)
    data[nm] = (sv, ism, res, T, Z, comb, cnt)
    if nm == 'u': TRAW_U = TRAW

P(f'TASK D: dilation scan, D = {suffix or "2 (default)"}. EXPLORATORY / POST HOC. grid points: {int((~data[WORDS[0]][1]).sum())}, marks: {len(mk)} ({sum(1 for m_ in mk if m_[2] == "pisot")} Pisot integers of O_K below 700)')
P('\n1. Profile of T(s) = S_diff - S_same over the grid, per word and context radius m: median, robust sd, max (at s), and S_same at the max; pairs = same-context pairs at the max')
for nm in WORDS:
    sv, ism, res, T, Z, comb, cnt = data[nm]
    g = ~ism
    for im, m in enumerate(MS):
        t = T[im, g]; ok = ~np.isnan(t)
        if ok.sum() == 0: continue
        j = np.nanargmax(t); gi = np.nonzero(g)[0][j]
        P(f'  {nm:9s} m={m}: valid s {sv[g][ok].min():7.2f}..{sv[g][ok].max():6.1f}  median {np.nanmedian(t):+.4f} sd {1.4826 * np.nanmedian(np.abs(t - np.nanmedian(t))):.4f} '
          f'q99.9 {np.nanquantile(t, 0.999):+.3f}  max {t[j]:+.3f} at s = {sv[gi]:.4f} (S_same {res[im, gi, 2]:.3f}, exact-match frac {res[im, gi, 6]:.2f}, pairs {res[im, gi, 0]:.0f})')

P('\n2. Top peaks of the combined local z (Z = sum over valid m of z_m / sqrt(#m)); nearest mark within 0.3% is named')
for nm in WORDS:
    sv, ism, res, T, Z, comb, cnt = data[nm]
    P(f'  {nm}:  (grid Z: 99% quantile {np.nanquantile(comb[~ism], 0.99):.2f}, 99.9% {np.nanquantile(comb[~ism], 0.999):.2f}, max {np.nanmax(comb[~ism]):.2f})')
    for i in peaks(sv, ism, comb, 10):
        d, a, lab = nearest_mark(sv[i])
        im = int(np.nanargmax(Z[:, i]))
        P(f'      s = {sv[i]:9.4f}  Z = {comb[i]:6.2f}  best m = {MS[im]} (T {T[im, i]:+.3f}, S_same {res[im, i, 2]:.3f}, pairs {res[im, i, 0]:.0f})   ' + (f'<- {lab} ({a:.4f})' if d < 0.003 else ''))

P('\n3. Marked values, word = u: per m (same-context pairs / T / z), combined Z, empirical upper-tail rank p among grid points within a factor 1.5')
sv, ism, res, T, Z, comb, cnt = data['u']
mi = np.nonzero(ism)[0]
rows = []
for j, i in enumerate(mi):
    a, lab, kd = mk[j]
    assert abs(sv[i] - a) < 1e-9
    rows.append((a, lab, kd, i, emp_p(comb, ism, sv, i)))
def fmt(i):
    return ' '.join((f'{res[im, i, 0]:5.0f}/{TRAW_U[im, i]:+.3f}/' + (f'{Z[im, i]:+5.1f}' if not np.isnan(Z[im, i]) else '   . ') if not np.isnan(TRAW_U[im, i]) else '      -/-/-      ') for im in range(len(MS)))
P('   s          label                         ' + ' '.join(f'   m={m}: n/T/z   ' for m in MS) + '   Z      p')
for a, lab, kd, i, p in rows:
    if kd in ('lambda', 'other', 'integer') or (kd == 'pisot' and (a < 140 or 'unit' in lab or abs(a - 385.0017) < 0.01)):
        P(f' {a:9.4f}  {lab[:28]:28s} {fmt(i)}  {comb[i]:+6.2f} {p:6.3f}')
pis = [(a, lab, i, p) for a, lab, kd, i, p in rows if kd == 'pisot' and not np.isnan(p)]
P(f'\n   Pisot marks with a defined Z: {len(pis)}; with p < 0.05: {sum(1 for x in pis if x[3] < 0.05)} (expected {0.05 * len(pis):.1f} under flatness); p < 0.01: {sum(1 for x in pis if x[3] < 0.01)} (expected {0.01 * len(pis):.1f}); p < 0.001: {sum(1 for x in pis if x[3] < 0.001)}')
P('   mean Z over Pisot marks: %.3f (sd %.2f, n %d);  below 100: mean %.3f (n %d)' % (np.mean([comb[x[2]] for x in pis]), np.std([comb[x[2]] for x in pis]), len(pis),
      np.mean([comb[x[2]] for x in pis if x[0] < 100]), sum(1 for x in pis if x[0] < 100)))
P('   most extreme Pisot marks for u: ' + '; '.join(f'{a:.3f} (Z {comb[i]:+.2f}, p {p:.3f})' for a, lab, i, p in sorted(pis, key=lambda x: x[3])[:8]))
# same summary for every word
P('\n4. Same mark summary for every word (Pisot marks of K only): n with Z defined, count p<0.05, p<0.01, mean Z; and Z at selected marks')
selm = [4.429612, 7.595919, 13.025536, 19.621455, 25.051073, 86.915455, 385.001731, 470.917187, 1.9232277, 3.6988049]
for nm in WORDS:
    sv, ism, res, T, Z, comb, cnt = data[nm]
    ps = []; zs = []
    for j, i in enumerate(np.nonzero(ism)[0]):
        if mk[j][2] == 'pisot':
            p = emp_p(comb, ism, sv, i)
            if not np.isnan(p): ps.append(p); zs.append(comb[i])
    sel = []
    for target in selm:
        j = min(range(len(mk)), key=lambda q: abs(mk[q][0] - target)); i = np.nonzero(ism)[0][j]
        sel.append(f'{mk[j][0]:.3f}:{comb[i]:+.1f}' if not np.isnan(comb[i]) else f'{mk[j][0]:.3f}:  - ')
    P(f'  {nm:9s} n {len(ps):3d}  p<0.05: {sum(p < 0.05 for p in ps):3d}  p<0.01: {sum(p < 0.01 for p in ps):3d}  mean Z {np.mean(zs):+.2f} | ' + ' '.join(sel))

P('\n5. Calibration and power: Z and best-m detail at the inflation powers of the two calibration substitutions, and the number of same-context pairs the real word u has there')
svu, ismu, resu, Tu, Zu, combu, cntu = data['u']
for nm, base, lab in [('trib', 1.8392867552141612, 'trib'), ('trib_bin', 1.8392867552141612, 'trib'), ('subK', 4.429611833467973, 'alpha=2tau+1'), ('subK_bin', 4.429611833467973, 'alpha=2tau+1')]:
    if nm not in data: continue
    sv, ism, res, T, Z, comb, cnt = data[nm]
    P(f'  {nm} (inflation {base:.4f}):')
    kk = 1
    while base**kk < 700:
        s = base**kk
        j = min(range(len(mk)), key=lambda q: abs(mk[q][0] - s)); i = np.nonzero(ism)[0][j]
        assert abs(mk[j][0] - s) < 1e-3 * s, (s, mk[j])
        det = ' '.join((f'm{MS[im]}:{res[im, i, 0]:.0f}/{T[im, i]:+.3f}/S{res[im, i, 2]:.3f}/z{Z[im, i]:+.0f}' if not np.isnan(Z[im, i]) else f'm{MS[im]}:-') for im in range(len(MS)))
        pu = ' '.join(f'{resu[im, i, 0]:.0f}' if not np.isnan(resu[im, i, 0]) else '-' for im in range(len(MS)))
        P(f'    s = {lab}^{kk} = {s:9.4f}: Z = {comb[i]:+7.1f}  p = {emp_p(comb, ism, sv, i):.4f}  [{det}]   u same-pairs by m: {pu}')
        kk += 1

P('\n6. Power table for u at marked s: number of valid base positions R and same-context pairs per m (m = 1..6)')
for target in [1.9232277, 3.6988049, 4.429612, 7.595919, 8.595919, 12.025536, 13.025536, 19.621455, 25.051073, 45.672534, 78.319531, 98.940994, 123.992065, 131.587990, 202.3116, 385.001731, 470.917187, 627.556]:
    j = min(range(len(mk)), key=lambda q: abs(mk[q][0] - target)); i = np.nonzero(ismu)[0][j]
    P(f'   s = {mk[j][0]:9.4f} {mk[j][1][:26]:26s} R: ' + ' '.join(f'{resu[im, i, 9]:5.0f}' for im in range(len(MS))) + '   same pairs: ' + ' '.join(f'{resu[im, i, 0]:5.0f}' if not np.isnan(resu[im, i, 0]) else '    -' for im in range(len(MS)))
      + '   block len: ' + ' '.join(f'{2 * resu[im, i, 8] + 1:5.0f}' for im in range(len(MS))))
open(f'{HERE}/taskD_out{suffix}.txt', 'w').write('\n'.join(lines) + '\n')
