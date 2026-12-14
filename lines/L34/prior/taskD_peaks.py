"""Task D follow-up [exploratory]: refine the largest off-mark peaks of u (and of the Sturmian null) and look for a short
integer relation s (c + d h) = a + b h  (Moebius image of h: 1, h, s, s h linearly dependent over Q -> a trivial resonance of
any coding of the rotation by h), allowing halves (parity).  Chance level is calibrated on random s."""
import sys, os, math, ctypes
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import *
import taskD_scan as TS
TS.KMAX = 6000
w, *_ = words()
lines = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)
def refine(u, s0, seed):
    sv = s0 * np.exp(np.linspace(-0.006, 0.006, 241))
    r = TS.scan(u, sv, seed)
    T = r[..., 3] - r[..., 2]
    Tm = np.nanmean(T, 0)
    # smooth over 9 points
    k = np.ones(9) / 9; sm = np.convolve(Tm, k, mode='same')
    i = int(np.argmax(sm[8:-8])) + 8
    return sv[i], sm[i], float(np.nanmedian(Tm)), float(np.nanmean(r[:, i, 2]))
def mobius_table(cmax, half=False):
    tab = []
    rng_ = range(-cmax, cmax + 1)
    for c in range(0, cmax + 1):
        for d in rng_:
            if c == 0 and d <= 0: continue
            den = c + d * H
            if abs(den) < 1e-9: continue
            for a in rng_:
                for b in rng_:
                    if math.gcd(math.gcd(abs(a), abs(b)), math.gcd(abs(c), abs(d))) != 1: continue
                    s = (a + b * H) / den
                    if 1.15 < s < 60: tab.append((s, max(abs(a), abs(b), abs(c), abs(d)), (a, b, c, d)))
    tab.sort()
    return tab
tab = mobius_table(8)
svals = np.array([t[0] for t in tab])
def best_rel(s, tol):
    lo = np.searchsorted(svals, s * (1 - tol)); hi = np.searchsorted(svals, s * (1 + tol))
    c = [tab[i] for i in range(lo, hi)]
    return min(c, key=lambda t: t[1]) if c else None
# chance calibration: for random s (log-uniform 2..20), minimal height H* of a relation within tol
rng = np.random.default_rng(3)
TOL = 6e-4
rs = np.exp(rng.uniform(math.log(2), math.log(20), 4000))
hts = np.array([(best_rel(s, TOL) or (0, 99))[1] for s in rs])
P(f'chance calibration (tolerance {TOL:g} relative): fraction of random s in [2,20] having a relation s(c+dh)=a+bh with max|coef| <= H*:  ' +
  ' '.join(f'H*<={k}: {np.mean(hts <= k):.3f}' for k in (1, 2, 3, 4, 5, 6)))
for nm, peaks in [('u', [9.6078, 4.9675, 5.9659, 19.5558, 3.6436, 7.1989, 2.3228, 11.3132, 12.2618, 4.1037]),
                  ('sturm', [7.2084, 15.4201, 29.8399, 8.2111, 14.4194]), ('torusA', [7.2122, 15.4160, 14.4194, 11.4993, 4.7079])]:
    P(f'{nm}: refined peaks (mean T over valid m, 9-point smoothed), background median T, mean S_same, and the lowest-height relation within tolerance')
    for j, s0 in enumerate(peaks):
        s1, t1, bg, ss = refine(w[nm], s0, 1000 + j)
        rel = best_rel(s1, TOL)
        rtxt = f'({rel[2][0]} + {rel[2][1]} h)/({rel[2][2]} + {rel[2][3]} h) = {rel[0]:.5f}  height {rel[1]}' if rel else 'none with |coef| <= 8'
        P(f'   s = {s1:9.5f}  T = {t1:+.4f} (background {bg:+.4f}; S_same {ss:.3f})   {rtxt}')
open(f'{HERE}/taskD_peaks_out.txt', 'w').write('\n'.join(lines) + '\n')
