"""Tasks B and C [exploratory, post hoc]: factor complexity and repetition structure of u, k and nulls on W in [200, 3800]."""
import os
import sys; sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from collections import Counter, defaultdict
rng = np.random.default_rng(20261214)
w, carr, fl, phi, psi = words()
LO, HI = WLO, WHI
NMAX = 16

def seg(a, lo=LO, hi=HI, step=1): return a[lo:hi + 1:step]

def complexity(s, nmax=NMAX):
    """returns list of (p(n), singletons f1(n)) for n = 1..nmax"""
    s = np.asarray(s).astype(np.int64); s = s - s.min(); base = int(s.max()) + 1
    out = []
    for n in range(1, nmax + 1):
        if len(s) < n: out.append((0, 0)); continue
        code = np.zeros(len(s) - n + 1, dtype=np.int64)
        for j in range(n): code = code * base + s[j:len(s) - n + 1 + j]
        _, cnt = np.unique(code, return_counts=True)
        out.append((len(cnt), int((cnt == 1).sum())))
    return out

def long_word(kind, N):
    """true-complexity reference: same rule on a long range (floats; W up to N)."""
    L = np.arange(1, N + 2, dtype=np.float64)
    hLl = H * L; ps = (BETA * L) % 1.0; f = np.floor(hLl)
    specs = {'torusA': ((-0.35, 0.07), (-0.35, 0.07)), 'torusB': ((0.6, 0.15), (0.6, 0.15)), 'torusC': ((-0.4, 0.02), (-0.25, 0.1))}
    if kind == 'sturm': cn = f
    else:
        pe, po = specs[kind.replace('_k', '')]
        ev = (np.arange(0, N + 1) % 2 == 0)
        cn = np.where(ev, np.floor(hLl + pe[0] * ps + pe[1]), np.floor(hLl + po[0] * ps + po[1]))
    if kind.endswith('_k'): return (cn - f).astype(np.int8)[200:]
    return np.diff(cn).astype(np.int8)[199:]

lines = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)

P('TASK B: factor complexity p(n), n = 1..16, on W in [200, 3800] (3601 letters; parity classes ~1800 letters). EXPLORATORY / POST HOC.')
P('note: u(W) = c(W) - c(W-1) takes the value 2 once in the range (W = 3119); all other increments are 0 or 1.')
series = {}
series['u'] = seg(w['u']); series['k'] = seg(w['k'])
series['k even W'] = seg(w['k'], 200, 3800, 2); series['k odd W'] = seg(w['k'], 201, 3800, 2)
series['u even W'] = seg(w['u'], 200, 3800, 2); series['u odd W'] = seg(w['u'], 201, 3800, 2)
for nm in ['sturm', 'torusA', 'torusB', 'torusC']:
    series['null ' + nm] = seg(w[nm])
for nm in ['torusA', 'torusB', 'torusC']:
    series['null ' + nm + '_k'] = seg(w[nm + '_k'])
    series['null ' + nm + '_k even W'] = seg(w[nm + '_k'], 200, 3800, 2)
series['null sturm even W'] = seg(w['sturm'], 200, 3800, 2)
series['calib trib (3 letters)'] = seg(w['trib']); series['calib trib_bin'] = seg(w['trib_bin'])
series['calib subK (3 letters)'] = seg(w['subK']); series['calib subK_bin'] = seg(w['subK_bin'])
res = {nm: complexity(s) for nm, s in series.items()}
# Markov nulls: mean over 100 draws
def markov_stats(src, order, lo=LO, hi=HI, step=1, reps=100):
    ps = []
    for _ in range(reps):
        m = markov_like(src, LO, HI, rng, order=order)
        ps.append([x[0] for x in complexity(seg(m, lo, hi, step))])
    ps = np.array(ps); return ps.mean(0), ps.std(0)
mk = {}
for nm, src, order in [('null markov1(u)', w['u'], 1), ('null markov2(u)', w['u'], 2), ('null markov4(u)', w['u'], 4), ('null markov1(k)', w['k'], 1), ('null markov2(k)', w['k'], 2)]:
    mk[nm] = markov_stats(src, order)
mk['null markov1(k) even W'] = markov_stats(w['k'], 1, 200, 3800, 2)
# shuffled null: random permutation of u (keeps 1-block stats only)
ps = np.array([[x[0] for x in complexity(rng.permutation(series['u']))] for _ in range(50)]); mk['null shuffle(u)'] = (ps.mean(0), ps.std(0))

