"""Exact checker for certs/k3.json (Lemma (St) in k3lib.py; null weights recomputed in Fractions from the family)."""
import json, os, sys
from common import load_c, HERE
from k3lib import verify
c = load_c(); cert = json.load(open(os.path.join(HERE, 'certs', 'k3.json')))
bad = 0
for e in cert['certs']:
    if e is None: print('  (no certificate found for one family)'); continue
    X = e['X']; m = e['m']
    assert all(x in c for x in X) and all((x - X[0]) % m == 0 for x in X)
    ok, S, pos, neg = verify(c, e['fam'], X)
    bad += not ok
    print('  %-8s m=%d  points %s  sum w c = %d, allowed (-%d, %d): %s  => no F with c = floor(F) on [W0=%d, %d]%s'
          % (e['fam'], m, X, S, pos, neg, 'EXCLUDED' if ok else 'FAIL', X[0], cert['W_range'][1],
             '' if m == 1 else ' on the class W = %d mod %d' % (X[0] % m, m)))
print('RESULT:', 'ALL CERTIFICATES VERIFIED' if not bad else '%d FAILURES' % bad)
sys.exit(1 if bad else 0)
