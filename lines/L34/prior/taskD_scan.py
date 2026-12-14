"""Task D [exploratory, post hoc]: dilation scan for self-similarity with inflation s.

Statistic (no fitted parameters; D = 2, block rule fixed in advance of looking at u):
  base position n (index = W), context = u[n-m .. n+m] (radius m);  image centre r(n) = round(s (n + 1/2));
  block(n) = u[r - Bh .. r + Bh], Bh = floor(s (m - 1/2)) - D  (stays inside the image of the context for any origin offset
  W0 in {-1, 0, 1} and any substitution whose prefix-length discrepancy is within the slack);
  mis(n1, n2) = min over |d| <= D of the mismatch fraction between block(n1) and block(n2) shifted by d;
  only pairs with disjoint blocks are used; image blocks lie in W in [200, 3800]; base positions n - m >= 1 (c(0) := 0).
  S_same(s) = mean mis over pairs with identical context, S_diff(s) = mean over pairs with different context,
  T(s) = S_diff - S_same  (> 0 means: same context at n predicts same block near s n);  P_same = fraction of same-context pairs matching exactly.
Scan: geometric grid 1.2 .. 700 with ratio 1 + 1/3800, plus every marked value exactly.  m = 1..6 (m needs Bh >= 4)."""
import sys, os, ctypes, time, csv, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import *
lib = ctypes.CDLL(os.path.join(HERE, 'dil.so'))
lib.dil_eval.restype = ctypes.c_int
lib.dil_eval.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_double, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
                         ctypes.c_int, ctypes.c_int, ctypes.c_long, ctypes.c_ulonglong, ctypes.c_int, ctypes.c_void_p]
D = int(os.environ.get('DIL_D', '2')); N = 3800; IMG_LO, IMG_HI = 200, 3800; KMAX = 2500; BUDGET = 3_000_000; MINBH = 4
MS = [1, 2, 3, 4, 5, 6]

def codes(u, m):
    a = u.astype(np.int64); a = a - a.min()
    c = np.full(N + 1, -1, dtype=np.int64)
    n = np.arange(m + 1, N - m + 1)
    v = np.zeros(len(n), dtype=np.int64)
    for j in range(-m, m + 1): v = v * 4 + a[n + j]
    c[n] = v
    return c

def marks():
    mk = []
    for r in csv.DictReader(open(os.path.join(HERE, 'pisot_candidates.tsv')), delimiter='\t'):
        a = float(r['alpha'])
        if a < 700: mk.append((a, 'unit eps' if r['unit'] == '1' else 'Pisot ' + r['factorisation'], 'pisot'))
    lam = TAU**2 / (TAU**2 + TAU + 1)
    for kk in range(1, 9): mk.append((lam**-kk, f'1/lambda^{kk}', 'lambda'))
    mk += [(TAU, 'tau', 'other'), (TAU**2, 'tau^2', 'other'), (2 * TAU, '2tau', 'other'), (TAU**2 + TAU + 1, 'K=1/mu', 'other'), ((TAU**2 + TAU + 1)**2, 'K^2', 'other')]
    for q in range(2, 13): mk.append((float(q), f'integer {q}', 'integer'))
    tb = 1.8392867552141612
    for kk in range(1, 11): mk.append((tb**kk, f'trib^{kk}', 'trib'))
    return sorted(mk)

def scan(u, svals, seed0):
    u8 = np.ascontiguousarray(u.astype(np.int8))
    out = np.full((len(MS), len(svals), 10), np.nan)
    buf = (ctypes.c_double * 10)()
    for im, m in enumerate(MS):
        c = np.ascontiguousarray(codes(u, m))
        for i, s in enumerate(svals):
            lib.dil_eval(u8.ctypes.data, N, c.ctypes.data, float(s), m, D, IMG_LO, IMG_HI, 1, KMAX, BUDGET, seed0 * 1000003 + im * 100003 + i, MINBH, buf)
            out[im, i, :] = buf[:]
    return out

if __name__ == '__main__':
    grid = np.exp(np.arange(math.log(1.2), math.log(700.0), math.log(1 + 1 / 3800)))
    mk = marks()
    svals = np.concatenate([grid, np.array([a for a, _, _ in mk])])
    ismark = np.concatenate([np.zeros(len(grid), bool), np.ones(len(mk), bool)])
    w, carr, fl, phi, psi = words()
    rng = np.random.default_rng(777)
    ws = {'u': w['u'], 'sturm': w['sturm'], 'torusA': w['torusA'], 'torusB': w['torusB'], 'torusC': w['torusC'],
          'markov1': markov_like(w['u'], 1, N, rng, 1), 'markov4': markov_like(w['u'], 1, N, rng, 4),
          'trib': w['trib'], 'trib_bin': w['trib_bin'], 'subK': w['subK'], 'subK_bin': w['subK_bin']}
    sel = sys.argv[1:] or list(ws)
    for wi, nm in enumerate(ws):
        if nm not in sel: continue
        t0 = time.time()
        res = scan(ws[nm], svals, wi + 1)
        np.savez_compressed(os.path.join(HERE, f'scan_{nm}' + ('' if D == 2 else f'_D{D}') + '.npz'), svals=svals, ismark=ismark, res=res, ms=np.array(MS), word=ws[nm])
        print(nm, 'done', round(time.time() - t0, 1), 's', flush=True)