hdr = f"{'word':28s}" + ''.join(f'{n:6d}' for n in range(1, NMAX + 1))
P('\np(n):'); P(hdr)
for nm in series: P(f'{nm:28s}' + ''.join(f'{x[0]:6d}' for x in res[nm]))
for nm in mk: P(f'{nm:28s}' + ''.join(f'{x:6.0f}' for x in mk[nm][0]))
P(f"{'  (sd of markov1(u))':28s}" + ''.join(f'{x:6.1f}' for x in mk['null markov1(u)'][1]))
P('\nfirst differences p(n+1) - p(n), n = 1..15:'); P(f"{'word':28s}" + ''.join(f'{n:6d}' for n in range(1, NMAX)))
for nm in series: P(f'{nm:28s}' + ''.join(f'{res[nm][i + 1][0] - res[nm][i][0]:6d}' for i in range(NMAX - 1)))
for nm in mk: P(f'{nm:28s}' + ''.join(f'{mk[nm][0][i + 1] - mk[nm][0][i]:6.0f}' for i in range(NMAX - 1)))
P('\nsingletons f1(n) = number of distinct length-n factors seen exactly once (Good-Turing: f1/N estimates the unseen probability mass):'); P(hdr)
for nm in series: P(f'{nm:28s}' + ''.join(f'{x[1]:6d}' for x in res[nm]))
P('\nsaturation check: p(n) on the first half [200,2000] and second half [2000,3800] vs full:'); P(hdr)
for nm, a in [('u', w['u']), ('k', w['k']), ('null torusA', w['torusA']), ('null torusA_k', w['torusA_k']), ('null torusC', w['torusC']), ('null sturm', w['sturm']), ('calib trib_bin', w['trib_bin']), ('calib subK_bin', w['subK_bin'])]:
    for lab, lo, hi in [('1st half', 200, 2000), ('2nd half', 2000, 3800), ('full', 200, 3800)]:
        P(f'{nm + " " + lab:28s}' + ''.join(f'{x[0]:6d}' for x in complexity(a[lo:hi + 1])))
P('\ntrue p(n) of the nulls from a long sample (W = 200..2,000,000; floats) vs the 3601-letter sample -> where truncation bites:'); P(hdr)
for kind in ['sturm', 'torusA', 'torusB', 'torusC', 'torusA_k', 'torusB_k', 'torusC_k']:
    lw = long_word(kind, 2_000_000)
    assert np.array_equal(lw[:3601], seg(w[kind]))
    tr = complexity(lw)
    P(f'{"true " + kind:28s}' + ''.join(f'{x[0]:6d}' for x in tr))
    P(f'{"  sample/true":28s}' + ''.join(f'{res["null " + kind][i][0] / tr[i][0]:6.2f}' for i in range(NMAX)))
    for N2 in (20000,):
        t2 = complexity(lw[:N2]); P(f'{"  N=20000 sample":28s}' + ''.join(f'{x[0]:6d}' for x in t2))
P(f"{'true trib 2n+1':28s}" + ''.join(f'{2 * n + 1:6d}' for n in range(1, NMAX + 1)))
# growth-law fits on n = 4..12: p ~ a n^g  (log-log slope), for the sample and (nulls) the truth
P('\nlog-log slope of p(n) over n = 4..10 and over n = 8..16 (1 = linear, 2 = quadratic):')
def slope(pv, a, b):
    n = np.arange(a, b + 1); y = np.log(np.array(pv[a - 1:b], dtype=float)); return np.polyfit(np.log(n), y, 1)[0]
for nm in series: P(f'{nm:28s} {slope([x[0] for x in res[nm]], 4, 10):5.2f} {slope([x[0] for x in res[nm]], 8, 16):5.2f}')
for nm in mk: P(f'{nm:28s} {slope(mk[nm][0], 4, 10):5.2f} {slope(mk[nm][0], 8, 16):5.2f}')
for kind in ['torusA', 'torusB', 'torusC', 'torusA_k', 'torusC_k']:
    tr = [x[0] for x in complexity(long_word(kind, 2_000_000))]
    P(f'{"true " + kind:28s} {slope(tr, 4, 10):5.2f} {slope(tr, 8, 16):5.2f}')

# ---------------- Task C ----------------
P('\n\nTASK C: repetition structure on W in [200, 3800]. EXPLORATORY / POST HOC.')
def lcp_longest_repeat(s):
    """longest factor occurring at two different positions (overlaps allowed); returns (len, i, j) by hashing + binary search."""
    s = np.asarray(s).astype(np.int64); s = s - s.min(); n = len(s)
    def has(L):
        seen = {}
        b = s.astype(np.uint8).tobytes()
        for i in range(n - L + 1):
            key = b[i:i + L]
            if key in seen: return (seen[key], i)
            seen[key] = i
        return None
    lo, hi = 0, n - 1
    best = None
    while lo < hi:
        mid = (lo + hi + 1) // 2
        r = has(mid)
        if r: lo = mid; best = r
        else: hi = mid - 1
    return lo, best

