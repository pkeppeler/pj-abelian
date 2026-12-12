"""Pinch point (pillar death / band birth) at width W: verified identities for a list of H, centre block of each.
python lines/L1/pinch.py W coarse_file Wc Hc H1 H2 ...   -> appends to lines/L1/results/pinch_w{W}.json"""
import sys, os, json, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', '..'))
from qpipe import quarter_poisson, coarse_density_quarter, solve, full_from_quarter
from run import load_any, SCR
from sandpile.core import centre_block, cap_rows
W, coarse, Wc, Hc = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
ec = load_any(coarse, Wc, Hc)
f = os.path.join(HERE, 'results', f'pinch_w{W}.json')
res = json.load(open(f)) if os.path.exists(f) else {}
for H in map(int, sys.argv[5:]):
    if str(H) in res: continue
    G = quarter_poisson(coarse_density_quarter(ec, W, H), W, H)
    eq, _, info = solve(W, H, G, os.path.join(SCR, f'p{W}_{H}'), float(os.environ.get('MFRAC', 0.30)) * W, keep_U=False)
    e = full_from_quarter(eq, W, H)
    kind, bw, bh = centre_block(e)
    res[str(H)] = dict(ratio=H / W, kind=kind, width=bw, height=bh, cap=cap_rows(e), seconds=info['seconds'], tries=info['tries'])
    print(W, H, res[str(H)], flush=True)
    json.dump(res, open(f, 'w'), indent=1)
