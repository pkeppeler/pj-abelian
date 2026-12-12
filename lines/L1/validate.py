"""Validate qid (quarter) against solver/fastid (full) and solver/brute, both parities."""
import os, sys, subprocess, numpy as np, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from qpipe import *
from sandpile.core import poisson, exact_U, lap, SOLVER
tmp = '/tmp/claude-0/s/854481060143/scratchpad/val'; os.makedirs(tmp, exist_ok=True)
res = []
rng = np.random.default_rng(1)
# 1. quarter Poisson vs full Poisson
for W, H in [(10, 14), (11, 15), (10, 15), (11, 14), (64, 97)]:
    r = rng.integers(0, 4, (H, W)).astype(float); r = (r + r[::-1] + r[:, ::-1] + r[::-1, ::-1])
    a = poisson(r); b = quarter_poisson(quarter_of(r, W, H), W, H)
    print('poisson', W, H, 'max diff', np.abs(quarter_of(a, W, H) - b).max())
    U = np.rint(a).astype(np.int64)
    print('  lap_quarter ok', np.array_equal(lap_quarter(quarter_of(U, W, H), W, H), quarter_of(lap(U), W, H)))
# 2. identities
for W, H in [(30, 45), (31, 45), (30, 47), (31, 46), (1, 1), (2, 3), (3, 2), (57, 80), (80, 120), (101, 137), (120, 163), (151, 226)]:
    b = os.path.join(tmp, f'b{W}_{H}.raw')
    subprocess.run([os.path.join(SOLVER, 'brute'), str(W), str(H), b], check=True, capture_output=True)
    eb = np.fromfile(b, np.uint8).reshape(H, W)
    Ub = exact_U(eb)
    sym = all(np.array_equal(eb, t) for t in (eb[::-1], eb[:, ::-1]))
    # symmetric guess: exact potential minus a symmetric bump-shaped margin (forces real toppling work)
    Wq, Hq = qdims(W, H)
    yy, xx = np.meshgrid(np.arange(H), np.arange(W), indexing='ij')
    bump = np.floor(0.3 * np.minimum(np.minimum(xx + 1, W - xx), np.minimum(yy + 1, H - yy)) ** 1.5).astype(np.int64)
    U0 = Ub - bump
    U0.tofile(os.path.join(tmp, 'g.int64')); quarter_of(U0, W, H).copy().tofile(os.path.join(tmp, 'gq.int64'))
    r1 = subprocess.run([os.path.join(SOLVER, 'fastid'), str(W), str(H), os.path.join(tmp, 'g.int64'), os.path.join(tmp, 'f.raw')], capture_output=True, text=True)
    r2 = subprocess.run(['./qid', str(W), str(H), os.path.join(tmp, 'gq.int64'), os.path.join(tmp, 'q.raw'), os.path.join(tmp, 'q.U')], capture_output=True, text=True)
    ef = np.fromfile(os.path.join(tmp, 'f.raw'), np.uint8).reshape(H, W)
    eq = np.fromfile(os.path.join(tmp, 'q.raw'), np.uint8).reshape(Hq, Wq)
    Uq = np.fromfile(os.path.join(tmp, 'q.U'), np.int64).reshape(Hq, Wq)
    ok = (r1.returncode == 0 and r2.returncode == 0 and np.array_equal(full_from_quarter(eq, W, H), ef)
          and np.array_equal(ef, eb) and np.array_equal(Uq, quarter_of(Ub, W, H)))
    # overshoot must be rejected: raise the guess above U_e at one symmetric orbit near the centre
    U1 = Ub.copy(); cy, cx = H // 2, W // 2
    for (y, x) in {(cy, cx), (H - 1 - cy, cx), (cy, W - 1 - cx), (H - 1 - cy, W - 1 - cx)}: U1[y, x] += 1
    quarter_of(U1, W, H).copy().tofile(os.path.join(tmp, 'gq.int64'))
    r3 = subprocess.run(['./qid', str(W), str(H), os.path.join(tmp, 'gq.int64'), os.path.join(tmp, 'q2.raw')], capture_output=True, text=True)
    rej = r3.returncode == 2
    print(W, H, 'symmetric', sym, 'qid==fastid==brute & U exact:', ok, '| overshoot rejected:', rej, '|', r2.stdout.strip()[:120])
    res.append(dict(W=W, H=H, match=bool(ok), overshoot_rejected=bool(rej)))
json.dump(res, open('validate_result.json', 'w'), indent=1)
print('ALL OK' if all(r['match'] and r['overshoot_rejected'] for r in res) else 'FAILURES')
