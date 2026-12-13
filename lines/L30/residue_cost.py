"""WINDOW.md sec. 3: cost of a crude filler on the small-scale residue, exact and certified.

For each W: compute v_inf with L16's hs.c (certified), its piece-scale map (scale_map.py), the residue
R_l = {cells whose largest periodic window has radius < l}, then the two perturbed optima (hsk.c, certified)
    v_plus  = least v >= 0 with Lap v <= 1 - 1_R   (any upper barrier with Lap <= 0 on R is >= v_plus)
    v_minus = least v >= 0 with Lap v <= 1 + 1_R   (v_minus <= v_inf)
and prints c, c_plus - c, c - c_minus, |R_l|, and the cost ratio (c_plus - c) * L / |R_l|.

usage: python3 residue_cost.py [W1,W2,...] [l1,l2,...]      (default 200,300,400 and 2,4)
Large W: dumps of v_inf are reused from $L30_DUMPS (v<W>.bin, as written by hs.c) if present.
"""
import os, sys, subprocess, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from scale_map import load_v, lap_s, scale_map

Ws = [int(t) for t in sys.argv[1].split(',')] if len(sys.argv) > 1 else [200, 300, 400]
ls = [int(t) for t in sys.argv[2].split(',')] if len(sys.argv) > 2 else [2, 4]
tmp = tempfile.mkdtemp(prefix='l30_')
hs, hsk = os.path.join(tmp, 'hs'), os.path.join(tmp, 'hsk')
subprocess.run(['gcc', '-O2', '-o', hs, os.path.join(HERE, '..', 'L16', 'hs.c'), '-lm'], check=True)
subprocess.run(['gcc', '-O2', '-o', hsk, os.path.join(HERE, 'hsk.c')], check=True)
dumps = os.environ.get('L30_DUMPS', tmp)


def run_hsk(W, guess, mask, D, out):
    r = subprocess.run([hsk, str(W), guess, mask, str(D), out], capture_output=True, text=True)
    kv = dict(t.split('=') for t in r.stdout.split())
    assert r.returncode == 0 and kv['certified'] == '1', (W, r.stdout, r.stderr)
    return int(kv['c']), int(kv['v_axis'])


print('W\tL\tc\tl\t|R_l|\t|R_l|/L^2\tc_plus-c\tc-c_minus\tvax\tvax_plus-vax\tvax-vax_minus\t(c_plus-c)L/|R|\t(c-c_minus)L/|R|')
for W in Ws:
    fn = os.path.join(dumps, f'v{W}.bin')
    if not os.path.exists(fn):
        env = dict(os.environ, HS_DUMP=str(W))
        subprocess.run([hs, 'scan', str(W), str(W), '0.75', os.path.join(tmp, f'o{W}.tsv'), dumps], check=True, env=env,
                       capture_output=True)
    v, c = load_v(W, fn)
    sc = scale_map(lap_s(v, c, W))
    L = W + 1
    z = os.path.join(tmp, 'z.bin'); np.zeros((c, W), np.int8).tofile(z)
    c0, vax = run_hsk(W, fn, z, c + 3, os.path.join(tmp, 't'))
    assert c0 == c
    for l in ls:
        R = sc < l; nR = int(R.sum())
        res = []
        for sign in (-1, 1):
            m = os.path.join(tmp, 'm.bin'); (sign * R).astype(np.int8).tofile(m)
            res.append(run_hsk(W, fn, m, c + 3, os.path.join(tmp, 't')))
        (cp, vp), (cm, vm) = res
        print(f'{W}\t{L}\t{c}\t{l}\t{nR}\t{nR / L**2:.4f}\t{cp - c}\t{c - cm}\t{vax}\t{vp - vax}\t{vax - vm}\t'
              f'{(cp - c) * L / max(nR, 1):.3f}\t{(c - cm) * L / max(nR, 1):.3f}', flush=True)
