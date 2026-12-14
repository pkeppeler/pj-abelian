"""Rebuild L31's tested / c-ambiguous / undecided sets (read-only use of L31 code and data; nothing written to the repo)."""
import os, sys, gzip, json
sys.dont_write_bytecode = True
from collections import Counter
here = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'L31'))
src = open(os.path.join(here, 'top_step.py')).read()
g = {'__file__': os.path.join(here, 'top_step.py')}; exec(src[:src.index("args=[a for a")], g); run = g['run']; g['SUMID'] = True; g['CHAIN'] = False
quad, sad, T = g['quad'], g['sad'], g['T']
res = {}; C = Counter()
for l in gzip.open(os.path.join(here, 'data', 'feats.jsonl.gz'), 'rt'):
    d = json.loads(l); W = d['W']
    if W < 60: continue
    s = run(d, False)
    if s is None: res[W] = 'skipped'; C['skipped'] += 1; continue
    c = d['c']; cs = sorted(set(x[2] - c for x in s))
    if cs == [0]: res[W] = 'pinned'; C['pinned'] += 1; continue
    xc = W // 2 + 1; gg = xc * (W + 1 - xc); P1 = [q[:3] for q in (d.get('P1') or {}).get('cells', [])]
    kept = set()
    for (bb, yy, cp) in s:
        R = gg - (T(bb) - yy); pd = T(cp + 1) - R
        tries = [(-(W + 1), -(cp + 1), T(cp + 1)) if pd == 0 else (-(W + 1), -cp, T(cp + 1) - pd)]
        if any((r := sad(quad('P', 0, p0), quad('P', 1, tuple(q)))) and r[0] == 0 for p0 in tries for q in P1): kept.add(cp)
    if len(kept) == 1:
        res[W] = 'sep_right' if kept.pop() == c else 'sep_wrong'
    else: res[W] = 'undecided'
    C[res[W]] += 1
    res[W] += ':' + ','.join(map(str, cs))
print(dict(C))
json.dump(res, open('l31_sets.json', 'w'))
