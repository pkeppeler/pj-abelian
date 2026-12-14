from lib import *
cw = load_cw(); l16 = load_l16(); l31 = load_l31()
print('c_W rows', len(cw), min(cw), max(cw)); print('l16 rows', len(l16), 'l31 rows', len(l31), min(l31), max(l31))
bad = {k: [] for k in 'rule pd g tri pat formula'.split()}
isq = math.isqrt
for W, r in cw.items():
    c, MY, R, yd, pd = r['c'], r['MY'], r['R'], r['ydef'], r['pdef']
    if not (T(c) < R <= T(c + 1)): bad['rule'].append(W)
    if T(c + 1) - R != pd: bad['pd'].append(W)
    if R + MY != gxc(W): bad['g'].append(W)
    # b: T(b) = MY + yd
    m = MY + yd; b = (isq(8 * m + 1) - 1) // 2
    if T(b) != m: bad['tri'].append(W)
    r['b'] = b
    if not (0 <= yd < max(b, 1) and 0 <= pd <= c and (pd == 0 or pd > b)): bad['pat'].append(W)
    # integer closed form: c = least n with T(n) >= R, minus 1
    n = (isq(8 * R + 1) - 1) // 2
    if T(n) < R: n += 1
    if n - 1 != c: bad['formula'].append(W)
for k, v in bad.items(): print(k, len(v), v[:20])
# cross tables
d = [W for W in l16 if W in cw and any(l16[W][k] != cw[W][k] for k in ('c', 'MY', 'ydef', 'pdef', 'b'))]
print('L16 vs c_W mismatches (incl. reconstructed b):', len(d), d[:10], 'of', len([W for W in l16 if W in cw]))
d = [W for W in l31 if any(l31[W][a] != cw[W][b_] for a, b_ in (('c', 'c'), ('MY', 'MY'), ('yd', 'ydef'), ('pd', 'pdef'), ('b', 'b')))]
print('L31 vs c_W mismatches:', len(d), d[:10])
# slope identity on L16: b + c - [yd>0] - [pd>0] = -1 - s0
d = [W for W in l16 if W >= 3 and l16[W]['b'] + l16[W]['c'] - (l16[W]['ydef'] > 0) - (l16[W]['pdef'] > 0) != -1 - l16[W]['s0']]
print('slope identity failures on L16:', len(d))
import collections
print('defect classes W>=3:', collections.Counter(((r['ydef'] > 0), (r['pdef'] > 0)) for W, r in cw.items() if W >= 3))
print('increments:', collections.Counter(cw[W]['c'] - cw[W - 1]['c'] for W in range(2, 3801)))
print('pd==0 widths:', [W for W in cw if cw[W]['pdef'] == 0][:40])
print('yd>=b?', [W for W in cw if cw[W]['ydef'] >= cw[W]['b'] and cw[W]['ydef'] > 0][:10])