def recurrence(s, n):
    """for each start i: next occurrence gap. returns frac recurring anywhere, frac of first-half starts recurring later, gap/n quantiles."""
    b = np.asarray(s).astype(np.int64); b = (b - b.min()).astype(np.uint8).tobytes(); N = len(b)
    occ = defaultdict(list)
    for i in range(N - n + 1): occ[b[i:i + n]].append(i)
    tot = N - n + 1
    rec_any = sum(len(v) for v in occ.values() if len(v) > 1) / tot
    gaps = []; first_half = 0; fh_rec = 0
    for v in occ.values():
        for a, c in zip(v, v[1:]): gaps.append(c - a)
        for idx, a in enumerate(v):
            if a < tot / 2:
                first_half += 1; fh_rec += (idx + 1 < len(v))
    g = np.array(gaps, dtype=float) / n
    q = (np.quantile(g, [0, 0.5, 0.9, 0.99, 1.0]) if len(g) else [float('nan')] * 5)
    return rec_any, fh_rec / max(first_half, 1), q, len(occ)

cw = {'u': w['u'], 'k': w['k'], 'null sturm': w['sturm'], 'null torusA': w['torusA'], 'null torusB': w['torusB'], 'null torusC': w['torusC'],
      'null torusA_k': w['torusA_k'], 'null torusC_k': w['torusC_k'],
      'null markov1(u)': markov_like(w['u'], LO, HI, rng, 1), 'null markov4(u)': markov_like(w['u'], LO, HI, rng, 4), 'null markov1(k)': markov_like(w['k'], LO, HI, rng, 1),
      'calib trib': w['trib'], 'calib trib_bin': w['trib_bin'], 'calib subK': w['subK'], 'calib subK_bin': w['subK_bin']}
P('longest repeated factor (two distinct start positions, overlap allowed):')
for nm, a in cw.items():
    L, pos = lcp_longest_repeat(seg(a))
    P(f'  {nm:18s} length {L:5d}  at W = {pos[0] + LO}, {pos[1] + LO}  (gap {pos[1] - pos[0]}, gap/len {(pos[1] - pos[0]) / max(L, 1):.2f})')
# also on the full range 1..3800 for u (needed for the eps question: ~8 level-1 supertiles)
L, pos = lcp_longest_repeat(w['u'][1:]); P(f'  u on W = 1..3800     length {L:5d}  at W = {pos[0] + 1}, {pos[1] + 1} (gap {pos[1] - pos[0]})')
L, pos = lcp_longest_repeat(w['k'][1:]); P(f'  k on W = 1..3800     length {L:5d}  at W = {pos[0] + 1}, {pos[1] + 1} (gap {pos[1] - pos[0]})')
ml = [lcp_longest_repeat(seg(markov_like(w['u'], LO, HI, rng, 1)))[0] for _ in range(20)]
P(f'  markov1(u), 20 draws: longest repeat mean {np.mean(ml):.1f} range {min(ml)}..{max(ml)}')
ml = [lcp_longest_repeat(seg(markov_like(w['u'], LO, HI, rng, 4)))[0] for _ in range(20)]
P(f'  markov4(u), 20 draws: longest repeat mean {np.mean(ml):.1f} range {min(ml)}..{max(ml)}')
# non-overlapping-ish repeats of u: top distinct long repeats
P('\nfor n = 20, 50, 100, 200: #distinct factors; fraction of start positions whose factor occurs >= 2 times in the window;')
P('fraction of first-half starts whose factor occurs again later; quantiles (min, median, 90%, 99%, max) of (gap to next occurrence)/n.')
P('(window 3601 letters, so gap/n is censored at about 3601/n: 180, 72, 36, 18)')
for n in (20, 50, 100, 200):
    P(f' n = {n}')
    for nm, a in cw.items():
        ra, fh, q, nd = recurrence(seg(a), n)
        P(f'   {nm:18s} distinct {nd:5d}  recur_any {ra:6.3f}  first-half recur later {fh:6.3f}  gap/n: min {q[0]:7.2f} med {q[1]:7.2f} q90 {q[2]:7.2f} q99 {q[3]:7.2f} max {q[4]:7.2f}')
open('taskBC_out.txt', 'w').write('\n'.join(lines) + '\n')
