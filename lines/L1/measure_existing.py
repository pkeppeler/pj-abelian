"""Measure stored verified H = 1.5 W identities (data/identities) with the same code as run.py.
python lines/L1/measure_existing.py W1 W2 ...  -> lines/L1/results/w{W}_h{H}.json (run = 'stored')"""
import sys, os, json, tarfile, io, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..'))
from measure import measure
from qpipe import quarter_of
from sandpile.core import load, exact_U
REPO = os.path.join(HERE, '..', '..')
tar = None
for W in map(int, sys.argv[1:]):
    H = 3 * W // 2
    f = os.path.join(REPO, 'data', 'identities', f'w{W}_h{H}.2bit.xz')
    if os.path.exists(f):
        e = load(f, W, H)
    else:
        if tar is None:
            tar = tarfile.open(os.path.join(REPO, 'data', 'identities', 'small_identities_raw.tar.xz'))
        e = np.frombuffer(tar.extractfile(f'w{W}_h{H}.raw').read(), np.uint8).reshape(H, W)
    U = exact_U(e)
    m = measure(quarter_of(e, W, H).copy(), quarter_of(U, W, H).copy(), W, H)
    m['run'] = 'stored identity (data/identities), exact_U'
    json.dump(m, open(os.path.join(HERE, 'results', f'w{W}_h{H}.json'), 'w'), indent=1)
    print(W, m['cap'], m.get('beta_crease'), m.get('S(0)'), m.get('gap_lattice(0)'), m.get('S(-1)'), m.get('gap_lattice(-1)'), m.get('S(-2)'), m.get('gap_lattice(-2)'), flush=True)
